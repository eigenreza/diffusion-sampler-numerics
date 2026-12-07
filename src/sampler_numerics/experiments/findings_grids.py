"""Tables and quoted numbers of the study of time grids.

Every entry is computed from a result file under `results/grids/`. The output
is `results/findings/grids.json`, which holds each quoted number as formatted
text together with its source, and Markdown tables under
`results/findings/tables/`. The paper on time grids takes its numbers from
these files and from nowhere else.

The rules are those of `grid_tables`. The error of a grid is the
Kullback-Leibler divergence, or the Wasserstein-2 distance as the square root
of the stored squared distance. A grid gains over another grid when the
largest ratio of the two errors at equal numbers of score evaluations is
below 0.8. A number or a table whose result file, target or budget is missing
is left out, so that the small test configuration gives a shorter list.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from .. import weak1d
from ..reporting import read_json, write_json
from . import grid_scale, grid_tables, setup
from .findings import MEASURE_LABEL, PROCESS_LABEL, Collected, fixed, markdown_table, power, sig

FIRST_ORDER = "exp-euler-data"
SECOND_ORDER = "exp-midpoint-data"
METHOD_LABEL = {FIRST_ORDER: "exponential Euler", SECOND_ORDER: "exponential midpoint"}

# Parts of the names of the quoted numbers. A name has letters only.
MEASURE_WORD = {"kl": "Kl", "w2": "Wtwo"}
ETA_WORD = {0.0: "Zero", 0.5: "Half", 1.0: "One"}
BUDGET_WORD = {8: "Eight", 16: "Sixteen", 32: "ThirtyTwo", 64: "SixtyFour"}
FACTOR_WORD = {0.1: "Tenth", 0.25: "Quarter", 0.5: "Half", 2.0: "Double", 4.0: "Fourfold", 10.0: "Tenfold"}

# An optimized error below this level is rounding error.
ROUNDING_LEVEL = 1e-20
# The starts of the optimizer agree when their values differ by at most this relative amount.
START_TOLERANCE = 1e-6
# Budget of the closed-form grid at which the evaluations of the usual schedules are compared.
SAVED_AT = 64
# The two scalings of the error estimate of the step-size control, with the names of their tables.
SCALINGS = (("spread", "adaptive", "scaled by the spread"), ("absolute", "adaptive_absolute", "taken as an absolute error"))

GRID_FILES = "results/grids/grids_*.json"
MIXTURE_FILE = "results/grids/grids_mixtures.json"
TIME_FILE = "results/grids/time_variable.json"
ADAPTIVE_FILE = "results/grids/adaptive.json"
SCALE_FILE = "results/grids/scale_factor.json"
EXACT_FILE = "results/grids/exact_optimum.json"

FIRST_ORDER_NOTE = "First order exponential step in data form. "
SCHEDULE_NOTE = "Us is the grid uniform in time, L the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7."


class Source:
    """The result files of the study that exist, read once."""

    def __init__(self, root: Path, quick: bool = False):
        folder = Path(root) / "results" / "grids" / ("quick" if quick else "")
        self.cases: list[dict] = []
        for process in setup.SCHEDULES:
            payload = self._read(folder / f"grids_{process}.json")
            if payload is not None:
                self.cases += payload["cases"]
        self.mixtures = self._read(folder / "grids_mixtures.json")
        self.time = self._read(folder / "time_variable.json")
        self.adaptive = self._read(folder / "adaptive.json")
        self.scale = self._read(folder / "scale_factor.json")
        self.exact = self._read(folder / "exact_optimum.json")

    @staticmethod
    def _read(path: Path):
        return read_json(path) if path.exists() else None


def error(case: dict, name: str) -> np.ndarray:
    """Error of a grid at each budget: the divergence, or the Wasserstein-2 distance."""
    values = np.array(case["errors"][name], dtype=float)
    return values if case["objective"] == "kl" else np.sqrt(values)


def select(cases: list[dict], **conditions) -> list[dict]:
    return [case for case in cases if all(case[key] == value for key, value in conditions.items())]


def optimised_budgets(cases: list[dict]) -> list[int]:
    """Budgets at which every case has a numerically optimized grid."""
    if not cases:
        return []
    return sorted(set.intersection(*({int(budget) for budget in case["optimised"]} for case in cases)))


def to_optimum(case: dict, name: str, budgets: list[int]) -> np.ndarray:
    """Error of a grid over the error of the numerically optimized grid, at the given budgets."""
    index = [case["budgets"].index(budget) for budget in budgets]
    values, best = error(case, name), error(case, "optimised")
    return values[index] / best[index]


def ratio_text(value) -> str:
    """A ratio as text: two decimals at ordinary size, three leading digits when very small or very large."""
    if value is not None and np.isfinite(value) and 0.01 <= abs(value) < 100.0:
        return fixed(value)
    return sig(value)


def span(values) -> str:
    return f"{ratio_text(float(np.min(values)))} to {ratio_text(float(np.max(values)))}"


def law_tables(source: Source, numbers: Collected) -> dict:
    """The closed-form grid against the numerically optimized grid, first order step."""
    cases = select(source.cases, method=FIRST_ORDER)
    budgets = optimised_budgets(cases)
    if not budgets:
        return {}
    header = ["eta"] + [f"N = {n}" for n in budgets]
    variants = (
        ("law_against_optimum", "kl", "Max", np.max, "largest", "Kullback-Leibler divergence"),
        ("law_against_optimum_median", "kl", "Median", np.median, "median", "Kullback-Leibler divergence"),
        ("law_against_optimum_w2", "w2", "Max", np.max, "largest", "Wasserstein-2 distance"),
    )
    tables = {}
    for name, objective, word, statistic, label, measure in variants:
        rows = []
        for eta in sorted({case["eta"] for case in cases}):
            chosen = select(cases, eta=eta, objective=objective)
            if not chosen:
                continue
            values = statistic(np.array([to_optimum(case, "law", budgets) for case in chosen]), axis=0)
            # For eta = 0 the ratio leaves one only in the third or fourth decimal.
            digits = 4 if eta == 0.0 else 3
            rows.append([f"{eta:g}"] + [fixed(value, digits) for value in values])
            for budget, value in zip(budgets, values):
                numbers.add(
                    f"Law{MEASURE_WORD[objective]}Eta{ETA_WORD[eta]}{word}{BUDGET_WORD[budget]}",
                    fixed(value, digits),
                    GRID_FILES,
                    f"{label} ratio over processes and targets of the {measure} on the closed-form grid to that on the optimized grid, first order step, eta = {eta:g}, N = {budget}",
                )
        tables[name] = markdown_table(
            f"{label.capitalize()} ratio of the {measure} on the closed-form grid to that on the numerically optimized grid",
            FIRST_ORDER_NOTE
            + f"Each entry is the {label} ratio over the forward processes and the Gaussian targets, with N score evaluations. "
            "The numerical optimum is taken for the same measure.",
            header,
            rows,
        )
    one_scale = [case for case in select(cases, eta=0.0, objective="kl") if len(case["variances"]) == 1]
    if one_scale:
        largest = max(float(np.max(to_optimum(case, "law", budgets))) for case in one_scale)
        numbers.add(
            "LawKlEtaZeroOneScaleMax",
            fixed(largest, 4),
            GRID_FILES,
            "largest ratio of the Kullback-Leibler divergence on the closed-form grid to the optimum over the targets with one scale, the processes and the budgets, first order step, eta = 0",
        )
    return tables


def gain_tables(source: Source, numbers: Collected) -> dict:
    """The closed-form grid against the usual schedules on the held-out Gaussian targets."""
    held_out = select(source.cases, role="held-out")
    if not held_out:
        return {}
    budgets = held_out[0]["budgets"]
    schedules = grid_tables.HEURISTICS
    threshold = grid_tables.GAIN_THRESHOLD
    # One verdict for each process, method, eta, measure and schedule, with the largest ratio over the targets at each budget.
    verdicts = grid_tables.gains(source.cases)[0][-1]["verdicts"]
    largest = {(v["process"], v["method"], v["eta"], v["objective"], v["against"]): float(np.max(v["largest_ratio"])) for v in verdicts}
    tables = {}
    for method, name in ((FIRST_ORDER, "gains_first_order"), (SECOND_ORDER, "gains_second_order")):
        rows = []
        for process, _, eta, objective in dict.fromkeys(key[:4] for key in largest if key[1] == method):
            values = [largest[(process, method, eta, objective, other)] for other in schedules]
            lost = [other for other, value in zip(schedules, values) if not value < threshold]
            verdict = "gain" if not lost else "no gain against " + " and ".join(lost)
            rows.append([PROCESS_LABEL[process], f"{eta:g}", MEASURE_LABEL[objective]] + [fixed(value) for value in values] + [verdict])
        if rows:
            tables[name] = markdown_table(
                f"Largest ratio of the error of the closed-form grid to the error of a usual schedule, {METHOD_LABEL[method]} step in data form",
                f"Each ratio is the largest over the held-out Gaussian targets and the budgets from {budgets[0]} to {budgets[-1]} score evaluations. "
                "The error is the Kullback-Leibler divergence or the Wasserstein-2 distance. "
                f"{SCHEDULE_NOTE} "
                f"The verdict is gain when the largest ratio is below {threshold:g} for all three schedules.",
                ["process", "eta", "measure"] + [f"largest ratio to {other}" for other in schedules] + ["verdict"],
                rows,
            )
    what = "comparisons of the closed-form grid with a usual schedule (process, method, eta, measure, schedule)"
    numbers.add("GainComparisons", str(len(largest)), GRID_FILES, what)
    numbers.add("GainHolds", str(sum(1 for value in largest.values() if value < threshold)), GRID_FILES, f"of these, with the largest ratio below {threshold:g}")
    worst = max(verdicts, key=lambda v: float(np.max(v["largest_ratio"])))
    numbers.add("GainLargestRatio", fixed(float(np.max(worst["largest_ratio"]))), GRID_FILES, "largest ratio among all comparisons")
    numbers.add("GainLargestRatioBudget", str(budgets[int(np.argmax(worst["largest_ratio"]))]), GRID_FILES, "budget at which the largest ratio among all comparisons occurs")
    for objective in MEASURE_WORD:
        values = [value for key, value in largest.items() if key[1] == FIRST_ORDER and key[3] == objective and key[4] == "L"]
        if values:
            what = f"largest ratio to L over targets and budgets, first order step, {MEASURE_LABEL[objective]}, over processes and eta"
            numbers.add(f"GainFirst{MEASURE_WORD[objective]}ToLMin", fixed(min(values)), GRID_FILES, f"smallest {what}")
            numbers.add(f"GainFirst{MEASURE_WORD[objective]}ToLMax", fixed(max(values)), GRID_FILES, f"largest {what}")
    return tables


def evaluations_table(source: Source, numbers: Collected) -> dict:
    """Evaluations that a usual schedule needs for the error of the closed-form grid, first order step.

    `grid_tables` gives no factor when the schedule does not reach that error
    at the largest budget. Such a target is counted as not reached.
    """
    if not select(source.cases, role="held-out", method=FIRST_ORDER) or any(SAVED_AT not in case["budgets"] for case in source.cases):
        return {}
    last = source.cases[0]["budgets"][-1]
    records = [record for record in grid_tables.evaluations_saved(source.cases, SAVED_AT)[0] if record["method"] == FIRST_ORDER]
    schedules = ["L", "K", "Us"]

    def cell(values: list[float]) -> str:
        reached = [value for value in values if np.isfinite(value)]
        if not reached:
            return "not reached"
        text = fixed(min(reached)) if len(reached) == 1 else f"{fixed(min(reached))} to {fixed(max(reached))}"
        missed = len(values) - len(reached)
        return text if missed == 0 else f"{text} (not reached on {missed} of {len(values)})"

    rows = []
    for process, eta, objective in dict.fromkeys((r["process"], r["eta"], r["objective"]) for r in records):
        chosen = select(records, process=process, eta=eta, objective=objective)
        rows.append([PROCESS_LABEL[process], f"{eta:g}", MEASURE_LABEL[objective]] + [cell([r[other] for r in chosen]) for other in schedules])
    numbers.add("SavedCases", str(len(records)), GRID_FILES, "held-out cases of the first order step (process, eta, measure, target)")
    for other in schedules:
        values = [record[other] for record in records]
        reached = [value for value in values if np.isfinite(value)]
        what = f"evaluations that the grid {other} needs for the error of the closed-form grid at {SAVED_AT} evaluations, divided by {SAVED_AT}"
        if reached and other != "Us":
            numbers.add(f"Saved{other}Min", fixed(min(reached)), GRID_FILES, f"smallest over the held-out cases: {what}")
            numbers.add(f"Saved{other}Max", fixed(max(reached)), GRID_FILES, f"largest over the held-out cases where it is reached: {what}")
        numbers.add(f"Saved{other}NotReached", str(len(values) - len(reached)), GRID_FILES, f"held-out cases in which the grid {other} does not reach that error with {last} evaluations")
    # On a target with one scale the grid is the closed form, and on the others it comes from the fixed-point equation.
    one_scale = {case["target"] for case in source.cases if len(case["variances"]) == 1}
    for word, label, chosen in (
        ("OneScale", "with one scale", [r for r in records if r["target"] in one_scale]),
        ("Several", "with several scales", [r for r in records if r["target"] not in one_scale]),
    ):
        reached = [r["L"] for r in chosen if np.isfinite(r["L"])]
        if reached:
            what = f"over the held-out cases {label}: evaluations that the grid L needs for the error of the closed-form grid at {SAVED_AT} evaluations, divided by {SAVED_AT}"
            numbers.add(f"SavedL{word}Min", fixed(min(reached)), GRID_FILES, f"smallest {what}")
            numbers.add(f"SavedL{word}Max", fixed(max(reached)), GRID_FILES, f"largest {what}")
            numbers.add(f"SavedL{word}Cases", str(len(chosen)), GRID_FILES, f"held-out cases {label} of the first order step (process, eta, measure, target)")
    table = markdown_table(
        f"Evaluations that a usual schedule needs for the error of the closed-form grid at {SAVED_AT} evaluations, divided by {SAVED_AT}",
        FIRST_ORDER_NOTE
        + "Each entry is the range over the held-out Gaussian targets, found by interpolation in the log-log plot. "
        f"The entry not reached means that the schedule does not reach that error with {last} evaluations on any target. "
        "A count in brackets gives the targets on which it is not reached. "
        + SCHEDULE_NOTE,
        ["process", "eta", "measure"] + [f"grid {other}" for other in schedules],
        rows,
    )
    return {"evaluations_saved": table}


def scale_tables(source: Source, numbers: Collected) -> dict:
    """Grids optimized for one scale on other targets, and grid families on targets with several scales."""
    cases = select(source.cases, method=FIRST_ORDER, objective="kl")
    budgets = optimised_budgets(cases)
    if not budgets:
        return {}
    ends = sorted({budgets[0], budgets[-1]})
    etas = sorted({case["eta"] for case in cases})
    tables = {}

    # The grid optimized for the first target is used unchanged on the second.
    moves = (("G(0.3)", "G(0.005)", "ScaleWideOnNarrow"), ("G(0.03)", "two-scale", "ScaleNarrowOnTwoScale"))
    moves = [move for move in moves if any(f"fitted-on-{move[0]}" in case["errors"] for case in select(cases, target=move[1]))]
    for fitted, target, name in moves:
        for eta in etas:
            chosen = select(cases, target=target, eta=eta)
            if chosen:
                largest = max(float(np.max(to_optimum(case, f"fitted-on-{fitted}", budgets))) for case in chosen)
                what = f"largest ratio over processes and budgets of the Kullback-Leibler divergence on the grid optimized for {fitted} to the optimum, target {target}, eta = {eta:g}"
                numbers.add(f"{name}Eta{ETA_WORD[eta]}", sig(largest), GRID_FILES, what)
    rows = []
    for process in setup.SCHEDULES:
        for eta in etas:
            cells = []
            for fitted, target, _ in moves:
                found = select(cases, process=process, eta=eta, target=target)
                cells += [sig(float(value)) for value in to_optimum(found[0], f"fitted-on-{fitted}", ends)] if found else ["-"] * len(ends)
            if any(text != "-" for text in cells):
                rows.append([PROCESS_LABEL[process], f"{eta:g}"] + cells)
    if rows:
        tables["scale_dependence"] = markdown_table(
            "A grid optimized for one Gaussian target, used on another target",
            FIRST_ORDER_NOTE
            + "Each entry is the Kullback-Leibler divergence on the grid optimized for the first target, divided by that on the grid optimized for the target itself. "
            "G(s) is the Gaussian target with width s, and two-scale is a Gaussian target with two widths. "
            "N is the number of score evaluations.",
            ["process", "eta"] + [f"grid of {fitted} on {target}, N = {n}" for fitted, target, _ in moves for n in ends],
            rows,
        )

    families = (
        ("law", "grid from the fixed-point equation", "Law"),
        ("law-one-scale", "one-scale law with the scale from the traces", "OneScale"),
        ("tangent-traces", "tangent family with the scale from the traces", "TangentTraces"),
        ("tangent-best", "tangent family with the best scale", "TangentBest"),
        ("L", "grid L, uniform in lambda", "L"),
        ("K", "grid K, polynomial with exponent 7", "K"),
    )
    targets = (("spectrum", "Spectrum"), ("two-scale", "TwoScale"))
    rows = []
    for grid, label, word in families:
        cells = []
        for target, target_word in targets:
            chosen = [case for case in select(cases, target=target) if grid in case["errors"]]
            if not chosen:
                cells.append("-")
                continue
            ratios = np.concatenate([to_optimum(case, grid, budgets) for case in chosen])
            cells.append(span(ratios))
            what = f"ratio of the Kullback-Leibler divergence on the grid '{grid}' to the optimum over processes, eta and budgets, first order step, target {target}"
            numbers.add(f"Several{word}{target_word}Min", ratio_text(float(ratios.min())), GRID_FILES, f"smallest {what}")
            numbers.add(f"Several{word}{target_word}Max", ratio_text(float(ratios.max())), GRID_FILES, f"largest {what}")
        if any(text != "-" for text in cells):
            rows.append([label] + cells)
    if rows:
        tables["several_scales"] = markdown_table(
            "Grid families on Gaussian targets with several scales, against the numerical optimum",
            FIRST_ORDER_NOTE
            + "Each entry is the range of the ratio of the Kullback-Leibler divergence on the grid to that on the numerically optimized grid. "
            f"The range is taken over the forward processes, the values of eta and the budgets from {budgets[0]} to {budgets[-1]}. "
            "The target spectrum has ten variances spread over a range, and the target two-scale has two widths.",
            ["grid"] + [f"target {target}" for target, _ in targets],
            rows,
        )

    # The tangent family on targets with one scale, at the largest budget with an optimized grid.
    one_scale = [case for case in select(cases, eta=1.0) if len(case["variances"]) == 1]
    for grid, word in (("tangent-best", "TangentBest"), ("tangent-traces", "TangentTraces")):
        chosen = [case for case in one_scale if grid in case["errors"]]
        if chosen:
            ratios = np.concatenate([to_optimum(case, grid, budgets[-1:]) for case in chosen])
            what = f"ratio of the Kullback-Leibler divergence on the grid '{grid}' to the optimum over processes and targets with one scale, first order step, eta = 1, N = {budgets[-1]}"
            numbers.add(f"{word}OneScaleMin", fixed(float(ratios.min())), GRID_FILES, f"smallest {what}")
            numbers.add(f"{word}OneScaleMax", fixed(float(ratios.max())), GRID_FILES, f"largest {what}")
    return tables


def wrong_scale_table(source: Source, numbers: Collected) -> dict:
    """The closed-form grid built for a wrong width, against the right width and against grid L."""
    if source.scale is None or not source.scale["cases"]:
        return {}
    cases = source.scale["cases"]
    threshold = grid_tables.GAIN_THRESHOLD
    etas = sorted({case["eta"] for case in cases})
    budgets = cases[0]["budgets"]
    targets = list(dict.fromkeys(case["target"] for case in cases))

    def ratios(chosen, grid, reference):
        return np.concatenate([error(case, grid) / error(case, reference) for case in chosen])

    rows = []
    for factor in sorted([1.0] + list(source.scale["factors"])):
        grid = "law" if factor == 1.0 else grid_scale.grid_name(factor)
        in_kl = select(cases, objective="kl")
        loss = ratios(in_kl, grid, "law")
        to_usual = {objective: ratios(select(cases, objective=objective), grid, "L") for objective in MEASURE_WORD}
        by_eta = [float(np.max(ratios(select(in_kl, eta=eta), grid, "L"))) for eta in etas]
        below = int(np.sum(to_usual["kl"] < 1.0))
        gains = all(float(np.max(values)) < threshold for values in to_usual.values())
        rows.append(
            [f"{factor:g}", "1" if factor == 1.0 else span(loss)]
            + [ratio_text(value) for value in by_eta]
            + [f"{below} of {loss.size}", "gain" if gains else "no gain"]
        )
        if factor == 1.0:
            continue
        word = FACTOR_WORD[factor]
        over = "over the forward processes, the values of eta, the Gaussian targets with one scale and the budgets"
        what = f"Kullback-Leibler divergence on the closed-form grid built for {factor:g} times the width of the data, divided by that on the grid built for the right width, {over}"
        numbers.add(f"WrongScale{word}LossMin", ratio_text(float(loss.min())), SCALE_FILE, f"smallest {what}")
        numbers.add(f"WrongScale{word}LossMax", ratio_text(float(loss.max())), SCALE_FILE, f"largest {what}")
        for objective, values in to_usual.items():
            what = f"largest ratio of the {MEASURE_LABEL[objective]} on the closed-form grid built for {factor:g} times the width of the data to that on grid L, {over}"
            numbers.add(f"WrongScale{word}ToLMax{MEASURE_WORD[objective]}", ratio_text(float(np.max(values))), SCALE_FILE, what)
        numbers.add(f"WrongScale{word}BelowL", str(below), SCALE_FILE, f"cases in which the grid built for {factor:g} times the width has a smaller Kullback-Leibler divergence than grid L")
    numbers.add("WrongScaleCases", str(len(select(cases, objective="kl")) * len(budgets)), SCALE_FILE, "cases of the grid built for a wrong width (process, eta, target, budget)")
    numbers.add("WrongScaleTargets", str(len(targets)), SCALE_FILE, "Gaussian targets with one scale on which a grid built for a wrong width is used")
    table = markdown_table(
        "The closed-form grid built for a wrong width of the data",
        FIRST_ORDER_NOTE
        + "The grid is built for the width of the data times the factor in the first column and used on the data. "
        "The second column is the range of the Kullback-Leibler divergence on this grid, divided by that on the grid built for the right width. "
        "The next columns give the largest ratio of the divergence on this grid to that on the grid L, uniform in lambda. "
        f"Ranges and largest values are taken over the forward processes, {len(targets)} Gaussian targets with one scale and the budgets from {budgets[0]} to {budgets[-1]}. "
        "The count is the number of cases with a smaller divergence than on grid L. "
        f"The verdict is gain when the largest ratio to L is below {threshold:g} for the divergence and for the Wasserstein-2 distance.",
        ["factor", "ratio to the right width"] + [f"largest ratio to L, eta = {eta:g}" for eta in etas] + ["below L in", "verdict"],
        rows,
    )
    return {"wrong_scale": table}


def mixture_tables(source: Source, numbers: Collected) -> dict:
    """The closed-form grid with the scale from the covariance on the held-out mixtures."""
    if source.mixtures is None or not source.mixtures["cases"]:
        return {}
    budgets = source.mixtures["budgets"]
    cases = source.mixtures["cases"]
    errors = {(c["process"], c["eta"], c["width"], c["grid"]): np.array(c["largest_trusted_error"], dtype=float) for c in cases}
    processes = [process for process in setup.SCHEDULES if select(cases, process=process)]
    widths = list(dict.fromkeys(case["width"] for case in cases))
    etas = sorted({case["eta"] for case in cases})
    from_covariance, from_component = "law (mixture width)", "law (component width)"

    def ratios(grid: str, eta: float, other: str) -> np.ndarray:
        """Error on a closed-form grid over the error on a usual schedule: one row per process and width."""
        return np.array([errors[(p, eta, w, grid)] / errors[(p, eta, w, other)] for p in processes for w in widths])

    def largest(values: np.ndarray) -> float:
        return float(np.nanmax(values)) if np.any(np.isfinite(values)) else float("nan")

    threshold = grid_tables.GAIN_THRESHOLD
    rows = []
    for eta in etas:
        to = {other: largest(ratios(from_covariance, eta, other)) for other in ("L", "K", "Us")}
        rows.append([f"{eta:g}", ratio_text(to["L"]), "gain" if to["L"] < threshold else "no gain", ratio_text(to["K"]), ratio_text(to["Us"])])
        for other, value in to.items():
            what = f"largest ratio of the weak error on the closed-form grid with the scale from the covariance to that on the grid {other}, mixtures, eta = {eta:g}"
            numbers.add(f"MixtureEta{ETA_WORD[eta]}To{other}", ratio_text(value), MIXTURE_FILE, what)
    width_text = " and ".join(f"{width:g}" for width in widths)
    tables = {
        "mixtures": markdown_table(
            "The closed-form grid with the scale from the covariance on held-out mixtures, against usual schedules",
            FIRST_ORDER_NOTE
            + f"The targets are mixtures of two equal components with component widths {width_text}. "
            "The error is the largest trusted weak error over the test functions. "
            "Each entry is the largest ratio of that error on the closed-form grid to that on the schedule. "
            f"It is taken over the forward processes, the component widths and the budgets from {budgets[0]} to {budgets[-1]}. "
            f"The verdict is gain when the largest ratio to L is below {threshold:g}. "
            + SCHEDULE_NOTE,
            ["eta", "largest ratio to L", "verdict", "largest ratio to K", "largest ratio to Us"],
            rows,
        )
    }
    component = np.concatenate([ratios(from_component, eta, "L").ravel() for eta in etas])
    component = component[np.isfinite(component)]
    if component.size:
        what = "ratio of the weak error on the closed-form grid with the component width as scale to that on the grid L, mixtures, over processes, widths, eta and budgets"
        numbers.add("MixtureComponentToLMin", ratio_text(float(component.min())), MIXTURE_FILE, f"smallest {what}")
        numbers.add("MixtureComponentToLMax", ratio_text(float(component.max())), MIXTURE_FILE, f"largest {what}")
    rows = [
        [f"{eta:g}", f"{PROCESS_LABEL[p]}, {w:g}"] + [fixed(value) for value in errors[(p, eta, w, from_covariance)] / errors[(p, eta, w, "L")]]
        for eta in etas
        for p in processes
        for w in widths
    ]
    tables["mixtures_by_budget"] = markdown_table(
        "Ratio to the grid L by budget on the held-out mixtures",
        FIRST_ORDER_NOTE
        + "Each entry is the largest trusted weak error on the closed-form grid with the scale from the covariance, divided by that on the grid uniform in lambda. "
        "A row is a value of eta, a forward process and a component width. "
        "N is the number of score evaluations.",
        ["eta", "process and component width"] + [f"N = {n}" for n in budgets],
        rows,
    )
    numbers.add("MixtureRows", str(len(processes) * len(widths)), MIXTURE_FILE, "mixture cases for each eta (process, component width)")
    numbers.add("MixtureBudgetMin", str(min(budgets)), MIXTURE_FILE, "smallest number of score evaluations on the mixtures")
    numbers.add("MixtureBudgetMax", str(max(budgets)), MIXTURE_FILE, "largest number of score evaluations on the mixtures")
    for eta in etas:
        by_row = ratios(from_covariance, eta, "L")
        if not np.all(np.isfinite(by_row)):
            continue
        place = np.unravel_index(int(np.argmax(by_row)), by_row.shape)
        what = f"closed-form grid with the scale from the covariance against the grid L, mixtures, eta = {eta:g}"
        numbers.add(f"MixtureEta{ETA_WORD[eta]}ToLBudget", str(budgets[place[1]]), MIXTURE_FILE, f"budget at which the largest ratio occurs, {what}")
        numbers.add(f"MixtureEta{ETA_WORD[eta]}ToLFirst", ratio_text(float(by_row[:, 0].max())), MIXTURE_FILE, f"largest ratio at the smallest budget, {what}")
        rising = int(np.sum(by_row[:, -1] > by_row[:, 0]))
        numbers.add(f"MixtureEta{ETA_WORD[eta]}ToLRising", str(rising), MIXTURE_FILE, f"cases in which the ratio is larger at the largest budget than at the smallest, {what}")
    if 1.0 in etas:
        # Smallest budget from which the grid from the covariance stays behind L at the narrow width, on every process.
        narrow = np.array([errors[(p, 1.0, min(widths), from_covariance)] / errors[(p, 1.0, min(widths), "L")] for p in processes])
        behind = [budget for i, budget in enumerate(budgets) if np.all(narrow[:, i:] > 1.0)]
        if behind and len(behind) < len(budgets):
            what = f"smallest budget from which the ratio to L is above one at every larger budget, component width {min(widths):g}, eta = 1, both processes"
            numbers.add("MixtureEtaOneNarrowBehindFrom", str(behind[0]), MIXTURE_FILE, what)
    return tables


def order_two_table(source: Source, numbers: Collected) -> dict:
    """The first order closed-form grid used with the exponential midpoint rule and with Heun's method."""
    lines: list[tuple[str, str, dict]] = []
    midpoint = select(source.cases, method=SECOND_ORDER, objective="kl")
    budgets = optimised_budgets(midpoint)
    if budgets:
        ratios = np.array([to_optimum(case, "law", budgets) for case in midpoint])
        what = "ratio of the Kullback-Leibler divergence on the first order closed-form grid to the optimum, exponential midpoint rule, over processes, eta, targets and budgets"
        numbers.add("MidpointLawMin", fixed(float(ratios.min())), GRID_FILES, f"smallest {what}")
        numbers.add("MidpointLawMax", fixed(float(ratios.max())), GRID_FILES, f"largest {what}")
        if len(budgets) > 1:
            grows = int(np.sum(np.all(np.diff(ratios, axis=1) > 0.0, axis=1)))
            numbers.add("MidpointLawCases", str(len(ratios)), GRID_FILES, "cases of the exponential midpoint rule with the Kullback-Leibler divergence (process, eta, target)")
            numbers.add("MidpointLawGrows", str(grows), GRID_FILES, "of these, with a ratio to the optimum that grows from each budget to the next")
        for eta in sorted({case["eta"] for case in midpoint}):
            ratios = np.array([to_optimum(case, "law", budgets) for case in select(midpoint, eta=eta)])
            for label, statistic in (("smallest", np.min), ("median", np.median), ("largest", np.max)):
                cells = dict(zip(budgets, (fixed(value) for value in statistic(ratios, axis=0))))
                lines.append((f"exponential midpoint, eta = {eta:g}", f"{label} ratio to the optimum", cells))
    heun = source.adaptive["gaussian"] if source.adaptive is not None else []
    if heun:
        budgets = heun[0]["budgets"]
        to_l = np.array([error(case, "law") / error(case, "L") for case in heun])
        what = "ratio of the error on the first order closed-form grid to that on the grid L, Heun's method, eta = 0, over processes, targets, measures and budgets"
        numbers.add("HeunLawToLMin", ratio_text(float(to_l.min())), ADAPTIVE_FILE, f"smallest {what}")
        numbers.add("HeunLawToLMax", ratio_text(float(to_l.max())), ADAPTIVE_FILE, f"largest {what}")
        numbers.add("HeunLawToLCases", str(to_l.size), ADAPTIVE_FILE, "comparisons of the closed-form grid with the grid L for Heun's method (process, target, measure, budget)")
        numbers.add("HeunLawToLWorse", str(int(np.sum(to_l > 1.0))), ADAPTIVE_FILE, "of these, with a larger error on the closed-form grid")
        for process in setup.SCHEDULES:
            chosen = select(heun, process=process)
            if not chosen:
                continue
            label = PROCESS_LABEL[process]
            small = np.array([np.array(case["errors"]["optimised"], dtype=float) < ROUNDING_LEVEL for case in chosen])
            numbers.add(f"HeunGrids{label}", str(small.size), ADAPTIVE_FILE, f"optimized grids for Heun's method, {label} (target, measure, budget)")
            numbers.add(f"HeunRounding{label}", str(int(small.sum())), ADAPTIVE_FILE, f"of these, with an error below {power(ROUNDING_LEVEL)}, {label}")
            counts = {budget: f"{int(count)} of {len(chosen)}" for budget, count in zip(budgets, small.sum(axis=0))}
            lines.append((f"Heun, {label}", f"optimized grids with an error below {power(ROUNDING_LEVEL)}", counts))
            ratios = np.array([error(case, "law") / error(case, "L") for case in chosen])
            lines.append((f"Heun, {label}", "smallest ratio to L", dict(zip(budgets, (ratio_text(float(v)) for v in ratios.min(axis=0))))))
            lines.append((f"Heun, {label}", "largest ratio to L", dict(zip(budgets, (ratio_text(float(v)) for v in ratios.max(axis=0))))))
    if not lines:
        return {}
    budgets = sorted({budget for _, _, cells in lines for budget in cells})
    table = markdown_table(
        "The first order closed-form grid used with methods of order two",
        "For the exponential midpoint rule in data form the ratio is the Kullback-Leibler divergence on the closed-form grid over that on the numerically optimized grid. "
        "Its range is taken over the forward processes and the Gaussian targets. "
        "For Heun's method with eta = 0 the count is taken over the Gaussian targets and the two measures. "
        "The ratio to L is the error on the closed-form grid over the error on the grid uniform in lambda. "
        "N is the number of score evaluations.",
        ["method", "quantity"] + [f"N = {n}" for n in budgets],
        [[label, quantity] + [cells.get(budget, "-") for budget in budgets] for label, quantity, cells in lines],
    )
    return {"order_two": table}


