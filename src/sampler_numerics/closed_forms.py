"""Closed forms for a Gaussian target that the experiments are compared with.

Notation: the target is N(m, s^2); rho = sigma / alpha is the ratio of the
noise level to the signal level and lambda = -log(rho); a step has the size
h > 0 in lambda; c = 1 + eta^2; theta = arctan(rho / s). The sampler starts
from the exact marginal law at the first grid point and uses the exact score.
"""

from __future__ import annotations

import numpy as np

GOLDEN_RATIO = 0.5 * (1.0 + np.sqrt(5.0))

# Lower constant of the worst case over the width for the deterministic first
# order exponential step on a grid that ends at t = 0.
LOWER_CONSTANT = GOLDEN_RATIO ** (-2.5)


# Below this argument the two functions use their power series, which avoids
# the loss of digits in the closed expressions.
_SERIES_BELOW = 1e-2


def psi(x):
    """1 - x / (exp(x) - 1), which lies between x / 2 - x^2 / 12 and x / 2 for x >= 0; psi(0) = 0."""
    x = np.asarray(x, dtype=float)
    small = np.abs(x) < _SERIES_BELOW
    safe = np.where(small, 1.0, x)
    series = x / 2.0 - x**2 / 12.0 + x**4 / 720.0 - x**6 / 30240.0
    return np.where(small, series, 1.0 - safe / np.expm1(safe))


def lawson_euler_mean_error(mean: float, eta: float, lambda_range: float, steps: int) -> float:
    """Error of the mean of z = x / alpha for the first order Lawson scheme in data form at a point mass.

    The grid is uniform in lambda with the given number of steps over an
    interval of length lambda_range. The exact mean of z is the mean of the
    target at every time.
    """
    c = 1.0 + eta**2
    return float(-mean * (-np.expm1(-c * lambda_range)) * psi(c * lambda_range / steps))


def chi(x):
    """(x / 2) coth(x / 2) - 1, which lies between 0 and x^2 / 12; chi(0) = 0."""
    x = np.asarray(x, dtype=float)
    small = np.abs(x) < _SERIES_BELOW
    half = 0.5 * np.where(small, 1.0, x)
    series = x**2 / 12.0 - x**4 / 720.0 + x**6 / 30240.0
    return np.where(small, series, half / np.tanh(half) - 1.0)


def lawson_euler_variance_ratio(eta: float, lambda_range: float, steps: int) -> float:
    """Numerical variance over exact variance for the first order Lawson scheme in data form at a point mass."""
    return float(1.0 - (-np.expm1(-2.0 * eta**2 * lambda_range)) * psi(2.0 * eta**2 * lambda_range / steps))


def lawson_platen_mean_error(mean: float, eta: float, lambda_range: float, steps: int) -> float:
    """Error of the mean of z = x / alpha for the second order Lawson scheme in data form at a point mass.

    The grid is uniform in lambda with the given number of steps, each of
    which uses two score evaluations.
    """
    c = 1.0 + eta**2
    return float(mean * (-np.expm1(-c * lambda_range)) * chi(c * lambda_range / steps))


def lawson_platen_variance_ratio(eta: float, lambda_range: float, steps: int) -> float:
    """Numerical variance over exact variance for the second order Lawson scheme in data form at a point mass."""
    return float(1.0 + (-np.expm1(-2.0 * eta**2 * lambda_range)) * chi(eta**2 * lambda_range / steps))


def noise_form_step_factor(eta: float, h: float) -> float:
    """The factor a = 1 - eta^2 (exp(h) - 1) of the variance recursion of the noise form at a point mass."""
    return float(1.0 - eta**2 * np.expm1(h))


def noise_form_variance_ratio(eta: float, h: float, steps: int) -> float:
    """Numerical variance over exact variance for the first order exponential step in noise form at a point mass.

    The grid is uniform in lambda with step h, and the start is exact.
    """
    c = 1.0 + eta**2
    a = noise_form_step_factor(eta, h)
    return float(1.0 + c * np.expm1(h) / (2.0 - eta**2 * np.expm1(h)) * (1.0 - a ** (2 * steps)))


def noise_form_step_limit(eta: float) -> float:
    """Largest step in lambda for which the variance recursion of the noise form is stable."""
    return float(np.log1p(2.0 / eta**2))


def angle_increments(rho, width: float) -> np.ndarray:
    """Increments of theta = arctan(rho / s) along a decreasing sequence of rho."""
    theta = np.arctan2(np.asarray(rho, dtype=float), width)
    return theta[:-1] - theta[1:]


def deterministic_std_ratio(rho, width: float) -> float:
    """Numerical over exact standard deviation for the deterministic first order exponential step: the product of cos(Delta theta)."""
    return float(np.prod(np.cos(angle_increments(rho, width))))


def deterministic_w2_upper_bound(rho, width: float) -> float:
    """Upper bound (1/2) sum Delta_k min(s h_k / 2, rho_k - rho_{k+1}) of the Wasserstein-2 distance in z = x / alpha."""
    rho = np.asarray(rho, dtype=float)
    delta = angle_increments(rho, width)
    with np.errstate(divide="ignore"):
        h = np.log(rho[:-1]) - np.log(rho[1:])
    return float(0.5 * np.sum(delta * np.minimum(0.5 * width * h, rho[:-1] - rho[1:])))


def deterministic_w2_first_order_lower_bound(rho, width: float) -> float:
    """Lower bound s theta_0^2 / ((2 + pi^2 / 4) n) of the same distance on any grid with n steps that ends at rho = 0.

    theta_0 belongs to the first grid point. The bound follows from
    cos(x) <= exp(-x^2 / 2) and from the fixed sum theta_0 of the n angle
    increments, so no grid with n steps brings this error below order 1 / n.
    """
    rho = np.asarray(rho, dtype=float)
    theta = np.arctan2(float(rho[0]), width)
    return float(width * theta**2 / ((2.0 + np.pi**2 / 4.0) * (rho.size - 1)))


def deterministic_w2_lower_bound(rho, width: float) -> float:
    """Lower bound s (1 - cos(theta_{n-1})) of the Wasserstein-2 distance in z = x / alpha on a grid that ends at rho = 0.

    theta_{n-1} belongs to the last grid point before the end. The largest
    value over all widths is LOWER_CONSTANT times rho at that point.
    """
    theta = np.arctan2(float(np.asarray(rho, dtype=float)[-2]), width)
    return float(width * 2.0 * np.sin(0.5 * theta) ** 2)


def stochastic_variance_error(rho, width: float) -> float:
    """Relative error of the variance for the first order exponential step in data form with eta = 1.

    With u_k = sin(theta_k)^2 the error is minus the sum of
    (u_k - u_{k+1})^2 / u_k, divided by cos(theta_n)^2. It is never positive.
    """
    theta = np.arctan2(np.asarray(rho, dtype=float), width)
    u = np.sin(theta) ** 2
    return float(-np.sum((u[:-1] - u[1:]) ** 2 / u[:-1]) / np.cos(theta[-1]) ** 2)


def angle_bound_deterministic(h_max: float) -> float:
    """Bound (pi / 8) h_max of the relative error of the standard deviation, eta = 0, data form."""
    return float(np.pi / 8.0 * h_max)


def angle_bound_stochastic(h_max: float) -> float:
    """Bound 1 - exp(-2 h_max) of the relative error of the variance, eta = 1, data form."""
    return float(-np.expm1(-2.0 * h_max))
