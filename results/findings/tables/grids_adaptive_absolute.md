# Step-size control against fixed grids for Heun's method, error estimate taken as an absolute error

Deterministic equation, Gaussian targets, budget of N score evaluations with rejected steps counted. Each entry is the median or the largest ratio of the error of the controlled run to the error of a fixed grid. The ratios are taken over the targets and over the two measures, the Kullback-Leibler divergence and the Wasserstein-2 distance. L is the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7. The optimized grid is tuned to each target. Where its error is below 1e-20, the ratio to it is very large.

| process | N | median to L | largest to L | median to K | largest to K | median to optimized | largest to optimized |
|---|---|---|---|---|---|---|---|
| VP | 8 | 30.83 | 3884 | 7.43 | 6039 | 8.67e23 | 6.92e29 |
| VP | 16 | 9.17 | 153 | 3.12 | 37.51 | 2.70e25 | 4.35e30 |
| VP | 32 | 1.36 | 6.46 | 0.65 | 1.67 | 5.97e12 | 1.82e28 |
| VP | 64 | 2.73 | 109 | 1.48 | 10.43 | 2.59e14 | 2.15e28 |
| VE | 8 | 12.57 | 486 | 3.92 | 677 | 96.12 | 8900 |
| VE | 16 | 7.96 | 104 | 2.98 | 19.97 | 73.77 | 2005 |
| VE | 32 | 1.10 | 1.29 | 0.44 | 0.94 | 14.07 | 30.34 |
| VE | 64 | 0.32 | 0.49 | 0.12 | 0.36 | 3.43 | 7.80 |
