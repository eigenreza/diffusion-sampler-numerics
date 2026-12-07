# Worst-case order of the error of the variance on the grids L and K

Observed order of the largest error over the data widths, in the number of score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range.

| method | p | L, variance, VP, eta = 0 | L, variance, VP, eta = 1 | L, variance, VE, eta = 0 | L, variance, VE, eta = 1 | K, variance, VP, eta = 0 | K, variance, VP, eta = 1 | K, variance, VE, eta = 0 | K, variance, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.00 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 1.00 | 1.86 | 1.00 | 2.33 | 1.00 | 0.99 | 1.00 | 0.99 |
| exponential Euler, data form | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| Lawson-Euler, noise form | 1 | 0.99 | 1.92 | 0.99 | 2.29 | 0.99 | 0.97 | 0.99 | 0.98 |
| Lawson-Euler, data form | 1 | 0.99 | 0.95 | 0.98 | 0.93 | 0.98 | 0.93 | 0.97 | 0.90* |
| stochastic Heun | 2 | 1.99 | 2.00 | 2.00 | 2.02 | 1.99 | 2.00 | 2.00 | 2.01 |
| two-stage Runge-Kutta in tau | 2 | 2.00 | 2.00 | 2.01 | 2.01 | 2.00 | 2.01 | 2.00 | 2.01 |
| Heun, midpoint noise coefficient | 2 | - | 2.01 | - | 2.02 | - | 2.02 | - | 2.02 |
| exponential midpoint, noise form | 2 | 2.00 | 3.09 | 2.00 | 2.96 | 2.00 | 2.02 | 2.00 | 2.02 |
| exponential midpoint, data form | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |
| Lawson-Platen, noise form | 2 | 2.01 | 2.02 | 2.01 | 2.02 | 2.00 | 2.01 | 2.00 | 2.01 |
| Lawson-Platen, data form | 2 | 1.99 | 1.98 | 1.99 | 1.98 | 1.99 | 1.97 | 1.99 | 1.96 |
