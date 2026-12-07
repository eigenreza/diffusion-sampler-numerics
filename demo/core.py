"""Pure functions behind the demo pages: the target, one sampling run and its error.

Nothing in this module draws or depends on the page framework, so every
function can be tested and timed on its own.

The target is a mixture of four narrow Gaussian bumps in the plane, one in
each quadrant. A run starts a cloud of particles from the exact law of the
forward process at its final time and moves it to the stopping time with one
of the samplers of the package, using the exact score of the mixture.

The error of a run compares the share of the final cloud in a few regions
of the plane with the exact probability of each region. The exact values
belong to the law of the forward process at the stopping time, which is what
the sampling equation produces when it is solved without error. This law is
again a mixture, so every exact value is a closed formula.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy import special

from sampler_numerics.experiments import setup
from sampler_numerics.integrators import (
    EulerMaruyama,
    ExponentialEuler,
    ExponentialMidpoint,
    Method,
    StochasticHeun,
    integrate,
)
from sampler_numerics.problems import ReverseProblem
from sampler_numerics.schedules import Schedule
from sampler_numerics.targets import DiffusedTarget, GaussianMixture

# The forward process of the demo: variance preserving, with the settings of the package.
SCHEDULE_NAME = "vp"

N_PARTICLES = 2000
SEED = 0

# Display name of each sampler and how to build it.
METHODS = {
    "Euler-Maruyama": lambda: EulerMaruyama(),
    "Exponential Euler, data form": lambda: ExponentialEuler("data"),
    "Stochastic Heun": lambda: StochasticHeun(),
    "Exponential midpoint, data form": lambda: ExponentialMidpoint("data"),
}

# Display name of each time grid and its name in the experiments of the package.
GRIDS = {
    "Uniform in time": "Us",
    "Uniform in log signal-to-noise ratio": "L",
    "Polynomial in noise-to-signal ratio": "K",
}

# Centers, weights and common standard deviation of the four bumps of the target.
MODE_CENTERS = np.array([[1.0, 1.0], [-1.0, 1.0], [-1.0, -1.0], [1.0, -1.0]])
MODE_WEIGHTS = np.array([0.4, 0.3, 0.2, 0.1])
MODE_WIDTH = 0.12

# The error compares the share of particles in each of these regions with its exact
# probability. Each region is a rectangle with sides parallel to the axes: the
# four quadrants, then a square around each mode whose half side is the mode width.
REGION_NAMES = (
    "upper right quadrant",
    "upper left quadrant",
    "lower left quadrant",
    "lower right quadrant",
    *(f"square around the mode at ({first:g}, {second:g})" for first, second in MODE_CENTERS),
)
_INF = np.inf
REGION_LOWER = np.array(
    [[0.0, 0.0], [-_INF, 0.0], [-_INF, -_INF], [0.0, -_INF], *(MODE_CENTERS - MODE_WIDTH)]
)
REGION_UPPER = np.array(
    [[_INF, _INF], [0.0, _INF], [0.0, 0.0], [_INF, 0.0], *(MODE_CENTERS + MODE_WIDTH)]
)

# Probability that an exact sample exceeds the noise level reported with the error.
NOISE_LEVEL_RISK = 0.05


def schedule() -> Schedule:
    """The forward process used by the demo."""
    return setup.SCHEDULES[SCHEDULE_NAME]


def stopping_time() -> float:
    """The time at which every grid of the demo ends."""
    return setup.STOPPING_TIME[SCHEDULE_NAME]


def target() -> GaussianMixture:
    """The four-mode mixture that the samplers aim at."""
    return GaussianMixture.isotropic(MODE_WEIGHTS, MODE_CENTERS, MODE_WIDTH, name="four modes")


def reference_law() -> GaussianMixture:
    """Law of the forward process at the stopping time.

    The sampling equation solved without error ends in this law. It is the
    target scaled by alpha and blurred by a Gaussian of standard deviation
    sigma, both taken at the stopping time, and differs from the target by
    far less than the width of a mode.
    """
    return target().marginal(schedule(), stopping_time())


def make_method(method_name: str) -> Method:
    return METHODS[method_name]()


def make_grid(grid_name: str, n_steps: int) -> np.ndarray:
    """Decreasing times from the final time of the forward process to the stopping time."""
    return setup.grid(GRIDS[grid_name], schedule(), n_steps, stopping_time())


def region_shares(x: np.ndarray) -> np.ndarray:
    """Share of the rows of x that lie in each region, shape (8,)."""
    x = np.atleast_2d(np.asarray(x, dtype=float))
    inside = (x[:, None, :] > REGION_LOWER[None]) & (x[:, None, :] <= REGION_UPPER[None])
    return inside.all(axis=2).mean(axis=0)


def region_probabilities(law: GaussianMixture) -> np.ndarray:
    """Exact probability of each region under a mixture, shape (8,).

    The mixture must be two-dimensional with diagonal covariances. Within a
    component the two coordinates are then independent normal variables, so
    the probability of a rectangle is a product of two differences of the
    normal distribution function, and the mixture adds these with its weights.
    """
    if law.d != 2 or law.bases is not None:
        raise ValueError("the exact values need a two-dimensional mixture with diagonal covariances")
    deviations = np.sqrt(law.variances)
    upper = special.ndtr((REGION_UPPER[:, None, :] - law.means[None]) / deviations[None])
    lower = special.ndtr((REGION_LOWER[:, None, :] - law.means[None]) / deviations[None])
    return (upper - lower).prod(axis=2) @ law.weights


def noise_quantile(n_regions: int, risk: float = NOISE_LEVEL_RISK) -> float:
    """Normal quantile whose upper tail has probability risk / (2 n_regions)."""
    return float(special.ndtri(1.0 - risk / (2.0 * n_regions)))


def noise_level(probabilities: np.ndarray, n: int, risk: float = NOISE_LEVEL_RISK) -> float:
    """Level that the error of an exact sample of size n exceeds with probability at most `risk`.

    The share of an exact sample in a region of probability p is close to
    normal with standard deviation sqrt(p (1 - p) / n). The risk is split
    evenly over the regions and over the two signs of each difference, and
    the bound on the largest difference follows by adding the probabilities.
    """
    largest = np.sqrt(np.max(probabilities * (1.0 - probabilities)) / n)
    return noise_quantile(len(probabilities), risk) * float(largest)


def cloud_error(cloud: np.ndarray, law: GaussianMixture) -> dict:
    """Largest absolute difference between the shares of the cloud and the exact probabilities.

    Returns the error, the index of the region where it occurs, the shares
    of the cloud, the exact probabilities, and the noise level of an exact
    sample of the same size.
    """
    probabilities = region_probabilities(law)
    shares = region_shares(cloud)
    differences = np.abs(shares - probabilities)
    worst = int(np.argmax(differences))
    return {
        "error": float(differences[worst]),
        "worst": worst,
        "shares": shares,
        "probabilities": probabilities,
        "noise_level": noise_level(probabilities, len(cloud)),
    }


@dataclass(frozen=True)
class Run:
    """One sampling run.

    grid: the times, decreasing, shape (N + 1,).
    clouds: the particles at each time of the grid, shape (N + 1, n, 2).
    evaluations: number of score evaluations the method uses on the grid.
    error, worst, shares, probabilities, noise_level: as returned by
        `cloud_error` for the final cloud.
    """

    grid: np.ndarray
    clouds: np.ndarray
    evaluations: int
    error: float
    worst: int
    shares: np.ndarray
    probabilities: np.ndarray
    noise_level: float


def run_sampler(
    method_name: str,
    grid_name: str,
    n_steps: int,
    eta: float,
    n_particles: int = N_PARTICLES,
    seed: int = SEED,
) -> Run:
    """Move a cloud of particles from the noise end to the stopping time and measure its error.

    The particles start as independent draws from the exact law of the
    forward process at its final time. One random generator with a fixed
    seed supplies the starting cloud and then the noise of every step, so a
    run is reproducible and every setting starts from the same cloud.
    """
    forward = schedule()
    mixture = target()
    problem = ReverseProblem(DiffusedTarget(mixture, forward), float(eta))
    method = make_method(method_name)
    grid = make_grid(grid_name, n_steps)
    rng = np.random.default_rng(seed)

    clouds = np.empty((len(grid), n_particles, mixture.d))
    clouds[0] = mixture.marginal(forward, float(grid[0])).sample(n_particles, rng)
    for k in range(len(grid) - 1):
        # One step at a time, to keep the cloud after every step.
        clouds[k + 1] = integrate(method, problem, grid[k : k + 2], clouds[k], rng)

    evaluations = method.evaluations(grid)
    if problem.evaluations != evaluations:
        raise RuntimeError("the count of score evaluations differs from the count the method declares")
    measured = cloud_error(clouds[-1], mixture.marginal(forward, float(grid[-1])))
    return Run(grid=grid, clouds=clouds, evaluations=evaluations, **measured)


def density_on_mesh(law: GaussianMixture, half_width: float, points: int = 161) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Density of a mixture on a square mesh centered at the origin, for a contour plot."""
    axis = np.linspace(-half_width, half_width, points)
    first, second = np.meshgrid(axis, axis)
    nodes = np.column_stack([first.ravel(), second.ravel()])
    return axis, axis, np.exp(law.log_density(nodes)).reshape(points, points)
