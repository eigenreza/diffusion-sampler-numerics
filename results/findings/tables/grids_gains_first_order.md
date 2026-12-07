# Largest ratio of the error of the closed-form grid to the error of a usual schedule, exponential Euler step in data form

Each ratio is the largest over the held-out Gaussian targets and the budgets from 8 to 1024 score evaluations. The error is the Kullback-Leibler divergence or the Wasserstein-2 distance. Us is the grid uniform in time, L the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7. The verdict is gain when the largest ratio is below 0.8 for all three schedules.

| process | eta | measure | largest ratio to Us | largest ratio to L | largest ratio to K | verdict |
|---|---|---|---|---|---|---|
| VP | 0 | Kullback-Leibler | 0.21 | 0.41 | 0.24 | gain |
| VP | 0 | Wasserstein-2 | 0.45 | 0.59 | 0.47 | gain |
| VP | 0.5 | Kullback-Leibler | 0.23 | 0.37 | 0.23 | gain |
| VP | 0.5 | Wasserstein-2 | 0.46 | 0.56 | 0.46 | gain |
| VP | 1 | Kullback-Leibler | 0.29 | 0.35 | 0.25 | gain |
| VP | 1 | Wasserstein-2 | 0.51 | 0.56 | 0.48 | gain |
| VE | 0 | Kullback-Leibler | 0.03 | 0.53 | 0.24 | gain |
| VE | 0 | Wasserstein-2 | 0.17 | 0.56 | 0.50 | gain |
| VE | 0.5 | Kullback-Leibler | 0.03 | 0.49 | 0.23 | gain |
| VE | 0.5 | Wasserstein-2 | 0.18 | 0.54 | 0.49 | gain |
| VE | 1 | Kullback-Leibler | 0.05 | 0.47 | 0.27 | gain |
| VE | 1 | Wasserstein-2 | 0.23 | 0.55 | 0.51 | gain |
