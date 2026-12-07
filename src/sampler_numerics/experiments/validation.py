"""Observed weak and strong orders of every integrator on problems with known laws.

Three parts, all on the window from t_start = T down to t_end = 0.1 T with
uniform steps in t, where the sampling equation is smooth.

V1, linear problem. The target is a scalar Gaussian, so the equation is
linear and the mean and variance of the numerical solution follow exactly
from the affine recursion of `gaussian.propagate`. No sampling is involved.

V2, nonlinear problem with a known law. The target is a two-mode mixture.
Its marginal law is known at every time, and the weak errors of smooth test
functions come from the deterministic recursion of `weak1d`. The checked
quantity is the largest absolute error over the test functions, because the
error of a single function can change sign and then shows no order. A Monte
Carlo run at one budget is compared with the deterministic values.

V3, strong errors. On both problems with eta = 1, each method on a coarse
grid is compared with a reference on a fine grid that is driven by the same
Brownian path, as described in `coupling`.

The observed order of a quantity is the least-squares slope of the log of
its error against the log of 1 / N over the last five doublings of the
number N of steps. A check passes when this order is at least the expected
order minus 0.2. The expected weak order is the classical order of the
method. The expected strong order is one, the general rule for additive
noise when the inputs are built from the Brownian increments only.
"""

from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy import stats

