"""The closed forms for a Gaussian target against the exact recursion of the implemented methods.

Each closed form is a statement of the first paper. The recursion in
`gaussian.propagate` reads its coefficients off the step functions, so an
agreement here ties the formulas to the code that produces the results.
"""

import numpy as np
import pytest

from sampler_numerics import closed_forms
from sampler_numerics.experiments import setup
from sampler_numerics.gaussian import propagate
from sampler_numerics.integrators import (
    AdditiveNoiseSRK2,
    EulerMaruyama,
    ExponentialEuler,
    HeunMidpointNoise,
    LawsonEuler,
    LawsonPlaten2,
    StochasticHeun,
)

PROCESSES = list(setup.SCHEDULES)
WIDTHS = [1.0, 0.1, 0.003]
MEAN = setup.TARGET_MEAN


def noise_ratio(schedule, grid):
    """rho = sigma / alpha along a grid; zero at t = 0."""
    t = np.asarray(grid, dtype=float)
    rho = np.zeros_like(t)
    positive = t > 0.0
    rho[positive] = np.exp(-np.asarray(schedule.lam(t[positive]), dtype=float))
    return rho


def largest_step(schedule, grid):
    lam = np.asarray(schedule.lam(np.asarray(grid, dtype=float)), dtype=float)
    return float(np.max(np.diff(lam)))


def stopped_grids(schedule, n_steps):
    end = setup.STOPPING_TIME[[k for k, v in setup.SCHEDULES.items() if v is schedule][0]]
    return {name: setup.grid(name, schedule, n_steps, end) for name in setup.GRIDS_STOPPED}


def test_bounds_of_the_two_scalar_functions():
    x = np.logspace(-6.0, 2.0, 200)
    assert np.all(closed_forms.psi(x) <= 0.5 * x)
    assert np.all(closed_forms.psi(x) >= 0.5 * x - x**2 / 12.0 - 1e-15)
    assert np.all(closed_forms.chi(x) >= -1e-13)
    assert np.all(closed_forms.chi(x) <= x**2 / 12.0 + 1e-13)
    assert closed_forms.chi(0.0) == 0.0 and closed_forms.psi(0.0) == 0.0


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("width", WIDTHS)
def test_product_of_cosines_is_the_deterministic_error(process, width):
    schedule = setup.SCHEDULES[process]
    for name, grid in stopped_grids(schedule, 24).items():
        result = propagate(ExponentialEuler("data"), schedule, 0.0, grid, MEAN, width**2)
        measured = np.sqrt(result.variance / result.exact_variance)
        closed = closed_forms.deterministic_std_ratio(noise_ratio(schedule, grid), width)
        assert measured == pytest.approx(closed, rel=1e-10), name
        assert result.mean_error == pytest.approx(0.0, abs=1e-12)
        assert 0.0 <= 1.0 - closed <= closed_forms.angle_bound_deterministic(largest_step(schedule, grid))


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("width", WIDTHS)
def test_sum_formula_is_the_stochastic_error(process, width):
    schedule = setup.SCHEDULES[process]
    for name, grid in stopped_grids(schedule, 24).items():
        result = propagate(ExponentialEuler("data"), schedule, 1.0, grid, MEAN, width**2)
        measured = result.variance / result.exact_variance - 1.0
        closed = closed_forms.stochastic_variance_error(noise_ratio(schedule, grid), width)
        assert measured == pytest.approx(closed, rel=1e-8, abs=1e-13), name
        assert result.mean_error == pytest.approx(0.0, abs=1e-12)
        assert 0.0 <= -closed <= closed_forms.angle_bound_stochastic(largest_step(schedule, grid))


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("eta", [0.5, 1.0])
def test_noise_form_at_a_point_mass(process, eta):
    schedule = setup.SCHEDULES[process]
    n_steps = 40
    grid = setup.grid("L", schedule, n_steps, setup.STOPPING_TIME[process])
    h = largest_step(schedule, grid)
    assert h < closed_forms.noise_form_step_limit(eta)
    result = propagate(ExponentialEuler("noise"), schedule, eta, grid, MEAN, 0.0)
    closed = closed_forms.noise_form_variance_ratio(eta, h, n_steps)
    assert result.variance / result.exact_variance == pytest.approx(closed, rel=1e-9)


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("eta", [0.0, 1.0])
def test_lawson_schemes_at_a_point_mass(process, eta):
    schedule = setup.SCHEDULES[process]
    end = setup.STOPPING_TIME[process]
    n_steps = 32
    grid = setup.grid("L", schedule, n_steps, end)
    length = float(schedule.lam(end) - schedule.lam(schedule.T))
    alpha = float(schedule.alpha(end))

    first = propagate(LawsonEuler("data"), schedule, eta, grid, MEAN, 0.0)
    assert first.mean_error / alpha == pytest.approx(closed_forms.lawson_euler_mean_error(MEAN, eta, length, n_steps), rel=1e-9)
    second = propagate(LawsonPlaten2("data"), schedule, eta, grid, MEAN, 0.0)
    assert second.mean_error / alpha == pytest.approx(closed_forms.lawson_platen_mean_error(MEAN, eta, length, n_steps), rel=1e-9)
    if eta > 0.0:
        assert first.variance / first.exact_variance == pytest.approx(closed_forms.lawson_euler_variance_ratio(eta, length, n_steps), rel=1e-9)
        assert second.variance / second.exact_variance == pytest.approx(closed_forms.lawson_platen_variance_ratio(eta, length, n_steps), rel=1e-9)


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("grid_name", list(setup.GRADING))
def test_two_sided_bound_on_grids_that_end_at_the_data(process, grid_name):
    schedule = setup.SCHEDULES[process]
    grid = setup.grid(grid_name, schedule, 64, 0.0)
    rho = noise_ratio(schedule, grid)
    widths = np.logspace(-4.0, 0.0, 9)
    distances = []
    for width in widths:
        result = propagate(ExponentialEuler("data"), schedule, 0.0, grid, MEAN, width**2)
        distance = result.wasserstein2
        assert distance == pytest.approx(width * (1.0 - closed_forms.deterministic_std_ratio(rho, width)), rel=1e-7, abs=1e-14)
        assert closed_forms.deterministic_w2_lower_bound(rho, width) <= distance * (1.0 + 1e-9)
        assert closed_forms.deterministic_w2_first_order_lower_bound(rho, width) <= distance * (1.0 + 1e-9)
        assert distance <= closed_forms.deterministic_w2_upper_bound(rho, width) * (1.0 + 1e-9)
        distances.append(distance)
    assert max(distances) <= np.pi / 4.0 * np.max(-np.diff(rho))


