# Grids graded to zero, variance, eta = 0, rule min(p, 2 r beta)

Observed worst-case order over the data widths on the grids t_k = T (1 - k / N)^r. The mark d means that the entry is more than 0.15 away from the rule. The entry exact means that the error is at rounding level.

| method | p | VP, r = 1 | VP, r = 2 | VP, r = 3 | VP, r = 4 | VE, r = 1 | VE, r = 2 | VE, r = 3 | VE, r = 4 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 0.98 | 1.00 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 0.99 | 1.00 | 1.00 | 1.00 | 0.98 | 1.00 | 1.00 | 1.00 |
| exponential Euler, data form | 1 | 0.99 | 1.00 | 1.00 | 1.00 | 0.98 | 1.00 | 1.00 | 1.00 |
| stochastic Heun | 2 | 1.02 | 1.99 | 2.02 | 2.01 | 1.99 | 2.00 | 2.00 | 2.00 |
| two-stage Runge-Kutta in tau | 2 | 1.04 | 2.00 | 2.00 | 2.00 | 1.99 | 2.01 | 2.00 | 2.00 |
| exponential midpoint, noise form | 2 | 1.06 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |
| exponential midpoint, data form | 2 | 1.15 d | 1.99 | 2.00 | 2.00 | 1.82 d | 2.00 | 2.00 | 2.00 |
