"""Drawing for the demo pages.

Figures are built with the object interface of the plotting library and
returned as PNG bytes. No global figure state is used, so several sessions
can draw at once.
"""

from __future__ import annotations

import io

import numpy as np
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.lines import Line2D

# Two colors of a palette built to stay distinct under the common forms of
# color blindness: blue for the target, orange for the particles.
TARGET_COLOR = "#0072B2"
PARTICLE_COLOR = "#E69F00"
GUIDE_COLOR = "#B8B8B8"
TEXT_COLOR = "#333333"

# Contour heights as fractions of the highest value of the density.
CONTOUR_FRACTIONS = (0.02, 0.1, 0.3, 0.6)

# Half width of the square window. Nearly all particles of the starting cloud lie inside.
HALF_WIDTH = 3.0


def count_outside(cloud: np.ndarray, half_width: float = HALF_WIDTH) -> int:
    """Number of particles that the window does not show."""
    return int(np.sum(~np.all(np.abs(cloud) <= half_width, axis=1)))


def cloud_png(
    density: tuple[np.ndarray, np.ndarray, np.ndarray],
    cloud: np.ndarray,
    title: str,
    half_width: float = HALF_WIDTH,
) -> bytes:
    """Contours of the target density with a cloud of particles on top, as a PNG image.

    density: the two axes of a mesh and the density on it, as returned by
        `core.density_on_mesh`.
    cloud: particle positions, shape (n, 2).
    """
    first, second, values = density
    figure = Figure(figsize=(5.0, 5.5), dpi=160, facecolor="white")
    FigureCanvasAgg(figure)
    axes = figure.add_axes((0.11, 0.17, 0.86, 0.86 * 5.0 / 5.5))

    # Thin lines through the origin mark the borders of the four quadrants.
    axes.axhline(0.0, color=GUIDE_COLOR, linewidth=0.6, zorder=1)
    axes.axvline(0.0, color=GUIDE_COLOR, linewidth=0.6, zorder=1)
    axes.scatter(cloud[:, 0], cloud[:, 1], s=7, color=PARTICLE_COLOR, alpha=0.55, linewidths=0, zorder=2)
    axes.contour(
        first,
        second,
        values,
        levels=[fraction * values.max() for fraction in CONTOUR_FRACTIONS],
        colors=TARGET_COLOR,
        linewidths=1.1,
        zorder=3,
    )

    axes.set_xlim(-half_width, half_width)
    axes.set_ylim(-half_width, half_width)
    axes.set_aspect("equal")
    ticks = np.arange(-int(half_width), int(half_width) + 1)
    axes.set_xticks(ticks)
    axes.set_yticks(ticks)
    axes.tick_params(labelsize=11.5, colors=TEXT_COLOR, length=3)
    axes.set_xlabel("x", fontsize=12, color=TEXT_COLOR)
    axes.set_ylabel("y", fontsize=12, color=TEXT_COLOR, rotation=0, labelpad=8)
    for spine in axes.spines.values():
        spine.set_color(GUIDE_COLOR)
    axes.set_title(title, fontsize=12.5, color=TEXT_COLOR, loc="left", pad=8)

    handles = [
        Line2D([], [], color=TARGET_COLOR, linewidth=1.4, label="target density (contour lines)"),
        Line2D([], [], color=PARTICLE_COLOR, marker="o", markersize=5, linestyle="none", label="particles"),
    ]
    figure.legend(
        handles=handles, loc="lower center", ncols=2, frameon=False, fontsize=11.5, labelcolor=TEXT_COLOR,
        bbox_to_anchor=(0.54, 0.01), handletextpad=0.5, columnspacing=1.6,
    )

    buffer = io.BytesIO()
    # A low compression level keeps the time per picture short during playback.
    figure.savefig(buffer, format="png", pil_kwargs={"compress_level": 3})
    return buffer.getvalue()