def optimality_table(source: Source, numbers: Collected) -> dict:
    """Optimality conditions at the numerically optimized grids, by method and eta."""
    budgets = optimised_budgets(source.cases)
    if not budgets:
        return {}
    groups = list(dict.fromkeys((case["method"], case["eta"]) for case in source.cases))
    columns = [(f"{METHOD_LABEL[method]}, eta = {eta:g}", select(source.cases, method=method, eta=eta)) for method, eta in groups]
    columns.append(("all", source.cases))

    def grids(cases: list[dict]) -> list[dict]:
        return [found for case in cases for found in case["optimised"].values()]

    def variation(case: dict) -> list[float]:
        return [case["optimised"][budget]["local_variation"] for budget in sorted(case["optimised"], key=int)]

    def falls(cases: list[dict]) -> int:
        return sum(1 for case in cases if len(case["optimised"]) > 1 and np.all(np.diff(variation(case)) < 0.0))

    def median_variation(cases: list[dict], budget: int) -> float:
        return float(np.median([case["optimised"][str(budget)]["local_variation"] for case in cases]))

    def start_spread(case: dict) -> float:
        return max(found["relative_spread_of_starts"] for found in case["optimised"].values())

    def agree(cases: list[dict]) -> int:
        return sum(1 for case in cases if start_spread(case) <= START_TOLERANCE)

    def met(cases: list[dict], wanted) -> int:
        """Optimised grids for which the set of starts that met the test of the projected gradient method is as wanted."""
        return sum(1 for found in grids(cases) if wanted({name for name, ok in found["projected_gradient_converged"].items() if ok}, found))

    def gradient_spreads(cases: list[dict]) -> list[float]:
        return [found["gradient_spread"] for found in grids(cases)]

    def every_start(passed, found):
        return len(passed) == len(found["projected_gradient_converged"])

    def closed_form_only(passed, found):
        return passed == {"law"}

    def no_start(passed, found):
        return not passed

    def other_starts(passed, found):
        return not (every_start(passed, found) or closed_form_only(passed, found) or no_start(passed, found))

    quantities = [
        ("cases", lambda cases: str(len(cases))),
        ("optimized grids", lambda cases: str(len(grids(cases)))),
        ("median spread of the step derivatives", lambda cases: sig(float(np.median(gradient_spreads(cases))), 2)),
        ("largest spread of the step derivatives", lambda cases: sig(max(gradient_spreads(cases)), 2)),
        ("optimized grids with a step at its lower bound", lambda cases: str(sum(1 for found in grids(cases) if found["steps_at_lower_bound"] > 0))),
        ("cases in which the variation falls with the budget", lambda cases: str(falls(cases))),
    ]
    quantities += [(f"median variation at N = {budget}", lambda cases, budget=budget: sig(median_variation(cases, budget), 2)) for budget in budgets]
    quantities += [
        (f"cases in which the three starts agree to {power(START_TOLERANCE)}", lambda cases: str(agree(cases))),
        ("largest relative spread of the three starts", lambda cases: sig(max(start_spread(case) for case in cases), 2)),
        ("optimized grids on which the projected gradient method met its test from all three starts", lambda cases: str(met(cases, every_start))),
        ("optimized grids on which it met its test only from the closed-form start", lambda cases: str(met(cases, closed_form_only))),
        ("optimized grids on which it met its test from no start", lambda cases: str(met(cases, no_start))),
        ("optimized grids on which it met its test from another set of starts", lambda cases: str(met(cases, other_starts))),
    ]
    table = markdown_table(
        "Optimality conditions at the numerically optimized grids",
        "A case is a forward process, an objective and a Gaussian target, and it has one optimized grid for each budget N. "
        "The spread of the step derivatives is their largest difference, times the mean step, over the objective. "
        "The variation is the standard deviation of the local contributions over their mean. "
        "The spread of the three starts is the largest relative difference between the values that the quasi-Newton method reaches from them.",
        ["quantity"] + [label for label, _ in columns],
        [[label] + [value(cases) for _, cases in columns] for label, value in quantities],
    )

    everything = source.cases
    spreads = gradient_spreads(everything)
    numbers.add("OptimumCases", str(len(everything)), GRID_FILES, "cases with numerically optimized grids (process, method, eta, objective, target)")
    numbers.add("OptimumGrids", str(len(spreads)), GRID_FILES, "numerically optimized grids (cases times budgets)")
    numbers.add("OptimumGradientSpreadMedian", sig(float(np.median(spreads)), 2), GRID_FILES, "median over the optimized grids of the spread of the step derivatives")
    numbers.add("OptimumGradientSpreadMax", sig(max(spreads), 2), GRID_FILES, "largest spread of the step derivatives over the optimized grids")
    numbers.add("OptimumAtLowerBound", str(sum(1 for found in grids(everything) if found["steps_at_lower_bound"] > 0)), GRID_FILES, "optimized grids with a step at its lower bound")
    if len(budgets) > 1:
        numbers.add("OptimumVariationFalls", str(falls(everything)), GRID_FILES, "cases in which the variation of the local contributions falls from each budget to the next")
        halving = np.array([[case["optimised"][str(budget)]["local_variation"] for budget in budgets] for case in everything])
        what = "median over cases and budgets of the variation at a budget divided by the variation at half that budget"
        numbers.add("OptimumVariationPerDoubling", fixed(float(np.median(halving[:, 1:] / halving[:, :-1]))), GRID_FILES, what)
    first = select(everything, method=FIRST_ORDER, eta=0.0)
    if first:
        for budget in budgets:
            what = f"median variation of the local contributions at the optimum, first order step, eta = 0, N = {budget}"
            numbers.add(f"OptimumVariationFirstEtaZero{BUDGET_WORD[budget]}", sig(median_variation(first, budget), 2), GRID_FILES, what)
    differ = [case for case in everything if not start_spread(case) <= START_TOLERANCE]
    numbers.add("OptimumStartsAgree", str(agree(everything)), GRID_FILES, f"cases in which the three quasi-Newton runs agree to {power(START_TOLERANCE)} at every budget")
    numbers.add("OptimumStartsDiffer", str(len(differ)), GRID_FILES, "cases in which they do not")
    numbers.add("OptimumStartsDifferVEMidpoint", str(len(select(differ, process="ve", method=SECOND_ORDER))), GRID_FILES, "of these, on VE with the exponential midpoint rule")
    if differ:
        numbers.add("OptimumStartsSpreadMax", sig(max(start_spread(case) for case in differ), 2), GRID_FILES, "largest relative spread of the three quasi-Newton runs")
    numbers.add("OptimumProjectedAll", str(met(everything, every_start)), GRID_FILES, "optimized grids on which the projected gradient method met its test from all three starts")
    numbers.add("OptimumProjectedClosedFormOnly", str(met(everything, closed_form_only)), GRID_FILES, "optimized grids on which it met its test only from the closed-form start")
    numbers.add("OptimumProjectedNone", str(met(everything, no_start)), GRID_FILES, "optimized grids on which it met its test from no start")
    numbers.add("OptimumProjectedOther", str(met(everything, other_starts)), GRID_FILES, "optimized grids on which it met its test from another set of starts")
    # For one scale and eta = 0 or 1 the optimal grid of the first order step is unique, so there the starts must agree.
    unique = [case for case in select(everything, method=FIRST_ORDER) if len(case["variances"]) == 1 and case["eta"] in (0.0, 1.0)]
    numbers.add("OptimumUniqueCases", str(len(unique)), GRID_FILES, "cases of the first order step with one scale and eta = 0 or eta = 1")
    numbers.add("OptimumUniqueStartsDiffer", str(sum(1 for case in unique if not start_spread(case) <= START_TOLERANCE)), GRID_FILES, "of these, in which the three quasi-Newton runs do not agree")
    first_differ = [case for case in select(differ, method=FIRST_ORDER)]
    numbers.add("OptimumStartsDifferFirst", str(len(first_differ)), GRID_FILES, "cases of the first order step in which the three quasi-Newton runs do not agree")
    numbers.add("OptimumStartsDifferFirstSeveral", str(sum(1 for case in first_differ if len(case["variances"]) > 1)), GRID_FILES, "of these, on a target with several scales")
    numbers.add("OptimumStartsDifferFirstEtaHalf", str(sum(1 for case in first_differ if len(case["variances"]) == 1 and case["eta"] == 0.5)), GRID_FILES, "of these, on a target with one scale and eta = 0.5")
    return {"optimality": table}


