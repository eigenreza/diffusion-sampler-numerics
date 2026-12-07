# Worst-case order in the Kullback-Leibler divergence (half slope) on the grids L and K

Observed order of the largest error over the data widths, in the number of score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range.

| method | p | L, Kullback-Leibler, VP, eta = 0 | L, Kullback-Leibler, VP, eta = 1 | L, Kullback-Leibler, VE, eta = 0 | L, Kullback-Leibler, VE, eta = 1 | K, Kullback-Leibler, VP, eta = 0 | K, Kullback-Leibler, VP, eta = 1 | K, Kullback-Leibler, VE, eta = 0 | K, Kullback-Leibler, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 |
| exponential Euler, noise form | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.00 | 1.01 |
| exponential Euler, data form | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Lawson-Euler, noise form | 1 | 1.00 | 1.01 | 0.99 | 1.01 | 1.00 | 1.01 | 0.99 | 1.02 |
| Lawson-Euler, data form | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| stochastic Heun | 2 | 2.01 | 2.01 | 2.00 | 2.02 | 2.01 | 2.03 | 2.01 | 2.03 |
| two-stage Runge-Kutta in tau | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.03 | 2.01 | 2.03 |
| Heun, midpoint noise coefficient | 2 | - | 2.01 | - | 2.02 | - | 2.03 | - | 2.03 |
| exponential midpoint, noise form | 2 | 2.00 | 1.98 | 2.00 | 1.97 | 2.00 | 1.94 | 2.00 | 1.93* |
| exponential midpoint, data form | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | 2.00 | 1.99 |
| Lawson-Platen, noise form | 2 | 2.01 | 2.02 | 2.01 | 2.02 | 2.01 | 2.03 | 2.01 | 2.04 |
| Lawson-Platen, data form | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |
