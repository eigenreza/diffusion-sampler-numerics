"""Exact optimal grids on one scale, and the bound for the grid uniform in the sine of the angle.

The first tests run small cases directly. The last ones compare the stored
result file with the numerical optimum of the study of time grids, and are
skipped in a tree where the experiments have not run yet.
"""

from pathlib import Path

import numpy as np
import pytest

from sampler_numerics import gaussian, optimal_grids
from sampler_numerics.experiments import grid_exact, grid_optimisation, grid_scale, setup
from sampler_numerics.integrators import ExponentialEuler
from sampler_numerics.reporting import read_json

ROOT = Path(__file__).resolve().parent.parent
STORED = ROOT / "results" / "grids" / "exact_optimum.json"
needs_results = pytest.mark.skipif(
    not STORED.exists() or not (ROOT / "results" / "grids" / "grids_vp.json").exists(),
    reason="no result files; run `python tasks.py all` first",
)


def test_without_noise_the_closed_form_grid_is_the_optimum():
    case = grid_exact.run_case("ve", 0.0, "kl", "G(0.05)", "held-out", 0.05, [8, 16])
    assert case["errors"]["optimum"] == case["errors"]["law"]
    assert "near_optimality" not in case


@pytest.mark.parametrize("process", ["vp", "ve"])
@pytest.mark.parametrize("objective", ["kl", "w2"])
def test_for_the_reverse_equation_the_optimum_is_below_the_closed_form_grid(process, objective):
    case = grid_exact.run_case(process, 1.0, objective, "G(0.2)", "held-out", 0.2, [8, 16, 32])
    optimum, closed = np.array(case["errors"]["optimum"]), np.array(case["errors"]["law"])
    assert np.all(optimum < closed)
    # The two grids come closer as the number of steps grows.
    assert np.all(np.diff(closed / optimum) < 0.0)


@pytest.mark.parametrize("process", ["vp", "ve"])
@pytest.mark.parametrize("width", [0.3, 0.05, 0.005])
def test_bound_for_the_grid_uniform_in_the_sine_holds(process, width):
    schedule = setup.SCHEDULES[process]
    t_start, t_end = schedule.T, setup.STOPPING_TIME[process]
    budgets = [4, 16, 64, 256]
    near = grid_exact.near_optimality(schedule, width, t_start, t_end, budgets)
    sines = np.sin(optimal_grids.angle(schedule, np.array([t_start, t_end]), width))
    assert near["threshold"] == pytest.approx(2.0 * (sines[0] - sines[1]) / sines[1])

    def variance_error(grid):
        result = gaussian.propagate(ExponentialEuler("data"), schedule, 1.0, grid, setup.TARGET_MEAN, width**2)
        return abs(float(result.variance_error / result.exact_variance))

    for n, factor in zip(budgets, near["factor"]):
        assert np.isfinite(factor) == (n > near["threshold"])
        uniform = variance_error(optimal_grids.law_grid(schedule, 1.0, width, n, t_start, t_end))
        best = variance_error(optimal_grids.reverse_equation_optimal_grid(schedule, width, n, t_start, t_end))
        assert best <= uniform * (1.0 + 1e-12)
        if np.isfinite(factor):
            assert uniform <= factor * best


@needs_results
def test_stored_file_has_every_case_once():
    cases = read_json(STORED)["cases"]
    keys = [(case["process"], case["eta"], case["objective"], case["target"]) for case in cases]
    assert len(set(keys)) == len(keys) == 2 * len(grid_exact.ETAS) * len(grid_optimisation.OBJECTIVES) * len(grid_scale.one_scale_targets())
    for case in cases:
        assert case["budgets"] == grid_optimisation.BUDGETS
        assert ("near_optimality" in case) == (case["eta"] == 1.0)


@needs_results
def test_numerical_optimum_agrees_with_the_exact_optimum():
    exact = {(case["process"], case["eta"], case["objective"], case["target"]): case for case in read_json(STORED)["cases"]}
    compared = 0
    for process in ("vp", "ve"):
        for case in read_json(ROOT / "results" / "grids" / f"grids_{process}.json")["cases"]:
            reference = exact.get((case["process"], case["eta"], case["objective"], case["target"]))
            if case["method"] != grid_exact.METHOD or reference is None:
                continue
            np.testing.assert_allclose(reference["errors"]["law"], case["errors"]["law"], rtol=1e-6)
            for budget in case["optimised"]:
                index = case["budgets"].index(int(budget))
                assert case["errors"]["optimised"][index] == pytest.approx(reference["errors"]["optimum"][index], rel=1e-6)
                compared += 1
    assert compared == len(exact) * len(grid_optimisation.OPTIMISED_BUDGETS)