# One color per family of samplers, from the same palette, with one marker each.
# Inside a family the line style tells the members apart.
FAMILY_COLORS = ("#0072B2", "#E69F00", "#009E73", "#CC79A7", "#D55E00", "#56B4E9")
FAMILY_MARKERS = ("o", "s", "^", "D", "X", "P")
MEMBER_STYLES = ("-", "--", ":")
POINT_COLOR = "#000000"

# Errors above this value lie outside the picture of the comparison.
ERROR_CEILING = 10.0


def _png(figure: Figure) -> bytes:
    buffer = io.BytesIO()
    figure.savefig(buffer, format="png", pil_kwargs={"compress_level": 3})
    return buffer.getvalue()


def _calm(axes) -> None:
    axes.tick_params(labelsize=11, colors=TEXT_COLOR, length=3, which="both")
    for spine in axes.spines.values():
        spine.set_color(GUIDE_COLOR)


def _curve_style(curve: dict) -> dict:
    """Line and marker of one sampler: the family gives color and marker, the place in the family the line."""
    color = FAMILY_COLORS[curve["family"]]
    return {
        "color": color,
        "linestyle": MEMBER_STYLES[curve["member"]],
        "linewidth": 1.5,
        "marker": FAMILY_MARKERS[curve["family"]],
        "markersize": 4.5,
        "markerfacecolor": color if curve["member"] == 0 else "white",
        "markeredgewidth": 1.0,
    }


def _point_style() -> dict:
    return {"marker": "o", "markersize": 9, "color": POINT_COLOR, "markeredgecolor": "white", "markeredgewidth": 1.2, "linestyle": "none"}


def curves_png(curves: list[dict], point: tuple[float, float] | None) -> bytes:
    """Error against cost for several samplers on logarithmic axes, as a PNG image.

    curves: one entry per sampler with the keys `evaluations`, `errors`,
        `family` and `member`; the last two choose color and line style.
    point: cost and error of one extra run, drawn as a black point, or None.

    The picture has no legend. `legend_png` draws it as a picture of its own,
    so that a page can place it beside the curves or below them.
    """
    figure = Figure(figsize=(5.8, 4.4), dpi=160, facecolor="white")
    FigureCanvasAgg(figure)
    axes = figure.add_axes((0.15, 0.15, 0.82, 0.82))

    lowest = ERROR_CEILING
    costs = []
    for curve in curves:
        x = np.asarray(curve["evaluations"], dtype=float)
        y = np.asarray(curve["errors"], dtype=float)
        shown = np.isfinite(y) & (y > 0.0)
        if not np.any(shown):
            continue
        lowest = min(lowest, float(np.min(y[shown])))
        costs += [float(x[shown][0]), float(x[shown][-1])]
        axes.plot(x[shown], y[shown], zorder=3, **_curve_style(curve))
    if point is not None and np.isfinite(point[1]) and point[1] > 0.0:
        lowest = min(lowest, float(point[1]))
        costs.append(float(point[0]))
        axes.plot([point[0]], [point[1]], zorder=5, **_point_style())

    axes.set_xscale("log", base=2)
    axes.set_yscale("log")
    axes.set_ylim(lowest / 2.0, ERROR_CEILING)
    if costs:
        # Ticks at powers of four, written as plain numbers.
        first = int(np.floor(np.log2(min(costs)) / 2.0))
        last = int(np.ceil(np.log2(max(costs)) / 2.0))
        ticks = [4**power for power in range(first, last + 1)]
        axes.set_xticks(ticks)
        axes.set_xticklabels([str(tick) for tick in ticks])
        axes.set_xlim(min(costs) / 1.3, max(costs) * 1.3)
    axes.minorticks_off()
    axes.grid(True, which="major", color="#E6E6E6", linewidth=0.6, zorder=0)
    axes.set_axisbelow(True)
    axes.set_xlabel("score evaluations", fontsize=12, color=TEXT_COLOR)
    axes.set_ylabel("error", fontsize=12, color=TEXT_COLOR)
    _calm(axes)
    return _png(figure)


