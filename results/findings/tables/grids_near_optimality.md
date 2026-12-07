# Reach of the bound for the grid uniform in the sine of the angle, eta = 1

First order exponential step in data form. The bound compares the error of the variance on the grid uniform in the sine with its smallest value over all grids. It holds when the number of steps is above the number in the column steps needed. The factor is the bound on the ratio of the two errors at N = 64 steps. The true ratio is the Kullback-Leibler divergence on the grid uniform in the sine over that on the exact optimal grid. G(s) is the Gaussian target with width s.

| target | VP: steps needed | VP: factor of the bound at N = 64 | VP: true ratio at N = 64 | VE: steps needed | VE: factor of the bound at N = 64 | VE: true ratio at N = 64 |
|---|---|---|---|---|---|---|
| G(0.3) | 55.3 | 53.5 | 1.0071 | 298 | no bound | 1.0291 |
| G(0.2) | 36.2 | 5.30 | 1.0040 | 198 | no bound | 1.0242 |
| G(0.05) | 7.74 | 1.29 | 1.0003 | 48.0 | 16.1 | 1.0059 |
| G(0.03) | 4.06 | 1.14 | 1.0001 | 28.1 | 3.17 | 1.0027 |
| G(0.02) | 2.31 | 1.08 | 1.0000 | 18.1 | 1.94 | 1.0014 |
| G(0.005) | 0.216 | 1.01 | 1.0000 | 3.39 | 1.11 | 1.0000 |
