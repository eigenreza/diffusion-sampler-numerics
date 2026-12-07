# Mixtures, grid Us: the family M(s) and the target M-narrow

Observed order of the largest trusted weak error over the test functions and the targets of the family, in the range of budgets from 8 to 1024 score evaluations. An asterisk means that the smallest local slope lies more than 0.2 below the classical order p. The entry few means that fewer than three budgets have enough trusted errors for a fit.

| method | p | M(s), VP, eta = 0 | M(s), VP, eta = 1 | M(s), VE, eta = 0 | M(s), VE, eta = 1 | M-narrow, VP, eta = 0 | M-narrow, VP, eta = 1 | M-narrow, VE, eta = 0 | M-narrow, VE, eta = 1 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.25 | 0.86* | 1.41* | 1.24 | 1.58 | 1.03* | 1.31* |
| exponential Euler, noise form | 1 | 0.99 | 1.20 | 0.86* | 1.31* | 1.00 | 1.43 | 1.03* | 1.14* |
| exponential Euler, data form | 1 | 0.99 | 0.93 | 0.86* | 0.60* | 1.00 | 0.94 | 1.03* | 0.88* |
| Lawson-Euler, noise form | 1 | 0.89* | 1.87 | 1.38* | 1.86 | 0.95 | 1.89* | 1.92* | 2.24 |
| Lawson-Euler, data form | 1 | 0.32* | 0.09* | 0.00* | 0.00* | 0.38* | 0.14* | 0.00* | 0.00* |
| stochastic Heun | 2 | 2.67* | 3.55 | 4.82 | 3.89 | 2.43* | 2.08* | 1.65* | 1.23* |
| two-stage Runge-Kutta in tau | 2 | 2.98* | 4.28 | few | 5.84 | 3.52* | 3.36* | few | few |
| Heun, midpoint noise coefficient | 2 | - | 3.55 | - | 3.89 | - | 2.11* | - | 1.42* |
| exponential midpoint, noise form | 2 | 1.87* | 2.77* | 3.37* | few | 2.37 | 3.11 | 2.23 | few |
| exponential midpoint, data form | 2 | 1.77* | 1.55* | 1.19* | 0.93* | 1.91 | 1.69* | 1.31* | 1.18* |
| Lawson-Platen, noise form | 2 | 2.14 | 2.81* | 3.48 | 2.60 | 2.16 | 2.49 | 3.08 | 2.21* |
| Lawson-Platen, data form | 2 | 0.71* | 0.70* | 0.37* | 0.13* | 0.79* | 0.33* | 0.01* | 0.00* |
