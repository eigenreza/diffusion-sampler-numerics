"""Step-size control against fixed grids at equal numbers of score evaluations (eta = 0).

The sampler is Heun's method for the deterministic equation. The controlled
run uses Heun with its Euler predictor as an embedded pair (`adaptive`), with
the tolerance calibrated so that the number of score evaluations, rejected
attempts counted, does not exceed the budget. All samples share the grid
that the controller produces, so the error on it is computed by the same
exact tools as on a fixed grid.

Gaussian targets G(s): the controller sees the exact population error. The
comparison is with the grids uniform in t, uniform in lambda, polynomial with
exponent 7, the closed-form grid of the first order step, and the grid
optimized numerically for Heun's method on that target.

Mixture M-narrow: the controller sees a cloud of samples with a fixed seed.
The weak errors on the resulting grid come from the backward recursion.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .. import adaptive, optimal_grids, weak1d
from ..integrators import StochasticHeun
from ..problems import ReverseProblem
from ..reporting import read_json, write_json
from ..targets import DiffusedTarget
from . import setup
from .mixture_dial import narrow_mixture

BUDGETS = [8, 16, 32, 64]
QUICK_BUDGETS = [8, 16]
WIDTHS = [0.3, 0.2, 0.05, 0.03, 0.02, 0.005]
QUICK_WIDTHS = [0.3, 0.03]
SCALES = ["spread", "absolute"]
CLOUD = 4000
CLOUD_SEED = 20261
FIXED = ["Us", "L", "K"]
CONTROLLED = [f"controlled ({scale})" for scale in SCALES]
# Order of the rows of the table, for the Gaussian targets and for the mixture.
GAUSSIAN_ROWS = FIXED + ["law"] + CONTROLLED
MIXTURE_ROWS = FIXED + ["law (mixture width)", "law (narrow component)"] + CONTROLLED


def run_gaussian(job) -> dict:
    process, width, objective, budgets = job
    schedule = setup.SCHEDULES[process]
    t_end = setup.STOPPING_TIME[process]
    J = optimal_grids.GridObjective(StochasticHeun(), schedule, 0.0, setup.TARGET_MEAN, np.array([width**2]), schedule.T, t_end, objective)
    errors = {name: [] for name in GAUSSIAN_ROWS + ["optimised"]}
    details = {}
    for budget in budgets:
        n = budget // 2
        for name in FIXED:
            errors[name].append(J.value_on(setup.grid(name, schedule, n, t_end)))
        law = optimal_grids.law_grid(schedule, 0.0, width, n, schedule.T, t_end)
        errors["law"].append(J.value_on(law))
        starts = {name: J.steps_of(setup.grid(name, schedule, n, t_end)) for name in ("L", "Us")}
        starts["law"] = J.steps_of(law)
        runs = {name: optimal_grids.quasi_newton(J, start, 300) for name, start in starts.items()}
        best = min(runs.values(), key=lambda run: run.value)
        errors["optimised"].append(best.value)
        details[str(budget)] = {"optimised_values": {name: run.value for name, run in runs.items()}, "optimised_steps": best.steps}
        for scale in SCALES:

            def run(tolerance, scale=scale):
                return adaptive.gaussian_run(schedule, setup.TARGET_MEAN, width**2, schedule.T, t_end, adaptive.Controller(tolerance), J.lam_range / n, scale)

            tolerance, found = adaptive.calibrate(run, budget)
            errors[f"controlled ({scale})"].append(J.value_on(found.grid))
            details[str(budget)][scale] = {
                "tolerance": tolerance,
                "evaluations": found.evaluations,
                "accepted": found.accepted,
                "rejected": found.rejected,
                "steps": J.steps_of(found.grid),
            }
    return {"process": process, "target": f"G({width:g})", "objective": objective, "budgets": list(budgets), "errors": errors, "details": details}


def run_mixture(job) -> dict:
    process, budgets = job
    schedule = setup.SCHEDULES[process]
    t_end = setup.STOPPING_TIME[process]
    target = narrow_mixture()
    functions = weak1d.standard_test_functions()
    method = StochasticHeun()
    problem = ReverseProblem(DiffusedTarget(target, schedule), 0.0)
    lam_range = float(schedule.lam(t_end) - schedule.lam(schedule.T))
    scale_of_mixture = float(np.sqrt(target.cov()[0, 0]))

    def largest(grid):
        result = weak1d.weak_errors(method, target, schedule, 0.0, grid, functions)
        kept = np.where(result.trusted, np.abs(result.error), -np.inf).max()
        return float(kept) if np.isfinite(kept) else float("nan"), float(result.trusted.mean())

    errors = {name: [] for name in MIXTURE_ROWS}
    trusted = {name: [] for name in MIXTURE_ROWS}
    details = {}
    for budget in budgets:
        n = budget // 2
        grids_here = {name: setup.grid(name, schedule, n, t_end) for name in FIXED}
        grids_here["law (mixture width)"] = optimal_grids.law_grid(schedule, 0.0, scale_of_mixture, n, schedule.T, t_end)
        grids_here["law (narrow component)"] = optimal_grids.law_grid(schedule, 0.0, 0.01, n, schedule.T, t_end)
        details[str(budget)] = {}
        for scale in SCALES:

            def run(tolerance, scale=scale):
                cloud = target.marginal(schedule, schedule.T).sample(CLOUD, np.random.default_rng(CLOUD_SEED))
                return adaptive.sample_run(problem, cloud, schedule.T, t_end, adaptive.Controller(tolerance), lam_range / n, scale)

            tolerance, found = adaptive.calibrate(run, budget)
            grids_here[f"controlled ({scale})"] = found.grid
            details[str(budget)][scale] = {"tolerance": tolerance, "evaluations": found.evaluations, "accepted": found.accepted, "rejected": found.rejected, "grid": found.grid}
        for name, grid in grids_here.items():
            value, share = largest(grid)
            errors[name].append(value)
            trusted[name].append(share)
    return {"process": process, "target": "M-narrow", "budgets": list(budgets), "errors": errors, "trusted_share": trusted, "details": details}


def table(gaussian_cases: list[dict], mixture_cases: list[dict]) -> str:
    budgets = gaussian_cases[0]["budgets"]
    lines = [
        "# Step-size control against fixed grids, Heun's method, eta = 0",
        "",
        "Entries are the error of the grid divided by the error of the numerically optimized fixed grid at the same budget. The controlled runs may use fewer evaluations than the budget.",
        "",
        "| process | target | measure | grid | " + " | ".join(f"N = {n}" for n in budgets) + " |",
        "|---|---|---|---|" + "---|" * len(budgets),
    ]
    for case in gaussian_cases:
        root = (lambda v: v) if case["objective"] == "kl" else np.sqrt
        best = root(np.array(case["errors"]["optimised"], dtype=float))
        for name in GAUSSIAN_ROWS:
            ratio = root(np.array(case["errors"][name], dtype=float)) / best
            lines.append(f"| {case['process']} | {case['target']} | {case['objective']} | {name} | " + " | ".join(f"{v:.3g}" for v in ratio) + " |")
    lines += ["", "## Evaluations used by the controlled runs", "", "| process | target | measure | scale | " + " | ".join(f"N = {n}" for n in budgets) + " |", "|---|---|---|---|" + "---|" * len(budgets)]
    for case in gaussian_cases:
        for scale in SCALES:
            cells = [f"{case['details'][str(n)][scale]['evaluations']} ({case['details'][str(n)][scale]['rejected']} rejected)" for n in budgets]
            lines.append(f"| {case['process']} | {case['target']} | {case['objective']} | {scale} | " + " | ".join(cells) + " |")
    lines += ["", "## M-narrow: largest trusted weak error over eight test functions", "", "| process | grid | " + " | ".join(f"N = {n}" for n in mixture_cases[0]["budgets"]) + " |", "|---|---|" + "---|" * len(mixture_cases[0]["budgets"])]
    for case in mixture_cases:
        for name in MIXTURE_ROWS:
            values = case["errors"][name]
            lines.append(f"| {case['process']} | {name} | " + " | ".join("n/a" if not np.isfinite(v) else f"{v:.3g}" for v in values) + " |")
    return "\n".join(lines) + "\n"


def main(root: Path, quick: bool = False, workers: int = 6) -> int:
    budgets = QUICK_BUDGETS if quick else BUDGETS
    widths = QUICK_WIDTHS if quick else WIDTHS
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    gaussian_jobs = [(process, width, objective, budgets) for process in setup.SCHEDULES for width in widths for objective in ("kl", "w2")]
    mixture_budgets = [b for b in budgets if b >= 16] or budgets
    mixture_jobs = [(process, mixture_budgets) for process in setup.SCHEDULES]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        gaussian_cases = list(pool.map(run_gaussian, gaussian_jobs, chunksize=1))
        mixture_cases = list(pool.map(run_mixture, mixture_jobs, chunksize=1))
    write_json(out / "adaptive.json", {"gaussian": gaussian_cases, "mixture": mixture_cases, "cloud": CLOUD, "cloud_seed": CLOUD_SEED}, digits=8, indent=None)
    print(f"step-size control: {len(gaussian_cases)} Gaussian cases and {len(mixture_cases)} mixture cases written")
    return tables(root, quick=quick)


def tables(root: Path, quick: bool = False) -> int:
    """Rebuild the table from the stored result file."""
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    stored = read_json(out / "adaptive.json")
    (out / "tables").mkdir(parents=True, exist_ok=True)
    (out / "tables" / "adaptive.md").write_text(table(stored["gaussian"], stored["mixture"]), encoding="utf-8", newline="\n")
    return 0
