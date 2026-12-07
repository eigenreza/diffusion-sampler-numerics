"""Weak errors of one-step samplers on one-dimensional mixture targets, without sampling.

For a test function phi and a time grid t_0 > t_1 > ... > t_N, the expectation
of phi under the numerical solution follows from the backward recursion

    u_N = phi,    u_n(x) = E[ u_{n+1}( Phi_n(x, xi) ) ],    E[phi(X_N)] = integral of u_0 against the law of X_0,

where Phi_n is one step of the method from t_n to t_{n+1} and xi holds its
standard normal inputs. The expectation over xi is a Gauss-Hermite rule, and
each u_n is stored as a piecewise polynomial on a mesh. X_0 has the exact
marginal at t_0, so the result contains the discretization error of the
method only, up to the error of the quadrature and of the interpolation.
`weak_errors` repeats the computation at half the resolution to measure both.

The interpolant is local. On each mesh element it is the polynomial through
the values at Chebyshev points of the second kind, evaluated by the
barycentric formula. This matters for narrow modes. Between two modes u_n
changes quickly in a region that carries no probability, and the error made
there must not spread into the modes.

The mesh is rebuilt at every grid time from the exact marginal, which is a
Gaussian mixture. It has fine elements around each component, wider elements
in the tails, and extra elements where two neighboring components overlap. A
forward pass of a fixed cloud of points through the method, the pilot, shows
where the numerical solution lives, and the mesh covers that range as well.

For eta = 0 the solution map is deterministic. Then u_n has a steep front at
the point where the paths toward two neighboring modes separate. The pilot
follows that point, and the mesh is graded geometrically toward it.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from typing import Callable, Mapping

import numpy as np
from numpy.polynomial import chebyshev
from numpy.polynomial.hermite_e import hermegauss
from scipy import linalg, sparse, special

from .integrators import Method
from .problems import ReverseProblem
from .schedules import Schedule
from .targets import DiffusedTarget, GaussianMixture

CORE = 7.0  # fine elements cover this many standard deviations around each component mean
REACH = 12.0  # the elements of a component end at this many standard deviations
LAYER_SPAN = 24.0  # half-width of a refined overlap region, in units of its decay length
PILOT_POINTS = 2000
EXACT_NODES = 100  # Gauss-Hermite nodes per component for exact expectations
MOST_GROWTH = 6  # a step uses at most 2^MOST_GROWTH times the quadrature nodes of the resolution


@dataclass(frozen=True)
class Resolution:
    """Accuracy parameters of the recursion.

    width: width of a fine element in units of the component standard deviation.
    degree: polynomial degree of the interpolant on each element.
    quadrature: number of Gauss-Hermite nodes for each normal input. A step
        whose noise is wide against the narrowest feature of the marginal law
        uses more nodes, up to 64 times as many.
    """

    width: float = 0.25
    degree: int = 8
    quadrature: int = 32

    def halved(self) -> "Resolution":
        """Elements twice as wide and half as many quadrature nodes."""
        return Resolution(2.0 * self.width, self.degree, max(self.quadrature // 2, 2))


@dataclass(frozen=True)
class WeakErrors:
    """Weak errors of a sampler, one entry for each test function.

    error: numerical minus exact expectation at the given resolution.
    error_coarse: the same at half the resolution.
    trusted: True where the two differ by at most one percent of the error.
    mass_outside: largest probability, over the steps, that a step leaves the mesh.
    exact: the exact expectations.
    """

    error: np.ndarray
    error_coarse: np.ndarray
    trusted: np.ndarray
    mass_outside: float
    exact: np.ndarray


def standard_test_functions() -> dict[str, Callable]:
    """The functions x, x^2, cos(w x) and sin(w x) for w in {1, 2, 5}."""
    functions: dict[str, Callable] = {"x": lambda x: x, "x2": lambda x: x**2}
    for w in (1, 2, 5):
        functions[f"cos{w}"] = lambda x, w=w: np.cos(w * x)
        functions[f"sin{w}"] = lambda x, w=w: np.sin(w * x)
    return functions


def _functions(test_functions) -> list[Callable]:
    """Test functions as a list; a mapping contributes its values."""
    return list(test_functions.values() if isinstance(test_functions, Mapping) else test_functions)


def exact_expectations(target: GaussianMixture, schedule: Schedule, t: float, test_functions) -> np.ndarray:
    """E[phi(X_t)] under the exact marginal at time t, one value for each test function.

    Each component is integrated by a Gauss-Hermite rule, so phi must be smooth
    on the scale of the component widths. A component of zero variance
    contributes phi at its mean.
    """
    if target.d != 1:
        raise ValueError("the target must be one-dimensional")
    law = target.marginal(schedule, float(t))
    z, w = hermegauss(EXACT_NODES)
    x, w = law.means + np.sqrt(law.variances) * z, w / w.sum()
    return np.array([law.weights @ (np.asarray(phi(x), dtype=float) @ w) for phi in _functions(test_functions)])


@lru_cache(maxsize=64)
def _normal_rule(inputs: int, nodes: int) -> tuple[np.ndarray, np.ndarray]:
    """Tensor Gauss-Hermite rule for independent standard normal inputs.

    Returns the nodes, shape (inputs, Q), and the weights, shape (Q,). Nodes
    whose weight is below 1e-17 are left out. Rules with more than 128 nodes
    come from the eigenvalue problem of the three-term recurrence, because
    `hermegauss` overflows for several hundred nodes.
    """
    if nodes <= 128:
        z, w = hermegauss(nodes)
    else:
        z, vectors = linalg.eigh_tridiagonal(np.zeros(nodes), np.sqrt(np.arange(1.0, nodes)))
        w = vectors[0] ** 2
    w = w / w.sum()
    xi = np.stack([g.ravel() for g in np.meshgrid(*[z] * inputs, indexing="ij")])
    weights = np.prod(np.meshgrid(*[w] * inputs, indexing="ij"), axis=0).ravel()
    keep = weights > 1e-17
    return xi[:, keep], weights[keep]


def _reference(degree: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Chebyshev points of the second kind on [-1, 1] with barycentric and quadrature weights."""
    j = np.arange(degree + 1)
    points = -np.cos(np.pi * j / degree)
    barycentric = (-1.0) ** j
    barycentric[[0, -1]] *= 0.5
    moments = np.zeros(degree + 1)
    moments[::2] = 2.0 / (1.0 - j[::2] ** 2)
    return points, barycentric, np.linalg.solve(chebyshev.chebvander(points, degree).T, moments)


