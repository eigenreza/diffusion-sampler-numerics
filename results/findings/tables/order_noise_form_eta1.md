# Exponential Euler step in noise form at a point mass on the grid L as the stopping time shrinks, eta = 1

Errors at the width zero with 16384 score evaluations, next to the leading term of the closed form.

| process | stopping time | Lambda | sqrt(KL) N / Lambda | closed form c / 4 | W2 N / Lambda | closed form sigma(delta) c / 4 |
|---|---|---|---|---|---|---|
| VP | 1e-2 | 8.13 | 0.5002 | 0.5000 | 0.0223 | 0.0223 |
| VP | 1e-3 | 9.58 | 0.5002 | 0.5000 | 0.00525 | 0.00524 |
| VP | 1e-4 | 10.8 | 0.5002 | 0.5000 | 0.00159 | 0.00159 |
| VP | 1e-5 | 11.9 | 0.5002 | 0.5000 | 0.000501 | 0.000500 |
| VE | 2e-2 | 8.29 | 0.5002 | 0.5000 | 0.0100 | 0.0100 |
| VE | 2e-3 | 10.6 | 0.5002 | 0.5000 | 0.00100 | 0.00100 |
| VE | 2e-4 | 12.9 | 0.5003 | 0.5000 | 0.000100 | 0.000100 |
| VE | 2e-5 | 15.2 | 0.5003 | 0.5000 | 1.00e-5 | 1.00e-5 |
