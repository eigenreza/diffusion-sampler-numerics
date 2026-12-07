"""Grids built for a Gaussian, used on two-mode mixtures that were not used for fitting.

The targets are mixtures with two equal components at distance 3 and
component width s in {0.2, 0.02}. The method is the first order exponential
step in data form. The closed-form grid needs one scale of the data. Two
choices are reported:

- `law (mixture width)`: the standard deviation of the mixture, which is all
  that the covariance of the target gives;
- `law (component width)`: the width s of one component, which uses more
  than the covariance and is reported separately for that reason.

The error is the largest weak error over eight test functions, computed by
the backward recursion and kept only where the recursion passes its
one percent check.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from .. import optimal_grids, weak1d
from ..integrators import ExponentialEuler
from ..reporting import write_json
from ..targets import GaussianMixture
from . import setup

BUDGETS = [8, 16, 32, 64, 128, 256]
QUICK_BUDGETS = [8, 16]
WIDTHS = [0.2, 0.02]
SEPARATION = 3.0
ETAS = [0.0, 0.5, 1.0]
GRIDS = ["Us", "L", "K", "law (mixture width)", "law (component width)"]


def held_out_mixture(width: float) -> GaussianMixture:
    half = 0.5 * SEPARATION
    return GaussianMixture.isotropic([0.5, 0.5], [[-half], [half]], [width, width], name=f"mixture(separation 3, s = {width:g})")


def build_grid(name: str, schedule, eta: float, width: float, n: int, t_end: float) -> np.ndarray:
    if name in ("Us", "L", "K"):
        return setup.grid(name, schedule, n, t_end)
    scale = float(np.sqrt(width**2 + (0.5 * SEPARATION) ** 2)) if name == "law (mixture width)" else width
    return optimal_grids.law_grid(schedule, eta, scale, n, schedule.T, t_end)


def run_case(job) -> dict:
    process, eta, width, grid_name, budgets = job
    schedule = setup.SCHEDULES[process]
    target = held_out_mixture(width)
    functions = weak1d.standard_test_functions()
    method = ExponentialEuler("data")
    errors, trusted = [], []
    for budget in budgets:
        grid = build_grid(grid_name, schedule, eta, width, budget, setup.STOPPING_TIME[process])
        result = weak1d.weak_errors(method, target, schedule, eta, grid, functions)
        errors.append(result.error)
        trusted.append(result.trusted)
    errors, trusted = np.array(errors), np.array(trusted)
    largest = np.where(trusted, np.abs(errors), -np.inf).max(axis=1)
    return {
        "process": process,
        "eta": eta,
        "width": width,
        "grid": grid_name,
        "error": errors,
        "trusted": trusted,
        "largest_trusted_error": np.where(np.isfinite(largest), largest, np.nan),
        "trusted_share": trusted.mean(axis=1),
    }


def table(cases: list[dict], budgets) -> str:
    lines = [
        "# Largest weak error over eight test functions on the held-out mixtures, first order exponential step in data form",
        "",
        "| process | eta | component width | grid | " + " | ".join(f"N = {n}" for n in budgets) + " |",
        "|---|---|---|---|" + "---|" * len(budgets),
    ]
    for case in cases:
        cells = " | ".join(f"{v:.3g}" if np.isfinite(v) else "n/a" for v in case["largest_trusted_error"])
        lines.append(f"| {case['process']} | {case['eta']:g} | {case['width']:g} | {case['grid']} | {cells} |")
    lines += ["", "## Ratio to the grid uniform in lambda", "", "| process | eta | component width | grid | " + " | ".join(f"N = {n}" for n in budgets) + " |", "|---|---|---|---|" + "---|" * len(budgets)]
    reference = {(c["process"], c["eta"], c["width"]): np.array(c["largest_trusted_error"], dtype=float) for c in cases if c["grid"] == "L"}
    for case in cases:
        if case["grid"] == "L":
            continue
        ratio = np.array(case["largest_trusted_error"], dtype=float) / reference[(case["process"], case["eta"], case["width"])]
        cells = " | ".join(f"{v:.3g}" if np.isfinite(v) else "n/a" for v in ratio)
        lines.append(f"| {case['process']} | {case['eta']:g} | {case['width']:g} | {case['grid']} | {cells} |")
    return "\n".join(lines) + "\n"


def main(root: Path, quick: bool = False, workers: int = 6) -> int:
    budgets = QUICK_BUDGETS if quick else BUDGETS
    out = Path(root) / "results" / "grids"
    if quick:
        out = out / "quick"
    jobs = [(process, eta, width, grid_name, budgets) for process in setup.SCHEDULES for eta in ETAS for width in WIDTHS for grid_name in GRIDS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        cases = list(pool.map(run_case, jobs, chunksize=1))
    write_json(out / "grids_mixtures.json", {"budgets": list(budgets), "functions": list(weak1d.standard_test_functions()), "cases": cases}, digits=7, indent=None)
    (out / "tables").mkdir(parents=True, exist_ok=True)
    (out / "tables" / "mixtures.md").write_text(table(cases, budgets), encoding="utf-8", newline="\n")
    print(f"grids on mixtures: {len(cases)} cases written")
    return 0
