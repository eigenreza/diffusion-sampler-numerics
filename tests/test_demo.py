"""Tests of the pure functions behind the demo pages."""

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "demo"))

import core  # noqa: E402
import results  # noqa: E402

from sampler_numerics.experiments import findings  # noqa: E402
from sampler_numerics.integrators import integrate  # noqa: E402
from sampler_numerics.problems import ReverseProblem  # noqa: E402
from sampler_numerics.targets import DiffusedTarget  # noqa: E402

FIRST_VIEW = ("Euler-Maruyama", "Uniform in time", 20, 1.0)
STAGES = {
    "Euler-Maruyama": 1,
    "Exponential Euler, data form": 1,
    "Stochastic Heun": 2,
    "Exponential midpoint, data form": 2,
}


def test_the_offered_methods_and_grids_have_the_expected_names():
    assert list(core.METHODS) == list(STAGES)
    assert core.GRIDS == {
        "Uniform in time": "Us",
        "Uniform in log signal-to-noise ratio": "L",
        "Polynomial in noise-to-signal ratio": "K",
    }


@pytest.mark.parametrize("grid_name", list(core.GRIDS))
def test_grids_decrease_from_the_final_time_to_the_stopping_time(grid_name):
    grid = core.make_grid(grid_name, 8)
    assert grid.shape == (9,)
    assert np.all(np.diff(grid) < 0.0)
    assert grid[0] == core.schedule().T
    assert grid[-1] == core.stopping_time()


def test_region_probabilities_agree_with_a_large_exact_sample():
    law = core.reference_law()
    probabilities = core.region_probabilities(law)
    assert probabilities.shape == (len(core.REGION_NAMES),)
    # The quadrants cover the plane, and each one holds almost exactly one mode.
    assert probabilities[:4].sum() == pytest.approx(1.0, abs=1e-12)
    assert probabilities[:4] == pytest.approx(core.MODE_WEIGHTS, abs=1e-9)
    n = 400_000
    shares = core.region_shares(law.sample(n, np.random.default_rng(3)))
    standard_errors = np.sqrt(probabilities * (1.0 - probabilities) / n)
    assert np.all(np.abs(shares - probabilities) < 5.0 * standard_errors)


def test_noise_level_bounds_the_error_of_exact_samples():
    law = core.reference_law()
    rng = np.random.default_rng(4)
    draws = [core.cloud_error(law.sample(core.N_PARTICLES, rng), law) for _ in range(300)]
    exceeded = np.mean([draw["error"] > draw["noise_level"] for draw in draws])
    assert exceeded <= core.NOISE_LEVEL_RISK


def test_first_view_has_the_expected_shapes_and_a_finite_error():
    method_name, grid_name, n_steps, eta = FIRST_VIEW
    run = core.run_sampler(method_name, grid_name, n_steps, eta)
    assert run.grid.shape == (n_steps + 1,)
    assert run.clouds.shape == (n_steps + 1, core.N_PARTICLES, 2)
    assert np.all(np.isfinite(run.clouds))
    assert run.shares.shape == run.probabilities.shape == (len(core.REGION_NAMES),)
    assert np.isfinite(run.error) and 0.0 <= run.error <= 1.0
    assert run.error == pytest.approx(np.max(np.abs(run.shares - run.probabilities)))
    assert 0.0 < run.noise_level < 0.1
    assert run.evaluations == n_steps


@pytest.mark.parametrize("method_name", list(STAGES))
def test_evaluation_count_equals_the_number_of_calls_of_the_score(method_name, monkeypatch):
    calls = []
    original = DiffusedTarget.score

    def counted(self, x, t):
        calls.append(t)
        return original(self, x, t)

    monkeypatch.setattr(DiffusedTarget, "score", counted)
    n_steps = 6
    run = core.run_sampler(method_name, "Uniform in log signal-to-noise ratio", n_steps, 1.0, n_particles=50)
    assert run.evaluations == STAGES[method_name] * n_steps
    assert len(calls) == run.evaluations


