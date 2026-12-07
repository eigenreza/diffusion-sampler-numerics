"""Step-size control for the deterministic sampler (eta = 0) with an embedded pair.

The pair is Heun's method with its Euler predictor. One attempted step from
t_a to t_b computes

    x_E = x + D F(t_a, x),                     D = t_b - t_a,
    x_H = x + (D / 2) (F(t_a, x) + F(t_b, x_E)),

and the difference x_H - x_E estimates the local error of the Euler step.
The controller looks at the root mean square of that difference over the
population of samples, divided by a scale. The step is accepted when this
number is at most the tolerance, and the solution then advances with x_H.
After every attempt the step in lambda = log(alpha / sigma) is multiplied by

    min(grow, max(shrink, safety * (tolerance / error)^(1/2))).

All samples share one grid, so the output of a run is a time grid, and the
error of the sampler on that grid can be computed by the same exact tools
as for a fixed grid.

Score evaluations are counted as follows. An attempt needs F(t_a, x) and
F(t_b, x_E). After a rejected attempt F(t_a, x) is known, so the next
attempt costs one evaluation. After an accepted step the new point is x_H,
where F has not been evaluated, so the next attempt costs two.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

from .gaussian import DiagonalGaussian, affine_coefficients, exact_moments
from .integrators import EulerMaruyama, StochasticHeun
from .problems import ReverseProblem
from .schedules import Schedule


@dataclass(frozen=True)
class Controller:
    """Parameters of the elementary step-size controller."""

    tolerance: float
    safety: float = 0.9
    shrink: float = 0.2
    grow: float = 5.0

    def factor(self, error: float) -> float:
        if error <= 0.0:
            return self.grow
        return float(min(self.grow, max(self.shrink, self.safety * np.sqrt(self.tolerance / error))))


@dataclass
class AdaptiveRun:
    """Accepted grid of a controlled run, with its cost."""

    grid: np.ndarray
    evaluations: int
    accepted: int
    rejected: int


def controlled_grid(
    schedule: Schedule,
    attempt: Callable[[float, float], tuple[float, Callable[[], None]]],
    controller: Controller,
    t_start: float,
    t_end: float,
    first_step: float,
    max_attempts: int = 100_000,
) -> AdaptiveRun:
    """Run the controller from t_start down to t_end > 0.

    attempt(t_a, t_b) returns the scaled error of the step and a function
    that advances the state when the step is accepted. first_step is the
    first trial step in lambda.
    """
    lam, lam_end = float(schedule.lam(t_start)), float(schedule.lam(t_end))
    t = t_start
    grid = [t_start]
    h = first_step
    evaluations = accepted = rejected = 0
    fresh = True
    for _ in range(max_attempts):
        if lam >= lam_end:
            break
        last = lam + h >= lam_end - 1e-12 * abs(lam_end)
        t_next = t_end if last else float(schedule.t_from_lam(lam + h))
        error, advance = attempt(t, t_next)
        evaluations += 2 if fresh else 1
        if error <= controller.tolerance:
            advance()
            lam = lam_end if last else lam + h
            t = t_next
            grid.append(t)
            accepted += 1
            fresh = True
        else:
            rejected += 1
            fresh = False
        h = h * controller.factor(error)
    else:
        raise RuntimeError("the controller did not reach the end of the interval")
    return AdaptiveRun(np.array(grid), evaluations, accepted, rejected)


def gaussian_run(
    schedule: Schedule,
    mean,
    variance,
    t_start: float,
    t_end: float,
    controller: Controller,
    first_step: float,
    scale: str = "spread",
) -> AdaptiveRun:
    """Controlled run on a Gaussian target, with the population error computed exactly.

    For a Gaussian target both members of the pair are affine maps of the
    state, so the mean square of their difference follows from the mean and
    the variance of the numerical solution. scale: 'spread' divides the
    error by the standard deviation of the exact marginal at the end of the
    step, 'absolute' does not scale it. Several variances are treated as the
    eigendirections of one target.
    """
    mean, variance = np.broadcast_arrays(np.atleast_1d(np.asarray(mean, dtype=float)), np.atleast_1d(np.asarray(variance, dtype=float)))
    problem = ReverseProblem(DiagonalGaussian(mean, variance, schedule), 0.0)
    euler, heun = EulerMaruyama(), StochasticHeun()
    state = list(exact_moments(mean, variance, schedule, t_start))

    def attempt(t_a: float, t_b: float):
        A_e, b_e, _ = affine_coefficients(euler, problem, t_a, t_b, mean.size)
        A_h, b_h, _ = affine_coefficients(heun, problem, t_a, t_b, mean.size)
        m, v = state
        square = (A_h - A_e) ** 2 * v + ((A_h - A_e) * m + (b_h - b_e)) ** 2
        error = float(np.sqrt(np.mean(square)))
        if scale == "spread":
            error /= float(np.sqrt(np.mean(exact_moments(mean, variance, schedule, t_b)[1])))
        elif scale != "absolute":
            raise ValueError("scale must be 'spread' or 'absolute'")

        def advance():
            state[0], state[1] = A_h * m + b_h, A_h**2 * v

        return error, advance

    return controlled_grid(schedule, attempt, controller, t_start, t_end, first_step)


def sample_run(
    problem: ReverseProblem,
    x_start: np.ndarray,
    t_start: float,
    t_end: float,
    controller: Controller,
    first_step: float,
    scale: str = "spread",
) -> AdaptiveRun:
    """Controlled run on any target, with the population error taken over a cloud of samples.

    scale: 'spread' divides the error by the standard deviation of the cloud
    after the step, 'absolute' does not scale it.
    """
    if problem.eta != 0.0:
        raise ValueError("the embedded pair is used for eta = 0 only")
    state = [np.array(x_start, dtype=float)]

    def attempt(t_a: float, t_b: float):
        x = state[0]
        step = t_b - t_a
        slope = problem.drift(t_a, x)
        predictor = x + step * slope
        corrected = x + 0.5 * step * (slope + problem.drift(t_b, predictor))
        error = float(np.sqrt(np.mean((corrected - predictor) ** 2)))
        if scale == "spread":
            error /= float(np.std(corrected))
        elif scale != "absolute":
            raise ValueError("scale must be 'spread' or 'absolute'")

        def advance():
            state[0] = corrected

        return error, advance

    return controlled_grid(problem.schedule, attempt, controller, t_start, t_end, first_step)


def calibrate(
    run: Callable[[float], AdaptiveRun],
    budget: int,
    low: float = 1e-12,
    high: float = 1e3,
    iterations: int = 60,
    largest: float = 1e12,
) -> tuple[float, AdaptiveRun]:
    """Smallest tolerance found by bisection whose run uses at most `budget` evaluations.

    The number of evaluations is not monotone in the tolerance in general.
    The bisection treats it as if it were, and returns the run with the
    smallest tolerance among the feasible ones it visited. When the run at
    `high` exceeds the budget, `high` is multiplied by ten until the run
    fits or `largest` is passed.
    """

    def attempt(tolerance: float):
        try:
            result = run(tolerance)
        except RuntimeError:
            return None
        return result if result.evaluations <= budget else None

    best = None
    while high <= largest:
        result = attempt(high)
        if result is not None:
            best = (high, result)
            break
        low, high = high, 10.0 * high
    if best is None:
        raise RuntimeError("no tolerance in the range meets the budget")
    lo, hi = np.log(low), np.log(high)
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        tolerance = float(np.exp(mid))
        result = attempt(tolerance)
        if result is not None:
            if tolerance < best[0]:
                best = (tolerance, result)
            hi = mid
        else:
            lo = mid
    return best
