"""The page "Compare methods": stored curves of error against cost, and one run of the reader."""

from __future__ import annotations

import streamlit as st

import layout
import plots
import results

NOISE_CHOICES = {"Stochastic, eta = 1": 1.0, "Deterministic, eta = 0": 0.0}

# Settings of the first view: a grid on which narrow data hurt the methods that step in time.
DEFAULT_GRID = "Uniform in time"
DEFAULT_WIDTH = 0.03
DEFAULT_NOISE = "Stochastic, eta = 1"
DEFAULT_OWN_METHOD = "heun"
DEFAULT_OWN_BUDGET = 24

# Smallest and largest cost of the run of the reader, in score evaluations.
OWN_BUDGETS = (4, 512)


def _entries(eta: float, grid_name: str, width: float, shown: tuple[str, ...]) -> list[dict]:
    """The stored curves of the chosen samplers, with the label and the style of each."""
    stored = results.method_curves(eta, grid_name, width)
    entries = []
    for method in shown:
        evaluations, errors = stored[method]
        family, member = results.METHOD_FAMILY[method]
        entries.append(
            {"label": results.METHOD_LABELS[method], "evaluations": evaluations, "errors": errors, "family": family, "member": member}
        )
    return entries


@st.cache_data(max_entries=64, show_spinner=False)
def cached_picture(eta: float, grid_name: str, width: float, shown: tuple[str, ...], own: tuple[str, int]) -> bytes:
    point = results.live_error(own[0], eta, grid_name, width, own[1])
    return plots.curves_png(_entries(eta, grid_name, width, shown), point)


@st.cache_data(max_entries=64, show_spinner=False)
def cached_legend(eta: float, grid_name: str, width: float, shown: tuple[str, ...]) -> bytes:
    return plots.legend_png(_entries(eta, grid_name, width, shown), "your run")


def how_to_read() -> None:
    st.subheader("How to use this page")
    st.markdown(
        f"""
1. Look at the first picture. It uses the grid uniform in time and the data width {DEFAULT_WIDTH:g}.
   Each curve is one sampler, and lower is better.
   The curves of the methods of order two fall more steeply.
2. Set the data width to 0.003. At 64 score evaluations the error of Stochastic Heun grows by more than a factor of ten.
3. Switch the time grid to uniform in log signal-to-noise ratio.
   At 64 score evaluations the error of the same sampler drops by more than a factor of one thousand.
   On this grid it changes by less than a factor of two between the widths 0.03 and 0.003.
4. Choose a sampler and a cost for your own run with the two controls above the picture.
   The black point is computed on the spot, with the same formulas as the stored curves.
"""
    )


def controls() -> tuple[float, str, float]:
    left, right = st.columns(2)
    with left:
        grid_name = st.selectbox(
            "Time grid",
            list(results.GRIDS),
            index=list(results.GRIDS).index(DEFAULT_GRID),
            key="compare_grid",
            persist_state="session",
            help="Where the steps are placed in time, between the start (pure noise) and the end (data).",
        )
        width = st.select_slider(
            "Data width",
            options=sorted(results.WIDTHS),
            value=DEFAULT_WIDTH,
            format_func=lambda value: f"{value:g}",
            key="compare_width",
            persist_state="session",
            help="Standard deviation of the Gaussian target. Narrow data make the end of the run harder.",
        )
    with right:
        noise_name = st.radio(
            "Noise during sampling",
            list(NOISE_CHOICES),
            index=list(NOISE_CHOICES).index(DEFAULT_NOISE),
            key="compare_noise",
            persist_state="session",
            horizontal=True,
            help="With eta = 1 the sampler adds noise at every step. With eta = 0 it does not.",
        )
    return NOISE_CHOICES[noise_name], grid_name, float(width)


def shown_samplers(eta: float, grid_name: str) -> tuple[str, ...]:
    available = results.stored_methods(eta, grid_name)
    shown = st.multiselect(
        "Samplers shown",
        available,
        default=available,
        format_func=results.METHOD_LABELS.get,
        key=f"compare_shown_{eta:g}",
        help="Remove samplers to make the picture easier to read.",
    )
    return tuple(method for method in available if method in shown)


def own_run(eta: float, grid_name: str) -> tuple[str, int]:
    available = results.stored_methods(eta, grid_name)
    left, right = st.columns(2)
    with left:
        method = st.selectbox(
            "Sampler of your run",
            available,
            index=available.index(DEFAULT_OWN_METHOD),
            format_func=results.METHOD_LABELS.get,
            key=f"compare_own_method_{eta:g}",
            help="The sampler of the black point in the picture.",
        )
    with right:
        budget = st.slider(
            "Score evaluations of your run",
            min_value=OWN_BUDGETS[0],
            max_value=OWN_BUDGETS[1],
            value=DEFAULT_OWN_BUDGET,
            step=2,
            key="compare_own_budget",
            persist_state="session",
            help="The cost of your run. A sampler with two score evaluations per step takes half as many steps.",
        )
    return method, int(budget)


