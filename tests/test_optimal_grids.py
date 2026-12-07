"""Tests of the grid laws, of the adjoint gradient and of the optimizer."""

import numpy as np
import pytest

from sampler_numerics import gaussian, grids, optimal_grids
from sampler_numerics.integrators import ExponentialEuler, ExponentialMidpoint
from sampler_numerics.schedules import VarianceExploding, VariancePreserving

SCHEDULES = [VariancePreserving(), VarianceExploding()]


def stopping(schedule):
    return 1e-3 if isinstance(schedule, VariancePreserving) else 2e-3


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_deterministic_step_multiplies_the_width_by_a_cosine(schedule):
    s = 0.07
    grid = grids.uniform_log_snr(schedule, 9, schedule.T, stopping(schedule))
    result = gaussian.propagate(ExponentialEuler("data"), schedule, 0.0, grid, 1.0, s**2)
    theta = optimal_grids.angle(schedule, grid, s)
    product = np.prod(np.cos(theta[:-1] - theta[1:]))
    assert np.sqrt(result.variance / result.exact_variance) == pytest.approx(product, rel=1e-11)
    assert result.mean == pytest.approx(result.exact_mean, rel=1e-12)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_one_step_defect_of_the_stochastic_step(schedule):
    s, t_a, t_b = 0.2, 0.3 * schedule.T, 0.2 * schedule.T
    result = gaussian.propagate(ExponentialEuler("data"), schedule, 1.0, np.array([t_a, t_b]), 1.0, s**2)
    rho_a, rho_b = np.exp(-schedule.lam(t_a)), np.exp(-schedule.lam(t_b))
    defect = -((rho_a**2 - rho_b**2) ** 2) * s**2 / (rho_a**2 * (s**2 + rho_a**2) * (s**2 + rho_b**2))
    assert result.variance_error / result.exact_variance == pytest.approx(defect, rel=1e-9)


def test_cos_power_integral_and_its_inverse():
    theta = np.linspace(0.0, 1.5, 7)
    assert np.allclose(optimal_grids.cos_power_integral(theta, 0.0), theta)
    assert np.allclose(optimal_grids.cos_power_integral(theta, 1.0), np.sin(theta))
    assert np.allclose(optimal_grids.cos_power_integral(theta, 2.0), 0.5 * theta + 0.25 * np.sin(2 * theta))
    for power in (0.0, 0.25, 1.0, 2.0):
        back = optimal_grids.inverse_cos_power_integral(optimal_grids.cos_power_integral(theta, power), power)
        assert np.allclose(back, theta, atol=1e-10)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_law_grid_is_uniform_in_the_angle_or_in_its_sine(schedule):
    s, eps = 0.05, stopping(schedule)
    theta = optimal_grids.angle(schedule, optimal_grids.law_grid(schedule, 0.0, s, 12, schedule.T, eps), s)
    assert np.allclose(np.diff(theta), np.diff(theta)[0], rtol=1e-6)
    theta = optimal_grids.angle(schedule, optimal_grids.law_grid(schedule, 1.0, s, 12, schedule.T, eps), s)
    assert np.allclose(np.diff(np.sin(theta)), np.diff(np.sin(theta))[0], rtol=1e-6)


def test_projection_to_the_simplex():
    rng = np.random.default_rng(0)
    for _ in range(20):
        v = rng.normal(size=9)
        h = optimal_grids.project_to_simplex(v, 2.0, 0.01)
        assert h.sum() == pytest.approx(2.0)
        assert np.all(h >= 0.01 - 1e-15)
        other = optimal_grids.project_to_simplex(rng.uniform(0.01, 1.0, size=9), 2.0, 0.01)
        assert (v - h) @ (other - h) <= 1e-12


def objective(schedule, method, eta, variances, kind):
    return optimal_grids.GridObjective(method, schedule, eta, 1.0, np.asarray(variances), schedule.T, stopping(schedule), kind)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("kind", ["kl", "w2"])
