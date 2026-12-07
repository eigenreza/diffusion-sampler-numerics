import numpy as np
import pytest
from scipy import integrate as quadrature

from sampler_numerics import gaussian, grids
from sampler_numerics.integrators import (
    AdditiveNoiseSRK2,
    EulerMaruyama,
    ExponentialEuler,
    ExponentialMidpoint,
    HeunMidpointNoise,
    LawsonEuler,
    LawsonPlaten2,
    StochasticHeun,
    integrate,
)
from sampler_numerics.problems import ReverseProblem
from sampler_numerics.schedules import VarianceExploding, VariancePreserving
from sampler_numerics.targets import DiffusedTarget, two_mode_family

SCHEDULES = [VariancePreserving(), VarianceExploding(T=10.0)]
ETAS = [0.0, 0.6, 1.0]


def problem_for(schedule, eta, s=0.3):
    return ReverseProblem(DiffusedTarget(two_mode_family(s), schedule), eta)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("eta", ETAS)
@pytest.mark.parametrize("prediction", ["noise", "data"])
def test_both_semilinear_forms_add_up_to_the_drift(schedule, eta, prediction):
    problem = problem_for(schedule, eta)
    x = np.linspace(-2, 2, 7)[:, None]
    for t in np.array([0.02, 0.3, 0.8]) * schedule.T:
        split = problem.linear_rate(t, prediction) * x + problem.remainder(t, x, prediction)
        assert split == pytest.approx(problem.drift(t, x), rel=1e-10, abs=1e-12)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("eta", ETAS)
@pytest.mark.parametrize("prediction", ["noise", "data"])
def test_closed_forms_of_one_exact_step_agree_with_quadrature(schedule, eta, prediction):
    problem = problem_for(schedule, eta)
    t_a, t_b = 0.5 * schedule.T, 0.2 * schedule.T
    s = schedule

    def rate(t):
        return problem.linear_rate(t, prediction)

    def propagator_to_b(t):
        return np.exp(quadrature.quad(rate, t, t_b, epsabs=1e-13, epsrel=1e-13)[0])

    assert problem.propagator(t_a, t_b, prediction) == pytest.approx(propagator_to_b(t_a), rel=1e-9)

    def model_coefficient(t):
        if prediction == "noise":
            return 0.5 * problem.c * s.g2(t) / s.sigma(t)
        return -0.5 * problem.c * s.g2(t) * s.alpha(t) / s.sigma(t) ** 2

    weight = quadrature.quad(lambda t: propagator_to_b(t) * model_coefficient(t), t_a, t_b, epsabs=1e-12, epsrel=1e-12)[0]
    assert problem.model_weight(t_a, t_b, prediction) == pytest.approx(weight, rel=1e-8)

    variance = quadrature.quad(lambda t: propagator_to_b(t) ** 2 * eta**2 * s.g2(t), t_b, t_a, epsabs=1e-12, epsrel=1e-12)[0]
    assert problem.noise_std(t_a, t_b, prediction) ** 2 == pytest.approx(variance, rel=1e-8, abs=1e-14)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("eta", ETAS)
def test_data_form_exponential_euler_is_exact_for_a_point_mass(schedule, eta):
    grid = grids.uniform_log_snr(schedule, 3, schedule.T, 1e-3 * schedule.T)
    result = gaussian.propagate(ExponentialEuler("data"), schedule, eta, grid, mean=0.8, variance=0.0)
    assert result.mean == pytest.approx(result.exact_mean, rel=1e-12)
    assert result.variance == pytest.approx(result.exact_variance, rel=1e-10)


@pytest.mark.parametrize("schedule", [VariancePreserving(), VarianceExploding()])
@pytest.mark.parametrize("eta", [0.0, 1.0])
@pytest.mark.parametrize("stop", [1e-2, 1e-4])
def test_first_order_lawson_step_in_data_form_has_a_known_mean_error_for_a_point_mass(schedule, eta, stop):
    # On a grid uniform in lambda with step h the numerical mean of z = x / alpha obeys
    # mu_{k+1} = E (mu_k + c h m), E = exp(-c h), so its error is known in closed form.
    steps, m = 12, 0.8
    grid = grids.uniform_log_snr(schedule, steps, schedule.T, stop * schedule.T)
    result = gaussian.propagate(LawsonEuler("data"), schedule, eta, grid, mean=m, variance=0.0)
    c = 1.0 + eta**2
    span = float(schedule.lam(grid[-1]) - schedule.lam(grid[0]))
    x = c * span / steps
    phi = (1.0 - np.exp(-x) * (1.0 + x)) / (1.0 - np.exp(-x))
    predicted = -float(schedule.alpha(grid[-1])) * m * (1.0 - np.exp(-c * span)) * phi
    assert result.mean - result.exact_mean == pytest.approx(predicted, rel=1e-9)


