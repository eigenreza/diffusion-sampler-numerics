import numpy as np
import pytest

from sampler_numerics.schedules import VarianceExploding, VariancePreserving
from sampler_numerics.targets import DiffusedTarget, GaussianMixture, two_mode_family

SCHEDULES = [VariancePreserving(), VariancePreserving(2.0, 2.0), VarianceExploding(T=10.0)]


def central_difference(function, t, step=1e-6):
    return (function(t + step) - function(t - step)) / (2 * step)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_alpha_and_sigma_satisfy_their_differential_equations(schedule):
    for t in np.linspace(0.05, 0.9, 7) * schedule.T:
        f, g2 = schedule.f(t), schedule.g2(t)
        assert central_difference(schedule.alpha, t) == pytest.approx(f * schedule.alpha(t), rel=1e-6, abs=1e-9)
        variance_rate = central_difference(lambda u: schedule.sigma(u) ** 2, t)
        assert variance_rate == pytest.approx(2 * f * schedule.sigma(t) ** 2 + g2, rel=1e-6)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_lambda_is_inverted_exactly(schedule):
    t = np.geomspace(1e-6, 1.0, 25) * schedule.T
    assert schedule.t_from_lam(schedule.lam(t)) == pytest.approx(t, rel=1e-9)
    assert np.all(np.diff(schedule.lam(t)) < 0)


def example_mixture(d=2):
    rng = np.random.default_rng(0)
    means = rng.normal(size=(3, d))
    factors = rng.normal(size=(3, d, d))
    covariances = factors @ np.transpose(factors, (0, 2, 1)) + 0.05 * np.eye(d)
    return GaussianMixture.from_covariances([0.2, 0.5, 0.3], means, covariances)


def test_score_matches_finite_differences_of_the_log_density():
    mixture = example_mixture()
    x = np.random.default_rng(1).normal(size=(20, 2))
    step = 1e-5
    numeric = np.empty_like(x)
    for i in range(2):
        shift = np.zeros(2)
        shift[i] = step
        numeric[:, i] = (mixture.log_density(x + shift) - mixture.log_density(x - shift)) / (2 * step)
    assert mixture.score(x) == pytest.approx(numeric, rel=1e-6, abs=1e-7)


def test_score_jacobian_matches_finite_differences_of_the_score():
    mixture = example_mixture()
    x = np.random.default_rng(2).normal(size=(10, 2))
    step = 1e-5
    numeric = np.empty((10, 2, 2))
    for j in range(2):
        shift = np.zeros(2)
        shift[j] = step
        numeric[:, :, j] = (mixture.score(x + shift) - mixture.score(x - shift)) / (2 * step)
    assert mixture.score_jacobian(x) == pytest.approx(numeric, rel=1e-5, abs=1e-6)


@pytest.mark.parametrize("schedule", SCHEDULES)
def test_marginal_agrees_with_noised_samples(schedule):
    mixture = example_mixture()
    rng = np.random.default_rng(3)
    t = 0.3 * schedule.T
    n = 400_000
    noised = schedule.alpha(t) * mixture.sample(n, rng) + schedule.sigma(t) * rng.standard_normal((n, 2))
    marginal = mixture.marginal(schedule, t)
    assert noised.mean(axis=0) == pytest.approx(marginal.mean(), abs=5 * np.sqrt(np.trace(marginal.cov()) / n))
    omega = np.array([[0.7, -0.4], [0.2, 1.1]]) / max(1.0, schedule.sigma(t))
    empirical = np.exp(1j * noised @ omega.T).mean(axis=0)
    assert empirical == pytest.approx(marginal.characteristic_function(omega), abs=5 / np.sqrt(n))


def test_exact_expectations_agree_with_samples():
    mixture = example_mixture()
    rng = np.random.default_rng(4)
    n = 400_000
    x = mixture.sample(n, rng)
    assert np.cov(x.T) == pytest.approx(mixture.cov(), abs=0.03)
    center, width = np.array([0.3, -0.2]), 0.8
    bump = np.exp(-0.5 * np.sum((x - center) ** 2, axis=1) / width**2)
    assert bump.mean() == pytest.approx(mixture.expected_bump(center, width), abs=5 * bump.std() / np.sqrt(n))
    assert mixture.responsibilities(x).mean(axis=1) == pytest.approx(mixture.weights, abs=5 / np.sqrt(n))


def test_single_gaussian_score_and_predictions_have_their_closed_forms():
    schedule = VariancePreserving()
    mean, variance = 0.7, 0.04
    diffused = DiffusedTarget(GaussianMixture([1.0], [[mean]], [[variance]]), schedule)
    x = np.linspace(-2, 2, 9)[:, None]
    for t in (0.01, 0.2, 0.9):
        alpha, sigma = schedule.alpha(t), schedule.sigma(t)
        v = alpha**2 * variance + sigma**2
        assert diffused.score(x, t) == pytest.approx(-(x - alpha * mean) / v)
        assert diffused.data_prediction(x, t) == pytest.approx((alpha * variance * x + sigma**2 * mean) / v)
        assert diffused.noise_prediction(x, t) == pytest.approx(sigma * (x - alpha * mean) / v)


def test_score_jacobian_near_a_mode_has_the_predicted_size():
    schedule = VariancePreserving()
    for s in (0.2, 0.05, 0.005):
        diffused = DiffusedTarget(two_mode_family(s), schedule)
        for t in (1e-4, 1e-2, 0.1):
            alpha, sigma = schedule.alpha(t), schedule.sigma(t)
            v = alpha**2 * s**2 + sigma**2
            at_mode = np.array([[alpha * 1.0]])
            assert diffused.score_jacobian(at_mode, t)[0, 0, 0] == pytest.approx(-1.0 / v, rel=1e-3)


def test_score_jacobian_between_two_equal_modes_has_its_closed_form():
    schedule = VariancePreserving()
    for s in (0.2, 0.05, 0.0):
        diffused = DiffusedTarget(two_mode_family(s), schedule)
        for t in (1e-2, 0.1, 0.5):
            alpha, sigma = schedule.alpha(t), schedule.sigma(t)
            v = alpha**2 * s**2 + sigma**2
            midpoint = np.zeros((1, 1))
            expected = -1.0 / v + alpha**2 / v**2
            assert diffused.score_jacobian(midpoint, t)[0, 0, 0] == pytest.approx(expected, rel=1e-9)


def test_point_masses_have_a_score_for_positive_times():
    diffused = DiffusedTarget(two_mode_family(0.0), VarianceExploding(T=10.0))
    x = np.array([[0.9], [1.2]])
    t = 0.05
    assert diffused.score(x, t) == pytest.approx(-(x - 1.0) / t**2, rel=1e-9)
    assert diffused.data_prediction(x, t) == pytest.approx(np.ones((2, 1)), rel=1e-9)


def test_distribution_and_quantile_functions_are_inverse():
    mixture = two_mode_family(0.1)
    u = np.linspace(0.001, 0.999, 101)
    assert mixture.cdf(mixture.quantile(u)) == pytest.approx(u, abs=1e-12)
