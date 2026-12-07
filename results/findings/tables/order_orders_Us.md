# Worst-case order on the grid uniform in time with the default stopping time

Observed order of the largest error over the data widths, in the number of score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry exact means that the error is at rounding level, and no fit that the error changes sign in the fitting range.

| method | p | Us, Wasserstein-2, VP, eta = 0 | Us, Wasserstein-2, VP, eta = 1 | Us, Wasserstein-2, VE, eta = 0 | Us, Wasserstein-2, VE, eta = 1 | Us, variance, VP, eta = 0 | Us, variance, VP, eta = 1 | Us, variance, VE, eta = 0 | Us, variance, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.99 | 1.09 | 0.99 | 1.13 | 1.00 | 1.00 | 0.98 | 2.14 |
| exponential Euler, noise form | 1 | 1.00 | 1.18 | 0.99 | 1.14 | 1.00 | 1.00 | 0.98 | 0.97 |
| exponential Euler, data form | 1 | 1.00 | 0.99 | 0.99 | 0.89* | 1.00 | 0.99 | 0.98 | 0.88* |
| Lawson-Euler, noise form | 1 | 1.00 | 1.37 | 1.12 | 1.47 | 0.99 | 1.01 | 1.04 | 2.36 |
| Lawson-Euler, data form | 1 | 0.89* | 0.77* | 0.17* | 0.03* | 0.86* | 0.66* | 0.07* | 0.00* |
| stochastic Heun | 2 | 2.01 | 1.96* | 1.26* | 2.04 | 1.96* | 2.11* | 2.00 | 4.07 |
| two-stage Runge-Kutta in tau | 2 | 2.08 | 1.99* | 2.87 | 2.88 | 1.94* | 2.18* | 5.71 | 5.76 |
| Heun, midpoint noise coefficient | 2 | - | 1.96* | - | 2.04 | - | 2.11* | - | 4.07 |
| exponential midpoint, noise form | 2 | 1.98 | 2.73* | 1.41* | 1.66* | 1.99 | 2.14 | 1.92 | 3.29 |
| exponential midpoint, data form | 2 | 1.89* | 1.76* | 1.30* | 1.06* | 1.99 | 1.94 | 1.89* | 1.55* |
| Lawson-Platen, noise form | 2 | 2.08 | 2.02* | 1.71* | 1.65* | 2.01 | 1.99 | 3.05 | 3.29 |
| Lawson-Platen, data form | 2 | 1.72* | 1.55* | 0.36* | 0.40* | 1.71* | 1.49* | 0.19* | 0.02* |