@pytest.mark.parametrize("schedule", [VariancePreserving(), VarianceExploding()])
@pytest.mark.parametrize("exponent", [1.0, 2.0, 4.0])
def test_deterministic_exponential_step_on_a_grid_to_zero_obeys_its_two_sided_bound(schedule, exponent):
    # With rho = sigma / alpha, theta = arctan(rho / s) and h the step in lambda, the
    # distance to N(m, s^2) is s (1 - prod cos(theta_k - theta_{k+1})). It is at most
    # (pi / 4) max_k min(s h_k / 2, rho_k - rho_{k+1}), and its largest value over s is
    # at least phi^(-5/2) times the last positive rho, phi the golden ratio.
    steps = 48
    grid = grids.graded_time(steps, schedule.T, 0.0, exponent)
    rho = np.array([float(schedule.sigma(t) / schedule.alpha(t)) for t in grid])
    drop = rho[:-1] - rho[1:]
    with np.errstate(divide="ignore"):
        h = np.log(rho[:-1] / rho[1:])
    golden = (1.0 + np.sqrt(5.0)) / 2.0
    widths = [1.0, 0.1, 0.01, rho[-2] / np.sqrt(golden)]
    distances = []
    for s in widths:
        result = gaussian.propagate(ExponentialEuler("data"), schedule, 0.0, grid, mean=1.0, variance=s**2)
        theta = np.arctan(rho / s)
        distance = s * (1.0 - np.prod(np.cos(theta[:-1] - theta[1:])))
        assert float(result.wasserstein2) == pytest.approx(distance, rel=1e-8, abs=1e-13)
        assert distance <= np.pi / 4.0 * np.max(np.minimum(s * h / 2.0, drop)) * (1.0 + 1e-12)
        distances.append(distance)
    assert max(distances) >= golden**-2.5 * rho[-2] * (1.0 - 1e-12)


@pytest.mark.parametrize("schedule", [VariancePreserving(), VarianceExploding()])
@pytest.mark.parametrize("eta", [0.5, 1.0])
@pytest.mark.parametrize("steps", [8, 12, 64])
def test_first_order_exponential_step_in_noise_form_has_a_known_variance_for_a_point_mass(schedule, eta, steps):
    # On a grid uniform in lambda with step h the ratio r of the numerical to the exact
    # variance obeys r_{k+1} = a^2 r_k + eta^2 (e^{2h} - 1), a = 1 - eta^2 (e^h - 1).
    # Its fixed point is 1 + c (e^h - 1) / (2 - eta^2 (e^h - 1)), and the mean is exact.
    m = 0.8
    grid = grids.uniform_log_snr(schedule, steps, schedule.T, 1e-3 * schedule.T)
    result = gaussian.propagate(ExponentialEuler("noise"), schedule, eta, grid, mean=m, variance=0.0)
    h = float(schedule.lam(grid[-1]) - schedule.lam(grid[0])) / steps
    growth = np.exp(h) - 1.0
    a = 1.0 - eta**2 * growth
    predicted = (1.0 + eta**2) * growth / (2.0 - eta**2 * growth) * (1.0 - a ** (2 * steps))
    assert result.variance / result.exact_variance - 1.0 == pytest.approx(predicted, rel=1e-8)
    assert result.mean == pytest.approx(result.exact_mean, abs=1e-12)


ALL_METHODS = [
    EulerMaruyama(),
    StochasticHeun(),
    HeunMidpointNoise(),
    AdditiveNoiseSRK2(),
    ExponentialEuler("noise"),
    ExponentialEuler("data"),
    ExponentialMidpoint("noise"),
    ExponentialMidpoint("data"),
    LawsonEuler("noise"),
    LawsonEuler("data"),
    LawsonPlaten2("noise"),
    LawsonPlaten2("data"),
]


def observed_order(method, schedule, eta, variance, steps=(64, 128, 256, 512)):
    """Slope of the variance error against the step on a grid that stops well before the data end."""
    errors = []
    for n in steps:
        grid = grids.uniform_time(n, schedule.T, 0.1 * schedule.T)
        result = gaussian.propagate(method, schedule, eta, grid, mean=0.8, variance=variance)
        errors.append(abs(result.variance_error))
    return np.polyfit(np.log(steps), np.log(errors), 1)[0] * -1.0


