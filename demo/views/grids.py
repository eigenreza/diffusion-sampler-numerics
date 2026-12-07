"""The page "Time grids": usual grids, the closed-form grid and the optimized grid on one axis."""

from __future__ import annotations

import streamlit as st

import layout
import plots
import results

# Settings of the first view: wide data, where the usual grids spend steps far from the place that needs them.
DEFAULT_WIDTH = 0.3
DEFAULT_ETA = 1.0
DEFAULT_BUDGET = 16
WRONG_WIDTH = 0.005

# Times labelled on the upper edge of the picture.
LABELLED_TIMES = (1.0, 0.5, 0.2, 0.1, 0.03, 0.01, 0.001)


@st.cache_data(max_entries=64, show_spinner=False)
def cached_picture(eta: float, width: float, assumed_width: float, budget: int) -> bytes:
    forward = results.schedule()
    ticks = [(float(forward.lam(time)), f"{time:g}") for time in LABELLED_TIMES]
    return plots.grids_png(
        results.grid_points(eta, width, assumed_width, budget),
        ticks,
        results.crossover(width),
        "noise-to-signal ratio = data width",
        highlighted=(results.CLOSED_FORM, results.OPTIMIZED),
    )


def how_to_read() -> None:
    st.subheader("How to use this page")
    st.markdown(
        f"""
1. Look at the first picture. Each row is one time grid with {DEFAULT_BUDGET} steps, and each mark is one grid point.
   The three usual grids put most of their points where the noise-to-signal ratio is above the data width {DEFAULT_WIDTH:g}.
   The two lower grids put most of their points near the dashed line.
2. Read the table. The closed-form grid has less than one fifth of the error of the best usual grid.
3. Switch off "The closed-form grid knows the data width" and build the grid for the width {WRONG_WIDTH:g}.
   Its error becomes about ten times the error of the worst usual grid.
4. Switch the knowledge of the width on again and set the noise during sampling to 0.
   The closed-form grid and the numerically optimized grid now have the same error.
"""
    )


def controls() -> tuple[float, float, float, int]:
    left, right = st.columns(2)
    with left:
        width = st.select_slider(
            "Data width",
            options=results.GRID_WIDTHS,
            value=DEFAULT_WIDTH,
            format_func=lambda value: f"{value:g}",
            key="grids_width",
            persist_state="session",
            help="Standard deviation of the Gaussian target.",
        )
        budget = st.select_slider(
            "Number of steps",
            options=results.GRID_BUDGETS,
            value=DEFAULT_BUDGET,
            key="grids_budget",
            persist_state="session",
            help="The sampler of this page uses one score evaluation per step, so this number is the cost.",
        )
    with right:
        eta = st.select_slider(
            "Noise during sampling, eta",
            options=results.GRID_ETAS,
            value=DEFAULT_ETA,
            format_func=lambda value: f"{value:g}",
            key="grids_eta",
            persist_state="session",
            help="With eta = 1 the sampler adds noise at every step. With eta = 0 it adds none.",
        )
        knows = st.toggle(
            "The closed-form grid knows the data width",
            value=True,
            key="grids_knows",
            persist_state="session",
            help="Switch this off to build the closed-form grid for a width that differs from the data width.",
        )
    assumed_width = float(width)
    if not knows:
        assumed_width = float(
            st.select_slider(
                "Width that the closed-form grid is built for",
                options=results.GRID_WIDTHS,
                value=WRONG_WIDTH,
                format_func=lambda value: f"{value:g}",
                key="grids_assumed",
                persist_state="session",
                help="The closed-form grid is built as if the data had this width.",
            )
        )
    return float(eta), float(width), assumed_width, int(budget)


def error_table(errors: dict[str, float]) -> str:
    """The errors of all grids as a Markdown table."""
    reference = errors[results.OPTIMIZED]
    lines = ["| Time grid | Error | Error divided by the smallest error |", "|:--|--:|--:|"]
    for name, error in errors.items():
        lines.append(f"| {name} | {error:.3g} | {error / reference:.3g} |")
    return "\n".join(lines)


