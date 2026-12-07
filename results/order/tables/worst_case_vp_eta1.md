# Worst case over the dial, vp, eta = 1

Each cell gives the observed order of the worst error over the dial, the smallest and largest local slope, and the verdict. The last entry is the width that attains the worst error at the last budget of the range.

| grid | method | p | Wasserstein-2 | variance | mean | second moment | Kullback-Leibler (half slope) |
|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 0.55 [0.51, 0.63] reduced (s = 0) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 0.62 [0.59, 0.68] reduced (s = 0.001) |
| U0 | exponential-euler-noise | 1 | 0.53 [0.51, 0.59] reduced (s = 0) | 0.97 [0.97, 0.98] keeps (s = 1) | exact | 0.97 [0.97, 0.98] keeps (s = 1) | 0.62 [0.58, 0.74] reduced (s = 0.001) |
| U0 | exponential-euler-data | 1 | 0.66 [0.46, 0.97] reduced (s = 0.003) | 0.98 [0.97, 0.99] keeps (s = 1) | exact | 0.98 [0.97, 0.99] keeps (s = 1) | 0.19 [0.14, 0.28] reduced (s = 0.001) |
| U0 | heun | 2 | 0.58 [0.52, 0.69] reduced (s = 0) | 1.16 [1.03, 1.39] reduced (s = 0) | 2.06 [2.01, 2.15] keeps (s = 0) | 1.22 [1.05, 1.52] reduced (s = 0) | 0.62 [0.59, 0.70] reduced (s = 0.001) |
| U0 | srk2-additive | 2 | 0.54 [0.51, 0.61] reduced (s = 0) | 1.09 [1.02, 1.22] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.09 [1.02, 1.22] reduced (s = 0) | 0.59 [0.57, 0.62] reduced (s = 0.001) |
| U0 | heun-midpoint-noise | 2 | 0.58 [0.52, 0.69] reduced (s = 0) | 1.16 [1.03, 1.39] reduced (s = 0) | 2.06 [2.01, 2.15] keeps (s = 0) | 1.22 [1.05, 1.52] reduced (s = 0) | 0.62 [0.59, 0.70] reduced (s = 0.001) |
| U0 | exponential-midpoint-noise | 2 | 0.55 [0.51, 0.63] reduced (s = 0) | 1.10 [1.02, 1.26] reduced (s = 0) | exact | 1.10 [1.02, 1.26] reduced (s = 0) | 0.59 [0.57, 0.64] reduced (s = 0.001) |
| U0 | exponential-midpoint-data | 2 | 0.54 [0.42, 0.68] reduced (s = 0.003) | 1.31 [1.12, 1.53] reduced (s = 1) | exact | 1.31 [1.12, 1.53] reduced (s = 1) | 0.16 [0.12, 0.23] reduced (s = 0.001) |
| G2 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.02 [1.00, 1.03] keeps (s = 0.001) |
| G2 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 0) | 1.01 [1.00, 1.04] keeps (s = 1) | exact | 1.01 [1.00, 1.04] keeps (s = 1) | 0.90 [0.64, 0.99] reduced (s = 0.001) |
| G2 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.79 [0.64, 0.91] reduced (s = 0.001) |
| G2 | heun | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.84 [1.16, 2.31] reduced (s = 0.001) |
| G2 | srk2-additive | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 1.84 [1.17, 2.28] reduced (s = 0.001) |
| G2 | heun-midpoint-noise | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 1.84 [1.16, 2.31] reduced (s = 0.001) |
| G2 | exponential-midpoint-noise | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 1.94 [1.77, 2.03] reduced (s = 0.3) | exact | 1.94 [1.77, 2.03] reduced (s = 0.3) | 1.80 [0.56, 2.46] reduced (s = 0.001) |
| G2 | exponential-midpoint-data | 2 | 1.33 [1.05, 1.58] reduced (s = 0.001) | 1.99 [1.98, 1.99] keeps (s = 1) | exact | 1.99 [1.98, 1.99] keeps (s = 1) | 1.35 [1.12, 1.59] reduced (s = 0.001) |
| G3 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0.001) |
| G3 | exponential-euler-noise | 1 | 1.01 [1.00, 1.01] keeps (s = 1) | 1.01 [1.00, 1.01] keeps (s = 1) | exact | 1.01 [1.00, 1.01] keeps (s = 1) | 0.98 [0.93, 1.00] keeps (s = 0.001) |
| G3 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.96 [0.89, 0.99] keeps (s = 0.001) |
| G3 | heun | 2 | 1.50 [1.50, 1.50] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.04 [2.01, 2.12] keeps (s = 0.001) |
| G3 | srk2-additive | 2 | 1.54 [1.50, 1.76] reduced (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.04 [2.01, 2.12] keeps (s = 0.001) |
| G3 | heun-midpoint-noise | 2 | 1.50 [1.50, 1.50] reduced (s = 0) | 2.01 [2.00, 2.02] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.04 [2.01, 2.12] keeps (s = 0.001) |
| G3 | exponential-midpoint-noise | 2 | 1.50 [1.50, 1.50] reduced (s = 0) | 1.96 [1.86, 1.99] keeps (s = 1) | exact | 1.96 [1.86, 1.99] keeps (s = 1) | 1.73 [1.04, 1.97] reduced (s = 0.001) |
| G3 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.85 [1.62, 1.97] reduced (s = 0.001) |
| G4 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0.3) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0.001) |
| G4 | exponential-euler-noise | 1 | 1.00 [1.00, 1.01] keeps (s = 1) | 1.01 [1.00, 1.01] keeps (s = 1) | exact | 1.01 [1.00, 1.01] keeps (s = 1) | 0.99 [0.96, 1.00] keeps (s = 0.001) |
| G4 | exponential-euler-data | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 0.98 [0.96, 1.00] keeps (s = 0.001) |
| G4 | heun | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | 2.02 [2.00, 2.04] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.02 [2.00, 2.07] keeps (s = 0.001) |
| G4 | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.02 [2.00, 2.07] keeps (s = 0.001) |
| G4 | heun-midpoint-noise | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | 2.02 [2.00, 2.04] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.02 [2.00, 2.07] keeps (s = 0.001) |
| G4 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 0) | 1.95 [1.83, 1.99] keeps (s = 1) | exact | 1.95 [1.83, 1.99] keeps (s = 1) | 2.01 [2.00, 2.01] keeps (s = 0.001) |
| G4 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.96 [1.88, 2.00] keeps (s = 0.001) |
| Us | euler-maruyama | 1 | 1.09 [1.02, 1.16] keeps (s = 0) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.06 [1.02, 1.10] keeps (s = 0) |
| Us | exponential-euler-noise | 1 | 1.18 [1.04, 1.37] keeps (s = 0) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 1.16 [1.04, 1.31] keeps (s = 0) |
| Us | exponential-euler-data | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.93 [0.84, 0.99] keeps (s = 0.03) |
| Us | lawson-euler-noise | 1 | 1.37 [1.08, 1.76] keeps (s = 0) | 1.01 [1.00, 1.01] keeps (s = 1) | exact | 1.01 [1.00, 1.01] keeps (s = 1) | 1.34 [1.07, 1.66] keeps (s = 0) |
| Us | lawson-euler-data | 1 | 0.77 [0.50, 0.94] reduced (s = 1) | 0.66 [0.32, 0.91] reduced (s = 1) | 0.77 [0.50, 0.94] reduced (s = 1) | 0.66 [0.32, 0.91] reduced (s = 1) | 0.91 [0.73, 0.99] reduced (s = 0) |
| Us | heun | 2 | 1.96 [1.06, 2.86] reduced (s = 0) | 2.11 [0.99, 4.23] reduced (s = 0) | 2.45 [2.10, 2.95] keeps (s = 0) | 2.05 [1.46, 2.89] reduced (s = 0) | 1.93 [1.06, 2.55] reduced (s = 0) |
| Us | srk2-additive | 2 | 1.99 [1.20, 2.74] reduced (s = 0) | 2.18 [1.25, 4.27] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.18 [1.25, 4.27] reduced (s = 0) | 1.96 [1.25, 2.34] reduced (s = 0) |
| Us | heun-midpoint-noise | 2 | 1.96 [1.06, 2.85] reduced (s = 0) | 2.11 [0.98, 4.23] reduced (s = 0) | 2.45 [2.10, 2.95] keeps (s = 0) | 2.05 [1.46, 2.88] reduced (s = 0) | 1.93 [1.06, 2.55] reduced (s = 0) |
| Us | exponential-midpoint-noise | 2 | 2.73 [1.34, 3.84] reduced (s = 0) | 2.14 [1.98, 3.02] keeps (s = 1) | exact | 2.14 [1.98, 3.02] keeps (s = 1) | 2.72 [0.59, 4.30] reduced (s = 0) |
| Us | exponential-midpoint-data | 2 | 1.76 [1.36, 1.97] reduced (s = 0.03) | 1.94 [1.82, 2.00] keeps (s = 1) | exact | 1.94 [1.82, 2.00] keeps (s = 1) | 1.70 [1.37, 1.95] reduced (s = 0.01) |
| Us | lawson-platen2-noise | 2 | 2.02 [0.05, 5.21] reduced (s = 0) | 1.99 [1.97, 2.00] keeps (s = 1) | exact | 1.99 [1.97, 2.00] keeps (s = 1) | 1.81 [-2.03, 7.09] reduced (s = 0) |
| Us | lawson-platen2-data | 2 | 1.55 [1.00, 1.90] reduced (s = 1) | 1.49 [0.85, 1.90] reduced (s = 1) | 1.55 [1.00, 1.90] reduced (s = 1) | 1.49 [0.85, 1.90] reduced (s = 1) | 1.77 [1.35, 1.99] reduced (s = 0) |
| L | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0) |
| L | exponential-euler-noise | 1 | 1.00 [1.00, 1.01] keeps (s = 0) | 1.86 [1.67, 1.97] keeps (s = 1) | exact | 1.86 [1.67, 1.97] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0) |
| L | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) |
| L | lawson-euler-noise | 1 | 1.01 [1.00, 1.02] keeps (s = 0) | 1.92 [1.80, 1.98] keeps (s = 1) | exact | 1.92 [1.80, 1.98] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0) |
| L | lawson-euler-data | 1 | 0.97 [0.93, 1.00] keeps (s = 1) | 0.95 [0.87, 0.99] keeps (s = 1) | 0.97 [0.93, 1.00] keeps (s = 1) | 0.95 [0.87, 0.99] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 0) |
| L | heun | 2 | 2.01 [2.00, 2.03] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.04] keeps (s = 0) |
| L | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.01] keeps (s = 0.3) | 2.01 [2.00, 2.04] keeps (s = 0) |
| L | heun-midpoint-noise | 2 | 2.01 [2.00, 2.03] keeps (s = 0.3) | 2.01 [2.00, 2.04] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 0.3) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.01 [2.00, 2.04] keeps (s = 0) |
| L | exponential-midpoint-noise | 2 | 2.06 [1.97, 2.51] keeps (s = 0) | 3.09 [3.06, 3.15] keeps (s = 1) | exact | 3.09 [3.06, 3.15] keeps (s = 1) | 1.98 [1.93, 2.00] keeps (s = 0) |
| L | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) |
| L | lawson-platen2-noise | 2 | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 0) |
| L | lawson-platen2-data | 2 | 1.99 [1.96, 2.00] keeps (s = 1) | 1.98 [1.95, 2.00] keeps (s = 1) | 1.99 [1.96, 2.00] keeps (s = 1) | 1.98 [1.95, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
| K | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0) |
| K | exponential-euler-noise | 1 | 0.99 [0.96, 1.00] keeps (s = 1) | 0.99 [0.96, 1.00] keeps (s = 1) | exact | 0.99 [0.96, 1.00] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0) |
| K | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.03) |
| K | lawson-euler-noise | 1 | 0.97 [0.92, 1.00] keeps (s = 1) | 0.97 [0.92, 1.00] keeps (s = 1) | exact | 0.97 [0.92, 1.00] keeps (s = 1) | 1.01 [1.00, 1.04] keeps (s = 0) |
| K | lawson-euler-data | 1 | 0.96 [0.89, 0.99] keeps (s = 1) | 0.93 [0.80, 0.99] keeps (s = 1) | 0.96 [0.89, 0.99] keeps (s = 1) | 0.93 [0.80, 0.99] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| K | heun | 2 | 2.03 [2.00, 2.07] keeps (s = 0) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.00 [2.00, 2.00] keeps (s = 1) | 2.03 [2.00, 2.08] keeps (s = 0) |
| K | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.00 [2.00, 2.01] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.03 [2.00, 2.08] keeps (s = 0) |
| K | heun-midpoint-noise | 2 | 2.03 [2.00, 2.07] keeps (s = 0) | 2.02 [2.00, 2.06] keeps (s = 0.3) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.01 [2.00, 2.02] keeps (s = 0.3) | 2.03 [2.00, 2.08] keeps (s = 0) |
| K | exponential-midpoint-noise | 2 | 2.02 [2.00, 2.06] keeps (s = 1) | 2.02 [2.00, 2.06] keeps (s = 1) | exact | 2.02 [2.00, 2.06] keeps (s = 1) | 1.94 [1.81, 1.99] keeps (s = 0) |
| K | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 0.03) |
| K | lawson-platen2-noise | 2 | 2.01 [2.00, 2.04] keeps (s = 1) | 2.01 [2.00, 2.04] keeps (s = 1) | exact | 2.01 [2.00, 2.04] keeps (s = 1) | 2.03 [2.01, 2.09] keeps (s = 0) |
| K | lawson-platen2-data | 2 | 1.97 [1.92, 2.00] keeps (s = 1) | 1.97 [1.91, 2.00] keeps (s = 1) | 1.97 [1.92, 2.00] keeps (s = 1) | 1.97 [1.91, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
