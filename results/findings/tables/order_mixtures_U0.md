# Mixtures, grid U0: the family M(s) and the target M-narrow

Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry few means that fewer than three budgets have enough trusted errors for a fit.

| method | p | M(s), VP, eta = 0 | M(s), VP, eta = 1 | M(s), VE, eta = 0 | M(s), VE, eta = 1 | M-narrow, VP, eta = 0 | M-narrow, VP, eta = 1 | M-narrow, VE, eta = 0 | M-narrow, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.26 | 0.86* | 1.40* | 1.18 | 1.60 | 1.03* | 1.30* |
| exponential Euler, noise form | 1 | 0.98 | 1.25 | 0.86* | 1.30* | 0.99 | 1.48 | 1.03* | 1.13* |
| exponential Euler, data form | 1 | 0.98 | 0.93 | 0.86* | 0.60* | 0.99 | 0.94 | 1.03* | 0.88* |
| stochastic Heun | 2 | 1.83* | 1.59* | 1.20* | 1.68* | 1.82* | 1.71* | 1.43* | 1.60* |
| two-stage Runge-Kutta in tau | 2 | 1.34* | 1.46* | 1.41* | 1.53* | 1.66 | 1.60* | 1.47* | 1.40* |
| Heun, midpoint noise coefficient | 2 | - | 1.59* | - | 1.68* | - | 1.71* | - | 1.60* |
| exponential midpoint, noise form | 2 | 1.21* | 1.46* | 1.17* | 1.65* | 2.06* | 1.69* | 1.40* | 1.54* |
| exponential midpoint, data form | 2 | 1.20* | 1.27* | 1.14* | 0.93* | 1.75* | 1.45* | 1.29* | 1.17* |
