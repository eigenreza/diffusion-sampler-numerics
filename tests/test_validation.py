import numpy as np
import pytest

from sampler_numerics import coupling, gaussian, grids
from sampler_numerics.experiments import validation
from sampler_numerics.integrators import (
    AdditiveNoiseSRK2,
    EulerMaruyama,
    ExponentialEuler,
    ExponentialMidpoint,
    LawsonEuler,
    StochasticHeun,
)
from sampler_numerics.problems import ReverseProblem
from sampler_numerics.reporting import read_json
from sampler_numerics.schedules import VarianceExploding, VariancePreserving

SCHEDULES = [VariancePreserving(), VarianceExploding(T=10.0)]


def linear_problem(schedule, variance=0.5):
    return ReverseProblem(gaussian.DiagonalGaussian(np.array([0.8]), np.array([variance]), schedule), 1.0)


def setting(schedule, methods, steps, cells, paths, seed=0, variance=0.5):
    """A problem, coarse grids, a fine grid that holds all part boundaries, and one set of paths."""
    problem = linear_problem(schedule, variance)
    coarse = {n: grids.uniform_time(n, schedule.T, 0.1 * schedule.T) for n in steps}
    extra = [coupling.part_times(m, problem, grid) for m in methods for grid in coarse.values()]
    fine = coupling.build_fine_grid(schedule.T, 0.1 * schedule.T, cells, np.concatenate(extra))
    rng = np.random.default_rng(seed)
    x_start = rng.standard_normal((paths, 1))
    return problem, coarse, fine, x_start, coupling.draw_increments(rng, fine, (paths, 1))


def test_fine_grid_holds_the_extra_times_once():
    fine = coupling.build_fine_grid(1.0, 0.1, 16, [0.37, 0.37 + 1e-13, 0.56, 1.0, 0.1])
    assert fine.cells == 18
    assert fine.times[0] == 1.0 and fine.times[-1] == 0.1
    assert np.all(np.diff(fine.times) < 0.0)
    assert fine.times[fine.index(0.37)] == pytest.approx(0.37, abs=1e-12)
    assert fine.index(0.56 + 1e-12) == fine.index(0.56)
    with pytest.raises(ValueError):
        fine.index(0.6)
    with pytest.raises(ValueError):
        coupling.build_fine_grid(1.0, 0.1, 16, [1.2])


def test_halved_grid_carries_the_same_path():
    fine = coupling.build_fine_grid(1.0, 0.1, 16, [0.37])
    increments = coupling.draw_increments(np.random.default_rng(1), fine, (5, 1))
    half = fine.halved()
    halved = coupling.halve_increments(increments)
    assert half.times[0] == 1.0 and half.times[-1] == 0.1
    assert halved.shape[0] == half.cells
    assert halved.sum(axis=0) == pytest.approx(increments.sum(axis=0), rel=1e-13)


def test_increments_have_the_variance_of_their_cells():
    fine = coupling.build_fine_grid(1.0, 0.1, 8, [0.3])
    increments = coupling.draw_increments(np.random.default_rng(2), fine, (40_000, 1))
    assert increments.var(axis=1)[:, 0] == pytest.approx(fine.lengths, rel=0.05)


@pytest.mark.parametrize("schedule", SCHEDULES, ids=lambda s: type(s).__name__)
def test_input_of_euler_maruyama_is_the_normalized_increment(schedule):
    method = EulerMaruyama()
    problem, coarse, fine, _, increments = setting(schedule, [method], [4], 64, 7)
    grid = coarse[4]
    for n in range(4):
        t_a, t_b = float(grid[n]), float(grid[n + 1])
        xi = coupling.coupled_inputs(method, problem, t_a, t_b, fine, increments)
        whole = increments[fine.index(t_a) : fine.index(t_b)].sum(axis=0)
        assert xi.shape == (1, 7, 1)
        assert xi[0] == pytest.approx(whole / np.sqrt(t_a - t_b), rel=1e-12)


@pytest.mark.parametrize("schedule", SCHEDULES, ids=lambda s: type(s).__name__)
@pytest.mark.parametrize(
    "method",
    [ExponentialEuler("noise"), ExponentialMidpoint("data"), LawsonEuler("data"), AdditiveNoiseSRK2()],
    ids=lambda m: m.name,
)
def test_coupled_inputs_are_standard_normal_and_independent(schedule, method):
    paths = 20_000
    problem, coarse, fine, _, increments = setting(schedule, [method], [4], 64, paths)
    grid = coarse[4]
    inputs = np.concatenate(
        [coupling.coupled_inputs(method, problem, float(grid[n]), float(grid[n + 1]), fine, increments) for n in range(4)]
    )[:, :, 0]
    assert inputs.shape == (4 * method.noise_inputs, paths)
    bound = 5.0 / np.sqrt(paths)
    assert np.abs(inputs.mean(axis=1)).max() < bound
    covariance = inputs @ inputs.T / paths
    assert np.abs(covariance - np.eye(len(inputs))).max() < 2.0 * bound