@pytest.mark.parametrize("eta", [0.0, 1.0])
@pytest.mark.parametrize("method", ALL_METHODS, ids=lambda m: m.name)
def test_classical_orders_on_a_wide_gaussian_target(method, eta):
    schedule = VariancePreserving(2.0, 2.0)
    assert method.order - 0.1 < observed_order(method, schedule, eta, 0.5) < method.order + 0.2


def test_tableau_of_the_additive_noise_method_satisfies_the_conditions_of_weak_order_two():
    assert AdditiveNoiseSRK2().order_conditions() == pytest.approx(
        {"alpha.1": 1.0, "alpha.A1": 0.5, "alpha.(b1^2+b2^2)": 0.5, "alpha.b1": 0.5}
    )


@pytest.mark.parametrize("eta", [0.0, 1.0])
def test_three_heun_type_methods_coincide_for_a_constant_noise_coefficient(eta):
    # With a constant rate, g is constant and tau is proportional to t, so the
    # midpoint value and the mean of the end values of g agree, and all three
    # schemes are the same member of the additive-noise class.
    schedule = VariancePreserving(2.0, 2.0)
    problem = problem_for(schedule, eta)
    x = np.linspace(-2, 2, 9)[:, None]
    xi = np.linspace(-1.5, 1.5, 9)[None, :, None]
    reference = AdditiveNoiseSRK2().step(problem, 0.6, 0.45, x, xi)
    assert StochasticHeun().step(problem, 0.6, 0.45, x, xi) == pytest.approx(reference, rel=1e-12)
    assert HeunMidpointNoise().step(problem, 0.6, 0.45, x, xi) == pytest.approx(reference, rel=1e-12)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_exponential_midpoint_steps_equal_the_printed_schemes(schedule):
    s = schedule
    t_a, t_b = 0.5 * s.T, 0.3 * s.T
    h = float(s.lam(t_b) - s.lam(t_a))
    t_s = float(s.t_from_lam(s.lam(t_a) + 0.5 * h))
    alpha, sigma = (lambda t: float(s.alpha(t))), (lambda t: float(s.sigma(t)))
    x = np.linspace(-2, 2, 9)[:, None]
    z = np.stack([np.linspace(-1, 1, 9)[:, None], np.linspace(1.2, -0.7, 9)[:, None]])

    ode = problem_for(s, 0.0)
    eps, x0 = ode.diffused.noise_prediction, ode.diffused.data_prediction
    # DPM-Solver-2, noise prediction, probability-flow ODE.
    u = alpha(t_s) / alpha(t_a) * x - sigma(t_s) * np.expm1(0.5 * h) * eps(x, t_a)
    printed = alpha(t_b) / alpha(t_a) * x - sigma(t_b) * np.expm1(h) * eps(u, t_s)
    assert ExponentialMidpoint("noise").step(ode, t_a, t_b, x, z) == pytest.approx(printed, rel=1e-11)
    # DPM-Solver++(2S) with r = 1/2, data prediction, probability-flow ODE.
    u = sigma(t_s) / sigma(t_a) * x - alpha(t_s) * np.expm1(-0.5 * h) * x0(x, t_a)
    printed = sigma(t_b) / sigma(t_a) * x - alpha(t_b) * np.expm1(-h) * x0(u, t_s)
    assert ExponentialMidpoint("data").step(ode, t_a, t_b, x, z) == pytest.approx(printed, rel=1e-11)

    sde = problem_for(s, 1.0)
    eps = sde.diffused.noise_prediction
    # SEEDS-2, noise prediction, reverse SDE; the sign of the noise is free.
    u = alpha(t_s) / alpha(t_a) * x - 2 * sigma(t_s) * np.expm1(0.5 * h) * eps(x, t_a) + sigma(t_s) * np.sqrt(np.expm1(h)) * z[0]
    printed = (
        alpha(t_b) / alpha(t_a) * x
        - 2 * sigma(t_b) * np.expm1(h) * eps(u, t_s)
        + sigma(t_b) * (np.sqrt(np.exp(2 * h) - np.exp(h)) * z[0] + np.sqrt(np.expm1(h)) * z[1])
    )
    assert ExponentialMidpoint("noise").step(sde, t_a, t_b, x, z) == pytest.approx(printed, rel=1e-11)