def exact_optimum(source: Source, process: str, eta: float, objective: str, target: str, budget: int) -> float | None:
    """Error of the exact optimal grid for a case with one scale and eta = 0 or 1, or None when it is not stored."""
    if source.exact is None:
        return None
    for case in select(source.exact["cases"], process=process, eta=eta, objective=objective, target=target):
        if budget in case["budgets"]:
            return float(case["errors"]["optimum"][case["budgets"].index(budget)])
    return None


def exact_tables(source: Source, numbers: Collected) -> dict:
    """The numerical optimum against the exact optimum on one scale, and the reach of the bound for the grid uniform in the sine."""
    if source.exact is None or not source.exact["cases"]:
        return {}
    first = select(source.cases, method=FIRST_ORDER)
    budgets = optimised_budgets(first)
    deviations = []
    for case in first:
        for budget in budgets:
            best = exact_optimum(source, case["process"], case["eta"], case["objective"], case["target"], budget)
            if best is not None:
                deviations.append(abs(case["errors"]["optimised"][case["budgets"].index(budget)] / best - 1.0))
    if deviations:
        what = "numerically optimized grids of the first order step on one scale with eta = 0 or eta = 1, where the optimal grid is known exactly"
        numbers.add("ExactGrids", str(len(deviations)), EXACT_FILE, what)
        agree = sum(1 for value in deviations if value <= START_TOLERANCE)
        numbers.add("ExactAgree", str(agree), EXACT_FILE, f"of these, on which the numerical optimum and the exact optimum differ by at most {power(START_TOLERANCE)} in relative terms")

    near = [case for case in select(source.exact["cases"], eta=1.0, objective="kl") if "near_optimality" in case]
    if not near or not budgets:
        return {}
    last = budgets[-1]
    processes = [process for process in setup.SCHEDULES if select(near, process=process)]
    active = below_two = total = 0
    for case in near:
        for budget in budgets:
            factor = case["near_optimality"]["factor"][case["budgets"].index(budget)]
            total += 1
            active += int(np.isfinite(factor))
            below_two += int(np.isfinite(factor) and factor < 2.0)
    numbers.add("NearCases", str(total), EXACT_FILE, f"cases of the bound for the grid uniform in the sine (process, target with one scale, budget up to {last})")
    numbers.add("NearActive", str(active), EXACT_FILE, "of these, with more steps than the bound needs")
    numbers.add("NearBelowTwo", str(below_two), EXACT_FILE, "of these, with a factor of the bound below 2")
    rows = []
    for target in dict.fromkeys(case["target"] for case in sorted(near, key=lambda case: -case["variances"][0])):
        row = [target]
        for process in processes:
            chosen = select(near, process=process, target=target)
            if not chosen:
                row += ["-", "-", "-"]
                continue
            case = chosen[0]
            index = case["budgets"].index(last)
            factor = case["near_optimality"]["factor"][index]
            row += [
                sig(case["near_optimality"]["threshold"]),
                sig(factor) if np.isfinite(factor) else "no bound",
                fixed(case["errors"]["law"][index] / case["errors"]["optimum"][index], 4),
            ]
        rows.append(row)
    header = ["target"]
    for process in processes:
        label = PROCESS_LABEL[process]
        header += [f"{label}: steps needed", f"{label}: factor of the bound at N = {last}", f"{label}: true ratio at N = {last}"]
    table = markdown_table(
        "Reach of the bound for the grid uniform in the sine of the angle, eta = 1",
        FIRST_ORDER_NOTE
        + "The bound compares the error of the variance on the grid uniform in the sine with its smallest value over all grids. "
        "It holds when the number of steps is above the number in the column steps needed. "
        f"The factor is the bound on the ratio of the two errors at N = {last} steps. "
        "The true ratio is the Kullback-Leibler divergence on the grid uniform in the sine over that on the exact optimal grid. "
        "G(s) is the Gaussian target with width s.",
        header,
        rows,
    )
    return {"near_optimality": table}


