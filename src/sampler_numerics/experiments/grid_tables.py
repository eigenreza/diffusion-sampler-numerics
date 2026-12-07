"""Tables from the result files of the module `grid_optimisation`.

Rules, fixed before the results are read.

- The error of a grid is the Kullback-Leibler divergence for the objective
  'kl' and the Wasserstein-2 distance (the square root of the objective) for
  the objective 'w2'.
- The closed-form grid is optimal to leading order if the ratio of its error
  to the error of the numerically optimized grid tends to one as the budget
  grows. The table gives the ratio at each budget.
- A grid gains over another grid if the ratio of the errors at equal numbers
  of score evaluations is below 0.8 on every held-out target.
- Equidistribution is supported if the variation of the local contributions
  over the steps, at the numerical optimum, falls as the budget grows.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from ..reporting import read_json, write_json
from . import setup

HEURISTICS = ["Us", "L", "K"]
GAIN_THRESHOLD = 0.8


def _error(case: dict, name: str) -> np.ndarray:
    values = np.array(case["errors"][name], dtype=float)
    return values if case["objective"] == "kl" else np.sqrt(values)


def _label(case: dict) -> str:
    return f"{case['process']} | {case['method']} | {case['eta']:g} | {case['objective']}"


def _cells(values, digits=3) -> str:
    return " | ".join("n/a" if not np.isfinite(v) else f"{v:.{digits}g}" for v in values)


def law_against_optimum(cases: list[dict]) -> tuple[list[dict], str]:
    rows = []
    lines = [
        "# Error of the closed-form grid divided by the error of the numerically optimized grid",
        "",
        "| process | method | eta | objective | target | role | " + " | ".join(f"N = {n}" for n in cases[0]["budgets"][:4]) + " |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for case in cases:
        ratio = _error(case, "law") / _error(case, "optimised")
        ratio = ratio[np.isfinite(ratio)]
        rows.append({k: case[k] for k in ("process", "method", "eta", "objective", "target", "role")} | {"ratio": ratio})
        lines.append(f"| {_label(case)} | {case['target']} | {case['role']} | {_cells(ratio, 5)} |")
    return rows, "\n".join(lines) + "\n"


def gains(cases: list[dict]) -> tuple[list[dict], str]:
    """Ratio of the error of the closed-form grid to that of each usual schedule, on the held-out targets."""
    rows = []
    lines = [
        "# Error of the closed-form grid divided by the error of a usual schedule, held-out targets",
        "",
        "The last column says whether the ratio is below 0.8 at every budget from 8 to 1024.",
        "",
        "| process | method | eta | objective | against | target | " + " | ".join(f"N = {n}" for n in cases[0]["budgets"]) + " | below 0.8 |",
        "|---|---|---|---|---|---|" + "---|" * len(cases[0]["budgets"]) + "---|",
    ]
    groups: dict = {}
    for case in cases:
        if case["role"] != "held-out":
            continue
        for other in HEURISTICS:
            ratio = _error(case, "law") / _error(case, other)
            below = bool(np.all(ratio < GAIN_THRESHOLD))
            rows.append({k: case[k] for k in ("process", "method", "eta", "objective", "target")} | {"against": other, "ratio": ratio, "below": below})
            lines.append(f"| {_label(case)} | {other} | {case['target']} | {_cells(ratio)} | {'yes' if below else 'no'} |")
            groups.setdefault((case["process"], case["method"], case["eta"], case["objective"], other), []).append(ratio)
    lines += ["", "## Verdict by budget: the ratio is below 0.8 on every held-out target", "", "| process | method | eta | objective | against | " + " | ".join(f"N = {n}" for n in cases[0]["budgets"]) + " | largest ratio |", "|---|---|---|---|---|" + "---|" * len(cases[0]["budgets"]) + "---|"]
    verdicts = []
    for (process, method, eta, objective, other), ratios in groups.items():
        worst = np.max(np.array(ratios), axis=0)
        verdicts.append({"process": process, "method": method, "eta": eta, "objective": objective, "against": other, "largest_ratio": worst, "gains": [bool(v < GAIN_THRESHOLD) for v in worst]})
        lines.append(f"| {process} | {method} | {eta:g} | {objective} | {other} | " + " | ".join("gain" if v < GAIN_THRESHOLD else "no gain" for v in worst) + f" | {worst.max():.3g} |")
    return rows + [{"verdicts": verdicts}], "\n".join(lines) + "\n"


def evaluations_saved(cases: list[dict], at_budget: int = 64) -> tuple[list[dict], str]:
    """Evaluations a usual schedule needs to reach the error of the closed-form grid at a given budget."""
    rows = []
    lines = [
        f"# Evaluations that a usual schedule needs for the error of the closed-form grid at N = {at_budget}, divided by {at_budget}",
        "",
        "Found by interpolation in the log-log plot. An entry '> 16' means that the schedule does not reach that error with 1024 evaluations.",
        "",
        "| process | method | eta | objective | target | Us | L | K |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for case in cases:
        if case["role"] != "held-out":
            continue
        budgets = np.array(case["budgets"], dtype=float)
        level = _error(case, "law")[list(case["budgets"]).index(at_budget)]
        cells, record = [], {}
        for other in HEURISTICS:
            error = _error(case, other)
            if not np.all(np.diff(error) < 0) or error[-1] > level:
                cells.append(f"> {budgets[-1] / at_budget:g}" if error[-1] > level else "n/a")
                record[other] = float("nan")
                continue
            needed = float(np.exp(np.interp(-np.log(level), -np.log(error), np.log(budgets))))
            record[other] = needed / at_budget
            cells.append(f"{needed / at_budget:.2f}")
        rows.append({k: case[k] for k in ("process", "method", "eta", "objective", "target")} | record)
        lines.append(f"| {_label(case)} | {case['target']} | " + " | ".join(cells) + " |")
    return rows, "\n".join(lines) + "\n"


def other_grids(cases: list[dict]) -> tuple[list[dict], str]:
    """Errors of the tangent family, of the one-scale law and of the fitted grids, relative to the optimized grid."""
    rows = []
    lines = [
        "# Error of other grids divided by the error of the numerically optimized grid",
        "",
        "| process | method | eta | objective | target | grid | " + " | ".join(f"N = {n}" for n in cases[0]["budgets"][:4]) + " |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for case in cases:
        best = _error(case, "optimised")
        for name in case["errors"]:
            if name in ("optimised", "law"):
                continue
            ratio = (_error(case, name) / best)[: len(best)]
            ratio = ratio[np.isfinite(best)]
            if not np.any(np.isfinite(ratio)):
                continue
            rows.append({k: case[k] for k in ("process", "method", "eta", "objective", "target")} | {"grid": name, "ratio": ratio})
            lines.append(f"| {_label(case)} | {case['target']} | {name} | {_cells(ratio, 4)} |")
    return rows, "\n".join(lines) + "\n"


def optimality(cases: list[dict]) -> tuple[list[dict], str]:
    rows = []
    lines = [
        "# Optimality conditions at the numerical optimum",
        "",
        "Spread of starts: largest relative difference between the values that the quasi-Newton method reaches from the three starts. Gradient spread: largest difference of the step derivatives, times the mean step, over the objective. Variation: standard deviation of the local contributions over their mean.",
        "",
        "| process | method | eta | objective | target | N | spread of starts | projected gradient met its test | gradient spread | variation at the optimum | variation on the closed-form grid | steps at the lower bound |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for case in cases:
        variation = []
        # The budgets are keys of a JSON object, so they are text; sort them as numbers.
        for budget, found in sorted(case["optimised"].items(), key=lambda item: int(item[0])):
            converged = found["projected_gradient_converged"]
            met = ", ".join(name for name, ok in converged.items() if ok) or "none"
            variation.append(found["local_variation"])
            lines.append(
                f"| {_label(case)} | {case['target']} | {budget} | {found['relative_spread_of_starts']:.1e} | {met} | {found['gradient_spread']:.1e} | "
                f"{found['local_variation']:.3g} | {found['local_variation_law']:.3g} | {found['steps_at_lower_bound']} |"
            )
        rows.append(
            {k: case[k] for k in ("process", "method", "eta", "objective", "target")}
            | {
                "local_variation": variation,
                "variation_falls": bool(len(variation) > 1 and np.all(np.diff(variation) < 0)),
                "budgets": sorted(int(budget) for budget in case["optimised"]),
                "largest_spread_of_starts": max((f["relative_spread_of_starts"] for f in case["optimised"].values()), default=float("nan")),
                "largest_gradient_spread": max((f["gradient_spread"] for f in case["optimised"].values()), default=float("nan")),
            }
        )
    return rows, "\n".join(lines) + "\n"


def time_variable(payload: dict) -> tuple[list[dict], str]:
    rows = []
    lines = [
        "# Projected gradient from the grid uniform in t, in the time t and in lambda",
        "",
        "| process | eta | target | steps | value in t | iterations in t | met its test in t | value in lambda | iterations in lambda | met its test in lambda |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for case in payload["cases"]:
        t, lam = case["time"], case["lambda"]
        rows.append({k: case[k] for k in ("process", "eta", "target", "steps")} | {"time": {k: t[k] for k in ("value", "iterations", "converged")}, "lambda": {k: lam[k] for k in ("value", "iterations", "converged")}})
        lines.append(
            f"| {case['process']} | {case['eta']:g} | {case['target']} | {case['steps']} | {t['value']:.4g} | {t['iterations']} | {t['converged']} | {lam['value']:.4g} | {lam['iterations']} | {lam['converged']} |"
        )
    return rows, "\n".join(lines) + "\n"


def main(root: Path, quick: bool = False) -> int:
    base = Path(root) / "results" / "grids"
    if quick:
        base = base / "quick"
    cases = []
    for process in setup.SCHEDULES:
        cases += read_json(base / f"grids_{process}.json")["cases"]
    summary = {}
    tables = base / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    for name, function, argument in (
        ("law_against_optimum", law_against_optimum, cases),
        ("gains", gains, cases),
        ("evaluations_saved", evaluations_saved, cases),
        ("other_grids", other_grids, cases),
        ("optimality", optimality, cases),
        ("time_variable", time_variable, read_json(base / "time_variable.json")),
    ):
        if name == "evaluations_saved" and 64 not in cases[0]["budgets"]:
            continue
        rows, text = function(argument)
        summary[name] = rows
        (tables / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")
    write_json(base / "grid_summary.json", summary, digits=6, indent=None)
    print(f"grid tables written under {tables.relative_to(root).as_posix()}")
    return 0
