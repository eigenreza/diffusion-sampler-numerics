"""The page "About": what the project studies and where to read more."""

from __future__ import annotations

import streamlit as st

import layout
import links

st.title("About")
st.markdown("This page says what the project studies and links to the two papers and to the code.")

st.subheader("What the project studies")
st.markdown(
    """
A diffusion sampler turns noise into data by integrating a differential equation backward in time,
and this project treats it as a numerical integrator.
For data that follow a Gaussian mixture the score is known exactly,
so the error of each method can be measured without a trained network.
The first paper asks which methods and time grids keep their order of convergence near the data end,
as the data get narrow and the stopping time gets small.
The second paper derives time grids for a fixed number of score evaluations
and compares them with step-size control.
"""
)
st.caption(
    "The score is the gradient of the logarithm of the density of the noised data. "
    "A score evaluation is one call of the score and is the unit of cost. "
    "The order of convergence is the rate at which the error falls as the steps shrink. "
    "The data end is the end of the integration, where almost no noise is left, "
    "and the stopping time is the small positive time at which the sampler stops. "
    "A time grid is the list of times at which the sampler takes its steps. "
    "Step-size control chooses each step during the run from an estimate of the error."
)

st.subheader("Papers")
st.markdown(
    f"""
- [{links.PAPER_ORDER_TITLE}]({links.PAPER_ORDER_URL})
- [{links.PAPER_GRIDS_TITLE}]({links.PAPER_GRIDS_URL})
"""
)

layout.footer()
