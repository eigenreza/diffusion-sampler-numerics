# Worst-case order in the Wasserstein-2 distance on the grids L and K

Observed order of the largest error over the data widths, in the number of score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range.

| method | p | L, Wasserstein-2, VP, eta = 0 | L, Wasserstein-2, VP, eta = 1 | L, Wasserstein-2, VE, eta = 0 | L, Wasserstein-2, VE, eta = 1 | K, Wasserstein-2, VP, eta = 0 | K, Wasserstein-2, VP, eta = 1 | K, Wasserstein-2, VE, eta = 0 | K, Wasserstein-2, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 1.00 | 1.00 | 1.00 | 1.11 | 1.00 | 0.99 | 1.00 | 0.99 |
| exponential Euler, data form | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Lawson-Euler, noise form | 1 | 1.00 | 1.01 | 1.00 | 1.31 | 1.00 | 0.97 | 1.00 | 0.98 |
| Lawson-Euler, data form | 1 | 0.99 | 0.97 | 0.99 | 0.96 | 0.99 | 0.96 | 0.98 | 0.94 |
| stochastic Heun | 2 | 2.00 | 2.01 | 2.00 | 2.02 | 2.00 | 2.03 | 2.00 | 2.01 |
| two-stage Runge-Kutta in tau | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| Heun, midpoint noise coefficient | 2 | - | 2.01 | - | 2.02 | - | 2.03 | - | 2.02 |
| exponential midpoint, noise form | 2 | 2.00 | 2.06 | 2.00 | 2.63 | 2.00 | 2.02 | 2.00 | 2.02 |
| exponential midpoint, data form | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |
| Lawson-Platen, noise form | 2 | 2.01 | 2.02 | 2.01 | 2.02 | 2.00 | 2.01 | 2.00 | 2.01 |
| Lawson-Platen, data form | 2 | 1.99 | 1.99 | 1.99 | 1.98 | 1.99 | 1.97 | 1.99 | 1.97 |
