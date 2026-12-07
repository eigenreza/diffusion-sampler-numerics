"""Weak errors of every method on one-dimensional mixtures of shrinking width.

The targets are the two-mode mixtures M(s), with means -1 and 1, weights 0.3
and 0.7 and both components of standard deviation s on a dial, and the
mixture M-narrow of one wide and one narrow component. The weak errors of
eight test functions are computed by the backward recursion of `weak1d`,
without sampling, at budgets of score evaluations that double.

An error is kept only where halving the resolution of the recursion changes
it by at most one percent. The other entries are stored and marked.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .. import weak1d
from ..orders import observed_order
from ..reporting import read_json, write_json
from ..targets import GaussianMixture
from . import setup

BUDGETS = [2**k for k in range(3, 11)]
QUICK_BUDGETS = [8, 16, 32]
GRIDS = ["U0", "G2", "G4", "Us", "L"]
REDUCED_GRIDS = ["U0", "G4", "L"]
REDUCED_DIAL = [0.3, 0.03, 0.003, 0.0]
QUICK_DIAL = [0.3, 0.03]


def mixture(width: float) -> GaussianMixture:
    """M(s): means -1 and 1, weights 0.3 and 0.7, both components of standard deviation s."""
    return GaussianMixture.isotropic([0.3, 0.7], [[-1.0], [1.0]], [width, width], name=f"M({width:g})")


def narrow_mixture() -> GaussianMixture:
    """M-narrow: N(-1, 0.5^2) and N(1, 0.01^2) with equal weights."""
    return GaussianMixture.isotropic([0.5, 0.5], [[-1.0], [1.0]], [0.5, 0.01], name="M-narrow")


def target_of(name: str) -> GaussianMixture:
    return narrow_mixture() if name == "M-narrow" else mixture(float(name[2:-1]))


def run_case(job) -> dict:
    """Weak errors of one method on one grid family and one target, for all budgets."""
    process, eta, grid_name, target_name, method_index, budgets = job
    schedule = setup.SCHEDULES[process]
    ends_at_zero = grid_name in setup.GRIDS_TO_ZERO
    method = setup.methods(ends_at_zero, eta)[method_index]
    target = target_of(target_name)
    functions = weak1d.standard_test_functions()
    errors, coarse, trusted, outside, evaluations = [], [], [], [], []
    for budget in budgets:
        n = setup.steps_for(method, budget)
        grid = setup.grid(grid_name, schedule, n, setup.STOPPING_TIME[process])
        result = weak1d.weak_errors(method, target, schedule, eta, grid, functions)
        errors.append(result.error)
        coarse.append(result.error_coarse)
        trusted.append(result.trusted)
        outside.append(result.mass_outside)
        evaluations.append(method.evaluations(grid))
    return {
        "grid": grid_name,
        "target": target_name,
        "method": method.name,
        "order": method.order,
        "evaluations": evaluations,
        "error": np.array(errors),
        "error_coarse": np.array(coarse),
        "trusted": np.array(trusted),
        "mass_outside": outside,
    }


def jobs_for(process: str, eta: float, grid_names, target_names, budgets) -> list:
    jobs = []
    for grid_name in grid_names:
        count = len(setup.methods(grid_name in setup.GRIDS_TO_ZERO, eta))
        for target_name in target_names:
            if target_name == "M(0)" and grid_name in setup.GRIDS_TO_ZERO:
                continue  # the law at the last grid time is a pair of point masses; the recursion needs a density there
            for method_index in range(count):
                jobs.append((process, eta, grid_name, target_name, method_index, budgets))
    return jobs


def analyse(payload: dict) -> list[dict]:
    """Worst error over the dial and the test functions, with its observed order, for each grid and method."""
    budgets = payload["budgets"]
    groups: dict = {}
    for case in payload["cases"]:
        if case["target"] == "M-narrow":
            key = (case["grid"], case["method"], "M-narrow")
        else:
            key = (case["grid"], case["method"], "dial")
        groups.setdefault(key, []).append(case)
    rows = []
    for (grid_name, method, family), cases in groups.items():
        error = np.array([np.abs(np.array(c["error"], dtype=float)) for c in cases])  # targets x budgets x functions
        trusted = np.array([np.array(c["trusted"], dtype=bool) for c in cases])
        kept = np.where(trusted, error, -np.inf)
        worst = kept.reshape(len(cases), len(budgets), -1).transpose(1, 0, 2).reshape(len(budgets), -1).max(axis=1)
        share = trusted.transpose(1, 0, 2).reshape(len(budgets), -1).mean(axis=1)
        usable = np.isfinite(worst) & (share >= 0.5)
        row = {
            "grid": grid_name,
            "method": method,
            "family": family,
            "classical_order": cases[0]["order"],
            "worst_error": np.where(np.isfinite(worst), worst, np.nan),
            "trusted_share": share,
        }
        if usable.sum() >= 3:
            index = np.nonzero(usable)[0]
            index = index[index >= index[-1] - 5]
            fit = observed_order(np.array(budgets)[index], worst[index])
            p = cases[0]["order"]
            row.update(
                {
                    "order": fit.order,
                    "slope_min": fit.slope_min,
                    "slope_max": fit.slope_max,
                    "first_budget": fit.first_budget,
                    "last_budget": fit.last_budget,
                    "verdict": "keeps" if fit.slope_min >= p - 0.2 else "reduced",
                }
            )
            last = int(index[-1])
            flat = kept[:, last, :]
            t, f = np.unravel_index(int(np.argmax(flat)), flat.shape)
            row["attained_at"] = {"target": cases[t]["target"], "function": payload["functions"][f]}
        else:
            row["verdict"] = "too few trusted points"
        rows.append(row)
    return rows


def table(rows: list[dict], title: str) -> str:
    lines = [
        f"# {title}",
        "",
        "Each row gives the observed order of the worst trusted weak error over the targets of the family and the eight test functions.",
        "",
        "| family | grid | method | p | order | smallest slope | largest slope | verdict | attained at | trusted share at the last budget |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        where = row.get("attained_at")
        place = f"{where['target']}, {where['function']}" if where else "n/a"
        numbers = [f"{row[k]:.2f}" if k in row and np.isfinite(row[k]) else "n/a" for k in ("order", "slope_min", "slope_max")]
        lines.append(
            f"| {row['family']} | {row['grid']} | {row['method']} | {row['classical_order']} | "
            + " | ".join(numbers)
            + f" | {row['verdict']} | {place} | {row['trusted_share'][-1]:.2f} |"
        )
    return "\n".join(lines) + "\n"


def _key(case: dict) -> tuple:
    return case["grid"], case["target"], case["method"]


def main(root: Path, quick: bool = False, reduced: bool = False, workers: int = 7) -> int:
    """Run the cases that the result files do not hold yet, then write the tables.

    reduced: only the widths 0.3, 0.03, 0.003, 0 and the grids U0, G4, L. A
    later full run keeps those cases and adds the others.
    """
    budgets = QUICK_BUDGETS if quick else BUDGETS
    dial = QUICK_DIAL if quick else (REDUCED_DIAL if reduced else setup.DIAL)
    grid_names = ["U0", "L"] if quick else (REDUCED_GRIDS if reduced else GRIDS)
    target_names = [f"M({s:g})" for s in dial] + ["M-narrow"]
    out = Path(root) / "results" / "order"
    if quick:
        out = out / "quick"
    functions = list(weak1d.standard_test_functions())
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for process in setup.SCHEDULES:
            for eta in setup.ETAS:
                tag = f"{process}_eta{eta:g}"
                path = out / f"mixtures_{tag}.json"
                kept = []
                if path.exists():
                    previous = read_json(path)
                    if previous["budgets"] == list(budgets):
                        kept = previous["cases"]
                have = {_key(case) for case in kept}
                jobs = []
                for job in jobs_for(process, eta, grid_names, target_names, budgets):
                    method = setup.methods(job[2] in setup.GRIDS_TO_ZERO, eta)[job[4]]
                    if (job[2], job[3], method.name) not in have:
                        jobs.append(job)
                cases = kept + list(pool.map(run_case, jobs, chunksize=1))
                cases.sort(key=lambda case: (GRIDS.index(case["grid"]), case["target"], case["method"]))
                payload = {
                    "process": process,
                    "eta": eta,
                    "budgets": list(budgets),
                    "functions": functions,
                    "stopping_time": setup.STOPPING_TIME[process],
                    "cases": cases,
                }
                write_json(path, payload, digits=7, indent=None)
                print(f"mixtures: {process}, eta = {eta:g} written ({len(jobs)} new cases, {len(cases)} in all)", flush=True)
    return tables(root, quick)


def tables(root: Path, quick: bool = False) -> int:
    out = Path(root) / "results" / "order"
    if quick:
        out = out / "quick"
    summary = {}
    for process in setup.SCHEDULES:
        for eta in setup.ETAS:
            tag = f"{process}_eta{eta:g}"
            path = out / f"mixtures_{tag}.json"
            if not path.exists():
                continue
            rows = analyse(read_json(path))
            summary[tag] = rows
            text = table(rows, f"Mixtures, worst case, {process}, eta = {eta:g}")
            (out / "tables").mkdir(parents=True, exist_ok=True)
            (out / "tables" / f"mixtures_{tag}.md").write_text(text, encoding="utf-8", newline="\n")
    write_json(out / "mixture_orders.json", summary, digits=6, indent=None)
    return 0