def time_variable_table(source: Source, numbers: Collected) -> dict:
    """The projected gradient iteration from the grid uniform in time, in lambda and in the time t."""
    if source.time is None or not source.time["cases"]:
        return {}
    cases = source.time["cases"]
    ratios = [case["time"]["value"] / case["lambda"]["value"] for case in cases]
    optima = [exact_optimum(source, case["process"], case["eta"], "kl", case["target"], case["steps"]) for case in cases]
    rows = []
    for case, ratio, optimum in zip(cases, ratios, optima):
        met = [name for name, run in (("lambda", case["lambda"]), ("t", case["time"])) if run["converged"]]
        rows.append(
            [
                PROCESS_LABEL[case["process"]],
                f"{case['eta']:g}",
                case["target"],
                str(case["steps"]),
                sig(optimum, 4),
                sig(case["lambda"]["value"], 4),
                sig(case["time"]["value"], 4),
                " and ".join(met) if met else "neither",
            ]
        )
    table = markdown_table(
        "Projected gradient iteration from the grid uniform in time, in the variable lambda and in the time t",
        FIRST_ORDER_NOTE
        + "The values are the Kullback-Leibler divergences at which the two iterations end. "
        "The exact optimum is the divergence on the optimal grid, which is known for these targets with one scale and eta = 0 or eta = 1. "
        "The last column names the variables in which the iteration met its stopping test.",
        ["process", "eta", "target", "steps", "exact optimum", "value reached in lambda", "value reached in t", "met its stopping test in"],
        rows,
    )
    numbers.add("TimeCases", str(len(cases)), TIME_FILE, "cases of the comparison of the two variables (process, eta, target, steps)")
    if all(optimum is not None for optimum in optima):
        in_lambda = [case["lambda"]["value"] / optimum for case, optimum in zip(cases, optima)]
        in_time = [case["time"]["value"] / optimum for case, optimum in zip(cases, optima)]
        source_files = f"{TIME_FILE} and {EXACT_FILE}"
        numbers.add("TimeLambdaAtOptimum", str(sum(1 for value in in_lambda if value < 1.001)), source_files, "cases in which the iteration in lambda ends within 0.1 percent of the exact optimum")
        numbers.add("TimeLambdaToOptimumMax", ratio_text(max(in_lambda)), source_files, "largest ratio of the value reached in lambda to the exact optimum")
        above = sorted(value for value in in_lambda if value >= 1.001)
        if len(above) > 1:
            numbers.add("TimeLambdaToOptimumNextMax", ratio_text(above[-2]), source_files, "second largest ratio of the value reached in lambda to the exact optimum")
            numbers.add("TimeLambdaToOptimumAboveMin", ratio_text(above[0]), source_files, "smallest ratio of the value reached in lambda to the exact optimum among the cases that end above it")
        numbers.add("TimeAtOptimum", str(sum(1 for value in in_time if value < 1.001)), source_files, "cases in which the iteration in t ends within 0.1 percent of the exact optimum")
        numbers.add("TimeToOptimumMax", ratio_text(max(in_time)), source_files, "largest ratio of the value reached in t to the exact optimum")
    numbers.add("TimeRatioMin", ratio_text(min(ratios)), TIME_FILE, "smallest ratio of the value reached in t to the value reached in lambda")
    numbers.add("TimeRatioMax", ratio_text(max(ratios)), TIME_FILE, "largest ratio of the value reached in t to the value reached in lambda")
    worst = cases[int(np.argmax(ratios))]
    place = f"{PROCESS_LABEL[worst['process']]}, eta = {worst['eta']:g}, {worst['target']}, {worst['steps']} steps"
    numbers.add("TimeWorstInTime", sig(worst["time"]["value"], 4), TIME_FILE, f"value reached in t in the case with the largest ratio ({place})")
    numbers.add("TimeWorstInLambda", sig(worst["lambda"]["value"], 4), TIME_FILE, f"value reached in lambda in the same case ({place})")
    for process in setup.SCHEDULES:
        chosen = select(cases, process=process)
        if chosen:
            label = PROCESS_LABEL[process]
            numbers.add(f"TimeMetInTime{label}", str(sum(1 for case in chosen if case["time"]["converged"])), TIME_FILE, f"cases in which the iteration in t met its stopping test, {label}")
    stalled = [ratio for case, ratio in zip(cases, ratios) if case["time"]["converged"]]
    if stalled:
        numbers.add("TimeMetInTimeRatioMin", ratio_text(min(stalled)), TIME_FILE, "smallest ratio to the value reached in lambda among the cases in which the iteration in t met its test")
    longest = select(cases, steps=64)
    if longest:
        numbers.add("TimeCasesSixtyFour", str(len(longest)), TIME_FILE, "cases with 64 steps")
        numbers.add("TimeLambdaNotMetSixtyFour", str(sum(1 for case in longest if not case["lambda"]["converged"])), TIME_FILE, "of these, in which the iteration in lambda did not meet its stopping test")
    return {"time_variable": table}


