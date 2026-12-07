# The test bed

This page lists the targets, their exact scores and the reference quantities against which the samplers are measured.
The notation is that of [setting.md](setting.md).

## Gaussian targets

The targets are `N(1, s^2)` for eight widths.

```
s in { 1, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001, 0 }
```

This set is called the dial, and `s = 0` is a point mass.
The law at the time `t` is `N(alpha m, alpha^2 s^2 + sigma^2)` with `m = 1`, and its score is

```
score(x, t) = - ( x - alpha m ) / ( alpha^2 s^2 + sigma^2 ),     m = 1.
```

The reference quantity is the exact law at the last grid time, `N(alpha m, alpha^2 s^2 + sigma^2)` at `t = delta`.
The law of the output of a sampler is Gaussian as well.
Its mean and variance follow from an affine recursion, one multiplication and one addition per step, which `gaussian.py` evaluates in floating point arithmetic.
No samples are drawn, so the errors on Gaussian targets carry no sampling error.

## Mixtures

The targets are mixtures of two normal laws in one dimension.

- The family `M(s)` has the means `-1` and `1`, the weights `0.3` and `0.7`, and the common standard deviation `s` from the dial.
- The target `M-narrow` has the components `N(-1, 0.5^2)` and `N(1, 0.01^2)` with equal weights.

For a mixture with the weights `w_i`, the means `m_i` and the standard deviations `s_i`, the law at the time `t` is a mixture again.

```
p_t(x) = sum_i w_i N( x ; alpha m_i , v_i ),     v_i = alpha^2 s_i^2 + sigma^2,
score(x, t) = sum_i r_i(x) ( alpha m_i - x ) / v_i,     r_i(x) = w_i N( x ; alpha m_i , v_i ) / p_t(x).
```

The code in `targets.py` evaluates the weights `r_i` in logarithms, so the score stays accurate far from the modes.
The target `M(0)` is not used on grids that end at `t = 0`, because the law at the last grid time is then a pair of point masses.

The reference quantity is the expectation of a test function under the exact law at the last grid time.
The test functions are `x`, `x^2`, and `cos(w x)` and `sin(w x)` for `w` in `{1, 2, 5}`.
For these functions the exact expectations under a mixture of normal laws are known in closed form.

## Weak errors on mixtures without sampling

The weak error of a test function `phi` is the expectation of `phi` under the output minus its expectation under the exact law.
The module `weak1d.py` computes it by a backward recursion.
Let `Phi_k(x, xi)` be one step of the method from `t_k` to `t_{k+1}`.

```
u_n = phi,     u_k(x) = E[ u_{k+1}( Phi_k(x, xi) ) ].
```

The expectation of `phi` under the output is then the integral of `u_0` against the exact law `p_T`.
The expectation over `xi` is computed by a Gauss-Hermite rule.
A method with one normal input uses 32 nodes, and a method with two inputs uses 16 nodes for each.
Each `u_k` is stored as a piecewise polynomial of degree 8 on a mesh that is rebuilt at every grid time from the exact law at that time.

Every computation is repeated at half the resolution, with mesh elements twice as wide and half as many quadrature nodes.
An error is trusted when the two results differ by at most one percent of the error.
Errors that are not trusted are left out of every table.

## Check of the recursion against sampling

The command `python tasks.py crosscheck` compares the recursion with a Monte Carlo run.
The setting is VP with `eta = 1` on the grid uniform in `lambda`, the targets `M(0.03)` and `M-narrow`, the budgets 16 and 64, and four methods.
The four methods are the Euler-Maruyama method, the exponential Euler step in data form, the stochastic Heun scheme and the exponential midpoint rule in data form.
Each expectation gets a 95 percent interval from batches of samples with fixed seeds.
The table `results/order/tables/mixture_monte_carlo.md` lists the outcome.

## Problems for the validation of the integrators

The command `python tasks.py validate` runs every method on problems with known laws on the window from `T` down to `0.1 T`, where the sampling equation is smooth.
In this part VE uses `T = 10`.

- Part V1 uses the normal target with the mean `0.8` and the variance `0.5`. The errors of its mean and of its variance are computed exactly.
- Part V2 uses a mixture with the modes `-1` and `1`, the weights `0.3` and `0.7` and the standard deviation `0.5`, with weak errors from the recursion.
- Part V3 measures the strong error for `eta = 1` on both targets against a reference solution of the stochastic Heun scheme on a fine grid of 65536 steps, driven by the same Brownian path.
