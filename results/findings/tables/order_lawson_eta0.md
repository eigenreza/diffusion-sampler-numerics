# Lawson schemes in data form on the grid L as the stopping time shrinks, eta = 0

Worst case over the data widths. KL is the Kullback-Leibler divergence and W2 the Wasserstein-2 distance. Each closed form is the leading term of the lower bound from the error of the mean at a point mass.

| process | stopping time | Lambda | Lawson-Euler: sqrt(KL) N / Lambda | closed form c m / (2 sqrt(2) rho) | Lawson-Euler: W2 N / Lambda | Lawson-Platen: sqrt(KL) N^2 / Lambda^2 | closed form c^2 m / (3 sqrt(2) rho) | exponential Euler, data form: sqrt(KL) N / Lambda |
|---|---|---|---|---|---|---|---|---|
| VP | 1e-2 | 8.13 | 7.91 | 7.91 | 2.62 | 5.27 | 5.27 | 0.249 |
| VP | 1e-3 | 9.58 | 33.7 | 33.7 | 3.64 | 22.5 | 22.5 | 0.250 |
| VP | 1e-4 | 10.8 | 111 | 111 | 4.48 | 74.2 | 74.2 | 0.250 |
| VP | 1e-5 | 11.9 | 353 | 353 | 5.29 | 236 | 236 | 0.250 |
| VE | 2e-2 | 8.29 | 17.7 | 17.7 | 3.18 | 11.8 | 11.8 | 0.250 |
| VE | 2e-3 | 10.6 | 177 | 177 | 4.81 | 118 | 118 | 0.250 |
| VE | 2e-4 | 12.9 | 1768 | 1768 | 6.43 | 1179 | 1179 | 0.250 |
| VE | 2e-5 | 15.2 | 17675 | 17678 | 8.04 | 11785 | 11785 | 0.250 |