@pytest.mark.parametrize("method_name", list(STAGES))
@pytest.mark.parametrize("eta", [0.0, 1.0])
def test_last_cloud_equals_one_pass_of_the_integrator_over_the_whole_grid(method_name, eta):
    n_particles, seed = 200, 11
    run = core.run_sampler(method_name, "Polynomial in noise-to-signal ratio", 7, eta, n_particles=n_particles, seed=seed)
    rng = np.random.default_rng(seed)
    start = core.target().marginal(core.schedule(), float(run.grid[0])).sample(n_particles, rng)
    problem = ReverseProblem(DiffusedTarget(core.target(), core.schedule()), eta)
    expected = integrate(core.make_method(method_name), problem, run.grid, start, rng)
    assert run.clouds[0] == pytest.approx(start, abs=0.0)
    assert run.clouds[-1] == pytest.approx(expected, rel=1e-12, abs=1e-12)


def test_runs_repeat_exactly_and_share_the_starting_cloud():
    first = core.run_sampler(*FIRST_VIEW)
    again = core.run_sampler(*FIRST_VIEW)
    other = core.run_sampler("Exponential midpoint, data form", "Polynomial in noise-to-signal ratio", 5, 0.0)
    assert np.array_equal(first.clouds, again.clouds)
    assert np.array_equal(first.clouds[0], other.clouds[0])


def test_finer_grid_gives_a_smaller_error_in_a_clear_case():
    coarse = core.run_sampler("Euler-Maruyama", "Uniform in time", 10, 1.0)
    fine = core.run_sampler("Euler-Maruyama", "Uniform in time", 40, 1.0)
    assert coarse.error > 3.0 * coarse.noise_level
    assert fine.error < 0.5 * coarse.error


