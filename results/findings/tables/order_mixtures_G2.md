# Mixtures, grid G2: the family M(s) and the target M-narrow

Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry few means that fewer than three budgets have enough trusted errors for a fit.

| method | p | M(s), VP, eta = 0 | M(s), VP, eta = 1 | M(s), VE, eta = 0 | M(s), VE, eta = 1 | M-narrow, VP, eta = 0 | M-narrow, VP, eta = 1 | M-narrow, VE, eta = 0 | M-narrow, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.01 | 0.97 | 1.20 | 1.00 | 1.03 | 0.99 | 1.36 |
| exponential Euler, noise form | 1 | 0.99 | 1.01 | 0.97 | 1.05 | 0.99 | 1.01 | 0.99 | 1.25 |
| exponential Euler, data form | 1 | 0.99 | 0.97 | 0.97 | 0.88* | 0.99 | 0.99 | 0.99 | 0.95 |
| stochastic Heun | 2 | 1.94 | 2.06 | 1.96* | 2.65* | 1.96* | 2.16* | 1.98* | 2.91* |
| two-stage Runge-Kutta in tau | 2 | 2.00 | 1.95 | 2.03 | 2.12 | few | 2.02* | 2.31 | 2.95* |
| Heun, midpoint noise coefficient | 2 | - | 1.96* | - | 3.25* | - | 2.15* | - | 3.01* |
| exponential midpoint, noise form | 2 | 2.01 | 3.17* | 1.98 | 2.72* | 2.12 | 2.58* | 1.98* | 2.46* |
| exponential midpoint, data form | 2 | 1.98 | 1.95 | 1.95 | 1.67* | 1.79* | 2.05 | 1.85* | 1.83* |
