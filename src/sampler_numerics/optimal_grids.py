"""Time grids that minimize the error of a sampler on a Gaussian target.

The target is a Gaussian whose covariance has the eigenvalues s_i^2. Along
each eigendirection the sampler acts on a scalar Gaussian, and the exact
mean and variance of its output follow from the recursion of `gaussian`.
The grid has fixed ends t_start > t_end > 0 and N steps. It is described by
its values of lambda = log(alpha / sigma), which increase from the noise end
to the data end, or by the N positive steps in lambda, which sum to the
range Lambda = lambda(t_end) - lambda(t_start).

Three kinds of grids are built here.

- Closed forms. With rho = sigma / alpha and the angle theta = arctan(rho / s),
  the first order exponential step in data form multiplies the standard
  deviation of a scalar Gaussian of width s by cos(theta_a - theta_b) when
  eta = 0. For a general eta the leading term of the relative error of the
  variance at the end of the grid is

      -(1 + eta^2)^2  sum_k  (cos theta_k / cos theta_end)^(2 eta^2)  (theta_k - theta_{k+1})^2.

  The sum is smallest, to leading order, on the grid with equal increments of
  G(theta) = int_0^theta cos(u)^(eta^2) du (`law_grid`). For eta = 0 that is
  the grid uniform in theta, for eta = 1 the grid uniform in sin(theta).
- Several scales. The error is a sum over the eigendirections, and the
  density of grid points solves a fixed-point equation (`spectrum_law_grid`).
- Numerical optima. The objective is minimized over the simplex of steps by
  a projected gradient method. The gradient comes from the adjoint of the
  moment recursion (`GridObjective.value_and_gradient`).
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import optimize, special

from .gaussian import DiagonalGaussian, _excess, affine_coefficients, exact_moments
from .integrators import ExponentialEuler, ExponentialMidpoint, Method
from .problems import ReverseProblem
from .schedules import Schedule

# ----------------------------------------------------------------------------
# Closed-form grids
# ----------------------------------------------------------------------------


def angle(schedule: Schedule, t, scale: float):
    """theta = arctan(rho / scale) with rho = sigma(t) / alpha(t)."""
    return np.arctan2(np.exp(-np.asarray(schedule.lam(t), dtype=float)), scale)


def cos_power_integral(theta, power: float):
    """G(theta) = int_0^theta cos(u)^power du for 0 <= theta <= pi / 2."""
    theta = np.asarray(theta, dtype=float)
    if power == 0.0:
        return theta
    if power == 1.0:
        return np.sin(theta)
    a, b = 0.5, 0.5 * (power + 1.0)
    return 0.5 * special.beta(a, b) * special.betainc(a, b, np.sin(theta) ** 2)


def inverse_cos_power_integral(value, power: float):
    """The angle theta in [0, pi / 2] with G(theta) = value."""
    value = np.asarray(value, dtype=float)
    if power == 0.0:
        return value
    if power == 1.0:
        return np.arcsin(np.clip(value, 0.0, 1.0))
    a, b = 0.5, 0.5 * (power + 1.0)
    x = special.betaincinv(a, b, np.clip(2.0 * value / special.beta(a, b), 0.0, 1.0))
    return np.arcsin(np.sqrt(x))


def _times_from_ratio(schedule: Schedule, rho: np.ndarray, t_start: float, t_end: float) -> np.ndarray:
    grid = np.array(schedule.t_from_lam(-np.log(rho)), dtype=float)
    grid[0], grid[-1] = t_start, t_end
    return grid


def law_grid(schedule: Schedule, eta: float, scale: float, n_steps: int, t_start: float, t_end: float) -> np.ndarray:
    """Grid with equal increments of G(theta), theta = arctan(rho / scale), power eta^2.

    It is the leading-order optimal grid for the first order exponential step
    in data form on a Gaussian of width `scale`, which must be positive.
    """
    if scale <= 0.0:
        raise ValueError("the scale of the data must be positive")
    power = eta**2
    ends = cos_power_integral(angle(schedule, np.array([t_start, t_end]), scale), power)
    theta = inverse_cos_power_integral(np.linspace(ends[0], ends[1], n_steps + 1), power)
    return _times_from_ratio(schedule, scale * np.tan(theta), t_start, t_end)


def stationary_ratios(first: float, n_steps: int) -> np.ndarray | None:
    """Ratios r_k = sin(theta_{k+1}) / sin(theta_k) with r_k^4 = 2 r_{k-1}^2 - 1, from the first one.

    These are the ratios of a stationary grid of the first order exponential
    step with eta = 1 on a Gaussian with one scale. The result is None when a
    ratio would not be positive.
    """
    ratios = np.empty(n_steps)
    ratios[0] = first
    for k in range(1, n_steps):
        inner = 2.0 * ratios[k - 1] ** 2 - 1.0
        if inner <= 0.0:
            return None
        ratios[k] = inner**0.25
    return ratios


def reverse_equation_optimal_grid(schedule: Schedule, scale: float, n_steps: int, t_start: float, t_end: float, iterations: int = 200) -> np.ndarray:
    """The optimal grid of the first order exponential step with eta = 1 on a Gaussian of width `scale`.

    The grid is the only one whose ratios satisfy the relation of
    `stationary_ratios` and whose end points are the given ones. The product
    of the ratios increases with the first ratio, which is found by bisection.
    """
    if scale <= 0.0:
        raise ValueError("the scale of the data must be positive")
    sines = np.sin(angle(schedule, np.array([t_start, t_end]), scale))
    target = np.log(sines[1] / sines[0])
    low, high = 0.0, 1.0
    for _ in range(iterations):
        middle = 0.5 * (low + high)
        ratios = stationary_ratios(middle, n_steps)
        if ratios is None or np.sum(np.log(ratios)) < target:
            low = middle
        else:
            high = middle
    ratios = stationary_ratios(high, n_steps)
    u = sines[0] * np.concatenate([[1.0], np.cumprod(ratios)])
    return _times_from_ratio(schedule, scale * u / np.sqrt(1.0 - u**2), t_start, t_end)


def tangent_grid(schedule: Schedule, gamma: float, n_steps: int, t_start: float, t_end: float) -> np.ndarray:
    """Grid uniform in arctan(rho / sqrt(gamma)): the tangent family with scale gamma."""
    return law_grid(schedule, 0.0, float(np.sqrt(gamma)), n_steps, t_start, t_end)


def tangent_scale_from_traces(variances) -> float:
    """sqrt(tr(Sigma) / tr(Sigma^-1)) for the eigenvalues of a covariance Sigma."""
    variances = np.asarray(variances, dtype=float)
    return float(np.sqrt(np.sum(variances) / np.sum(1.0 / variances)))


def leading_error_density(schedule: Schedule, eta: float, variances, lam: np.ndarray, t_end: float) -> np.ndarray:
    """g_i(lambda) such that the relative variance error of direction i is, to leading order,

        -(1 + eta^2)^2 (1 / N) int g_i(lambda) / n(lambda) d lambda

    on a grid with N steps and density n of grid points per unit lambda
    (n integrates to one). Shape (directions, len(lam)).
    """
    scales = np.sqrt(np.asarray(variances, dtype=float))[:, None]
    rho = np.exp(-lam)[None, :]
    rho_end = float(np.exp(-schedule.lam(t_end)))
    cos2 = scales**2 / (scales**2 + rho**2)
    sin2 = rho**2 / (scales**2 + rho**2)
    cos2_end = scales**2 / (scales**2 + rho_end**2)
    return (cos2 / cos2_end) ** (eta**2) * sin2 * cos2


def spectrum_law_grid(
    schedule: Schedule,
    eta: float,
    variances,
    n_steps: int,
    t_start: float,
    t_end: float,
    objective: str = "kl",
    resolution: int = 8001,
    iterations: int = 500,
) -> np.ndarray:
    """Leading-order optimal grid for a Gaussian with several scales.

    The leading term of the objective is sum_i w_i D_i^2 with
    D_i = int g_i / n d lambda, where w_i = 1 for the Kullback-Leibler
    divergence and w_i is the exact variance at the end for the squared
    Wasserstein-2 distance. Its minimizer over densities n satisfies

        n(lambda)^2  proportional to  sum_i w_i D_i g_i(lambda),

    which is solved by a damped fixed-point iteration. For one scale the
    result is the grid of `law_grid`.
    """
    variances = np.atleast_1d(np.asarray(variances, dtype=float))
    lam = np.linspace(float(schedule.lam(t_start)), float(schedule.lam(t_end)), resolution)
    g = leading_error_density(schedule, eta, variances, lam, t_end)
    if objective == "kl":
        weights = np.ones(len(variances))
    elif objective == "w2":
        _, weights = exact_moments(0.0, variances, schedule, t_end)
    else:
        raise ValueError("objective must be 'kl' or 'w2'")

    def integral(values):
        return np.sum(0.5 * (values[..., 1:] + values[..., :-1]) * np.diff(lam), axis=-1)

    density = np.sqrt(np.maximum(weights @ g, 1e-300))
    density /= integral(density)
    for _ in range(iterations):
        D = integral(g / density)
        revised = np.sqrt(np.maximum((weights * D) @ g, 1e-300))
        revised /= integral(revised)
        change = float(np.max(np.abs(revised - density)) / np.max(density))
        density = 0.5 * (density + revised)
        if change < 1e-12:
            break
    mass = np.concatenate([[0.0], np.cumsum(0.5 * (density[1:] + density[:-1]) * np.diff(lam))])
    lam_grid = np.interp(np.linspace(0.0, mass[-1], n_steps + 1), mass, lam)
    grid = np.array(schedule.t_from_lam(lam_grid), dtype=float)
    grid[0], grid[-1] = t_start, t_end
    return grid


# ----------------------------------------------------------------------------
# Step coefficients in closed form
# ----------------------------------------------------------------------------


def exponential_step_coefficients(order: int, eta: float, lam_a, lam_b, variance):
    """Factor A and noise variance Q of one data-form exponential step on a scalar Gaussian.

    In the variables z = x / alpha and lambda the deviation y of z from the
    mean of a Gaussian target of variance s^2 obeys y_b = A y_a + sqrt(Q) xi.
    With rho = exp(-lambda), kappa(rho) = s^2 / (s^2 + rho^2), c = 1 + eta^2
    and E(h) = exp(-c h):

    - order 1 (first order exponential step), h = lam_b - lam_a:
          A = E(h) + (1 - E(h)) kappa_a,
          Q = rho_b^2 (1 - exp(-2 eta^2 h));
    - order 2 (exponential midpoint step), with the midpoint m in lambda:
          A = E(h) + (1 - E(h)) kappa_m (E(h/2) + (1 - E(h/2)) kappa_a),
          Q = ((1 - E(h)) kappa_m + E(h/2))^2 rho_m^2 (1 - exp(-eta^2 h))
              + rho_b^2 (1 - exp(-eta^2 h)).

    The forward process enters through the values of lambda only. The
    arguments broadcast, and complex values of lam_a or lam_b are allowed,
    which gives derivatives by the complex-step method.
    """
    c = 1.0 + eta**2
    h = lam_b - lam_a
    kappa_a = variance / (variance + np.exp(-2.0 * lam_a))
    one_minus_E = -np.expm1(-c * h)
    if order == 1:
        A = 1.0 - one_minus_E * (1.0 - kappa_a)
        Q = np.exp(-2.0 * lam_b) * (-np.expm1(-2.0 * eta**2 * h))
        return A, Q
    if order == 2:
        lam_m = 0.5 * (lam_a + lam_b)
        kappa_m = variance / (variance + np.exp(-2.0 * lam_m))
        half = -np.expm1(-0.5 * c * h)
        stage = 1.0 - half * (1.0 - kappa_a)
        A = 1.0 - one_minus_E * (1.0 - kappa_m * stage)
        part = -np.expm1(-(eta**2) * h)
        Q = (one_minus_E * kappa_m + 1.0 - half) ** 2 * np.exp(-2.0 * lam_m) * part + np.exp(-2.0 * lam_b) * part
        return A, Q
    raise ValueError("order must be 1 or 2")


def _closed_form_order(method: Method) -> int | None:
    if isinstance(method, ExponentialEuler) and method.prediction == "data":
        return 1
    if isinstance(method, ExponentialMidpoint) and method.prediction == "data":
        return 2
    return None


# ----------------------------------------------------------------------------
# Objective, adjoint gradient, local contributions
# ----------------------------------------------------------------------------


def project_to_simplex(v: np.ndarray, total: float, lower: float = 0.0) -> np.ndarray:
    """Euclidean projection of v onto {h : h_k >= lower, sum h = total}."""
    v = np.asarray(v, dtype=float) - lower
    budget = total - lower * len(v)
    if budget <= 0.0:
        raise ValueError("the lower bound leaves no room on the simplex")
    u = np.sort(v)[::-1]
    css = np.cumsum(u) - budget
    k = np.arange(1, len(v) + 1)
    last = np.nonzero(u - css / k > 0.0)[0][-1]
    return np.maximum(v - css[last] / (last + 1.0), 0.0) + lower


@dataclass
class GridObjective:
    """Error of a method at the end of a grid, for a Gaussian target, as a function of the grid.

    objective: 'kl' for the Kullback-Leibler divergence of the output law
    from the exact marginal at t_end, 'w2' for the squared Wasserstein-2
    distance. Both are sums over the eigendirections.

    For the two data-form exponential methods the step coefficients are the
    closed forms of `exponential_step_coefficients`, and their derivatives
    with respect to the grid are exact to rounding (complex step). For any
    other method, or with closed_form = False, the coefficients are read off
    the method's step function and differentiated by central differences of
    fourth order.
    """

    method: Method
    schedule: Schedule
    eta: float
    mean: np.ndarray
    variance: np.ndarray
    t_start: float
    t_end: float
    objective: str = "kl"
    closed_form: bool = True
    problem: ReverseProblem = field(init=False)

    def __post_init__(self):
        self.mean, self.variance = np.broadcast_arrays(
            np.atleast_1d(np.asarray(self.mean, dtype=float)), np.atleast_1d(np.asarray(self.variance, dtype=float))
        )
        if self.objective not in ("kl", "w2"):
            raise ValueError("objective must be 'kl' or 'w2'")
        self.problem = ReverseProblem(DiagonalGaussian(self.mean, self.variance, self.schedule), self.eta)
        self.lam_start = float(self.schedule.lam(self.t_start))
        self.lam_end = float(self.schedule.lam(self.t_end))
        self._order = _closed_form_order(self.method) if self.closed_form else None
        # The closed forms work with z = x / alpha; the scale turns z into x at the end of the grid.
        self._scale = float(self.schedule.alpha(self.t_end)) if self._order else 1.0

    @property
    def lam_range(self) -> float:
        return self.lam_end - self.lam_start

    def lam_grid(self, steps: np.ndarray) -> np.ndarray:
        """Grid values of lambda from the positive steps, with both ends pinned."""
        lam = self.lam_start + np.concatenate([[0.0], np.cumsum(steps)])
        lam[-1] = self.lam_end
        return lam

    def steps_of(self, time_grid: np.ndarray) -> np.ndarray:
        """Steps in lambda of a grid given in the time t."""
        return np.diff(np.asarray(self.schedule.lam(np.asarray(time_grid, dtype=float)), dtype=float))

    def times(self, lam: np.ndarray) -> np.ndarray:
        grid = np.array(self.schedule.t_from_lam(lam), dtype=float)
        grid[0], grid[-1] = self.t_start, self.t_end
        return grid

    def rate_of_lambda(self, t):
        """d lambda / dt = -g(t)^2 / (2 sigma(t)^2)."""
        t = np.asarray(t, dtype=float)
        return -np.asarray(self.schedule.g2(t), dtype=float) / (2.0 * np.asarray(self.schedule.sigma(t), dtype=float) ** 2)

    # Moments in the working variable: z for the closed forms, x otherwise.

    def _exact(self, lam: float):
        if self._order:
            return self.mean, self.variance + np.exp(-2.0 * lam)
        return exact_moments(self.mean, self.variance, self.schedule, float(self.schedule.t_from_lam(lam)))

    def _probe(self, lam_a: float, lam_b: float, t_a: float | None = None, t_b: float | None = None):
        t_a = float(self.schedule.t_from_lam(lam_a)) if t_a is None else t_a
        t_b = float(self.schedule.t_from_lam(lam_b)) if t_b is None else t_b
        A, b, B = affine_coefficients(self.method, self.problem, t_a, t_b, self.mean.size)
        return A, b, np.sum(B**2, axis=0)

    def coefficients(self, lam: np.ndarray):
        """Arrays A, b, Q of shape (steps, directions): one step maps (m, v) to (A m + b, A^2 v + Q)."""
        if self._order:
            A, Q = exponential_step_coefficients(self._order, self.eta, lam[:-1, None], lam[1:, None], self.variance[None, :])
            return A, (1.0 - A) * self.mean, Q
        times = self.times(lam)
        rows = [self._probe(lam[k], lam[k + 1], times[k], times[k + 1]) for k in range(len(lam) - 1)]
        return tuple(np.array([row[i] for row in rows]) for i in range(3))

    def coefficient_derivatives(self, lam: np.ndarray):
        """Derivatives of (A, b, Q) with respect to the start and to the end of each step."""
        if self._order:
            tiny = 1e-30
            a, b, s = lam[:-1, None], lam[1:, None], self.variance[None, :]
            out = []
            for A, Q in (
                exponential_step_coefficients(self._order, self.eta, a + 1j * tiny, b, s),
                exponential_step_coefficients(self._order, self.eta, a, b + 1j * tiny, s),
            ):
                dA, dQ = A.imag / tiny, Q.imag / tiny
                out.append((dA, -dA * self.mean, dQ))
            return out[0], out[1]
        d = min(1e-3, 0.02 * float(np.min(np.diff(lam))))
        n = len(lam) - 1
        size = (n, self.mean.size)
        at_start = tuple(np.zeros(size) for _ in range(3))
        at_end = tuple(np.zeros(size) for _ in range(3))
        for k in range(n):
            for which, store, fixed_end in (("a", at_start, k == 0), ("b", at_end, k == n - 1)):
                if fixed_end:
                    continue

                def at(shift):
                    return self._probe(lam[k] + shift, lam[k + 1]) if which == "a" else self._probe(lam[k], lam[k + 1] + shift)

                p2, p1, m1, m2 = at(2 * d), at(d), at(-d), at(-2 * d)
                for i in range(3):
                    store[i][k] = (-p2[i] + 8.0 * p1[i] - 8.0 * m1[i] + m2[i]) / (12.0 * d)
        return at_start, at_end

    def _measure(self, m, v):
        """Objective and its partial derivatives with respect to the final moments in the working variable."""
        exact_m, exact_v = exact_moments(self.mean, self.variance, self.schedule, self.t_end)
        m, v = self._scale * m, self._scale**2 * v
        dm = m - exact_m
        if self.objective == "kl":
            delta = (v - exact_v) / exact_v
            value = 0.5 * np.sum(_excess(delta) + dm**2 / exact_v)
            p_m, p_v = dm / exact_v, 0.5 * delta / ((1.0 + delta) * exact_v)
        else:
            spread = (v - exact_v) / (np.sqrt(v) + np.sqrt(exact_v))
            value = np.sum(dm**2 + spread**2)
            p_m, p_v = 2.0 * dm, spread / np.sqrt(v)
        return float(value), self._scale * p_m, self._scale**2 * p_v

    def forward(self, lam: np.ndarray):
        """Moments along the grid, in the working variable, and the step coefficients."""
        A, b, Q = self.coefficients(lam)
        m, v = self._exact(lam[0])
        states = [(m, v)]
        for k in range(len(lam) - 1):
            m, v = A[k] * m + b[k], A[k] ** 2 * v + Q[k]
            states.append((m, v))
        return states, (A, b, Q)

    def value(self, steps: np.ndarray) -> float:
        states, _ = self.forward(self.lam_grid(steps))
        return self._measure(*states[-1])[0]

    def value_on(self, time_grid: np.ndarray) -> float:
        """Objective on a grid given in the time t, with the same ends."""
        return self.value(self.steps_of(time_grid))

    def value_and_gradient(self, steps: np.ndarray):
        """Objective J and its derivative with respect to the interior grid values of lambda.

        Returns (J, dJ / d lambda_k for k = 1, ..., N - 1). The backward sweep
        carries the adjoint variables of the mean and of the variance.
        """
        lam = self.lam_grid(steps)
        n = len(lam) - 1
        states, (A, _, _) = self.forward(lam)
        at_start, at_end = self.coefficient_derivatives(lam)
        value, p_m, p_v = self._measure(*states[-1])
        gradient = np.zeros(n + 1)
        for k in range(n - 1, -1, -1):
            m, v = states[k]
            for index, (dA, db, dQ) in ((k, at_start), (k + 1, at_end)):
                gradient[index] += float(np.sum(p_m * (dA[k] * m + db[k]) + p_v * (2.0 * A[k] * dA[k] * v + dQ[k])))
            p_m, p_v = A[k] * p_m, A[k] ** 2 * p_v
        return value, gradient[1:-1]

    def step_gradient(self, steps: np.ndarray):
        """Objective and its derivative with respect to each step when the later grid points move with it.

        The last entry is zero because the end of the grid is fixed. On the
        simplex of steps the optimality conditions say that the entries of
        positive steps are equal.
        """
        value, interior = self.value_and_gradient(steps)
        return value, np.concatenate([np.cumsum(interior[::-1])[::-1], [0.0]])

    def local_contributions(self, steps: np.ndarray):
        """Contribution of each step to the final error of the variance, relative to the exact variance.

        The local defect of step k is the error made by one step started from
        the exact variance. It reaches the end multiplied by the squares of
        the later step factors. The contributions sum to the final error.
        Shape (steps, directions).
        """
        lam = self.lam_grid(steps)
        _, (A, _, Q) = self.forward(lam)
        n = len(steps)
        contributions = np.zeros((n, self.mean.size))
        carry = np.ones(self.mean.size)
        final = self._exact(lam[-1])[1]
        for k in range(n - 1, -1, -1):
            before, after = self._exact(lam[k])[1], self._exact(lam[k + 1])[1]
            contributions[k] = carry * (A[k] ** 2 * before + Q[k] - after) / final
            carry = carry * A[k] ** 2
        return contributions

    def weighted_contributions(self, steps: np.ndarray) -> np.ndarray:
        """First order contribution of each step to the objective.

        The local defects of the mean and of the variance of step k reach the
        end through the later step factors and are weighted there by the
        derivative of the objective with respect to the final moments. To
        first order the entries sum to twice the objective. This is the
        quantity that an optimal grid spreads evenly over its steps.
        """
        lam = self.lam_grid(steps)
        states, (A, b, Q) = self.forward(lam)
        _, p_m, p_v = self._measure(*states[-1])
        out = np.zeros(len(steps))
        for k in range(len(steps) - 1, -1, -1):
            m_before, v_before = self._exact(lam[k])
            m_after, v_after = self._exact(lam[k + 1])
            out[k] = float(np.sum(p_m * (A[k] * m_before + b[k] - m_after) + p_v * (A[k] ** 2 * v_before + Q[k] - v_after)))
            p_m, p_v = A[k] * p_m, A[k] ** 2 * p_v
        return out


# ----------------------------------------------------------------------------
# Optimisation over the simplex of steps
# ----------------------------------------------------------------------------


@dataclass
class OptimisedGrid:
    """Steps in lambda of the grid found, its objective, and how the search ended."""

    steps: np.ndarray
    value: float
    iterations: int
    converged: bool
    stationarity: float
    history: list = field(default_factory=list)


def _coordinates(objective: GridObjective, variable: str):
    """Total length and the maps between steps in the chosen variable and steps in lambda.

    variable: 'lambda' or 'time'. Returns (total, to_lambda_steps, pull_back),
    where pull_back turns the derivative with respect to the interior grid
    values of lambda into the derivative with respect to each step when the
    later grid points move with it.
    """
    if variable == "lambda":
        return (
            objective.lam_range,
            lambda x: x,
            lambda x, interior: np.concatenate([np.cumsum(interior[::-1])[::-1], [0.0]]),
        )
    if variable == "time":

        def times(x):
            t = objective.t_start - np.concatenate([[0.0], np.cumsum(x)])
            t[-1] = objective.t_end
            return t

        def to_lambda_steps(x):
            return objective.steps_of(times(x))

        def pull_back(x, interior):
            per_time = -interior * objective.rate_of_lambda(times(x)[1:-1])
            return np.concatenate([np.cumsum(per_time[::-1])[::-1], [0.0]])

        return objective.t_start - objective.t_end, to_lambda_steps, pull_back
    raise ValueError("variable must be 'lambda' or 'time'")


def projected_gradient(
    objective: GridObjective,
    start: np.ndarray,
    max_iterations: int = 400,
    tolerance: float = 1e-7,
    memory: int = 8,
    floor_fraction: float = 1e-4,
    tiny: float = 1e-300,
    variable: str = "lambda",
) -> OptimisedGrid:
    """Minimize log J over the simplex of steps by a spectral projected gradient method.

    The steps are steps in lambda, or in the time t when variable = 'time';
    `start` is given in the same variable. The search direction is the
    projection of a gradient step minus the current point. The step length
    is the spectral one, from the secant equation of the last two iterates,
    and a backtracking search asks for a decrease against the largest of the
    last few values. The steps stay
    above a small fraction of the mean step.
    """
    total, to_lambda_steps, pull_back = _coordinates(objective, variable)
    n = len(start)
    lower = floor_fraction * total / n
    scale = total / n

    def evaluate(x):
        value, interior = objective.value_and_gradient(to_lambda_steps(x))
        return np.log(value + tiny), pull_back(x, interior) / (value + tiny), value

    def spread(g):
        return max(float(np.max(np.abs(g - g.mean()))), 1e-300)

    x = project_to_simplex(start, total, lower)
    f, g, value = evaluate(x)
    history, values = [f], [value]
    alpha = scale / spread(g)
    stationarity, converged, iteration = np.inf, False, 0
    for iteration in range(1, max_iterations + 1):
        direction = project_to_simplex(x - alpha * g, total, lower) - x
        stationarity = float(np.max(np.abs(project_to_simplex(x - scale * g / spread(g), total, lower) - x)) / scale)
        slope = float(g @ direction)
        if np.max(np.abs(direction)) < tolerance * scale or slope > -1e-14:
            converged = True
            break
        reference, t = max(history[-memory:]), 1.0
        while True:
            trial = x + t * direction
            f_trial = np.log(objective.value(to_lambda_steps(trial)) + tiny)
            if f_trial <= reference + 1e-4 * t * slope or t < 1e-10:
                break
            t *= 0.5
        if t < 1e-10:
            converged = True
            break
        f_new, g_new, value_new = evaluate(trial)
        s, y = trial - x, g_new - g
        sy = float(s @ y)
        alpha = float(np.clip((s @ s) / sy, 1e-6 * scale, 1e6 * scale)) if sy > 0.0 else 1e6 * scale
        x, f, g, value = trial, f_new, g_new, value_new
        history.append(f)
        values.append(value)
        if value < 1e-28:
            converged = True
            break
    return OptimisedGrid(to_lambda_steps(x), float(value), iteration, converged, stationarity, values)


def quasi_newton(objective: GridObjective, start: np.ndarray, max_iterations: int = 400, floor_fraction: float = 1e-4, tiny: float = 1e-300) -> OptimisedGrid:
    """Minimize log J by a quasi-Newton method in an unconstrained parametrization of the steps.

    The steps are a lower bound plus a share of the remaining range, and the
    shares are a softmax of free variables.
    """
    total = objective.lam_range
    n = len(start)
    lower = floor_fraction * total / n
    free = total - n * lower

    def steps_of(u):
        w = np.exp(u - np.max(u))
        return lower + free * w / np.sum(w)

    def fun(u):
        steps = steps_of(u)
        value, g = objective.step_gradient(steps)
        g = g / (value + tiny)
        share = (steps - lower) / free
        return np.log(value + tiny), free * share * (g - float(share @ g))

    u0 = np.log(np.maximum(start - lower, 1e-12 * total))
    result = optimize.minimize(fun, u0, jac=True, method="L-BFGS-B", options={"maxiter": max_iterations, "ftol": 1e-15, "gtol": 1e-10})
    steps = steps_of(result.x)
    value, gradient = objective.step_gradient(steps)
    spread = float(np.max(np.abs(gradient - gradient.mean())) * (total / n) / max(value, tiny))
    return OptimisedGrid(steps, float(value), int(result.nit), bool(result.success), spread)


def optimise(objective: GridObjective, starts: dict[str, np.ndarray], max_iterations: int = 600) -> dict:
    """Best local optimum found from several starts.

    From each start the projected gradient method and the quasi-Newton method
    are run. Returns the best steps and value, the value reached by each run,
    whether each projected gradient run met its stopping test, and the
    relative spread of the values of the quasi-Newton runs.
    """
    gradient_runs = {name: projected_gradient(objective, start, max_iterations) for name, start in starts.items()}
    newton_runs = {name: quasi_newton(objective, start, 2 * max_iterations) for name, start in starts.items()}
    runs = {f"projected-gradient from {name}": run for name, run in gradient_runs.items()}
    runs.update({f"quasi-newton from {name}": run for name, run in newton_runs.items()})
    best_name = min(runs, key=lambda name: runs[name].value)
    best = runs[best_name]
    newton_values = np.array([run.value for run in newton_runs.values()])
    return {
        "steps": best.steps,
        "value": best.value,
        "best": best_name,
        "values": {name: run.value for name, run in runs.items()},
        "iterations": {name: run.iterations for name, run in runs.items()},
        "projected_gradient_converged": {name: run.converged for name, run in gradient_runs.items()},
        "relative_spread": float((newton_values.max() - newton_values.min()) / max(newton_values.min(), 1e-300)),
    }