from .. import coupling, gaussian, grids, orders, reporting, weak1d
from ..integrators import (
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
from ..problems import ReverseProblem
from ..schedules import VarianceExploding, VariancePreserving
from ..targets import DiffusedTarget, two_mode_family

TOLERANCE = 0.2  # a check passes when the observed order is at least the expected order minus this
DOUBLINGS = 5  # the fit uses the last five doublings of the number of steps
MINIMUM_BUDGETS = 3  # fewer budgets than this give no observed order
ROUNDING_FLOOR = 1e-13  # size of rounding errors in the exact moments
STRONG_ORDER = 1.0
WINDOW_END = 0.1  # t_end / T
GAUSSIAN_MEAN, GAUSSIAN_VARIANCE = 0.8, 0.5
MIXTURE_WIDTH, MIXTURE_SEPARATION, MIXTURE_WEIGHT = 0.5, 2.0, 0.3
ETAS = (0.0, 1.0)
CROSS_CHECK_STEPS = 16
CROSS_CHECK_SEED = 7301
STRONG_SEED = 7302
BATCHES_PER_PASS = 5  # batches of paths that are carried through the methods together
REFERENCE_CHECK_BATCHES = 5  # batches on which the error of the reference is measured
STRONG_WORKERS = 2  # strong cases hold a whole Brownian path in memory, so few run at once
LEVEL = 0.975  # two-sided 95 percent intervals

SCHEDULES = {
    "variance-preserving": VariancePreserving(),
    "variance-exploding": VarianceExploding(T=10.0),
}
METHODS = (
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
)
STRONG_PROBLEMS = ("gaussian", "mixture")


def _doubling(first: int, last: int) -> tuple[int, ...]:
    return tuple(2**k for k in range(first, last + 1))


@dataclass(frozen=True)
class Settings:
    """Sizes of one validation run."""

    methods: tuple
    mixture_methods: tuple
    schedules: tuple
    linear_steps: tuple
    mixture_steps: tuple
    strong_steps: tuple
    fine_cells: int
    strong_batches: int
    strong_paths: int
    cross_check_methods: tuple
    cross_check_batches: int
    cross_check_samples: int
    workers: int


FULL = Settings(
    methods=METHODS,
    mixture_methods=METHODS,
    schedules=tuple(SCHEDULES),
    linear_steps=_doubling(3, 14),
    mixture_steps=_doubling(3, 9),
    strong_steps=_doubling(3, 10),
    fine_cells=2**16,
    strong_batches=20,
    strong_paths=100,
    cross_check_methods=("heun", "exponential-midpoint-data"),
    cross_check_batches=20,
    cross_check_samples=50_000,
    workers=min(os.cpu_count() or 1, 8),
)
_QUICK_METHODS = (EulerMaruyama(), StochasticHeun(), ExponentialEuler("data"), ExponentialMidpoint("data"))
QUICK = Settings(
    methods=_QUICK_METHODS,
    mixture_methods=_QUICK_METHODS[:3],
    schedules=("variance-preserving",),
    linear_steps=_doubling(3, 10),
    mixture_steps=_doubling(3, 6),
    strong_steps=_doubling(3, 6),
    fine_cells=2**11,
    strong_batches=4,
    strong_paths=250,
    cross_check_methods=("heun", "exponential-euler-data"),
    cross_check_batches=5,
    cross_check_samples=10_000,
    workers=1,
)


def _window(schedule, steps: int) -> np.ndarray:
    """Uniform grid of `steps` steps from T down to 0.1 T."""
    return grids.uniform_time(steps, schedule.T, WINDOW_END * schedule.T)


def _mixture():
    return two_mode_family(MIXTURE_WIDTH, separation=MIXTURE_SEPARATION, weight=MIXTURE_WEIGHT)


def _resolution(method) -> weak1d.Resolution:
    """Resolution of the weak-error recursion.

    A method with two normal inputs uses a tensor quadrature rule, so it gets
    half as many nodes for each input.
    """
    return weak1d.Resolution(quadrature=16) if method.noise_inputs > 1 else weak1d.Resolution()


def _last_run(mask) -> slice:
    """The last run of consecutive true entries."""
    indices = np.nonzero(np.asarray(mask, dtype=bool))[0]
    if indices.size == 0:
        return slice(0, 0)
    stop = int(indices[-1]) + 1
    start = stop - 1
    while start > 0 and mask[start - 1]:
        start -= 1
    return slice(start, stop)


def _order_record(budgets, errors, expected: float, floor: float = 0.0, usable=None) -> dict:
    """Observed order of signed errors at doubling budgets, with the outcome of its check.

    The fit uses the last five doublings of the usable budgets before the
    error reaches 100 times the floor. When the error changes sign there, the
    fit starts after the last sign change. No order is given for fewer than
    three budgets.
    """
    budgets = np.asarray(budgets, dtype=float)
    errors = np.asarray(errors, dtype=float)
    usable = np.isfinite(errors) if usable is None else np.asarray(usable, dtype=bool) & np.isfinite(errors)
    run = _last_run(usable)
    n, e = budgets[run], errors[run]
    chosen = orders.fitting_range(e, floor, DOUBLINGS)
    n, e = n[chosen], e[chosen]
    differs = np.sign(e) != np.sign(e[-1]) if len(e) else np.zeros(0, dtype=bool)
    sign_change = bool(differs.any())
    if sign_change:
        after = int(np.nonzero(differs)[0][-1]) + 1
        n, e = n[after:], e[after:]
    nan = float("nan")
    record = {
        "errors": errors,
        "local_slopes": orders.local_slopes(errors),
        "expected_order": expected,
        "sign_change": sign_change,
        "observed_order": nan,
        "first_budget": nan,
        "last_budget": nan,
        "slope_min": nan,
        "slope_max": nan,
    }
    if len(e) < MINIMUM_BUDGETS:
        record["status"] = "not assessed"
        record["reason"] = (
            "fewer than three budgets after the last sign change" if sign_change else "fewer than three usable budgets"
        )
        return record
    observed = orders.observed_order(n, e, 0.0, len(e))
    record.update(
        observed_order=observed.order,
        first_budget=observed.first_budget,
        last_budget=observed.last_budget,
        slope_min=observed.slope_min,
        slope_max=observed.slope_max,
        status="pass" if observed.order >= expected - TOLERANCE else "fail",
    )
    return record


def _rule() -> dict:
    return {
        "tolerance": TOLERANCE,
        "doublings": DOUBLINGS,
        "minimum_budgets": MINIMUM_BUDGETS,
        "pass": "observed_order >= expected_order - tolerance",
    }


# ----- V1: linear problem, exact weak errors ---------------------------------


def _linear_case(args) -> dict:
    """Exact errors of the mean and variance for one method, schedule and eta."""
    method, schedule_name, eta, steps = args
    schedule = SCHEDULES[schedule_name]
    mean, variance, evaluations = [], [], []
    for n in steps:
        grid = _window(schedule, n)
        result = gaussian.propagate(method, schedule, eta, grid, GAUSSIAN_MEAN, GAUSSIAN_VARIANCE)
        mean.append(result.mean_error)
        variance.append(result.variance_error)
        evaluations.append(method.evaluations(grid))
    return {"mean": mean, "variance": variance, "evaluations": evaluations}


def _linear_record(method, schedule_name: str, eta: float, steps, output: dict) -> dict:
    record = {
        "schedule": schedule_name,
        "eta": eta,
        "method": method.name,
        "steps": list(steps),
        "evaluations": output["evaluations"],
        "variance": _order_record(steps, output["variance"], method.order, ROUNDING_FLOOR),
    }
    largest = float(np.max(np.abs(output["mean"])))
    if largest <= 100.0 * ROUNDING_FLOOR:
        record["mean"] = {
            "errors": output["mean"],
            "largest_error": largest,
            "expected_order": method.order,
            "status": "not assessed",
            "reason": "the method keeps the mean to rounding",
        }
    else:
        record["mean"] = _order_record(steps, output["mean"], method.order, ROUNDING_FLOOR)
    return record


# ----- V2: mixture, deterministic weak errors and a Monte Carlo cross-check ---


def _mixture_case(args) -> dict:
    """Weak errors of the standard test functions for one method, schedule and eta."""
    method, schedule_name, eta, steps = args
    schedule = SCHEDULES[schedule_name]
    target = _mixture()
    functions = weak1d.standard_test_functions()
    output = {"error": [], "error_coarse": [], "trusted": [], "evaluations": [], "mass_outside": 0.0}
    for n in steps:
        grid = _window(schedule, n)
        with np.errstate(divide="ignore"):
            result = weak1d.weak_errors(method, target, schedule, eta, grid, functions, _resolution(method))
        output["error"].append(result.error)
        output["error_coarse"].append(result.error_coarse)
        output["trusted"].append(result.trusted)
        output["evaluations"].append(method.evaluations(grid))
        output["mass_outside"] = max(output["mass_outside"], result.mass_outside)
        output["exact"] = result.exact
    output["functions"] = list(functions)
    return output


def _mixture_record(method, schedule_name: str, eta: float, steps, output: dict) -> dict:
    """Result entry of one case.

    The check is made on the largest absolute error over the test functions,
    at the budgets where the function that attains it is trusted. The entry
    of each single function carries its own observed order without a check.
    """
    error = np.array(output["error"])
    coarse = np.array(output["error_coarse"])
    trusted = np.array(output["trusted"])
    resolution = _resolution(method)
    names = output["functions"]
    functions = {}
    for i, name in enumerate(names):
        entry = _order_record(steps, error[:, i], method.order, usable=trusted[:, i])
        del entry["status"]
        entry["errors_at_half_resolution"] = coarse[:, i]
        entry["trusted"] = trusted[:, i]
        entry["exact_expectation"] = output["exact"][i]
        functions[name] = entry
    rows = np.arange(len(steps))
    attained = np.abs(error).argmax(axis=1)
    largest = _order_record(steps, np.abs(error)[rows, attained], method.order, usable=trusted[rows, attained])
    largest["attained_by"] = [names[i] for i in attained]
    largest["trusted"] = trusted[rows, attained]
    return {
        "schedule": schedule_name,
        "eta": eta,
        "method": method.name,
        "steps": list(steps),
        "evaluations": output["evaluations"],
        "resolution": {"width": resolution.width, "degree": resolution.degree, "quadrature": resolution.quadrature},
        "largest_mass_outside_mesh": output["mass_outside"],
        "largest_error": largest,
        "functions": functions,
    }


def _cross_check_case(args) -> dict:
    """Monte Carlo weak errors at one budget, next to the deterministic values.

    Each batch gives one mean of each test function. The interval is the mean
    of the batch means plus or minus the t quantile times their standard error.
    """
    method, schedule_name, eta, steps, batches, samples, seed = args
    schedule = SCHEDULES[schedule_name]
    target = _mixture()
    functions = weak1d.standard_test_functions()
    grid = _window(schedule, steps)
    problem = ReverseProblem(DiffusedTarget(target, schedule), eta)
    start = target.marginal(schedule, float(grid[0]))
    means = np.empty((batches, len(functions)))
    for b, child in enumerate(np.random.SeedSequence(seed).spawn(batches)):
        rng = np.random.default_rng(child)
        out = integrate(method, problem, grid, start.sample(samples, rng), rng)[:, 0]
        means[b] = [np.mean(phi(out)) for phi in functions.values()]
    with np.errstate(divide="ignore"):
        deterministic = weak1d.weak_errors(method, target, schedule, eta, grid, functions, _resolution(method))
    estimate = means.mean(axis=0) - deterministic.exact
    standard_error = means.std(axis=0, ddof=1) / np.sqrt(batches)
    half_width = stats.t.ppf(LEVEL, batches - 1) * standard_error
    entries = {}
    for i, name in enumerate(functions):
        low, high = estimate[i] - half_width[i], estimate[i] + half_width[i]
        entries[name] = {
            "monte_carlo_error": estimate[i],
            "interval_95": [low, high],
            "deterministic_error": deterministic.error[i],
            "deterministic_trusted": deterministic.trusted[i],
            "inside": bool(low <= deterministic.error[i] <= high),
            "distance_in_standard_errors": abs(deterministic.error[i] - estimate[i]) / standard_error[i],
        }
    return {
        "schedule": schedule_name,
        "eta": eta,
        "method": method.name,
        "steps": steps,
        "batches": batches,
        "samples_per_batch": samples,
        "functions": entries,
    }


# ----- V3: strong errors from coupled Brownian paths --------------------------


def _strong_problem(problem_name: str, schedule):
    """The reverse SDE of a validation problem and a sampler of its exact start law."""
    t_start = schedule.T
    if problem_name == "gaussian":
        mean, variance = np.array([GAUSSIAN_MEAN]), np.array([GAUSSIAN_VARIANCE])
        problem = ReverseProblem(gaussian.DiagonalGaussian(mean, variance, schedule), 1.0)
        start_mean, start_variance = gaussian.exact_moments(mean, variance, schedule, t_start)

        def sample(rng, n):
            return start_mean + np.sqrt(start_variance) * rng.standard_normal((n, 1))

    else:
        target = _mixture()
        problem = ReverseProblem(DiffusedTarget(target, schedule), 1.0)
        law = target.marginal(schedule, t_start)

        def sample(rng, n):
            return law.sample(n, rng)

    return problem, sample


def _batch_rms(difference: np.ndarray, batches: int) -> np.ndarray:
    """Root mean square of the rows of each batch; the batches are stacked along the rows."""
    return np.sqrt(np.mean(difference.reshape(batches, -1) ** 2, axis=1))


def _strong_case(args) -> dict:
    """Root mean square errors at t_end against the fine-grid reference, for each batch.

    One fine grid holds a uniform grid, every coarse grid point and every
    time at which a noise part of a method begins or ends. The reference is
    the two-stage method `StochasticHeun` on every fine cell. On the first
    batches the same method on every second fine point measures the error of
    the reference.
    """
    problem_name, schedule_name, methods, steps, cells, batches, paths, seed = args
    schedule = SCHEDULES[schedule_name]
    t_start, t_end = schedule.T, WINDOW_END * schedule.T
    problem, sample = _strong_problem(problem_name, schedule)
    coarse = {n: _window(schedule, n) for n in steps}
    used, skipped, extra = [], [], [grid for grid in coarse.values()]
    for method in methods:
        try:
            times = [coupling.part_times(method, problem, grid) for grid in coarse.values()]
        except NotImplementedError:
            skipped.append(method.name)
            continue
        used.append(method)
        extra.extend(times)
    fine = coupling.build_fine_grid(t_start, t_end, cells, np.concatenate(extra))
    half = fine.halved()
    reference = StochasticHeun()
    errors = np.empty((len(used), len(steps), batches))
    reference_check = []
    children = np.random.SeedSequence(seed).spawn(batches)
    for first in range(0, batches, BATCHES_PER_PASS):
        group = children[first : first + BATCHES_PER_PASS]
        columns = slice(first, first + len(group))
        x_start = np.empty((len(group) * paths, 1))
        increments = np.empty((fine.cells, len(group) * paths, 1))
        for b, child in enumerate(group):
            rng = np.random.default_rng(child)
            rows = slice(b * paths, (b + 1) * paths)
            x_start[rows] = sample(rng, paths)
            increments[:, rows] = coupling.draw_increments(rng, fine, (paths, 1))
        end = coupling.integrate_on_fine_grid(reference, problem, x_start, fine, increments)
        if first < REFERENCE_CHECK_BATCHES:
            end_half = coupling.integrate_on_fine_grid(
                reference, problem, x_start, half, coupling.halve_increments(increments)
            )
            reference_check.extend(_batch_rms(end_half - end, len(group)))
        for i, method in enumerate(used):
            for j, n in enumerate(steps):
                out = coupling.integrate_coupled(method, problem, coarse[n], x_start, fine, increments)
                errors[i, j, columns] = _batch_rms(out - end, len(group))
    return {
        "methods": [method.name for method in used],
        "skipped": skipped,
        "errors": errors,
        "reference_check": np.array(reference_check),
        "fine_cells": fine.cells,
        "evaluations": [[method.evaluations(coarse[n]) for n in steps] for method in used],
    }


def _interval(values: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Mean over the last axis and the half-width of its 95 percent interval."""
    count = values.shape[-1]
    half_width = stats.t.ppf(LEVEL, count - 1) * values.std(axis=-1, ddof=1) / np.sqrt(count)
    return values.mean(axis=-1), half_width


def _strong_records(problem_name: str, schedule_name: str, steps, batches: int, paths: int, output: dict) -> dict:
    budgets = np.asarray(steps, dtype=float)
    check = float(np.mean(output["reference_check"]))
    records = []
    for i, name in enumerate(output["methods"]):
        errors = output["errors"][i]
        mean, half_width = _interval(errors)
        record = {"method": name, "steps": list(steps), "evaluations": output["evaluations"][i]}
        record.update(_order_record(steps, mean, STRONG_ORDER))
        record["error_interval_95"] = np.stack([mean - half_width, mean + half_width], axis=1)
        record["smallest_error_over_reference_check"] = float(mean.min() / check)
        if record["status"] != "not assessed":
            fitted = (budgets >= record["first_budget"]) & (budgets <= record["last_budget"])
            log_n, log_e = np.log(budgets[fitted]), np.log(errors[fitted])
            batch_orders = np.array([-np.polyfit(log_n, log_e[:, b], 1)[0] for b in range(errors.shape[1])])
            center, order_half_width = _interval(batch_orders)
            record["batch_order_mean"] = center
            record["order_interval_95"] = [center - order_half_width, center + order_half_width]
        records.append(record)
    return {
        "problem": problem_name,
        "schedule": schedule_name,
        "eta": 1.0,
        "batches": batches,
        "paths_per_batch": paths,
        "reference": {
            "method": StochasticHeun().name,
            "fine_cells": output["fine_cells"],
            "check_error": check,
            "check_batches": len(output["reference_check"]),
        },
        "skipped_methods": output["skipped"],
        "methods": records,
    }


# ----- running, collecting the checks, figures --------------------------------


def _run(tasks: dict, workers: int) -> dict:
    """Evaluate the tasks {label: (function, arguments)}, in worker processes when asked."""
    if workers <= 1:
        return {label: function(arguments) for label, (function, arguments) in tasks.items()}
    heavy = {label: task for label, task in tasks.items() if label[0] == "strong"}
    light = {label: task for label, task in tasks.items() if label[0] != "strong"}
    heavy_workers = max(1, min(STRONG_WORKERS, len(heavy)))
    light_workers = max(1, min(workers - heavy_workers, len(light)))
    with ProcessPoolExecutor(max_workers=heavy_workers) as heavy_pool, ProcessPoolExecutor(max_workers=light_workers) as light_pool:
        futures = {label: heavy_pool.submit(function, arguments) for label, (function, arguments) in heavy.items()}
        futures.update({label: light_pool.submit(function, arguments) for label, (function, arguments) in light.items()})
        return {label: futures[label].result() for label in tasks}


def _tasks(settings: Settings) -> dict:
    """Every computation of a run. The long ones come first so that worker processes stay busy."""
    tasks, later = {}, {}
    schedule_index = {name: index for index, name in enumerate(SCHEDULES)}
    method_index = {method.name: index for index, method in enumerate(METHODS)}
    for problem_name in STRONG_PROBLEMS[::-1]:
        for schedule_name in settings.schedules:
            arguments = (
                problem_name,
                schedule_name,
                settings.methods,
                settings.strong_steps,
                settings.fine_cells,
                settings.strong_batches,
                settings.strong_paths,
                [STRONG_SEED, STRONG_PROBLEMS.index(problem_name), schedule_index[schedule_name]],
            )
            tasks["strong", problem_name, schedule_name] = (_strong_case, arguments)
    for eta in ETAS[::-1]:
        for method in settings.mixture_methods:
            for schedule_name in settings.schedules:
                arguments = (method, schedule_name, eta, settings.mixture_steps)
                long = eta > 0.0 and method.noise_inputs > 1
                (tasks if long else later)["mixture", schedule_name, eta, method.name] = (_mixture_case, arguments)
    for schedule_name in settings.schedules:
        for eta in ETAS:
            for name in settings.cross_check_methods:
                arguments = (
                    METHODS[method_index[name]],
                    schedule_name,
                    eta,
                    CROSS_CHECK_STEPS,
                    settings.cross_check_batches,
                    settings.cross_check_samples,
                    [CROSS_CHECK_SEED, schedule_index[schedule_name], int(eta), method_index[name]],
                )
                later["cross-check", schedule_name, eta, name] = (_cross_check_case, arguments)
    for schedule_name in settings.schedules:
        for eta in ETAS:
            for method in settings.methods:
                arguments = (method, schedule_name, eta, settings.linear_steps)
                later["linear", schedule_name, eta, method.name] = (_linear_case, arguments)
    return {**tasks, **later}


def _collect(settings: Settings, outputs: dict) -> tuple[dict, dict, dict]:
    """Result files of the three parts from the outputs of the tasks."""
    linear_cases, mixture_cases, cross_checks, strong_cases = [], [], [], []
    for schedule_name in settings.schedules:
        for eta in ETAS:
            for method in settings.methods:
                output = outputs["linear", schedule_name, eta, method.name]
                linear_cases.append(_linear_record(method, schedule_name, eta, settings.linear_steps, output))
            for method in settings.mixture_methods:
                output = outputs["mixture", schedule_name, eta, method.name]
                mixture_cases.append(_mixture_record(method, schedule_name, eta, settings.mixture_steps, output))
            for name in settings.cross_check_methods:
                cross_checks.append(outputs["cross-check", schedule_name, eta, name])
    for problem_name in STRONG_PROBLEMS:
        for schedule_name in settings.schedules:
            output = outputs["strong", problem_name, schedule_name]
            strong_cases.append(
                _strong_records(
                    problem_name, schedule_name, settings.strong_steps, settings.strong_batches, settings.strong_paths, output
                )
            )
    window = {"t_start_over_T": 1.0, "t_end_over_T": WINDOW_END, "grid": "uniform in t"}
    gaussian_target = {"kind": "gaussian", "mean": GAUSSIAN_MEAN, "variance": GAUSSIAN_VARIANCE}
    mixture_target = {
        "kind": "two-mode mixture",
        "component_standard_deviation": MIXTURE_WIDTH,
        "separation": MIXTURE_SEPARATION,
        "weight_of_left_mode": MIXTURE_WEIGHT,
    }
    linear = {
        "part": "V1",
        "target": gaussian_target,
        "window": window,
        "rule": {**_rule(), "floor": ROUNDING_FLOOR},
        "cases": linear_cases,
    }
    mixture = {
        "part": "V2",
        "target": mixture_target,
        "window": window,
        "rule": {
            **_rule(),
            "checked_quantity": "largest absolute error over the test functions",
            "usable": "last run of budgets at which the error is trusted",
        },
        "test_functions": {"x": "x", "x2": "x^2", "cosw": "cos(w x)", "sinw": "sin(w x)", "w": [1, 2, 5]},
        "cases": mixture_cases,
        "monte_carlo_cross_check": cross_checks,
    }
    strong = {
        "part": "V3",
        "targets": {"gaussian": gaussian_target, "mixture": mixture_target},
        "window": window,
        "rule": _rule(),
        "cases": strong_cases,
    }
    return linear, mixture, strong


def _checks(linear: dict, mixture: dict, strong: dict) -> list[dict]:
    """Every check of the three parts as a flat list, with one line of text for each."""
    checks = []

    def add(group: tuple, quantity: str, record: dict) -> None:
        checks.append({"group": group, "label": ", ".join(group + (quantity,)), "record": record})

    for case in linear["cases"]:
        group = ("V1 weak", case["schedule"], f"eta={case['eta']:g}", case["method"])
        add(group, "variance", case["variance"])
        add(group, "mean", case["mean"])
    for case in mixture["cases"]:
        group = ("V2 weak", case["schedule"], f"eta={case['eta']:g}", case["method"])
        add(group, "largest error over the test functions", case["largest_error"])
    for case in strong["cases"]:
        for record in case["methods"]:
            add(("V3 strong", case["problem"], case["schedule"], record["method"]), "rms error", record)
    return checks


def _report(checks: list[dict]) -> int:
    """Print one line for each failed check and a summary line; return the number of failures."""
    counts = {"pass": 0, "fail": 0, "not assessed": 0}
    assessed = {}
    for check in checks:
        record = check["record"]
        counts[record["status"]] += 1
        assessed[check["group"]] = assessed.get(check["group"], False) or record["status"] != "not assessed"
        if record["status"] == "fail":
            print(
                f"FAILED {check['label']}: observed order {record['observed_order']:.3f} on N = "
                f"{record['first_budget']:.0f}..{record['last_budget']:.0f}, local slopes "
                f"{record['slope_min']:.3f} to {record['slope_max']:.3f}, needs at least "
                f"{record['expected_order'] - TOLERANCE:.1f}"
                + (" (after a sign change of the error)" if record["sign_change"] else "")
            )
    unassessed = [", ".join(group) for group, seen in assessed.items() if not seen]
    for label in unassessed:
        print(f"FAILED {label}: no quantity gave an observed order")
    failures = counts["fail"] + len(unassessed)
    print(
        f"validation: {counts['pass']} checks passed, {failures} failed, "
        f"{counts['not assessed']} quantities not assessed"
    )
    return failures


def _cross_check_line(mixture: dict) -> str:
    entries = [entry for case in mixture["monte_carlo_cross_check"] for entry in case["functions"].values()]
    inside = sum(entry["inside"] for entry in entries)
    worst = max(entry["distance_in_standard_errors"] for entry in entries)
    return (
        f"Monte Carlo cross-check: {inside} of {len(entries)} deterministic values lie in the 95 percent interval, "
        f"largest distance {worst:.2f} standard errors"
    )


# Eight hues in a fixed order, one for each method; the noise-prediction form is dashed with open markers.
_STYLES = {
    "euler-maruyama": ("#257de0", "o"),
    "heun": ("#f47230", "s"),
    "heun-midpoint-noise": ("#00b894", "D"),
    "srk2-additive": ("#f2a600", "^"),
    "exponential-euler": ("#ee7fac", "v"),
    "exponential-midpoint": ("#008a17", "P"),
    "lawson-euler": ("#6a4ce2", "X"),
    "lawson-platen2": ("#ec4647", "*"),
}
_INK, _MUTED, _GRID = "#1f1f1f", "#6b6b6b", "#e4e4e4"


def _style(name: str) -> dict:
    """Line and marker style of a method, from its name."""
    method = {m.name: m for m in METHODS}[name]
    prediction = getattr(method, "prediction", None)
    base = name[: -len(prediction) - 1] if prediction else name
    color, marker = _STYLES[base]
    dashed = prediction == "noise"
    return {
        "color": color,
        "marker": marker,
        "linestyle": "--" if dashed else "-",
        "linewidth": 1.6,
        "markersize": 8.0 if marker == "*" else 5.5,
        "markerfacecolor": "white" if dashed else color,
        "markeredgecolor": color if dashed else "white",
        "markeredgewidth": 1.2 if dashed else 0.6,
        "label": name,
    }


def _guide(axis, budgets, anchor: float, slope: int) -> None:
    """Thin line of the given slope through the value `anchor` at the largest budget."""
    budgets = np.asarray(budgets, dtype=float)
    values = anchor * (budgets[-1] / budgets) ** slope
    axis.plot(budgets, values, color=_MUTED, linewidth=0.8, zorder=1)
    axis.annotate(
        f"slope {slope}", (budgets[-1], values[-1]), xytext=(-4, 4 if slope == 1 else -10),
        textcoords="offset points", ha="right", fontsize=8, color=_MUTED,
    )


def _finish(axis, title: str, xlabel: str, ylabel: str | None) -> None:
    axis.set_xscale("log", base=2)
    axis.set_yscale("log")
    axis.set_title(title, fontsize=10, color=_INK)
    axis.set_xlabel(xlabel, fontsize=9.5, color=_INK)
    if ylabel:
        axis.set_ylabel(ylabel, fontsize=9.5, color=_INK)
    axis.grid(True, which="major", color=_GRID, linewidth=0.6)
    axis.set_axisbelow(True)
    axis.tick_params(labelsize=8.5, colors=_INK)
    for side in ("top", "right"):
        axis.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axis.spines[side].set_color(_MUTED)


def _legend(figure, axis, columns: int) -> None:
    handles, labels = axis.get_legend_handles_labels()
    figure.legend(
        handles, labels, loc="lower center", ncol=columns, fontsize=9, frameon=False, handlelength=3.2, columnspacing=1.6
    )


def _eta_words(eta: float) -> str:
    return "ODE, $\\eta = 0$" if eta == 0.0 else "reverse SDE, $\\eta = 1$"


def _weak_figure(linear: dict, mixture: dict):
    """Weak errors against the number of steps: variance on V1, largest error on V2."""
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot

    panels = [(s, eta) for s in SCHEDULES for eta in ETAS]
    figure, axes = pyplot.subplots(2, len(panels), figsize=(16.0, 8.6), squeeze=False)
    rows = (
        (linear["cases"], lambda case: (case["variance"]["errors"], None), "Gaussian target", "absolute error of the variance"),
        (
            mixture["cases"],
            lambda case: (case["largest_error"]["errors"], case["largest_error"]["trusted"]),
            "Mixture target",
            "largest absolute error over the test functions",
        ),
    )
    for row, (cases, pick, target, ylabel) in enumerate(rows):
        for column, (schedule_name, eta) in enumerate(panels):
            axis = axes[row, column]
            shown = [c for c in cases if c["schedule"] == schedule_name and c["eta"] == eta]
            last = {1: [], 2: []}
            for case in shown:
                errors, trusted = pick(case)
                errors = np.abs(np.asarray(errors, dtype=float))
                keep = errors > 0.0 if trusted is None else np.asarray(trusted, dtype=bool) & (errors > 0.0)
                steps = np.asarray(case["steps"])
                axis.plot(steps[keep], errors[keep], zorder=3, **_style(case["method"]))
                if keep[-1]:
                    last[{m.name: m.order for m in METHODS}[case["method"]]].append(errors[-1])
            if shown and last[1]:
                _guide(axis, shown[0]["steps"], 3.0 * max(last[1]), 1)
            if shown and last[2]:
                _guide(axis, shown[0]["steps"], min(last[2]) / 3.0, 2)
            title = f"{target}, {schedule_name}\n{_eta_words(eta)}"
            _finish(axis, title, "number of steps $N$", ylabel if column == 0 else None)
            if shown and last[2]:
                axis.set_ylim(bottom=axis.get_ylim()[0] / 4.0)
    figure.suptitle(
        "Weak errors at the end of the window on uniform grids of $N$ steps; "
        "$\\eta$ is the noise level of the sampling equation",
        fontsize=11.5, color=_INK,
    )
    _legend(figure, axes[0, 0], 6)
    figure.tight_layout(rect=(0.0, 0.07, 1.0, 0.96))
    return figure


def _strong_figure(strong: dict):
    """Root mean square errors against the number of steps, with their 95 percent intervals."""
    import matplotlib

    matplotlib.use("Agg")
    from matplotlib import pyplot

    cases = strong["cases"]
    figure, axes = pyplot.subplots(1, len(cases), figsize=(16.0, 5.2), squeeze=False)
    for column, case in enumerate(cases):
        axis = axes[0, column]
        last = []
        for record in case["methods"]:
            errors = np.asarray(record["errors"], dtype=float)
            interval = np.asarray(record["error_interval_95"], dtype=float)
            style = _style(record["method"])
            axis.errorbar(
                record["steps"], errors, yerr=[errors - interval[:, 0], interval[:, 1] - errors],
                ecolor=style["color"], elinewidth=1.0, capsize=2.0, zorder=3, **style,
            )
            last.append(errors[-1])
        _guide(axis, case["methods"][0]["steps"], 3.0 * max(last), 1)
        target = "Gaussian target" if case["problem"] == "gaussian" else "Mixture target"
        ylabel = "root mean square error at the end of the window" if column == 0 else None
        _finish(axis, f"{target}, {case['schedule']}", "number of steps $N$", ylabel)
    figure.suptitle(
        "Strong errors of the reverse SDE against a fine-grid reference on the same Brownian paths; "
        "bars are 95 percent intervals over the batches",
        fontsize=11.5, color=_INK,
    )
    _legend(figure, axes[0, 0], 6)
    figure.tight_layout(rect=(0.0, 0.12, 1.0, 0.95))
    return figure


def main(root: Path, quick: bool = False) -> int:
    """Run the three parts, write the result files and figures, and return 0 when every check passes.

    The quick run uses fewer methods, steps and batches. It writes to its
    own folder and makes no figures, so it never replaces the full results.
    """
    settings = QUICK if quick else FULL
    root = Path(root)
    results = root / "results" / "validation"
    if quick:
        results = results / "quick"
    outputs = _run(_tasks(settings), settings.workers)
    linear, mixture, strong = _collect(settings, outputs)
    checks = _checks(linear, mixture, strong)
    for name, payload in (("weak_linear", linear), ("weak_mixture", mixture), ("strong", strong)):
        statuses = [c["record"]["status"] for c in checks if c["group"][0].startswith(payload["part"])]
        payload["checks"] = {status.replace(" ", "_"): statuses.count(status) for status in ("pass", "fail", "not assessed")}
        reporting.write_json(results / f"{name}.json", payload)
    if not quick:
        reporting.save_figure(_weak_figure(linear, mixture), root / "figures" / "validation_weak.png")
        reporting.save_figure(_strong_figure(strong), root / "figures" / "validation_strong.png")
    failures = _report(checks)
    print(_cross_check_line(mixture))
    return 1 if failures else 0
