# Cases on the grids graded to zero that leave the rule

Every case in which the observed worst-case order is more than 0.15 away from the rule, for the Wasserstein-2 distance and the error of the variance.

| process and eta | grading | method | measure | rule | observed |
|---|---|---|---|---|---|
| VP, eta = 0 | r = 1 | exponential midpoint, data form | variance | 1.00 | 1.15 |
| VP, eta = 0 | r = 2 | exponential midpoint, noise form | Wasserstein-2 | 1.00 | 2.15 |
| VP, eta = 0 | r = 2 | exponential midpoint, data form | Wasserstein-2 | 1.00 | 1.67 |
| VP, eta = 0 | r = 3 | two-stage Runge-Kutta in tau | Wasserstein-2 | 1.50 | 2.00 |
| VP, eta = 0 | r = 3 | exponential midpoint, noise form | Wasserstein-2 | 1.50 | 2.00 |
| VP, eta = 0 | r = 3 | exponential midpoint, data form | Wasserstein-2 | 1.50 | 2.00 |
| VP, eta = 1 | r = 1 | exponential Euler, data form | Wasserstein-2 | 0.50 | 0.66 |
| VP, eta = 1 | r = 1 | stochastic Heun | variance | 1.00 | 1.16 |
| VP, eta = 1 | r = 1 | Heun, midpoint noise coefficient | variance | 1.00 | 1.16 |
| VP, eta = 1 | r = 1 | exponential midpoint, data form | variance | 1.00 | 1.31 |
| VP, eta = 1 | r = 2 | exponential midpoint, data form | Wasserstein-2 | 1.00 | 1.33 |
| VP, eta = 1 | r = 3 | exponential midpoint, data form | Wasserstein-2 | 1.50 | 2.00 |
| VE, eta = 0 | r = 1 | exponential midpoint, data form | variance | 2.00 | 1.82 |
| VE, eta = 1 | r = 1 | Euler-Maruyama | variance | 1.00 | 2.00 |
| VE, eta = 1 | r = 1 | exponential midpoint, data form | variance | 2.00 | 1.55 |
| VE, eta = 1 | r = 2 | two-stage Runge-Kutta in tau | Wasserstein-2 | 2.00 | 2.32 |
| VE, eta = 1 | r = 2 | Heun, midpoint noise coefficient | variance | 2.00 | 3.60 |
| VE, eta = 1 | r = 3 | stochastic Heun | Wasserstein-2 | 2.00 | 2.73 |
| VE, eta = 1 | r = 3 | Heun, midpoint noise coefficient | Wasserstein-2 | 2.00 | 2.93 |
| VE, eta = 1 | r = 3 | exponential midpoint, noise form | Wasserstein-2 | 2.00 | 2.51 |
| VE, eta = 1 | r = 4 | stochastic Heun | Wasserstein-2 | 2.00 | 2.19 |
| VE, eta = 1 | r = 4 | Heun, midpoint noise coefficient | Wasserstein-2 | 2.00 | 2.30 |
