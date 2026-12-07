# The samplers

This page defines the twelve samplers as they are implemented in `integrators.py`, each with its source.
The notation is that of [setting.md](setting.md).

A step goes from `t_a` to `t_b < t_a`.
We write `D = t_a - t_b` for the step in `t` and `h = lambda(t_b) - lambda(t_a) > 0` for the step in `lambda`.
The drift of the sampling equation is `F(t, x) = f(t) x - (c/2) g(t)^2 score(x, t)` and its noise coefficient is `G(t) = eta g(t)`.
Every `xi` is a vector of independent standard normal variables, drawn anew in each step.
One evaluation of `F`, of `x0_hat` or of `eps_hat` is one score evaluation.

| Method | Order | Evaluations per step | Source |
|---|---|---|---|
| Euler-Maruyama | 1 | 1 | explicit Euler step in `t`, as used for the sampling equation in [SSK21] |
| exponential Euler, noise form | 1 | 1 | first order scheme of [LZB22] for `eta = 0`, of [GFT23] for `eta = 1` |
| exponential Euler, data form | 1 | 1 | first order scheme of [LZB25] |
| Lawson-Euler, noise form | 1 | 1 | scheme (2.13) of [DKM21] on the noise-prediction form |
| Lawson-Euler, data form | 1 | 1 | scheme (2.13) of [DKM21] on the data-prediction form |
| stochastic Heun | 2 | 2 | Heun's method as in [KAAL22] for `eta = 0`; for `eta > 0` the scheme RI6 of [R09] as printed in [DR09], reduced to additive noise |
| two-stage Runge-Kutta in tau | 2 | 2 | member of the additive-noise class of [D10], run in the time `tau`, the integral of `g^2` |
| Heun, midpoint noise coefficient | 2 | 2 | obtained from the method BDK1 of [BDK26]; run for `eta > 0` only |
| exponential midpoint, noise form | 2 | 2 | second order scheme of [LZB22] for `eta = 0`; two-stage scheme of [GFT23] for `eta = 1` |
| exponential midpoint, data form | 2 | 2 | single-step second order scheme of [LZB25] with the midpoint; for `eta > 0` with the two-part noise of [GFT23], combined for this project |
| Lawson-Platen, noise form | 2 | 2 | scheme (7.2) of [DKM21] on the noise-prediction form, reduced to additive noise |
| Lawson-Platen, data form | 2 | 2 | scheme (7.2) of [DKM21] on the data-prediction form, reduced to additive noise |

The order in the table is the classical weak order, the order for a smooth problem on a fixed interval.
For most rows the source states it.
Five rows hold a scheme that was reduced, obtained or combined for this project, and their order two is that of the scheme they come from.
A sixth row, the exponential midpoint rule in noise form, uses the two-stage scheme of [GFT23] for `eta = 1`, for which [GFT23] proves weak order one.
The command `python tasks.py validate` measures the order of every method on problems with known solutions, and its checks of order two pass for these six rows.

## Methods in the time t

The Euler-Maruyama method is

```
x_b = x_a - F(t_a, x_a) D + G(t_a) sqrt(D) xi.
```

The stochastic Heun scheme is

```
X   = x_a - F(t_a, x_a) D + G(t_a) sqrt(D) xi,
x_b = x_a - (1/2) ( F(t_a, x_a) + F(t_b, X) ) D + (1/2) ( G(t_a) + G(t_b) ) sqrt(D) xi.
```

For `eta > 0` this is what the scheme RI6 becomes for a noise coefficient that does not depend on the state.
The reduction was made for this project, and a normal variable replaces the three-point variable of the source.

The Heun scheme with midpoint noise coefficient has the same predictor `X` and the update

```
x_b = x_a - (1/2) ( F(t_a, x_a) + F(t_b, X) ) D + G(t_a - D/2) sqrt(D) xi.
```

It follows from the method BDK1 of [BDK26] when the time is appended to the state, so that the equation is autonomous.
The scheme was not invented for this project, and for a constant noise coefficient it is the stochastic Heun scheme.
Its weak order two is proved for a constant noise coefficient in [D10].
For the time-dependent coefficient of the sampling equation its order is reported as observed.

