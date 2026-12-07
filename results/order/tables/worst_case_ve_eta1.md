# Worst case over the dial, ve, eta = 1

Each cell gives the observed order of the worst error over the dial, the smallest and largest local slope, and the verdict. The last entry is the width that attains the worst error at the last budget of the range.

| grid | method | p | Wasserstein-2 | variance | mean | second moment | Kullback-Leibler (half slope) |
|---|---|---|---|---|---|---|---|
| U0 | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 0) | 2.00 [2.00, 2.00] keeps (s = 0) | exact | 2.00 [2.00, 2.00] keeps (s = 0) | 1.02 [1.00, 1.08] keeps (s = 0.001) |
| U0 | exponential-euler-noise | 1 | 1.00 [1.00, 1.00] keeps (s = 0) | 0.97 [0.92, 0.99] keeps (s = 1) | exact | 0.97 [0.92, 0.99] keeps (s = 1) | 1.02 [1.00, 1.10] keeps (s = 0.001) |
| U0 | exponential-euler-data | 1 | 0.89 [0.79, 0.96] reduced (s = 1) | 0.88 [0.75, 0.96] reduced (s = 1) | exact | 0.88 [0.75, 0.96] reduced (s = 1) | 0.20 [0.12, 0.33] reduced (s = 0.001) |
| U0 | heun | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 0) | exact | 2.00 [2.00, 2.00] keeps (s = 0) | 1.01 [1.00, 1.02] reduced (s = 0.001) |
| U0 | srk2-additive | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 0) | exact | 2.00 [2.00, 2.00] keeps (s = 0) | 1.01 [1.00, 1.03] reduced (s = 0.001) |
| U0 | heun-midpoint-noise | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 0) | exact | 2.00 [2.00, 2.00] keeps (s = 0) | 1.00 [1.00, 1.02] reduced (s = 0.001) |
| U0 | exponential-midpoint-noise | 2 | 1.00 [1.00, 1.00] reduced (s = 0) | 2.00 [2.00, 2.00] keeps (s = 0) | exact | 2.00 [2.00, 2.00] keeps (s = 0) | 1.01 [1.00, 1.03] reduced (s = 0.001) |
| U0 | exponential-midpoint-data | 2 | 1.00 [0.95, 1.07] reduced (s = 0.01) | 1.55 [1.29, 1.73] reduced (s = 1) | exact | 1.55 [1.29, 1.73] reduced (s = 1) | 0.15 [0.10, 0.23] reduced (s = 0.001) |
| G2 | euler-maruyama | 1 | 1.00 [1.00, 1.01] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 1) | exact | 1.01 [1.00, 1.02] keeps (s = 1) | 1.18 [1.03, 1.64] keeps (s = 0.001) |
| G2 | exponential-euler-noise | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.69 [0.22, 0.96] reduced (s = 0.001) |
| G2 | exponential-euler-data | 1 | 0.99 [0.97, 1.00] keeps (s = 1) | 0.99 [0.97, 1.00] keeps (s = 1) | exact | 0.99 [0.97, 1.00] keeps (s = 1) | 0.84 [0.67, 0.96] reduced (s = 0.001) |
| G2 | heun | 2 | 2.00 [2.00, 2.00] keeps (s = 0) | 2.03 [2.00, 2.08] keeps (s = 1) | exact | 2.03 [2.00, 2.08] keeps (s = 1) | 2.40 [1.91, 3.40] keeps (s = 0.001) |
| G2 | srk2-additive | 2 | 2.32 [2.06, 3.45] keeps (s = 0.001) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.26 [1.94, 3.19] keeps (s = 0.001) |
| G2 | heun-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 0) | 3.60 [3.01, 4.00] keeps (s = 1) | exact | 3.60 [3.01, 4.00] keeps (s = 1) | 3.10 [2.25, 4.01] keeps (s = 0.001) |
| G2 | exponential-midpoint-noise | 2 | 2.00 [2.00, 2.00] keeps (s = 0) | 2.00 [2.00, 2.01] keeps (s = 1) | exact | 2.00 [2.00, 2.01] keeps (s = 1) | 2.32 [2.01, 3.25] keeps (s = 0.001) |
| G2 | exponential-midpoint-data | 2 | 1.98 [1.95, 2.00] keeps (s = 1) | 1.98 [1.95, 2.00] keeps (s = 1) | exact | 1.98 [1.95, 2.00] keeps (s = 1) | 1.49 [1.14, 1.88] reduced (s = 0.001) |
| G3 | euler-maruyama | 1 | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | exact | 1.00 [1.00, 1.01] keeps (s = 1) | 1.02 [1.00, 1.06] keeps (s = 0.001) |
| G3 | exponential-euler-noise | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.92 [0.74, 0.99] reduced (s = 0.001) |
| G3 | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.96 [0.90, 0.99] keeps (s = 0.001) |
| G3 | heun | 2 | 2.73 [2.00, 3.00] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 2.17 [2.03, 2.48] keeps (s = 0.001) |
| G3 | srk2-additive | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.09 [2.02, 2.26] keeps (s = 0.001) |
| G3 | heun-midpoint-noise | 2 | 2.93 [2.52, 3.00] keeps (s = 1) | 2.03 [2.01, 2.09] keeps (s = 1) | exact | 2.03 [2.01, 2.09] keeps (s = 1) | 2.27 [2.06, 2.67] keeps (s = 0.001) |
| G3 | exponential-midpoint-noise | 2 | 2.51 [2.00, 3.00] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 2.16 [2.01, 2.66] keeps (s = 0.001) |
| G3 | exponential-midpoint-data | 2 | 1.99 [1.98, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 1) | exact | 1.99 [1.98, 2.00] keeps (s = 1) | 1.90 [1.67, 1.99] reduced (s = 0.001) |
| G4 | euler-maruyama | 1 | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | exact | 1.00 [1.00, 1.01] keeps (s = 1) | 1.01 [1.00, 1.03] keeps (s = 0.001) |
| G4 | exponential-euler-noise | 1 | 0.99 [0.98, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.95 [0.85, 0.99] keeps (s = 0.001) |
| G4 | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 0.99 [0.98, 1.00] keeps (s = 1) | exact | 0.99 [0.98, 1.00] keeps (s = 1) | 0.98 [0.95, 1.00] keeps (s = 0.001) |
| G4 | heun | 2 | 2.19 [2.00, 3.29] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 2.09 [2.02, 2.26] keeps (s = 0.001) |
| G4 | srk2-additive | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.05 [2.01, 2.15] keeps (s = 0.001) |
| G4 | heun-midpoint-noise | 2 | 2.30 [2.00, 3.97] keeps (s = 1) | 2.02 [2.00, 2.07] keeps (s = 1) | exact | 2.02 [2.00, 2.07] keeps (s = 1) | 2.13 [2.02, 2.35] keeps (s = 0.001) |
| G4 | exponential-midpoint-noise | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.09 [2.01, 2.31] keeps (s = 0.001) |
| G4 | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.96 [1.87, 2.00] keeps (s = 0.001) |
| Us | euler-maruyama | 1 | 1.13 [1.03, 1.31] keeps (s = 0) | 2.14 [2.04, 2.29] keeps (s = 0) | exact | 2.14 [2.04, 2.29] keeps (s = 0) | 1.09 [1.02, 1.22] keeps (s = 0) |
| Us | exponential-euler-noise | 1 | 1.14 [1.03, 1.35] keeps (s = 0) | 0.97 [0.92, 0.99] keeps (s = 1) | exact | 0.97 [0.92, 0.99] keeps (s = 1) | 1.10 [1.02, 1.25] keeps (s = 0) |
| Us | exponential-euler-data | 1 | 0.89 [0.79, 0.96] reduced (s = 1) | 0.88 [0.75, 0.96] reduced (s = 1) | exact | 0.88 [0.75, 0.96] reduced (s = 1) | 0.37 [0.11, 0.61] reduced (s = 0.003) |
| Us | lawson-euler-noise | 1 | 1.47 [1.28, 1.75] keeps (s = 0) | 2.36 [1.03, 2.85] keeps (s = 1) | exact | 2.36 [1.03, 2.85] keeps (s = 1) | 1.45 [1.28, 1.68] keeps (s = 0) |
| Us | lawson-euler-data | 1 | 0.03 [0.00, 0.10] reduced (s = 1) | 0.00 [0.00, 0.01] reduced (s = 1) | 0.03 [0.00, 0.10] reduced (s = 1) | 0.00 [0.00, 0.01] reduced (s = 1) | 0.08 [0.00, 0.25] reduced (s = 0) |
| Us | heun | 2 | 2.04 [2.01, 2.12] keeps (s = 0) | 4.07 [4.01, 4.18] keeps (s = 0) | exact | 4.07 [4.01, 4.18] keeps (s = 0) | 2.04 [2.01, 2.09] keeps (s = 0) |
| Us | srk2-additive | 2 | 2.88 [2.74, 2.97] keeps (s = 0) | 5.76 [5.45, 5.95] keeps (s = 0) | exact | 5.76 [5.45, 5.95] keeps (s = 0) | 2.88 [2.72, 2.97] keeps (s = 0) |
| Us | heun-midpoint-noise | 2 | 2.04 [2.01, 2.13] keeps (s = 0) | 4.07 [4.02, 4.19] keeps (s = 0) | exact | 4.07 [4.02, 4.19] keeps (s = 0) | 2.04 [2.01, 2.10] keeps (s = 0) |
| Us | exponential-midpoint-noise | 2 | 1.66 [1.56, 1.81] reduced (s = 0) | 3.29 [3.13, 3.52] keeps (s = 0) | exact | 3.29 [3.13, 3.52] keeps (s = 0) | 1.65 [1.56, 1.77] reduced (s = 0) |
| Us | exponential-midpoint-data | 2 | 1.06 [0.94, 1.20] reduced (s = 0.03) | 1.55 [1.29, 1.74] reduced (s = 1) | exact | 1.55 [1.29, 1.74] reduced (s = 1) | 0.32 [0.08, 0.67] reduced (s = 0.01) |
| Us | lawson-platen2-noise | 2 | 1.65 [1.45, 1.93] reduced (s = 0) | 3.29 [2.90, 3.78] keeps (s = 0) | exact | 3.29 [2.90, 3.78] keeps (s = 0) | 1.64 [1.45, 1.90] reduced (s = 0) |
| Us | lawson-platen2-data | 2 | 0.40 [0.27, 0.53] reduced (s = 1) | 0.02 [0.00, 0.07] reduced (s = 1) | 0.44 [0.27, 0.72] reduced (s = 0) | 0.66 [0.44, 0.97] reduced (s = 0) | 0.44 [0.27, 0.72] reduced (s = 0) |
| L | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | exact | 1.00 [1.00, 1.01] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0) |
| L | exponential-euler-noise | 1 | 1.11 [1.00, 1.73] keeps (s = 0) | 2.33 [1.58, 3.12] keeps (s = 1) | exact | 2.33 [1.58, 3.12] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 0) |
| L | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [1.00, 1.00] keeps (s = 1) |
| L | lawson-euler-noise | 1 | 1.31 [1.00, 2.03] keeps (s = 0) | 2.29 [2.03, 3.12] keeps (s = 1) | exact | 2.29 [2.03, 3.12] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0) |
| L | lawson-euler-data | 1 | 0.96 [0.90, 0.99] keeps (s = 1) | 0.93 [0.81, 0.99] keeps (s = 1) | 0.96 [0.90, 0.99] keeps (s = 1) | 0.93 [0.81, 0.99] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| L | heun | 2 | 2.02 [2.00, 2.04] keeps (s = 1) | 2.02 [2.00, 2.04] keeps (s = 1) | exact | 2.02 [2.00, 2.04] keeps (s = 1) | 2.02 [2.00, 2.04] keeps (s = 0) |
| L | srk2-additive | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.04] keeps (s = 0) |
| L | heun-midpoint-noise | 2 | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.04] keeps (s = 0) |
| L | exponential-midpoint-noise | 2 | 2.63 [1.99, 3.10] keeps (s = 0) | 2.96 [2.81, 3.10] keeps (s = 1) | exact | 2.96 [2.81, 3.10] keeps (s = 1) | 1.97 [1.92, 2.00] keeps (s = 0) |
| L | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) |
| L | lawson-platen2-noise | 2 | 2.02 [2.00, 2.06] keeps (s = 1) | 2.02 [2.00, 2.06] keeps (s = 1) | exact | 2.02 [2.00, 2.06] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 0) |
| L | lawson-platen2-data | 2 | 1.98 [1.95, 2.00] keeps (s = 1) | 1.98 [1.94, 2.00] keeps (s = 1) | 1.98 [1.95, 2.00] keeps (s = 1) | 1.98 [1.94, 2.00] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
| K | euler-maruyama | 1 | 1.00 [1.00, 1.00] keeps (s = 1) | 1.00 [1.00, 1.01] keeps (s = 1) | exact | 1.00 [1.00, 1.01] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0) |
| K | exponential-euler-noise | 1 | 0.99 [0.96, 1.00] keeps (s = 1) | 0.99 [0.96, 1.00] keeps (s = 1) | exact | 0.99 [0.96, 1.00] keeps (s = 1) | 1.01 [1.00, 1.02] keeps (s = 0) |
| K | exponential-euler-data | 1 | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 1) | exact | 1.00 [0.99, 1.00] keeps (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0.01) |
| K | lawson-euler-noise | 1 | 0.98 [0.93, 1.00] keeps (s = 1) | 0.98 [0.93, 1.00] keeps (s = 1) | exact | 0.98 [0.93, 1.00] keeps (s = 1) | 1.02 [1.00, 1.05] keeps (s = 0) |
| K | lawson-euler-data | 1 | 0.94 [0.84, 0.99] keeps (s = 1) | 0.90 [0.73, 0.98] reduced (s = 1) | 0.94 [0.84, 0.99] keeps (s = 1) | 0.90 [0.73, 0.98] reduced (s = 1) | 1.00 [0.99, 1.00] keeps (s = 0) |
| K | heun | 2 | 2.01 [2.00, 2.04] keeps (s = 1) | 2.01 [2.00, 2.04] keeps (s = 1) | exact | 2.01 [2.00, 2.04] keeps (s = 1) | 2.03 [2.01, 2.10] keeps (s = 0) |
| K | srk2-additive | 2 | 2.01 [2.00, 2.02] keeps (s = 1) | 2.01 [2.00, 2.02] keeps (s = 1) | exact | 2.01 [2.00, 2.02] keeps (s = 1) | 2.03 [2.01, 2.09] keeps (s = 0) |
| K | heun-midpoint-noise | 2 | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 2.03 [2.01, 2.10] keeps (s = 0) |
| K | exponential-midpoint-noise | 2 | 2.02 [2.00, 2.05] keeps (s = 1) | 2.02 [2.00, 2.05] keeps (s = 1) | exact | 2.02 [2.00, 2.05] keeps (s = 1) | 1.93 [1.74, 1.99] reduced (s = 0) |
| K | exponential-midpoint-data | 2 | 2.00 [1.99, 2.00] keeps (s = 1) | 2.00 [1.99, 2.00] keeps (s = 1) | exact | 2.00 [1.99, 2.00] keeps (s = 1) | 1.99 [1.98, 2.00] keeps (s = 0.01) |
| K | lawson-platen2-noise | 2 | 2.01 [2.00, 2.03] keeps (s = 1) | 2.01 [2.00, 2.03] keeps (s = 1) | exact | 2.01 [2.00, 2.03] keeps (s = 1) | 2.04 [2.01, 2.11] keeps (s = 0) |
| K | lawson-platen2-data | 2 | 1.97 [1.91, 1.99] keeps (s = 1) | 1.96 [1.89, 1.99] keeps (s = 1) | 1.97 [1.91, 1.99] keeps (s = 1) | 1.96 [1.89, 1.99] keeps (s = 1) | 2.00 [2.00, 2.00] keeps (s = 0) |
