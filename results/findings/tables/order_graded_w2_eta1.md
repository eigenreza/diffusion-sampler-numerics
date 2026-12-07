# Grids graded to zero, Wasserstein-2, eta = 1, rule min(p, r beta)

Observed worst-case order over the data widths on the grids t_k = T (1 - k / N)^r. The mark d means that the entry is more than 0.15 away from the rule. The entry exact means that the error is at rounding level.

| method | p | VP, r = 1 | VP, r = 2 | VP, r = 3 | VP, r = 4 | VE, r = 1 | VE, r = 2 | VE, r = 3 | VE, r = 4 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.55 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 0.53 | 1.00 | 1.01 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 |
| exponential Euler, data form | 1 | 0.66 d | 1.00 | 1.00 | 1.00 | 0.89 | 0.99 | 1.00 | 1.00 |
| stochastic Heun | 2 | 0.58 | 1.00 | 1.50 | 2.01 | 1.00 | 2.00 | 2.73 d | 2.19 d |
| two-stage Runge-Kutta in tau | 2 | 0.54 | 1.00 | 1.54 | 2.01 | 1.00 | 2.32 d | 2.01 | 2.01 |
| Heun, midpoint noise coefficient | 2 | 0.58 | 1.00 | 1.50 | 2.01 | 1.00 | 2.00 | 2.93 d | 2.30 d |
| exponential midpoint, noise form | 2 | 0.55 | 1.00 | 1.50 | 2.00 | 1.00 | 2.00 | 2.51 d | 2.01 |
| exponential midpoint, data form | 2 | 0.54 | 1.33 d | 2.00 d | 2.00 | 1.00 | 1.98 | 1.99 | 2.00 |
