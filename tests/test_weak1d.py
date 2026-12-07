import numpy as np
import pytest

from sampler_numerics import gaussian, grids, weak1d
from sampler_numerics.integrators import EulerMaruyama, ExponentialEuler, StochasticHeun, integrate
from sampler_numerics.problems import ReverseProblem
from sampler_numerics.schedules import VarianceExploding, VariancePreserving
from sampler_numerics.targets import DiffusedTarget, GaussianMixture, two_mode_family

FUNCTIONS = weak1d.standard_test_functions()
METHODS = [EulerMaruyama(), ExponentialEuler("data"), ExponentialEuler("noise"), StochasticHeun()]


def test_standard_test_functions_and_halved_resolution():
    assert list(FUNCTIONS) == ["x", "x2", "cos1", "sin1", "cos2", "sin2", "cos5", "sin5"]
    x = np.array([-0.7, 0.4])
    assert FUNCTIONS["x2"](x) == pytest.approx(x**2)
    assert FUNCTIONS["sin5"](x) == pytest.approx(np.sin(5 * x))
    fine = weak1d.Resolution()
    coarse = fine.halved()
    assert coarse.width == 2 * fine.width
    assert coarse.quadrature == fine.quadrature // 2
    assert coarse.degree <= fine.degree


def test_exact_expectations_agree_with_closed_forms():
    schedule = VariancePreserving()
    target = GaussianMixture.isotropic([0.3, 0.7], [[-1.0], [0.5]], [0.2, 0.4])
    law = target.marginal(schedule, 0.3)
    values = weak1d.exact_expectations(target, schedule, 0.3, FUNCTIONS)
    second_moment = law.weights @ (law.means[:, 0] ** 2 + law.variances[:, 0])
    assert values[0] == pytest.approx(law.mean()[0], abs=1e-13)
    assert values[1] == pytest.approx(second_moment, abs=1e-13)
    for i, w in enumerate((1, 2, 5)):
        characteristic = law.characteristic_function([[float(w)]])[0]
        assert values[2 + 2 * i] == pytest.approx(characteristic.real, abs=1e-13)
        assert values[3 + 2 * i] == pytest.approx(characteristic.imag, abs=1e-13)


def test_exact_expectations_of_point_masses_at_time_zero():
    target = two_mode_family(0.0, weight=0.3)
    values = weak1d.exact_expectations(target, VarianceExploding(T=10.0), 0.0, [np.cos, lambda x: x])
    assert values == pytest.approx([np.cos(1.0), 0.4], abs=1e-14)


@pytest.mark.parametrize("std", [0.3, 0.03])
@pytest.mark.parametrize("eta", [0.0, 1.0])
@pytest.mark.parametrize("method", METHODS, ids=lambda m: m.name)
def test_recursion_reproduces_exact_moment_errors_for_a_gaussian_target(std, eta, method):
    schedule = VariancePreserving()
    grid = grids.uniform_log_snr(schedule, 32, schedule.T, 1e-3)
    target = gaussian.scalar_gaussian(0.8, std**2)
    moments = [FUNCTIONS["x"], FUNCTIONS["x2"]]
    numerical = weak1d.numerical_expectations(method, target, schedule, eta, grid, moments)
    error = numerical - weak1d.exact_expectations(target, schedule, grid[-1], moments)
    reference = gaussian.propagate(method, schedule, eta, grid, 0.8, std**2)
    assert error[0] == pytest.approx(reference.mean_error, rel=1e-6, abs=1e-11)
    assert error[1] == pytest.approx(reference.second_moment_error, rel=1e-6, abs=1e-11)


def direct_ode_expectations(method, target, schedule, grid, functions):
    """E[phi(Psi(X_0))] for eta = 0 by quadrature over the start law, where Psi composes all steps.

    Psi has a steep front at the start point that separates the two modes.
    A Gauss-Hermite rule over the start law does not resolve it. The front is
    located by bisection, and a composite Gauss-Legendre rule is graded
    geometrically toward it from both sides.
    """
    problem = ReverseProblem(DiffusedTarget(target, schedule), 0.0)
    start = target.marginal(schedule, float(grid[0]))

    def flow(x):
        return integrate(method, problem, grid, np.atleast_1d(x)[:, None])[:, 0]

    lo, hi = -12.0, 12.0
    for _ in range(80):
        middle = 0.5 * (lo + hi)
        if flow(middle)[0] < 0.0:
            lo = middle
        else:
            hi = middle
    distance = 12.0 * 0.5 ** np.arange(60)
    edges = np.unique(np.concatenate([lo - distance, [lo, hi], hi + distance]))
    z, w = np.polynomial.legendre.leggauss(20)
    center, half = 0.5 * (edges[1:] + edges[:-1]), 0.5 * np.diff(edges)
    x = (center[:, None] + half[:, None] * z).ravel()
    weights = (half[:, None] * w).ravel() * np.exp(start.log_density(x[:, None]))
    assert weights.sum() == pytest.approx(1.0, abs=1e-13)
    y = flow(x)
    return np.array([weights @ phi(y) for phi in functions])


