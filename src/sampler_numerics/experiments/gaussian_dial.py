"""Exact errors of every method on Gaussian targets of shrinking width.

The target is N(1, s^2) with the width s on a dial from 1 down to 0. For each
forward process, each noise level eta, each grid family and each method, the
mean and variance of the output are computed exactly by `gaussian.propagate`
at budgets of score evaluations that double. There is no sampling.

Two result files are written per forward process and noise level:

- `dial_<process>_eta<eta>.json`: the seven grid families at the default
  stopping time;
- `stopping_<process>_eta<eta>.json`: the two grids `L` and `Us` at four
  stopping times.

Each case stores, per budget and per width, the signed errors of the mean,
the variance and the second moment, the Wasserstein-2 distance and the
Kullback-Leibler divergence against the exact marginal at the last grid time,
and the Wasserstein-2 distance and second-moment error against the target at
time zero.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .. import gaussian
from ..reporting import write_json
from . import setup

BUDGETS = [2**k for k in range(3, 15)]
QUICK_BUDGETS = [2**k for k in range(3, 8)]


def run_case(process: str, eta: float, grid_name: str, t_end: float, method, budgets) -> dict:
    """Errors of one method on one grid family, for all budgets and all widths."""
    schedule = setup.SCHEDULES[process]
    widths = np.array(setup.DIAL)
    means = np.full_like(widths, setup.TARGET_MEAN)
    rows = {
        name: []
        for name in (
            "mean_error",
            "variance_error",
            "second_moment_error",
            "w2",
            "kl",
            "w2_to_target",
            "second_moment_error_to_target",
        )
    }
    steps, evaluations = [], []
    for budget in budgets:
        n = setup.steps_for(method, budget)
        time_grid = setup.grid(grid_name, schedule, n, t_end)
        result = gaussian.propagate(method, schedule, eta, time_grid, means, widths**2)
        to_target = result.against(means, widths**2)
        steps.append(n)
        evaluations.append(method.evaluations(time_grid))
        rows["mean_error"].append(result.mean_error)
        rows["variance_error"].append(result.variance_error)
        rows["second_moment_error"].append(result.second_moment_error)
        rows["w2"].append(result.wasserstein2)
        rows["kl"].append(result.kl)
        rows["w2_to_target"].append(to_target.wasserstein2)
        rows["second_moment_error_to_target"].append(to_target.second_moment_error)
    case = {
        "grid": grid_name,
        "method": method.name,
        "order": method.order,
        "end_time": 0.0 if grid_name in setup.GRIDS_TO_ZERO else t_end,
        "steps": steps,
        "evaluations": evaluations,
    }
    case.update({name: np.array(values) for name, values in rows.items()})
    return case


def header(process: str, eta: float, budgets) -> dict:
    return {
        "process": process,
        "eta": eta,
        "widths": setup.DIAL,
        "target_mean": setup.TARGET_MEAN,
        "budgets": list(budgets),
        "noise_exponent": setup.NOISE_EXPONENT[process],
    }


def run_pair(job) -> str:
    """Write the two result files of one forward process and one noise level."""
    out, process, eta, budgets = job
    schedule = setup.SCHEDULES[process]
    cases = []
    for grid_name in setup.GRIDS_TO_ZERO + setup.GRIDS_STOPPED:
        ends_at_zero = grid_name in setup.GRIDS_TO_ZERO
        for method in setup.methods(ends_at_zero, eta):
            cases.append(run_case(process, eta, grid_name, setup.STOPPING_TIME[process], method, budgets))
    payload = header(process, eta, budgets)
    payload["stopping_time"] = setup.STOPPING_TIME[process]
    payload["cases"] = cases
    write_json(Path(out) / f"dial_{process}_eta{eta:g}.json", payload, digits=7, indent=None)

    cases = []
    for t_end in setup.STOPPING_TIMES[process]:
        for grid_name in ("L", "Us"):
            for method in setup.methods(False, eta):
                case = run_case(process, eta, grid_name, t_end, method, budgets)
                case["lambda_range"] = float(schedule.lam(t_end) - schedule.lam(schedule.T))
                cases.append(case)
    payload = header(process, eta, budgets)
    payload["stopping_times"] = setup.STOPPING_TIMES[process]
    payload["cases"] = cases
    write_json(Path(out) / f"stopping_{process}_eta{eta:g}.json", payload, digits=7, indent=None)
    return f"gaussian dial: {process}, eta = {eta:g} written"


def main(root: Path, quick: bool = False) -> int:
    budgets = QUICK_BUDGETS if quick else BUDGETS
    out = Path(root) / "results" / "order"
    if quick:
        out = out / "quick"
    jobs = [(str(out), process, eta, budgets) for process in setup.SCHEDULES for eta in setup.ETAS]
    with ProcessPoolExecutor(max_workers=min(4, len(jobs))) as pool:
        for message in pool.map(run_pair, jobs):
            print(message)
    return 0
