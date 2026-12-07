# The first order closed-form grid used with methods of order two

For the exponential midpoint rule in data form the ratio is the Kullback-Leibler divergence on the closed-form grid over that on the numerically optimized grid. Its range is taken over the forward processes and the Gaussian targets. For Heun's method with eta = 0 the count is taken over the Gaussian targets and the two measures. The ratio to L is the error on the closed-form grid over the error on the grid uniform in lambda. N is the number of score evaluations.

| method | quantity | N = 8 | N = 16 | N = 32 | N = 64 |
|---|---|---|---|---|---|
| exponential midpoint, eta = 0 | smallest ratio to the optimum | 1.31 | 1.34 | 1.43 | 1.50 |
| exponential midpoint, eta = 0 | median ratio to the optimum | 1.51 | 1.76 | 1.99 | 2.18 |
| exponential midpoint, eta = 0 | largest ratio to the optimum | 2.24 | 2.88 | 3.55 | 4.23 |
| exponential midpoint, eta = 1 | smallest ratio to the optimum | 1.34 | 1.35 | 1.35 | 1.48 |
| exponential midpoint, eta = 1 | median ratio to the optimum | 1.46 | 1.47 | 1.64 | 1.86 |
| exponential midpoint, eta = 1 | largest ratio to the optimum | 2.23 | 2.91 | 3.66 | 4.46 |
| Heun, VP | optimized grids with an error below 1e-20 | 12 of 12 | 12 of 12 | 10 of 12 | 10 of 12 |
| Heun, VP | smallest ratio to L | 4.55 | 3.78 | 5.39 | 8.44 |
| Heun, VP | largest ratio to L | 1106 | 30761 | 52457 | 51121 |
| Heun, VE | optimized grids with an error below 1e-20 | 0 of 12 | 0 of 12 | 0 of 12 | 0 of 12 |
| Heun, VE | smallest ratio to L | 4.08 | 3.31 | 2.10 | 1.31 |
| Heun, VE | largest ratio to L | 9033 | 4296 | 1800 | 716 |
