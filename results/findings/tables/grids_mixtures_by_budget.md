# Ratio to the grid L by budget on the held-out mixtures

First order exponential step in data form. Each entry is the largest trusted weak error on the closed-form grid with the scale from the covariance, divided by that on the grid uniform in lambda. A row is a value of eta, a forward process and a component width. N is the number of score evaluations.

| eta | process and component width | N = 8 | N = 16 | N = 32 | N = 64 | N = 128 | N = 256 |
|---|---|---|---|---|---|---|---|
| 0 | VP, 0.2 | 0.38 | 0.43 | 0.45 | 0.47 | 0.49 | 0.49 |
| 0 | VP, 0.02 | 0.26 | 0.28 | 0.33 | 0.41 | 0.47 | 0.51 |
| 0 | VE, 0.2 | 0.35 | 0.40 | 0.42 | 0.43 | 0.44 | 0.45 |
| 0 | VE, 0.02 | 0.15 | 0.13 | 0.21 | 0.33 | 0.45 | 0.52 |
| 0.5 | VP, 0.2 | 0.39 | 0.48 | 0.54 | 0.57 | 0.60 | 0.61 |
| 0.5 | VP, 0.02 | 0.19 | 0.27 | 0.37 | 0.49 | 0.59 | 0.64 |
| 0.5 | VE, 0.2 | 0.36 | 0.43 | 0.49 | 0.53 | 0.55 | 0.57 |
| 0.5 | VE, 0.02 | 0.09 | 0.17 | 0.30 | 0.47 | 0.63 | 0.74 |
| 1 | VP, 0.2 | 0.38 | 0.57 | 0.66 | 0.76 | 0.84 | 0.89 |
| 1 | VP, 0.02 | 0.24 | 0.57 | 1.07 | 1.66 | 2.22 | 2.65 |
| 1 | VE, 0.2 | 0.34 | 0.51 | 0.60 | 0.69 | 0.77 | 0.83 |
| 1 | VE, 0.02 | 0.21 | 0.56 | 1.12 | 1.79 | 2.58 | 3.47 |