def _lattice(lo: float, hi: float, width: float) -> np.ndarray:
    """Multiples of the power of two nearest to `width` that cover [lo, hi]. Such lattices are nested."""
    step = 2.0 ** np.round(np.log2(width))
    return step * np.arange(np.floor(lo / step), np.ceil(hi / step) + 1.0)


def _crossings(law: GaussianMixture) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Points between neighboring components where their weighted densities are equal.

    Returns the points, the length over which the density ratio changes by a
    factor e there, and the distance to the nearer mean in standard
    deviations. Pairs without such a point between their means are left out.
    """
    order = np.argsort(law.means[:, 0])
    m, v, w = law.means[order, 0], law.variances[order, 0], law.weights[order]
    center, half, va, vb = 0.5 * (m[1:] + m[:-1]), 0.5 * np.diff(m), v[:-1], v[1:]
    # The log of the density ratio is A y^2 + B y + C in y = x - center.
    A = 0.5 * (1.0 / vb - 1.0 / va)
    B = -half * (1.0 / va + 1.0 / vb)
    C = np.log(w[:-1] / w[1:]) + 0.5 * np.log(vb / va) + half**2 * A
    with np.errstate(divide="ignore", invalid="ignore"):
        q = -0.5 * (B - np.sqrt(np.maximum(B * B - 4.0 * A * C, 0.0)))
        y = np.where(np.abs(C / q) < half, C / q, q / A)
        valid = np.abs(y) < half
        length = 1.0 / np.abs(2.0 * A * y + B)
        depth = np.minimum((y + half) / np.sqrt(va), (half - y) / np.sqrt(vb))
    return (center + y)[valid], length[valid], depth[valid]


def _mesh(law: GaussianMixture, resolution: Resolution, cloud: np.ndarray, fronts: np.ndarray):
    """Mesh for one marginal law, and the width of the narrowest feature of that law.

    cloud: least value, largest value and standard deviation of the pilot cloud.
    fronts: pairs of neighboring pilot paths that end in different modes.
    Returns the element boundaries in increasing order and the feature width.
    """
    m, s, h = law.means[:, 0], np.sqrt(law.variances[:, 0]), resolution.width
    parts, feature = [], s.min()
    for mk, sk in zip(m, s):
        parts.append(_lattice(mk - CORE * sk, mk + CORE * sk, h * sk))
        parts.append(_lattice(mk - REACH * sk, mk + REACH * sk, 4.0 * h * sk))
    for point, length, depth in zip(*_crossings(law)):
        if depth < REACH and length < 0.5 * s.max():
            finer = float(np.clip(1.5 * length / max(cloud[3], 1e-300), 0.125, 1.0))
            parts.append(_lattice(point - LAYER_SPAN * length, point + LAYER_SPAN * length, 2.0 * h * length * finer))
            feature = min(feature, 1.5 * length) if depth < CORE else feature
    lo, hi, spread = cloud[:3]
    if np.all(np.isfinite(cloud)) and spread > 0.0:
        parts.append(_lattice(lo - 0.25 * (hi - lo), hi + 0.25 * (hi - lo), 2.0 * h * spread))
    edges = np.unique(np.concatenate(parts))
    edges = np.union1d(edges, _lattice(edges[0], edges[-1], (edges[-1] - edges[0]) / 8.0))
    # Geometric grading toward each end of a front that lies within reach of a mode.
    ratio = 2.0 ** (-2.0 * h)
    powers = ratio ** np.arange(int(np.log(1e-13) / np.log(ratio)))
    for pair in fronts:
        for end, sign in zip(pair, (-1.0, 1.0)):
            depth = np.abs(end - m) / s
            beyond = edges[(edges - end) * sign >= s[np.argmin(depth)]]
            if depth.min() < REACH and beyond.size > 0:
                outer = beyond[0] if sign > 0.0 else beyond[-1]
                keep = ((edges - end) * sign < 0.0) | ((edges - outer) * sign > 0.0)
                edges = np.union1d(edges[keep], end + (outer - end) * powers)
    return edges, feature


def _nodes(edges: np.ndarray, points: np.ndarray, quadrature: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Interpolation nodes of a mesh, shared on element boundaries, and its composite quadrature weights."""
    q = len(points) - 1
    mid, half = 0.5 * (edges[1:] + edges[:-1]), 0.5 * np.diff(edges)
    x = np.append((mid[:, None] + half[:, None] * points[:-1]).ravel(), edges[-1])
    x[:-1:q] = edges[:-1]
    measure = np.zeros(x.size)
    np.add.at(measure, np.arange(len(mid))[:, None] * q + np.arange(q + 1), half[:, None] * quadrature)
    return x, measure


