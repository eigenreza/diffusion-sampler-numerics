# Mixtures, grid L: the family M(s) and the target M-narrow

Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry few means that fewer than three budgets have enough trusted errors for a fit.

| method | p | M(s), VP, eta = 0 | M(s), VP, eta = 1 | M(s), VE, eta = 0 | M(s), VE, eta = 1 | M-narrow, VP, eta = 0 | M-narrow, VP, eta = 1 | M-narrow, VE, eta = 0 | M-narrow, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.01 | 1.02 | 0.98 | 1.02 | 0.99 | 1.02 | 0.99 | 1.05 |
| exponential Euler, noise form | 1 | 0.98 | 1.00 | 0.98 | 1.01 | 1.00 | 1.02 | 0.99 | 1.03 |
| exponential Euler, data form | 1 | 0.98 | 0.96 | 0.98 | 0.95 | 1.00 | 0.99 | 0.99 | 0.99 |
| Lawson-Euler, noise form | 1 | 0.86* | 1.05 | 0.86* | 1.07 | 0.91* | 1.04 | 0.92* | 1.05 |
| Lawson-Euler, data form | 1 | 0.80* | 0.53* | 0.74* | 0.43* | 0.88* | 0.73* | 0.83* | 0.61* |
| stochastic Heun | 2 | 1.98 | 2.02 | 2.06 | 2.21 | 2.33 | 2.23* | 3.11 | 2.34* |
| two-stage Runge-Kutta in tau | 2 | 2.07 | 2.10 | 1.92* | 2.10 | few | 1.88* | 1.80* | 2.18 |
| Heun, midpoint noise coefficient | 2 | - | 1.96* | - | 2.24 | - | 2.24* | - | 2.34* |
| exponential midpoint, noise form | 2 | 2.03 | 2.60* | 2.03 | 2.75* | 2.43 | 2.25* | 2.55 | 2.38* |
| exponential midpoint, data form | 2 | 1.97 | 1.92* | 1.97 | 1.91* | 1.76* | 2.03 | 1.69* | 2.03 |
| Lawson-Platen, noise form | 2 | 2.17 | 2.12* | 2.18 | 2.34 | 2.89 | 2.45* | 2.92 | 2.51* |
| Lawson-Platen, data form | 2 | 1.86* | 1.61* | 1.82* | 1.49* | 1.67* | 1.77* | 1.35* | 1.67* |
