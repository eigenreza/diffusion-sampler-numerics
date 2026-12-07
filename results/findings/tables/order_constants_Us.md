# Constant of the worst-case Wasserstein-2 error on the grid Us, eta = 1

The entry is C / Lambda^p as in the table for the grid L, for each stopping time.

| method | p | VP, stopping time 1e-2 | VP, stopping time 1e-3 | VP, stopping time 1e-4 | VP, stopping time 1e-5 | VE, stopping time 2e-2 | VE, stopping time 2e-3 | VE, stopping time 2e-4 | VE, stopping time 2e-5 |
|---|---|---|---|---|---|---|---|---|---|
| Euler-Maruyama | 1 | 0.205 | 0.303 | 0.823 | 2.10 | 5.82 | 11.5 | 14.4 | 12.8 |
| exponential Euler, noise form | 1 | 0.134 | 0.172 | 0.488 | 2.20 | 3.97 | 8.92 | 11.7 | 10.5 |
| exponential Euler, data form | 1 | 0.517 | 0.469 | 0.557 | 0.885 | 10.7 | 8.58 | 7.05 | 5.98 |
| Lawson-Euler, noise form | 1 | 0.134 | 0.176 | 0.627 | 5.35 | 4.84 | 29.4 | 88.2 | 137 |
| Lawson-Euler, data form | 1 | 24.0 | 110 | 531 | 1384 | 939 | 1949 | 1790 | 1524 |
| stochastic Heun | 2 | 6.05 | 67.0 | 1694 | 32261 | 10007 | 163334 | 1.27e6 | 9.31e6 |
| two-stage Runge-Kutta in tau | 2 | 10.8 | 83.2 | 1759 | 32502 | 20357 | 433228 | 1.99e7 | 1.36e9 |
| Heun, midpoint noise coefficient | 2 | 5.85 | 66.8 | 1694 | 32261 | 9667 | 161631 | 1.27e6 | 9.30e6 |
| exponential midpoint, noise form | 2 | 0.885 | 5.69 | 180 | 10580 | 1814 | 93068 | 320243 | 830793 |
| exponential midpoint, data form | 2 | 2.58 | 16.6 | 210 | 819 | 3180 | 5824 | 4890 | 3613 |
| Lawson-Platen, noise form | 2 | 2.12 | 16.4 | 277 | 12077 | 3393 | 115762 | 440952 | 850242 |
| Lawson-Platen, data form | 2 | 290 | 7438 | 225417 | 1.34e6 | 521029 | 2.53e6 | 4.70e6 | 6.03e6 |
