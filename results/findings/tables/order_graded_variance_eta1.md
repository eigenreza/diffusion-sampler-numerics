# Grids graded to zero, variance, eta = 1, rule min(p, 2 r beta)

Observed worst-case order over the data widths on the grids t_k = T (1 - k / N)^r. The mark d means that the entry is more than 0.15 away from the rule. The entry exact means that the error is at rounding level.

| method | p | VP, r = 1 | VP, r = 2 | VP, r = 3 | VP, r = 4 | VE, r = 1 | VE, r = 2 | VE, r = 3 | VE, r = 4 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 2.00 d | 1.01 | 1.00 | 1.00 |
| exponential Euler, noise form | 1 | 0.97 | 1.01 | 1.01 | 1.01 | 0.97 | 0.99 | 0.99 | 0.99 |
| exponential Euler, data form | 1 | 0.98 | 1.00 | 1.00 | 1.00 | 0.88 | 0.99 | 0.99 | 0.99 |
| stochastic Heun | 2 | 1.16 d | 2.00 | 2.00 | 2.01 | 2.00 | 2.03 | 2.02 | 2.02 |
| two-stage Runge-Kutta in tau | 2 | 1.09 | 2.00 | 2.00 | 2.01 | 2.00 | 2.01 | 2.01 | 2.01 |
| Heun, midpoint noise coefficient | 2 | 1.16 d | 2.00 | 2.01 | 2.01 | 2.00 | 3.60 d | 2.03 | 2.02 |
| exponential midpoint, noise form | 2 | 1.10 | 1.94 | 1.96 | 1.95 | 2.00 | 2.00 | 2.01 | 2.01 |
| exponential midpoint, data form | 2 | 1.31 d | 1.99 | 2.00 | 2.00 | 1.55 d | 1.98 | 1.99 | 2.00 |
