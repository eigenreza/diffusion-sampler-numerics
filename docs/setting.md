# The setting

This page fixes the equations and the notation used in the code and in the paper.
Formulas are written in plain text.

## Forward process

A forward process turns a data point `x0` into noise.
At the time `t` in `[0, T]` the noised point is

```
x_t = alpha(t) x0 + sigma(t) eps,     eps standard normal.
```

The function `alpha` is the signal level and `sigma` is the noise level.
The process solves `dx = f(t) x dt + g(t) dW` with

```
f = alpha' / alpha,     g^2 = (sigma^2)' - 2 f sigma^2.
```

The code has two forward processes, in `schedules.py`.

- VP, the variance preserving process of [SSK21]: `alpha = exp(-B/2)`, `sigma = sqrt(1 - exp(-B))`, `B(t) = 0.1 t + 9.95 t^2`, `T = 1`.
- VE, the variance exploding process in the form of [KAAL22]: `alpha = 1`, `sigma(t) = t`, `T = 80`.

Near `t = 0` the noise level behaves like a multiple of `t^beta`.
The noise exponent `beta` is one half for VP and one for VE.

## Sampling equation

The law of `x_t` is written `p_t`, and its score is the gradient of `log p_t`.
For a number `eta >= 0` the sampling equation is

```
dX = [ f(t) X - ((1 + eta^2)/2) g(t)^2 score(X, t) ] dt + eta g(t) dW,
```

integrated backward from `t = T` to a stopping time `t = delta >= 0`.
If `X_T` has the law `p_T`, then `X_t` has the law `p_t` for every `t` and every `eta`.
The case `eta = 0` is the probability-flow ordinary differential equation.
The case `eta = 1` is the reverse stochastic differential equation of [SSK21].
We write `c = 1 + eta^2`.

A sampler is a one-step method for this equation together with a time grid `T = t_0 > t_1 > ... > t_n = delta`.
Its cost is the number `N` of score evaluations.
In all experiments the sampler starts from the exact law `p_T` and uses the exact score.
The only error is then the error of the discretization.

## The logarithmic signal-to-noise ratio and the two forms

Three variables replace `t` and `x`.

```
lambda(t) = log( alpha(t) / sigma(t) ),     rho(t) = sigma(t) / alpha(t) = exp(-lambda),     z = x / alpha(t).
```

The number `lambda` is half the logarithm of the signal-to-noise ratio.
It increases as `t` decreases.
The length of a grid in this variable is `Lambda = lambda(delta) - lambda(T)`.

Two functions of the score are used in place of the score, the noise prediction and the data prediction.

```
eps_hat(x, t) = - sigma(t) score(x, t),
x0_hat(x, t)  = ( x + sigma(t)^2 score(x, t) ) / alpha(t).
```

They satisfy `x = alpha x0_hat + sigma eps_hat`.
The data prediction is the conditional mean of `x0` given `x_t = x`.
With `lambda` as the time, the sampling equation has two forms.

```
dz = - c exp(-lambda) eps_hat dlambda + sqrt(2) eta exp(-lambda) dW      (noise-prediction form)
dz = c ( x0_hat - z ) dlambda + sqrt(2) eta exp(-lambda) dW              (data-prediction form)
```

The two forms are the same equation.
They differ in what a numerical method treats exactly.
The noise-prediction form has no linear part.
The data-prediction form has the constant linear part `-c`.

## Gaussian targets

For the target `N(m, s^2)` the law `p_t` is `N(alpha m, alpha^2 s^2 + sigma^2)`.
The number `s` is called the width, and `s = 0` is a point mass.
The data prediction is affine in `z`.

```
x0_hat = m + kappa (z - m),     kappa = s^2 / (s^2 + rho^2) = cos(theta)^2,     theta = arctan(rho / s).
```

The width acts as a translation in `lambda`, because `kappa` depends on `lambda + log s` only.
Since the data prediction is affine in `z`, each step of each method is an affine map of the state and of its normal inputs.
The output is Gaussian, and its mean and variance follow from a recursion that the module `gaussian.py` evaluates without sampling.

## Time grids

A grid has `n` steps, `T = t_0 > t_1 > ... > t_n`.
The module `grids.py` has four kinds of grids.

- The graded grid with the exponent `r` is `t_k = T (1 - k/n)^r` for `r = 1, 2, 3, 4`. It ends at the data, `t_n = 0`, and `r = 1` gives the grid uniform in `t`.
- The grid uniform in `t` with a stopping time `delta > 0`.
- The grid uniform in `lambda`, on which every step has the size `Lambda / n`.
- The polynomial grid of [KAAL22], which is uniform in `rho^(1/7)`.

The last three end at a stopping time.
The default stopping time is `delta = 0.001` for VP and `delta = 0.002` for VE.

## Why the data end is singular

In the time `t` the derivative of the drift with respect to the state is `f + (c/2) g^2 / (alpha^2 s^2 + sigma^2)` for a Gaussian target.
It grows without bound as `s` and `t` go to zero.
A grid uniform in `t` sees this as a singular endpoint.
In the variable `lambda` nothing in the data-prediction form is large for one Gaussian, and what grows is the length `Lambda`, like `beta log(1/delta)`.

## Terms

- Score evaluation: one evaluation of the score, of `x0_hat` or of `eps_hat`. It is the unit of cost.
- Budget: the number `N` of score evaluations of a run.
- Stopping time: the last grid time `delta`. Stopping at `delta > 0` is called early stopping.
- Data end and noise end: the ends `t = delta` and `t = T` of the integration.
- Classical order: the weak order `p` of a method for a smooth problem on a fixed interval. [integrators.md](integrators.md) says for each method whether a source states it.
- Worst case over the width: the largest error over a fixed set of widths at one budget.

The works cited by keys such as [SSK21] are listed in [references.md](references.md).
