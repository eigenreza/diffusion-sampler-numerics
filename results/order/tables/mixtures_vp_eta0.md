# Mixtures, worst case, vp, eta = 0

Each row gives the observed order of the worst trusted weak error over the targets of the family and the eight test functions.

| family | grid | method | p | order | smallest slope | largest slope | verdict | attained at | trusted share at the last budget |
|---|---|---|---|---|---|---|---|---|---|
| dial | U0 | euler-maruyama | 1 | 1.00 | 0.99 | 1.00 | keeps | M(0.3), cos5 | 0.96 |
| dial | U0 | exponential-euler-data | 1 | 0.98 | 0.96 | 0.99 | keeps | M(1), x2 | 0.96 |
| dial | U0 | exponential-euler-noise | 1 | 0.98 | 0.96 | 0.99 | keeps | M(1), x2 | 0.96 |
| dial | U0 | exponential-midpoint-data | 2 | 1.20 | 0.99 | 1.50 | reduced | M(0.1), sin5 | 0.96 |
| dial | U0 | exponential-midpoint-noise | 2 | 1.21 | 1.05 | 1.30 | reduced | M(0.1), sin5 | 0.96 |
| dial | U0 | heun | 2 | 1.83 | 1.39 | 1.98 | reduced | M(0.001), sin5 | 0.96 |
| dial | U0 | srk2-additive | 2 | 1.34 | 1.11 | 1.63 | reduced | M(0.001), sin5 | 0.95 |
| M-narrow | U0 | euler-maruyama | 1 | 1.18 | 1.01 | 1.89 | keeps | M-narrow, sin5 | 0.00 |
| M-narrow | U0 | exponential-euler-data | 1 | 0.99 | 0.98 | 1.04 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | U0 | exponential-euler-noise | 1 | 0.99 | 0.98 | 1.04 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | U0 | exponential-midpoint-data | 2 | 1.75 | 1.57 | 2.05 | reduced | M-narrow, x2 | 0.00 |
| M-narrow | U0 | exponential-midpoint-noise | 2 | 2.06 | 1.66 | 2.57 | reduced | M-narrow, sin2 | 0.00 |
| M-narrow | U0 | heun | 2 | 1.82 | 1.36 | 2.16 | reduced | M-narrow, sin5 | 0.00 |
| M-narrow | U0 | srk2-additive | 2 | 1.66 | 8.31 | 8.31 | keeps | M-narrow, sin5 | 0.00 |
| dial | G2 | euler-maruyama | 1 | 1.00 | 0.99 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G2 | exponential-euler-data | 1 | 0.99 | 0.97 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G2 | exponential-euler-noise | 1 | 0.99 | 0.97 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G2 | exponential-midpoint-data | 2 | 1.98 | 1.95 | 2.00 | keeps | M(1), x2 | 0.96 |
| dial | G2 | exponential-midpoint-noise | 2 | 2.01 | 2.00 | 2.04 | keeps | M(1), x2 | 0.96 |
| dial | G2 | heun | 2 | 1.94 | 1.83 | 1.99 | keeps | M(0.1), cos5 | 0.88 |
| dial | G2 | srk2-additive | 2 | 2.00 | 1.99 | 2.00 | keeps | M(1), x2 | 0.96 |
| M-narrow | G2 | euler-maruyama | 1 | 1.00 | 0.99 | 2.00 | keeps | M-narrow, cos2 | 0.00 |
| M-narrow | G2 | exponential-euler-data | 1 | 0.99 | 0.97 | 1.00 | keeps | M-narrow, x2 | 0.25 |
| M-narrow | G2 | exponential-euler-noise | 1 | 0.99 | 0.97 | 1.00 | keeps | M-narrow, x2 | 0.25 |
| M-narrow | G2 | exponential-midpoint-data | 2 | 1.79 | 1.74 | 1.84 | reduced | M-narrow, x2 | 0.00 |
| M-narrow | G2 | exponential-midpoint-noise | 2 | 2.12 | 2.11 | 2.13 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | G2 | heun | 2 | 1.96 | 1.73 | 2.20 | reduced | M-narrow, cos2 | 0.00 |
| M-narrow | G2 | srk2-additive | 2 | n/a | n/a | n/a | too few trusted points | n/a | 0.00 |
| dial | G4 | euler-maruyama | 1 | 0.98 | 0.96 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G4 | exponential-euler-data | 1 | 0.98 | 0.95 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G4 | exponential-euler-noise | 1 | 0.98 | 0.95 | 1.00 | keeps | M(1), x2 | 0.96 |
| dial | G4 | exponential-midpoint-data | 2 | 1.97 | 1.91 | 2.00 | keeps | M(1), x2 | 0.96 |
| dial | G4 | exponential-midpoint-noise | 2 | 2.03 | 2.00 | 2.08 | keeps | M(1), x2 | 0.96 |
| dial | G4 | heun | 2 | 1.91 | 1.85 | 1.98 | keeps | M(0.1), cos5 | 0.95 |
| dial | G4 | srk2-additive | 2 | 2.00 | 1.99 | 2.00 | keeps | M(1), x2 | 0.96 |
| M-narrow | G4 | euler-maruyama | 1 | 1.00 | 0.98 | 2.00 | keeps | M-narrow, cos2 | 0.00 |
| M-narrow | G4 | exponential-euler-data | 1 | 0.99 | 0.97 | 2.00 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | G4 | exponential-euler-noise | 1 | 0.99 | 0.97 | 2.00 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | G4 | exponential-midpoint-data | 2 | 1.77 | 1.64 | 1.88 | reduced | M-narrow, x2 | 0.00 |
| M-narrow | G4 | exponential-midpoint-noise | 2 | 2.35 | 2.24 | 2.46 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | G4 | heun | 2 | n/a | n/a | n/a | too few trusted points | n/a | 0.00 |
| M-narrow | G4 | srk2-additive | 2 | n/a | n/a | n/a | too few trusted points | n/a | 0.00 |
| dial | Us | euler-maruyama | 1 | 1.00 | 0.99 | 1.00 | keeps | M(0.3), cos5 | 0.97 |
| dial | Us | exponential-euler-data | 1 | 0.99 | 0.97 | 1.00 | keeps | M(1), x2 | 0.97 |
| dial | Us | exponential-euler-noise | 1 | 0.99 | 0.97 | 1.00 | keeps | M(1), x2 | 0.97 |
| dial | Us | exponential-midpoint-data | 2 | 1.77 | 1.64 | 1.89 | reduced | M(0.1), sin5 | 0.97 |
| dial | Us | exponential-midpoint-noise | 2 | 1.87 | 1.70 | 1.94 | reduced | M(0.1), sin5 | 0.95 |
| dial | Us | heun | 2 | 2.67 | 1.71 | 3.23 | reduced | M(0), sin5 | 0.95 |
| dial | Us | lawson-euler-data | 1 | 0.32 | 0.10 | 0.65 | reduced | M(0.1), cos5 | 1.00 |
| dial | Us | lawson-euler-noise | 1 | 0.89 | 0.69 | 0.98 | reduced | M(1), x2 | 0.97 |
| dial | Us | lawson-platen2-data | 2 | 0.71 | 0.26 | 1.35 | reduced | M(0.1), cos5 | 0.97 |
| dial | Us | lawson-platen2-noise | 2 | 2.14 | 2.03 | 2.44 | keeps | M(1), x2 | 0.97 |
| dial | Us | srk2-additive | 2 | 2.98 | 1.08 | 4.76 | reduced | M(0), sin5 | 0.95 |
| M-narrow | Us | euler-maruyama | 1 | 1.24 | 1.04 | 1.89 | keeps | M-narrow, sin5 | 0.00 |
| M-narrow | Us | exponential-euler-data | 1 | 1.00 | 0.98 | 1.04 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | Us | exponential-euler-noise | 1 | 1.00 | 0.98 | 1.04 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | Us | exponential-midpoint-data | 2 | 1.91 | 1.81 | 2.10 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | Us | exponential-midpoint-noise | 2 | 2.37 | 1.94 | 3.31 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | Us | heun | 2 | 2.43 | 0.44 | 3.01 | reduced | M-narrow, cos5 | 0.00 |
| M-narrow | Us | lawson-euler-data | 1 | 0.38 | 0.13 | 0.85 | reduced | M-narrow, cos5 | 0.75 |
| M-narrow | Us | lawson-euler-noise | 1 | 0.95 | 0.91 | 0.98 | keeps | M-narrow, x2 | 0.50 |
| M-narrow | Us | lawson-platen2-data | 2 | 0.79 | 0.20 | 2.38 | reduced | M-narrow, x2 | 1.00 |
| M-narrow | Us | lawson-platen2-noise | 2 | 2.16 | 2.69 | 6.10 | keeps | M-narrow, sin5 | 0.00 |
| M-narrow | Us | srk2-additive | 2 | 3.52 | -0.24 | 6.53 | reduced | M-narrow, sin5 | 0.00 |
| dial | L | euler-maruyama | 1 | 1.01 | 1.00 | 1.03 | keeps | M(1), x2 | 0.97 |
| dial | L | exponential-euler-data | 1 | 0.98 | 0.95 | 1.00 | keeps | M(1), x2 | 0.97 |
| dial | L | exponential-euler-noise | 1 | 0.98 | 0.95 | 1.00 | keeps | M(1), x2 | 0.97 |
| dial | L | exponential-midpoint-data | 2 | 1.97 | 1.91 | 2.00 | keeps | M(1), x2 | 0.97 |
| dial | L | exponential-midpoint-noise | 2 | 2.03 | 2.01 | 2.09 | keeps | M(1), x2 | 0.95 |
| dial | L | heun | 2 | 1.98 | 1.95 | 2.00 | keeps | M(0.1), cos5 | 0.97 |
| dial | L | lawson-euler-data | 1 | 0.80 | 0.52 | 0.96 | reduced | M(1), x2 | 0.97 |
| dial | L | lawson-euler-noise | 1 | 0.86 | 0.59 | 0.98 | reduced | M(1), x2 | 0.97 |
| dial | L | lawson-platen2-data | 2 | 1.86 | 1.58 | 1.98 | reduced | M(1), x2 | 0.97 |
| dial | L | lawson-platen2-noise | 2 | 2.17 | 2.02 | 2.63 | keeps | M(1), x2 | 0.97 |
| dial | L | srk2-additive | 2 | 2.07 | 2.01 | 2.21 | keeps | M(0.3), cos5 | 0.97 |
| M-narrow | L | euler-maruyama | 1 | 0.99 | 0.94 | 1.00 | keeps | M-narrow, cos2 | 0.25 |
| M-narrow | L | exponential-euler-data | 1 | 1.00 | 0.99 | 2.00 | keeps | M-narrow, x2 | 0.50 |
| M-narrow | L | exponential-euler-noise | 1 | 1.00 | 0.99 | 2.00 | keeps | M-narrow, x2 | 0.50 |
| M-narrow | L | exponential-midpoint-data | 2 | 1.76 | 1.60 | 1.90 | reduced | M-narrow, x2 | 0.00 |
| M-narrow | L | exponential-midpoint-noise | 2 | 2.43 | 2.10 | 3.10 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | L | heun | 2 | 2.33 | 1.95 | 3.18 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | L | lawson-euler-data | 1 | 0.88 | 0.73 | 0.97 | reduced | M-narrow, x2 | 0.62 |
| M-narrow | L | lawson-euler-noise | 1 | 0.91 | 0.78 | 0.98 | reduced | M-narrow, x2 | 0.75 |
| M-narrow | L | lawson-platen2-data | 2 | 1.67 | 0.94 | 1.92 | reduced | M-narrow, x2 | 0.00 |
| M-narrow | L | lawson-platen2-noise | 2 | 2.89 | 2.09 | 5.07 | keeps | M-narrow, x2 | 0.00 |
| M-narrow | L | srk2-additive | 2 | n/a | n/a | n/a | too few trusted points | n/a | 0.00 |
