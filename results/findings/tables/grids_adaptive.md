# Step-size control against fixed grids for Heun's method, error estimate scaled by the spread

Deterministic equation, Gaussian targets, budget of N score evaluations with rejected steps counted. Each entry is the median or the largest ratio of the error of the controlled run to the error of a fixed grid. The ratios are taken over the targets and over the two measures, the Kullback-Leibler divergence and the Wasserstein-2 distance. L is the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7. The optimized grid is tuned to each target. Where its error is below 1e-20, the ratio to it is very large.

| process | N | median to L | largest to L | median to K | largest to K | median to optimized | largest to optimized |
|---|---|---|---|---|---|---|---|
| VP | 8 | 12.11 | 717 | 4.04 | 19.71 | 8.18e23 | 6.92e29 |
| VP | 16 | 11.19 | 77.90 | 3.89 | 20.83 | 3.93e25 | 9.31e30 |
| VP | 32 | 0.57 | 1.84 | 0.24 | 0.40 | 2.92e12 | 2.45e27 |
| VP | 64 | 0.31 | 0.92 | 0.13 | 0.30 | 4.76e13 | 4.13e26 |
| VE | 8 | 6.20 | 133 | 3.41 | 26.69 | 45.91 | 1857 |
| VE | 16 | 9.70 | 104 | 3.17 | 19.97 | 67.61 | 2005 |
| VE | 32 | 0.62 | 0.79 | 0.29 | 0.70 | 6.42 | 16.79 |
| VE | 64 | 0.34 | 0.55 | 0.15 | 0.42 | 4.05 | 7.37 |
