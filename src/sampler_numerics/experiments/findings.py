"""Tables and quoted numbers of the study of the order near the data end.

Every entry is read from a result file under `results/` or computed from the
closed forms in `closed_forms.py`. The output is `results/findings/order.json`,
which holds each quoted number as formatted text together with its source,
and Markdown tables under `results/findings/tables/`. The papers and the
README take their numbers from these files and from nowhere else.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np

from .. import closed_forms
from ..orders import local_slopes
from ..reporting import read_json, write_json
from . import setup

COMBOS = [("vp", 0.0), ("vp", 1.0), ("ve", 0.0), ("ve", 1.0)]
PROCESS_LABEL = {"vp": "VP", "ve": "VE"}
MEASURE_LABEL = {"w2": "Wasserstein-2", "variance": "variance", "kl": "Kullback-Leibler", "mean": "mean", "second_moment": "second moment"}

# Display order and names of the methods.
METHODS = {
    "euler-maruyama": "Euler-Maruyama",
    "exponential-euler-noise": "exponential Euler, noise form",
    "exponential-euler-data": "exponential Euler, data form",
    "lawson-euler-noise": "Lawson-Euler, noise form",
    "lawson-euler-data": "Lawson-Euler, data form",
    "heun": "stochastic Heun",
    "srk2-additive": "two-stage Runge-Kutta in tau",
    "heun-midpoint-noise": "Heun, midpoint noise coefficient",
    "exponential-midpoint-noise": "exponential midpoint, noise form",
    "exponential-midpoint-data": "exponential midpoint, data form",
    "lawson-platen2-noise": "Lawson-Platen, noise form",
    "lawson-platen2-data": "Lawson-Platen, data form",
}
CLASSICAL_ORDER = {name: (1 if index < 5 else 2) for index, name in enumerate(METHODS)}
CONSTANT_TOLERANCE = 0.02
SHARPNESS_WIDTHS = np.logspace(-6.0, 0.0, 400)
SHARPNESS_FIRST_BUDGET = 256


def tag_of(process: str, eta: float) -> str:
    return f"{process}_eta{eta:g}"


def combo_label(process: str, eta: float) -> str:
    return f"{PROCESS_LABEL[process]}, eta = {eta:g}"


def fixed(value, digits: int = 2) -> str:
    if value is None or not np.isfinite(value):
        return "n/a"
    return f"{value:.{digits}f}"


def power(value: float) -> str:
    """A stopping time as a mantissa and a power of ten, for example 2e-3."""
    exponent = int(np.floor(np.log10(value) + 1e-9))
    return f"{value / 10.0**exponent:g}e{exponent}"


def sig(value, digits: int = 3) -> str:
    """A number with the given count of significant digits; powers of ten for very small and very large values."""
    if value is None or not np.isfinite(value):
        return "n/a"
    if value == 0.0:
        return "0"
    magnitude = int(np.floor(np.log10(abs(value))))
    if magnitude < -4 or magnitude >= 6:
        mantissa = value / 10.0**magnitude
        return f"{mantissa:.{digits - 1}f}e{magnitude}"
    decimals = max(digits - 1 - magnitude, 0)
    return f"{value:.{decimals}f}"


class Collected:
    """Named numbers, each stored as the text that is printed and the file it comes from."""

    def __init__(self):
        self.numbers: dict = {}

    def add(self, name: str, text: str, source: str, what: str) -> None:
        if name in self.numbers:
            raise ValueError(f"number {name} is defined twice")
        self.numbers[name] = {"text": text, "source": source, "what": what}


def markdown_table(title: str, note: str, header: list[str], rows: list[list[str]]) -> str:
    lines = [f"# {title}", "", note, "", "| " + " | ".join(header) + " |", "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines) + "\n"


class Source:
    """The result files of the study, read once."""

    def __init__(self, root: Path, quick: bool = False):
        self.order = Path(root) / "results" / "order" / ("quick" if quick else "")
        self.validation = Path(root) / "results" / "validation" / ("quick" if quick else "")
        self.summary = read_json(self.order / "gaussian_orders.json")
        self.dial = {tag_of(p, e): read_json(self.order / f"dial_{tag_of(p, e)}.json") for p, e in COMBOS}
        self.stopping = {tag_of(p, e): read_json(self.order / f"stopping_{tag_of(p, e)}.json") for p, e in COMBOS}
        path = self.order / "mixture_orders.json"
        self.mixtures = read_json(path) if path.exists() else {}
        path = self.order / "mixture_monte_carlo.json"
        self.cross_check = read_json(path) if path.exists() else None

    def analysed(self, tag: str, grid: str, method: str):
        for case in self.summary[tag]["dial"]:
            if case["grid"] == grid and case["method"] == method:
                return case
        return None

    def raw(self, tag: str, grid: str, method: str):
        for case in self.dial[tag]["cases"]:
            if case["grid"] == grid and case["method"] == method:
                return case
        return None

    def constants(self, tag: str, grid: str, method: str, measure: str) -> list[dict]:
        rows = [
            r
            for r in self.summary[tag]["stopping_constants"]
            if r["grid"] == grid and r["method"] == method and r["measure"] == measure
        ]
        return sorted(rows, key=lambda r: -r["end_time"])

    def mixture_row(self, tag: str, grid: str, method: str, family: str):
        for row in self.mixtures.get(tag, []):
            if row["grid"] == grid and row["method"] == method and row["family"] == family:
                return row
        return None


def order_cell(case, measure: str) -> str:
    """Observed worst-case order, with an asterisk when it is reduced by the rule on local slopes."""
    if case is None:
        return "-"
    record = case[measure].get("worst")
    if record is None:
        return "n/a"
    if record["verdict"] == "at floor":
        return "exact"
    if record["verdict"] == "no fit":
        return "no fit"
    return fixed(record["order"]) + ("*" if record["verdict"] == "reduced" else "")


def method_rows(columns: list) -> list[list[str]]:
    """One row per method; a column is a function from the method name to the text of its cell."""
    rows = []
    for method, label in METHODS.items():
        cells = [column(method) for column in columns]
        if all(cell == "-" for cell in cells):
            continue
        rows.append([label, str(CLASSICAL_ORDER[method])] + cells)
    return rows


def order_tables(source: Source) -> dict:
    """Worst-case orders over the dial, one table per pair of grids or of measures."""
    note = (
        "Observed order of the largest error over the data widths, in the number of score evaluations. "
        "An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. "
        "The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range."
    )
    tables = {}

    def build(name, title, pairs):
        header = ["method", "p"]
        columns = []
        for grid, measure in pairs:
            for process, eta in COMBOS:
                header.append(f"{grid}, {MEASURE_LABEL[measure]}, {combo_label(process, eta)}")
                columns.append(lambda m, g=grid, q=measure, t=tag_of(process, eta): order_cell(source.analysed(t, g, m), q))
        tables[name] = markdown_table(title, note, header, method_rows(columns))

    build("orders_w2_L_K", "Worst-case order in the Wasserstein-2 distance on the grids L and K", [("L", "w2"), ("K", "w2")])
    build("orders_variance_L_K", "Worst-case order of the error of the variance on the grids L and K", [("L", "variance"), ("K", "variance")])
    build("orders_kl_L_K", "Worst-case order in the Kullback-Leibler divergence (half slope) on the grids L and K", [("L", "kl"), ("K", "kl")])
    build("orders_U0", "Worst-case order on the grid uniform in time that ends at the data", [("U0", "w2"), ("U0", "variance")])
    build("orders_Us", "Worst-case order on the grid uniform in time with the default stopping time", [("Us", "w2"), ("Us", "variance")])
    return tables


def uniform_to_zero_numbers(source: Source, numbers: Collected) -> None:
    """Ranges of the observed worst-case orders on the grid uniform in time that ends at the data."""
    file = "results/order/gaussian_orders.json"

    def orders(process: str, measure: str, classical: int | None) -> list[float]:
        found = []
        for eta in setup.ETAS:
            for method in METHODS:
                if classical is not None and CLASSICAL_ORDER[method] != classical:
                    continue
                case = source.analysed(tag_of(process, eta), "U0", method)
                if case is None:
                    continue
                record = case[measure]["worst"]
                if record["verdict"] in ("keeps", "reduced"):
                    found.append(record["order"])
        return found

    for process in setup.SCHEDULES:
        values = orders(process, "w2", None)
        label = PROCESS_LABEL[process]
        numbers.add(f"UzeroWtwo{label}Min", fixed(min(values)), file, f"smallest worst-case Wasserstein-2 order on U0, {label}, all methods")
        numbers.add(f"UzeroWtwo{label}Max", fixed(max(values)), file, f"largest worst-case Wasserstein-2 order on U0, {label}, all methods")
    values = orders("vp", "variance", 2)
    numbers.add("UzeroVarSecondVPMin", fixed(min(values)), file, "smallest worst-case order of the variance on U0, VP, methods of order two")
    numbers.add("UzeroVarSecondVPMax", fixed(max(values)), file, "largest worst-case order of the variance on U0, VP, methods of order two")


def preasymptotic_numbers(numbers: Collected) -> None:
    """Local slopes of the exact variance error of the exponential Euler step in data form, eta = 1, VE, U0, width one."""
    schedule = setup.SCHEDULES["ve"]

    def error(steps: int) -> float:
        t = setup.grid("U0", schedule, steps, 0.0)
        rho = np.append(np.exp(-np.asarray(schedule.lam(t[:-1]), dtype=float)), 0.0)
        return abs(closed_forms.stochastic_variance_error(rho, 1.0))

    for name, low, high in (("StoSlopeTested", 12, 14), ("StoSlopeLarge", 20, 22)):
        slope = float(np.log2(error(2**low) / error(2**high)) / (high - low))
        numbers.add(name, fixed(slope), "closed form", f"local slope of the variance error between 2^{low} and 2^{high} steps, VE, U0, eta = 1, s = 1")


def graded_tables(source: Source, numbers: Collected) -> dict:
    """Observed worst-case orders on the grids graded to zero, marked where they leave the rule."""
    tables = {}
    note = (
        "Observed worst-case order over the data widths on the grids t_k = T (1 - k / N)^r. "
        "The mark d means that the entry is more than 0.15 away from the rule. "
        "The entry exact means that the error is at rounding level."
    )
    totals = {measure: [0, 0] for measure in ("w2", "variance", "second_moment")}
    mean_agree, mean_assessed = 0, 0
    exceptions = []
    for process, eta in COMBOS:
        tag = tag_of(process, eta)
        for row in source.summary[tag]["graded_rule"]:
            if row["measure"] in totals:
                totals[row["measure"]][1] += 1
                totals[row["measure"]][0] += int(row["agrees"])
                if not row["agrees"] and row["measure"] in ("w2", "variance"):
                    exceptions.append(
                        [
                            combo_label(process, eta),
                            f"r = {setup.GRADING[row['grid']]}",
                            METHODS[row["method"]],
                            MEASURE_LABEL[row["measure"]],
                            fixed(float(row["rule"])),
                            "exact" if row["verdict"] == "at floor" else "no fit" if row["verdict"] == "no fit" else fixed(row["observed"]),
                        ]
                    )
            elif row["measure"] == "mean" and row["verdict"] in ("keeps", "reduced"):
                mean_assessed += 1
                mean_agree += int(row["agrees"])
    source_file = "results/order/gaussian_orders.json"
    for measure, name in (("w2", "GradedWtwo"), ("variance", "GradedVariance"), ("second_moment", "GradedSecond")):
        numbers.add(name + "Agree", str(totals[measure][0]), source_file, f"cases that agree with the rule, {measure}")
        numbers.add(name + "Cases", str(totals[measure][1]), source_file, f"cases compared with the rule, {measure}")
    numbers.add("GradedMeanAgree", str(mean_agree), source_file, "cases that agree with the rule, mean")
    numbers.add("GradedMeanCases", str(mean_assessed), source_file, "cases with a mean error above rounding level")
    above = sum(1 for row in exceptions if row[5] not in ("exact", "no fit") and float(row[5]) > float(row[4]))
    below = sum(1 for row in exceptions if row[5] not in ("exact", "no fit") and float(row[5]) < float(row[4]))
    numbers.add("GradedExceptions", str(len(exceptions)), source_file, "cases that leave the rule, Wasserstein-2 and variance together")
    numbers.add("GradedExceptionsAbove", str(above), source_file, "of these, with an observed order above the rule")
    numbers.add("GradedExceptionsBelow", str(below), source_file, "of these, with an observed order below the rule")
    for measure in ("w2", "variance"):
        for eta in setup.ETAS:
            header = ["method", "p"]
            columns = []
            for process in setup.SCHEDULES:
                tag = tag_of(process, eta)
                lookup = {(r["grid"], r["method"]): r for r in source.summary[tag]["graded_rule"] if r["measure"] == measure}
                for grid, r in setup.GRADING.items():
                    header.append(f"{PROCESS_LABEL[process]}, r = {r}")

                    def cell(method, lookup=lookup, grid=grid):
                        row = lookup.get((grid, method))
                        if row is None:
                            return "-"
                        if row["verdict"] == "at floor":
                            return "exact"
                        if row["verdict"] == "no fit":
                            return "no fit"
                        return fixed(row["observed"]) + ("" if row["agrees"] else " d")

                    columns.append(cell)
            rule = "min(p, r beta)" if measure == "w2" else "min(p, 2 r beta)"
            tables[f"graded_{measure}_eta{eta:g}"] = markdown_table(
                f"Grids graded to zero, {MEASURE_LABEL[measure]}, eta = {eta:g}, rule {rule}", note, header, method_rows(columns)
            )
    tables["graded_exceptions"] = markdown_table(
        "Cases on the grids graded to zero that leave the rule",
        "Every case in which the observed worst-case order is more than 0.15 away from the rule, for the Wasserstein-2 distance and the error of the variance.",
        ["process and eta", "grading", "method", "measure", "rule", "observed"],
        exceptions,
    )
    return tables


def constant_tables(source: Source, numbers: Collected) -> dict:
    """Constants of the worst-case error on the grids L and Us as the stopping time shrinks."""
    tables = {}

    def cell(method, tag):
        rows = source.constants(tag, "L", method, "w2")
        if not rows:
            return "-"
        values = np.array([r["constant_over_range"] for r in rows], dtype=float)
        if not np.all(np.isfinite(values)):
            return "n/a"
        if values.max() / values.min() - 1.0 <= CONSTANT_TOLERANCE:
            return sig(float(values[-1]))
        return f"{sig(float(values[0]))} to {sig(float(values[-1]))}"

    header = ["method", "p"] + [combo_label(p, e) for p, e in COMBOS]
    columns = [lambda m, t=tag_of(p, e): cell(m, t) for p, e in COMBOS]
    cells = [cell(m, tag_of(p, e)) for m in METHODS for p, e in COMBOS]
    file = "results/order/gaussian_orders.json"
    entries = [text for text in cells if text not in ("-", "n/a")]
    numbers.add("ConstEntries", str(len(entries)), file, "entries of the table of constants on the grid L")
    numbers.add("ConstFlat", str(sum(1 for text in entries if " to " not in text)), file, "of these, the same to within two percent for the four stopping times")

    def us_values(method: str, process: str) -> np.ndarray:
        rows = source.constants(tag_of(process, 1.0), "Us", method, "w2")
        return np.array([r.get("constant_over_range", np.nan) for r in rows], dtype=float)

    present = {(m, p): us_values(m, p) for m in METHODS for p in setup.SCHEDULES}
    present = {key: values for key, values in present.items() if values.size and np.all(np.isfinite(values))}
    first = [float(v[-1] / v[0]) for (m, p), v in present.items() if p == "vp" and CLASSICAL_ORDER[m] == 1]
    second = [float(v[-1] / v[0]) for (m, p), v in present.items() if p == "vp" and CLASSICAL_ORDER[m] == 2]
    if first and second:
        numbers.add("UsGrowthSecondMin", sig(min(second)), file, "smallest growth of the constant on Us between the largest and the smallest stopping time, VP, eta = 1, methods of order two")
        numbers.add("UsGrowthFirstMin", sig(min(first), 2), file, "the same, smallest growth among the methods of order one")
        numbers.add("UsGrowthFirstMax", sig(max(first), 2), file, "the same, largest growth among the methods of order one")
    changing = sum(1 for v in present.values() if v.max() / v.min() - 1.0 > CONSTANT_TOLERANCE)
    numbers.add("UsEntries", str(len(present)), file, "entries of the table of constants on the grid Us, eta = 1")
    numbers.add("UsChanging", str(changing), file, "of these, with a change of more than two percent over the four stopping times")
    tables["constants_L"] = markdown_table(
        "Constant of the worst-case Wasserstein-2 error on the grid L",
        "The entry is C / Lambda^p, where the worst-case error at the largest budget of the fitting range is C N^(-p) and Lambda is the length of the grid in lambda. "
        "One number means that the four stopping times give the same value to within two percent. "
        "Two numbers give the values at the largest and at the smallest stopping time.",
        header,
        method_rows(columns),
    )

    header = ["method", "p"]
    columns = []
    for process in setup.SCHEDULES:
        tag = tag_of(process, 1.0)
        for end in setup.STOPPING_TIMES[process]:
            header.append(f"{PROCESS_LABEL[process]}, stopping time {power(end)}")

            def us_cell(method, tag=tag, end=end):
                rows = [r for r in source.constants(tag, "Us", method, "w2") if r["end_time"] == end]
                if not rows or "constant_over_range" not in rows[0]:
                    return "-" if not rows else "n/a"
                return sig(rows[0]["constant_over_range"])

            columns.append(us_cell)
    tables["constants_Us"] = markdown_table(
        "Constant of the worst-case Wasserstein-2 error on the grid Us, eta = 1",
        "The entry is C / Lambda^p as in the table for the grid L, for each stopping time.",
        header,
        method_rows(columns),
    )
    return tables


def stopping_tables(source: Source, numbers: Collected) -> dict:
    """The Lawson schemes in data form and the exponential Euler step in noise form against their closed forms."""
    tables = {}
    mean = setup.TARGET_MEAN
    for eta in setup.ETAS:
        c = 1.0 + eta**2
        rows = []
        for process, schedule in setup.SCHEDULES.items():
            tag = tag_of(process, eta)
            kl = {r["end_time"]: r for r in source.constants(tag, "L", "lawson-euler-data", "kl")}
            w2 = {r["end_time"]: r for r in source.constants(tag, "L", "lawson-euler-data", "w2")}
            kl2 = {r["end_time"]: r for r in source.constants(tag, "L", "lawson-platen2-data", "kl")}
            reference = {r["end_time"]: r for r in source.constants(tag, "L", "exponential-euler-data", "kl")}
            for end in setup.STOPPING_TIMES[process]:
                rho = float(schedule.sigma(end) / schedule.alpha(end))
                predicted = c * abs(mean) / (2.0 * np.sqrt(2.0) * rho)
                predicted2 = c**2 * abs(mean) / (3.0 * np.sqrt(2.0) * rho)
                rows.append(
                    [
                        PROCESS_LABEL[process],
                        power(end),
                        sig(kl[end]["lambda_range"]),
                        sig(kl[end]["constant_over_range"]),
                        sig(predicted),
                        sig(w2[end]["constant_over_range"]),
                        sig(kl2[end]["constant_over_range"]),
                        sig(predicted2),
                        sig(reference[end]["constant_over_range"]),
                    ]
                )
            if eta == 1.0 and process == "ve":
                ends = setup.STOPPING_TIMES[process]
                ratio = kl[ends[-1]]["constant_over_range"] / kl[ends[0]]["constant_over_range"]
                numbers.add(
                    "LawsonKLGrowthVE",
                    sig(float(ratio)),
                    "results/order/gaussian_orders.json",
                    "growth of sqrt(KL) N / Lambda of Lawson-Euler in data form between the largest and the smallest stopping time, VE, eta = 1",
                )
        tables[f"lawson_eta{eta:g}"] = markdown_table(
            f"Lawson schemes in data form on the grid L as the stopping time shrinks, eta = {eta:g}",
            "Worst case over the data widths. KL is the Kullback-Leibler divergence and W2 the Wasserstein-2 distance. "
            "Each closed form is the leading term of the lower bound from the error of the mean at a point mass.",
            [
                "process",
                "stopping time",
                "Lambda",
                "Lawson-Euler: sqrt(KL) N / Lambda",
                "closed form c m / (2 sqrt(2) rho)",
                "Lawson-Euler: W2 N / Lambda",
                "Lawson-Platen: sqrt(KL) N^2 / Lambda^2",
                "closed form c^2 m / (3 sqrt(2) rho)",
                "exponential Euler, data form: sqrt(KL) N / Lambda",
            ],
            rows,
        )

    eta = 1.0
    c = 1.0 + eta**2
    rows, kl_values = [], []
    for process, schedule in setup.SCHEDULES.items():
        payload = source.stopping[tag_of(process, eta)]
        j = payload["widths"].index(0.0)
        n = payload["budgets"][-1]
        for end in setup.STOPPING_TIMES[process]:
            case = next(c_ for c_ in payload["cases"] if c_["grid"] == "L" and c_["method"] == "exponential-euler-noise" and c_["end_time"] == end)
            lam = case["lambda_range"]
            kl = float(np.sqrt(case["kl"][-1][j])) * n / lam
            w2 = float(case["w2"][-1][j]) * n / lam
            kl_values.append(kl)
            rows.append(
                [
                    PROCESS_LABEL[process],
                    power(end),
                    sig(lam),
                    sig(kl, 4),
                    sig(c / 4.0, 4),
                    sig(w2),
                    sig(float(schedule.sigma(end)) * c / 4.0),
                ]
            )
    tables["noise_form_eta1"] = markdown_table(
        "Exponential Euler step in noise form at a point mass on the grid L as the stopping time shrinks, eta = 1",
        f"Errors at the width zero with {n} score evaluations, next to the leading term of the closed form.",
        ["process", "stopping time", "Lambda", "sqrt(KL) N / Lambda", "closed form c / 4", "W2 N / Lambda", "closed form sigma(delta) c / 4"],
        rows,
    )
    file = "results/order/stopping_*_eta1.json"
    numbers.add("NoiseFormKLMin", sig(min(kl_values), 4), file, "smallest sqrt(KL) N / Lambda of the noise form at a point mass over the stopping times")
    numbers.add("NoiseFormKLMax", sig(max(kl_values), 4), file, "largest sqrt(KL) N / Lambda of the noise form at a point mass over the stopping times")

    # Slope of the Wasserstein-2 constant of the Lawson-Euler scheme against Lambda, VE, eta = 1.
    rows = source.constants("ve_eta1", "L", "lawson-euler-data", "w2")
    lam = np.array([r["lambda_range"] for r in rows])
    const = np.array([r["constant_over_range"] for r in rows])
    slope = float(np.polyfit(lam, const, 1)[0])
    numbers.add("LawsonSlopeObserved", sig(slope), "results/order/gaussian_orders.json", "slope of C / Lambda against Lambda, Lawson-Euler in data form, VE, eta = 1")
    numbers.add("LawsonSlopeLeading", sig(c**2 * np.sqrt(mean**2 + 1.0) / 2.0), "closed form", "leading order slope c^2 sqrt(m^2 + s^2) / 2 at s = 1")
    return tables


def lawson_numbers(source: Source, numbers: Collected) -> None:
    file = "results/order/gaussian_orders.json"
    for method, name in (("lawson-euler-data", "LawsonEulerFixed"), ("lawson-platen2-data", "LawsonPlatenFixed")):
        orders = []
        for process, eta in COMBOS:
            case = source.analysed(tag_of(process, eta), "L", method)
            widths = source.dial[tag_of(process, eta)]["widths"]
            per_width = case["w2"]["per_width"]
            orders += [o for o, status, s in zip(per_width["order"], per_width["status"], widths) if status == "fit" and s > 0.0]
        numbers.add(name + "Min", fixed(min(orders), 3), file, f"smallest order at a fixed positive width on L, {method}, Wasserstein-2")
        numbers.add(name + "Max", fixed(max(orders), 3), file, f"largest order at a fixed positive width on L, {method}, Wasserstein-2")
    file = "results/order/dial_vp_eta1.json"
    payload = source.dial["vp_eta1"]
    i = payload["budgets"].index(64)
    for method, name in (("lawson-euler-data", "LawsonKL"), ("exponential-euler-data", "ExpEulerKL")):
        case = source.raw("vp_eta1", "L", method)
        for width, label in ((1.0, "Wide"), (0.0, "Point")):
            value = float(case["kl"][i][payload["widths"].index(width)])
            text = "below 1e-20" if abs(value) < 1e-20 else sig(value, 2)
            numbers.add(name + label, text, file, f"Kullback-Leibler divergence at 64 evaluations on L, VP, eta = 1, {method}, s = {width:g}")
    file = "results/order/gaussian_orders.json"
    for method, name in (("lawson-euler-data", "LawsonEulerUsVE"), ("lawson-platen2-data", "LawsonPlatenUsVE")):
        case = source.analysed("ve_eta1", "Us", method)
        numbers.add(name, fixed(case["w2"]["worst"]["order"]), file, f"worst-case Wasserstein-2 order on Us, VE, eta = 1, {method}")


def comparator_numbers(source: Source, numbers: Collected) -> None:
    file = "results/order/gaussian_orders.json"
    rows = source.summary["comparator_condition"]["rows"]
    good = [r["order"] for r in rows if r["ok"]]
    numbers.add("ComparatorEntries", str(len(rows)), file, "entries of the slope condition for the Heun scheme with midpoint noise coefficient")
    numbers.add("ComparatorHold", str(len(good)), file, "entries with an observed order of at least 1.8")
    numbers.add("ComparatorMin", fixed(min(good)), file, "smallest observed order among them")
    numbers.add("ComparatorMax", fixed(max(good)), file, "largest observed order among them")
    file = "results/order/dial_vp_eta1.json"
    payload = source.dial["vp_eta1"]
    case = source.raw("vp_eta1", "Us", "heun-midpoint-noise")
    errors = np.array(case["variance_error"], dtype=float)[:, payload["widths"].index(1.0)]
    change = int(np.nonzero(np.sign(errors[1:]) != np.sign(errors[:-1]))[0][-1])
    after = errors[change + 1:]
    numbers.add("ComparatorSlopes", ", ".join(fixed(float(s)) for s in local_slopes(after)), file, "local slopes after the last sign change, VP, Us, s = 1, variance")
    numbers.add("ComparatorSignFrom", str(payload["budgets"][change]), file, "budget before the last sign change")
    numbers.add("ComparatorSignTo", str(payload["budgets"][change + 1]), file, "budget after the last sign change")
    numbers.add("ComparatorErrorFirst", sig(abs(float(after[0])), 2), file, "size of the error at the first budget after the sign change")
    numbers.add("ComparatorErrorLast", sig(abs(float(after[-1])), 2), file, "size of the error at the largest budget")


def equal_budget(source: Source, numbers: Collected) -> dict:
    """Distance to the target law at time zero: grids graded to zero against the grid L with a stopping time."""
    rows = []
    file = "results/order/gaussian_orders.json"
    chosen = ["euler-maruyama", "exponential-euler-data", "heun", "exponential-midpoint-data"]
    for process in setup.SCHEDULES:
        tag = tag_of(process, 1.0)
        entries = source.summary[tag]["equal_budget"]
        budgets = entries[0]["budgets"]
        compared, ahead = 0, 0
        for method in chosen:
            graded = [e for e in entries if e["method"] == method and e["grid"] in setup.GRADING]
            stopped = [e for e in entries if e["method"] == method and e["grid"].startswith("L")]
            if not graded or not stopped:
                continue
            for i, budget in enumerate(budgets):
                best_graded = min(graded, key=lambda e: e["w2_to_target"][i])
                best_stopped = min(stopped, key=lambda e: e["w2_to_target"][i])
                compared += 1
                ahead += int(best_graded["w2_to_target"][i] < best_stopped["w2_to_target"][i])
                rows.append(
                    [
                        PROCESS_LABEL[process],
                        METHODS[method],
                        str(budget),
                        sig(best_graded["w2_to_target"][i]),
                        f"r = {setup.GRADING[best_graded['grid']]}",
                        sig(best_stopped["w2_to_target"][i]),
                        power(float(best_stopped["grid"].replace("L, end ", ""))),
                    ]
                )
        label = PROCESS_LABEL[process]
        numbers.add(f"EqualRows{label}", str(compared), file, f"rows of the comparison at equal budgets, {label}")
        numbers.add(f"EqualGradedAhead{label}", str(ahead), file, f"of these, with the best graded grid ahead of the best grid L, {label}")
        default = [e for e in entries if e["grid"] == f"L, end {setup.STOPPING_TIME[process]:g}"]
        plateau = min(e["w2_to_target"][-1] for e in default)
        numbers.add("Plateau" + PROCESS_LABEL[process], sig(plateau), file, f"worst-case distance to the target on L with the default stopping time at the largest budget, {process}, eta = 1")
    table = markdown_table(
        "Distance to the target at equal budgets, eta = 1",
        "Largest Wasserstein-2 distance over the data widths between the output and the target law at time zero. "
        "For each budget the table gives the best of the four grids graded to zero and the best of the four grids L with a stopping time.",
        ["process", "method", "budget", "best graded grid", "its exponent", "best grid L", "its stopping time"],
        rows,
    )
    return {"equal_budget": table}


def sharpness(numbers: Collected) -> tuple[dict, dict]:
    """How close the two-sided bound for the deterministic exponential step is to the computed worst case."""
    record, rows = {}, []
    for process, schedule in setup.SCHEDULES.items():
        budgets = [2**k for k in range(3, 15)]
        for grid_name, r in setup.GRADING.items():
            over_lower, under_upper = [], []
            worst_cases, lower_bounds, upper_bounds = [], [], []
            for n in budgets:
                t = setup.grid(grid_name, schedule, n, 0.0)
                rho = np.append(np.exp(-np.asarray(schedule.lam(t[:-1]), dtype=float)), 0.0)
                worst = max(s * (1.0 - closed_forms.deterministic_std_ratio(rho, s)) for s in SHARPNESS_WIDTHS)
                upper = max(closed_forms.deterministic_w2_upper_bound(rho, s) for s in SHARPNESS_WIDTHS)
                lower = closed_forms.LOWER_CONSTANT * rho[-2]
                over_lower.append(worst / lower)
                under_upper.append(upper / worst)
                worst_cases.append(worst)
                lower_bounds.append(max(closed_forms.deterministic_w2_lower_bound(rho, s) for s in SHARPNESS_WIDTHS))
                upper_bounds.append(upper)
            record[f"{process}_{grid_name}"] = {
                "budgets": budgets,
                "worst_over_lower_bound": over_lower,
                "upper_bound_over_worst": under_upper,
                "worst_case": worst_cases,
                "lower_bound_over_widths": lower_bounds,
                "upper_bound_over_widths": upper_bounds,
            }
            start = budgets.index(SHARPNESS_FIRST_BUDGET)
            same_order = r * setup.NOISE_EXPONENT[process] <= 1.0
            rows.append(
                [
                    PROCESS_LABEL[process],
                    f"r = {r}",
                    f"{sig(min(over_lower[start:]))} to {sig(max(over_lower[start:]))}" if same_order else "-",
                    f"{fixed(min(under_upper[start:]))} to {fixed(max(under_upper[start:]))}",
                ]
            )
    uniform = [record[f"{p}_U0"] for p in setup.SCHEDULES]
    start = uniform[0]["budgets"].index(SHARPNESS_FIRST_BUDGET)
    lower = [v for u in uniform for v in u["worst_over_lower_bound"][start:]]
    upper = [v for u in uniform for v in u["upper_bound_over_worst"][start:]]
    for name, values, what in (("SharpLower", lower, "worst case over lower bound"), ("SharpUpper", upper, "upper bound over worst case")):
        numbers.add(name + "Min", fixed(min(values)), "closed form", f"{what}, grid uniform in time to zero, N at least {SHARPNESS_FIRST_BUDGET}, smallest")
        numbers.add(name + "Max", fixed(max(values)), "closed form", f"{what}, grid uniform in time to zero, N at least {SHARPNESS_FIRST_BUDGET}, largest")
    table = markdown_table(
        "The two-sided bound for the deterministic exponential Euler step against the computed worst case",
        f"Range over the budgets from {SHARPNESS_FIRST_BUDGET} to 16384 steps. The worst case is taken over 400 widths between 1e-6 and 1. The lower bound is compared only where r beta is at most one, where it has the order of the worst case.",
        ["process", "grading", "worst case over lower bound", "upper bound over worst case"],
        rows,
    )
    return record, {"bound_sharpness": table}


def point_mass_numbers(source: Source, numbers: Collected) -> None:
    file = "results/order/gaussian_orders.json"
    exact_methods = ("exponential-euler-data", "exponential-midpoint-data")
    rows = [r for p, e in COMBOS for r in source.summary[tag_of(p, e)]["point_mass"] if r["method"] in exact_methods]
    numbers.add("PointMassCases", str(len(rows)), file, "pairs of grid and data-form exponential method at width zero")
    numbers.add("PointMassExact", str(sum(1 for r in rows if r["exact"])), file, "of these, with errors of mean and variance below 1e-12 at every budget")


def mixture_tables(source: Source, numbers: Collected) -> dict:
    tables = {}
    if not source.mixtures:
        return tables
    note = (
        "Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. "
        "An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. "
        "The entry few means that fewer than three budgets have enough trusted errors for a fit."
    )
    grids_present = sorted({row["grid"] for rows in source.mixtures.values() for row in rows}, key=["L", "G4", "G2", "U0", "Us"].index)

    def cell(method, tag, grid, family):
        row = source.mixture_row(tag, grid, method, family)
        if row is None:
            return "-"
        if "order" not in row:
            return "few"
        return fixed(row["order"]) + ("*" if row["verdict"] == "reduced" else "")

    families = (("dial", "M(s)"), ("M-narrow", "M-narrow"))
    for grid in grids_present:
        header = ["method", "p"] + [f"{label}, {combo_label(p, e)}" for _, label in families for p, e in COMBOS]
        columns = [lambda m, t=tag_of(p, e), g=grid, f=family: cell(m, t, g, f) for family, _ in families for p, e in COMBOS]
        tables[f"mixtures_{grid}"] = markdown_table(
            f"Mixtures, grid {grid}: the family M(s) and the target M-narrow", note, header, method_rows(columns)
        )

    file = "results/order/mixture_orders.json"

    def spread(name, what, methods, grids, families=("dial", "M-narrow"), combos=COMBOS):
        orders = []
        for process, eta in combos:
            for grid in grids:
                for method in methods:
                    for family in families:
                        row = source.mixture_row(tag_of(process, eta), grid, method, family)
                        if row is not None and "order" in row:
                            orders.append(row["order"])
        if orders:
            numbers.add(name + "Min", fixed(min(orders)), file, what + ", smallest")
            numbers.add(name + "Max", fixed(max(orders)), file, what + ", largest")

    first = ["euler-maruyama", "exponential-euler-noise", "exponential-euler-data"]
    second = ["heun", "srk2-additive", "heun-midpoint-noise", "exponential-midpoint-noise", "exponential-midpoint-data"]
    spread("MixFirstLG", "first order methods without Lawson schemes on L and G4", first, ["L", "G4"])
    spread("MixSecondLG", "second order methods without Lawson schemes on L and G4", second, ["L", "G4"])
    spread("MixFirstUVP", "first order methods on U0, VP", first, ["U0"], combos=[c for c in COMBOS if c[0] == "vp"])
    spread("MixSecondUVP", "second order methods on U0, VP", second, ["U0"], combos=[c for c in COMBOS if c[0] == "vp"])
    spread("MixAllUVE", "all methods on U0, VE", first + second, ["U0"], combos=[c for c in COMBOS if c[0] == "ve"])
    spread("MixLawsonEulerData", "Lawson-Euler in data form on L", ["lawson-euler-data"], ["L"])
    spread("MixLawsonPlatenData", "Lawson-Platen in data form on L", ["lawson-platen2-data"], ["L"])
    spread("MixFirstGTwo", "first order methods on G2", first, ["G2"])
    spread("MixSecondGTwo", "second order methods on G2", second, ["G2"])
    spread("MixFirstUs", "first order methods without Lawson schemes on Us", first, ["Us"])
    spread("MixSecondUs", "second order methods without Lawson schemes on Us", second, ["Us"])
    spread("MixLawsonEulerDataUs", "Lawson-Euler in data form on Us", ["lawson-euler-data"], ["Us"])
    spread("MixLawsonPlatenDataUs", "Lawson-Platen in data form on Us", ["lawson-platen2-data"], ["Us"])
    spread("MixLawsonNoiseUs", "the two Lawson schemes in noise form on Us", ["lawson-euler-noise", "lawson-platen2-noise"], ["Us"])
    spread("MixLawsonEulerNoise", "Lawson-Euler in noise form on L", ["lawson-euler-noise"], ["L"])
    spread("MixLawsonPlatenNoise", "Lawson-Platen in noise form on L", ["lawson-platen2-noise"], ["L"])
    spread("MixMidpointNarrow","exponential midpoint in data form on M-narrow, L and G4, eta = 0", ["exponential-midpoint-data"], ["L", "G4"], families=("M-narrow",), combos=[c for c in COMBOS if c[1] == 0.0])
    rows = [row for rows in source.mixtures.values() for row in rows]
    numbers.add("MixRows", str(len(rows)), file, "rows of the mixture study (grid, method, family, process, eta)")
    numbers.add("MixKeeps", str(sum(1 for r in rows if r["verdict"] == "keeps")), file, "rows with the verdict keeps")
    numbers.add("MixReduced", str(sum(1 for r in rows if r["verdict"] == "reduced")), file, "rows with the verdict reduced")
    numbers.add("MixFew", str(sum(1 for r in rows if "order" not in r)), file, "rows with too few trusted points")
    if source.cross_check is not None:
        inside = [bool(v) for case in source.cross_check["cases"] for v in case["recursion_inside_interval"]]
        file = "results/order/mixture_monte_carlo.json"
        numbers.add("CrossInside", str(sum(inside)), file, "expectations for which the recursion lies inside the 95 percent Monte Carlo interval")
        numbers.add("CrossTotal", str(len(inside)), file, "expectations compared")
        numbers.add("CrossBatches", str(source.cross_check["batches"]), file, "batches of the cross-check")
        numbers.add("CrossBatchSize", str(source.cross_check["batch_size"]), file, "samples per batch of the cross-check")
    return tables


def order_on_first_range(steps, errors, last_step: int, doublings: int = 5) -> float:
    """Least-squares order on the steps up to last_step, after the last sign change, over the last five doublings."""
    steps = np.asarray(steps, dtype=float)
    errors = np.asarray(errors, dtype=float)
    keep = steps <= last_step
    steps, errors = steps[keep], errors[keep]
    changes = np.nonzero(np.sign(errors[1:]) != np.sign(errors[:-1]))[0]
    start = int(changes[-1]) + 1 if changes.size else 0
    start = max(start, len(steps) - doublings - 1)
    return float(-np.polyfit(np.log(steps[start:]), np.log(np.abs(errors[start:])), 1)[0])


def validation_first_ranges(source: Source, numbers: Collected) -> None:
    """Orders of three checks on the shorter ranges of steps that the validation used at first.

    The ranges were 2^3 to 2^12 steps for the linear problem and 2^3 to 2^8
    steps for the strong errors. On these ranges the three checks lie below
    the threshold, which is why the ranges were extended.
    """
    linear, strong = source.validation / "weak_linear.json", source.validation / "strong.json"
    if not linear.exists() or not strong.exists():
        return
    vp = "variance-preserving"
    for case in read_json(linear)["cases"]:
        if case["method"] == "exponential-midpoint-noise" and case["schedule"] == vp and case["eta"] == 1.0 and max(case["steps"]) >= 2**12:
            order = order_on_first_range(case["steps"], case["variance"]["errors"], 2**12)
            numbers.add("ValidationShortLinear", fixed(order), "results/validation/weak_linear.json", "order of the variance error on 2^3 to 2^12 steps, exponential midpoint in noise form, VP, eta = 1")
    for case in read_json(strong)["cases"]:
        if case["schedule"] != vp:
            continue
        for record in case["methods"]:
            if record["method"] == "lawson-euler-data" and max(record["steps"]) >= 2**8:
                order = order_on_first_range(record["steps"], record["errors"], 2**8)
                name = "ValidationShortStrong" + case["problem"].capitalize()
                numbers.add(name, fixed(order), "results/validation/strong.json", f"strong order on 2^3 to 2^8 steps, Lawson-Euler in data form, VP, {case['problem']} target")


def validation_table(source: Source, numbers: Collected) -> dict:
    parts = []
    totals = {"pass": 0, "fail": 0, "not_assessed": 0}
    for file, label in (
        ("weak_linear.json", "V1, linear equation, exact moments"),
        ("weak_mixture.json", "V2, mixture, largest weak error over the test functions"),
        ("strong.json", "V3, strong error on coupled paths, eta = 1"),
    ):
        path = source.validation / file
        if not path.exists():
            continue
        payload = read_json(path)
        differences = []
        if payload["part"] == "V1":
            records = [case[q] for case in payload["cases"] for q in ("mean", "variance")]
        elif payload["part"] == "V2":
            records = [case["largest_error"] for case in payload["cases"]]
        else:
            records = [m for case in payload["cases"] for m in case["methods"]]
        for record in records:
            if record.get("status") == "pass" and np.isfinite(record["observed_order"]):
                differences.append(record["observed_order"] - record["expected_order"])
        checks = payload["checks"]
        for key in totals:
            totals[key] += checks[key]
        parts.append(
            [
                label,
                str(checks["pass"]),
                str(checks["fail"]),
                str(checks["not_assessed"]),
                f"{min(differences):+.3f}" if differences else "n/a",
                f"{max(differences):+.3f}" if differences else "n/a",
            ]
        )
    validation_first_ranges(source, numbers)
    file = "results/validation"
    numbers.add("ValidationPassed", str(totals["pass"]), file, "validation checks passed")
    numbers.add("ValidationFailed", str(totals["fail"]), file, "validation checks failed")
    numbers.add("ValidationNotAssessed", str(totals["not_assessed"]), file, "validation checks not assessed because the error is at rounding level")
    table = markdown_table(
        "Validation of the integrators on problems with known solutions",
        "A check passes when the observed order is at least the classical order minus 0.2. The last two columns give the smallest and the largest difference between the observed and the classical order among the checks that passed.",
        ["part", "passed", "failed", "not assessed", "smallest difference", "largest difference"],
        parts,
    )
    return {"validation": table}


def flag_counts(source: Source, numbers: Collected) -> None:
    """How many worst-case entries on L and K keep the classical order."""
    file = "results/order/gaussian_orders.json"
    for grid in ("L", "K"):
        entries, keeps = 0, 0
        for process, eta in COMBOS:
            for case in source.summary[tag_of(process, eta)]["dial"]:
                if case["grid"] != grid:
                    continue
                for measure in ("w2", "variance", "kl"):
                    verdict = case[measure]["worst"]["verdict"]
                    if verdict in ("keeps", "reduced"):
                        entries += 1
                        keeps += int(verdict == "keeps")
        numbers.add(f"Entries{grid}", str(entries), file, f"worst-case entries with a fitted order on the grid {grid} (three measures)")
        numbers.add(f"Keeps{grid}", str(keeps), file, f"of these, with the verdict keeps, grid {grid}")
        numbers.add(f"Reduced{grid}", str(entries - keeps), file, f"of these, with the verdict reduced, grid {grid}")


def collect(root: Path, quick: bool = False) -> tuple[dict, dict]:
    """All quoted numbers and all tables, as (payload of order.json, name -> Markdown text)."""
    source = Source(root, quick)
    numbers = Collected()
    tables: dict = {}
    tables.update(order_tables(source))
    uniform_to_zero_numbers(source, numbers)
    preasymptotic_numbers(numbers)
    tables.update(graded_tables(source, numbers))
    tables.update(constant_tables(source, numbers))
    tables.update(stopping_tables(source, numbers))
    lawson_numbers(source, numbers)
    comparator_numbers(source, numbers)
    tables.update(equal_budget(source, numbers))
    record, table = sharpness(numbers)
    tables.update(table)
    point_mass_numbers(source, numbers)
    flag_counts(source, numbers)
    tables.update(mixture_tables(source, numbers))
    tables.update(validation_table(source, numbers))
    payload = {"numbers": numbers.numbers, "bound_sharpness": record}
    return payload, tables


README_BEGIN = "<!-- findings:begin -->"
README_END = "<!-- findings:end -->"


def readme_block(numbers: dict) -> str:
    """The findings of the README, as Markdown, with every number taken from the named numbers."""
    n = {name: entry["text"] for name, entry in numbers.items()}
    decades = round(float(np.log10(setup.STOPPING_TIMES["ve"][0] / setup.STOPPING_TIMES["ve"][-1])))
    lines = [
        "Proved, for a Gaussian target with the exact score:",
        "",
        "- The first order exponential sampler in data-prediction form has a relative error of at most (pi/8) h in the standard deviation for the deterministic equation. "
        "For the reverse stochastic equation its relative error in the variance is at most 2 h. "
        "Here h is the largest step in the logarithmic signal-to-noise ratio. "
        "Both bounds hold for every data width, every stopping time and every forward process.",
        "- On a grid that ends at the data, the largest Wasserstein-2 error of the same deterministic sampler over all data widths lies between two explicit multiples "
        "of the noise-to-signal ratio at the last grid time before the end.",
        "- For two stochastic Lawson schemes in data-prediction form the mean and the variance of the output are derived in closed form when the data are a single point. "
        "The constant of the square root of the Kullback-Leibler divergence is then proportional to the inverse noise level at the stopping time.",
        "",
        "Observed, on exact errors for Gaussian targets with 8 to 16384 score evaluations:",
        "",
        f"- On the grid uniform in the logarithmic signal-to-noise ratio, {n['KeepsL']} of {n['EntriesL']} combinations of method, forward process, amount of noise and error measure "
        "keep the classical order of the method in the worst case over the data width. "
        f"On the polynomial grid, which is uniform in the seventh root of the noise-to-signal ratio, the count is {n['KeepsK']} of {n['EntriesK']}.",
        f"- For the deterministic sampler of the second proved statement, on the grid uniform in time that ends at the data and with at least {SHARPNESS_FIRST_BUDGET} score evaluations, "
        f"the computed worst case is {n['SharpLowerMin']} to {n['SharpLowerMax']} times the proved lower bound. "
        f"The proved upper bound is {n['SharpUpperMin']} to {n['SharpUpperMax']} times the worst case.",
        "- For the Lawson-Euler scheme in data-prediction form and the variance exploding (VE) process, the computed constant of the square root of the Kullback-Leibler divergence "
        f"grows by a factor of {n['LawsonKLGrowthVE']} over {decades} decades of the stopping time.",
        "- On the grid uniform in time that ends at the data, the worst-case order in the Wasserstein-2 distance lies "
        f"between {n['UzeroWtwoVPMin']} and {n['UzeroWtwoVPMax']} for the variance preserving (VP) process and between {n['UzeroWtwoVEMin']} and {n['UzeroWtwoVEMax']} for the VE process, "
        "for every sampler that runs on this grid. "
        f"For the methods of order two and the VP process the worst-case order of the variance lies between {n['UzeroVarSecondVPMin']} and {n['UzeroVarSecondVPMax']}.",
        "- On grids graded toward the data with exponent r, the worst-case order follows the rule min(p, r beta) in the Wasserstein-2 distance "
        f"in {n['GradedWtwoAgree']} of {n['GradedWtwoCases']} cases, and the rule min(p, 2 r beta) in the variance in {n['GradedVarianceAgree']} of {n['GradedVarianceCases']} cases. "
        "Here p is the classical order and beta is the exponent of the noise level in time, one half for VP and one for VE.",
        f"- The validation of the integrators on problems with known solutions has {n['ValidationPassed']} checks passed, {n['ValidationFailed']} failed "
        f"and {n['ValidationNotAssessed']} not assessed because the error is at rounding level.",
    ]
    if "MixRows" in n:
        lines += [
            "",
            "Observed, on one-dimensional mixtures with 8 to 1024 score evaluations, as weak errors of eight test functions:",
            "",
            "- On the grid uniform in the logarithmic signal-to-noise ratio and on the grid graded with exponent 4, the first order methods other than the Lawson schemes "
            f"have observed orders between {n['MixFirstLGMin']} and {n['MixFirstLGMax']}. "
            f"The second order methods other than the Lawson schemes have observed orders between {n['MixSecondLGMin']} and {n['MixSecondLGMax']}, "
            "so their slopes have not settled in this range of budgets.",
            f"- The study has {n['MixRows']} combinations of grid, method, target, forward process and amount of noise. "
            f"Of these, {n['MixKeeps']} keep the classical order, which means that no slope between two successive budgets lies more than 0.2 below it. "
            f"In {n['MixReduced']} combinations one such slope does, and the other {n['MixFew']} have too few budgets for a fit. "
            "These orders hold in the range of budgets tested and are not limits.",
        ]
        if "CrossInside" in n:
            lines.append(
                "- The weak errors on mixtures are computed by a deterministic recursion and not by sampling. "
                f"A check against sampling finds the value of the recursion inside the 95 percent Monte Carlo interval for {n['CrossInside']} of {n['CrossTotal']} expectations."
            )
    return "\n".join(lines) + "\n"


def with_readme_block(text: str, block: str) -> str:
    """The README text with the part between the two markers replaced by the block."""
    start = text.index(README_BEGIN) + len(README_BEGIN)
    end = text.index(README_END)
    return text[:start] + "\n" + block + text[end:]


def main(root: Path, quick: bool = False) -> int:
    out = Path(root) / "results" / "findings" / ("quick" if quick else "")
    payload, tables = collect(root, quick)
    write_json(out / "order.json", payload, digits=6)
    (out / "tables").mkdir(parents=True, exist_ok=True)
    for name, text in tables.items():
        (out / "tables" / f"order_{name}.md").write_text(text, encoding="utf-8", newline="\n")
    print(f"findings: {len(payload['numbers'])} numbers and {len(tables)} tables written under {out.relative_to(root).as_posix()}")
    # Imported here because `findings_grids` takes its helpers from this module.
    from . import findings_grids

    findings_grids.main(root, quick)
    readme = Path(root) / "README.md"
    if not quick and readme.exists():
        text = readme.read_text(encoding="utf-8")
        if README_BEGIN in text and README_END in text:
            readme.write_text(with_readme_block(text, readme_block(payload["numbers"])), encoding="utf-8", newline="\n")
            print("findings: the block of findings in README.md written")
    return 0
