# Evaluations that a usual schedule needs for the error of the closed-form grid at 64 evaluations, divided by 64

First order exponential step in data form. Each entry is the range over the held-out Gaussian targets, found by interpolation in the log-log plot. The entry not reached means that the schedule does not reach that error with 1024 evaluations on any target. A count in brackets gives the targets on which it is not reached. Us is the grid uniform in time, L the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7.

| process | eta | measure | grid L | grid K | grid Us |
|---|---|---|---|---|---|
| VP | 0 | Kullback-Leibler | 1.63 to 4.48 | 2.28 to 8.90 | 5.46 to 11.34 (not reached on 4 of 6) |
| VP | 0 | Wasserstein-2 | 1.83 to 4.48 | 2.40 to 8.90 | 2.39 to 5.46 (not reached on 3 of 6) |
| VP | 0.5 | Kullback-Leibler | 1.77 to 5.55 | 2.54 to 11.16 | 6.61 to 13.36 (not reached on 4 of 6) |
| VP | 0.5 | Wasserstein-2 | 1.97 to 5.55 | 2.65 to 11.16 | 2.80 to 6.61 (not reached on 3 of 6) |
| VP | 1 | Kullback-Leibler | 2.06 to 8.67 | 3.11 to 10.06 (not reached on 1 of 6) | 9.56 (not reached on 5 of 6) |
| VP | 1 | Wasserstein-2 | 2.24 to 8.67 | 3.14 to 10.06 (not reached on 1 of 6) | 3.84 to 9.55 (not reached on 3 of 6) |
| VE | 0 | Kullback-Leibler | 1.42 to 3.22 | 2.13 to 6.44 | not reached |
| VE | 0 | Wasserstein-2 | 1.93 to 3.22 | 2.19 to 6.44 | not reached |
| VE | 0.5 | Kullback-Leibler | 1.52 to 3.72 | 2.32 to 7.58 | not reached |
| VE | 0.5 | Wasserstein-2 | 2.07 to 3.72 | 2.40 to 7.58 | not reached |
| VE | 1 | Kullback-Leibler | 1.74 to 4.96 | 2.73 to 10.44 | not reached |
| VE | 1 | Wasserstein-2 | 2.33 to 4.96 | 2.82 to 10.44 | not reached |
