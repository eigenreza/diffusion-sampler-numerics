# Constant of the worst-case Wasserstein-2 error on the grid L

The entry is C / Lambda^p, where the worst-case error at the largest budget of the fitting range is C N^(-p) and Lambda is the length of the grid in lambda. One number means that the four stopping times give the same value to within two percent. Two numbers give the values at the largest and at the smallest stopping time.

| method | p | VP, eta = 0 | VP, eta = 1 | VE, eta = 0 | VE, eta = 1 |
|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.0562 | 0.134 | 0.250 | 0.250 |
| exponential Euler, noise form | 1 | 0.250 | 0.0223 to 0.000501 | 0.250 | 0.0100 to 2.11e-5 |
| exponential Euler, data form | 1 | 0.250 | 0.500 | 0.250 | 0.500 |
| Lawson-Euler, noise form | 1 | 2.76 | 0.0223 to 0.000501 | 2.44 | 0.0100 to 7.76e-5 |
| Lawson-Euler, data form | 1 | 2.62 to 5.29 | 8.79 to 19.4 | 3.18 to 8.04 | 11.0 to 30.3 |
| stochastic Heun | 2 | 0.118 | 0.146 to 0.135 | 0.500 | 0.626 |
| two-stage Runge-Kutta in tau | 2 | 0.365 | 0.391 to 0.379 | 7.27 | 2.00 |
| Heun, midpoint noise coefficient | 2 | - | 0.141 to 0.110 | - | 0.501 |
| exponential midpoint, noise form | 2 | 0.250 | 0.0223 to 0.000499 | 0.250 | 0.00998 to 0.000389 |
| exponential midpoint, data form | 2 | 0.250 | 1.000 | 0.250 | 0.999 |
| Lawson-Platen, noise form | 2 | 2.85 | 0.167 | 2.42 | 0.167 |
| Lawson-Platen, data form | 2 | 2.20 to 5.77 | 17.9 to 46.5 | 2.96 to 9.46 | 23.9 to 75.9 |
