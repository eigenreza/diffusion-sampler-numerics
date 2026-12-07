"""The sampling equation of a diffusion model with an exact score.

For a forward process dX = f X dt + g dW with marginal densities p_t, the
family of equations

    dX = [ f(t) X - (1 + eta^2) / 2 * g(t)^2 * score(X, t) ] dt + eta g(t) dW

run backward in t from the noise end to the data end has the marginals p_t
for every eta >= 0. The value eta = 0 gives the probability-flow ODE and
eta = 1 the reverse-time SDE of Anderson (1982).

The drift is semi-linear in two ways, which differ in what is called the
linear part. Write c = 1 + eta^2 and lambda = log(alpha / sigma).

Noise-prediction form, with eps = -sigma * score:

    drift = (d log alpha / dt) X + c g^2 / (2 sigma) * eps(X, t).

Data-prediction form, with x0 = (X + sigma^2 * score) / alpha:

    drift = (d log alpha / dt - c d lambda / dt) X - c g^2 alpha / (2 sigma^2) * x0(X, t).

In the variables z = X / alpha and lambda the two forms read

    noise:  dz = -c exp(-lambda) eps d lambda               + sqrt(2) eta exp(-lambda) dB,
    data:   dz = [ -c z + c x0 ] d lambda                   + sqrt(2) eta exp(-lambda) dB,

so the data-prediction form has the constant linear part -c in the time
variable lambda, and the noise-prediction form has no linear part there.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np

from .targets import DiffusedTarget

PREDICTIONS = ("noise", "data")


@dataclass
class ReverseProblem:
    """Sampling equation for a mixture target, with a count of score evaluations.

    diffused: the target and its forward process.
    eta: noise level of the sampling equation (0 for the ODE, 1 for the reverse SDE).
    """

    diffused: DiffusedTarget
    eta: float = 1.0
    evaluations: int = field(default=0, init=False)

    @property
    def schedule(self):
        return self.diffused.schedule

    @property
    def c(self) -> float:
        return 1.0 + self.eta**2

    # ----- evaluations of the exact score, each counted once ----------------

    def score(self, t: float, x: np.ndarray) -> np.ndarray:
        self.evaluations += 1
        return self.diffused.score(x, t)

    def model(self, t: float, x: np.ndarray, prediction: str) -> np.ndarray:
        """Noise prediction eps(x, t) or data prediction x0(x, t)."""
        sigma = float(self.schedule.sigma(t))
        score = self.score(t, x)
        if prediction == "noise":
            return -sigma * score
        if prediction == "data":
            return (x + sigma**2 * score) / float(self.schedule.alpha(t))
        raise ValueError(f"prediction must be one of {PREDICTIONS}")

    # ----- the equation in the time t of the forward process ----------------

    def drift(self, t: float, x: np.ndarray) -> np.ndarray:
        """Full drift f x - c / 2 * g^2 * score."""
        s = self.schedule
        return float(s.f(t)) * x - 0.5 * self.c * float(s.g2(t)) * self.score(t, x)

    def diffusion(self, t: float) -> float:
        return self.eta * float(np.sqrt(self.schedule.g2(t)))

    def drift_per_noise(self, t: float, x: np.ndarray) -> np.ndarray:
        """Drift divided by g^2, which is the drift in the time tau, the integral of g^2.

        It equals (f / g^2) x - c / 2 * score and stays finite where g vanishes.
        """
        return float(self.schedule.f_over_g2(t)) * x - 0.5 * self.c * self.score(t, x)

    def linear_rate(self, t: float, prediction: str) -> float:
        """Coefficient a(t) of the linear part a(t) X of the drift in the chosen form."""
        s = self.schedule
        f, g2 = float(s.f(t)), float(s.g2(t))
        if prediction == "noise":
            return f
        return f + 0.5 * self.c * g2 / float(s.sigma(t)) ** 2

    def remainder(self, t: float, x: np.ndarray, prediction: str) -> np.ndarray:
        """Drift minus its linear part in the chosen form."""
        s = self.schedule
        g2, sigma = float(s.g2(t)), float(s.sigma(t))
        if prediction == "noise":
            return 0.5 * self.c * g2 / sigma * self.model(t, x, "noise")
        return -0.5 * self.c * g2 * float(s.alpha(t)) / sigma**2 * self.model(t, x, "data")

    # ----- exact pieces of one step from t_a down to t_b ---------------------

    def step_size(self, t_a: float, t_b: float) -> float:
        """h = lambda(t_b) - lambda(t_a), positive for a step toward the data end."""
        return float(self.schedule.lam(t_b) - self.schedule.lam(t_a))

    def propagator(self, t_a: float, t_b: float, prediction: str) -> float:
        """exp of the integral of the linear rate from t_a to t_b."""
        s = self.schedule
        ratio = float(s.alpha(t_b) / s.alpha(t_a))
        if prediction == "noise":
            return ratio
        return ratio * float(np.exp(-self.c * self.step_size(t_a, t_b)))

    def model_weight(self, t_a: float, t_b: float, prediction: str) -> float:
        """Integral over the step of propagator(t, t_b) times the coefficient of the model output.

        This is the weight of a model output frozen over the step, in the
        exact variation-of-constants formula.
        """
        s = self.schedule
        if prediction == "noise":
            return -self.c * self._noise_form_ratio(t_a, t_b, 1)
        return -float(s.alpha(t_b)) * float(np.expm1(-self.c * self.step_size(t_a, t_b)))

    def noise_std(self, t_a: float, t_b: float, prediction: str) -> float:
        """Standard deviation of the stochastic integral of propagator(t, t_b) eta g dW over the step."""
        s = self.schedule
        if prediction == "noise":
            return self.eta * float(np.sqrt(max(self._noise_form_ratio(t_a, t_b, 2), 0.0)))
        return float(s.sigma(t_b)) * float(np.sqrt(-np.expm1(-2.0 * self.eta**2 * self.step_size(t_a, t_b))))

    def _noise_form_ratio(self, t_a: float, t_b: float, power: int) -> float:
        """sigma_b^p (exp(p h) - 1), written so that it stays finite when sigma_b = 0."""
        s = self.schedule
        carried = float(s.alpha(t_b) * s.sigma(t_a) / s.alpha(t_a))
        return carried**power - float(s.sigma(t_b)) ** power