def details(eta: float, grid_name: str) -> None:
    forward = results.schedule()
    t_stop = results.stopping_time()
    with st.expander("Details"):
        st.markdown(
            f"""
##### Target and error

The target is one Gaussian in one dimension with mean {results.setup.TARGET_MEAN:g} and the chosen standard deviation.
The forward process is the variance preserving process of the first page.
It runs from $t = 0$ to $t = {forward.T:g}$, and every sampler runs backward to the stopping time $t = {t_stop:g}$.
The score of a Gaussian is a linear function, and every sampler on this page maps a Gaussian law to a Gaussian law.
So the mean and the standard deviation of the output follow from a short recursion, with no particles and no sampling noise.

The error is the Wasserstein-2 distance between the law of the output and the exact law at the stopping time.
For two Gaussian laws with means $m_1, m_2$ and standard deviations $d_1, d_2$ it is
$\\sqrt{{(m_1 - m_2)^2 + (d_1 - d_2)^2}}$.

##### Cost

The cost is the number of score evaluations.
A sampler with one evaluation per step takes as many steps as the cost.
A sampler with two evaluations per step takes half as many steps, rounded down.

##### Curves

The curves are read from the file `results/order/dial_{results.PROCESS}_eta{eta:g}.json` of the repository.
The command `python tasks.py gaussian` writes this file.
The stored costs are the powers of two from 8 to 16384.
Errors above {plots.ERROR_CEILING:g} lie outside the picture.
An error of exactly zero is not drawn, because the vertical axis is logarithmic.

##### Samplers

Samplers of one family share a color.
A solid line is the data form of a sampler, or its only form.
A dashed line is the noise form.
In the family of Stochastic Heun the dashed line is the two-stage Runge-Kutta scheme,
and the dotted line is the Heun scheme with a midpoint noise coefficient.
For $\\eta = 0$ that last scheme equals Stochastic Heun and is left out.

- Euler-Maruyama, Stochastic Heun and the Heun scheme with a midpoint noise coefficient step in the time $t$.
- The two-stage Runge-Kutta scheme steps in the time $\\tau$, the integral of the squared noise coefficient of the forward process.
  In that time the noise coefficient of the sampling equation is constant.
- The exponential samplers solve the linear part of the equation exactly
  and freeze the prediction of the data or of the noise over a step.
- The Lawson schemes remove the linear part by a change of variables and apply a standard method to what remains.

The first paper defines all of them and reports their observed orders.
"""
        )


st.title("Compare methods")
st.markdown(
    "This page compares the samplers at equal cost. "
    "The cost is the number of score evaluations, and the error is known exactly."
)
st.markdown(
    "The target is one Gaussian in one dimension, and its standard deviation is the data width. "
    "For this target the error of every sampler is a formula, so the curves carry no sampling noise."
)
how_to_read()

st.subheader("Error against cost")
chosen_eta, chosen_grid, chosen_width = controls()
own_method, own_budget = own_run(chosen_eta, chosen_grid)
evaluations_used, own_error = results.live_error(own_method, chosen_eta, chosen_grid, chosen_width, own_budget)

# The picture stands above the choice of samplers, which is read first.
picture_area = st.container()
chosen_methods = shown_samplers(chosen_eta, chosen_grid)
with picture_area:
    st.image(
        cached_picture(chosen_eta, chosen_grid, chosen_width, chosen_methods, (own_method, own_budget)),
        width="stretch",
    )
    if own_error > plots.ERROR_CEILING:
        st.caption(f"The error of your run is above {plots.ERROR_CEILING:g}, so the black point lies outside the picture.")
    legend_column, numbers_column = st.columns([3, 2])
    with legend_column:
        st.image(cached_legend(chosen_eta, chosen_grid, chosen_width, chosen_methods), width="stretch")
    with numbers_column:
        st.metric(
            "Score evaluations used by your run",
            evaluations_used,
            help="One score evaluation is one pass through the network of a diffusion model, so this number is the cost.",
        )
        st.metric("Error of your run", f"{own_error:.2g}")
        st.caption(
            "The error is the Wasserstein-2 distance between the law of the output and the exact law. "
            f"Your run uses {results.METHOD_LABELS[own_method]} on the chosen grid."
        )

details(chosen_eta, chosen_grid)
layout.footer()
