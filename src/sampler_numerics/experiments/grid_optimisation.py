"""Grids for a fixed number of score evaluations on Gaussian targets.

For each forward process, method, noise level eta, objective and target, the
error at the end of the grid is computed exactly for

- the grid uniform in t (`Us`), uniform in lambda (`L`) and polynomial in the
  noise-to-signal ratio with exponent 7 (`K`);
- the closed-form grid derived for the first order exponential step
  (`law`), built from the covariance of the target only;
- for a target with one scale and eta > 0, and for every target with several
  scales, grids of the tangent family: with the scale computed from the
  traces of the covariance and of its inverse (`tangent-traces`), and with
  the best scale found numerically (`tangent-best`);
- for a target with several scales, the one-scale law with the scale from the
  traces (`law-one-scale`);
- the grid optimized numerically for this target (`optimised`), for budgets
  up to 64;
- the grids optimized for the two fitting targets, used unchanged on the
  other targets (`fitted-on-...`).

The fitting targets are G(0.3) and G(0.03). All other targets are held out.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy import optimize

from .. import optimal_grids
from ..integrators import ExponentialEuler, ExponentialMidpoint
from ..reporting import write_json
from . import setup

BUDGETS = [8, 16, 32, 64, 128, 256, 512, 1024]
OPTIMISED_BUDGETS = [8, 16, 32, 64]
QUICK_BUDGETS = [8, 16, 32]
QUICK_OPTIMISED_BUDGETS = [8, 16]

METHODS = {
    "exp-euler-data": (lambda: ExponentialEuler("data"), [0.0, 0.5, 1.0]),
    "exp-midpoint-data": (lambda: ExponentialMidpoint("data"), [0.0, 1.0]),
}
OBJECTIVES = ["kl", "w2"]

FITTING = {"G(0.3)": [0.3**2], "G(0.03)": [0.03**2]}
HELD_OUT = {
    "G(0.2)": [0.2**2],
    "G(0.05)": [0.05**2],
    "G(0.02)": [0.02**2],
    "G(0.005)": [0.005**2],
    "spectrum": list(np.geomspace(1e-3, 0.25, 10)),
    "two-scale": [0.5**2] * 5 + [0.01**2] * 5,
}


def _objective(job) -> optimal_grids.GridObjective:
    schedule = setup.SCHEDULES[job["process"]]
    method = METHODS[job["method"]][0]()
    return optimal_grids.GridObjective(
        method, schedule, job["eta"], setup.TARGET_MEAN, np.array(job["variances"]), schedule.T, setup.STOPPING_TIME[job["process"]], job["objective"]
    )


def _best_tangent(J, schedule, n, t_start, t_end):
    """Scale of the tangent family with the smallest objective, by a scan and a bounded search."""

    def value(log_gamma):
        return J.value_on(optimal_grids.tangent_grid(schedule, 10.0**log_gamma, n, t_start, t_end))

    scan = np.linspace(-7.0, 1.0, 33)
    values = [value(u) for u in scan]
    i = int(np.argmin(values))
    lo, hi = scan[max(i - 1, 0)], scan[min(i + 1, len(scan) - 1)]
    found = optimize.minimize_scalar(value, bounds=(lo, hi), method="bounded", options={"xatol": 1e-4})
    if found.fun < values[i]:
        return 10.0 ** float(found.x), float(found.fun)
    return 10.0 ** float(scan[i]), float(values[i])


def run_job(job) -> dict:
    """All grids for one method, noise level, objective and target."""
    process, eta = job["process"], job["eta"]
    schedule = setup.SCHEDULES[process]
    t_start, t_end = schedule.T, setup.STOPPING_TIME[process]
    J = _objective(job)
    variances = np.array(job["variances"])
    one_scale = len(variances) == 1
    trace_scale = optimal_grids.tangent_scale_from_traces(variances)
    per_step = J.method.evaluations_per_step

    def law(n):
        if one_scale:
            return optimal_grids.law_grid(schedule, eta, float(np.sqrt(variances[0])), n, t_start, t_end)
        return optimal_grids.spectrum_law_grid(schedule, eta, variances, n, t_start, t_end, job["objective"])

    errors = {name: [] for name in ("Us", "L", "K", "law")}
    if not one_scale:
        errors["law-one-scale"] = []
    if not one_scale or eta > 0.0:
        errors["tangent-traces"] = []
        errors["tangent-best"] = []
    for name in job["fitted"]:
        errors[f"fitted-on-{name}"] = []
    errors["optimised"] = []
    best_gamma, optimised = [], {}
    for budget in job["budgets"]:
        n = max(1, budget // per_step)
        for name in ("Us", "L", "K"):
            errors[name].append(J.value_on(setup.grid(name, schedule, n, t_end)))
        law_grid = law(n)
        errors["law"].append(J.value_on(law_grid))
        if "law-one-scale" in errors:
            errors["law-one-scale"].append(J.value_on(optimal_grids.law_grid(schedule, eta, float(np.sqrt(trace_scale)), n, t_start, t_end)))
        if "tangent-traces" in errors:
            errors["tangent-traces"].append(J.value_on(optimal_grids.tangent_grid(schedule, trace_scale, n, t_start, t_end)))
            gamma, value = _best_tangent(J, schedule, n, t_start, t_end)
            errors["tangent-best"].append(value)
            best_gamma.append(gamma)
        for name, fitted in job["fitted"].items():
            steps = fitted.get(str(budget))
            errors[f"fitted-on-{name}"].append(J.value(np.array(steps)) if steps is not None else float("nan"))
        if budget in job["optimised_budgets"] and n >= 2:
            starts = {
                "L": J.steps_of(setup.grid("L", schedule, n, t_end)),
                "Us": J.steps_of(setup.grid("Us", schedule, n, t_end)),
                "law": J.steps_of(law_grid),
            }
            found = optimal_grids.optimise(J, starts)
            steps = found["steps"]
            value, gradient = J.step_gradient(steps)
            local = J.weighted_contributions(steps)
            law_local = J.weighted_contributions(J.steps_of(law_grid))
            free = steps > 2e-4 * J.lam_range / n
            optimised[str(budget)] = {
                "steps": steps,
                "value": value,
                "best_start": found["best"],
                "values_by_start": found["values"],
                "iterations": found["iterations"],
                "projected_gradient_converged": found["projected_gradient_converged"],
                "relative_spread_of_starts": found["relative_spread"],
                "steps_at_lower_bound": int(np.sum(~free)),
                "gradient_spread": float((gradient[free].max() - gradient[free].min()) * (J.lam_range / n) / max(value, 1e-300)),
                "local_contributions": local,
                "local_variation": float(np.std(local) / abs(np.mean(local))),
                "local_variation_law": float(np.std(law_local) / abs(np.mean(law_local))),
                "law_steps": J.steps_of(law_grid),
            }
            errors["optimised"].append(value)
        else:
            errors["optimised"].append(float("nan"))
    out = {key: job[key] for key in ("process", "method", "eta", "objective", "target", "role", "variances", "budgets")}
    out.update(
        {
            "classical_order": J.method.order,
            "errors": errors,
            "optimised": optimised,
            "tangent_best_scale": best_gamma,
            "tangent_trace_scale": trace_scale,
            "lambda_range": J.lam_range,
        }
    )
    return out


def run_time_variable(job) -> dict:
    """The same projected gradient iteration in the two variables, from the grid uniform in t."""
    schedule = setup.SCHEDULES[job["process"]]
    J = _objective(job)
    n = job["steps"]
    start = setup.grid("Us", schedule, n, setup.STOPPING_TIME[job["process"]])
    in_time = optimal_grids.projected_gradient(J, -np.diff(start), variable="time")
    in_lambda = optimal_grids.projected_gradient(J, J.steps_of(start))
    out = {key: job[key] for key in ("process", "method", "eta", "objective", "target", "variances", "steps")}
    out.update(
        {
            "time": {"value": in_time.value, "iterations": in_time.iterations, "converged": in_time.converged, "history": in_time.history},
            "lambda": {"value": in_lambda.value, "iterations": in_lambda.iterations, "converged": in_lambda.converged, "history": in_lambda.history},
        }
    )
    return out


def _jobs(targets: dict, role: str, budgets, optimised_budgets, fitted_by_case: dict | None = None) -> list[dict]:
    jobs = []
    for process in setup.SCHEDULES:
        for method, (_, etas) in METHODS.items():
            for eta in etas:
                for objective in OBJECTIVES:
                    for target, variances in targets.items():
                        case = (process, method, eta, objective)
                        jobs.append(
                            {
                                "process": process,
                                "method": method,
                                "eta": eta,
                                "objective": objective,
                                "target": target,
                                "role": role,
                                "variances": list(variances),
                                "budgets": list(budgets),
                                "optimised_budgets": list(optimised_budgets),
                                "fitted": {} if fitted_by_case is None else fitted_by_case[case],
                            }
                        )
    return jobs


def main(root: Path, quick: bool = False, workers: int = 6) -> int:
    budgets = QUICK_BUDGETS if quick else BUDGETS
    optimised_budgets = QUICK_OPTIMISED_BUDGETS if quick else OPTIMISED_BUDGETS
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    with ProcessPoolExecutor(max_workers=workers) as pool:
        fitting = list(pool.map(run_job, _jobs(FITTING, "fitting", budgets, optimised_budgets)))
        fitted_by_case: dict = {}
        for result in fitting:
            case = (result["process"], result["method"], result["eta"], result["objective"])
            fitted_by_case.setdefault(case, {})[result["target"]] = {b: list(v["steps"]) for b, v in result["optimised"].items()}
        held_out = list(pool.map(run_job, _jobs(HELD_OUT, "held-out", budgets, optimised_budgets, fitted_by_case)))
        time_jobs = [
            {"process": process, "method": "exp-euler-data", "eta": eta, "objective": "kl", "target": target, "variances": variances, "steps": steps}
            for process in setup.SCHEDULES
            for eta in (0.0, 1.0)
            for target, variances in FITTING.items()
            for steps in ((16,) if quick else (16, 64))
        ]
        in_time = list(pool.map(run_time_variable, time_jobs))
    for process in setup.SCHEDULES:
        cases = [r for r in fitting + held_out if r["process"] == process]
        write_json(out / f"grids_{process}.json", {"process": process, "stopping_time": setup.STOPPING_TIME[process], "cases": cases}, digits=8, indent=None)
    write_json(out / "time_variable.json", {"cases": in_time}, digits=8, indent=None)
    print(f"grid optimization: {len(fitting) + len(held_out)} cases written")
    return 0
