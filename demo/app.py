"""Entry point of the demo: the list of pages and the page "Watch it sample".

Start it with `streamlit run demo/app.py` from the project root, or with
`streamlit run app.py` from this folder.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

# The package lives in `src` next to this folder and is not installed, and the
# modules of the demo live beside this file. Both folders go on the import path
# here, so the demo starts from any working directory.
DEMO_DIR = Path(__file__).resolve().parent
for folder in (DEMO_DIR.parent / "src", DEMO_DIR):
    if str(folder) not in sys.path:
        sys.path.insert(0, str(folder))

import numpy as np
import streamlit as st

import core
import layout
import plots

STEP_CHOICES = (5, 10, 20, 40, 80, 160)
NOISE_CHOICES = {"Stochastic, eta = 1": 1.0, "Deterministic, eta = 0": 0.0}

# Settings of the first view: a run in which the cloud ends wider than the modes.
DEFAULT_METHOD = "Euler-Maruyama"
DEFAULT_STEPS = 20
DEFAULT_GRID = "Uniform in time"
DEFAULT_NOISE = "Stochastic, eta = 1"

# Playback shows at most this many clouds, with this many seconds of pause in total.
PLAY_FRAMES = 41
PLAY_PAUSE_TOTAL = 2.5


@st.cache_data(max_entries=24, show_spinner="Running the sampler")
def cached_run(method_name: str, grid_name: str, n_steps: int, eta: float) -> core.Run:
    return core.run_sampler(method_name, grid_name, n_steps, eta)


@st.cache_data(show_spinner=False)
def cached_density() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    return core.density_on_mesh(core.reference_law(), plots.HALF_WIDTH)


@st.cache_data(max_entries=300, show_spinner=False)
def cached_frame(method_name: str, grid_name: str, n_steps: int, eta: float, step: int) -> bytes:
    """Picture of the cloud after the given step of a run."""
    run = cached_run(method_name, grid_name, n_steps, eta)
    title = f"Step {step} of {n_steps}, time t = {run.grid[step]:.3f}"
    return plots.cloud_png(cached_density(), run.clouds[step], title)


def start_playback(n_steps: int) -> None:
    """Ask the next script run to play the steps and to leave the slider on the final cloud."""
    st.session_state["playing"] = True
    st.session_state["step"] = n_steps


def how_to_use() -> None:
    st.subheader("How to use this demo")
    st.markdown(
        f"""
1. Look at the first run: {DEFAULT_METHOD} with {DEFAULT_STEPS} steps. Press Play to watch the cloud move.
   At the end the cloud is wider than the modes, and the error is well above the sampling noise level.
   The sampling noise level is the error that an exact sample of the same size can show by chance.
2. Halve the number of steps. The cloud spreads further and the error grows.
3. Keep the halved number of steps and switch the sampler to Stochastic Heun.
   It calls the score twice per step, so the cost is the same as in the first run.
   The score is the function that tells each particle in which direction the noised data are more likely.
   The cloud now gathers around the modes and the error drops.
4. Try the other samplers and time grids. Look at whether the cloud is wider or tighter than the modes,
   and compare the error with the sampling noise level.

