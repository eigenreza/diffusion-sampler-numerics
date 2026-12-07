"""Stored results and exact errors on Gaussian targets, for the pages that compare methods and time grids.

Nothing in this module draws or depends on the page framework, so every
function can be tested on its own.

The target of these two pages is one Gaussian in one dimension with mean
one and standard deviation `width`. For such a target the law of the output
of every sampler of the package is again Gaussian, so its error is known
exactly and no particles are needed. The stored values come from the result
files of the repository. The values computed here use the same functions
of the package as the experiments that wrote those files.
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import numpy as np

from sampler_numerics import optimal_grids
from sampler_numerics.experiments import setup
from sampler_numerics.gaussian import propagate
from sampler_numerics.integrators import ExponentialEuler, Method
from sampler_numerics.reporting import read_json

RESULTS = Path(__file__).resolve().parent.parent / "results"

# The forward process of the demo: variance preserving, with the settings of the package.
PROCESS = "vp"

# Name of each sampler in the result files and on the page, in the order of the result files.
METHOD_LABELS = {
    "euler-maruyama": "Euler-Maruyama",
    "exponential-euler-noise": "Exponential Euler, noise form",
    "exponential-euler-data": "Exponential Euler, data form",
    "lawson-euler-noise": "Lawson-Euler, noise form",
    "lawson-euler-data": "Lawson-Euler, data form",
    "heun": "Stochastic Heun",
    "srk2-additive": "Two-stage Runge-Kutta in tau",
    "heun-midpoint-noise": "Heun, midpoint noise coefficient",
    "exponential-midpoint-noise": "Exponential midpoint, noise form",
    "exponential-midpoint-data": "Exponential midpoint, data form",
    "lawson-platen2-noise": "Lawson-Platen, noise form",
    "lawson-platen2-data": "Lawson-Platen, data form",
}

# Family of each sampler (one color per family) and its place inside the family
# (one line style per place): the data form or the only form comes first.
METHOD_FAMILY = {
    "euler-maruyama": (0, 0),
    "exponential-euler-data": (1, 0),
    "exponential-euler-noise": (1, 1),
    "lawson-euler-data": (2, 0),
    "lawson-euler-noise": (2, 1),
    "heun": (3, 0),
    "srk2-additive": (3, 1),
    "heun-midpoint-noise": (3, 2),
    "exponential-midpoint-data": (4, 0),
    "exponential-midpoint-noise": (4, 1),
    "lawson-platen2-data": (5, 0),
    "lawson-platen2-noise": (5, 1),
}

# Display name of each time grid of the comparison and its name in the result files.
GRIDS = {
    "Uniform in time": "Us",
    "Uniform in log signal-to-noise ratio": "L",
    "Polynomial in noise-to-signal ratio": "K",
}

# Data widths of the comparison of methods: the positive widths of the experiments.
WIDTHS = tuple(width for width in setup.DIAL if width > 0.0)

# Settings of the page on time grids, as in the result files of the study of grids.
GRID_WIDTHS = (0.005, 0.02, 0.03, 0.05, 0.2, 0.3)
GRID_ETAS = (0.0, 0.5, 1.0)
GRID_BUDGETS = (8, 16, 32, 64)
CLOSED_FORM = "Closed form"
OPTIMIZED = "Numerically optimized"


def schedule():
    """The forward process used by the demo."""
    return setup.SCHEDULES[PROCESS]


def stopping_time() -> float:
    """The time at which every grid of the demo ends."""
    return setup.STOPPING_TIME[PROCESS]


@lru_cache(maxsize=None)
def _dial(eta: float) -> dict:
    return read_json(RESULTS / "order" / f"dial_{PROCESS}_eta{eta:g}.json")


@lru_cache(maxsize=None)
def _grid_cases() -> tuple:
    return tuple(read_json(RESULTS / "grids" / f"grids_{PROCESS}.json")["cases"])


def stored_methods(eta: float, grid_name: str) -> list[str]:
    """Names of the samplers that the result file holds for this noise and grid."""
    return [case["method"] for case in _dial(eta)["cases"] if case["grid"] == GRIDS[grid_name]]


def method_curves(eta: float, grid_name: str, width: float) -> dict[str, tuple[np.ndarray, np.ndarray]]:
    """Stored error against cost for every sampler: name -> (score evaluations, Wasserstein-2 distance)."""
    data = _dial(eta)
    column = data["widths"].index(width)
    curves = {}
    for case in data["cases"]:
        if case["grid"] == GRIDS[grid_name]:
            errors = np.array(case["w2"], dtype=float)[:, column]
            curves[case["method"]] = (np.array(case["evaluations"], dtype=float), errors)
    return curves


def make_method(method: str, eta: float) -> Method:
    """The sampler with the given name, as the experiments build it."""
    for candidate in setup.methods(False, eta):
        if candidate.name == method:
            return candidate
    raise ValueError(f"no sampler named {method} for eta = {eta:g}")


def live_error(method: str, eta: float, grid_name: str, width: float, budget: int) -> tuple[int, float]:
    """Exact error of one run: (score evaluations used, Wasserstein-2 distance to the exact law)."""
    forward = schedule()
    sampler = make_method(method, eta)
    grid = setup.grid(GRIDS[grid_name], forward, setup.steps_for(sampler, budget), stopping_time())
    result = propagate(sampler, forward, eta, grid, setup.TARGET_MEAN, width**2)
    return sampler.evaluations(grid), float(result.wasserstein2)


def grid_case(eta: float, width: float) -> dict:
    """Stored case of the study of grids: first order exponential sampler, Kullback-Leibler divergence."""
    target = f"G({width:g})"
    for case in _grid_cases():
        if case["method"] == "exp-euler-data" and case["objective"] == "kl" and case["eta"] == eta and case["target"] == target:
            return case
    raise ValueError(f"no stored case for eta = {eta:g} and width {width:g}")


def closed_form_grid(eta: float, assumed_width: float, budget: int) -> np.ndarray:
    """Times of the closed-form grid built for the given width, decreasing."""
    forward = schedule()
    return optimal_grids.law_grid(forward, eta, assumed_width, budget, forward.T, stopping_time())


def grid_points(eta: float, width: float, assumed_width: float, budget: int) -> dict[str, np.ndarray]:
    """Grid points of every grid in the logarithmic signal-to-noise ratio, from the noise end to the data end."""
    forward = schedule()
    points = {}
    for name, code in GRIDS.items():
        points[name] = np.asarray(forward.lam(setup.grid(code, forward, budget, stopping_time())), dtype=float)
    points[CLOSED_FORM] = np.asarray(forward.lam(closed_form_grid(eta, assumed_width, budget)), dtype=float)
    steps = np.array(grid_case(eta, width)["optimised"][str(budget)]["steps"], dtype=float)
    points[OPTIMIZED] = float(forward.lam(forward.T)) + np.concatenate([[0.0], np.cumsum(steps)])
    return points


def closed_form_error(eta: float, width: float, assumed_width: float, budget: int) -> float:
    """Kullback-Leibler divergence of the sampler on the closed-form grid built for `assumed_width`."""
    forward = schedule()
    objective = optimal_grids.GridObjective(
        ExponentialEuler("data"), forward, eta, setup.TARGET_MEAN, np.array([width**2]), forward.T, stopping_time(), "kl"
    )
    return float(objective.value_on(closed_form_grid(eta, assumed_width, budget)))


def grid_errors(eta: float, width: float, assumed_width: float, budget: int) -> dict[str, float]:
    """Kullback-Leibler divergence on every grid at the same budget, in the order of the picture."""
    case = grid_case(eta, width)
    index = case["budgets"].index(budget)
    errors = {name: float(case["errors"][code][index]) for name, code in GRIDS.items()}
    errors[CLOSED_FORM] = closed_form_error(eta, width, assumed_width, budget)
    errors[OPTIMIZED] = float(case["errors"]["optimised"][index])
    return errors


def crossover(width: float) -> float | None:
    """Logarithmic signal-to-noise ratio at which the noise equals the data width, if a grid reaches it."""
    forward = schedule()
    value = -float(np.log(width))
    inside = float(forward.lam(forward.T)) < value < float(forward.lam(stopping_time()))
    return value if inside else None