def adaptive_tables(source: Source, numbers: Collected) -> dict:
    """Step-size control against fixed grids at equal budgets, Heun's method for the deterministic equation."""
    if source.adaptive is None or not source.adaptive["gaussian"]:
        return {}
    cases = source.adaptive["gaussian"]
    budgets = cases[0]["budgets"]
    processes = [process for process in setup.SCHEDULES if select(cases, process=process)]

    def ratios(scale: str, other: str, **conditions) -> np.ndarray:
        """Error of the controlled run over the error of a fixed grid: one row per case, one column per budget."""
        return np.array([error(case, f"controlled ({scale})") / error(case, other) for case in select(cases, **conditions)])

    tables = {}
    for scale, name, described in SCALINGS:
        rows = []
        for process in processes:
            for i, budget in enumerate(budgets):
                cells = [PROCESS_LABEL[process], str(budget)]
                for other in ("L", "K", "optimised"):
                    column = ratios(scale, other, process=process)[:, i]
                    cells += [ratio_text(float(np.median(column))), ratio_text(float(column.max()))]
                rows.append(cells)
        tables[name] = markdown_table(
            f"Step-size control against fixed grids for Heun's method, error estimate {described}",
            "Deterministic equation, Gaussian targets, budget of N score evaluations with rejected steps counted. "
            "Each entry is the median or the largest ratio of the error of the controlled run to the error of a fixed grid. "
            "The ratios are taken over the targets and over the two measures, the Kullback-Leibler divergence and the Wasserstein-2 distance. "
            "L is the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7. "
            "The optimized grid is tuned to each target. "
            f"Where its error is below {power(ROUNDING_LEVEL)}, the ratio to it is very large.",
            ["process", "N", "median to L", "largest to L", "median to K", "largest to K", "median to optimized", "largest to optimized"],
            rows,
        )

    early = [budgets.index(budget) for budget in (8, 16) if budget in budgets]
    late = [budget for budget in (32, 64) if budget in budgets]
    for other in ("L", "K"):
        for process in processes:
            for budget in late:
                column = ratios("spread", other, process=process)[:, budgets.index(budget)]
                what = f"ratio of the error of the controlled run to that on the grid {other} over targets and measures, estimate scaled by the spread, {PROCESS_LABEL[process]}, N = {budget}"
                numbers.add(f"ControlTo{other}{PROCESS_LABEL[process]}Median{BUDGET_WORD[budget]}", fixed(float(np.median(column))), ADAPTIVE_FILE, f"median {what}")
                numbers.add(f"ControlTo{other}{PROCESS_LABEL[process]}Max{BUDGET_WORD[budget]}", fixed(float(column.max())), ADAPTIVE_FILE, f"largest {what}")
    if early:
        columns = [ratios("spread", "L", process=process)[:, i] for process in processes for i in early]
        medians = [float(np.median(column)) for column in columns]
        together = np.concatenate(columns)
        what = "median over targets and measures of the ratio of the controlled run to the grid L, estimate scaled by the spread, over processes and the budgets 8 and 16"
        numbers.add("ControlToLEarlyMedianMin", fixed(min(medians)), ADAPTIVE_FILE, f"smallest {what}")
        numbers.add("ControlToLEarlyMedianMax", fixed(max(medians)), ADAPTIVE_FILE, f"largest {what}")
        numbers.add("ControlToLEarlyCases", str(together.size), ADAPTIVE_FILE, "comparisons of the controlled run with the grid L at the budgets 8 and 16 (process, target, measure, budget)")
        numbers.add("ControlToLEarlyWorse", str(int(np.sum(together > 1.0))), ADAPTIVE_FILE, "of these, with a larger error of the controlled run")
    if 64 in budgets and "vp" in processes:
        value = float(ratios("absolute", "L", process="vp")[:, budgets.index(64)].max())
        numbers.add("ControlAbsoluteToLVPMaxSixtyFour", ratio_text(value), ADAPTIVE_FILE, "largest ratio of the controlled run to the grid L, absolute estimate, VP, N = 64")
    if "ve" in processes:
        by_measure = {objective: np.concatenate([ratios(scale, "optimised", process="ve", objective=objective) for scale, _, _ in SCALINGS]) for objective in MEASURE_WORD}
        everything = np.concatenate(list(by_measure.values()))
        what = "ratio of the controlled run to the optimized fixed grid, VE, both scalings of the estimate, both measures"
        numbers.add("ControlToOptimumVEMin", ratio_text(float(everything.min())), ADAPTIVE_FILE, f"smallest {what}, all budgets")
        if early:
            numbers.add("ControlToOptimumVEEarlyMin", ratio_text(float(everything[:, early].min())), ADAPTIVE_FILE, f"smallest {what}, budgets 8 and 16")
            numbers.add("ControlToOptimumVEEarlyMax", ratio_text(float(everything[:, early].max())), ADAPTIVE_FILE, f"largest {what}, budgets 8 and 16")
        if 64 in budgets:
            for objective, values in by_measure.items():
                column = values[:, budgets.index(64)]
                what = f"ratio of the controlled run to the optimized fixed grid, VE, both scalings of the estimate, {MEASURE_LABEL[objective]}, N = 64"
                numbers.add(f"ControlToOptimumVE{MEASURE_WORD[objective]}SixtyFourMin", fixed(float(column.min())), ADAPTIVE_FILE, f"smallest {what}")
                numbers.add(f"ControlToOptimumVE{MEASURE_WORD[objective]}SixtyFourMax", fixed(float(column.max())), ADAPTIVE_FILE, f"largest {what}")

    # The mixture with a narrow component: largest trusted weak error of the controlled run over that on the grid L.
    functions = len(weak1d.standard_test_functions())
    for case in source.adaptive["mixture"]:
        label = PROCESS_LABEL[case["process"]]
        to_l = np.array(case["errors"]["controlled (spread)"], dtype=float) / np.array(case["errors"]["L"], dtype=float)
        for budget, value, share in zip(case["budgets"], to_l, case["trusted_share"]["controlled (spread)"]):
            if not np.isfinite(value) or budget not in BUDGET_WORD:
                continue
            what = f"the mixture with a narrow component, estimate scaled by the spread, {label}, N = {budget}"
            numbers.add(f"ControlNarrowToL{label}{BUDGET_WORD[budget]}", fixed(float(value)), ADAPTIVE_FILE, f"ratio of the weak error of the controlled run to that on the grid L, {what}")
            numbers.add(f"ControlNarrowTrusted{label}{BUDGET_WORD[budget]}", str(round(share * functions)), ADAPTIVE_FILE, f"test functions, of {functions}, with a trusted weak error on the controlled grid, {what}")
    return tables


