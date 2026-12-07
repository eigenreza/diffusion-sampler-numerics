# Diffusion sampler numerics

This project studies the samplers of diffusion models as numerical methods for differential equations, on targets for which the drift of the equation is known exactly.
It finds which pairs of sampler and time grid keep their order of convergence when the data become narrow and the stopping time becomes small.
It also asks where the points of the time grid should go when the number of score evaluations is fixed.

The demo runs at [diffusion-sampler-numerics.streamlit.app](https://diffusion-sampler-numerics.streamlit.app).

Author: Reza Azad Gholami

## Papers

[Order of convergence of diffusion samplers near the data end: uniformity in the data width and the stopping time](paper/order-near-data-end.pdf)

[Open-loop time grids for a first order exponential diffusion sampler: a closed form on Gaussian data and a comparison with feedback step-size control](paper/open-loop-time-grids.pdf)

Each paper gives the status of every statement, such as proved or observed.
Tables in the introduction of each paper list the statements with their status.

## The questions

A diffusion model turns data into noise by a fixed forward process, and a sampler runs that process backward.
The sampler integrates a differential equation from pure noise down to a small stopping time.
Each step calls the score, which is the gradient of the logarithm of the density of the noised data.
In practice the score is a trained network, and one call of it is the unit of cost.

The equation is singular at the data end, where the time and the noise level go to zero.
For narrow data and a small stopping time the derivative of the score is very large there.
An error bound has the form C N^(-p) for N calls of the score, where p is the order of the method.
Such a bound is of little use if the constant C grows without limit as the data width or the stopping time goes to zero.

The project asks two questions.

- For which samplers and time grids does the constant C stay bounded, whatever the data width and the stopping time are?
- For a fixed number of calls of the score, where should the points of the time grid go?

The first paper answers the first question, and the second paper answers the second.
The experiments on the second question are run by `python tasks.py grids` and `python tasks.py control`, and their tables are in `results/grids/tables/`.

All experiments use targets with an exact score, Gaussian laws and Gaussian mixtures, so no network is trained and every error is an error of the integrator alone.
For a Gaussian target the law of the output of each sampler is Gaussian, and its error is computed exactly, without sampling.

## Findings

The text between the two markers below is written by `python tasks.py findings` from the files in `results/`.
A check and a unit test fail when it disagrees with those files.
The terms are defined in [docs/setting.md](docs/setting.md), the samplers in [docs/integrators.md](docs/integrators.md) and the rules of measurement in [docs/evaluation.md](docs/evaluation.md).

<!-- findings:begin -->
Proved, for a Gaussian target with the exact score:

- The first order exponential sampler in data-prediction form has a relative error of at most (pi/8) h in the standard deviation for the deterministic equation. For the reverse stochastic equation its relative error in the variance is at most 2 h. Here h is the largest step in the logarithmic signal-to-noise ratio. Both bounds hold for every data width, every stopping time and every forward process.
- On a grid that ends at the data, the largest Wasserstein-2 error of the same deterministic sampler over all data widths lies between two explicit multiples of the noise-to-signal ratio at the last grid time before the end.
- For two stochastic Lawson schemes in data-prediction form the mean and the variance of the output are derived in closed form when the data are a single point. The constant of the square root of the Kullback-Leibler divergence is then proportional to the inverse noise level at the stopping time.

Observed, on exact errors for Gaussian targets with 8 to 16384 score evaluations:

- On the grid uniform in the logarithmic signal-to-noise ratio, 138 of 138 combinations of method, forward process, amount of noise and error measure keep the classical order of the method in the worst case over the data width. On the polynomial grid, which is uniform in the seventh root of the noise-to-signal ratio, the count is 136 of 138.
- For the deterministic sampler of the second proved statement, on the grid uniform in time that ends at the data and with at least 256 score evaluations, the computed worst case is 1.04 to 1.31 times the proved lower bound. The proved upper bound is 2.00 to 2.52 times the worst case.
- For the Lawson-Euler scheme in data-prediction form and the variance exploding (VE) process, the computed constant of the square root of the Kullback-Leibler divergence grows by a factor of 1000 over 3 decades of the stopping time.
- On the grid uniform in time that ends at the data, the worst-case order in the Wasserstein-2 distance lies between 0.46 and 0.66 for the variance preserving (VP) process and between 0.89 and 1.01 for the VE process, for every sampler that runs on this grid. For the methods of order two and the VP process the worst-case order of the variance lies between 1.02 and 1.31.
- On grids graded toward the data with exponent r, the worst-case order follows the rule min(p, r beta) in the Wasserstein-2 distance in 106 of 120 cases, and the rule min(p, 2 r beta) in the variance in 112 of 120 cases. Here p is the classical order and beta is the exponent of the noise level in time, one half for VP and one for VE.
- The validation of the integrators on problems with known solutions has 160 checks passed, 0 failed and 32 not assessed because the error is at rounding level.

Observed, on one-dimensional mixtures with 8 to 1024 score evaluations, as weak errors of eight test functions:

- On the grid uniform in the logarithmic signal-to-noise ratio and on the grid graded with exponent 4, the first order methods other than the Lawson schemes have observed orders between 0.90 and 1.08. The second order methods other than the Lawson schemes have observed orders between 1.56 and 4.85, so their slopes have not settled in this range of budgets.
- The study has 364 combinations of grid, method, target, forward process and amount of noise. Of these, 177 keep the classical order, which means that no slope between two successive budgets lies more than 0.2 below it. In 178 combinations one such slope does, and the other 9 have too few budgets for a fit. These orders hold in the range of budgets tested and are not limits.
- The weak errors on mixtures are computed by a deterministic recursion and not by sampling. A check against sampling finds the value of the recursion inside the 95 percent Monte Carlo interval for 126 of 128 expectations.
<!-- findings:end -->

## Findings on time grids

The second question is studied for the first order exponential sampler in data-prediction form with the amount of noise eta.
The target is Gaussian with the exact score.
For a target of one width s the angle is arctan(rho / s), where rho is the noise-to-signal ratio.
The closed-form grid has equal increments of the integral of cos^(eta^2) over the angle, so it takes the width s as an input.
It is compared with the grid uniform in the logarithmic signal-to-noise ratio, which is called the grid L below.
The two error measures are the Kullback-Leibler divergence and the Wasserstein-2 distance between the law of the output and the exact law.
[docs/time-grids.md](docs/time-grids.md) describes the grids, the targets and the rules of the comparison.
The proofs are in the second paper listed above.
The text between the two markers below is written by `python tasks.py findings` and is checked in the same way as the block above.

<!-- findings-grids:begin -->
Proved, for a Gaussian target of one width with the exact score:

- For the deterministic equation, eta = 0, the grid uniform in the angle is the only optimal grid, for every number of steps. This is known for the variance exploding (VE) process and the Kullback-Leibler divergence. The proof of this project covers every forward process and both error measures.
- For the reverse stochastic equation, eta = 1, the relative error of the variance has an exact formula on every grid. For every number of steps exactly one grid is optimal in both error measures, and its points follow from one scalar equation.
- For eta = 1 the error of the variance on the grid uniform in the sine of the angle is within an explicit factor of the smallest one, when the number of steps is large enough. The factor tends to one as the number of steps grows.
- Heun's method for the deterministic equation on the VE process leaves the variance of the output above the exact variance on every grid. The errors of its steps therefore cannot cancel.

Derived to leading order, with no bound for the remainder:

- For every eta the closed-form grid minimizes the leading term of the error of the variance among the grids that a positive density describes.

Observed, on exact errors for Gaussian targets:

- Where the optimal grid is known exactly, the error on the numerically optimized grid is compared with the error on the optimal grid. The two differ by at most 1e-6 in relative terms on 192 of 192 grids.
- The closed-form grid reaches some error at 64 score evaluations. On held-out targets of one width the grid L needs 2.08 to 8.67 times as many evaluations for the same error. On held-out targets with several widths the grid comes from a fixed-point equation, and the factor is 1.42 to 2.65.
- A closed-form grid built for a wrong width is compared with the grid L in the Kullback-Leibler divergence, in 288 cases for each wrong width. It is better than the grid L in 288 cases for half the width and in 288 cases for twice the width. For a quarter of the width and for four times the width the counts are 196 and 269. For a tenth of the width and for ten times the width they are 112 and 26.
- On a target with two well separated widths, the closed-form grid with one scale has 4.17 to 47.49 times the Kullback-Leibler divergence of the numerical optimum. The grid from the fixed-point equation has at most 1.18 times that divergence.
- For Heun's method the closed-form grid of the first order sampler has a larger error than the grid L in 96 of 96 comparisons.
- A step-size controller for Heun's method has its error estimate scaled by the spread of the law. It is compared with Heun's method on the grid L at equal numbers of score evaluations. At 8 and 16 evaluations its error is larger in 48 of 48 comparisons. The median ratio of the two errors is 0.57 at 32 and 0.31 at 64 evaluations for the variance preserving (VP) process, and 0.62 and 0.34 for the VE process. On the VE process its error is at least 2.02 times the error of Heun's method on a numerically optimized grid.

Observed, on two held-out mixtures with 8 to 256 score evaluations, as the largest trusted weak error over eight test functions:

- The closed-form grid takes the standard deviation of the mixture as its scale and is compared with the grid L. The largest ratio of the two errors is 0.52 for eta = 0, 0.74 for eta = 0.5 and 3.47 for eta = 1. A grid gains when this ratio is below 0.8, so there is a gain for eta = 0 and for eta = 0.5 and none for eta = 1.
- A case is a forward process and a width of the components, and there are 4 cases for each eta. The ratio is larger at 256 evaluations than at 8 in 4, 4 and 4 of these cases for eta = 0, 0.5 and 1. So the advantage of the closed-form grid shrinks as the number of evaluations grows. These statements hold in the range of budgets tested and are not limits.
<!-- findings-grids:end -->

## Reproduction

You need Python 3.11 or later.
The versions of the libraries are pinned in `requirements.txt`.

On Windows, in PowerShell:

```
py -3.11 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python tasks.py all
```

On Linux:

```
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python tasks.py all
```

The command `all` runs the unit tests, every experiment and the checks.
It writes the result files to `results/`, the figures to `figures/` and the findings above.
The run on mixtures takes most of the time, several hours on a laptop with eight cores.
The command `python tasks.py all --quick` runs a small configuration in about ten minutes and writes to folders named `quick`.
Each step also runs alone, and `python tasks.py --help` lists the steps.
[docs/reproduction.md](docs/reproduction.md) describes each step and the files it writes.

## Demo

The demo runs in the browser and has four pages.
The first page runs a sampler on a two-dimensional mixture and shows the cloud of samples at every step.
You choose the method, the time grid, the number of steps and the amount of noise.
The second page draws the error of every sampler against its cost on a Gaussian target, from the result files, and adds a run of your own as a point.
The third page draws five time grids on one time axis and gives their errors at the same number of steps.
The last page describes the study.

```
python -m pip install -r demo/requirements.txt
streamlit run demo/app.py
```

## Layout

- `src/sampler_numerics/` holds the package: forward processes, targets with exact scores, the samplers, the exact error on Gaussian targets and the weak error on mixtures.
- `src/sampler_numerics/experiments/` holds one module for each experiment.
- `tasks.py` is the entry point for tests, experiments and checks.
- `tests/` holds the unit tests.
- `results/` holds the result files, the tables and `manifest.json` with the software versions and a hash of every result file.
- `figures/` holds the figures.
- `paper/` holds the two papers as PDF files.
- `docs/` describes the setting, the samplers, the targets, the rules of measurement, the study of time grids and the reproduction, and lists the works cited in the code.
- `demo/` holds the demo.
- `tools/` holds the checks of the published files.

## License

The code is under the MIT license, see [LICENSE](LICENSE).
