# Distance to the target at equal budgets, eta = 1

Largest Wasserstein-2 distance over the data widths between the output and the target law at time zero. For each budget the table gives the best of the four grids graded to zero and the best of the four grids L with a stopping time.

| process | method | budget | best graded grid | its exponent | best grid L | its stopping time |
|---|---|---|---|---|---|---|
| VP | Euler-Maruyama | 16 | 0.0569 | r = 2 | 0.0771 | 1e-2 |
| VP | Euler-Maruyama | 64 | 0.0135 | r = 2 | 0.0207 | 1e-3 |
| VP | Euler-Maruyama | 256 | 0.00333 | r = 2 | 0.00568 | 1e-4 |
| VP | Euler-Maruyama | 1024 | 0.000829 | r = 2 | 0.00156 | 1e-5 |
| VP | Euler-Maruyama | 4096 | 0.000207 | r = 2 | 0.00100 | 1e-5 |
| VP | exponential Euler, data form | 16 | 0.161 | r = 2 | 0.207 | 1e-2 |
| VP | exponential Euler, data form | 64 | 0.0458 | r = 2 | 0.0602 | 1e-2 |
| VP | exponential Euler, data form | 256 | 0.0119 | r = 2 | 0.0184 | 1e-3 |
| VP | exponential Euler, data form | 1024 | 0.00300 | r = 2 | 0.00524 | 1e-4 |
| VP | exponential Euler, data form | 4096 | 0.000751 | r = 2 | 0.00145 | 1e-5 |
| VP | stochastic Heun | 16 | 0.119 | r = 3 | 0.509 | 1e-2 |
| VP | stochastic Heun | 64 | 0.00265 | r = 3 | 0.00525 | 1e-4 |
| VP | stochastic Heun | 256 | 0.000218 | r = 3 | 0.000986 | 1e-5 |
| VP | stochastic Heun | 1024 | 1.40e-5 | r = 4 | 0.001000 | 1e-5 |
| VP | stochastic Heun | 4096 | 8.65e-7 | r = 4 | 0.00100 | 1e-5 |
| VP | exponential midpoint, data form | 16 | 0.0979 | r = 2 | 0.144 | 1e-2 |
| VP | exponential midpoint, data form | 64 | 0.00894 | r = 2 | 0.0195 | 1e-3 |
| VP | exponential midpoint, data form | 256 | 0.000692 | r = 3 | 0.00210 | 1e-5 |
| VP | exponential midpoint, data form | 1024 | 4.39e-5 | r = 3 | 0.00100 | 1e-5 |
| VP | exponential midpoint, data form | 4096 | 2.75e-6 | r = 3 | 0.00100 | 1e-5 |
| VE | Euler-Maruyama | 16 | 0.282 | r = 4 | 0.149 | 2e-2 |
| VE | Euler-Maruyama | 64 | 0.0380 | r = 3 | 0.0336 | 2e-2 |
| VE | Euler-Maruyama | 256 | 0.00898 | r = 3 | 0.0104 | 2e-3 |
| VE | Euler-Maruyama | 1024 | 0.00221 | r = 3 | 0.00259 | 2e-3 |
| VE | Euler-Maruyama | 4096 | 0.000551 | r = 3 | 0.000787 | 2e-4 |
| VE | exponential Euler, data form | 16 | 0.294 | r = 4 | 0.211 | 2e-2 |
| VE | exponential Euler, data form | 64 | 0.0967 | r = 4 | 0.0612 | 2e-2 |
| VE | exponential Euler, data form | 256 | 0.0262 | r = 4 | 0.0200 | 2e-2 |
| VE | exponential Euler, data form | 1024 | 0.00670 | r = 4 | 0.00515 | 2e-3 |
| VE | exponential Euler, data form | 4096 | 0.00168 | r = 4 | 0.00157 | 2e-4 |
| VE | stochastic Heun | 16 | 16.8 | r = 1 | 52.1 | 2e-2 |
| VE | stochastic Heun | 64 | 1.03 | r = 3 | 0.0184 | 2e-2 |
| VE | stochastic Heun | 256 | 0.00763 | r = 4 | 0.00185 | 2e-4 |
| VE | stochastic Heun | 1024 | 4.89e-5 | r = 4 | 0.000144 | 2e-5 |
| VE | stochastic Heun | 4096 | 2.98e-6 | r = 4 | 2.00e-5 | 2e-5 |
| VE | exponential midpoint, data form | 16 | 0.253 | r = 4 | 0.148 | 2e-2 |
| VE | exponential midpoint, data form | 64 | 0.0379 | r = 4 | 0.0200 | 2e-2 |
| VE | exponential midpoint, data form | 256 | 0.00291 | r = 4 | 0.00200 | 2e-3 |
| VE | exponential midpoint, data form | 1024 | 0.000188 | r = 4 | 0.000200 | 2e-4 |
| VE | exponential midpoint, data form | 4096 | 1.18e-5 | r = 4 | 2.00e-5 | 2e-5 |
