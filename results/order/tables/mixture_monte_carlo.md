# Monte Carlo cross-check of the recursion

Inside: number of the eight test functions for which the value of the recursion lies in the 95 percent interval of the Monte Carlo estimate.

| target | method | N | inside | mass left of 0, exact | mass left of 0, sampled | Wasserstein-1 | sampling floor |
|---|---|---|---|---|---|---|---|
| M(0.03) | euler-maruyama | 16 | 8 of 8 | 0.30000 | 0.33711 +- 0.00117 | 0.07792 +- 0.00234 | 0.00247 +- 0.00103 |
| M(0.03) | euler-maruyama | 64 | 8 of 8 | 0.30000 | 0.30681 +- 0.00120 | 0.01451 +- 0.00236 | 0.00318 +- 0.00081 |
| M(0.03) | exponential-euler-data | 16 | 8 of 8 | 0.30000 | 0.26309 +- 0.00092 | 0.07751 +- 0.00182 | 0.00313 +- 0.00134 |
| M(0.03) | exponential-euler-data | 64 | 6 of 8 | 0.30000 | 0.29029 +- 0.00089 | 0.02047 +- 0.00176 | 0.00289 +- 0.00112 |
| M(0.03) | heun | 16 | 8 of 8 | 0.30000 | 0.42791 +- 0.00130 | 0.36191 +- 0.00219 | 0.00299 +- 0.00085 |
| M(0.03) | heun | 64 | 8 of 8 | 0.30000 | 0.30137 +- 0.00112 | 0.00521 +- 0.00125 | 0.00273 +- 0.00092 |
| M(0.03) | exponential-midpoint-data | 16 | 8 of 8 | 0.30000 | 0.27070 +- 0.00119 | 0.06112 +- 0.00235 | 0.00349 +- 0.00101 |
| M(0.03) | exponential-midpoint-data | 64 | 8 of 8 | 0.30000 | 0.29568 +- 0.00107 | 0.00892 +- 0.00210 | 0.00336 +- 0.00136 |
| M-narrow | euler-maruyama | 16 | 8 of 8 | 0.48861 | 0.51921 +- 0.00111 | 0.08397 +- 0.00170 | 0.00449 +- 0.00106 |
| M-narrow | euler-maruyama | 64 | 8 of 8 | 0.48861 | 0.49518 +- 0.00106 | 0.01787 +- 0.00124 | 0.00464 +- 0.00095 |
| M-narrow | exponential-euler-data | 16 | 8 of 8 | 0.48861 | 0.49986 +- 0.00125 | 0.10596 +- 0.00111 | 0.00536 +- 0.00130 |
| M-narrow | exponential-euler-data | 64 | 8 of 8 | 0.48861 | 0.49060 +- 0.00101 | 0.02463 +- 0.00107 | 0.00416 +- 0.00098 |
| M-narrow | heun | 16 | 8 of 8 | 0.48861 | 0.59428 +- 0.00103 | 0.30714 +- 0.00130 | 0.00549 +- 0.00155 |
| M-narrow | heun | 64 | 8 of 8 | 0.48861 | 0.49191 +- 0.00086 | 0.00774 +- 0.00110 | 0.00371 +- 0.00074 |
| M-narrow | exponential-midpoint-data | 16 | 8 of 8 | 0.48861 | 0.49817 +- 0.00123 | 0.07281 +- 0.00105 | 0.00415 +- 0.00116 |
| M-narrow | exponential-midpoint-data | 64 | 8 of 8 | 0.48861 | 0.48833 +- 0.00105 | 0.00697 +- 0.00100 | 0.00476 +- 0.00103 |
