# Observed order for each width, variance, vp, eta = 0

| grid | method | p | s = 1 | s = 0.3 | s = 0.1 | s = 0.03 | s = 0.01 | s = 0.003 | s = 0.001 | s = 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | exact | 1.00 | 1.00 | 0.99 | 1.00 | 0.98 | 0.94 | 0.92 |
| U0 | exponential-euler-noise | 1 | 0.99 | 0.97 | 0.93 | 0.83 | 0.61 | 0.22 | 0.04 | exact |
| U0 | exponential-euler-data | 1 | 0.99 | 0.97 | 0.93 | 0.83 | 0.61 | 0.22 | 0.04 | exact |
| U0 | heun | 2 | exact | 2.00 | 1.99 | 1.91 | 1.57 | 1.09 | 0.95 | 0.92 |
| U0 | srk2-additive | 2 | exact | 2.00 | 1.99 | sign change | 1.70 | 1.21 | 1.07 | 1.04 |
| U0 | exponential-midpoint-noise | 2 | 0.99 | 1.04 | 1.06 | 0.97 | 0.60 | 0.15 | 0.02 | exact |
| U0 | exponential-midpoint-data | 2 | 1.15 | 1.12 | 1.08 | 0.96 | 0.59 | 0.15 | 0.02 | exact |
| G2 | euler-maruyama | 1 | exact | 1.00 | 0.96 | 1.01 | 1.00 | 1.02 | 1.05 | 1.99 |
| G2 | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.98 | 0.94 | exact |
| G2 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.98 | 0.94 | exact |
| G2 | heun | 2 | exact | 1.99 | 2.00 | 2.00 | 2.00 | 1.99 | 1.75 | 2.00 |
| G2 | srk2-additive | 2 | exact | 2.00 | 2.00 | 2.01 | 2.01 | 1.99 | 1.78 | 1.99 |
| G2 | exponential-midpoint-noise | 2 | 2.00 | 1.97 | 1.86 | sign change | sign change | 2.79 | 2.10 | exact |
| G2 | exponential-midpoint-data | 2 | 1.99 | 1.97 | 1.93 | 1.89 | 1.86 | 1.80 | 1.61 | exact |
| G3 | euler-maruyama | 1 | exact | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.02 | 2.96 |
| G3 | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | exact |
| G3 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | 0.99 | exact |
| G3 | heun | 2 | exact | 2.02 | 1.99 | 2.00 | 2.01 | 2.01 | 2.02 | 2.92 |
| G3 | srk2-additive | 2 | exact | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.02 | 2.84 |
| G3 | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 1.99 | 1.98 | 1.94 | 1.85 | exact |
| G3 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| G4 | euler-maruyama | 1 | exact | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 1.01 | 3.84 |
| G4 | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | exact |
| G4 | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.99 | exact |
| G4 | heun | 2 | exact | 2.01 | 2.02 | 2.01 | 2.00 | 2.01 | 2.01 | 4.20 |
| G4 | srk2-additive | 2 | exact | 2.00 | 2.00 | 2.00 | 2.01 | 2.01 | 2.01 | 3.52 |
| G4 | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| G4 | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 1.99 | exact |
| Us | euler-maruyama | 1 | exact | 1.00 | 1.00 | 0.99 | 1.00 | 1.00 | 1.00 | 1.00 |
| Us | exponential-euler-noise | 1 | 1.00 | 1.00 | 0.99 | 0.98 | 0.97 | 0.96 | 0.95 | exact |
| Us | exponential-euler-data | 1 | 1.00 | 1.00 | 0.99 | 0.98 | 0.97 | 0.96 | 0.95 | exact |
| Us | lawson-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.96 | 0.95 | 0.95 | 0.95 | 0.95 |
| Us | lawson-euler-data | 1 | 0.86 | 0.86 | 0.86 | 0.87 | 0.89 | 0.90 | 0.91 | exact |
| Us | heun | 2 | exact | 2.00 | 2.00 | 2.01 | 2.02 | 1.97 | 1.96 | 1.96 |
| Us | srk2-additive | 2 | exact | 2.00 | 2.01 | 2.03 | 2.05 | 1.96 | 1.93 | 1.92 |
| Us | exponential-midpoint-noise | 2 | 1.99 | 1.99 | 1.98 | 1.98 | 1.89 | 1.78 | 1.76 | exact |
| Us | exponential-midpoint-data | 2 | 1.99 | 1.98 | 1.97 | 1.89 | 1.78 | 1.76 | 1.76 | exact |
| Us | lawson-platen2-noise | 2 | 2.01 | 1.98 | 1.98 | 2.01 | 1.99 | 2.09 | 2.11 | 2.11 |
| Us | lawson-platen2-data | 2 | 1.71 | 1.71 | 1.71 | 1.73 | 1.92 | 1.78 | 1.77 | exact |
| L | euler-maruyama | 1 | exact | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| L | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| L | lawson-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 |
| L | lawson-euler-data | 1 | 0.99 | 0.99 | 0.99 | 0.99 | 1.00 | 1.00 | 1.00 | exact |
| L | heun | 2 | exact | 1.99 | 1.97 | 2.02 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | srk2-additive | 2 | exact | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| L | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| L | lawson-platen2-noise | 2 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| L | lawson-platen2-data | 2 | 1.99 | 1.99 | 1.99 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| K | euler-maruyama | 1 | exact | 1.01 | 1.01 | 1.00 | 1.00 | 1.01 | 1.01 | 1.01 |
| K | exponential-euler-noise | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| K | exponential-euler-data | 1 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | exact |
| K | lawson-euler-noise | 1 | 0.99 | 0.99 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 | 0.98 |
| K | lawson-euler-data | 1 | 0.98 | 0.98 | 0.98 | 0.99 | 0.99 | 1.00 | 1.00 | exact |
| K | heun | 2 | exact | 1.99 | 2.00 | 1.99 | 2.01 | 2.01 | 2.01 | 2.01 |
| K | srk2-additive | 2 | exact | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| K | exponential-midpoint-noise | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| K | exponential-midpoint-data | 2 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 | exact |
| K | lawson-platen2-noise | 2 | 2.00 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 | 2.01 |
| K | lawson-platen2-data | 2 | 1.99 | 1.99 | 1.99 | 2.00 | 1.99 | 2.00 | 2.00 | exact |