@pytest.mark.parametrize("method, eta", [(ExponentialEuler("data"), 0.0), (ExponentialEuler("data"), 1.0), (ExponentialMidpoint("data"), 1.0)])
def test_adjoint_gradient_agrees_with_central_differences(schedule, kind, method, eta):
    J = objective(schedule, method, eta, [0.09, 0.0009], kind)
    rng = np.random.default_rng(1)
    steps = optimal_grids.project_to_simplex(J.lam_range / 6 * (1.0 + 0.3 * rng.uniform(-1, 1, size=6)), J.lam_range)
    value, gradient = J.value_and_gradient(steps)
    assert value == pytest.approx(J.value(steps), rel=1e-12)
    lam = J.lam_grid(steps)
    d = 1e-5
    for k in range(1, 6):
        up, down = lam.copy(), lam.copy()
        up[k] += d
        down[k] -= d
        numeric = (J.value(np.diff(up)) - J.value(np.diff(down))) / (2 * d)
        assert gradient[k - 1] == pytest.approx(numeric, rel=1e-5, abs=1e-9 * abs(value))


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_local_contributions_sum_to_the_final_error(schedule):
    J = objective(schedule, ExponentialEuler("data"), 1.0, [0.04, 0.0001], "kl")
    grid = grids.uniform_log_snr(schedule, 10, schedule.T, stopping(schedule))
    steps = J.steps_of(grid)
    result = gaussian.propagate(ExponentialEuler("data"), schedule, 1.0, grid, 1.0, np.array([0.04, 0.0001]))
    total = J.local_contributions(steps).sum(axis=0)
    assert np.allclose(total, result.variance_error / result.exact_variance, rtol=1e-9)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_grid_uniform_in_the_angle_is_stationary_for_the_deterministic_step(schedule):
    s = 0.1
    J = objective(schedule, ExponentialEuler("data"), 0.0, [s**2], "kl")
    steps = J.steps_of(optimal_grids.law_grid(schedule, 0.0, s, 7, schedule.T, stopping(schedule)))
    value, gradient = J.value_and_gradient(steps)
    assert np.max(np.abs(gradient)) * J.lam_range / 7 < 1e-6 * value
    found = optimal_grids.projected_gradient(J, np.full(7, J.lam_range / 7))
    assert found.value == pytest.approx(value, rel=1e-6)
    assert np.allclose(found.steps, steps, atol=1e-3 * J.lam_range / 7)


def test_spectrum_law_grid_reduces_to_the_law_grid_for_one_scale():
    schedule = VarianceExploding()
    for eta in (0.0, 1.0):
        one = optimal_grids.law_grid(schedule, eta, 0.1, 16, schedule.T, 2e-3)
        many = optimal_grids.spectrum_law_grid(schedule, eta, [0.01], 16, schedule.T, 2e-3)
        assert np.allclose(schedule.lam(many), schedule.lam(one), atol=2e-3)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("eta", [0.0, 0.5, 1.0])
@pytest.mark.parametrize("method", [ExponentialEuler("data"), ExponentialMidpoint("data")])
def test_closed_form_coefficients_are_those_of_the_implemented_step(schedule, eta, method):
    variances = np.array([0.09, 0.0004])
    t_a, t_b = 0.4 * schedule.T, 0.25 * schedule.T
    J = objective(schedule, method, eta, variances, "kl")
    A, b, Q = J._probe(float(schedule.lam(t_a)), float(schedule.lam(t_b)), t_a, t_b)
    A_z, Q_z = optimal_grids.exponential_step_coefficients(method.order, eta, schedule.lam(t_a), schedule.lam(t_b), variances)
    ratio = schedule.alpha(t_b) / schedule.alpha(t_a)
    assert np.allclose(A, ratio * A_z, rtol=1e-11)
    assert np.allclose(Q, schedule.alpha(t_b) ** 2 * Q_z, rtol=1e-10, atol=1e-18)
    assert np.allclose(b, schedule.alpha(t_b) * (1.0 - A_z) * 1.0, rtol=1e-10, atol=1e-14)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("kind", ["kl", "w2"])