def collect(root: Path, quick: bool = False) -> tuple[dict, dict]:
    """All quoted numbers and all tables, as (payload of grids.json, name -> Markdown text)."""
    source = Source(root, quick)
    numbers = Collected()
    tables: dict = {}
    for build in (
        law_tables,
        gain_tables,
        evaluations_table,
        scale_tables,
        wrong_scale_table,
        mixture_tables,
        order_two_table,
        optimality_table,
        exact_tables,
        time_variable_table,
        adaptive_tables,
    ):
        tables.update(build(source, numbers))
    return {"numbers": numbers.numbers}, tables


README_BEGIN = "<!-- findings-grids:begin -->"
README_END = "<!-- findings-grids:end -->"
# The named numbers that the block of the README uses. Without one of them no block is written.
README_NUMBERS = (
    "ExactAgree", "ExactGrids",
    "SavedLOneScaleMin", "SavedLOneScaleMax", "SavedLSeveralMin", "SavedLSeveralMax",
    "WrongScaleCases", "WrongScaleHalfBelowL", "WrongScaleDoubleBelowL", "WrongScaleQuarterBelowL",
    "WrongScaleFourfoldBelowL", "WrongScaleTenthBelowL", "WrongScaleTenfoldBelowL",
    "SeveralOneScaleTwoScaleMin", "SeveralOneScaleTwoScaleMax", "SeveralLawTwoScaleMax",
    "HeunLawToLWorse", "HeunLawToLCases",
    "ControlToLEarlyWorse", "ControlToLEarlyCases",
    "ControlToLVPMedianThirtyTwo", "ControlToLVPMedianSixtyFour", "ControlToLVEMedianThirtyTwo", "ControlToLVEMedianSixtyFour",
    "ControlToOptimumVEMin",
    "MixtureBudgetMin", "MixtureBudgetMax", "MixtureRows",
    "MixtureEtaZeroToL", "MixtureEtaHalfToL", "MixtureEtaOneToL",
    "MixtureEtaZeroToLRising", "MixtureEtaHalfToLRising", "MixtureEtaOneToLRising",
)