@pytest.mark.parametrize("process", PROCESSES)
def test_first_order_lower_bound_on_irregular_grids_that_end_at_the_data(process):
    schedule = setup.SCHEDULES[process]
    random = np.random.default_rng(5)
    for n_steps in (4, 16, 64):
        inner = np.sort(random.uniform(0.0, schedule.T, n_steps - 1))[::-1]
        grid = np.concatenate([[schedule.T], inner, [0.0]])
        rho = noise_ratio(schedule, grid)
        for width in (1.0, 0.1, 0.003):
            result = propagate(ExponentialEuler("data"), schedule, 0.0, grid, MEAN, width**2)
            bound = closed_forms.deterministic_w2_first_order_lower_bound(rho, width)
            assert 0.0 < bound <= result.wasserstein2 * (1.0 + 1e-9)


def test_lower_constant_is_the_largest_value_of_the_lower_bound():
    rho = np.array([2.0, 0.37, 0.0])
    widths = np.logspace(-3.0, 2.0, 4001)
    largest = max(closed_forms.deterministic_w2_lower_bound(rho, s) for s in widths)
    assert largest == pytest.approx(closed_forms.LOWER_CONSTANT * rho[-2], rel=1e-6)
    best = closed_forms.deterministic_w2_lower_bound(rho, rho[-2] / np.sqrt(closed_forms.GOLDEN_RATIO))
    assert best == pytest.approx(closed_forms.LOWER_CONSTANT * rho[-2], rel=1e-12)


@pytest.mark.parametrize("process", PROCESSES)
@pytest.mark.parametrize("grid_name", ["U0", "G2"])
def test_a_last_step_that_adds_noise_leaves_at_least_its_noise(process, grid_name):
    schedule = setup.SCHEDULES[process]
    eta = 1.0
    methods = [
        EulerMaruyama(),
        ExponentialEuler("noise"),
        StochasticHeun(euler_last=True),
        HeunMidpointNoise(euler_last=True),
        AdditiveNoiseSRK2(euler_last=True),
    ]
    for method in methods:
        grid = setup.grid(grid_name, schedule, setup.steps_for(method, 32), 0.0)
        result = propagate(method, schedule, eta, grid, MEAN, 0.0)
        floor = eta**2 * float(schedule.tau(grid[-2]))
        assert result.variance >= floor * (1.0 - 1e-9), method.name
        assert result.wasserstein2 >= np.sqrt(floor) * (1.0 - 1e-9), method.name


@pytest.mark.parametrize("width", [1.0, 0.3, 0.03, 0.005])
def test_heun_step_on_the_variance_exploding_process_leaves_a_gaussian_too_wide(width):
    # One step multiplies the deviation from the mean by R, and the exact factor is E.
    # With a = t_a / s and b = t_b / s, R^2 - E^2 = (a - b)^3 ((a + 3 b) / 4 + b^3) / ((1 + a^2)^2 (1 + b^2)^2).
    schedule = setup.SCHEDULES["ve"]
    rng = np.random.default_rng(6)
    for _ in range(200):
        t_a = float(np.exp(rng.uniform(np.log(4e-3), np.log(schedule.T))))
        t_b = float(t_a * rng.uniform(0.05, 0.95))
        start_variance = width**2 + t_a**2
        result = propagate(StochasticHeun(), schedule, 0.0, np.array([t_a, t_b]), MEAN, width**2)
        a, b = t_a / width, t_b / width
        difference = (a - b) ** 3 * ((a + 3.0 * b) / 4.0 + b**3) / ((1.0 + a**2) ** 2 * (1.0 + b**2) ** 2)
        assert result.mean == pytest.approx(result.exact_mean, rel=1e-12)
        assert result.variance > result.exact_variance
        assert (result.variance - result.exact_variance) / start_variance == pytest.approx(difference, rel=1e-6, abs=1e-15)
