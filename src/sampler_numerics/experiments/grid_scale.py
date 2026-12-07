"""The closed-form grid built for a wrong data scale, on Gaussian targets with one scale.

The closed-form grid of the first order exponential step takes the width s of
the data as its input. Here the grid is built for the width `factor * s` and
used on the target of width s. The error at the end of the grid is computed
exactly, for each forward process, value of eta, measure, target and budget
of `grid_optimisation`. The errors on the grid built for the right width
(`law`) and on the grid uniform in lambda (`L`) are stored next to it, so
that the loss and the remaining gain can be read from one file.

No grid is optimized here, so the run takes seconds.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from .. import optimal_grids
from ..integrators import ExponentialEuler
from ..reporting import write_json
from . import grid_optimisation, setup

METHOD = "exp-euler-data"

# The width that the grid is built for, divided by the width of the target.
FACTORS = [0.1, 0.25, 0.5, 2.0, 4.0, 10.0]


def grid_name(factor: float) -> str:
    """Name under which the errors of the grid built for `factor` times the width are stored."""
    return f"scale-times-{factor:g}"


def one_scale_targets() -> dict[str, tuple[str, float]]:
    """Name -> (role, width) of the Gaussian targets with one scale in the study of time grids."""
    found = {}
    for role, targets in (("fitting", grid_optimisation.FITTING), ("held-out", grid_optimisation.HELD_OUT)):
        for name, variances in targets.items():
            if len(variances) == 1:
                found[name] = (role, float(np.sqrt(variances[0])))
    return found


def run_case(process: str, eta: float, objective: str, target: str, role: str, width: float, budgets) -> dict:
    """Errors of the grids built for the wrong widths, the right width and of grid L, at each budget."""
    schedule = setup.SCHEDULES[process]
    t_start, t_end = schedule.T, setup.STOPPING_TIME[process]
    J = optimal_grids.GridObjective(ExponentialEuler("data"), schedule, eta, setup.TARGET_MEAN, np.array([width**2]), t_start, t_end, objective)
    errors: dict[str, list[float]] = {"L": [], "law": []}
    errors.update({grid_name(factor): [] for factor in FACTORS})
    for n in budgets:
        errors["L"].append(J.value_on(setup.grid("L", schedule, n, t_end)))
        errors["law"].append(J.value_on(optimal_grids.law_grid(schedule, eta, width, n, t_start, t_end)))
        for factor in FACTORS:
            errors[grid_name(factor)].append(J.value_on(optimal_grids.law_grid(schedule, eta, factor * width, n, t_start, t_end)))
    return {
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


def main(root: Path, quick: bool = False) -> int:
    budgets = grid_optimisation.QUICK_BUDGETS if quick else grid_optimisation.BUDGETS
    etas = grid_optimisation.METHODS[METHOD][1]
    cases = [
        run_case(process, eta, objective, target, role, width, budgets)
        for process in setup.SCHEDULES
        for eta in etas
        for objective in grid_optimisation.OBJECTIVES
        for target, (role, width) in one_scale_targets().items()
    ]
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    write_json(out / "scale_factor.json", {"factors": FACTORS, "cases": cases}, digits=8, indent=None)
    print(f"grids for a wrong scale: {len(cases)} cases written")
    return 0