def readme_block(numbers: dict) -> str | None:
    """The findings of the study of time grids for the README, with every number taken from the named numbers."""
    if any(name not in numbers for name in README_NUMBERS):
        return None
    n = {name: numbers[name]["text"] for name in README_NUMBERS}
    lines = [
        "Proved, for a Gaussian target of one width with the exact score:",
        "",
        "- For the deterministic equation, eta = 0, the grid uniform in the angle is the only optimal grid, for every number of steps. "
        "This is known for the variance exploding (VE) process and the Kullback-Leibler divergence. "
        "The proof of this project covers every forward process and both error measures.",
        "- For the reverse stochastic equation, eta = 1, the relative error of the variance has an exact formula on every grid. "
        "For every number of steps exactly one grid is optimal in both error measures, and its points follow from one scalar equation.",
        "- For eta = 1 the error of the variance on the grid uniform in the sine of the angle is within an explicit factor of the smallest one, "
        "when the number of steps is large enough. "
        "The factor tends to one as the number of steps grows.",
        "- Heun's method for the deterministic equation on the VE process leaves the variance of the output above the exact variance on every grid. "
        "The errors of its steps therefore cannot cancel.",
        "",
        "Derived to leading order, with no bound for the remainder:",
        "",
        "- For every eta the closed-form grid minimizes the leading term of the error of the variance among the grids that a positive density describes.",
        "",
        "Observed, on exact errors for Gaussian targets:",
        "",
        f"- Where the optimal grid is known exactly, the error on the numerically optimized grid is compared with the error on the optimal grid. "
        f"The two differ by at most {power(START_TOLERANCE)} in relative terms on {n['ExactAgree']} of {n['ExactGrids']} grids.",
        f"- The closed-form grid reaches some error at {SAVED_AT} score evaluations. "
        f"On held-out targets of one width the grid L needs {n['SavedLOneScaleMin']} to {n['SavedLOneScaleMax']} times as many evaluations for the same error. "
        f"On held-out targets with several widths the grid comes from a fixed-point equation, and the factor is {n['SavedLSeveralMin']} to {n['SavedLSeveralMax']}.",
        f"- A closed-form grid built for a wrong width is compared with the grid L in the Kullback-Leibler divergence, in {n['WrongScaleCases']} cases for each wrong width. "
        f"It is better than the grid L in {n['WrongScaleHalfBelowL']} cases for half the width and in {n['WrongScaleDoubleBelowL']} cases for twice the width. "
        f"For a quarter of the width and for four times the width the counts are {n['WrongScaleQuarterBelowL']} and {n['WrongScaleFourfoldBelowL']}. "
        f"For a tenth of the width and for ten times the width they are {n['WrongScaleTenthBelowL']} and {n['WrongScaleTenfoldBelowL']}.",
        f"- On a target with two well separated widths, the closed-form grid with one scale has {n['SeveralOneScaleTwoScaleMin']} to {n['SeveralOneScaleTwoScaleMax']} times "
        f"the Kullback-Leibler divergence of the numerical optimum. "
        f"The grid from the fixed-point equation has at most {n['SeveralLawTwoScaleMax']} times that divergence.",
        f"- For Heun's method the closed-form grid of the first order sampler has a larger error than the grid L in {n['HeunLawToLWorse']} of {n['HeunLawToLCases']} comparisons.",
        "- A step-size controller for Heun's method has its error estimate scaled by the spread of the law. "
        "It is compared with Heun's method on the grid L at equal numbers of score evaluations. "
        f"At 8 and 16 evaluations its error is larger in {n['ControlToLEarlyWorse']} of {n['ControlToLEarlyCases']} comparisons. "
        f"The median ratio of the two errors is {n['ControlToLVPMedianThirtyTwo']} at 32 and {n['ControlToLVPMedianSixtyFour']} at 64 evaluations "
        f"for the variance preserving (VP) process, and {n['ControlToLVEMedianThirtyTwo']} and {n['ControlToLVEMedianSixtyFour']} for the VE process. "
        f"On the VE process its error is at least {n['ControlToOptimumVEMin']} times the error of Heun's method on a numerically optimized grid.",
        "",
        f"Observed, on two held-out mixtures with {n['MixtureBudgetMin']} to {n['MixtureBudgetMax']} score evaluations, as the largest trusted weak error over eight test functions:",
        "",
        "- The closed-form grid takes the standard deviation of the mixture as its scale and is compared with the grid L. "
        f"The largest ratio of the two errors is {n['MixtureEtaZeroToL']} for eta = 0, {n['MixtureEtaHalfToL']} for eta = 0.5 and {n['MixtureEtaOneToL']} for eta = 1. "
        f"A grid gains when this ratio is below {grid_tables.GAIN_THRESHOLD:g}, so there is a gain for eta = 0 and for eta = 0.5 and none for eta = 1.",
        f"- A case is a forward process and a width of the components, and there are {n['MixtureRows']} cases for each eta. "
        f"The ratio is larger at {n['MixtureBudgetMax']} evaluations than at {n['MixtureBudgetMin']} "
        f"in {n['MixtureEtaZeroToLRising']}, {n['MixtureEtaHalfToLRising']} and {n['MixtureEtaOneToLRising']} of these cases for eta = 0, 0.5 and 1. "
        "So the advantage of the closed-form grid shrinks as the number of evaluations grows. "
        "These statements hold in the range of budgets tested and are not limits.",
    ]
    return "\n".join(lines) + "\n"


