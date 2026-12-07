"""Gaussian-mixture targets with closed-form marginals and scores.

If X_0 has the density sum_k w_k N(mu_k, Sigma_k) and X_t = alpha X_0 + sigma Z
with Z standard normal, then X_t has the density

    p_t = sum_k w_k N(alpha mu_k, alpha^2 Sigma_k + sigma^2 I).

The score grad log p_t, its Jacobian, and the two derived predictions used by
samplers are therefore known exactly:

    noise prediction  eps(x, t) = -sigma(t) score(x, t),
    data prediction   x0(x, t)  = (x + sigma(t)^2 score(x, t)) / alpha(t) = E[X_0 | X_t = x].

Each covariance is stored through its eigenvalues and, when it is not
diagonal, its eigenvectors. A zero eigenvalue is allowed, so a mixture of
point masses is a valid target; its score exists for t > 0 only.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from scipy import optimize, special

from .schedules import Schedule


@dataclass
class GaussianMixture:
    """A Gaussian mixture in dimension d with K components.

    weights: shape (K,), positive, summing to one.
    means: shape (K, d).
    variances: shape (K, d), eigenvalues of each covariance (may be zero).
    bases: shape (K, d, d) with the eigenvectors of each covariance in its
        columns, or None when every covariance is diagonal.
    """

    weights: np.ndarray
    means: np.ndarray
    variances: np.ndarray
    bases: np.ndarray | None = None
    name: str = field(default="mixture")

    def __post_init__(self):
        self.weights = np.asarray(self.weights, dtype=float)
        self.means = np.atleast_2d(np.asarray(self.means, dtype=float))
        self.variances = np.atleast_2d(np.asarray(self.variances, dtype=float))
        if self.bases is not None:
            self.bases = np.asarray(self.bases, dtype=float)
        if not np.isclose(self.weights.sum(), 1.0):
            raise ValueError("weights must sum to one")
        if self.means.shape != self.variances.shape:
            raise ValueError("means and variances must have the same shape")

    # ----- constructors -------------------------------------------------

    @classmethod
    def isotropic(cls, weights, means, stds, name="mixture"):
        """Components N(mu_k, s_k^2 I)."""
        means = np.atleast_2d(np.asarray(means, dtype=float))
        stds = np.broadcast_to(np.asarray(stds, dtype=float), (means.shape[0],))
        variances = np.repeat((stds**2)[:, None], means.shape[1], axis=1)
        return cls(weights, means, variances, None, name)

    @classmethod
    def from_covariances(cls, weights, means, covariances, name="mixture"):
        """Components N(mu_k, Sigma_k) with full covariance matrices."""
        covariances = np.asarray(covariances, dtype=float)
        variances, bases = np.linalg.eigh(covariances)
        return cls(weights, means, np.clip(variances, 0.0, None), bases, name)

    # ----- basic properties ----------------------------------------------

    @property
    def K(self) -> int:
        return self.means.shape[0]

    @property
    def d(self) -> int:
        return self.means.shape[1]

    def covariance(self, k: int) -> np.ndarray:
        if self.bases is None:
            return np.diag(self.variances[k])
        U = self.bases[k]
        return (U * self.variances[k]) @ U.T

    def mean(self) -> np.ndarray:
        """Mean of the mixture."""
        return self.weights @ self.means

    def cov(self) -> np.ndarray:
        """Covariance matrix of the mixture."""
        m = self.mean()
        total = np.zeros((self.d, self.d))
        for k in range(self.K):
            delta = self.means[k] - m
            total += self.weights[k] * (self.covariance(k) + np.outer(delta, delta))
        return total

    def marginal(self, schedule: Schedule, t: float) -> "GaussianMixture":
        """Law of alpha(t) X_0 + sigma(t) Z, again a Gaussian mixture."""
        alpha, sigma = float(schedule.alpha(t)), float(schedule.sigma(t))
        return GaussianMixture(
            self.weights, alpha * self.means, alpha**2 * self.variances + sigma**2, self.bases, self.name
        )

    def sample(self, n: int, rng: np.random.Generator) -> np.ndarray:
        """Draw n independent samples, shape (n, d)."""
        labels = rng.choice(self.K, size=n, p=self.weights)
        z = rng.standard_normal((n, self.d)) * np.sqrt(self.variances[labels])
        if self.bases is not None:
            z = np.einsum("nij,nj->ni", self.bases[labels], z)
        return self.means[labels] + z

    # ----- density and score ---------------------------------------------

    def _component_terms(self, x: np.ndarray, with_gradient: bool):
        """Log of w_k N(x; mu_k, Sigma_k) for each k, and optionally its gradient in x."""
        x = np.atleast_2d(np.asarray(x, dtype=float))
        log_terms = np.empty((self.K, x.shape[0]))
        gradients = np.empty((self.K,) + x.shape) if with_gradient else None
        for k in range(self.K):
            z = x - self.means[k]
            if self.bases is not None:
                z = z @ self.bases[k]
            scaled = z / self.variances[k]
            log_terms[k] = (
                np.log(self.weights[k])
                - 0.5 * np.sum(z * scaled, axis=1)
                - 0.5 * np.sum(np.log(2.0 * np.pi * self.variances[k]))
            )
            if with_gradient:
                gradients[k] = -scaled if self.bases is None else -scaled @ self.bases[k].T
        return log_terms, gradients

    def log_density(self, x: np.ndarray) -> np.ndarray:
        log_terms, _ = self._component_terms(x, False)
        return special.logsumexp(log_terms, axis=0)

    def responsibilities(self, x: np.ndarray) -> np.ndarray:
        """Posterior probability of each component given x, shape (K, n)."""
        log_terms, _ = self._component_terms(x, False)
        return special.softmax(log_terms, axis=0)

    def score(self, x: np.ndarray) -> np.ndarray:
        """Gradient of the log-density at each row of x."""
        log_terms, gradients = self._component_terms(x, True)
        r = special.softmax(log_terms, axis=0)
        return np.einsum("kn,kni->ni", r, gradients)

    def score_jacobian(self, x: np.ndarray) -> np.ndarray:
        """Hessian of the log-density at each row of x, shape (n, d, d).

        With component scores g_k and responsibilities r_k, the Hessian is
        sum_k r_k (-Sigma_k^{-1} + g_k g_k^T) - (sum_k r_k g_k)(sum_k r_k g_k)^T.
        """
        log_terms, gradients = self._component_terms(x, True)
        r = special.softmax(log_terms, axis=0)
        mean_gradient = np.einsum("kn,kni->ni", r, gradients)
        hessian = np.einsum("kn,kni,knj->nij", r, gradients, gradients)
        hessian -= np.einsum("ni,nj->nij", mean_gradient, mean_gradient)
        for k in range(self.K):
            precision = np.diag(1.0 / self.variances[k])
            if self.bases is not None:
                precision = self.bases[k] @ precision @ self.bases[k].T
            hessian -= r[k][:, None, None] * precision
        return hessian

    # ----- exact expectations ----------------------------------------------

    def characteristic_function(self, omega: np.ndarray) -> np.ndarray:
        """E[exp(i omega . X)] for each row of omega."""
        omega = np.atleast_2d(np.asarray(omega, dtype=float))
        total = np.zeros(omega.shape[0], dtype=complex)
        for k in range(self.K):
            w = omega if self.bases is None else omega @ self.bases[k]
            total += self.weights[k] * np.exp(1j * omega @ self.means[k] - 0.5 * np.sum(w**2 * self.variances[k], axis=1))
        return total

    def expected_bump(self, center: np.ndarray, width: float) -> float:
        """E[exp(-|X - c|^2 / (2 width^2))]."""
        center = np.asarray(center, dtype=float)
        total = 0.0
        for k in range(self.K):
            z = center - self.means[k]
            if self.bases is not None:
                z = z @ self.bases[k]
            v = self.variances[k] + width**2
            total += self.weights[k] * np.prod(width / np.sqrt(v)) * np.exp(-0.5 * np.sum(z**2 / v))
        return float(total)

    # ----- one-dimensional distribution function ----------------------------

    def cdf(self, x: np.ndarray) -> np.ndarray:
        """Distribution function of a one-dimensional mixture."""
        self._require_one_dimensional()
        x = np.asarray(x, dtype=float)
        total = np.zeros_like(x)
        for k in range(self.K):
            std = np.sqrt(self.variances[k, 0])
            if std == 0.0:
                total += self.weights[k] * (x >= self.means[k, 0])
            else:
                total += self.weights[k] * special.ndtr((x - self.means[k, 0]) / std)
        return total

    def quantile(self, u: np.ndarray) -> np.ndarray:
        """Quantile function of a one-dimensional mixture with positive variances."""
        self._require_one_dimensional()
        u = np.asarray(u, dtype=float)
        stds = np.sqrt(self.variances[:, 0])
        if np.any(stds == 0.0):
            raise ValueError("the quantile function needs positive variances")
        spread = special.ndtri(np.clip(np.stack([u.min(), u.max()]), 1e-300, 1 - 1e-16))
        lo = np.min(self.means[:, 0] + spread[0] * stds) - 1.0
        hi = np.max(self.means[:, 0] + spread[1] * stds) + 1.0
        flat = u.ravel()
        a = np.full(flat.shape, lo)
        b = np.full(flat.shape, hi)
        for _ in range(200):
            mid = 0.5 * (a + b)
            below = self.cdf(mid) < flat
            a = np.where(below, mid, a)
            b = np.where(below, b, mid)
            if np.max(b - a) < 1e-15 * max(1.0, abs(lo), abs(hi)):
                break
        return (0.5 * (a + b)).reshape(u.shape)

    def _require_one_dimensional(self):
        if self.d != 1:
            raise ValueError("this quantity is defined for one-dimensional mixtures only")


@dataclass
class DiffusedTarget:
    """A mixture target together with a forward process.

    Gives the exact score of the marginal p_t and the two predictions derived
    from it. Every evaluation of `score`, `noise_prediction` or
    `data_prediction` counts as one score evaluation.
    """

    target: GaussianMixture
    schedule: Schedule

    def marginal(self, t: float) -> GaussianMixture:
        return self.target.marginal(self.schedule, t)

    def score(self, x: np.ndarray, t: float) -> np.ndarray:
        return self.marginal(t).score(x)

    def score_jacobian(self, x: np.ndarray, t: float) -> np.ndarray:
        return self.marginal(t).score_jacobian(x)

    def noise_prediction(self, x: np.ndarray, t: float) -> np.ndarray:
        return -float(self.schedule.sigma(t)) * self.score(x, t)

    def data_prediction(self, x: np.ndarray, t: float) -> np.ndarray:
        alpha, sigma = float(self.schedule.alpha(t)), float(self.schedule.sigma(t))
        return (np.atleast_2d(x) + sigma**2 * self.score(x, t)) / alpha


def two_mode_family(s: float, separation: float = 2.0, weight: float = 0.5, d: int = 1) -> GaussianMixture:
    """Two isotropic components of standard deviation s at -separation/2 and +separation/2.

    The component width s is the stiffness parameter of the study: the
    Jacobian of the score near a mode has size 1 / (alpha^2 s^2 + sigma^2).
    The value s = 0 gives two point masses.
    """
    means = np.zeros((2, d))
    means[0, 0] = -0.5 * separation
    means[1, 0] = 0.5 * separation
    return GaussianMixture.isotropic([weight, 1.0 - weight], means, [s, s], name=f"two-mode(s={s:g}, d={d})")


def minimize_scalar_bounded(function, lo: float, hi: float) -> float:
    """Location of the minimum of a scalar function on [lo, hi]."""
    return float(optimize.minimize_scalar(function, bounds=(lo, hi), method="bounded").x)