def legend_png(curves: list[dict], point_label: str | None) -> bytes:
    """The legend of `curves_png` as a PNG image: one row per sampler, in the order of the list.

    curves: entries with the keys `label`, `family` and `member`.
    point_label: name of the black point, or None when no point is drawn.
    """
    rows = len(curves) + (1 if point_label else 0)
    figure = Figure(figsize=(3.3, 0.21 * max(rows, 1) + 0.12), dpi=160, facecolor="white")
    FigureCanvasAgg(figure)
    handles = [Line2D([], [], **_curve_style(curve)) for curve in curves]
    labels = [curve["label"] for curve in curves]
    if point_label:
        handles.append(Line2D([], [], **_point_style()))
        labels.append(point_label)
    figure.legend(
        handles, labels, loc="upper left", ncols=1, frameon=False, fontsize=10, labelcolor=TEXT_COLOR,
        bbox_to_anchor=(0.0, 1.0), handlelength=2.6, handletextpad=0.6, borderaxespad=0.2,
    )
    return _png(figure)


def grids_png(
    points: dict[str, np.ndarray],
    time_ticks: list[tuple[float, str]],
    marked: float | None,
    marked_label: str,
    highlighted: tuple[str, ...] = (),
) -> bytes:
    """Several time grids as rows of points on one axis, as a PNG image.

    points: name of each grid -> its points in the logarithmic
        signal-to-noise ratio, from the noise end to the data end.
    time_ticks: positions on the same axis and their labels as times,
        drawn on the upper edge.
    marked: a position to mark with a vertical line, or None.
    highlighted: names of the rows drawn in the second color.
    """
    names = list(points)
    figure = Figure(figsize=(5.0, 0.62 * len(names) + 1.75), dpi=160, facecolor="white")
    FigureCanvasAgg(figure)
    height = 0.62 * len(names) + 1.75
    axes = figure.add_axes((0.04, 0.95 / height, 0.92, 1.0 - 1.75 / height))

    first = next(iter(points.values()))
    left, right = float(first[0]), float(first[-1])
    if marked is not None:
        axes.axvline(marked, color=GUIDE_COLOR, linewidth=1.0, linestyle="--", zorder=1)
    for row, name in enumerate(names):
        level = len(names) - 1 - row
        color = PARTICLE_COLOR if name in highlighted else TARGET_COLOR
        axes.hlines(level, left, right, color="#E6E6E6", linewidth=0.8, zorder=1)
        # Thinner marks for a grid with many points, so that close points stay apart.
        thickness = 1.6 if len(points[name]) <= 20 else 1.1 if len(points[name]) <= 40 else 0.7
        axes.plot(points[name], np.full(len(points[name]), level), marker="|", markersize=13, markeredgewidth=thickness,
                  linestyle="none", color=color, zorder=3)
        axes.text(left, level + 0.26, name, fontsize=10.5, color=TEXT_COLOR, ha="left", va="bottom")

    span = right - left
    axes.set_xlim(left - 0.02 * span, right + 0.02 * span)
    axes.set_ylim(-0.45, len(names) - 1 + 0.75)
    axes.set_yticks([])
    axes.set_xlabel("logarithm of the signal-to-noise ratio\nnoise on the left, data on the right", fontsize=11, color=TEXT_COLOR)
    _calm(axes)
    for side in ("left", "right"):
        axes.spines[side].set_visible(False)

    upper = axes.secondary_xaxis("top")
    upper.set_xticks([position for position, _ in time_ticks])
    upper.set_xticklabels([label for _, label in time_ticks])
    upper.set_xlabel("time t", fontsize=11, color=TEXT_COLOR)
    _calm(upper)
    if marked is not None:
        # Near an end of the axis the label is aligned to that side, so that it stays inside the picture.
        place = (marked - left) / span
        align = "left" if place < 0.3 else "right" if place > 0.7 else "center"
        axes.text(marked, -0.42, marked_label, fontsize=9.5, color=TEXT_COLOR, ha=align, va="bottom",
                  bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.0}, zorder=4)
    return _png(figure)
