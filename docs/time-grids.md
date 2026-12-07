# Time grids for a fixed number of score evaluations

This page describes the second study of the project.
It asks where the points of the time grid should go when the number of score evaluations is fixed.
The notation is that of [setting.md](setting.md), and the samplers are those of [integrators.md](integrators.md).
The page gives the grids, the objective, the rules and the result files.
The findings are in the README and in the tables under `results/findings/tables/`.
The proofs and the full discussion are in the paper [Open-loop time grids for a first order exponential diffusion sampler: a closed form on Gaussian data and a comparison with feedback step-size control](../paper/open-loop-time-grids.pdf).

## The problem

The sampler is the first order exponential step in data form with the amount of noise `eta`.
The target is a Gaussian law with the exact score.
A grid has `n` steps with fixed ends, `T = t_0 > t_1 > ... > t_n = delta`.
The error is that of the law of the output at the last grid time, and it is computed exactly, without sampling.
Two measures are used, the Kullback-Leibler divergence of the numerical law from the exact law and the Wasserstein-2 distance.

A grid that is chosen before the run is called an open-loop grid here.
A step-size controller chooses each step from an error estimate during the run, and that is called feedback.

## The angle and the closed-form grid

Let the target have one width `s`, and let `rho = sigma / alpha` be the noise-to-signal ratio.
The angle is

```
theta = arctan(rho / s)
```

It is close to `pi/2` where the noise is large against the data, and it is small where the noise is small against the data.
The closed-form grid has equal increments of

```
G(theta) = integral from 0 to theta of cos(u)^(eta^2) du
```

For `eta = 0` it is uniform in `theta`, and for `eta = 1` it is uniform in `sin(theta)`.
The function `optimal_grids.law_grid` builds it.
It needs the width `s` of the data as an input.

The status of this grid depends on `eta`.

- For `eta = 0` it is the optimal grid for every number of steps. This is known for the VE process and the Kullback-Leibler divergence [SFK24].
- For `eta = 1` the optimal grid is another one. The ratios `r_k = sin(theta_(k+1)) / sin(theta_k)` of the optimal grid satisfy `r_k^4 = 2 r_(k-1)^2 - 1`, and the ends of the grid fix the first ratio. The function `optimal_grids.reverse_equation_optimal_grid` finds it by bisection. The closed-form grid is within an explicit factor of this optimum when the number of steps is large enough.
- For other values of `eta` the closed-form grid minimizes the leading term of the error, and no bound for the remainder is known.

## Several scales

A Gaussian target with several widths has no single angle.
Two grids are used for it.

- The first grid comes from a fixed-point equation for the density of the grid points (`optimal_grids.spectrum_law_grid`). It uses every variance of the target and is not a closed form.
- The second grid is the closed-form grid with one scale computed from the covariance `Sigma`, namely `s^2 = sqrt(trace(Sigma) / trace(Sigma^-1))`.

The tangent family of [SPZ26] is used for comparison.
It consists of the grids uniform in `arctan(rho / sqrt(gamma))` with a free scale `gamma` (`optimal_grids.tangent_grid`).

## The numerical optimum

The class `optimal_grids.GridObjective` computes the error at the end of a grid exactly, together with its gradient with respect to the steps.
The gradient comes from the adjoint of the recursion for the mean and the variance.
The steps are taken in `lambda`, and they are positive and sum to the length of the range of `lambda`.

Two methods minimize the objective.
A quasi-Newton method works on free variables whose softmax gives the share of each step.
A projected gradient method works on the steps themselves.
Each optimization starts from three grids, the grid uniform in `lambda`, the grid uniform in `t` and the closed-form grid, and the best value is kept.
The numerical optimum is computed for budgets up to 64.
It is the best value found and not a certified global optimum.

For one width and `eta = 0` or `eta = 1` the optimal grid is known without an optimizer.
The step `python tasks.py grids` stores the error on it, and a unit test compares it with the numerical optimum.

## Targets

| Name | Target | Role |
|---|---|---|
| `G(0.3)`, `G(0.03)` | Gaussian with one width | fitting |
| `G(0.2)`, `G(0.05)`, `G(0.02)`, `G(0.005)` | Gaussian with one width | held out |
| `spectrum` | Gaussian in ten dimensions with variances spaced logarithmically between 0.001 and 0.25 | held out |
| `two-scale` | Gaussian in ten dimensions with the width 0.5 in five directions and 0.01 in the other five | held out |
| mixtures | two normal components with equal weights at the distance 3, with the component width 0.2 or 0.02 | held out |

The fitting targets were used while the grids and the code were developed.
The held-out targets were used only in the final runs.
The stopping time is `delta = 0.001` for VP and `delta = 0.002` for VE.
The budgets are 8 to 1024 score evaluations on Gaussian targets and 8 to 256 on mixtures.

## Rules

These rules were fixed before the results on the held-out targets were read.

- A grid gains over another grid when the largest ratio of the two errors is below 0.8. The largest ratio is taken over the held-out targets and over all budgets, at equal numbers of score evaluations.
- The closed-form grid is compared with the numerical optimum through the ratio of the two errors, which must decrease toward one as the budget grows.
- On a mixture the closed-form grid takes the standard deviation of the whole mixture as its scale. A variant with the width of one component is reported apart, because it uses more than the covariance.
- On a mixture the error is the largest trusted weak error over the eight test functions of [test-bed.md](test-bed.md).

Two checks were added after the main results were read, and their settings were not fixed in advance.
The first builds the closed-form grid for a wrong width, 0.1 to 10 times the true one, and compares it with the grid for the right width and with the grid uniform in `lambda`.
The second compares the numerical optimum with the exact optimum where that is known.

## Step-size control

The feedback experiment uses Heun's method for the deterministic equation in the time `t`.
The Euler predictor and the Heun step form an embedded pair, and their difference is the error estimate.
The estimate is used in two ways, divided by the spread of the law at the end of the step or as it is.
A step is accepted when the estimate is at most a tolerance.
The tolerance is found by bisection so that the run uses at most the given number of score evaluations, rejected attempts counted.
The controlled run is then compared with fixed grids at the same number of evaluations.
The module `adaptive.py` holds the controller.

## Commands and result files

| Command | File | Content |
|---|---|---|
| `python tasks.py grids` | `results/grids/grids_vp.json`, `grids_ve.json` | errors of every grid on every Gaussian target, and the numerically optimized grids |
| | `results/grids/time_variable.json` | the projected gradient method with steps in `lambda` and with steps in `t` |
| | `results/grids/scale_factor.json` | the closed-form grid built for a wrong width |
| | `results/grids/exact_optimum.json` | errors on the exact optimal grids for one width, and the two numbers of the bound for `eta = 1` |
| | `results/grids/grids_mixtures.json` | weak errors of the grids on the held-out mixtures |
| | `results/grids/grid_summary.json`, `results/grids/tables/` | the comparisons of the grids as numbers and as tables |
| `python tasks.py control` | `results/grids/adaptive.json` | step-size control against fixed grids |
| `python tasks.py findings` | `results/findings/grids.json`, `results/findings/tables/grids_*.md` | the named numbers and the tables of the study, and the block of findings in the README |

Every file of `results/grids/` is listed with its hash in `results/manifest.json`.
The works cited on this page are listed in [references.md](references.md).
