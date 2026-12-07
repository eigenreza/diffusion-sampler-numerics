# Observed order for each width, variance, ve, eta = 0

| grid | method | p | s = 1 | s = 0.3 | s = 0.1 | s = 0.03 | s = 0.01 | s = 0.003 | s = 0.001 | s = 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 0.98 | 0.95 | 0.87 | 0.62 | 0.31 | 0.07 | 0.01 | exact |
| U0 | exponential-euler-noise | 1 | 0.98 | 0.95 | 0.87 | 0.62 | 0.31 | 0.07 | 0.01 | exact |
| U0 | exponential-euler-data | 1 | 0.98 | 0.95 | 0.87 | 0.62 | 0.31 | 0.07 | 0.01 | exact |
| U0 | heun | 2 | 1.99 | 1.88 | 1.44 | 0.71 | 0.19 | 0.02 | 0.00 | exact |
| U0 | srk2-additive | 2 | 2.00 | 1.84 | sign change | sign change | sign change | 2.13 | 2.01 | 2.00 |
| U0 | exponential-midpoint-noise | 2 | sign change | 2.18 | 1.53 | 0.69 | 0.18 | 0.02 | 0.00 | exact |
| U0 | exponential-midpoint-data | 2 | 1.82 | 1.66 | 1.24 | 0.60 | 0.17 | 0.02 | 0.00 | exact |
| G2 | euler-maruyama | 1 | 1.00 | 1.00 | 0.99 | 0.99 | 0.97 | 0.95 | 0.92 | exact |
| G2 | exponential-euler-noise | 1 | 1.00 | 1.00 | 0.99 | 0.99 | 0.97 | 0.95 | 0.92 | exact |
| G2 | exponential-euler-data | 1 | 1.00 | 1.00 | 0.99 | 0.99 | 0.97 | 0.95 | 0.92 | exact |
| G2 | heun | 2 | 2.00 | 2.00 | 2.00 | 1.99 | 1.97 | 1.85 | sign change | exact |
| G2 | srk2-additive | 2 | 2.01 | 2.01 | 2.02 | 2.02 | 2.02 | 1.97 | 1.69 | 4.00 |
| G2 | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 1.99 | 1.96 | 1.60 | sign change | exact |
| G2 | exponential-midpoint-data | 2 | 2.00 | 1.99 | 1.99 | 1.98 | 1.96 | 1.92 | 1.88 | exact |
| G3 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 | 0.98 | exact |
| G3 | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 | 0.98 | exact |
| G3 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 | 0.98 | exact |
| G3 | heun | 2 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.01 | 2.02 | exact |
| G3 | srk2-additive | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.02 | 2.02 | 2.02 | 6.01 |
| G3 | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.02 | 2.02 | exact |
| G3 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 1.99 | 1.99 | 1.98 | 1.97 | exact |
| G4 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | exact |
| G4 | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | exact |
| G4 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | exact |
| G4 | heun | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.01 | exact |
| G4 | srk2-additive | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 8.16 |
| G4 | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.02 | exact |
| G4 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 1.99 | 1.99 | 1.99 | 1.97 | exact |
| Us | euler-maruyama | 1 | 0.98 | 0.95 | 0.87 | 0.63 | 0.37 | 0.21 | 0.18 | exact |
| Us | exponential-euler-noise | 1 | 0.98 | 0.95 | 0.87 | 0.63 | 0.37 | 0.21 | 0.18 | exact |
| Us | exponential-euler-data | 1 | 0.98 | 0.95 | 0.87 | 0.63 | 0.37 | 0.21 | 0.18 | exact |
| Us | lawson-euler-noise | 1 | 1.04 | 0.97 | sign change | sign change | sign change | sign change | sign change | sign change |
| Us | lawson-euler-data | 1 | 0.07 | 0.07 | 0.07 | 0.08 | 0.08 | 0.08 | 0.08 | exact |
| Us | heun | 2 | 1.98 | 1.94 | 1.98 | 2.03 | 2.00 | 1.90 | 1.67 | exact |
| Us | srk2-additive | 2 | 2.02 | 2.02 | sign change | sign change | sign change | 6.02 | 5.73 | 5.71 |
| Us | exponential-midpoint-noise | 2 | 1.92 | 1.93 | 1.97 | 1.84 | 1.14 | 0.45 | 0.31 | exact |
| Us | exponential-midpoint-data | 2 | 1.89 | 1.74 | 1.34 | 0.71 | 0.43 | 0.36 | 0.31 | exact |
| Us | lawson-platen2-noise | 2 | 2.02 | 1.71 | sign change | sign change | sign change | 3.12 | 3.29 | 3.32 |
| Us | lawson-platen2-data | 2 | 0.19 | 0.19 | 0.19 | 0.17 | 0.04 | sign change | 0.51 | exact |
| L | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | lawson-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 |
| L | lawson-euler-data | 1 | 0.98 | 0.98 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | exact |
| L | heun | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.02 | exact |
| L | srk2-additive | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | exact |
| L | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | 1.99 | exact |
| L | lawson-platen2-noise | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | lawson-platen2-data | 2 | 1.99 | 1.99 | 1.99 | 1.99 | 2.00 | 1.93 | 1.99 | exact |
| K | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| K | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| K | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| K | lawson-euler-noise | 1 | 0.99 | 0.99 | 0.99 | 0.98 | 0.98 | 0.97 | 0.97 | 0.97 |
| K | lawson-euler-data | 1 | 0.97 | 0.97 | 0.97 | 0.98 | 0.98 | 0.99 | 0.99 | exact |
| K | heun | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.02 | exact |
| K | srk2-additive | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| K | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | exact |
| K | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | 1.99 | exact |
| K | lawson-platen2-noise | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| K | lawson-platen2-data | 2 | 1.99 | 1.98 | 1.99 | 1.99 | 1.99 | sign change | 1.98 | exact |