def test_the_steps_of_the_instructions_on_the_page_hold():
    method_name, grid_name, n_steps, eta = FIRST_VIEW
    first = core.run_sampler(method_name, grid_name, n_steps, eta)
    halved = core.run_sampler(method_name, grid_name, n_steps // 2, eta)
    heun = core.run_sampler("Stochastic Heun", grid_name, n_steps // 2, eta)
    assert first.error > 2.0 * first.noise_level
    assert halved.error > first.error
    assert heun.evaluations == first.evaluations
    assert heun.error < 0.5 * first.error


# The pages "Compare methods" and "Time grids".

USUAL = list(results.GRIDS)


def test_the_samplers_of_the_comparison_carry_the_names_of_the_findings():
    assert list(results.METHOD_LABELS) == list(findings.METHODS)
    for method, label in results.METHOD_LABELS.items():
        assert label[0].lower() + label[1:] == findings.METHODS[method][0].lower() + findings.METHODS[method][1:]
    assert set(results.METHOD_FAMILY) == set(results.METHOD_LABELS)
    assert len(set(results.METHOD_FAMILY.values())) == len(results.METHOD_FAMILY)


def test_the_comparison_offers_the_grids_of_the_first_page():
    assert results.GRIDS == core.GRIDS
    assert results.WIDTHS == (1.0, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001)


@pytest.mark.parametrize("eta", [0.0, 1.0])
@pytest.mark.parametrize("grid_name", USUAL)
def test_stored_curves_hold_every_sampler_at_the_stored_costs(eta, grid_name):
    methods = results.stored_methods(eta, grid_name)
    expected = [name for name in results.METHOD_LABELS if eta > 0.0 or name != "heun-midpoint-noise"]
    assert methods == expected
    for width in results.WIDTHS:
        curves = results.method_curves(eta, grid_name, width)
        assert list(curves) == methods
        for evaluations, errors in curves.values():
            assert list(evaluations) == [2**power for power in range(3, 15)]
            assert errors.shape == evaluations.shape


@pytest.mark.parametrize("eta", [0.0, 1.0])
@pytest.mark.parametrize("grid_name", USUAL)
def test_a_live_run_at_a_stored_cost_lies_on_the_stored_curve(eta, grid_name):
    for width in (0.3, 0.003):
        curves = results.method_curves(eta, grid_name, width)
        for method, (evaluations, errors) in curves.items():
            for budget in (8, 64, 512):
                used, error = results.live_error(method, eta, grid_name, width, budget)
                stored = errors[list(evaluations).index(budget)]
                assert used == budget
                assert error == pytest.approx(stored, rel=1e-6, abs=1e-12)


def test_a_live_run_reports_the_evaluations_that_it_uses():
    assert results.live_error("euler-maruyama", 1.0, "Uniform in time", 0.03, 25)[0] == 25
    assert results.live_error("heun", 1.0, "Uniform in time", 0.03, 25)[0] == 24


def test_the_steps_of_the_instructions_on_the_comparison_page_hold():
    in_time = "Uniform in time"
    in_lambda = "Uniform in log signal-to-noise ratio"
    wide = results.live_error("heun", 1.0, in_time, 0.03, 64)[1]
    narrow = results.live_error("heun", 1.0, in_time, 0.003, 64)[1]
    wide_lambda = results.live_error("heun", 1.0, in_lambda, 0.03, 64)[1]
    narrow_lambda = results.live_error("heun", 1.0, in_lambda, 0.003, 64)[1]
    assert narrow > 10.0 * wide
    assert narrow_lambda < narrow / 1000.0
    assert max(wide_lambda, narrow_lambda) < 2.0 * min(wide_lambda, narrow_lambda)


@pytest.mark.parametrize("eta", results.GRID_ETAS)
@pytest.mark.parametrize("width", results.GRID_WIDTHS)
def test_the_closed_form_grid_of_the_page_is_the_stored_one(eta, width):
    case = results.grid_case(eta, width)
    forward = results.schedule()
    for budget in results.GRID_BUDGETS:
        index = case["budgets"].index(budget)
        assert results.closed_form_error(eta, width, width, budget) == pytest.approx(case["errors"]["law"][index], rel=1e-6)
        steps = np.diff(forward.lam(results.closed_form_grid(eta, width, budget)))
        assert np.allclose(steps, case["optimised"][str(budget)]["law_steps"], rtol=1e-6, atol=1e-9)


@pytest.mark.parametrize("budget", results.GRID_BUDGETS)
def test_all_grids_of_the_picture_share_their_ends_and_increase(budget):
    forward = results.schedule()
    ends = (float(forward.lam(forward.T)), float(forward.lam(results.stopping_time())))
    points = results.grid_points(1.0, 0.3, 0.02, budget)
    assert list(points) == USUAL + [results.CLOSED_FORM, results.OPTIMIZED]
    for values in points.values():
        assert values.shape == (budget + 1,)
        assert np.all(np.diff(values) > 0.0)
        assert values[0] == pytest.approx(ends[0], abs=1e-6)
        assert values[-1] == pytest.approx(ends[1], abs=1e-6)


def test_the_optimized_grid_is_never_worse_than_the_other_grids_of_the_table():
    for eta in results.GRID_ETAS:
        for width in results.GRID_WIDTHS:
            for budget in results.GRID_BUDGETS:
                errors = results.grid_errors(eta, width, width, budget)
                assert list(errors) == USUAL + [results.CLOSED_FORM, results.OPTIMIZED]
                assert errors[results.OPTIMIZED] <= min(errors.values()) * (1.0 + 1e-6)


def test_the_steps_of_the_instructions_on_the_page_of_time_grids_hold():
    first = results.grid_errors(1.0, 0.3, 0.3, 16)
    usual = [first[name] for name in USUAL]
    assert first[results.CLOSED_FORM] < min(usual) / 5.0
    wrong = results.grid_errors(1.0, 0.3, 0.005, 16)
    assert 9.0 * max(usual) < wrong[results.CLOSED_FORM] < 11.0 * max(usual)
    without_noise = results.grid_errors(0.0, 0.3, 0.3, 16)
    assert without_noise[results.CLOSED_FORM] == pytest.approx(without_noise[results.OPTIMIZED], rel=1e-6)
    # Most points of the usual grids lie on the noise side of the marked line.
    line = results.crossover(0.3)
    points = results.grid_points(1.0, 0.3, 0.3, 16)
    for name in USUAL:
        assert np.sum(points[name] < line) > len(points[name]) / 2
    assert results.crossover(0.005) is None
