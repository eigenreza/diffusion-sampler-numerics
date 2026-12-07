# Worst case over the dial, ve, eta = 0

Each cell gives the observed order of the worst error over the dial, the smallest and largest local slope, and the verdict. The last entry is the width that attains the worst error at the last budget of the range.

| grid | method | p | Wasserstein-2 | variance | mean | second moment | Kullback-Leibler (half slope) |
|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.20 [0.12, 0.33] reduced (s = 0.001) |
| U0 | exponential-euler-noise | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.20 [0.12, 0.33] reduced (s = 0.001) |
| U0 | exponential-euler-data | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.20 [0.12, 0.33] reduced (s = 0.001) |
| U0 | heun | 2 | 1.00 [0.77, 1.22] reduced (s = 0.01) | 1.99 [1.95, 2.00] keeps (s = 0.1) | exact | 1.99 [1.95, 2.00] keeps (s = 0.1) | 0.15 [0.10, 0.23] reduced (s = 0.001) |
| U0 | srk2-additive | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 1.99 [1.95, 2.01] keeps (s = 0.1) | exact | 1.99 [1.95, 2.01] keeps (s = 0.1) | 1.04 [1.00, 1.17] reduced (s = 0.001) |
| U0 | exponential-midpoint-noise | 2 | 1.00 [0.80, 1.18] reduced (s = 0.01) | 2.00 [1.88, 2.13] keeps (s = 0.03) | exact | 2.00 [1.88, 2.13] keeps (s = 0.03) | 0.15 [0.10, 0.23] reduced (s = 0.001) |
| U0 | exponential-midpoint-data | 2 | 1.01 [0.89, 1.12] reduced (s = 0.01) | 1.82 [1.71, 1.87] reduced (s = 1) | exact | 1.82 [1.71, 1.87] reduced (s = 1) | 0.15 [0.10, 0.23] reduced (s = 0.001) |
| G2 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.97 [0.91, 1.00] keeps (s = 0.001) |
| G2 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.97 [0.91, 1.00] keeps (s = 0.001) |
| G2 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.97 [0.91, 1.00] keeps (s = 0.001) |
| G2 | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 0.001) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 1.78 [1.40, 2.00] reduced (s = 0.001) |
| G2 | srk2-additive | 2 | 2.05 [1.97, 2.09] keeps (s = 0.001) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 1.86 [0.46, 2.17] reduced (s = 0.001) |
| G2 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 0.001) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 1.82 [0.82, 2.93] reduced (s = 0.001) |
| G2 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.95 [1.86, 2.10] keeps (s = 0.001) |
| G3 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 0.001) |
| G3 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 0.001) |
| G3 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 0.001) |
| G3 | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0.001) |
| G3 | srk2-additive | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.04 [2.01, 2.10] keeps (s = 0.001) |
| G3 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 0.001) |
| G3 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.98 [1.93, 2.00] keeps (s = 0.001) |
| G4 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.001) |
| G4 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.001) |
| G4 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.001) |
| G4 | heun | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0.001) |
| G4 | srk2-additive | 2 | 2.01 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.02 [2.00, 2.06] keeps (s = 0.001) |
| G4 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0.001) |
| G4 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 0.001) |
| Us | euler-maruyama | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.50 [0.19, 0.75] reduced (s = 0.003) |
| Us | exponential-euler-noise | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.50 [0.19, 0.75] reduced (s = 0.003) |
| Us | exponential-euler-data | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | exact | 0.98 [0.96, 1.00] keeps (s = 1) | 0.50 [0.19, 0.75] reduced (s = 0.003) |
| Us | lawson-euler-noise | 1 | 1.12 [1.05, 1.24] keeps (s = 0.1) | 1.04 [1.01, 1.09] keeps (s = 1) | exact | 1.04 [1.01, 1.09] keeps (s = 1) | 1.24 [0.17, 1.52] reduced (s = 0.003) |
| Us | lawson-euler-data | 1 | 0.17 [0.05, 0.36] reduced (s = 1) | 0.07 [0.01, 0.21] reduced (s = 1) | 0.17 [0.05, 0.36] reduced (s = 1) | 0.07 [0.01, 0.21] reduced (s = 1) | 0.24 [0.07, 0.50] reduced (s = 0) |
| Us | heun | 2 | 1.26 [1.09, 1.42] reduced (s = 0.003) | 2.00 [1.98, 2.02] keeps (s = 1) | exact | 2.00 [1.98, 2.02] keeps (s = 1) | 1.09 [1.00, 1.33] reduced (s = 0.003) |
| Us | srk2-additive | 2 | 2.87 [2.79, 2.96] keeps (s = 0) | 5.71 [5.43, 5.92] keeps (s = 0) | exact | 5.71 [5.43, 5.92] keeps (s = 0) | 2.86 [2.73, 2.96] keeps (s = 0) |
| Us | exponential-midpoint-noise | 2 | 1.41 [1.17, 1.65] reduced (s = 0.01) | 1.92 [1.88, 1.97] keeps (s = 1) | exact | 1.92 [1.88, 1.97] keeps (s = 1) | 0.87 [0.51, 1.32] reduced (s = 0.003) |
| Us | exponential-midpoint-data | 2 | 1.30 [1.10, 1.64] reduced (s = 0.01) | 1.89 [1.76, 1.96] reduced (s = 1) | exact | 1.89 [1.76, 1.96] reduced (s = 1) | 0.51 [0.28, 0.94] reduced (s = 0.003) |
| Us | lawson-platen2-noise | 2 | 1.71 [1.49, 1.98] reduced (s = 0) | 3.05 [2.03, 3.34] keeps (s = 1) | exact | 3.05 [2.03, 3.34] keeps (s = 1) | 1.67 [1.49, 1.87] reduced (s = 0) |
| Us | lawson-platen2-data | 2 | 0.36 [0.26, 0.63] reduced (s = 1) | 0.19 [0.03, 0.49] reduced (s = 1) | 0.49 [0.34, 0.63] reduced (s = 1) | 0.50 [0.27, 0.67] reduced (s = 1) | 0.57 [0.34, 0.91] reduced (s = 0) |
| L | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) |
| L | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) |
| L | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) |
| L | lawson-euler-noise | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 1) | exact | 0.99 [0.97, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 0) |
| L | lawson-euler-data | 1 | 0.99 [0.97, 1.00] keeps (s = 1) | 0.98 [0.94, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 1) | 0.98 [0.94, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0) |
| L | heun | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.1) |
| L | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0) |
| L | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0.3) |
| L | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 0.3) |
| L | lawson-platen2-noise | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0) |
| L | lawson-platen2-data | 2 | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
| K | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.01) |
| K | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.01) |
| K | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.01) |
| K | lawson-euler-noise | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 0) |
| K | lawson-euler-data | 1 | 0.98 [0.95, 1.00] keeps (s = 1) | 0.97 [0.91, 0.99] keeps (s = 1) | 0.98 [0.95, 1.00] keeps (s = 1) | 0.97 [0.91, 0.99] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| K | heun | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0.003) |
| K | srk2-additive | 2 | 2.01 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0) |
| K | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.01) |
| K | exponential-midpoint-data | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 0.01) |
| K | lawson-platen2-noise | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.04] keeps (s = 0) |
| K | lawson-platen2-data | 2 | 1.99 [1.96, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
