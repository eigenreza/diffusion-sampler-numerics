# Observed order for each width, variance, vp, eta = 1

| grid | method | p | s = 1 | s = 0.3 | s = 0.1 | s = 0.03 | s = 0.01 | s = 0.003 | s = 0.001 | s = 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 1.00 | 1.01 | 1.03 | 1.06 | 1.17 | 1.23 | 1.13 | 1.10 |
| U0 | exponential-euler-noise | 1 | 0.97 | 0.95 | 0.89 | 0.74 | sign change | sign change | 1.17 | 1.07 |
| U0 | exponential-euler-data | 1 | 0.98 | 0.94 | 0.86 | 0.69 | 0.48 | 0.20 | 0.04 | exact |
| U0 | heun | 2 | 1.96 | 1.98 | 1.94 | 2.88 | 1.85 | 1.32 | 1.18 | 1.16 |
| U0 | srk2-additive | 2 | 2.00 | 2.00 | 1.97 | 2.24 | 1.77 | 1.25 | 1.11 | 1.09 |
| U0 | heun-midpoint-noise | 2 | 2.21 | 2.00 | 1.95 | 2.65 | 1.85 | 1.32 | 1.18 | 1.16 |
| U0 | exponential-midpoint-noise | 2 | 1.04 | 1.06 | 1.05 | 0.75 | sign change | 1.57 | 1.14 | 1.10 |
| U0 | exponential-midpoint-data | 2 | 1.31 | 1.22 | 1.12 | 0.93 | 0.56 | 0.14 | 0.02 | exact |
| G2 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.02 | 1.06 | 2.00 |
| G2 | exponential-euler-noise | 1 | 1.01 | 1.00 | 1.00 | 0.99 | 0.99 | 0.96 | 0.87 | 2.00 |
| G2 | exponential-euler-data | 1 | 1.00 | 1.00 | 0.99 | 0.97 | 0.93 | 0.85 | 0.73 | exact |
| G2 | heun | 2 | 2.00 | 2.01 | 2.02 | 2.02 | 2.02 | 1.98 | sign change | 2.00 |
| G2 | srk2-additive | 2 | 2.00 | 2.00 | 2.01 | 2.01 | 2.02 | 1.98 | sign change | 2.00 |
| G2 | heun-midpoint-noise | 2 | 2.00 | 2.02 | 2.03 | 2.02 | 2.02 | 1.98 | sign change | 2.00 |
| G2 | exponential-midpoint-noise | 2 | 1.99 | 1.90 | 1.61 | sign change | sign change | 2.41 | sign change | 2.00 |
| G2 | exponential-midpoint-data | 2 | 1.99 | 1.95 | 1.89 | 1.78 | 1.67 | 1.50 | 1.27 | exact |
| G3 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.02 | 3.00 |
| G3 | exponential-euler-noise | 1 | 1.01 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 | 0.97 | 3.00 |
| G3 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 0.99 | 0.98 | 0.97 | 0.94 | exact |
| G3 | heun | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 2.04 | 3.00 |
| G3 | srk2-additive | 2 | 2.00 | 2.00 | 2.01 | 2.01 | 2.01 | 2.02 | 2.04 | 3.00 |
| G3 | heun-midpoint-noise | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 2.04 | 3.00 |
| G3 | exponential-midpoint-noise | 2 | 1.96 | 2.02 | 2.00 | 1.98 | 1.96 | 1.90 | 1.73 | 3.00 |
| G3 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 1.99 | 1.98 | 1.96 | 1.92 | 1.84 | exact |
| G4 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 4.02 |
| G4 | exponential-euler-noise | 1 | 1.01 | 0.97 | 0.99 | 0.99 | 0.99 | 0.99 | 0.99 | 4.03 |
| G4 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | 0.98 | exact |
| G4 | heun | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 4.93 |
| G4 | srk2-additive | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 4.01 |
| G4 | heun-midpoint-noise | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 4.92 |
| G4 | exponential-midpoint-noise | 2 | 1.95 | 2.16 | 2.02 | 2.01 | 2.01 | 2.01 | 2.01 | 4.00 |
| G4 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | 1.98 | 1.96 | exact |
| Us | euler-maruyama | 1 | 1.00 | 1.01 | 1.03 | 1.05 | 1.12 | 1.16 | 1.17 | 1.17 |
| Us | exponential-euler-noise | 1 | 1.00 | 1.00 | 0.99 | 0.89 | 1.26 | 1.24 | 1.24 | 1.24 |
| Us | exponential-euler-data | 1 | 0.99 | 0.97 | 0.95 | 0.91 | 0.90 | 0.91 | 0.91 | exact |
| Us | lawson-euler-noise | 1 | 1.01 | 1.01 | 1.00 | sign change | 1.51 | 1.48 | 1.48 | 1.48 |
| Us | lawson-euler-data | 1 | 0.66 | 0.67 | 0.68 | 0.72 | 0.79 | 0.88 | 0.90 | 0.91 |
| Us | heun | 2 | 2.00 | 2.02 | 1.92 | 2.11 | 1.63 | sign change | sign change | sign change |
| Us | srk2-additive | 2 | 2.00 | 2.01 | 2.02 | 2.06 | 1.56 | sign change | sign change | sign change |
| Us | heun-midpoint-noise | 2 | sign change | 1.99 | 1.99 | 2.15 | 1.64 | sign change | sign change | sign change |
| Us | exponential-midpoint-noise | 2 | 1.99 | 1.98 | 1.98 | 1.99 | sign change | sign change | sign change | sign change |
| Us | exponential-midpoint-data | 2 | 1.94 | 1.90 | 1.86 | 1.75 | 1.64 | 1.63 | 1.63 | exact |
| Us | lawson-platen2-noise | 2 | 1.99 | 1.98 | 1.97 | 1.69 | 2.01 | sign change | sign change | sign change |
| Us | lawson-platen2-data | 2 | 1.49 | 1.49 | 1.49 | 1.51 | sign change | 1.67 | 1.76 | 1.78 |
| L | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| L | exponential-euler-noise | 1 | 1.86 | 1.34 | 1.07 | 1.01 | 1.00 | 1.00 | 1.00 | 1.00 |
| L | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | lawson-euler-noise | 1 | 1.92 | 1.48 | 1.12 | 1.02 | 1.01 | 1.01 | 1.01 | 1.01 |
| L | lawson-euler-data | 1 | 0.95 | 0.96 | 0.97 | 0.98 | 0.99 | 1.00 | 1.00 | 1.00 |
| L | heun | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | srk2-additive | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | heun-midpoint-noise | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | exponential-midpoint-noise | 2 | 3.09 | sign change | sign change | 1.96 | 1.99 | 1.98 | 1.98 | 1.98 |
| L | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| L | lawson-platen2-noise | 2 | 2.02 | 2.02 | 2.02 | 2.04 | 2.03 | 2.02 | 2.02 | 2.02 |
| L | lawson-platen2-data | 2 | 1.98 | 1.99 | 1.99 | 1.99 | 1.98 | 2.00 | 2.00 | 2.00 |
| K | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 1.01 | 1.01 |
| K | exponential-euler-noise | 1 | 0.99 | 0.98 | 0.98 | 1.03 | 1.01 | 1.01 | 1.01 | 1.01 |
| K | exponential-euler-data | 1 | 1.00 | 1.00 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 | exact |
| K | lawson-euler-noise | 1 | 0.97 | 0.97 | 0.95 | 1.06 | 1.02 | 1.02 | 1.02 | 1.02 |
| K | lawson-euler-data | 1 | 0.93 | 0.94 | 0.95 | 0.97 | 0.99 | 0.99 | 1.00 | 1.00 |
| K | heun | 2 | 2.00 | 2.01 | 2.02 | 2.02 | 2.02 | 2.02 | 2.03 | 2.03 |
| K | srk2-additive | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.02 | 2.02 | 2.02 | 2.03 |
| K | heun-midpoint-noise | 2 | 1.97 | 2.02 | 2.02 | 2.02 | 2.02 | 2.02 | 2.03 | 2.03 |
| K | exponential-midpoint-noise | 2 | 2.02 | 2.02 | 2.03 | sign change | 1.97 | 1.95 | 1.95 | 1.94 |
| K | exponential-midpoint-data | 2 | 2.00 | 2.00 | 1.99 | 1.99 | 1.99 | 2.00 | 2.00 | exact |
| K | lawson-platen2-noise | 2 | 2.01 | 2.02 | 2.02 | 2.09 | 2.07 | 2.03 | 2.03 | 2.03 |
| K | lawson-platen2-data | 2 | 1.97 | 1.97 | 1.97 | 1.98 | 1.95 | 1.99 | 2.00 | 2.00 |