@pytest.mark.parametrize("schedule", SCHEDULES, ids=lambda s: type(s).__name__)
@pytest.mark.parametrize("method", [ExponentialEuler("data"), ExponentialMidpoint("data")], ids=lambda m: m.name)
def test_exact_methods_give_the_same_path_on_every_grid(schedule, method):
    # For a point mass the data prediction is constant, so the data-form
    # exponential methods solve the equation exactly on each path. Their
    # outputs on two grids then differ only by the midpoint rule on the fine cells.
    problem, coarse, fine, x_start, increments = setting(schedule, [method], [1, 8], 2048, 6, variance=0.0)
    one = coupling.integrate_coupled(method, problem, coarse[1], x_start, fine, increments)
    eight = coupling.integrate_coupled(method, problem, coarse[8], x_start, fine, increments)
    assert np.std(one) > 0.1
    assert eight == pytest.approx(one, abs=1e-4)


def test_coarse_solution_converges_to_the_reference_on_the_linear_problem():
    schedule = VariancePreserving()
    method = ExponentialEuler("data")
    steps = [8, 16, 32]
    problem, coarse, fine, x_start, increments = setting(schedule, [method], steps, 1024, 400)
    reference = coupling.integrate_on_fine_grid(StochasticHeun(), problem, x_start, fine, increments)
    errors = []
    for n in steps:
        out = coupling.integrate_coupled(method, problem, coarse[n], x_start, fine, increments)
        errors.append(np.sqrt(np.mean((out - reference) ** 2)))
    assert errors[0] < 0.5
    assert errors[1] < 0.75 * errors[0]
    assert errors[2] < 0.65 * errors[1]


def test_reference_on_every_second_cell_is_close_to_the_reference():
    schedule = VariancePreserving()
    problem, _, fine, x_start, increments = setting(schedule, [StochasticHeun()], [8], 1024, 200)
    reference = coupling.integrate_on_fine_grid(StochasticHeun(), problem, x_start, fine, increments)
    halved = coupling.integrate_on_fine_grid(
        StochasticHeun(), problem, x_start, fine.halved(), coupling.halve_increments(increments)
    )
    assert np.sqrt(np.mean((halved - reference) ** 2)) < 5e-3


def test_order_record_starts_after_a_sign_change_and_needs_three_budgets():
    budgets = [8, 16, 32, 64, 128, 256]
    second_order = [1.0 / n**2 for n in budgets]
    record = validation._order_record(budgets, second_order, 2)
    assert record["status"] == "pass" and record["observed_order"] == pytest.approx(2.0)
    assert (record["first_budget"], record["last_budget"]) == (8.0, 256.0)

    flipped = [-second_order[0], -second_order[1]] + second_order[2:]
    record = validation._order_record(budgets, flipped, 2)
    assert record["sign_change"] and record["status"] == "pass"
    assert (record["first_budget"], record["last_budget"]) == (32.0, 256.0)

    record = validation._order_record(budgets, [-e for e in second_order[:4]] + second_order[4:], 2)
    assert record["status"] == "not assessed" and np.isnan(record["observed_order"])

    first_order = [1.0 / n for n in budgets]
    assert validation._order_record(budgets, first_order, 2)["status"] == "fail"
    usable = [True, True, False, True, True, True]
    record = validation._order_record(budgets, first_order, 1, usable=usable)
    assert record["status"] == "pass" and record["first_budget"] == 64.0


def test_quick_validation_passes_and_writes_its_files(tmp_path, capsys):
    assert validation.main(tmp_path, quick=True) == 0
    assert "0 failed" in capsys.readouterr().out
    folder = tmp_path / "results" / "validation" / "quick"
    assert not (tmp_path / "figures").exists()
    linear = read_json(folder / "weak_linear.json")
    mixture = read_json(folder / "weak_mixture.json")
    strong = read_json(folder / "strong.json")
    for payload in (linear, mixture, strong):
        assert payload["checks"]["fail"] == 0 and payload["checks"]["pass"] > 0
    assert {case["method"] for case in linear["cases"]} == {m.name for m in validation.QUICK.methods}
    assert all(len(entry["interval_95"]) == 2 for case in mixture["monte_carlo_cross_check"] for entry in case["functions"].values())
    for case in strong["cases"]:
        for record in case["methods"]:
            low, high = record["order_interval_95"]
            assert low < high and record["status"] == "pass"
