# Worst case over the dial, vp, eta = 0

Each cell gives the observed order of the worst error over the dial, the smallest and largest local slope, and the verdict. The last entry is the width that attains the worst error at the last budget of the range.

| grid | method | p | Wasserstein-2 | variance | mean | second moment | Kullback-Leibler (half slope) |
|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 0.46 [0.41, 0.49] reduced (s = 0) | 1.00 [0.99, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 0.58 [0.45, 0.72] reduced (s = 0.001) |
| U0 | exponential-euler-noise | 1 | 0.53 [0.44, 0.62] reduced (s = 0.003) | 0.99 [0.99, 0.99] keeps (s = 1) | exact | 0.99 [0.99, 0.99] keeps (s = 1) | 0.20 [0.14, 0.29] reduced (s = 0.001) |
| U0 | exponential-euler-data | 1 | 0.53 [0.44, 0.62] reduced (s = 0.003) | 0.99 [0.99, 0.99] keeps (s = 1) | exact | 0.99 [0.99, 0.99] keeps (s = 1) | 0.20 [0.14, 0.29] reduced (s = 0.001) |
| U0 | heun | 2 | 0.46 [0.40, 0.49] reduced (s = 0) | 1.02 [0.89, 1.48] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.18 [1.04, 1.46] reduced (s = 0) | 0.56 [0.43, 0.71] reduced (s = 0.001) |
| U0 | srk2-additive | 2 | 0.52 [0.50, 0.56] reduced (s = 0) | 1.04 [1.01, 1.11] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.05 [1.01, 1.12] reduced (s = 0) | 0.62 [0.58, 0.72] reduced (s = 0.001) |
| U0 | exponential-midpoint-noise | 2 | 0.53 [0.35, 0.72] reduced (s = 0.003) | 1.06 [1.01, 1.16] reduced (s = 0.1) | exact | 1.06 [1.01, 1.16] reduced (s = 0.1) | 0.16 [0.12, 0.23] reduced (s = 0.001) |
| U0 | exponential-midpoint-data | 2 | 0.53 [0.37, 0.70] reduced (s = 0.003) | 1.15 [1.04, 1.33] reduced (s = 1) | exact | 1.15 [1.04, 1.33] reduced (s = 1) | 0.16 [0.12, 0.23] reduced (s = 0.001) |
| G2 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.01 [1.00, 1.03] keeps (s = 0.001) |
| G2 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 0.001) |
| G2 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 0.001) |
| G2 | heun | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 1.99 [1.98, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 1.77 [0.81, 2.01] reduced (s = 0.001) |
| G2 | srk2-additive | 2 | 1.00 [0.99, 1.00] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.79 [0.94, 2.01] reduced (s = 0.001) |
| G2 | exponential-midpoint-noise | 2 | 2.15 [1.41, 2.62] reduced (s = 0.001) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.17 [1.49, 2.62] reduced (s = 0.001) |
| G2 | exponential-midpoint-data | 2 | 1.67 [1.25, 1.84] reduced (s = 0.001) | 1.99 [1.99, 2.00] keeps (s = 1) | exact | 1.99 [1.99, 2.00] keeps (s = 1) | 1.69 [1.32, 1.84] reduced (s = 0.001) |
| G3 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0.001) |
| G3 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.001) |
| G3 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.001) |
| G3 | heun | 2 | 1.50 [1.50, 1.50] reduced (s = 0) | 2.02 [2.00, 2.05] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.02 [2.00, 2.06] keeps (s = 0.001) |
| G3 | srk2-additive | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 0.001) |
| G3 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 1.85 [1.50, 1.98] reduced (s = 0.001) |
| G3 | exponential-midpoint-data | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0.001) |
| G4 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0.001) |
| G4 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.001) |
| G4 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.001) |
| G4 | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0.001) |
| G4 | srk2-additive | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0.001) |
| G4 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0.001) |
| G4 | exponential-midpoint-data | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 0.001) |
| Us | euler-maruyama | 1 | 0.99 [0.92, 1.00] keeps (s = 0) | 1.00 [0.99, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 0.98 [0.91, 1.00] keeps (s = 0) |
| Us | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 0.03) |
| Us | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 0.03) |
| Us | lawson-euler-noise | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 1.04 [1.01, 1.12] keeps (s = 0) |
| Us | lawson-euler-data | 1 | 0.89 [0.74, 0.98] reduced (s = 1) | 0.86 [0.66, 0.97] reduced (s = 1) | 0.89 [0.74, 0.98] reduced (s = 1) | 0.86 [0.66, 0.97] reduced (s = 1) | 0.95 [0.85, 0.99] keeps (s = 0) |
| Us | heun | 2 | 2.01 [1.85, 2.06] keeps (s = 0) | 1.96 [1.61, 2.05] reduced (s = 0) | 2.24 [2.05, 2.56] keeps (s = 0) | 2.12 [2.04, 2.23] keeps (s = 0) | 2.03 [1.95, 2.06] keeps (s = 0) |
| Us | srk2-additive | 2 | 2.08 [2.01, 2.12] keeps (s = 0) | 1.94 [1.36, 2.07] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.94 [1.36, 2.07] reduced (s = 0) | 2.20 [2.04, 2.72] keeps (s = 0) |
| Us | exponential-midpoint-noise | 2 | 1.98 [1.89, 2.01] keeps (s = 0.03) | 1.99 [1.97, 2.00] keeps (s = 1) | exact | 1.99 [1.97, 2.00] keeps (s = 1) | 1.89 [1.62, 2.01] reduced (s = 0.01) |
| Us | exponential-midpoint-data | 2 | 1.89 [1.67, 1.99] reduced (s = 0.03) | 1.99 [1.96, 2.00] keeps (s = 1) | exact | 1.99 [1.96, 2.00] keeps (s = 1) | 1.80 [1.52, 1.98] reduced (s = 0.01) |
| Us | lawson-platen2-noise | 2 | 2.08 [2.04, 2.10] keeps (s = 0) | 2.01 [2.00, 2.04] keeps (s = 1) | exact | 2.01 [2.00, 2.04] keeps (s = 1) | 2.06 [2.00, 2.09] keeps (s = 0) |
| Us | lawson-platen2-data | 2 | 1.72 [1.32, 1.95] reduced (s = 1) | 1.71 [1.28, 1.95] reduced (s = 1) | 1.72 [1.32, 1.95] reduced (s = 1) | 1.71 [1.28, 1.95] reduced (s = 1) | 1.83 [1.50, 1.99] reduced (s = 0) |
| L | euler-maruyama | 1 | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0.3) | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0) |
| L | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) |
| L | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) |
| L | lawson-euler-noise | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 1) | exact | 0.99 [0.97, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| L | lawson-euler-data | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.96, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0) |
| L | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0) |
| L | srk2-additive | 2 | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0) |
| L | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) |
| L | exponential-midpoint-data | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | exact | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) |
| L | lawson-platen2-noise | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0) |
| L | lawson-platen2-data | 2 | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
| K | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.01 [1.00, 1.02] keeps (s = 0.3) | 1.00 [0.99, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.01] keeps (s = 0) |
| K | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.03) |
| K | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | exact | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.03) |
| K | lawson-euler-noise | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| K | lawson-euler-data | 1 | 0.99 [0.96, 1.00] keeps (s = 1) | 0.98 [0.94, 1.00] keeps (s = 1) | 0.99 [0.96, 1.00] keeps (s = 1) | 0.98 [0.94, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0) |
| K | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 1) | 1.99 [1.99, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0) |
| K | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 0.1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0) |
| K | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.03) |
| K | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 0.03) |
| K | lawson-platen2-noise | 2 | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 0) |
| K | lawson-platen2-data | 2 | 1.99 [1.97, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 1.99 [1.97, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
