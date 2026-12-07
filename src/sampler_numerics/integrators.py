"""One-step integrators for the sampling equation.

Every method has the same interface. A step takes the problem, the two ends
t_a > t_b of the step in the time of the forward process, the current state
x of shape (n, d), and an array xi of shape (J, n, d) of independent standard
normal variables, where J is the number of normal inputs the method uses per
step. It returns the state at t_b. Randomness enters through xi only, so the
same step can be driven by sampled noise, by quadrature nodes, or by unit
vectors when the step is affine and its coefficients are wanted.

Notation in the formulas: D = t_a - t_b > 0 is the step in t, F the drift,
G = eta g the diffusion coefficient, h = lambda(t_b) - lambda(t_a) > 0 the
step in the half log signal-to-noise ratio, c = 1 + eta^2, and
rho = sigma / alpha = exp(-lambda).

Sources are cited by key. The keys are listed in `docs/references.md`.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np

from .problems import ReverseProblem

NoiseSource = Callable[[int, int, tuple], np.ndarray]
NoisePart = tuple[float, float, Callable[[np.ndarray], np.ndarray]]


def _ones(t):
    return np.ones_like(np.asarray(t, dtype=float))


class Method:
    """Interface of a one-step method.

    order: classical weak order of the method for a smooth problem.
    noise_inputs: number J of standard normal inputs per step.
    evaluations_per_step: score evaluations in a full step.
    """

    name: str = "method"
    order: int = 1
    noise_inputs: int = 1
    evaluations_per_step: int = 1

    def step(self, problem: ReverseProblem, t_a: float, t_b: float, x: np.ndarray, xi: np.ndarray) -> np.ndarray:
        raise NotImplementedError

    def evaluations(self, grid: np.ndarray) -> int:
        """Number of score evaluations the method uses on the grid."""
        return self.evaluations_per_step * (len(grid) - 1)

    def noise_parts(self, problem: ReverseProblem, t_a: float, t_b: float) -> list[NoisePart]:
        """How each normal input depends on the Brownian motion that drives the equation.

        Entry j is (t_high, t_low, w): the input xi_j is the integral of
        w(t) dW(t) over [t_low, t_high], divided by its standard deviation.
        This is what couples a step to a given Brownian path when the strong
        error is measured. The default is the plain increment over the step.
        """
        return [(t_a, t_b, _ones)]


@dataclass
class EulerMaruyama(Method):
    """Euler-Maruyama method, in the form used for the reverse SDE in [SSK21].

        x_b = x_a - F(t_a, x_a) D + G(t_a) sqrt(D) xi.

    Strong order 1 for additive noise and weak order 1 [KP92]. With eta = 0
    this is the explicit Euler method for the probability-flow ODE.
    """

    name: str = "euler-maruyama"
    order: int = 1
    noise_inputs: int = 1
    evaluations_per_step: int = 1

    def step(self, problem, t_a, t_b, x, xi):
        D = t_a - t_b
        return x - problem.drift(t_a, x) * D + problem.diffusion(t_a) * np.sqrt(D) * xi[0]


class _TwoStage(Method):
    """Shared bookkeeping of the two-stage methods with a first order last step."""

    order = 2
    evaluations_per_step = 2
    first_order_last: bool = False

    def evaluations(self, grid):
        total = self.evaluations_per_step * (len(grid) - 1)
        if self.first_order_last and float(grid[-1]) == 0.0:
            total -= 1
        return total


@dataclass
class StochasticHeun(_TwoStage):
    """Two-stage predictor-corrector method in the time t.

        X   = x_a - F(t_a, x_a) D + G(t_a) sqrt(D) xi,
        x_b = x_a - (F(t_a, x_a) + F(t_b, X)) D / 2 + (G(t_a) + G(t_b)) / 2 * sqrt(D) xi.

    With eta = 0 this is the second order method of Heun, used as an ODE
    sampler in [KAAL22]. With eta > 0 it is what the scheme RI6 of [R09]
    becomes when its tableau is restricted to a noise coefficient that does
    not depend on the state; the restriction is carried out in this project
    and is not printed in the source, and the normal variable replaces the
    three-point variable of the source. The option `euler_last` replaces the
    final step by an Euler step when t_b = 0, as in Algorithm 1 of [KAAL22];
    it is needed when the score does not exist at t = 0.
    """

    name: str = "heun"
    noise_inputs: int = 1
    euler_last: bool = False

    @property
    def first_order_last(self) -> bool:
        return self.euler_last

    def step(self, problem, t_a, t_b, x, xi):
        D = t_a - t_b
        dW = np.sqrt(D) * xi[0]
        F_a = problem.drift(t_a, x)
        G_a = problem.diffusion(t_a)
        predictor = x - F_a * D + G_a * dW
        if self.euler_last and t_b == 0.0:
            return predictor
        F_b = problem.drift(t_b, predictor)
        return x - 0.5 * (F_a + F_b) * D + 0.5 * (G_a + problem.diffusion(t_b)) * dW


@dataclass
class HeunMidpointNoise(_TwoStage):
    """Heun-type scheme with the noise coefficient taken at the midpoint of the step.

        X   = x_a - F(t_a, x_a) D + G(t_a) sqrt(D) xi,
        x_b = x_a - (F(t_a, x_a) + F(t_b, X)) D / 2 + G(t_a - D / 2) sqrt(D) xi.

    This is the form that the first explicit scheme of [BDK26] takes for a
    noise coefficient G(t) that does not depend on the state and a drift that
    depends on time. The source treats autonomous equations with general
    noise and does not print this form. It follows by adding the time as a
    state variable, which puts the drift stages at t_a and t_b and the noise
    stage at the midpoint, and by dropping the stages that only serve a
    state-dependent noise coefficient. A normal variable is used, which the
    source allows for additive noise. For a constant G the scheme satisfies
    the three conditions of weak order two for additive noise in [D10].
    """

    name: str = "heun-midpoint-noise"
    noise_inputs: int = 1
    euler_last: bool = False

    @property
    def first_order_last(self) -> bool:
        return self.euler_last

    def step(self, problem, t_a, t_b, x, xi):
        D = t_a - t_b
        dW = np.sqrt(D) * xi[0]
        F_a = problem.drift(t_a, x)
        predictor = x - F_a * D + problem.diffusion(t_a) * dW
        if self.euler_last and t_b == 0.0:
            return predictor
        F_b = problem.drift(t_b, predictor)
        return x - 0.5 * (F_a + F_b) * D + problem.diffusion(t_a - 0.5 * D) * dW


@dataclass
class AdditiveNoiseSRK2(_TwoStage):
    """Two-stage stochastic Runge-Kutta method of weak order two for additive noise.

    The class of [D10] is written for a constant noise coefficient. In the
    time tau, the integral of g^2, the sampling equation reads

        dX = Ft(tau, X) d tau + eta dW,    Ft = F / g^2,

    so its noise coefficient is the constant eta. With H = tau_a - tau_b > 0
    and the stage times tau_a - c_i H, the method is

        X_i = x_a - H sum_j a_ij Ft(tau_j, X_j) + eta sqrt(H) (b1_i xi_1 + b2_i xi_2),
        x_b = x_a - H sum_i alpha_i Ft(tau_i, X_i) + eta sqrt(H) xi_1.

    The conditions of [D10] for weak order two are

        alpha.1 = 1,  alpha.(A 1) = 1/2,  alpha.(b1^2 + b2^2) = 1/2,  alpha.b1 = 1/2.

    The default tableau is alpha = (1/2, 1/2), a_21 = 1, b1 = (0, 1), b2 = 0,
    which needs one normal input. The option `euler_last` replaces the final
    step by its first stage when t_b = 0.
    """

    name: str = "srk2-additive"
    alpha: tuple = (0.5, 0.5)
    a21: float = 1.0
    b1: tuple = (0.0, 1.0)
    b2: tuple = (0.0, 0.0)
    euler_last: bool = False

    @property
    def first_order_last(self) -> bool:
        return self.euler_last

    @property
    def noise_inputs(self) -> int:
        return 2 if any(self.b2) else 1

    def order_conditions(self) -> dict[str, float]:
        """Left sides of the four conditions of [D10], in the order given above."""
        alpha, b1, b2 = np.array(self.alpha), np.array(self.b1), np.array(self.b2)
        A = np.array([[0.0, 0.0], [self.a21, 0.0]])
        ones = np.ones(2)
        return {
            "alpha.1": float(alpha @ ones),
            "alpha.A1": float(alpha @ (A @ ones)),
            "alpha.(b1^2+b2^2)": float(alpha @ (b1**2 + b2**2)),
            "alpha.b1": float(alpha @ b1),
        }

    def step(self, problem, t_a, t_b, x, xi):
        schedule = problem.schedule
        tau_a, tau_b = float(schedule.tau(t_a)), float(schedule.tau(t_b))
        H = tau_a - tau_b
        root = problem.eta * np.sqrt(H)
        second = xi[1] if self.noise_inputs == 2 else 0.0
        F_1 = problem.drift_per_noise(t_a, x)
        if self.euler_last and t_b == 0.0:
            return x - H * F_1 + root * xi[0]
        stage = x - H * self.a21 * F_1 + root * (self.b1[1] * xi[0] + self.b2[1] * second)
        t_2 = float(schedule.t_from_tau(tau_a - self.a21 * H))
        F_2 = problem.drift_per_noise(t_2, stage)
        return x - H * (self.alpha[0] * F_1 + self.alpha[1] * F_2) + root * xi[0]

    def noise_parts(self, problem, t_a, t_b):
        if self.noise_inputs == 2:
            raise NotImplementedError("a second normal input has no pathwise definition here")
        return [(t_a, t_b, lambda t: np.sqrt(problem.schedule.g2(t)))]


@dataclass
class ExponentialEuler(Method):
    """First order exponential integrator with the model output frozen over the step.

    The linear part of the chosen form is integrated exactly, the model output
    (noise prediction eps or data prediction x0) is frozen at (t_a, x_a), and
    the stochastic integral is sampled exactly.

    Noise-prediction form:

        x_b = (alpha_b / alpha_a) x_a - c sigma_b (exp(h) - 1) eps(x_a, t_a)
              + eta sigma_b sqrt(exp(2 h) - 1) xi.

    Data-prediction form:

        x_b = (alpha_b / alpha_a) exp(-c h) x_a + alpha_b (1 - exp(-c h)) x0(x_a, t_a)
              + sigma_b sqrt(1 - exp(-2 eta^2 h)) xi.

    For eta = 0 both forms are the same map, which is DDIM [SME21] and the
    first order scheme of [LZB22] and [LZB25]. For eta = 1 the first is
    SDE-DPM-Solver-1 of [LZB25] and SEEDS-1 of [GFT23], and the second is
    SDE-DPM-Solver++1 of [LZB25].
    """

    prediction: str = "data"
    order: int = 1
    noise_inputs: int = 1
    evaluations_per_step: int = 1

    @property
    def name(self) -> str:
        return f"exponential-euler-{self.prediction}"

    def step(self, problem, t_a, t_b, x, xi):
        p = self.prediction
        out = problem.propagator(t_a, t_b, p) * x + problem.model_weight(t_a, t_b, p) * problem.model(t_a, x, p)
        if problem.eta > 0.0:
            out = out + problem.noise_std(t_a, t_b, p) * xi[0]
        return out

    def noise_parts(self, problem, t_a, t_b):
        return [(t_a, t_b, _convolution_weight(problem, self.prediction, t_b))]


@dataclass
class ExponentialMidpoint(_TwoStage):
    """Two-stage exponential integrator with the second evaluation at the midpoint in lambda.

    With s the time at which lambda = lambda_a + h / 2, P the propagator of
    the linear part of the chosen form, W the weight of a frozen model output
    and S the standard deviation of the exact stochastic integral, all taken
    from the problem, the step is

        u   = P(a, s) x_a + W(a, s) model(x_a, t_a) + S(a, s) xi_1,
        x_b = P(a, b) x_a + W(a, b) model(u, s) + P(s, b) S(a, s) xi_1 + S(s, b) xi_2.

    The two normal inputs are the stochastic integrals over the two halves of
    the step, so the noise in the stage and the noise in the update have the
    joint law of the exact solution.

    Noise-prediction form: DPM-Solver-2 of [LZB22] for eta = 0 and SEEDS-2 of
    [GFT23] for eta = 1. Data-prediction form: DPM-Solver++(2S) of [LZB25]
    with the intermediate point at the midpoint for eta = 0; for eta > 0 the
    same rule with the two-part noise of SEEDS-2, a combination made in this
    project. On a step that ends at t_b = 0 the midpoint in lambda does not
    exist, and the step is the first order step of `ExponentialEuler`.

    [GFT23] proves weak order one for SEEDS-2. The weak order two of this
    step for eta > 0 is the order measured by `python tasks.py validate`.
    """

    prediction: str = "data"
    noise_inputs: int = 2
    first_order_last: bool = True

    @property
    def name(self) -> str:
        return f"exponential-midpoint-{self.prediction}"

    def _midpoint(self, problem, t_a, t_b) -> float:
        schedule = problem.schedule
        return float(schedule.t_from_lam(0.5 * (schedule.lam(t_a) + schedule.lam(t_b))))

    def step(self, problem, t_a, t_b, x, xi):
        p = self.prediction
        noisy = problem.eta > 0.0
        if t_b == 0.0:
            out = problem.propagator(t_a, t_b, p) * x + problem.model_weight(t_a, t_b, p) * problem.model(t_a, x, p)
            return out + problem.noise_std(t_a, t_b, p) * xi[0] if noisy else out
        t_s = self._midpoint(problem, t_a, t_b)
        first_half = problem.noise_std(t_a, t_s, p) * xi[0] if noisy else 0.0
        u = problem.propagator(t_a, t_s, p) * x + problem.model_weight(t_a, t_s, p) * problem.model(t_a, x, p)
        u = u + first_half
        out = problem.propagator(t_a, t_b, p) * x + problem.model_weight(t_a, t_b, p) * problem.model(t_s, u, p)
        if noisy:
            out = out + problem.propagator(t_s, t_b, p) * first_half + problem.noise_std(t_s, t_b, p) * xi[1]
        return out

    def noise_parts(self, problem, t_a, t_b):
        p = self.prediction
        if t_b == 0.0:
            return [(t_a, t_b, _convolution_weight(problem, p, t_b)), (t_a, t_b, _ones)]
        t_s = self._midpoint(problem, t_a, t_b)
        return [(t_a, t_s, _convolution_weight(problem, p, t_s)), (t_s, t_b, _convolution_weight(problem, p, t_b))]


def _convolution_weight(problem: ReverseProblem, prediction: str, t_end: float):
    """The weight w(t) = propagator(t, t_end) g(t) of the exact stochastic integral up to t_end."""
    schedule = problem.schedule
    alpha_end, lam_end = float(schedule.alpha(t_end)), float(schedule.lam(t_end))

    def weight(t):
        base = alpha_end * np.sqrt(schedule.g2(t)) / schedule.alpha(t)
        if prediction == "noise":
            return base
        return base * np.exp(-problem.c * (lam_end - schedule.lam(t)))

    return weight


class _LawsonInLambda(Method):
    """Shared pieces of the Lawson schemes in the variables z = x / alpha and lambda.

    In these variables the sampling equation reads

        dz = [ A_0 z + g_0(lambda, z) ] d lambda + gamma(lambda) dB,    gamma = sqrt(2) eta rho,

    with A_0 = -c and g_0 = c x0 in the data-prediction form, and A_0 = 0 and
    g_0 = -c rho eps in the noise-prediction form. The linear part is
    constant, the nonlinear part and the noise coefficient depend on time,
    and the noise is additive. This is the setting of the drift stochastic
    Lawson schemes of [DKM21] with a scalar A_0.
    """

    prediction: str = "data"
    noise_inputs = 1

    def _pieces(self, problem, t_a, t_b):
        if t_b <= 0.0:
            raise ValueError("a Lawson step in lambda needs a positive end time")
        schedule = problem.schedule
        h = problem.step_size(t_a, t_b)
        kappa = problem.c if self.prediction == "data" else 0.0
        return h, float(np.exp(-kappa * h)), float(schedule.alpha(t_a)), float(schedule.alpha(t_b))

    def _nonlinear(self, problem, t, x):
        if self.prediction == "data":
            return problem.c * problem.model(t, x, "data")
        rho = float(np.exp(-problem.schedule.lam(t)))
        return -problem.c * rho * problem.model(t, x, "noise")

    def _gamma(self, problem, t) -> float:
        return float(np.sqrt(2.0) * problem.eta * np.exp(-problem.schedule.lam(t)))

    def noise_parts(self, problem, t_a, t_b):
        schedule = problem.schedule
        return [(t_a, t_b, lambda t: np.sqrt(schedule.g2(t)) / schedule.sigma(t))]


@dataclass
class LawsonEuler(_LawsonInLambda):
    """Euler-Maruyama drift stochastic Lawson scheme, scheme (2.13) of [DKM21].

    With the notation of `_LawsonInLambda` and E = exp(A_0 h),

        z_b = E [ z_a + g_0(lambda_a, z_a) h + gamma(lambda_a) sqrt(h) xi ],    x_b = alpha_b z_b.

    The homogeneous linear equation is solved exactly. The nonlinear part and
    the noise are handled by the Euler-Maruyama method in the transformed
    variable, so the stochastic integral is not sampled exactly. In the
    noise-prediction form A_0 = 0 and the scheme is the Euler-Maruyama method
    in the variables z and lambda.
    """

    prediction: str = "data"
    order: int = 1
    evaluations_per_step: int = 1

    @property
    def name(self) -> str:
        return f"lawson-euler-{self.prediction}"

    def step(self, problem, t_a, t_b, x, xi):
        h, E, alpha_a, alpha_b = self._pieces(problem, t_a, t_b)
        z = x / alpha_a
        inner = z + self._nonlinear(problem, t_a, x) * h + self._gamma(problem, t_a) * np.sqrt(h) * xi[0]
        return alpha_b * E * inner


@dataclass
class LawsonPlaten2(_LawsonInLambda):
    """Drift stochastic Lawson scheme on the weak order two scheme of Platen, scheme (7.2) of [DKM21].

    For a noise coefficient that does not depend on the state, the two stages
    of (7.2) that only serve the derivative of the noise coefficient drop
    out. With the notation of `_LawsonInLambda` and E = exp(A_0 h) the scheme
    is then

        H   = z_a + g_0(lambda_a, z_a) h + gamma(lambda_a) sqrt(h) xi,
        z_b = E z_a + (h / 2) [ E g_0(lambda_a, z_a) + g_0(lambda_b, E H) ]
              + (1 / 2) [ E gamma(lambda_a) + gamma(lambda_b) ] sqrt(h) xi,
        x_b = alpha_b z_b.

    The reduction to additive noise is carried out in this project. A normal
    variable is used for the increment.
    """

    prediction: str = "data"
    order: int = 2
    evaluations_per_step: int = 2

    @property
    def name(self) -> str:
        return f"lawson-platen2-{self.prediction}"

    def step(self, problem, t_a, t_b, x, xi):
        h, E, alpha_a, alpha_b = self._pieces(problem, t_a, t_b)
        z = x / alpha_a
        dB = np.sqrt(h) * xi[0]
        gamma_a, gamma_b = self._gamma(problem, t_a), self._gamma(problem, t_b)
        g_a = self._nonlinear(problem, t_a, x)
        stage = z + g_a * h + gamma_a * dB
        g_b = self._nonlinear(problem, t_b, alpha_b * E * stage)
        z_b = E * z + 0.5 * h * (E * g_a + g_b) + 0.5 * (E * gamma_a + gamma_b) * dB
        return alpha_b * z_b


def integrate(
    method: Method,
    problem: ReverseProblem,
    grid: np.ndarray,
    x_start: np.ndarray,
    noise: NoiseSource | np.random.Generator | None = None,
) -> np.ndarray:
    """Apply a method along a decreasing time grid and return the final state.

    noise: a random generator, or a function (step index, J, shape) -> array
        of shape (J,) + shape with standard normal entries. It may be omitted
        when the problem has eta = 0.
    """
    x = np.array(x_start, dtype=float)
    for n in range(len(grid) - 1):
        shape = (method.noise_inputs,) + x.shape
        if problem.eta == 0.0 or noise is None:
            xi = np.zeros(shape)
        elif isinstance(noise, np.random.Generator):
            xi = noise.standard_normal(shape)
        else:
            xi = noise(n, method.noise_inputs, x.shape)
        x = method.step(problem, float(grid[n]), float(grid[n + 1]), x, xi)
    return x
