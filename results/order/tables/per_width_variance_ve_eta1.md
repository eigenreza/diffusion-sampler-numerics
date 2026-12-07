# Observed order for each width, variance, ve, eta = 1

| grid | method | p | s = 1 | s = 0.3 | s = 0.1 | s = 0.03 | s = 0.01 | s = 0.003 | s = 0.001 | s = 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 2.01 | 2.06 | 2.48 | 2.91 | 2.79 | 2.22 | 2.03 | 2.00 |
| U0 | exponential-euler-noise | 1 | 0.97 | 0.90 | sign change | sign change | sign change | 2.28 | 2.03 | 2.00 |
| U0 | exponential-euler-data | 1 | 0.88 | 0.75 | 0.60 | 0.41 | 0.23 | 0.07 | 0.01 | exact |
| U0 | heun | 2 | 1.82 | sign change | sign change | sign change | 2.27 | 2.04 | 2.00 | 2.00 |
| U0 | srk2-additive | 2 | 2.00 | sign change | sign change | sign change | 2.42 | 2.02 | 2.00 | 2.00 |
| U0 | heun-midpoint-noise | 2 | 1.93 | sign change | sign change | sign change | 2.27 | 2.04 | 2.00 | 2.00 |
| U0 | exponential-midpoint-noise | 2 | 2.56 | sign change | sign change | sign change | sign change | 2.07 | 2.01 | 2.00 |
| U0 | exponential-midpoint-data | 2 | 1.55 | 1.31 | 0.97 | 0.50 | 0.16 | 0.02 | 0.00 | exact |
| G2 | euler-maruyama | 1 | 1.01 | 1.01 | 1.02 | 1.03 | 1.06 | 1.11 | 1.23 | 4.00 |
| G2 | exponential-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.95 | 0.91 | 0.79 | sign change | 4.00 |
| G2 | exponential-euler-data | 1 | 0.99 | 0.98 | 0.96 | 0.94 | 0.90 | 0.84 | 0.76 | exact |
| G2 | heun | 2 | 2.03 | 2.05 | 2.08 | 2.15 | 2.23 | 2.14 | sign change | 4.00 |
| G2 | srk2-additive | 2 | 2.01 | 2.02 | 2.04 | 2.06 | 2.08 | 1.94 | sign change | 4.00 |
| G2 | heun-midpoint-noise | 2 | 3.02 | 3.04 | 3.06 | 3.10 | 3.14 | 2.94 | sign change | 4.00 |
| G2 | exponential-midpoint-noise | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.06 | 2.34 | 2.49 | 4.00 |
| G2 | exponential-midpoint-data | 2 | 1.98 | 1.97 | 1.93 | 1.86 | 1.76 | 1.59 | 1.41 | exact |
| G3 | euler-maruyama | 1 | 1.00 | 1.00 | 1.01 | 1.01 | 1.01 | 1.02 | 1.03 | 6.00 |
| G3 | exponential-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.96 | 0.94 | 0.92 | 6.00 |
| G3 | exponential-euler-data | 1 | 0.99 | 0.99 | 0.99 | 0.98 | 0.97 | 0.96 | 0.94 | exact |
| G3 | heun | 2 | 2.02 | 2.03 | 2.04 | 2.06 | 2.08 | 2.12 | 2.17 | 6.00 |
| G3 | srk2-additive | 2 | 2.01 | 2.01 | 2.02 | 2.03 | 2.04 | 2.06 | 2.08 | 6.00 |
| G3 | heun-midpoint-noise | 2 | 2.03 | 2.05 | 2.07 | 2.10 | 2.14 | 2.20 | 2.27 | 6.00 |
| G3 | exponential-midpoint-noise | 2 | 2.01 | 2.01 | 2.02 | 2.03 | 2.05 | 2.09 | 2.17 | 6.00 |
| G3 | exponential-midpoint-data | 2 | 1.99 | 1.99 | 1.98 | 1.97 | 1.96 | 1.93 | 1.89 | exact |
| G4 | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 1.01 | 1.01 | 8.00 |
| G4 | exponential-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.97 | 0.96 | 0.95 | 8.00 |
| G4 | exponential-euler-data | 1 | 0.99 | 0.99 | 0.99 | 0.99 | 0.98 | 0.98 | 0.97 | exact |
| G4 | heun | 2 | 2.02 | 2.02 | 2.03 | 2.04 | 2.05 | 2.07 | 2.09 | 8.00 |
| G4 | srk2-additive | 2 | 2.01 | 2.01 | 2.02 | 2.02 | 2.03 | 2.04 | 2.05 | 8.00 |
| G4 | heun-midpoint-noise | 2 | 2.02 | 2.03 | 2.04 | 2.06 | 2.07 | 2.10 | 2.24 | 8.00 |
| G4 | exponential-midpoint-noise | 2 | 2.01 | 2.01 | 2.02 | 2.03 | 2.04 | 2.06 | 2.26 | 8.00 |
| G4 | exponential-midpoint-data | 2 | 2.00 | 1.99 | 1.99 | 1.99 | 1.98 | 1.97 | 1.96 | exact |
| Us | euler-maruyama | 1 | 1.80 | 1.85 | 2.26 | 2.67 | 2.57 | 2.24 | 2.15 | 2.14 |
| Us | exponential-euler-noise | 1 | 0.97 | 0.90 | sign change | sign change | sign change | 2.27 | 2.16 | 2.14 |
| Us | exponential-euler-data | 1 | 0.88 | 0.75 | 0.61 | 0.42 | 0.23 | 0.08 | 0.05 | exact |
| Us | lawson-euler-noise | 1 | 1.12 | sign change | sign change | sign change | 3.70 | 3.00 | 2.90 | 2.89 |
| Us | lawson-euler-data | 1 | 0.00 | 0.00 | 0.00 | 0.00 | 0.01 | 0.03 | 0.06 | 0.08 |
| Us | heun | 2 | 1.90 | 1.31 | sign change | sign change | 4.26 | 4.25 | 4.09 | 4.07 |
| Us | srk2-additive | 2 | 2.04 | 2.05 | sign change | sign change | sign change | 5.83 | 5.77 | 5.76 |
| Us | heun-midpoint-noise | 2 | 1.95 | 2.09 | 2.38 | 2.16 | 3.86 | 4.27 | 4.09 | 4.07 |
| Us | exponential-midpoint-noise | 2 | 1.92 | 1.98 | 2.43 | 3.72 | 4.16 | 3.49 | 3.32 | 3.29 |
| Us | exponential-midpoint-data | 2 | 1.55 | 1.32 | 0.96 | 0.43 | 0.21 | 0.17 | 0.11 | exact |
| Us | lawson-platen2-noise | 2 | 1.94 | sign change | sign change | sign change | 2.85 | 3.65 | 3.32 | 3.29 |
| Us | lawson-platen2-data | 2 | 0.02 | 0.02 | 0.02 | 0.02 | 0.02 | -0.15 | 0.46 | 0.53 |
| L | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 |
| L | exponential-euler-noise | 1 | sign change | 1.94 | 1.59 | 1.15 | 1.02 | 1.00 | 1.00 | 1.01 |
| L | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | lawson-euler-noise | 1 | 2.29 | 1.96 | 1.72 | 1.25 | 1.05 | 1.01 | 1.01 | 1.01 |
| L | lawson-euler-data | 1 | 0.93 | 0.94 | 0.95 | 0.97 | 0.98 | 0.99 | 1.00 | 1.00 |
| L | heun | 2 | 2.02 | 2.02 | 2.02 | 2.02 | 2.02 | 2.01 | 2.03 | 2.02 |
| L | srk2-additive | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | heun-midpoint-noise | 2 | 2.02 | 2.02 | 2.02 | 2.02 | 2.02 | 2.03 | 2.03 | 2.02 |
| L | exponential-midpoint-noise | 2 | 2.96 | 3.06 | 3.24 | sign change | sign change | 1.85 | 1.85 | 1.78 |
| L | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | 1.99 | exact |
| L | lawson-platen2-noise | 2 | 2.02 | 2.02 | 2.02 | 2.02 | 2.03 | 2.41 | 2.04 | 2.04 |
| L | lawson-platen2-data | 2 | 1.98 | 1.98 | 1.98 | 1.98 | 1.99 | 1.99 | 1.97 | 2.00 |
| K | euler-maruyama | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 1.01 |
| K | exponential-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.91 | 1.01 | 1.01 | 1.01 |
| K | exponential-euler-data | 1 | 1.00 | 1.00 | 0.99 | 0.99 | 0.99 | 0.99 | 1.00 | exact |
| K | lawson-euler-noise | 1 | 0.98 | 0.97 | 0.96 | 0.95 | 0.76 | 1.03 | 1.02 | 1.02 |
| K | lawson-euler-data | 1 | 0.90 | 0.91 | 0.92 | 0.94 | 0.95 | 0.98 | 0.99 | 1.00 |
| K | heun | 2 | 2.01 | 2.02 | 2.02 | 2.02 | 2.03 | 2.03 | 2.03 | 2.03 |
| K | srk2-additive | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.02 | 2.02 | 2.03 | 2.03 |
| K | heun-midpoint-noise | 2 | 2.02 | 2.02 | 2.03 | 2.03 | 2.03 | 2.03 | 2.03 | 2.03 |
| K | exponential-midpoint-noise | 2 | 2.02 | 2.02 | 2.03 | 2.03 | 2.07 | 1.85 | 1.82 | 1.71 |
| K | exponential-midpoint-data | 2 | 2.00 | 2.00 | 1.99 | 1.99 | 1.99 | 1.99 | 1.99 | exact |
| K | lawson-platen2-noise | 2 | 2.01 | 2.01 | 2.02 | 2.02 | 2.04 | sign change | 2.04 | 2.04 |
| K | lawson-platen2-data | 2 | 1.96 | 1.96 | 1.96 | 1.97 | 1.97 | 1.99 | 1.97 | 2.00 |