Every run starts from the same cloud and aims at the same target.
The runs differ only in how accurately the sampler solves its differential equation at the given cost.
"""
    )


def controls() -> tuple[str, str, int, float]:
    """Draw the four controls and return the chosen method, grid, number of steps and eta.

    The controls keep their values for the whole session, so the settings
    are still there when the reader comes back from another page.
    """
    left, right = st.columns(2)
    with left:
        method_name = st.selectbox(
            "Sampler",
            list(core.METHODS),
            index=list(core.METHODS).index(DEFAULT_METHOD),
            key="method",
            persist_state="session",
            help="The numerical method that moves the particles. The Details section below describes each one.",
        )
        grid_name = st.selectbox(
            "Time grid",
            list(core.GRIDS),
            index=list(core.GRIDS).index(DEFAULT_GRID),
            key="grid",
            persist_state="session",
            help="Where the steps are placed in time, between the start (pure noise) and the end (data).",
        )
    with right:
        n_steps = st.select_slider(
            "Number of steps",
            options=STEP_CHOICES,
            value=DEFAULT_STEPS,
            key="steps",
            persist_state="session",
            help="Fewer steps cost fewer score evaluations and usually give a larger error.",
        )
        noise_name = st.radio(
            "Noise during sampling",
            list(NOISE_CHOICES),
            index=list(NOISE_CHOICES).index(DEFAULT_NOISE),
            key="noise",
            persist_state="session",
            horizontal=True,
            help="With eta = 1 the sampler adds noise at every step. With eta = 0 the particles follow smooth paths.",
        )
    return method_name, grid_name, int(n_steps), NOISE_CHOICES[noise_name]


def numbers(run: core.Run) -> None:
    """Show the cost and the error of a run with one line on how to read them."""
    st.metric(
        "Score evaluations",
        run.evaluations,
        help="One score evaluation tells every particle in which direction the noised data are more likely. "
        "In a diffusion model it is one pass through the network, so this number is the cost of the run.",
    )
    st.metric("Error of this run", f"{run.error:.3f}")
    st.metric("Sampling noise level", f"{run.noise_level:.3f}")
    st.caption(
        "The error is the largest difference between the share of particles in a region and the exact "
        "probability of that region. The regions are the four quadrants and a small square around each mode. "
        f"A cloud of {core.N_PARTICLES} exact samples stays below the sampling noise level "
        f"in at least {round(100 * (1 - core.NOISE_LEVEL_RISK))} of 100 draws."
    )
    if run.error > run.noise_level:
        st.markdown(
            "The error is above the noise level, so the sampler itself is off. "
            f"The largest difference is in the {core.REGION_NAMES[run.worst]}."
        )
    else:
        st.markdown(
            "The error is within the noise level. "
            f"With {core.N_PARTICLES} particles this run cannot be told apart from an exact sample."
        )


def details(run: core.Run) -> None:
    forward = core.schedule()
    t_stop = core.stopping_time()
    n = core.N_PARTICLES
    n_regions = len(core.REGION_NAMES)
    risk = core.NOISE_LEVEL_RISK
    centers = ", ".join(f"({a:g}, {b:g})" for a, b in core.MODE_CENTERS)
    weights = ", ".join(f"{w:g}" for w in core.MODE_WEIGHTS)
    with st.expander("Details"):
        st.markdown(
            f"""
##### Target

The target is a mixture of four Gaussian bumps with centers {centers} and weights {weights}.
Each bump has standard deviation {core.MODE_WIDTH:g} in every direction.

##### Forward process

Noise is added to a data point $X_0$ by $X_t = \\alpha(t) X_0 + \\sigma(t) Z$,
where $Z$ is standard normal and $t$ runs from 0 to {forward.T:g}.
The demo uses the variance preserving process, for which $\\alpha(t)^2 + \\sigma(t)^2 = 1$.
Its signal level is $\\alpha(t) = \\exp(-\\tfrac12 \\int_0^t b(u)\\, du)$,
with a noise rate $b(t)$ that grows linearly from {forward.beta_min:g} to {forward.beta_max:g}.
The density of $X_t$ is written $p_t$.
The ratio $\\alpha(t)^2 / \\sigma(t)^2$ is the signal-to-noise ratio.

##### Score

The score is the gradient $\\nabla \\log p_t$.
A diffusion model learns it with a network.
For a Gaussian mixture it is a closed formula, and the demo uses that formula.

##### Sampling equation

With $f(t) = -b(t) / 2$ and $g(t)^2 = b(t)$, the particles follow the equation
"""
        )
        # Three short lines, so that the equation also fits the width of a phone.
        st.latex(
            r"\begin{aligned} dX_t ={} & f(t)\, X_t\, dt \\"
            r" & - \tfrac{1 + \eta^2}{2}\, g(t)^2\, \nabla \log p_t(X_t)\, dt \\"
            r" & + \eta\, g(t)\, dW_t \end{aligned}"
        )
        st.markdown(
            f"""
backward in time, from $t = {forward.T:g}$ to the stopping time $t = {t_stop:g}$.
Here $W$ is a Brownian motion in reversed time.
The particles start as independent draws from $p_t$ at $t = {forward.T:g}$,
which is very close to a standard normal law.
If the equation is solved without error, the particles have the law $p_t$ at every time, for every $\\eta$.
With $\\eta = 0$ the equation is an ordinary differential equation.
With $\\eta = 1$ it is the reverse-time stochastic differential equation.

##### Samplers

- Euler-Maruyama freezes the whole right side at the start of each step. One score evaluation per step.
- Exponential Euler, data form, writes the equation with the data prediction, the mean of $X_0$ given $X_t$.
  It solves the linear part exactly and freezes the data prediction over the step.
  One score evaluation per step.
  With $\\eta = 0$ this is the sampler known as DDIM in the literature on diffusion models.
- Stochastic Heun takes an Euler-Maruyama step as a first guess and then averages the right side
  at the two ends of the step. Two score evaluations per step.
- Exponential midpoint, data form, takes an exponential Euler step to the middle of the step
  and then the full step with the data prediction found there.
  The middle is taken in the logarithm of the signal-to-noise ratio. Two score evaluations per step.

##### Time grids