def details(eta: float) -> None:
    forward = results.schedule()
    t_stop = results.stopping_time()
    with st.expander("Details"):
        st.markdown(
            f"""
##### Sampler, target and error

The sampler is the first order exponential sampler in data form.
It solves the linear part of the sampling equation exactly and freezes the prediction of the data over each step.
With $\\eta = 0$ it is the sampler known as DDIM.
The target is one Gaussian in one dimension with mean {results.setup.TARGET_MEAN:g} and the chosen standard deviation $s$.
The forward process is the variance preserving process of the first page.
Every grid starts at $t = {forward.T:g}$ and ends at the stopping time $t = {t_stop:g}$.

The error is the Kullback-Leibler divergence of the law of the output from the exact law at the stopping time.
Both laws are Gaussian, so the error is a formula and carries no sampling noise.

##### The axis

The lower axis is the logarithm of the signal-to-noise ratio, $\\lambda = \\log(\\alpha / \\sigma)$.
Here $\\alpha$ is the factor in front of the data in the forward process and $\\sigma$ is the noise level.
The upper axis gives the time $t$ of the same points.
The dashed line marks the point at which the noise-to-signal ratio $\\sigma / \\alpha$ equals the data width.
It is not drawn when that point lies after the stopping time.

##### The usual grids

- Uniform in time has equal steps in $t$.
- Uniform in log signal-to-noise ratio has equal steps in $\\lambda$.
- Polynomial in noise-to-signal ratio has equal steps in $(\\sigma / \\alpha)^{{1/7}}$.

None of them uses the data width.

##### The closed-form grid

Write $\\rho = \\sigma / \\alpha$ and $\\theta = \\arctan(\\rho / s)$.
The closed-form grid has equal steps in the integral of $\\cos^{{\\eta^2}}\\theta$ over $\\theta$.
For $\\eta = 0$ this is a grid with equal steps in the angle $\\theta$,
and for this sampler and this target it is the grid with the smallest error.
For $\\eta > 0$ the second paper derives it as the best grid to leading order in the step size.
The table shows how close it comes to the numerically optimized grid.
The page computes this grid and its error when you move a control.

##### The numerically optimized grid

A numerical search over all grids with the same number of steps gives this grid.
The search starts from several grids and keeps the best result.
The page does not run the search. It reads the grid and its error from the file `results/grids/grids_{results.PROCESS}.json` of the repository.
The command `python tasks.py grids` writes this file.
The search uses the true data width, so this grid always belongs to the true width.

##### What the page leaves out

The second paper treats targets with several widths, mixtures, samplers of order two and step-size control.
It also reports the cases in which the closed-form grid gives no gain.
"""
        )


st.title("Time grids")
st.markdown(
    "A sampler takes its steps at times fixed before the run, and this list of times is the time grid. "
    "This page shows where five grids put their points and what error each one gives at the same cost."
)
st.markdown(
    "An optimized grid is the grid with the smallest error among all grids with the same number of steps."
)
how_to_read()

st.subheader("Grids on one axis")
chosen_eta, chosen_width, chosen_assumed, chosen_budget = controls()
st.image(cached_picture(chosen_eta, chosen_width, chosen_assumed, chosen_budget), width="stretch")
if chosen_assumed != chosen_width:
    st.caption(
        f"The closed-form grid is built for the width {chosen_assumed:g}. The data have the width {chosen_width:g}. "
        "The numerically optimized grid belongs to the true width."
    )

st.subheader("Error at the same cost")
st.markdown(error_table(results.grid_errors(chosen_eta, chosen_width, chosen_assumed, chosen_budget)))
st.caption(
    "The error is the Kullback-Leibler divergence of the law of the output from the exact law. "
    "The last column divides each error by the error of the numerically optimized grid."
)
st.markdown(
    "The closed-form grid and the numerically optimized grid need the data width. The three usual grids do not. "
    "A closed-form grid built for a wrong width can lose to all of them."
)

details(chosen_eta)
layout.footer()
