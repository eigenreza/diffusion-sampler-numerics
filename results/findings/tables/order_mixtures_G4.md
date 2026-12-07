# Mixtures, grid G4: the family M(s) and the target M-narrow

Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry few means that fewer than three budgets have enough trusted errors for a fit.

| method | p | M(s), VP, eta = 0 | M(s), VP, eta = 1 | M(s), VE, eta = 0 | M(s), VE, eta = 1 | M-narrow, VP, eta = 0 | M-narrow, VP, eta = 1 | M-narrow, VE, eta = 0 | M-narrow, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.98 | 1.02 | 0.98 | 1.03 | 1.00 | 1.02 | 0.99 | 1.08 |
| exponential Euler, noise form | 1 | 0.98 | 1.08 | 0.98 | 0.90* | 0.99 | 1.02 | 0.99 | 1.03 |
| exponential Euler, data form | 1 | 0.98 | 0.97 | 0.98 | 0.93 | 0.99 | 0.99 | 0.99 | 0.98 |
| stochastic Heun | 2 | 1.91 | 2.07* | 2.04 | 2.44 | few | 2.09* | 2.70 | 2.62* |
| two-stage Runge-Kutta in tau | 2 | 2.00 | 1.94 | 2.00 | 2.11 | few | 1.88* | 2.04 | 2.48 |
| Heun, midpoint noise coefficient | 2 | - | 2.09* | - | 2.58 | - | 2.07* | - | 2.68* |
| exponential midpoint, noise form | 2 | 2.03 | 4.85* | 2.04 | 2.68 | 2.35 | 3.03* | 2.32* | 2.44* |
| exponential midpoint, data form | 2 | 1.97 | 1.94 | 1.96 | 1.87* | 1.77* | 2.04 | 1.56* | 2.01* |
