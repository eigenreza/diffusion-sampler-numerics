"""The closed-form grid built for a wrong width of the data.

The first tests run two small cases directly. The last ones compare the
stored result file with the result files of the study of time grids, and are
skipped in a tree where the experiments have not run yet.
"""

from pathlib import Path

import numpy as np
import pytest

from sampler_numerics.experiments import grid_optimisation, grid_scale
from sampler_numerics.reporting import read_json

ROOT = Path(__file__).resolve().parent.parent
STORED = ROOT / "results" / "grids" / "scale_factor.json"
needs_results = pytest.mark.skipif(
    not STORED.exists() or not (ROOT / "results" / "grids" / "grids_vp.json").exists(),
    reason="no result files; run `python tasks.py all` first",
)


def test_targets_are_the_one_scale_targets_of_the_study():
    targets = grid_scale.one_scale_targets()
    assert set(targets) == {"G(0.3)", "G(0.03)", "G(0.2)", "G(0.05)", "G(0.02)", "G(0.005)"}
    assert targets["G(0.3)"] == ("fitting", pytest.approx(0.3))
    assert targets["G(0.005)"] == ("held-out", pytest.approx(0.005))


def test_every_factor_has_its_own_name_and_none_is_one():
    names = [grid_scale.grid_name(factor) for factor in grid_scale.FACTORS]
    assert len(set(names)) == len(names)
    assert 1.0 not in grid_scale.FACTORS
    assert grid_scale.grid_name(0.25) == "scale-times-0.25"


@pytest.mark.parametrize("process", ["vp", "ve"])
def test_without_noise_no_wrong_width_beats_the_right_width(process):
    # For eta = 0 the grid built for the right width is the optimal grid, so every other grid has a larger error.
    case = grid_scale.run_case(process, 0.0, "kl", "G(0.05)", "held-out", 0.05, [8, 16])
    right = np.array(case["errors"]["law"])
    for factor in grid_scale.FACTORS:
        wrong = np.array(case["errors"][grid_scale.grid_name(factor)])
        assert np.all(wrong > right), factor


def test_the_loss_grows_with_the_error_of_the_width():
    case = grid_scale.run_case("vp", 1.0, "kl", "G(0.05)", "held-out", 0.05, [32])
    value = {factor: case["errors"][grid_scale.grid_name(factor)][0] for factor in grid_scale.FACTORS}
    assert value[0.5] < value[0.25] < value[0.1]
    assert value[2.0] < value[4.0] < value[10.0]


@needs_results
def test_stored_file_has_every_case_once():
    payload = read_json(STORED)
    assert payload["factors"] == grid_scale.FACTORS
    etas = grid_optimisation.METHODS[grid_scale.METHOD][1]
    keys = [(case["process"], case["eta"], case["objective"], case["target"]) for case in payload["cases"]]
    assert len(set(keys)) == len(keys) == 2 * len(etas) * len(grid_optimisation.OBJECTIVES) * len(grid_scale.one_scale_targets())
    for case in payload["cases"]:
        assert case["budgets"] == grid_optimisation.BUDGETS
        for values in case["errors"].values():
            assert len(values) == len(case["budgets"])
            assert np.all(np.isfinite(values)) and np.all(np.array(values) > 0.0)


@needs_results
def test_right_width_and_grid_L_agree_with_the_study_of_time_grids():
    stored = {}
    for process in ("vp", "ve"):
        for case in read_json(ROOT / "results" / "grids" / f"grids_{process}.json")["cases"]:
            stored[(case["process"], case["method"], case["eta"], case["objective"], case["target"])] = case
    for case in read_json(STORED)["cases"]:
        other = stored[(case["process"], case["method"], case["eta"], case["objective"], case["target"])]
        assert case["budgets"] == other["budgets"]
        for name in ("law", "L"):
            np.testing.assert_allclose(case["errors"][name], other["errors"][name], rtol=1e-6)


@needs_results
def test_stored_case_is_reproduced():
    case = next(c for c in read_json(STORED)["cases"] if c["process"] == "ve" and c["eta"] == 0.5 and c["objective"] == "w2" and c["target"] == "G(0.2)")
    again = grid_scale.run_case("ve", 0.5, "w2", "G(0.2)", "held-out", 0.2, case["budgets"][:4])
    for name, values in again["errors"].items():
        np.testing.assert_allclose(values, case["errors"][name][:4], rtol=1e-6)