## The two-stage Runge-Kutta scheme in tau

In the time `tau(t)`, the integral of `g^2` from `0` to `t`, the noise coefficient of the sampling equation is the constant `eta`.
With `H = tau(t_a) - tau(t_b)` and `F~ = F / g^2` the scheme is

```
X   = x_a - H F~(t_a, x_a) + eta sqrt(H) xi,
x_b = x_a - (H/2) ( F~(t_a, x_a) + F~(t_b, X) ) + eta sqrt(H) xi.
```

It is the member of the class of [D10] with the weights `(1/2, 1/2)`, the stage coefficient `1` and the noise vector `(0, 1)`.

## Exponential methods

The exponential Euler step holds the prediction, `x0_hat` or `eps_hat`, constant over a step and integrates the linear part and the noise exactly.
Write a step as

```
x_b = P(a, b) x_a + W(a, b) M(x_a, t_a) + S(a, b) xi,
```

where `M` is `x0_hat` in data form and `eps_hat` in noise form.

```
data form:    P = (alpha_b / alpha_a) exp(-c h),   W = alpha_b ( 1 - exp(-c h) ),   S = sigma_b sqrt( 1 - exp(-2 eta^2 h) )
noise form:   P = alpha_b / alpha_a,               W = - c sigma_b ( exp(h) - 1 ),   S = eta sigma_b sqrt( exp(2h) - 1 )
```

For a step to `t_b = 0` the data form returns `x0_hat(x_a, t_a)`.
The noise form returns `x_a / alpha_a - c rho_a eps_hat(x_a, t_a) + eta rho_a xi`.

The exponential midpoint rule uses the time `t_s` at which `lambda = lambda(t_a) + h/2`, and two normal inputs.

```
u   = P(a, s) x_a + W(a, s) M(x_a, t_a) + S(a, s) xi_1,
x_b = P(a, b) x_a + W(a, b) M(u, t_s) + P(s, b) S(a, s) xi_1 + S(s, b) xi_2.
```

The two inputs are the exact stochastic integrals over the two halves of the step.
On a step that ends at `t_b = 0` the midpoint in `lambda` does not exist, and the rule takes the exponential Euler step of its form.

## Lawson schemes

A Lawson scheme solves the linear part exactly and applies a standard scheme to the rest after a change of variables.
It does not integrate the forcing or the noise exactly.
In the variables `z = x / alpha` and `lambda` the sampling equation is

```
dz = [ A z + g0(lambda, z) ] dlambda + gamma(lambda) dW,     gamma = sqrt(2) eta exp(-lambda).
```

In data form `A = -c` and `g0 = c x0_hat`.
In noise form `A = 0` and `g0 = - c exp(-lambda) eps_hat`.
Let `E = exp(A h)`.
The Lawson-Euler scheme, scheme (2.13) of [DKM21], is

```
z_b = E [ z_a + g0(lambda_a, z_a) h + gamma(lambda_a) sqrt(h) xi ],     x_b = alpha_b z_b.
```

The Lawson-Platen scheme is scheme (7.2) of [DKM21], whose underlying scheme [DKM21] attributes to [KP92].
For a noise coefficient that does not depend on the state it becomes

```
Hs  = z_a + g0(lambda_a, z_a) h + gamma(lambda_a) sqrt(h) xi,
z_b = E z_a + (h/2) [ E g0(lambda_a, z_a) + g0(lambda_b, E Hs) ] + (1/2) [ E gamma(lambda_a) + gamma(lambda_b) ] sqrt(h) xi,
x_b = alpha_b z_b.
```

The reduction was made for this project, and a normal variable is used for the increment.
The Lawson schemes need `t_b > 0`, so they are not run on grids that end at `t = 0`.

## Budgets and last steps

A method with two evaluations per step takes `N/2` steps, rounded down, for the budget `N`.
On a grid that ends at `t = 0` the stochastic Heun scheme, the Heun scheme with midpoint noise coefficient and the Runge-Kutta scheme in `tau` replace the last step by their predictor.
The exponential midpoint rules replace it by the exponential Euler step.
These methods then use one evaluation less than the budget.

The works cited by keys are listed in [references.md](references.md).
