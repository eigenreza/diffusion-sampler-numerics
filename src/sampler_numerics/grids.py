"""Time grids for samplers.

A grid is a decreasing array t_0 > t_1 > ... > t_N of times of the forward
process. A sampler starts at t_0 (noise end) and stops at t_N (data end), so a
grid with N + 1 points gives N steps. The data end may be t_N = 0 or a small
positive stopping time.
"""

from __future__ import annotations

from typing import Callable

import numpy as np

from .schedules import Schedule


def uniform_time(n_steps: int, t_start: float, t_end: float = 0.0) -> np.ndarray:
    """Equal steps in the time t of the forward process."""
    return np.linspace(t_start, t_end, n_steps + 1)


def uniform_log_snr(schedule: Schedule, n_steps: int, t_start: float, t_end: float) -> np.ndarray:
    """Equal steps in lambda = log(alpha / sigma), which needs t_end > 0."""
    if t_end <= 0.0:
        raise ValueError("a grid uniform in lambda needs a positive stopping time")
    lam = np.linspace(schedule.lam(t_start), schedule.lam(t_end), n_steps + 1)
    return _pin_ends(schedule.t_from_lam(lam), t_start, t_end)


def polynomial_in_noise(
    schedule: Schedule, n_steps: int, t_start: float, t_end: float, rho: float = 7.0
) -> np.ndarray:
    """Equal steps in r^(1/rho), where r = sigma / alpha is the noise-to-signal ratio.

    With rho = 7 this is the schedule of Karras et al. (2022),

        r_i = (r_start^(1/rho) + (i / N) (r_end^(1/rho) - r_start^(1/rho)))^rho,

    and rho = 1 gives equal steps in r. The stopping time must be positive.
    """
    if t_end <= 0.0:
        raise ValueError("this grid needs a positive stopping time")
    r_start = np.exp(-schedule.lam(t_start))
    r_end = np.exp(-schedule.lam(t_end))
    u = np.linspace(0.0, 1.0, n_steps + 1)
    r = (r_start ** (1.0 / rho) + u * (r_end ** (1.0 / rho) - r_start ** (1.0 / rho))) ** rho
    return _pin_ends(schedule.t_from_lam(-np.log(r)), t_start, t_end)


def graded_time(n_steps: int, t_start: float, t_end: float = 0.0, exponent: float = 2.0) -> np.ndarray:
    """Steps that shrink toward the data end like a power of the step index.

    t_i = t_end + (t_start - t_end) (1 - i / N)^exponent. An exponent of one
    gives the uniform grid; a larger exponent puts more points near t_end.
    """
    u = np.linspace(0.0, 1.0, n_steps + 1)
    return t_end + (t_start - t_end) * (1.0 - u) ** exponent


def from_density(
    density: Callable[[np.ndarray], np.ndarray], n_steps: int, t_start: float, t_end: float, resolution: int = 20001
) -> np.ndarray:
    """Grid whose points equidistribute a positive density of grid points on [t_end, t_start].

    The density is integrated on a fine geometric mesh when t_end > 0 and on a
    fine uniform mesh otherwise, and the grid points are the times at which
    the integral reaches equal fractions of its total.
    """
    if t_end > 0.0:
        fine = np.geomspace(t_end, t_start, resolution)
    else:
        fine = np.linspace(t_end, t_start, resolution)
    values = np.asarray(density(fine), dtype=float)
    mass = np.concatenate([[0.0], np.cumsum(0.5 * (values[1:] + values[:-1]) * np.diff(fine))])
    targets = np.linspace(mass[-1], 0.0, n_steps + 1)
    return _pin_ends(np.interp(targets, mass, fine), t_start, t_end)


def _pin_ends(grid: np.ndarray, t_start: float, t_end: float) -> np.ndarray:
    grid = np.array(grid, dtype=float)
    grid[0], grid[-1] = t_start, t_end
    return grid
