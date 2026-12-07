"""Exact optimal grids on Gaussian targets with one scale, as a reference for the numerical optimum.

For the first order exponential step on a Gaussian with one scale the optimal
grid is known without a numerical optimization in two cases. For eta = 0 it
is the grid uniform in the angle theta = arctan(rho / s). For eta = 1 it is
the grid whose ratios of sin(theta) satisfy a recursion, found by bisection.
The error on these grids is stored for each forward process, measure, target
and budget of `grid_optimisation`, next to the error on the closed-form grid
(`law`). For eta = 0 the two grids are the same.

For eta = 1 the file also holds the two numbers of the bound that compares
the grid uniform in sin(theta) with the optimal grid. With
L = sin(theta_0) - sin(theta_n), the bound holds for more than
`threshold = 2 L / sin(theta_n)` steps, and its factor for n steps is
`(1 - threshold / n)^(-2)`.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from .. import optimal_grids
from ..integrators import ExponentialEuler
from ..reporting import write_json
from . import grid_optimisation, grid_scale, setup

METHOD = grid_scale.METHOD
ETAS = [0.0, 1.0]


def near_optimality(schedule, width: float, t_start: float, t_end: float, budgets) -> dict:
    """Threshold on the number of steps and factor of the bound for the grid uniform in sin(theta)."""
    sines = np.sin(optimal_grids.angle(schedule, np.array([t_start, t_end]), width))
    threshold = float(2.0 * (sines[0] - sines[1]) / sines[1])
    factors = [float((1.0 - threshold / n) ** -2) if n > threshold else float("nan") for n in budgets]
    return {"threshold": threshold, "factor": factors}


def run_case(process: str, eta: float, objective: str, target: str, role: str, width: float, budgets) -> dict:
    """Errors on the exact optimal grid and on the closed-form grid, at each budget."""
    schedule = setup.SCHEDULES[process]
    t_start, t_end = schedule.T, setup.STOPPING_TIME[process]
    J = optimal_grids.GridObjective(ExponentialEuler("data"), schedule, eta, setup.TARGET_MEAN, np.array([width**2]), t_start, t_end, objective)
    errors: dict[str, list[float]] = {"optimum": [], "law": []}
    for n in budgets:
        closed = optimal_grids.law_grid(schedule, eta, width, n, t_start, t_end)
        best = closed if eta == 0.0 else optimal_grids.reverse_equation_optimal_grid(schedule, width, n, t_start, t_end)
        errors["law"].append(J.value_on(closed))
        errors["optimum"].append(J.value_on(best))
    out = {
        "process": process,
        "method": METHOD,
        "eta": eta,
        "objective": objective,
        "target": target,
        "role": role,
        "variances": [width**2],
        "budgets": list(budgets),
        "errors": errors,
    }
    if eta == 1.0:
        out["near_optimality"] = near_optimality(schedule, width, t_start, t_end, budgets)
    return out


def main(root: Path, quick: bool = False) -> int:
    budgets = grid_optimisation.QUICK_BUDGETS if quick else grid_optimisation.BUDGETS
    cases = [
        run_case(process, eta, objective, target, role, width, budgets)
        for process in setup.SCHEDULES
        for eta in ETAS
        for objective in grid_optimisation.OBJECTIVES
        for target, (role, width) in grid_scale.one_scale_targets().items()
    ]
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    write_json(out / "exact_optimum.json", {"cases": cases}, digits=8, indent=None)
    print(f"exact optimal grids: {len(cases)} cases written")
    return 0
