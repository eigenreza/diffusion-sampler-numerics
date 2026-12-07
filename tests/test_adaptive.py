"""Tests of the step-size controller for the deterministic sampler."""

import numpy as np
import pytest

from sampler_numerics import adaptive, gaussian
from sampler_numerics.problems import ReverseProblem
from sampler_numerics.schedules import VarianceExploding, VariancePreserving
from sampler_numerics.targets import DiffusedTarget


@pytest.mark.parametrize("schedule, t_end", [(VariancePreserving(), 1e-3), (VarianceExploding(), 2e-3)])
def test_controlled_run_reaches_the_end_and_counts_evaluations(schedule, t_end):
    lam_range = float(schedule.lam(t_end) - schedule.lam(schedule.T))
    runs = []
    for tolerance in (1e-1, 1e-2, 1e-3):
        run = adaptive.gaussian_run(schedule, 1.0, 0.03**2, schedule.T, t_end, adaptive.Controller(tolerance), lam_range / 10)
        assert run.grid[0] == schedule.T and run.grid[-1] == t_end
        assert np.all(np.diff(run.grid) < 0)
        assert run.accepted == len(run.grid) - 1
        assert run.evaluations == 2 * run.accepted + run.rejected
        runs.append(run)
    assert runs[0].evaluations < runs[1].evaluations < runs[2].evaluations


def test_calibration_meets_the_budget():
    schedule = VarianceExploding()
    lam_range = float(schedule.lam(2e-3) - schedule.lam(schedule.T))

    def run(tolerance):
        return adaptive.gaussian_run(schedule, 1.0, 0.1**2, schedule.T, 2e-3, adaptive.Controller(tolerance), lam_range / 16)

    tolerance, found = adaptive.calibrate(run, 32)
    assert found.evaluations <= 32
    assert found.evaluations >= 24
    assert tolerance > 0.0


def test_calibration_widens_the_range_when_its_upper_end_exceeds_the_budget():
    schedule = VariancePreserving()
    lam_range = float(schedule.lam(1e-3) - schedule.lam(schedule.T))

    def run(tolerance):
        return adaptive.gaussian_run(schedule, 1.0, 0.005**2, schedule.T, 1e-3, adaptive.Controller(tolerance), lam_range / 4)

    assert run(1e3).evaluations > 8
    tolerance, found = adaptive.calibrate(run, 8)
    assert tolerance > 1e3
    assert found.evaluations <= 8


def test_calibration_fails_when_no_tolerance_meets_the_budget():
    def run(tolerance):
        return adaptive.AdaptiveRun(np.array([1.0, 0.5]), 10, 1, 0)

    with pytest.raises(RuntimeError):
        adaptive.calibrate(run, 8)


class Recording(adaptive.Controller):
    """A controller that keeps the errors it is shown and never changes the step."""

    def factor(self, error):
        self.__dict__.setdefault("seen", []).append(error)
        return 1.0


def test_sample_based_error_agrees_with_the_exact_one_on_a_gaussian():
    schedule = VariancePreserving()
    mean, variance, t_a, t_b = 1.0, 0.04, 0.5, 0.4
    exact_controller, sample_controller = Recording(1e9), Recording(1e9)
    exact = adaptive.gaussian_run(schedule, mean, variance, t_a, t_b, exact_controller, 100.0)
    rng = np.random.default_rng(0)
    start_mean, start_variance = gaussian.exact_moments(mean, variance, schedule, t_a)
    x = start_mean + np.sqrt(start_variance) * rng.standard_normal((400_000, 1))
    problem = ReverseProblem(DiffusedTarget(gaussian.scalar_gaussian(mean, variance), schedule), 0.0)
    sampled = adaptive.sample_run(problem, x, t_a, t_b, sample_controller, 100.0)
    assert exact.accepted == sampled.accepted == 1
    assert sample_controller.seen[0] == pytest.approx(exact_controller.seen[0], rel=0.01)