@pytest.mark.parametrize("s", [0.3, 0.02])
@pytest.mark.parametrize("method", [EulerMaruyama(), ExponentialEuler("data"), StochasticHeun()], ids=lambda m: m.name)
def test_recursion_agrees_with_direct_quadrature_for_the_ode(s, method):
    schedule = VariancePreserving()
    grid = grids.uniform_log_snr(schedule, 32, schedule.T, 1e-3)
    target = two_mode_family(s, weight=0.3)
    functions = list(FUNCTIONS.values())
    numerical = weak1d.numerical_expectations(method, target, schedule, 0.0, grid, functions)
    direct = direct_ode_expectations(method, target, schedule, grid, functions)
    error = direct - weak1d.exact_expectations(target, schedule, grid[-1], functions)
    assert np.max(np.abs(error)) > 1e-4
    assert np.all(np.abs(numerical - direct) <= 1e-6 * np.abs(error) + 1e-9)


@pytest.mark.parametrize("s", [0.3, 0.02])
@pytest.mark.parametrize("method", [ExponentialEuler("data"), EulerMaruyama()], ids=lambda m: m.name)
def test_recursion_agrees_with_sampling_for_the_sde(s, method):
    schedule = VariancePreserving()
    grid = grids.uniform_log_snr(schedule, 16, schedule.T, 1e-3)
    target = two_mode_family(s, weight=0.3)
    functions = list(FUNCTIONS.values())
    numerical = weak1d.numerical_expectations(method, target, schedule, 1.0, grid, functions)
    n = 400_000
    rng = np.random.default_rng(11)
    problem = ReverseProblem(DiffusedTarget(target, schedule), 1.0)
    x = target.marginal(schedule, schedule.T).sample(n, rng)
    out = integrate(method, problem, grid, x, rng)[:, 0]
    for value, phi in zip(numerical, functions):
        samples = phi(out)
        assert value == pytest.approx(samples.mean(), abs=5 * samples.std() / np.sqrt(n))


def test_smooth_case_is_trusted_and_stays_inside_the_mesh():
    schedule = VariancePreserving()
    grid = grids.uniform_log_snr(schedule, 64, schedule.T, 1e-3)
    target = two_mode_family(0.3, weight=0.3)
    result = weak1d.weak_errors(ExponentialEuler("data"), target, schedule, 1.0, grid, FUNCTIONS)
    assert result.error.shape == result.error_coarse.shape == result.trusted.shape == (len(FUNCTIONS),)
    assert np.all(result.trusted)
    assert np.all(np.abs(result.error - result.error_coarse) <= 0.01 * np.abs(result.error))
    assert result.mass_outside < 1e-12
    numerical = weak1d.numerical_expectations(ExponentialEuler("data"), target, schedule, 1.0, grid, FUNCTIONS)
    assert result.error == pytest.approx(numerical - result.exact, abs=1e-15)


@pytest.mark.parametrize("eta", [0.0, 1.0])
def test_point_masses_with_a_positive_stopping_time(eta):
    schedule = VarianceExploding(T=10.0)
    grid = grids.uniform_log_snr(schedule, 24, schedule.T, 2e-3)
    target = two_mode_family(0.0, weight=0.3)
    result = weak1d.weak_errors(ExponentialEuler("noise"), target, schedule, eta, grid, FUNCTIONS)
    assert np.all(np.isfinite(result.error))
    assert np.all(np.isfinite(result.error_coarse))
    assert np.all(np.abs(result.error) < 1.0)
    assert result.exact[0] == pytest.approx(0.4, abs=1e-12)


def test_point_masses_need_a_positive_stopping_time():
    schedule = VarianceExploding(T=10.0)
    grid = grids.uniform_time(8, schedule.T, 0.0)
    with pytest.raises(ValueError):
        weak1d.numerical_expectations(EulerMaruyama(), two_mode_family(0.0), schedule, 1.0, grid, FUNCTIONS)
