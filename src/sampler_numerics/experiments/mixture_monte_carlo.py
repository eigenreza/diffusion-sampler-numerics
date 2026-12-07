"""Monte Carlo cross-check of the backward recursion on two mixtures.

For each case the sampler is run on 20 independent batches of 50,000
samples. Each expectation gets a 95 percent interval from the 20 batch
means. The result says, for each test function, whether the value of the
deterministic recursion lies in that interval. About one in twenty is
expected to lie outside by chance.

Two quantities are reported from the samples only, because the recursion
needs a smooth test function: the mass to the left of the midpoint between
the modes, and the Wasserstein-1 distance to the exact law. The latter is
shown next to the same distance for exact samples of the same size, which is
its sampling floor.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy import stats

from .. import weak1d
from ..integrators import EulerMaruyama, ExponentialEuler, ExponentialMidpoint, StochasticHeun, integrate
from ..problems import ReverseProblem
from ..reporting import write_json
from ..targets import DiffusedTarget
from . import setup
from .mixture_dial import target_of

ROOT_SEED = 20260
BATCHES = 20
BATCH_SIZE = 50_000
TARGETS = ["M(0.03)", "M-narrow"]
BUDGETS = [16, 64]
PROCESS, ETA, GRID = "vp", 1.0, "L"


def methods():
    return [EulerMaruyama(), ExponentialEuler("data"), StochasticHeun(), ExponentialMidpoint("data")]


def interval(batch_values: np.ndarray):
    """Mean and half-width of the 95 percent interval from the batch means (rows are batches)."""
    k = batch_values.shape[0]
    mean = batch_values.mean(axis=0)
    half = stats.t.ppf(0.975, k - 1) * batch_values.std(axis=0, ddof=1) / np.sqrt(k)
    return mean, half


def wasserstein1(samples: np.ndarray, law) -> float:
    """Wasserstein-1 distance between the empirical law of the samples and a one-dimensional mixture."""
    x = np.sort(samples.ravel())
    levels = (np.arange(x.size) + 0.5) / x.size
    return float(np.mean(np.abs(x - law.quantile(levels))))


def run_case(target_name: str, method, budget: int, seed, batches: int, batch_size: int) -> dict:
    schedule = setup.SCHEDULES[PROCESS]
    target = target_of(target_name)
    functions = weak1d.standard_test_functions()
    n = setup.steps_for(method, budget)
    grid = setup.grid(GRID, schedule, n, setup.STOPPING_TIME[PROCESS])
    start = target.marginal(schedule, schedule.T)
    final = target.marginal(schedule, float(grid[-1]))
    problem = ReverseProblem(DiffusedTarget(target, schedule), ETA)
    means, left, distance, floor = [], [], [], []
    for child in seed.spawn(batches):
        rng = np.random.default_rng(child)
        out = integrate(method, problem, grid, start.sample(batch_size, rng), rng)[:, 0]
        means.append([float(np.mean(phi(out))) for phi in functions.values()])
        left.append(float(np.mean(out < 0.0)))
        distance.append(wasserstein1(out, final))
        floor.append(wasserstein1(final.sample(batch_size, rng), final))
    exact = weak1d.exact_expectations(target, schedule, float(grid[-1]), functions)
    recursion = weak1d.numerical_expectations(method, target, schedule, ETA, grid, functions)
    mean, half = interval(np.array(means))
    left_mean, left_half = interval(np.array(left)[:, None])
    w1_mean, w1_half = interval(np.array(distance)[:, None])
    floor_mean, floor_half = interval(np.array(floor)[:, None])
    inside = np.abs(recursion - mean) <= half
    return {
        "target": target_name,
        "method": method.name,
        "budget": budget,
        "functions": list(functions),
        "exact": exact,
        "recursion": recursion,
        "monte_carlo": mean,
        "half_width": half,
        "recursion_inside_interval": inside,
        "weak_error_recursion": recursion - exact,
        "weak_error_monte_carlo": mean - exact,
        "mass_left": {"exact": float(final.cdf(np.array([0.0]))[0]), "monte_carlo": float(left_mean[0]), "half_width": float(left_half[0])},
        "wasserstein1": {"monte_carlo": float(w1_mean[0]), "half_width": float(w1_half[0]), "sampling_floor": float(floor_mean[0]), "floor_half_width": float(floor_half[0])},
    }


def table(cases: list[dict]) -> str:
    lines = [
        "# Monte Carlo cross-check of the recursion",
        "",
        "Inside: number of the eight test functions for which the value of the recursion lies in the 95 percent interval of the Monte Carlo estimate.",
        "",
        "| target | method | N | inside | mass left of 0, exact | mass left of 0, sampled | Wasserstein-1 | sampling floor |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for case in cases:
        left, w1 = case["mass_left"], case["wasserstein1"]
        lines.append(
            f"| {case['target']} | {case['method']} | {case['budget']} | {int(np.sum(case['recursion_inside_interval']))} of {len(case['functions'])} | "
            f"{left['exact']:.5f} | {left['monte_carlo']:.5f} +- {left['half_width']:.5f} | {w1['monte_carlo']:.5f} +- {w1['half_width']:.5f} | {w1['sampling_floor']:.5f} +- {w1['floor_half_width']:.5f} |"
        )
    return "\n".join(lines) + "\n"


def main(root: Path, quick: bool = False) -> int:
    batches, batch_size = (4, 5_000) if quick else (BATCHES, BATCH_SIZE)
    out = Path(root) / "results" / "order"
    if quick:
        out = out / "quick"
    root_seed = np.random.SeedSequence(ROOT_SEED)
    combos = [(t, m, b) for t in TARGETS for m in methods() for b in ([16] if quick else BUDGETS)]
    cases = [run_case(t, m, b, seed, batches, batch_size) for (t, m, b), seed in zip(combos, root_seed.spawn(len(combos)))]
    payload = {"process": PROCESS, "eta": ETA, "grid": GRID, "batches": batches, "batch_size": batch_size, "root_seed": ROOT_SEED, "cases": cases}
    write_json(out / "mixture_monte_carlo.json", payload, digits=8)
    (out / "tables").mkdir(parents=True, exist_ok=True)
    (out / "tables" / "mixture_monte_carlo.md").write_text(table(cases), encoding="utf-8", newline="\n")
    inside = sum(int(np.sum(c["recursion_inside_interval"])) for c in cases)
    print(f"mixture cross-check: recursion inside the interval for {inside} of {sum(len(c['functions']) for c in cases)} expectations")
    return 0
