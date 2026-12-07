# Grids graded to zero, Wasserstein-2, eta = 0, rule min(p, r beta)

Observed worst-case order over the data widths on the grids t_k = T (1 - k / N)^r. The mark d means that the entry is more than 0.15 away from the rule. The entry exact means that the error is at rounding level.

| method | p | VP, r = 1 | VP, r = 2 | VP, r = 3 | VP, r = 4 | VE, r = 1 | VE, r = 2 | VE, r = 3 | VE, r = 4 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.46 | 1.00 | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 0.53 | 1.00 | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 |
| exponential Euler, data form | 1 | 0.53 | 1.00 | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 |
| stochastic Heun | 2 | 0.46 | 1.00 | 1.50 | 2.00 | 1.00 | 2.00 | 2.00 | 2.00 |
| two-stage Runge-Kutta in tau | 2 | 0.52 | 1.00 | 2.00 d | 2.00 | 1.00 | 2.05 | 2.00 | 2.01 |
| exponential midpoint, noise form | 2 | 0.53 | 2.15 d | 2.00 d | 2.00 | 1.00 | 2.00 | 2.00 | 2.00 |
| exponential midpoint, data form | 2 | 0.53 | 1.67 d | 2.00 d | 2.00 | 1.01 | 2.00 | 2.00 | 2.00 |
