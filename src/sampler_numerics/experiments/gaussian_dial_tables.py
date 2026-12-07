"""Observed orders and tables from the result files of `gaussian_dial`.

The rules are fixed before the results are read.

- Observed order: least-squares slope over the last five doublings before
  the error reaches 100 times its floor (`orders.observed_order`).
- Worst case over the dial: the largest error over the widths at each budget.
  A method of classical order p keeps its order uniformly in the width when
  every local slope of the worst case in that range is at least p - 0.2.
- The Kullback-Leibler divergence is quadratic in the errors of the moments,
  so its slope is halved before it is compared with p.
- Rule for grids graded to zero with exponent r, when the noise scale
  behaves like t^beta at the data end: min(p, r beta) for the Wasserstein-2
  distance and min(p, 2 r beta) for the errors of the moments. An observed
  order within 0.15 of the rule counts as agreement.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from ..orders import observed_order
from ..reporting import read_json, write_json
from . import setup

# measure: (field of the result file, floor, power of the error in the measure)
MEASURES = {
    "mean": ("mean_error", 1e-13, 1),
    "variance": ("variance_error", 1e-13, 1),
    "second_moment": ("second_moment_error", 1e-13, 1),
    "w2": ("w2", 1e-13, 1),
    "kl": ("kl", 1e-26, 2),
}
TOLERANCE_KEEPS = 0.2
TOLERANCE_RULE = 0.15
POINT_MASS_TOLERANCE = 1e-12
COMPARATOR_MINIMUM = 1.8


def _order_record(budgets, errors, floor, power) -> dict:
    fit = observed_order(budgets, errors, floor)
    scale = 1.0 / power
    at_floor = bool(np.all(~(np.abs(np.asarray(errors, dtype=float)) > 100.0 * floor)))
    return {
        "order": fit.order * scale,
        "slope_min": fit.slope_min * scale,
        "slope_max": fit.slope_max * scale,
        "first_budget": fit.first_budget,
        "last_budget": fit.last_budget,
        "sign_change": fit.sign_change,
        "at_floor": at_floor,
    }


def analyse_case(case: dict, budgets, widths) -> dict:
    """Observed orders of one case for every measure, per width and in the worst case."""
    p = case["order"]
    out = {"grid": case["grid"], "method": case["method"], "classical_order": p, "end_time": case["end_time"]}
    for measure, (field, floor, power) in MEASURES.items():
        errors = np.array(case[field], dtype=float)  # budgets x widths
        fits = [_order_record(budgets, errors[:, j], floor, power) for j in range(errors.shape[1])]
        per_width = {
            "order": [f["order"] for f in fits],
            "slope_min": [f["slope_min"] for f in fits],
            "slope_max": [f["slope_max"] for f in fits],
            "status": ["exact" if f["at_floor"] else "sign change" if f["sign_change"] else "fit" for f in fits],
        }
        usable = np.all(np.isfinite(errors), axis=0)
        record = {"per_width": per_width, "widths_used": [w for w, ok in zip(widths, usable) if ok]}
        if np.any(usable):
            magnitude = np.abs(errors[:, usable])
            worst = magnitude.max(axis=1)
            fit = _order_record(budgets, worst, floor, power)
            used = np.array(widths)[usable]
            in_range = [i for i, n in enumerate(budgets) if fit["first_budget"] <= n <= fit["last_budget"]]
            fit["attained_at"] = [float(used[int(np.argmax(magnitude[i]))]) for i in in_range]
            if fit["at_floor"]:
                fit["verdict"] = "at floor"
            elif fit["sign_change"] or not np.isfinite(fit["order"]):
                fit["verdict"] = "no fit"
            elif fit["slope_min"] >= p - TOLERANCE_KEEPS:
                fit["verdict"] = "keeps"
            else:
                fit["verdict"] = "reduced"
            fit["worst_error"] = worst
            record["worst"] = fit
        out[measure] = record
    return out


def graded_rule(analysed: list[dict], beta: float) -> list[dict]:
    """Observed worst-case orders on the grids graded to zero next to the two rules."""
    rows = []
    for case in analysed:
        if case["grid"] not in setup.GRADING:
            continue
        r, p = setup.GRADING[case["grid"]], case["classical_order"]
        for measure in MEASURES:
            if measure == "kl" or "worst" not in case[measure]:
                continue
            rule = min(p, r * beta) if measure == "w2" else min(p, 2 * r * beta)
            worst = case[measure]["worst"]
            observed = worst["order"]
            rows.append(
                {
                    "grid": case["grid"],
                    "method": case["method"],
                    "measure": measure,
                    "rule": rule,
                    "observed": observed,
                    "verdict": worst["verdict"],
                    "agrees": bool(np.isfinite(observed) and abs(observed - rule) <= TOLERANCE_RULE),
                }
            )
    return rows


def stopping_constants(analysed: list[dict], cases: list[dict], budgets) -> list[dict]:
    """Constant C in worst-case error ~ C N^(-p) for each stopping time, and C / Lambda^p."""
    rows = []
    for case, raw in zip(analysed, cases):
        p = case["classical_order"]
        for measure in ("w2", "variance", "kl"):
            worst = case[measure].get("worst")
            if worst is None:
                continue
            power = MEASURES[measure][2]
            last = worst["last_budget"]
            row = {
                "grid": case["grid"],
                "method": case["method"],
                "measure": measure,
                "end_time": case["end_time"],
                "lambda_range": raw["lambda_range"],
                "order": worst["order"],
                "verdict": worst["verdict"],
            }
            if np.isfinite(last):
                i = list(budgets).index(int(last))
                error = worst["worst_error"][i] ** (1.0 / power)
                row["constant"] = error * last**p
                row["constant_over_range"] = row["constant"] / raw["lambda_range"] ** p
            rows.append(row)
    return rows


def equal_budget(dial: dict, stopping: dict, budgets) -> list[dict]:
    """Worst-case distance to the target law at time zero: graded grids against lambda-uniform grids."""
    rows = []
    chosen = [n for n in (16, 64, 256, 1024, 4096) if n in budgets]
    index = [list(budgets).index(n) for n in chosen]

    def summary(case, label):
        w2 = np.array(case["w2_to_target"], dtype=float)[index].max(axis=1)
        m2 = np.abs(np.array(case["second_moment_error_to_target"], dtype=float))[index].max(axis=1)
        return {"grid": label, "method": case["method"], "budgets": chosen, "w2_to_target": w2, "second_moment_to_target": m2}

    for case in dial["cases"]:
        if case["grid"] in setup.GRADING:
            rows.append(summary(case, case["grid"]))
    for case in stopping["cases"]:
        if case["grid"] == "L":
            rows.append(summary(case, f"L, end {case['end_time']:g}"))
    return rows


def point_mass(dial: dict) -> list[dict]:
    """Largest errors of the mean and the variance at width zero, over all budgets."""
    j = dial["widths"].index(0.0)
    rows = []
    for case in dial["cases"]:
        mean = float(np.max(np.abs(np.array(case["mean_error"], dtype=float)[:, j])))
        variance = float(np.max(np.abs(np.array(case["variance_error"], dtype=float)[:, j])))
        rows.append(
            {
                "grid": case["grid"],
                "method": case["method"],
                "mean_error": mean,
                "variance_error": variance,
                "exact": bool(max(mean, variance) < POINT_MASS_TOLERANCE),
            }
        )
    return rows


def comparator_condition(per_process: dict) -> dict:
    """Slope condition for the Heun-type scheme with the noise coefficient at the midpoint."""
    rows, holds = [], True
    for process, analysed in per_process.items():
        widths = setup.DIAL
        for case in analysed:
            if case["method"] != "heun-midpoint-noise" or case["grid"] not in ("Us", "L"):
                continue
            for width in (1.0, 0.3):
                j = widths.index(width)
                for measure in ("variance", "w2"):
                    order = case[measure]["per_width"]["order"][j]
                    ok = bool(np.isfinite(order) and order >= COMPARATOR_MINIMUM)
                    holds = holds and ok
                    rows.append({"process": process, "grid": case["grid"], "width": width, "measure": measure, "order": order, "ok": ok})
    return {"holds": bool(holds and rows), "rows": rows}


def _format(value, digits=2) -> str:
    if value is None or (isinstance(value, float) and not np.isfinite(value)):
        return "n/a"
    return f"{value:.{digits}f}"


def _worst_cell(record: dict) -> str:
    worst = record.get("worst")
    if worst is None:
        return "n/a"
    if worst["verdict"] == "at floor":
        return "exact"
    if worst["verdict"] == "no fit":
        return "sign change"
    where = worst["attained_at"][-1] if worst["attained_at"] else float("nan")
    return f"{_format(worst['order'])} [{_format(worst['slope_min'])}, {_format(worst['slope_max'])}] {worst['verdict']} (s = {where:g})"


def worst_case_table(analysed: list[dict], title: str) -> str:
    lines = [
        f"# {title}",
        "",
        "Each cell gives the observed order of the worst error over the dial, the smallest and largest local slope, and the verdict. The last entry is the width that attains the worst error at the last budget of the range.",
        "",
        "| grid | method | p | Wasserstein-2 | variance | mean | second moment | Kullback-Leibler (half slope) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for case in analysed:
        cells = [_worst_cell(case[m]) for m in ("w2", "variance", "mean", "second_moment", "kl")]
        lines.append(f"| {case['grid']} | {case['method']} | {case['classical_order']} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def per_width_table(analysed: list[dict], widths, measure: str, title: str) -> str:
    lines = [f"# {title}", "", "| grid | method | p | " + " | ".join(f"s = {w:g}" for w in widths) + " |", "|---|---|---|" + "---|" * len(widths)]
    for case in analysed:
        cells = []
        per_width = case[measure]["per_width"]
        for order, status in zip(per_width["order"], per_width["status"]):
            cells.append(_format(order) if status == "fit" else status)
        lines.append(f"| {case['grid']} | {case['method']} | {case['classical_order']} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main(root: Path, quick: bool = False) -> int:
    base = Path(root) / "results" / "order"
    if quick:
        base = base / "quick"
    tables = base / "tables"
    summary, per_process_eta1 = {}, {}
    for process in setup.SCHEDULES:
        for eta in setup.ETAS:
            tag = f"{process}_eta{eta:g}"
            dial = read_json(base / f"dial_{tag}.json")
            stopping = read_json(base / f"stopping_{tag}.json")
            budgets, widths = dial["budgets"], dial["widths"]
            analysed = [analyse_case(case, budgets, widths) for case in dial["cases"]]
            analysed_stopping = [analyse_case(case, budgets, widths) for case in stopping["cases"]]
            rule_rows = graded_rule(analysed, dial["noise_exponent"])
            summary[tag] = {
                "dial": analysed,
                "stopping": analysed_stopping,
                "graded_rule": rule_rows,
                "graded_rule_agreement": {
                    measure: {
                        "agree": sum(1 for r in rule_rows if r["measure"] == measure and r["agrees"]),
                        "cases": sum(1 for r in rule_rows if r["measure"] == measure),
                    }
                    for measure in ("w2", "variance", "mean", "second_moment")
                },
                "stopping_constants": stopping_constants(analysed_stopping, stopping["cases"], budgets),
                "equal_budget": equal_budget(dial, stopping, budgets),
                "point_mass": point_mass(dial),
            }
            if eta == 1.0:
                per_process_eta1[process] = analysed
            _write_text(tables / f"worst_case_{tag}.md", worst_case_table(analysed, f"Worst case over the dial, {process}, eta = {eta:g}"))
            for measure in ("w2", "variance", "kl"):
                _write_text(
                    tables / f"per_width_{measure}_{tag}.md",
                    per_width_table(analysed, widths, measure, f"Observed order for each width, {measure}, {process}, eta = {eta:g}"),
                )
    summary["comparator_condition"] = comparator_condition(per_process_eta1)
    write_json(base / "gaussian_orders.json", summary, digits=6, indent=None)
    print(f"gaussian dial tables written under {tables.relative_to(root).as_posix()}")
    return 0
