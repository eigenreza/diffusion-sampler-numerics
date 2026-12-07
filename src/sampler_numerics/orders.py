"""Observed orders of convergence from errors at doubling budgets.

A budget N is a number of steps or of score evaluations. For errors e_N at
budgets that double, the local slope between N and 2N is log2(|e_N| / |e_2N|).
The observed order on a range of budgets is the least-squares slope of
log|e| against log(1/N) on that range.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


def local_slopes(errors) -> np.ndarray:
    """log2(|e_N| / |e_2N|) for consecutive entries; the budgets must double."""
    e = np.abs(np.asarray(errors, dtype=float))
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.log2(e[:-1] / e[1:])


def fitting_range(errors, floor: float, doublings: int = 5) -> slice:
    """The last `doublings` doublings before the error reaches 100 times the floor.

    The floor is the size of rounding or resolution errors in the quantity.
    The range holds `doublings + 1` budgets when that many are available.
    """
    e = np.abs(np.asarray(errors, dtype=float))
    usable = np.nonzero(~(e > 100.0 * floor))[0]
    stop = int(usable[0]) if usable.size else len(e)
    return slice(max(0, stop - doublings - 1), stop)


@dataclass(frozen=True)
class ObservedOrder:
    """Fitted order on a range, with the extreme local slopes in that range.

    order is NaN when fewer than two budgets are usable or when the error
    changes sign in the range, in which case `sign_change` is true.
    """

    order: float
    slope_min: float
    slope_max: float
    first_budget: float
    last_budget: float
    sign_change: bool


def observed_order(budgets, errors, floor: float = 0.0, doublings: int = 5) -> ObservedOrder:
    """Observed order of signed errors at doubling budgets, on the range of `fitting_range`."""
    budgets = np.asarray(budgets, dtype=float)
    errors = np.asarray(errors, dtype=float)
    chosen = fitting_range(errors, floor, doublings)
    n, e = budgets[chosen], errors[chosen]
    nan = float("nan")
    if len(e) < 2 or not np.all(np.isfinite(e)):
        return ObservedOrder(nan, nan, nan, nan, nan, False)
    if np.any(e == 0.0) or np.any(np.sign(e) != np.sign(e[0])):
        return ObservedOrder(nan, nan, nan, float(n[0]), float(n[-1]), True)
    slopes = local_slopes(e)
    order = -np.polyfit(np.log(n), np.log(np.abs(e)), 1)[0]
    return ObservedOrder(float(order), float(slopes.min()), float(slopes.max()), float(n[0]), float(n[-1]), False)