def lawson_setting(schedule, eta):
    """The sampling equation in z = x / alpha and lambda, data-prediction form, as three functions."""
    problem = problem_for(schedule, eta)
    s = schedule

    def g0(lam, zeta):
        t = float(s.t_from_lam(lam))
        return problem.c * problem.diffused.data_prediction(float(s.alpha(t)) * zeta, t)

    def g1(lam, zeta):
        return np.sqrt(2.0) * eta * np.exp(-lam) * np.ones_like(zeta)

    return problem, -problem.c, g0, g1


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("eta", [0.0, 1.0])
def test_lawson_steps_equal_the_general_schemes_for_one_noise(schedule, eta):
    s = schedule
    problem, A0, g0, g1 = lawson_setting(s, eta)
    t_a, t_b = 0.5 * s.T, 0.3 * s.T
    lam_a, lam_b = float(s.lam(t_a)), float(s.lam(t_b))
    h = lam_b - lam_a
    x = np.linspace(-2, 2, 9)[:, None]
    xi = np.linspace(-1.5, 1.5, 9)[None, :, None]
    y = x / float(s.alpha(t_a))
    dW = np.sqrt(h) * xi[0]

    # Scheme (2.13): Euler-Maruyama in the transformed variable, then the exponential.
    printed = np.exp(A0 * h) * (y + g0(lam_a, y) * h + g1(lam_a, y) * dW)
    assert LawsonEuler("data").step(problem, t_a, t_b, x, xi) == pytest.approx(float(s.alpha(t_b)) * printed, rel=1e-11)

    # Scheme (7.2) with all four stages, written for a noise coefficient that may depend on the state.
    L = A0 * h
    H2 = y + g0(lam_a, y) * h + g1(lam_a, y) * dW
    H3 = y + g0(lam_a, y) * h + g1(lam_a, y) * np.sqrt(h)
    H4 = y + g0(lam_a, y) * h - g1(lam_a, y) * np.sqrt(h)
    plus = np.exp(-L) * g1(lam_b, np.exp(L) * H3)
    minus = np.exp(-L) * g1(lam_b, np.exp(L) * H4)
    v = (
        y
        + 0.5 * h * (np.exp(-L) * g0(lam_b, np.exp(L) * H2) + g0(lam_a, y))
        + 0.25 * (plus + 2.0 * g1(lam_a, y) + minus) * dW
        + 0.25 * (plus - minus) * (dW**2 - h) / np.sqrt(h)
    )
    printed = np.exp(L) * v
    assert LawsonPlaten2("data").step(problem, t_a, t_b, x, xi) == pytest.approx(float(s.alpha(t_b)) * printed, rel=1e-11)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_lawson_schemes_solve_the_homogeneous_linear_equation_exactly(schedule):
    # For a point mass at zero the data prediction vanishes, and with eta = 0
    # the equation in z and lambda is the homogeneous linear equation.
    grid = grids.uniform_log_snr(schedule, 3, schedule.T, 1e-2 * schedule.T)
    for method in (LawsonEuler("data"), LawsonPlaten2("data")):
        result = gaussian.propagate(method, schedule, 0.0, grid, mean=0.0, variance=0.0)
        assert result.variance == pytest.approx(result.exact_variance, rel=1e-12)


def test_a_lawson_step_in_lambda_needs_a_positive_end_time():
    schedule = VariancePreserving()
    with pytest.raises(ValueError):
        gaussian.propagate(LawsonEuler("data"), schedule, 1.0, grids.uniform_time(4, schedule.T, 0.0), 0.8, 0.09)


@pytest.mark.parametrize("schedule", SCHEDULES)
@pytest.mark.parametrize("method", [m for m in ALL_METHODS if m.noise_inputs == 1 or m.name.startswith("exp")], ids=lambda m: m.name)
def test_noise_parts_have_the_variance_that_the_step_injects(schedule, method):
    # The step is run on a point mass at zero from the state zero with one unit
    # input, so its output is the coefficient of that input. For the methods
    # that sample a stochastic integral exactly, this coefficient is eta times
    # the root of the integral of the squared weight.
    problem = ReverseProblem(gaussian.DiagonalGaussian(np.zeros(1), np.zeros(1), schedule), 1.0)
    t_a, t_b = 0.5 * schedule.T, 0.3 * schedule.T
    parts = method.noise_parts(problem, t_a, t_b)
    assert len(parts) == method.noise_inputs
    for t_high, t_low, weight in parts:
        assert t_b <= t_low < t_high <= t_a
        assert quadrature.quad(lambda t: float(weight(np.array(t))) ** 2, t_low, t_high)[0] > 0.0
    if isinstance(method, ExponentialEuler):
        t_high, t_low, weight = parts[0]
        variance = quadrature.quad(lambda t: float(weight(np.array(t))) ** 2, t_low, t_high, epsabs=1e-13, epsrel=1e-12)[0]
        assert variance == pytest.approx(problem.noise_std(t_a, t_b, method.prediction) ** 2, rel=1e-8)