def with_readme_block(text: str, block: str) -> str:
    """The README text with the part between the two markers of this study replaced by the block."""
    start = text.index(README_BEGIN) + len(README_BEGIN)
    end = text.index(README_END)
    return text[:start] + "\n" + block + text[end:]


def main(root: Path, quick: bool = False) -> int:
    """Write `grids.json` and the tables `grids_<name>.md` under `results/findings`, and the block of the README."""
    out = Path(root) / "results" / "findings" / ("quick" if quick else "")
    payload, tables = collect(root, quick)
    write_json(out / "grids.json", payload, digits=6)
    folder = out / "tables"
    folder.mkdir(parents=True, exist_ok=True)
    # A table that is no longer built would be taken for a current one, so it is removed.
    for old in folder.glob("grids_*.md"):
        if old.stem[len("grids_"):] not in tables:
            old.unlink()
    for name, text in tables.items():
        (folder / f"grids_{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"findings: {len(payload['numbers'])} numbers and {len(tables)} tables of the study of time grids written under {out.relative_to(root).as_posix()}")
    readme = Path(root) / "README.md"
    block = readme_block(payload["numbers"])
    if not quick and block is not None and readme.exists():
        text = readme.read_text(encoding="utf-8")
        if README_BEGIN in text and README_END in text:
            readme.write_text(with_readme_block(text, block), encoding="utf-8", newline="\n")
            print("findings: the block of findings of the study of time grids in README.md written")
    return 0
