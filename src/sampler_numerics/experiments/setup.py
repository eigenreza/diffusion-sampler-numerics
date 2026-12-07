"""Fixed settings shared by the experiments: forward processes, targets, grids, methods, budgets."""

from __future__ import annotations

import numpy as np

from .. import grids
from ..integrators import (
    AdditiveNoiseSRK2,
    EulerMaruyama,
    ExponentialEuler,
    ExponentialMidpoint,
    HeunMidpointNoise,
    LawsonEuler,
    LawsonPlaten2,
    Method,
    StochasticHeun,
)
from ..schedules import Schedule, VarianceExploding, VariancePreserving

SCHEDULES: dict[str, Schedule] = {"vp": VariancePreserving(), "ve": VarianceExploding()}

# Default stopping time for each forward process, in the time t.
STOPPING_TIME = {"vp": 1e-3, "ve": 2e-3}

# Stopping times of the study of the data end.
STOPPING_TIMES = {"vp": [1e-2, 1e-3, 1e-4, 1e-5], "ve": [2e-2, 2e-3, 2e-4, 2e-5]}

# Exponent beta in sigma(t) ~ t^beta at the data end.
NOISE_EXPONENT = {"vp": 0.5, "ve": 1.0}

# Width s of the data, from wide to a point mass.
DIAL = [1.0, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 0.0]

TARGET_MEAN = 1.0

ETAS = [0.0, 1.0]


def grid(name: str, schedule: Schedule, n_steps: int, t_end: float) -> np.ndarray:
    """One of the named grids with n_steps steps from schedule.T down to its end time.

    U0, G2, G3, G4 end at t = 0 and ignore t_end. Us, L, K end at t_end > 0.
    """
    T = schedule.T
    if name == "U0":
        return grids.uniform_time(n_steps, T, 0.0)
    if name in ("G2", "G3", "G4"):
        return grids.graded_time(n_steps, T, 0.0, float(name[1]))
    if name == "Us":
        return grids.uniform_time(n_steps, T, t_end)
    if name == "L":
        return grids.uniform_log_snr(schedule, n_steps, T, t_end)
    if name == "K":
        return grids.polynomial_in_noise(schedule, n_steps, T, t_end, 7.0)
    raise ValueError(f"unknown grid {name}")


GRIDS_TO_ZERO = ["U0", "G2", "G3", "G4"]
GRIDS_STOPPED = ["Us", "L", "K"]

# Exponent r of the grading t_k = T (1 - k / N)^r for the grids that end at zero.
GRADING = {"U0": 1, "G2": 2, "G3": 3, "G4": 4}


def methods(ends_at_zero: bool, eta: float) -> list[Method]:
    """The method variants that are run on a grid of the given kind.

    On a grid that ends at t = 0 the Heun-type methods take an Euler step
    last, and the Lawson schemes are left out because their step in lambda
    would be infinite. For eta = 0 the two Heun-type methods in t coincide,
    so one of them is run.
    """
    chosen: list[Method] = [EulerMaruyama(), ExponentialEuler("noise"), ExponentialEuler("data")]
    if not ends_at_zero:
        chosen += [LawsonEuler("noise"), LawsonEuler("data")]
    chosen += [StochasticHeun(euler_last=ends_at_zero), AdditiveNoiseSRK2(euler_last=ends_at_zero)]
    if eta > 0.0:
        chosen.append(HeunMidpointNoise(euler_last=ends_at_zero))
    chosen += [ExponentialMidpoint("noise"), ExponentialMidpoint("data")]
    if not ends_at_zero:
        chosen += [LawsonPlaten2("noise"), LawsonPlaten2("data")]
    return chosen


def steps_for(method: Method, budget: int) -> int:
    """Number of steps that a method takes with a budget of score evaluations."""
    return max(1, budget // method.evaluations_per_step)
