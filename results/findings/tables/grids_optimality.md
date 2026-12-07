# Optimality conditions at the numerically optimized grids

A case is a forward process, an objective and a Gaussian target, and it has one optimized grid for each budget N. The spread of the step derivatives is their largest difference, times the mean step, over the objective. The variation is the standard deviation of the local contributions over their mean. The spread of the three starts is the largest relative difference between the values that the quasi-Newton method reaches from them.

| quantity | exponential Euler, eta = 0 | exponential Euler, eta = 0.5 | exponential Euler, eta = 1 | exponential midpoint, eta = 0 | exponential midpoint, eta = 1 | all |
|---|---|---|---|---|---|---|
| cases | 32 | 32 | 32 | 32 | 32 | 160 |
| optimized grids | 128 | 128 | 128 | 128 | 128 | 640 |
| median spread of the step derivatives | 6.3e-8 | 3.9e-8 | 4.1e-8 | 1.5e-7 | 6.0e-8 | 5.7e-8 |
| largest spread of the step derivatives | 4.4e-6 | 1.4e-6 | 3.6e-7 | 2.5e-5 | 6.2e-6 | 2.5e-5 |
| optimized grids with a step at its lower bound | 0 | 0 | 0 | 0 | 0 | 0 |
| cases in which the variation falls with the budget | 31 | 31 | 31 | 31 | 31 | 155 |
| median variation at N = 8 | 0.082 | 0.13 | 0.34 | 0.11 | 0.24 | 0.12 |
| median variation at N = 16 | 0.041 | 0.072 | 0.25 | 0.044 | 0.16 | 0.047 |
| median variation at N = 32 | 0.021 | 0.037 | 0.11 | 0.021 | 0.067 | 0.024 |
| median variation at N = 64 | 0.010 | 0.019 | 0.047 | 0.010 | 0.024 | 0.013 |
| cases in which the three starts agree to 1e-6 | 32 | 28 | 30 | 22 | 20 | 132 |
| largest relative spread of the three starts | 3.1e-11 | 0.14 | 0.20 | 73933 | 13746 | 73933 |
| optimized grids on which the projected gradient method met its test from all three starts | 98 | 84 | 52 | 124 | 102 | 460 |
| optimized grids on which it met its test only from the closed-form start | 27 | 40 | 66 | 3 | 20 | 156 |
| optimized grids on which it met its test from no start | 0 | 0 | 1 | 0 | 1 | 2 |
| optimized grids on which it met its test from another set of starts | 3 | 4 | 9 | 1 | 5 | 22 |