def test_score_evaluations_are_counted_with_a_first_order_last_step():
    schedule = VariancePreserving()
    to_zero = grids.uniform_time(8, schedule.T, 0.0)
    stopped = grids.uniform_time(8, schedule.T, 1e-3)
    assert EulerMaruyama().evaluations(to_zero) == 8
    assert StochasticHeun().evaluations(to_zero) == 16
    assert StochasticHeun(euler_last=True).evaluations(to_zero) == 15
    assert StochasticHeun(euler_last=True).evaluations(stopped) == 16
    assert ExponentialMidpoint("data").evaluations(to_zero) == 15
    for method in (StochasticHeun(euler_last=True), ExponentialMidpoint("noise"), AdditiveNoiseSRK2(euler_last=True)):
        problem = problem_for(schedule, 1.0)
        integrate(method, problem, to_zero, np.zeros((3, 1)), np.random.default_rng(0))
        assert problem.evaluations == method.evaluations(to_zero)


def test_recursion_treats_an_array_of_targets_like_separate_targets():
    schedule = VariancePreserving()
    grid = grids.uniform_log_snr(schedule, 16, schedule.T, 1e-3)
    widths = np.array([1.0, 0.1, 0.01, 0.0])
    for method in (StochasticHeun(), ExponentialMidpoint("noise"), LawsonPlaten2("data")):
        together = gaussian.propagate(method, schedule, 1.0, grid, np.full(4, 0.8), widths**2)
        for i, width in enumerate(widths):
            alone = gaussian.propagate(method, schedule, 1.0, grid, 0.8, width**2)
            assert together.mean[i] == pytest.approx(alone.mean, rel=1e-13)
            assert together.variance[i] == pytest.approx(alone.variance, rel=1e-13)


def test_coefficients_of_a_step_do_not_depend_on_how_the_gaussian_target_is_stored():
    schedule = VariancePreserving()
    as_mixture = ReverseProblem(DiffusedTarget(gaussian.scalar_gaussian(0.8, 0.09), schedule), 1.0)
    as_diagonal = ReverseProblem(gaussian.DiagonalGaussian(np.array([0.8]), np.array([0.09]), schedule), 1.0)
    for method in ALL_METHODS:
        first = gaussian.affine_coefficients(method, as_mixture, 0.5, 0.4)
        second = gaussian.affine_coefficients(method, as_diagonal, 0.5, 0.4)
        for a, b in zip(first, second):
            assert a == pytest.approx(b, rel=1e-12, abs=1e-14)


def test_exact_moments_agree_with_sampling():
    schedule = VariancePreserving()
    eta, mean, variance = 1.0, 0.8, 0.09
    grid = grids.uniform_time(20, schedule.T, 0.0)
    n = 400_000
    to_zero, stopped = grid, grids.uniform_time(20, schedule.T, 1e-2)
    for method in ALL_METHODS:
        grid = stopped if method.name.startswith("lawson") else to_zero
        exact = gaussian.propagate(method, schedule, eta, grid, mean, variance)
        rng = np.random.default_rng(5)
        start_mean, start_variance = gaussian.exact_moments(mean, variance, schedule, schedule.T)
        x = start_mean + np.sqrt(start_variance) * rng.standard_normal((n, 1))
        problem = ReverseProblem(DiffusedTarget(gaussian.scalar_gaussian(mean, variance), schedule), eta)
        out = integrate(method, problem, grid, x, rng)
        assert out.mean() == pytest.approx(exact.mean, abs=5 * np.sqrt(exact.variance / n))
        assert out.var() == pytest.approx(exact.variance, rel=5 * np.sqrt(2 / n))
        assert problem.evaluations == method.evaluations(grid)


def test_sampler_reaches_a_mixture_target():
    schedule = VariancePreserving()
    target = two_mode_family(0.3, weight=0.3)
    problem = ReverseProblem(DiffusedTarget(target, schedule), eta=1.0)
    rng = np.random.default_rng(6)
    n = 100_000
    x = target.marginal(schedule, schedule.T).sample(n, rng)
    out = integrate(ExponentialEuler("data"), problem, grids.uniform_log_snr(schedule, 200, schedule.T, 1e-4), x, rng)
    assert out.mean() == pytest.approx(target.mean()[0], abs=0.02)
    assert (out < 0).mean() == pytest.approx(0.3, abs=0.01)
