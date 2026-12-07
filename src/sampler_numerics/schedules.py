"""Forward noising processes.

A forward process is the linear SDE

    dX_t = f(t) X_t dt + g(t) dW_t,    X_0 ~ data,

whose solution has the conditional law X_t | X_0 ~ N(alpha(t) X_0, sigma(t)^2 I).
The signal scale alpha and the noise level sigma satisfy

    alpha' = f alpha,    (sigma^2)' = 2 f sigma^2 + g^2.

Two derived quantities are used throughout: the half log signal-to-noise
ratio lambda(t) = log(alpha(t) / sigma(t)), which decreases in t, and the
ratio sigma(t) / alpha(t) = exp(-lambda(t)).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


class Schedule:
    """Interface of a forward process on the time interval [0, T]."""

    T: float

    def alpha(self, t):
        raise NotImplementedError

    def sigma(self, t):
        raise NotImplementedError

    def f(self, t):
        """Drift coefficient f(t) = d log alpha / dt."""
        raise NotImplementedError

    def g2(self, t):
        """Squared diffusion coefficient g(t)^2."""
        raise NotImplementedError

    def lam(self, t):
        """Half log signal-to-noise ratio log(alpha / sigma)."""
        return np.log(self.alpha(t)) - np.log(self.sigma(t))

    def t_from_lam(self, lam):
        """Inverse of `lam`."""
        raise NotImplementedError

    def tau(self, t):
        """Integral of g^2 from 0 to t. In this time the forward noise coefficient is one."""
        raise NotImplementedError

    def t_from_tau(self, tau):
        """Inverse of `tau`."""
        raise NotImplementedError

    def f_over_g2(self, t):
        """The ratio f(t) / g(t)^2, continued to times where g vanishes."""
        raise NotImplementedError


@dataclass(frozen=True)
class VariancePreserving(Schedule):
    """Variance-preserving process with a linear rate beta(t).

    f(t) = -beta(t) / 2 and g(t)^2 = beta(t), with
    beta(t) = beta_min + t (beta_max - beta_min) on [0, T]. Then
    alpha(t) = exp(-B(t) / 2) and sigma(t)^2 = 1 - exp(-B(t)), where
    B(t) is the integral of beta from 0 to t. Equal values of beta_min and
    beta_max give the Ornstein-Uhlenbeck process with a constant rate.
    The default values are those of Song et al. (2021).
    """

    beta_min: float = 0.1
    beta_max: float = 20.0
    T: float = 1.0

    def beta(self, t):
        return self.beta_min + np.asarray(t, dtype=float) * (self.beta_max - self.beta_min) / self.T

    def B(self, t):
        t = np.asarray(t, dtype=float)
        return self.beta_min * t + 0.5 * (self.beta_max - self.beta_min) * t**2 / self.T

    def alpha(self, t):
        return np.exp(-0.5 * self.B(t))

    def sigma(self, t):
        return np.sqrt(-np.expm1(-self.B(t)))

    def f(self, t):
        return -0.5 * self.beta(t)

    def g2(self, t):
        return self.beta(t)

    def lam(self, t):
        B = self.B(t)
        with np.errstate(divide="ignore"):
            return -0.5 * B - 0.5 * np.log(-np.expm1(-B))

    def t_from_lam(self, lam):
        return self.t_from_tau(np.log1p(np.exp(-2.0 * np.asarray(lam, dtype=float))))

    def tau(self, t):
        return self.B(t)

    def t_from_tau(self, tau):
        B = np.asarray(tau, dtype=float)
        slope = (self.beta_max - self.beta_min) / self.T
        return 2.0 * B / (self.beta_min + np.sqrt(self.beta_min**2 + 2.0 * slope * B))

    def f_over_g2(self, t):
        return -0.5 * np.ones_like(np.asarray(t, dtype=float))


@dataclass(frozen=True)
class VarianceExploding(Schedule):
    """Variance-exploding process with sigma(t) = t.

    f(t) = 0 and g(t)^2 = 2 t, so alpha(t) = 1 and sigma(t) = t on [0, T].
    This is the parameterisation of Karras et al. (2022). Every other
    variance-exploding process is this one after a change of the time
    variable, so a different noise schedule is expressed here as a different
    time grid.
    """

    T: float = 80.0

    def alpha(self, t):
        return np.ones_like(np.asarray(t, dtype=float))

    def sigma(self, t):
        return np.asarray(t, dtype=float)

    def f(self, t):
        return np.zeros_like(np.asarray(t, dtype=float))

    def g2(self, t):
        return 2.0 * np.asarray(t, dtype=float)

    def lam(self, t):
        with np.errstate(divide="ignore"):
            return -np.log(np.asarray(t, dtype=float))

    def t_from_lam(self, lam):
        return np.exp(-np.asarray(lam, dtype=float))

    def tau(self, t):
        return np.asarray(t, dtype=float) ** 2

    def t_from_tau(self, tau):
        return np.sqrt(np.asarray(tau, dtype=float))

    def f_over_g2(self, t):
        return np.zeros_like(np.asarray(t, dtype=float))
