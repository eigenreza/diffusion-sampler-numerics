# Largest ratio of the error of the closed-form grid to the error of a usual schedule, exponential midpoint step in data form

Each ratio is the largest over the held-out Gaussian targets and the budgets from 8 to 1024 score evaluations. The error is the Kullback-Leibler divergence or the Wasserstein-2 distance. Us is the grid uniform in time, L the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7. The verdict is gain when the largest ratio is below 0.8 for all three schedules.

| process | eta | measure | largest ratio to Us | largest ratio to L | largest ratio to K | verdict |
|---|---|---|---|---|---|---|
| VP | 0 | Kullback-Leibler | 0.14 | 0.59 | 0.24 | gain |
| VP | 0 | Wasserstein-2 | 0.34 | 0.70 | 0.45 | gain |
| VP | 1 | Kullback-Leibler | 0.22 | 0.48 | 0.32 | gain |
| VP | 1 | Wasserstein-2 | 0.42 | 0.63 | 0.49 | gain |
| VE | 0 | Kullback-Leibler | 0.07 | 0.79 | 0.37 | gain |
| VE | 0 | Wasserstein-2 | 0.29 | 0.65 | 0.60 | gain |
| VE | 1 | Kullback-Leibler | 0.16 | 0.82 | 0.53 | no gain against L |
| VE | 1 | Wasserstein-2 | 0.40 | 0.62 | 0.59 | gain |
