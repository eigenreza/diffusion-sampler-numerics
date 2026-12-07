"""Driving a one-step method with a given Brownian path.

The sampling equation runs backward in t and is driven by a Brownian motion
W on [t_end, t_start]. A path of W is stored through its increments on the
cells of a fine time grid. A method takes standard normal inputs, and
`Method.noise_parts` says which functional of W each input is: the integral
of a weight w(t) dW(t) over a part of the step, divided by its standard
deviation. On the fine grid this integral is the sum of w at the cell
midpoints times the increments, so two methods on two grids can be run on
the same path. The root mean square difference of their outputs is then a
strong error.

The fine grid must contain every time at which a part begins or ends. Two
inputs of one step then use disjoint cells and are independent.
"""

from __future__ import annotations

from typing import Iterable

import numpy as np

from .integrators import Method, integrate
from .problems import ReverseProblem

MERGE_TOLERANCE = 1e-9


class FineGrid:
    """A decreasing time grid t_0 > ... > t_M with the lengths and midpoints of its cells.

    Cell i is the interval [t_{i+1}, t_i]. Times are looked up with a
    tolerance, because a grid point computed in two ways can differ in the
    last digits.
    """

    def __init__(self, times: np.ndarray):
        self.times = np.asarray(times, dtype=float)
        if self.times.ndim != 1 or len(self.times) < 2 or np.any(np.diff(self.times) >= 0.0):
            raise ValueError("the fine grid must be a strictly decreasing array of times")
        self.lengths = self.times[:-1] - self.times[1:]
        self.midpoints = 0.5 * (self.times[:-1] + self.times[1:])
        self._ascending = self.times[::-1]
        self._tolerance = 2.0 * MERGE_TOLERANCE * (self.times[0] - self.times[-1])

    @property
    def cells(self) -> int:
        return len(self.lengths)

    def index(self, t: float) -> int:
        """Position of the time t in the grid; an error when t is not a grid point."""
        last = len(self.times) - 1
        k = int(np.searchsorted(self._ascending, t))
        candidates = [last - j for j in (k - 1, k) if 0 <= j <= last]
        best = min(candidates, key=lambda i: abs(self.times[i] - t))
        if abs(self.times[best] - t) > self._tolerance:
            raise ValueError(f"the time {t!r} is not a point of the fine grid")
        return best

    def halved(self) -> "FineGrid":
        """The grid made of every second point, with the last point kept."""
        times = self.times[::2]
        if self.cells % 2:
            times = np.append(times, self.times[-1])
        return FineGrid(times)


def part_times(method: Method, problem: ReverseProblem, grid: np.ndarray) -> np.ndarray:
    """Every time at which a noise part of the method begins or ends on the grid."""
    times = []
    for n in range(len(grid) - 1):
        for t_high, t_low, _ in method.noise_parts(problem, float(grid[n]), float(grid[n + 1])):
            times.extend((float(t_high), float(t_low)))
    return np.array(times)


def build_fine_grid(t_start: float, t_end: float, cells: int, extra_times: Iterable[float] = ()) -> FineGrid:
    """Uniform grid of `cells` cells on [t_end, t_start], refined by the extra times.

    Points closer to a kept point than 1e-9 of the interval are merged with
    it, so a time that is given twice with different rounding makes no cell.
    """
    span = t_start - t_end
    extra = np.asarray(list(extra_times), dtype=float)
    if extra.size and (extra.min() < t_end - MERGE_TOLERANCE * span or extra.max() > t_start + MERGE_TOLERANCE * span):
        raise ValueError("an extra time lies outside the interval of the fine grid")
    points = np.sort(np.concatenate([np.linspace(t_start, t_end, cells + 1), extra]))[::-1]
    interior = points[(points < t_start - MERGE_TOLERANCE * span) & (points > t_end + MERGE_TOLERANCE * span)]
    kept = [t_start]
    for t in interior:
        if kept[-1] - t > MERGE_TOLERANCE * span:
            kept.append(float(t))
    kept.append(t_end)
    return FineGrid(np.array(kept))


def draw_increments(rng: np.random.Generator, fine: FineGrid, shape: tuple) -> np.ndarray:
    """Independent Brownian increments on the cells, of shape (cells,) + shape."""
    scale = np.sqrt(fine.lengths).reshape((fine.cells,) + (1,) * len(shape))
    return rng.standard_normal((fine.cells,) + tuple(shape)) * scale


def halve_increments(increments: np.ndarray) -> np.ndarray:
    """Increments of the same path on the grid `FineGrid.halved`."""
    return np.add.reduceat(increments, np.arange(0, increments.shape[0], 2), axis=0)


def coupled_inputs(
    method: Method, problem: ReverseProblem, t_a: float, t_b: float, fine: FineGrid, increments: np.ndarray
) -> np.ndarray:
    """Normal inputs of the step from t_a to t_b on the path, of shape (J,) + increments.shape[1:].

    Input j is the sum over the fine cells of its part of w(t_mid) dW,
    divided by the root of the sum of w(t_mid)^2 dt. The weight is called
    once for each part, on the array of cell midpoints.
    """
    parts = method.noise_parts(problem, t_a, t_b)
    xi = np.empty((len(parts),) + increments.shape[1:])
    for j, (t_high, t_low, weight) in enumerate(parts):
        first, stop = fine.index(t_high), fine.index(t_low)
        if stop <= first:
            raise ValueError("a noise part must contain at least one fine cell")
        w = np.broadcast_to(np.asarray(weight(fine.midpoints[first:stop]), dtype=float), (stop - first,))
        norm = np.sqrt(np.sum(w**2 * fine.lengths[first:stop]))
        xi[j] = np.tensordot(w, increments[first:stop], axes=1) / norm
    return xi


def integrate_coupled(
    method: Method,
    problem: ReverseProblem,
    grid: np.ndarray,
    x_start: np.ndarray,
    fine: FineGrid,
    increments: np.ndarray,
) -> np.ndarray:
    """Final state of the method on the grid when it is driven by the given path."""

    def noise(n: int, inputs: int, shape: tuple) -> np.ndarray:
        return coupled_inputs(method, problem, float(grid[n]), float(grid[n + 1]), fine, increments)

    return integrate(method, problem, grid, x_start, noise)


def integrate_on_fine_grid(
    method: Method, problem: ReverseProblem, x_start: np.ndarray, fine: FineGrid, increments: np.ndarray
) -> np.ndarray:
    """Final state of a method with one plain input, stepped on every cell of the fine grid.

    The input of a cell is its increment divided by the root of its length.
    This is the reference solution of a strong error measurement.
    """
    if method.noise_inputs != 1:
        raise ValueError("the method on the fine grid must use one normal input per step")
    roots = np.sqrt(fine.lengths)

    def noise(n: int, inputs: int, shape: tuple) -> np.ndarray:
        return (increments[n] / roots[n])[None]

    return integrate(method, problem, fine.times, x_start, noise)
