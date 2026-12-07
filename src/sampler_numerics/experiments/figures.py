"""Figures from the result files.

Every figure is drawn from numbers stored under `results/` and is saved as a
PNG file without text chunks. The figures of the papers are drawn at the
width of the text with type of the size of the captions, with at most six
series in a panel, and are saved as PDF files as well. Colors name the family
of a method, the line style names its form, and every panel that shows more
than one series has a legend, so no series is told apart by color alone.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from ..reporting import read_json, save_figure  # noqa: E402
from . import setup  # noqa: E402
from .findings import CLASSICAL_ORDER, METHODS  # noqa: E402

INK = "#191919"
SECONDARY = "#666666"
GRID = "#e7e7e7"
AXIS = "#c2c2c2"
BLUE, ORANGE, AQUA, YELLOW, MAGENTA, GREEN, VIOLET, RED = (
    "#257de0",
    "#f47230",
    "#00b894",
    "#f2a600",
    "#ee7fac",
    "#008a17",
    "#6a4ce2",
    "#ec4647",
)

# A figure of a paper is as wide as the text, in inches, and is printed at that width.
WIDTH = 6.3
# Its smallest type has the size of the caption type, in points.
TYPE = 10.0
# Its PNG file has this resolution.
PRINT_DPI = 300
# The type of the overview figures, which are not printed.
SMALL = 8.0

# method name: (color of its family, line style, marker). A solid line is the
# data form or the only form of a method, a dashed line is the noise form.
STYLE = {
    "euler-maruyama": (BLUE, "-", "o"),
    "exponential-euler-noise": (ORANGE, "--", "s"),
    "exponential-euler-data": (ORANGE, "-", "s"),
    "lawson-euler-noise": (AQUA, "--", "^"),
    "lawson-euler-data": (AQUA, "-", "^"),
    "heun": (VIOLET, "-", "D"),
    "srk2-additive": (VIOLET, "--", "v"),
    "heun-midpoint-noise": (VIOLET, ":", "P"),
    "exponential-midpoint-noise": (RED, "--", "X"),
    "exponential-midpoint-data": (RED, "-", "X"),
    "lawson-platen2-noise": (GREEN, "--", "*"),
    "lawson-platen2-data": (GREEN, "-", "*"),
}
GRID_STYLE = {
    "Us": (BLUE, "-", "o", "uniform in $t$"),
    "L": (ORANGE, "-", "s", r"uniform in $\lambda$"),
    "K": (AQUA, "-", "^", "polynomial, exponent 7"),
    "law": (RED, "-", "X", "closed form"),
    "optimised": (INK, "--", "D", "numerical optimum"),
    "tangent-traces": (VIOLET, ":", "v", "tangent family, scale from traces"),
}
# The grids by their symbols in the papers.
GRID_TITLE = {
    "U0": r"$\mathsf{G}_1$: uniform in $t$",
    "G2": r"$\mathsf{G}_2$: graded, $r = 2$",
    "G3": r"$\mathsf{G}_3$: graded, $r = 3$",
    "G4": r"$\mathsf{G}_4$: graded, $r = 4$",
    "Us": r"$\mathsf{U}_\delta$: uniform in $t$, stopped",
    "L": r"$\mathsf{L}$: uniform in $\lambda$",
    "K": r"$\mathsf{K}$: polynomial, exponent 7",
}
MEASURE_TITLE = {"w2": "Wasserstein-2 distance", "variance": "error of the variance", "kl": "Kullback-Leibler divergence"}
MEASURE_SHORT = {"w2": "$W_2$ error", "variance": "error of the variance"}
ORDER_WORD = {1: "one", 2: "two"}


def method_label(name: str) -> str:
    """The name of a method as in the tables, with the time variable set as a symbol."""
    return METHODS[name].replace("in tau", r"in $\tau$")


def target_label(name: str) -> str:
    """The name of a target, with a Gaussian target G(s) set as in the text."""
    return f"${name}$" if name.startswith("G(") else name


def _style(axis, size: float = SMALL):
    axis.set_facecolor("white")
    axis.grid(True, which="major", color=GRID, linewidth=0.6)
    axis.set_axisbelow(True)
    for side in ("top", "right"):
        axis.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        axis.spines[side].set_color(AXIS)
    axis.tick_params(colors=SECONDARY, labelsize=size, length=3, color=AXIS)
    axis.title.set_color(INK)
    axis.xaxis.label.set_color(SECONDARY)
    axis.yaxis.label.set_color(SECONDARY)


def _reference_slopes(axis, budgets, level, orders=(1, 2), size: float = SMALL - 1.0):
    n = np.array([budgets[0], budgets[-1]], dtype=float)
    for p in orders:
        axis.loglog(n, level * (n / n[0]) ** (-p), color=AXIS, linewidth=1.0, linestyle="-", zorder=1)
        axis.annotate(f"slope {p:g}", (n[-1], level * (n[-1] / n[0]) ** (-p)), textcoords="offset points", xytext=(-4, 4), ha="right", fontsize=size, color=SECONDARY)


def _slope_note(axis, slope: float):
    """Say in the upper right corner of a panel of a figure of a paper which slope its gray line has."""
    axis.text(0.97, 0.96, f"gray: slope {slope:g}", transform=axis.transAxes, ha="right", va="top", fontsize=TYPE, color=SECONDARY)


def _legend(figure, handles, labels, columns=4):
    figure.legend(handles, labels, loc="lower center", ncol=columns, frameon=False, fontsize=SMALL, labelcolor=INK)


def _legend_below(figure, handles, labels, columns=2):
    """The legend of a figure of a paper, below the panels. The figure must have the constrained layout."""
    figure.legend(handles, labels, loc="outside lower center", ncol=columns, frameon=False, fontsize=TYPE, labelcolor=INK)


def worst_case(summary: dict, process: str, measure: str, grid_names, path: Path, etas=None, slopes=None, ceiling=None):
    """Overview: worst error over the dial against the number of score evaluations, one panel per grid and eta.

    Every method is drawn in every panel, so this figure is meant for the
    screen and not for print.
    slopes: for a grid name, the slopes of the gray guide lines; one and two by default.
    ceiling: if given, the upper end of the vertical axis. Errors above it lie
    outside the frame. They occur at the smallest budgets for steps beyond the
    stability limit.
    """
    etas = list(setup.ETAS) if etas is None else list(etas)
    slopes = {} if slopes is None else slopes
    height = 2.5 * len(etas) + (1.6 if len(grid_names) < 4 else 1.1)
    figure, axes = plt.subplots(len(etas), len(grid_names), figsize=(max(7.4, 3.1 * len(grid_names)), height), sharex=True, sharey=True, squeeze=False)
    entries: dict = {}
    for row, eta in enumerate(etas):
        block = summary[f"{process}_eta{eta:g}"]
        budgets = block["budgets"]
        for column, grid_name in enumerate(grid_names):
            axis = axes[row][column]
            _style(axis)
            top = 0.0
            for case in block["dial"]:
                if case["grid"] != grid_name or "worst" not in case[measure]:
                    continue
                error = np.array(case[measure]["worst"]["worst_error"], dtype=float)
                shown = np.where(error > 1e-15, error, np.nan)
                color, dash, marker = STYLE[case["method"]]
                label = method_label(case["method"])
                (line,) = axis.loglog(budgets, shown, color=color, linestyle=dash, marker=marker, markersize=3.5, linewidth=1.6, label=label)
                entries[label] = line
                if np.any(np.isfinite(shown)):
                    top = max(top, float(np.nanmax(shown)))
            if ceiling is not None:
                top = min(top, ceiling / 3.0)
            if top > 0.0:
                _reference_slopes(axis, budgets, top, slopes.get(grid_name, (1, 2)))
            if row == 0:
                axis.set_title(GRID_TITLE[grid_name], fontsize=SMALL + 1.0)
            if row == len(etas) - 1:
                axis.set_xlabel("score evaluations $N$", fontsize=SMALL)
            if column == 0:
                axis.set_ylabel(f"$\\eta = {eta:g}$\nworst {MEASURE_TITLE[measure]}", fontsize=SMALL)
    if ceiling is not None:
        axes[0][0].set_ylim(top=ceiling)
    figure.suptitle(f"Worst case over the data width, {process.upper()} process", fontsize=SMALL + 2.0, color=INK)
    columns = 4 if len(grid_names) >= 4 else 3
    rows = int(np.ceil(len(entries) / columns))
    _legend(figure, list(entries.values()), list(entries.keys()), columns=columns)
    bottom = (0.12 + 0.17 * rows) / height
    figure.tight_layout(rect=(0, bottom, 1, 0.96))
    save_figure(figure, path)
    plt.close(figure)


def worst_case_by_order(summary: dict, process: str, measure: str, eta: float, path: Path, ceiling: float):
    """Worst error over the dial against the number of score evaluations, with at most six methods in a panel.

    The rows are the classical orders one and two. The first column is the
    grid uniform in lambda without the Lawson schemes, the second the same grid
    with the Lawson schemes only, and the third the grid uniform in t that ends
    at the data, on which the Lawson schemes are not run. The gray line of a
    panel has the classical order as its slope on the grid uniform in lambda,
    and the exponent of the noise level on the grid that ends at the data.
    Errors above `ceiling` lie outside the frame.
    """
    block = summary[f"{process}_eta{eta:g}"]
    budgets = block["budgets"]
    errors = {(case["grid"], case["method"]): np.array(case[measure]["worst"]["worst_error"], dtype=float) for case in block["dial"] if "worst" in case[measure]}
    columns = (
        ("L", False, r"grid $\mathsf{L}$"),
        ("L", True, r"grid $\mathsf{L}$, Lawson"),
        ("U0", False, r"grid $\mathsf{G}_1$"),
    )
    figure, axes = plt.subplots(2, len(columns), figsize=(WIDTH, 5.7), sharex=True, sharey=True, squeeze=False, layout="constrained")
    entries: dict = {}
    for row, order in enumerate((1, 2)):
        for column, (grid_name, lawson, title) in enumerate(columns):
            axis = axes[row][column]
            _style(axis, TYPE)
            top = 0.0
            for method in METHODS:
                if CLASSICAL_ORDER[method] != order or method.startswith("lawson") != lawson or (grid_name, method) not in errors:
                    continue
                error = errors[(grid_name, method)]
                shown = np.where(error > 1e-15, error, np.nan)
                color, dash, marker = STYLE[method]
                (line,) = axis.loglog(budgets, shown, color=color, linestyle=dash, marker=marker, markersize=3.5, linewidth=1.4)
                entries[method] = line
                if np.any(np.isfinite(shown)):
                    top = max(top, float(np.nanmax(shown)))
            top = min(top, ceiling / 3.0)
            if top > 0.0:
                slope = setup.NOISE_EXPONENT[process] if grid_name == "U0" else order
                n = np.array([budgets[0], budgets[-1]], dtype=float)
                axis.loglog(n, top * (n / n[0]) ** (-slope), color=AXIS, linewidth=1.0, zorder=1)
                _slope_note(axis, slope)
            if row == 0:
                axis.set_title(title, fontsize=TYPE)
            else:
                axis.set_xlabel("score evaluations $N$", fontsize=TYPE)
        axes[row][0].set_ylabel(f"order {ORDER_WORD[order]}\nworst-case {MEASURE_SHORT[measure]}", fontsize=TYPE)
    axes[0][0].set_ylim(top=ceiling)
    shown_methods = [method for method in METHODS if method in entries]
    _legend_below(figure, [entries[method] for method in shown_methods], [method_label(method) for method in shown_methods])
    save_figure(figure, path, dpi=PRINT_DPI, vector=True)
    plt.close(figure)


def two_sided_bound(record: dict, path: Path):
    """The worst-case error of the deterministic first order exponential step between its lower and its upper bound."""
    figure, axes = plt.subplots(1, 2, figsize=(WIDTH, 3.5), sharex=True, squeeze=False, layout="constrained")
    entries: dict = {}
    for axis, process in zip(axes[0], setup.SCHEDULES):
        _style(axis, TYPE)
        entry = record[f"{process}_U0"]
        n = np.array(entry["budgets"], dtype=float)
        color, dash, marker = STYLE["exponential-euler-data"]
        series = (
            ("upper bound", entry["upper_bound_over_widths"], dict(color=INK, linestyle="--", linewidth=1.3)),
            ("worst case over the data widths", entry["worst_case"], dict(color=color, linestyle=dash, marker=marker, markersize=3.5, linewidth=1.6)),
            ("lower bound", entry["lower_bound_over_widths"], dict(color=INK, linestyle=":", linewidth=1.6)),
        )
        for label, values, look in series:
            (line,) = axis.loglog(n, np.array(values, dtype=float), label=label, **look)
            entries[label] = line
        beta = setup.NOISE_EXPONENT[process]
        level = 6.0 * float(entry["upper_bound_over_widths"][0])
        axis.loglog(n[[0, -1]], level * (n[[0, -1]] / n[0]) ** (-beta), color=AXIS, linewidth=1.0, zorder=1)
        _slope_note(axis, beta)
        axis.set_title(f"{process.upper()} process", fontsize=TYPE)
        axis.set_xlabel("number of steps $n$", fontsize=TYPE)
    axes[0][0].set_ylabel(MEASURE_TITLE["w2"], fontsize=TYPE)
    _legend_below(figure, list(entries.values()), list(entries.keys()), columns=3)
    save_figure(figure, path, dpi=PRINT_DPI, vector=True)
    plt.close(figure)


# Observed orders above this value are drawn at it.
ORDER_CAP = 3.4


def order_against_grading(summary: dict, path: Path):
    """Observed worst-case order on the grids graded to zero against the grading exponent, with the rule.

    The rows are the two measures. The columns are the two forward processes,
    each with one panel for the methods of classical order one and one for
    those of order two, so that a panel has at most six methods. The gray line
    of a panel is the rule for its classical order.
    """
    figure, axes = plt.subplots(2, 4, figsize=(WIDTH, 5.4), sharex=True, sharey=True, squeeze=False, layout="constrained")
    entries: dict = {}
    r = np.linspace(1.0, 4.0, 61)
    for row, measure in enumerate(("w2", "variance")):
        factor = 1.0 if measure == "w2" else 2.0
        column = 0
        for process in setup.SCHEDULES:
            beta = setup.NOISE_EXPONENT[process]
            observed = [entry for entry in summary[f"{process}_eta1"]["graded_rule"] if entry["measure"] == measure and np.isfinite(entry["observed"])]
            for order in (1, 2):
                axis = axes[row][column]
                column += 1
                _style(axis, TYPE)
                (entries["rule"],) = axis.plot(r, np.minimum(order, factor * r * beta), color=SECONDARY, linewidth=1.2, zorder=1)
                methods = [method for method in METHODS if CLASSICAL_ORDER[method] == order and any(entry["method"] == method for entry in observed)]
                for entry in observed:
                    if entry["method"] not in methods:
                        continue
                    color, dash, marker = STYLE[entry["method"]]
                    # Filled markers: solid-line methods. Open markers: the other form of the same family.
                    # A small shift along r keeps markers of equal order apart.
                    shift = 0.11 * (methods.index(entry["method"]) - (len(methods) - 1) / 2.0)
                    face = color if dash == "-" else "white"
                    entries[entry["method"]] = axis.scatter(
                        setup.GRADING[entry["grid"]] + shift, min(entry["observed"], ORDER_CAP), facecolor=face, edgecolor=color, marker=marker, s=26, linewidth=1.0, zorder=3
                    )
                if row == 0:
                    axis.set_title(f"{process.upper()}, $p = {order}$", fontsize=TYPE)
                else:
                    axis.set_xlabel("exponent $r$", fontsize=TYPE)
                axis.set_xticks([1, 2, 3, 4])
                axis.set_xlim(0.5, 4.5)
        axes[row][0].set_ylabel("worst-case order,\n" + ("$W_2$" if measure == "w2" else "variance"), fontsize=TYPE)
    axes[0][0].set_ylim(0.3, 3.6)
    shown_methods = [method for method in METHODS if method in entries]
    handles = [entries[method] for method in shown_methods] + [entries["rule"]]
    labels = [method_label(method) for method in shown_methods] + ["rule for the order $p$ of the panel"]
    _legend_below(figure, handles, labels)
    save_figure(figure, path, dpi=PRINT_DPI, vector=True)
    plt.close(figure)


def grid_points(cases: list[dict], process: str, eta: float, budget: int, path: Path):
    """Where each grid puts its points, in lambda, for the two fitting targets."""
    schedule = setup.SCHEDULES[process]
    t_end = setup.STOPPING_TIME[process]
    chosen = [c for c in cases if c["process"] == process and c["method"] == "exp-euler-data" and c["eta"] == eta and c["objective"] == "kl" and c["role"] == "fitting"]
    figure, axes = plt.subplots(len(chosen), 1, figsize=(WIDTH, 2.0 * len(chosen) + 0.5), sharex=True, squeeze=False, layout="constrained")
    for axis, case in zip(axes[:, 0], chosen):
        _style(axis, TYPE)
        found = case["optimised"][str(budget)]
        lam_start = float(schedule.lam(schedule.T))
        rows = [
            (GRID_STYLE["Us"][3], schedule.lam(setup.grid("Us", schedule, budget, t_end)), BLUE),
            (GRID_STYLE["L"][3], schedule.lam(setup.grid("L", schedule, budget, t_end)), ORANGE),
            (GRID_STYLE["K"][3], schedule.lam(setup.grid("K", schedule, budget, t_end)), AQUA),
            (GRID_STYLE["law"][3], lam_start + np.concatenate([[0.0], np.cumsum(found["law_steps"])]), RED),
            (GRID_STYLE["optimised"][3], lam_start + np.concatenate([[0.0], np.cumsum(found["steps"])]), INK),
        ]
        for level, (label, lam, color) in enumerate(rows):
            axis.plot(lam, np.full(len(lam), level), linestyle="none", marker="|", markersize=11, markeredgewidth=1.6, color=color)
        scale = float(np.sqrt(case["variances"][0]))
        axis.axvline(-np.log(scale), color=AXIS, linewidth=1.0, zorder=1)
        axis.annotate(r"$\rho = s$", (-np.log(scale), len(rows) - 0.45), textcoords="offset points", xytext=(4, 0), fontsize=TYPE, color=SECONDARY)
        axis.set_yticks(range(len(rows)))
        axis.set_yticklabels([row[0] for row in rows], fontsize=TYPE, color=INK)
        axis.set_ylim(-0.6, len(rows) - 0.1)
        axis.set_title(f"target {target_label(case['target'])}", fontsize=TYPE)
    axes[-1][0].set_xlabel(r"$\lambda = \log(\alpha/\sigma)$, from the noise end to the data end", fontsize=TYPE)
    save_figure(figure, path, dpi=PRINT_DPI, vector=True)
    plt.close(figure)


def grid_errors(cases: list[dict], process: str, method: str, eta: float, objective: str, path: Path):
    """Error of each grid against the number of score evaluations, one panel per held-out target."""
    chosen = [c for c in cases if c["process"] == process and c["method"] == method and c["eta"] == eta and c["objective"] == objective and c["role"] == "held-out"]
    columns = 3
    rows = int(np.ceil(len(chosen) / columns))
    figure, axes = plt.subplots(rows, columns, figsize=(WIDTH, 2.3 * rows + 0.9), sharex=True, squeeze=False, layout="constrained")
    entries: dict = {}
    for axis, case in zip(axes.ravel(), chosen):
        _style(axis, TYPE)
        budgets = case["budgets"]
        for name, (color, dash, marker, label) in GRID_STYLE.items():
            if name not in case["errors"]:
                continue
            values = np.array(case["errors"][name], dtype=float)
            values = values if objective == "kl" else np.sqrt(values)
            (line,) = axis.loglog(budgets, values, color=color, linestyle=dash, marker=marker, markersize=3.0, linewidth=1.4, label=label)
            entries[label] = line
        axis.set_title(f"target {target_label(case['target'])}", fontsize=TYPE)
    for axis in axes[-1]:
        axis.set_xlabel("score evaluations $N$", fontsize=TYPE)
    for axis in axes[:, 0]:
        axis.set_ylabel(MEASURE_TITLE[objective], fontsize=TYPE)
    for axis in axes.ravel()[len(chosen):]:
        axis.set_visible(False)
    _legend_below(figure, list(entries.values()), list(entries.keys()), columns=2)
    save_figure(figure, path, dpi=PRINT_DPI, vector=True)
    plt.close(figure)


def main(root: Path, quick: bool = False) -> int:
    results = Path(root) / "results"
    figures = Path(root) / "figures"
    if quick:
        figures = figures / "quick"
    order_results = results / "order" / ("quick" if quick else "")
    grid_results = results / "grids" / ("quick" if quick else "")
    written = 0
    if (order_results / "gaussian_orders.json").exists():
        summary = read_json(order_results / "gaussian_orders.json")
        for process in setup.SCHEDULES:
            for eta in setup.ETAS:
                tag = f"{process}_eta{eta:g}"
                summary[tag]["budgets"] = read_json(order_results / f"dial_{tag}.json")["budgets"]
            for measure in ("w2", "variance"):
                worst_case(summary, process, measure, ["U0", "G2", "G4", "L"], figures / f"order_worst_case_{measure}_{process}.png")
                written += 1
        worst_case_by_order(summary, "vp", "w2", 1.0, figures / "order_worst_case.png", ceiling=30.0)
        order_against_grading(summary, figures / "order_against_grading.png")
        written += 2
    findings_file = results / "findings" / ("quick" if quick else "") / "order.json"
    if findings_file.exists():
        two_sided_bound(read_json(findings_file)["bound_sharpness"], figures / "order_two_sided_bound.png")
        written += 1
    if (grid_results / "grids_vp.json").exists():
        cases = []
        for process in setup.SCHEDULES:
            cases += read_json(grid_results / f"grids_{process}.json")["cases"]
        budget = 16
        for process in setup.SCHEDULES:
            for eta in (0.0, 1.0):
                grid_points(cases, process, eta, budget, figures / f"grid_points_{process}_eta{eta:g}.png")
                grid_errors(cases, process, "exp-euler-data", eta, "kl", figures / f"grid_errors_{process}_eta{eta:g}.png")
                written += 2
    print(f"figures: {written} written under {figures.relative_to(root).as_posix()}")
    return 0