@pytest.mark.parametrize("method, eta", [(ExponentialEuler("data"), 1.0), (ExponentialMidpoint("data"), 0.0), (ExponentialMidpoint("data"), 1.0)])
def test_closed_form_objective_agrees_with_the_probed_one(schedule, kind, method, eta):
    variances = [0.09, 0.0009]
    fast = objective(schedule, method, eta, variances, kind)
    slow = optimal_grids.GridObjective(method, schedule, eta, 1.0, np.asarray(variances), schedule.T, stopping(schedule), kind, closed_form=False)
    rng = np.random.default_rng(2)
    steps = optimal_grids.project_to_simplex(fast.lam_range / 6 * (1.0 + 0.3 * rng.uniform(-1, 1, size=6)), fast.lam_range)
    value_fast, gradient_fast = fast.value_and_gradient(steps)
    value_slow, gradient_slow = slow.value_and_gradient(steps)
    assert value_fast == pytest.approx(value_slow, rel=1e-8)
    assert np.allclose(gradient_fast, gradient_slow, rtol=1e-5, atol=1e-9 * value_fast)
    assert np.allclose(fast.weighted_contributions(steps), slow.weighted_contributions(steps), rtol=1e-6, atol=1e-12 * value_fast)
    result = gaussian.propagate(method, schedule, eta, fast.times(fast.lam_grid(steps)), 1.0, np.asarray(variances))
    reference = np.sum(result.kl) if kind == "kl" else np.sum(np.asarray(result.wasserstein2) ** 2)
    assert value_fast == pytest.approx(reference, rel=1e-8)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_exact_variance_error_of_the_stochastic_step_on_any_grid(schedule):
    s = 0.08
    rng = np.random.default_rng(3)
    J = objective(schedule, ExponentialEuler("data"), 1.0, [s**2], "kl")
    steps = optimal_grids.project_to_simplex(J.lam_range / 9 * (1.0 + 0.5 * rng.uniform(-1, 1, size=9)), J.lam_range)
    grid = J.times(J.lam_grid(steps))
    result = gaussian.propagate(ExponentialEuler("data"), schedule, 1.0, grid, 1.0, s**2)
    theta = optimal_grids.angle(schedule, grid, s)
    u = np.sin(theta)
    formula = -np.sum((u[:-1] ** 2 - u[1:] ** 2) ** 2 / u[:-1] ** 2) / np.cos(theta[-1]) ** 2
    assert result.variance_error / result.exact_variance == pytest.approx(formula, rel=1e-8)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_optimal_grid_of_the_stochastic_step_satisfies_its_recursion(schedule):
    s = 0.1
    J = objective(schedule, ExponentialEuler("data"), 1.0, [s**2], "kl")
    start = J.steps_of(optimal_grids.law_grid(schedule, 1.0, s, 8, schedule.T, stopping(schedule)))
    found = optimal_grids.quasi_newton(J, start, 2000)
    u = np.sin(optimal_grids.angle(schedule, J.times(J.lam_grid(found.steps)), s))
    q = u[1:] / u[:-1]
    assert np.allclose(1.0 - q[1:] ** 4, 2.0 * (1.0 - q[:-1] ** 2), atol=2e-5)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_error_bounds_that_do_not_depend_on_the_data_width(schedule):
    rng = np.random.default_rng(4)
    widths = np.array([1.0, 0.1, 0.01, 1e-3, 1e-4])
    for n in (3, 10, 40):
        lam = np.sort(rng.uniform(schedule.lam(schedule.T), schedule.lam(stopping(schedule)), size=n - 1))
        lam = np.concatenate([[schedule.lam(schedule.T)], lam, [schedule.lam(stopping(schedule))]])
        grid = np.array(schedule.t_from_lam(lam))
        grid[0], grid[-1] = schedule.T, stopping(schedule)
        h_max = np.max(np.diff(lam))
        deterministic = gaussian.propagate(ExponentialEuler("data"), schedule, 0.0, grid, 1.0, widths**2)
        q = np.sqrt(deterministic.variance / deterministic.exact_variance)
        assert np.all(q <= 1.0 + 1e-12) and np.all(1.0 - q <= np.pi / 8 * h_max)
        stochastic = gaussian.propagate(ExponentialEuler("data"), schedule, 1.0, grid, 1.0, widths**2)
        e = stochastic.variance_error / stochastic.exact_variance
        assert np.all(e <= 1e-12) and np.all(-e <= 1.0 - np.exp(-2.0 * h_max) + 1e-12)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("n", [2, 5, 16, 64])
def test_exact_optimal_grid_of_the_stochastic_step_has_the_stationary_ratios(schedule, n):
    s = 0.05
    grid = optimal_grids.reverse_equation_optimal_grid(schedule, s, n, schedule.T, stopping(schedule))
    assert grid[0] == schedule.T and grid[-1] == stopping(schedule)
    assert np.all(np.diff(grid) < 0.0)
    u = np.sin(optimal_grids.angle(schedule, grid, s))
    q = u[1:] / u[:-1]
    assert np.allclose(q[1:] ** 4, 2.0 * q[:-1] ** 2 - 1.0, atol=1e-9)
    # The ratios decrease along the grid, so the steps in the sine are not equal.
    assert np.all(np.diff(q) < 0.0)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_exact_optimal_grid_of_the_stochastic_step_is_not_beaten(schedule):
    s, n = 0.05, 8
    rng = np.random.default_rng(5)
    for kind in ("kl", "w2"):
        J = objective(schedule, ExponentialEuler("data"), 1.0, [s**2], kind)
        best = optimal_grids.reverse_equation_optimal_grid(schedule, s, n, schedule.T, stopping(schedule))
        value = J.value_on(best)
        steps = J.steps_of(best)
        assert J.value_on(optimal_grids.law_grid(schedule, 1.0, s, n, schedule.T, stopping(schedule))) > value
        for _ in range(20):
            moved = optimal_grids.project_to_simplex(steps * (1.0 + 0.05 * rng.uniform(-1, 1, size=n)), J.lam_range)
            assert J.value(moved) > value
        found = optimal_grids.quasi_newton(J, J.steps_of(optimal_grids.law_grid(schedule, 1.0, s, n, schedule.T, stopping(schedule))), 2000)
        assert found.value == pytest.approx(value, rel=1e-6)


def test_exact_optimal_grid_with_two_steps_over_the_full_range_has_its_point_at_the_data_width():
    # With sin(theta_0) near one and sin(theta_2) near zero the middle point has sin(theta_1) = 1 / sqrt(2).
    schedule, s = VariancePreserving(), 0.3
    grid = optimal_grids.reverse_equation_optimal_grid(schedule, s, 2, schedule.T, 1e-9)
    assert np.exp(-schedule.lam(grid[1])) / s == pytest.approx(1.0, abs=1e-3)


def test_stationary_ratios_end_where_a_ratio_would_not_be_positive():
    assert optimal_grids.stationary_ratios(0.7, 2) is None
    ratios = optimal_grids.stationary_ratios(0.9, 2)
    assert ratios[1] == pytest.approx((2.0 * 0.81 - 1.0) ** 0.25)