def _averaging_matrix(edges, y, points, barycentric, weights):
    """Sparse matrix from nodal values on a mesh to quadrature averages of the interpolant.

    y holds len(weights) image points for each row of the matrix, row after
    row. A point outside the mesh takes the value at the nearest end. The
    second result is, for each row, the quadrature weight of such points.
    """
    Q, q = len(weights), len(points) - 1
    e = np.clip(np.searchsorted(edges, y, side="right") - 1, 0, len(edges) - 2).astype(np.int32)
    local = np.clip((2.0 * y - edges[e] - edges[e + 1]) / (edges[e + 1] - edges[e]), -1.0, 1.0)
    data = local[:, None] - points
    # A point on a node gets a tiny distance, which gives that node the whole weight.
    np.copyto(data, 1e-100, where=data == 0.0)
    np.divide(barycentric, data, out=data)
    data *= (np.tile(weights, y.size // Q) / data.sum(axis=1))[:, None]
    indices = (e[:, None] * np.int32(q) + np.arange(q + 1, dtype=np.int32)).ravel()
    indptr = np.arange(0, data.size + 1, Q * (q + 1), dtype=np.int32)
    matrix = sparse.csr_matrix((data.ravel(), indices, indptr), shape=(y.size // Q, (len(edges) - 1) * q + 1))
    outside = ((y < edges[0]) | (y > edges[-1])).reshape(-1, Q) @ weights
    return matrix, outside


def _pilot(method: Method, problem: ReverseProblem, grid: np.ndarray, start: GaussianMixture, final: GaussianMixture):
    """Forward pass of a fixed cloud of points through the method.

    The cloud starts at quantiles of the start law. Its normal inputs are
    quantiles of the standard normal law in an order drawn from a fixed seed.
    Returns, for each grid time, the least value, the largest value and the
    standard deviation of the cloud, and the width of the noise in the step
    that starts there. For eta = 0 it also returns, for each crossing of the
    final law, the paths of two start points that agree to rounding and end
    on opposite sides of the crossing.
    """
    levels = (np.arange(PILOT_POINTS) + 0.5) / PILOT_POINTS
    rng = np.random.default_rng(0)
    noise = np.zeros(grid.size)

    def push(x):
        path = [x]
        for n, (t_a, t_b) in enumerate(zip(grid[:-1], grid[1:])):
            xi = np.zeros((method.noise_inputs, x.size, 1))
            if problem.eta > 0.0:
                still = method.step(problem, float(t_a), float(t_b), x[::10, None], xi[:, ::10])[:, 0]
                xi = special.ndtri(np.stack([rng.permutation(levels) for _ in xi]))[:, :, None]
            x = method.step(problem, float(t_a), float(t_b), x[:, None], xi)[:, 0]
            if problem.eta > 0.0:
                # A stage inside the step can carry more noise than the step as a whole.
                noise[n] = max(np.std(x[::10] - still), problem.diffusion(float(t_a)) * np.sqrt(t_a - t_b))
            path.append(x)
        return np.array(path)

    points = start.quantile(levels)
    path = push(points)
    cloud = np.stack([path.min(axis=1), path.max(axis=1), path.std(axis=1), noise], axis=1)
    fronts = []
    for crossing in _crossings(final)[0] if problem.eta == 0.0 else []:
        trial, pair = points, path
        if not pair[-1, 0] < crossing < pair[-1, -1]:
            continue
        for _ in range(12):
            i = max(int(np.argmax(pair[-1] > crossing)), 1)
            if np.nextafter(trial[i - 1], trial[i]) >= trial[i]:
                break
            trial = np.linspace(trial[i - 1], trial[i], 1025)
            pair = push(trial)
        i = max(int(np.argmax(pair[-1] > crossing)), 1)
        fronts.append(pair[:, i - 1 : i + 1])
    return cloud, np.stack(fronts, axis=1) if fronts else np.empty((len(grid), 0, 2))


def _recursion(method, target, schedule, eta, grid, functions, resolution) -> tuple[np.ndarray, float]:
    """Backward recursion. Returns the expectations and the largest mass that left the mesh."""
    grid = np.asarray(grid, dtype=float)
    if target.d != 1 or grid.size < 2:
        raise ValueError("the target must be one-dimensional and the grid needs at least two times")
    problem = ReverseProblem(DiffusedTarget(target, schedule), eta)
    laws = [target.marginal(schedule, float(t)) for t in grid]
    if np.any(laws[-1].variances <= 0.0):
        raise ValueError("a point mass needs a positive last grid time")
    cloud, fronts = _pilot(method, problem, grid, laws[0], laws[-1])
    points, barycentric, quadrature = _reference(resolution.degree)
    edges, feature = _mesh(laws[-1], resolution, cloud[-1], fronts[-1])
    x, measure = _nodes(edges, points, quadrature)
    u = np.stack([np.asarray(phi(x), dtype=float) for phi in functions], axis=1)
    mass_outside = 0.0
    for n in range(grid.size - 2, -1, -1):
        # A Gauss-Hermite rule with Q nodes integrates a feature of width a under noise of
        # width b with an error near (1 + 2 a^2 / b^2)^(-Q). The rule grows to keep this small.
        nodes = 1
        if eta > 0.0:
            need = 1.0 / np.log1p(2.0 * (feature / max(cloud[n, 3], 1e-12 * feature)) ** 2)
            most = MOST_GROWTH if method.noise_inputs == 1 else 0
            nodes = resolution.quadrature * 2 ** int(np.clip(np.ceil(np.log2(need)), 0, most))
        xi, weights = _normal_rule(method.noise_inputs, nodes)
        edges_next = edges
        edges, feature = _mesh(laws[n], resolution, cloud[n], fronts[n])
        x, measure = _nodes(edges, points, quadrature)
        start, inputs = np.repeat(x, weights.size)[:, None], np.tile(xi, (1, x.size))[:, :, None]
        y = method.step(problem, float(grid[n]), float(grid[n + 1]), start, inputs)[:, 0]
        matrix, outside = _averaging_matrix(edges_next, y, points, barycentric, weights)
        u = matrix @ u
        v = laws[n].variances
        measure *= (laws[n].weights / np.sqrt(2.0 * np.pi * v[:, 0])) @ np.exp(-0.5 * (x - laws[n].means) ** 2 / v)
        mass_outside = max(mass_outside, float(measure @ outside))
    return measure @ u, mass_outside


def numerical_expectations(
    method: Method, target: GaussianMixture, schedule: Schedule, eta: float, grid: np.ndarray, test_functions,
    resolution: Resolution = Resolution(),
) -> np.ndarray:
    """E[phi(X_N)] for the sampler started from the exact marginal at grid[0].

    All test functions are carried through the recursion together. They are
    vectorized callables, given as a sequence or as the values of a mapping.
    """
    return _recursion(method, target, schedule, eta, grid, _functions(test_functions), resolution)[0]


def weak_errors(
    method: Method, target: GaussianMixture, schedule: Schedule, eta: float, grid: np.ndarray, test_functions,
    resolution: Resolution = Resolution(),
) -> WeakErrors:
    """Weak errors E[phi(X_N)] - E[phi(X(t_N))], with a check of their accuracy.

    The recursion runs at the given resolution and at half of it. An error is
    marked as trusted when the two results differ by at most one percent of it.
    """
    functions = _functions(test_functions)
    exact = exact_expectations(target, schedule, float(np.asarray(grid)[-1]), functions)
    fine, mass_outside = _recursion(method, target, schedule, eta, grid, functions, resolution)
    coarse, _ = _recursion(method, target, schedule, eta, grid, functions, resolution.halved())
    error, error_coarse = fine - exact, coarse - exact
    trusted = np.abs(error - error_coarse) <= 0.01 * np.abs(error)
    return WeakErrors(error, error_coarse, trusted, mass_outside, exact)
