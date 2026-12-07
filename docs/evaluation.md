# How the samplers are measured

This page lists the error measures, the intervals and the rules by which an order is read from a sequence of errors.
The rules were fixed before the experiments were run.
The one change made after a first run is reported in the section on the validation of the integrators.
The notation is that of [setting.md](setting.md).
The targets, the dial of widths and the rule for a trusted error are described in [test-bed.md](test-bed.md).

## Error measures on Gaussian targets

Let the output have the law `N(mu, v)` and let the exact law at the last grid time be `N(mu*, v*)`.
Five measures are reported side by side.

```
error of the mean             mu - mu*
error of the variance         v - v*
error of the second moment    v + mu^2 - v* - mu*^2
Wasserstein-2 distance        W2 = sqrt( (mu - mu*)^2 + ( sqrt(v) - sqrt(v*) )^2 )
Kullback-Leibler divergence   KL = (1/2) [ v/v* - 1 - log(v/v*) + (mu - mu*)^2 / v* ]
```

The divergence is that of the numerical law from the exact law.
It is quadratic in the errors of the moments, so its square root is the quantity whose order is reported.
It is not defined for a point mass on a grid that ends at `t = 0`, and it is left out there.
At a point mass on such a grid, `W2^2 = (mu - mu*)^2 + v`.
If the variance has the order `q` and the error of the mean has at least the order `q/2`, the Wasserstein-2 distance has the order `q/2`, for any method.

## Budgets and the worst case

The budgets are `N = 8, 16, ..., 16384` score evaluations on Gaussian targets and `N = 8, ..., 1024` on mixtures.
All orders are orders in `N`.
The worst case over the width is the largest error over the dial at each budget.
On mixtures the error of a method on a target is the largest trusted weak error over eight test functions.
For the family `M(s)` it is also the largest over the widths.

## Rules for an observed order

- The observed order of a sequence of errors at doubling budgets is the least-squares slope of the logarithm of the error against `log(1/N)`.
- The fit uses five consecutive doublings of the budget, the last five at which the error is still above 100 times its rounding level. The rounding level is `1e-13` for the moments and for the Wasserstein-2 distance.
- No order is assigned when the error changes sign in that range.
- The local slope between `N` and `2N` is the base-two logarithm of the ratio of the two errors.
- A method of classical order `p` keeps its order when every local slope in the fitting range is at least `p - 0.2`. Otherwise the entry is marked as reduced, with an asterisk in the tables.
- A constant of a worst-case error is that error times `N^p` at the largest budget of the fitting range.
- On mixtures a budget enters a fit when at least half of its errors are trusted. A row with fewer than three such budgets gets no order and the entry `few`.

## The rule for graded grids

The graded grid with the exponent `r` is `t_k = T (1 - k/n)^r`.
On these grids the observed worst-case order is compared with two rules.

```
min(p, r beta)       for the Wasserstein-2 distance
min(p, 2 r beta)     for the errors of the moments
```

Here `beta` is the noise exponent.
An observed order within 0.15 of the rule counts as agreement.
The first rule was fixed from pilot computations, and the second was stated as a hypothesis before the full runs.
The cases that leave the rules are listed in `results/findings/tables/order_graded_exceptions.md`.

## Intervals

The errors on Gaussian targets and the weak errors on mixtures are computed without sampling, so they have no sampling error.
Two parts of the project use samples, each with fixed seeds.

- The check of the recursion against sampling uses 20 batches of 50000 samples. Each expectation gets a 95 percent confidence interval from the t distribution of the batch means.
- The strong errors of the validation use 20 batches of 100 paths. The reported error is the mean over the batches, with an interval from the t distribution of the batch means.

## Validation of the integrators

A check passes when the observed order is at least the expected order minus 0.2.
The expected weak order is the classical order, and the expected strong order is one.
A check is not assessed when the error is at rounding level.

The ranges of this part were changed once.
In a first run, part V1 stopped at 4096 steps and part V3 used coarse grids of 8 to 256 steps.
Three checks were then below the threshold, one in V1 and two in V3.
In all three the local slopes rise toward the expected order as the number of steps grows.
The ranges were extended to 16384 steps in V1 and to 1024 steps in V3, and the rule and the threshold were left unchanged.
With the extended ranges all checks pass.
The table `results/findings/tables/order_validation.md` gives the counts.

## Where the numbers come from

The command `python tasks.py findings` reads the result files and writes every quoted number, with its source file, to `results/findings/order.json`.
The tables of the paper and the findings of the README are built from that file and from the tables next to it.
A unit test recomputes the file from the result files, and a check compares the README with it.
