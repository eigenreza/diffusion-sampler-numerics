# Lawson schemes in data form on the grid L as the stopping time shrinks, eta = 1

Worst case over the data widths. KL is the Kullback-Leibler divergence and W2 the Wasserstein-2 distance. Each closed form is the leading term of the lower bound from the error of the mean at a point mass.

| process | stopping time | Lambda | Lawson-Euler: sqrt(KL) N / Lambda | closed form c m / (2 sqrt(2) rho) | Lawson-Euler: W2 N / Lambda | Lawson-Platen: sqrt(KL) N^2 / Lambda^2 | closed form c^2 m / (3 sqrt(2) rho) | exponential Euler, data form: sqrt(KL) N / Lambda |
|---|---|---|---|---|---|---|---|---|
| VP | 1e-2 | 8.13 | 15.8 | 15.8 | 8.79 | 21.1 | 21.1 | 0.499 |
| VP | 1e-3 | 9.58 | 67.4 | 67.4 | 12.8 | 89.9 | 89.9 | 0.500 |
| VP | 1e-4 | 10.8 | 222 | 223 | 16.2 | 297 | 297 | 0.500 |
| VP | 1e-5 | 11.9 | 707 | 707 | 19.4 | 942 | 942 | 0.500 |
| VE | 2e-2 | 8.29 | 35.4 | 35.4 | 11.0 | 47.1 | 47.1 | 0.500 |
| VE | 2e-3 | 10.6 | 353 | 354 | 17.5 | 471 | 471 | 0.500 |
| VE | 2e-4 | 12.9 | 3535 | 3536 | 23.9 | 4714 | 4714 | 0.500 |
| VE | 2e-5 | 15.2 | 35344 | 35355 | 30.3 | 47140 | 47140 | 0.500 |
