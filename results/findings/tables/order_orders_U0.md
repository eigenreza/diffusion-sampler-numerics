# Worst-case order on the grid uniform in time that ends at the data

Observed order of the largest error over the data widths, in the number of score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range.

| method | p | U0, Wasserstein-2, VP, eta = 0 | U0, Wasserstein-2, VP, eta = 1 | U0, Wasserstein-2, VE, eta = 0 | U0, Wasserstein-2, VE, eta = 1 | U0, variance, VP, eta = 0 | U0, variance, VP, eta = 1 | U0, variance, VE, eta = 0 | U0, variance, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.46* | 0.55* | 0.99 | 1.00 | 1.00 | 1.00 | 0.98 | 2.00 |
| exponential Euler, noise form | 1 | 0.53* | 0.53* | 0.99 | 1.00 | 0.99 | 0.97 | 0.98 | 0.97 |
| exponential Euler, data form | 1 | 0.53* | 0.66* | 0.99 | 0.89* | 0.99 | 0.98 | 0.98 | 0.88* |
| stochastic Heun | 2 | 0.46* | 0.58* | 1.00* | 1.00* | 1.02* | 1.16* | 1.99 | 2.00 |
| two-stage Runge-Kutta in tau | 2 | 0.52* | 0.54* | 1.00* | 1.00* | 1.04* | 1.09* | 1.99 | 2.00 |
| Heun, midpoint noise coefficient | 2 | - | 0.58* | - | 1.00* | - | 1.16* | - | 2.00 |
| exponential midpoint, noise form | 2 | 0.53* | 0.55* | 1.00* | 1.00* | 1.06* | 1.10* | 2.00 | 2.00 |
| exponential midpoint, data form | 2 | 0.53* | 0.54* | 1.01* | 1.00* | 1.15* | 1.31* | 1.82* | 1.55* |