Every grid starts at $t = {forward.T:g}$ and ends at $t = {t_stop:g}$.

- Uniform in time: equal steps in $t$.
- Uniform in log signal-to-noise ratio: equal steps in $\\log(\\alpha(t) / \\sigma(t))$.
- Polynomial in noise-to-signal ratio: equal steps in the seventh root of $\\sigma(t) / \\alpha(t)$.

##### Error

The sampler stops at $t = {t_stop:g}$, so the final cloud is compared with $p_t$ at that time.
This law is the target scaled by {float(forward.alpha(t_stop)):.4f}
and blurred by a Gaussian of standard deviation {float(forward.sigma(t_stop)):.4f},
which is far less than the width of a mode.
The contour lines show the same law.
The table lists the {n_regions} regions: the four quadrants and a square of half side {core.MODE_WIDTH:g}
around each center.
The exact probability of a region follows from the normal distribution function,
because the two coordinates are independent within each bump.
The error is the largest entry of the last column.
"""
        )
        st.table(
            {
                "Region": [name.capitalize() for name in core.REGION_NAMES],
                "Exact probability": [f"{p:.3f}" for p in run.probabilities],
                "Share of particles": [f"{s:.3f}" for s in run.shares],
                "Difference": [f"{abs(s - p):.3f}" for s, p in zip(run.shares, run.probabilities)],
            }
        )
        st.markdown(
            f"""
##### Sampling noise level

The share of {n} exact samples in a region of probability $p$ is close to normal
with standard deviation $\\sqrt{{p (1 - p) / {n}}}$.
The level shown is $z$ times the largest of these standard deviations over the {n_regions} regions.
Here $z = {core.noise_quantile(n_regions):.2f}$ is the normal quantile
with upper tail probability {risk:g} / {2 * n_regions}.
Each difference then exceeds the level with probability at most {risk:g} / {n_regions}, counting both signs.
As a result, the error of an exact sample exceeds the level with probability at most {risk:g},
up to the normal approximation.

##### Random numbers

One generator with the fixed seed {core.SEED} draws the starting cloud and then the noise of every step.
Every run starts from the same cloud, and repeating a setting gives the same picture.
"""
        )


def watch_it_sample() -> None:
    st.title("Watch it sample")
    st.markdown(
        "A diffusion sampler starts from pure noise and moves it toward the data in a number of steps. "
        f"This page shows a cloud of {core.N_PARTICLES} particles on its way to a target made of four separate bumps, "
        "called modes, and measures how close the cloud gets."
    )
    st.markdown(
        "Choose the sampler, the number of steps, the time grid and the noise. "
        "Then press Play, or drag the slider under the picture."
    )
    how_to_use()

    st.subheader("Run a sampler")
    settings = controls()
    n_steps = settings[2]
    run = cached_run(*settings)

    if st.session_state.get("settings") != settings or "step" not in st.session_state:
        # On the first view and after any change of the settings the picture shows the final cloud.
        st.session_state["settings"] = settings
        st.session_state["step"] = n_steps
    playing = st.session_state.pop("playing", False)

    picture_column, numbers_column = st.columns([5, 3])
    with picture_column:
        picture = st.empty()
        step = st.slider(
            "Step shown",
            min_value=0,
            max_value=n_steps,
            key="step",
            help="Step 0 is the starting noise. The last step is the result of the sampler.",
        )
        picture.image(cached_frame(*settings, 0 if playing else step), width="stretch")
        st.button("Play", on_click=start_playback, args=(n_steps,), help="Show the steps one after another.")
        outside = plots.count_outside(run.clouds[step])
        if outside:
            st.caption(f"{outside} of {core.N_PARTICLES} particles lie outside the picture at this step.")
    with numbers_column:
        numbers(run)

    details(run)
    layout.footer()

    if playing:
        # The frames are drawn last, after the rest of the page is in place.
        frames = np.unique(np.round(np.linspace(0, n_steps, min(n_steps + 1, PLAY_FRAMES))).astype(int))
        pause = PLAY_PAUSE_TOTAL / len(frames)
        for frame in frames:
            picture.image(cached_frame(*settings, int(frame)), width="stretch")
            time.sleep(pause)
        picture.image(cached_frame(*settings, step), width="stretch")


st.set_page_config(page_title="Diffusion samplers as numerical integrators", layout="centered")

# Pages in the order of the menu. The files of the last three are in the folder `views`.
PAGES = [
    st.Page(watch_it_sample, title="Watch it sample", default=True),
    st.Page("views/compare.py", title="Compare methods"),
    st.Page("views/grids.py", title="Time grids"),
    st.Page("views/about.py", title="About"),
]

st.navigation(PAGES, position="top").run()
