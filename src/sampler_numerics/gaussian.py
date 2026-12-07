"""Exact moments of a sampler's output when the target is Gaussian.

For a Gaussian target the score is linear in x, so the sampling equation is
linear and one step of every method in `integrators` is an affine map of the
state and of its normal inputs,

    x_b = A x_a + b + sum_j B_j xi_j.

The coefficients A, b, B_j are read off the method's own step function by
evaluating it at a few points, so the recursion below is the recursion of the
implemented method and not a separate formula. The mean m and variance v of
the numerical solution then follow exactly:

    m_b = A m_a + b,    v_b = A^2 v_a + sum_j B_j^2.

Because the forward process acts on each coordinate in the same way, a
Gaussian target in any dimension splits along the eigenvectors of its
covariance into scalar problems of this kind, one for each eigenvalue. The
functions here accept arrays of means and variances and treat the entries as
independent scalar targets, which are carried through the recursion together.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

import numpy as np

from .integrators import Method
from .problems import ReverseProblem
from .schedules import Schedule
from .targets import GaussianMixture


def scalar_gaussian(mean: float, variance: float) -> GaussianMixture:
    """The one-dimensional target N(mean, variance); the variance may be zero."""
    return GaussianMixture([1.0], [[mean]], [[variance]], None, name=f"gaussian(mean={mean:g}, variance={variance:g})")


@dataclass
class DiagonalGaussian:
    """Independent Gaussian coordinates N(mean_i, variance_i) with a forward process.

    It offers the two members of a diffused target that the sampling equation
    uses, the schedule and the exact score of the marginal at time t,

        score_i(x, t) = -(x_i - alpha mean_i) / (alpha^2 variance_i + sigma^2).

    A zero variance is allowed; the score then exists for t > 0 only.
    """

    mean: np.ndarray
    variance: np.ndarray
    schedule: Schedule

    def score(self, x: np.ndarray, t: float) -> np.ndarray:
        alpha, sigma = float(self.schedule.alpha(t)), float(self.schedule.sigma(t))
        with np.errstate(divide="ignore", invalid="ignore"):
            return -(x - alpha * self.mean) / (alpha**2 * self.variance + sigma**2)


def exact_moments(mean, variance, schedule: Schedule, t: float):
    """Mean and variance of the forward marginal at time t."""
    alpha, sigma = float(schedule.alpha(t)), float(schedule.sigma(t))
    return alpha * mean, alpha**2 * variance + sigma**2


def affine_coefficients(method: Method, problem: ReverseProblem, t_a: float, t_b: float, d: int = 1):
    """Coefficients (A, b, B) of one step on d independent scalar Gaussian targets.

    A and b have shape (d,) and B has shape (J, d). The step is probed at the
    states 0 and 1 without noise and at the state 0 with one unit input.
    """
    J = method.noise_inputs
    x = np.zeros((2 + J, d))
    x[1] = 1.0
    xi = np.zeros((J, 2 + J, d))
    for j in range(J):
        xi[j, 2 + j] = 1.0
    out = method.step(problem, t_a, t_b, x, xi)
    return out[1] - out[0], out[0], out[2:] - out[0]


def _plain(value):
    value = np.asarray(value)
    return float(value) if value.ndim == 0 else value


def _excess(delta):
    """delta - log(1 + delta), by its power series when delta is small, to avoid cancellation."""
    delta = np.asarray(delta, dtype=float)
    small = np.abs(delta) < 1e-2
    d = np.where(small, delta, 0.0)
    series = d**2 * (0.5 - d / 3 + d**2 / 4 - d**3 / 5 + d**4 / 6 - d**5 / 7 + d**6 / 8 - d**7 / 9)
    with np.errstate(divide="ignore", invalid="ignore"):
        direct = delta - np.log1p(delta)
    return np.where(small, series, direct)


@dataclass
class GaussianResult:
    """Moments of the numerical solution at the end of the grid, with the exact ones.

    Each field is a number for one target and an array for several targets.
    """

    mean: np.ndarray
    variance: np.ndarray
    exact_mean: np.ndarray
    exact_variance: np.ndarray

    @property
    def mean_error(self):
        return self.mean - self.exact_mean

    @property
    def variance_error(self):
        return self.variance - self.exact_variance

    @property
    def second_moment_error(self):
        return (self.variance + self.mean**2) - (self.exact_variance + self.exact_mean**2)

    @property
    def wasserstein2(self):
        """Wasserstein-2 distance between the two Gaussian laws."""
        with np.errstate(divide="ignore", invalid="ignore"):
            roots = np.sqrt(self.variance) + np.sqrt(self.exact_variance)
            spread = np.where(roots > 0.0, np.asarray(self.variance_error) / roots, 0.0)
            return _plain(np.hypot(self.mean_error, spread))

    @property
    def kl(self):
        """Kullback-Leibler divergence of the numerical law from the exact law.

        With delta the relative error of the variance, it equals
        (delta - log(1 + delta) + mean_error^2 / exact_variance) / 2. It is
        infinite or undefined when one of the two variances is zero.
        """
        with np.errstate(divide="ignore", invalid="ignore"):
            delta = np.asarray(self.variance_error) / np.asarray(self.exact_variance)
            value = 0.5 * (_excess(delta) + np.asarray(self.mean_error) ** 2 / self.exact_variance)
        return _plain(value)

    def against(self, mean, variance) -> "GaussianResult":
        """The same numerical moments compared with another exact law, for example the target itself."""
        return replace(self, exact_mean=mean, exact_variance=variance)


def propagate(method: Method, schedule: Schedule, eta: float, grid: np.ndarray, mean, variance) -> GaussianResult:
    """Exact mean and variance of the method's output for the scalar targets N(mean, variance).

    `mean` and `variance` are numbers or arrays of equal shape; each entry is
    one scalar target. The recursion starts from the exact marginal at the
    first grid point, so the result contains the discretization error only.
    """
    scalar = np.ndim(mean) == 0 and np.ndim(variance) == 0
    mean_array, variance_array = np.broadcast_arrays(
        np.atleast_1d(np.asarray(mean, dtype=float)), np.atleast_1d(np.asarray(variance, dtype=float))
    )
    d = mean_array.size
    problem = ReverseProblem(DiagonalGaussian(mean_array, variance_array, schedule), eta)
    m, v = exact_moments(mean_array, variance_array, schedule, float(grid[0]))
    for n in range(len(grid) - 1):
        A, b, B = affine_coefficients(method, problem, float(grid[n]), float(grid[n + 1]), d)
        m = A * m + b
        v = A**2 * v + np.sum(B**2, axis=0)
    exact_m, exact_v = exact_moments(mean_array, variance_array, schedule, float(grid[-1]))
    if scalar:
        return GaussianResult(float(m[0]), float(v[0]), float(exact_m[0]), float(exact_v[0]))
    return GaussianResult(m, v, exact_m, exact_v)


def evaluations(method: Method, grid: np.ndarray) -> int:
    """Number of score evaluations the method uses on the grid."""
    return method.evaluations(grid)
