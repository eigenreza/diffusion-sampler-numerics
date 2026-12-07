# Optimality conditions at the numerical optimum

Spread of starts: largest relative difference between the values that the quasi-Newton method reaches from the three starts. Gradient spread: largest difference of the step derivatives, times the mean step, over the objective. Variation: standard deviation of the local contributions over their mean.

| process | method | eta | objective | target | N | spread of starts | projected gradient met its test | gradient spread | variation at the optimum | variation on the closed-form grid | steps at the lower bound |
|---|---|---|---|---|---|---|---|---|---|---|---|
| vp | exp-euler-data | 0 | kl | G(0.3) | 8 | 5.2e-14 | L, Us, law | 2.2e-07 | 0.0847 | 0.0847 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.3) | 16 | 1.3e-13 | L, Us, law | 5.5e-08 | 0.0424 | 0.0424 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.3) | 32 | 2.6e-13 | L, Us, law | 1.1e-08 | 0.0212 | 0.0212 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.3) | 64 | 2.5e-13 | Us, law | 5.8e-09 | 0.0106 | 0.0106 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.03) | 8 | 7.5e-13 | L, Us, law | 3.3e-07 | 0.0547 | 0.0547 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.03) | 16 | 1.7e-12 | L, Us, law | 9.1e-07 | 0.0275 | 0.0275 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.03) | 32 | 8.7e-13 | law | 1.3e-07 | 0.0137 | 0.0137 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.03) | 64 | 1.1e-12 | law | 9.1e-08 | 0.00687 | 0.00687 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.3) | 8 | 9.8e-14 | L, Us, law | 5.1e-07 | 0.0847 | 0.0847 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.3) | 16 | 1.1e-13 | L, Us, law | 5.2e-08 | 0.0424 | 0.0424 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.3) | 32 | 2.0e-13 | L, Us, law | 9.3e-08 | 0.0212 | 0.0212 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.3) | 64 | 2.2e-13 | L, Us, law | 4.9e-08 | 0.0106 | 0.0106 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.03) | 8 | 8.6e-13 | L, Us, law | 9.9e-07 | 0.0547 | 0.0547 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.03) | 16 | 1.6e-12 | L, Us, law | 5.2e-07 | 0.0275 | 0.0275 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.03) | 32 | 1.0e-12 | law | 1.8e-07 | 0.0137 | 0.0137 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.03) | 64 | 9.6e-13 | law | 2.4e-08 | 0.00687 | 0.00687 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.3) | 8 | 1.9e-14 | L, Us, law | 9.9e-08 | 0.143 | 0.0535 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.3) | 16 | 6.4e-15 | L, Us, law | 1.5e-07 | 0.0837 | 0.0379 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.3) | 32 | 4.9e-14 | L, Us, law | 4.9e-09 | 0.0462 | 0.0236 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.3) | 64 | 1.3e-13 | law | 1.2e-08 | 0.024 | 0.0134 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.03) | 8 | 1.7e-14 | L, Us, law | 2.6e-08 | 0.0549 | 0.0278 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.03) | 16 | 3.5e-14 | L, Us, law | 2.2e-07 | 0.0272 | 0.014 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.03) | 32 | 6.5e-02 | law | 8.9e-08 | 0.0135 | 0.00701 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.03) | 64 | 1.5e-13 | law | 2.7e-08 | 0.0067 | 0.00351 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.3) | 8 | 1.7e-14 | L, Us, law | 1.7e-07 | 0.143 | 0.0535 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.3) | 16 | 2.1e-14 | L, Us, law | 3.0e-08 | 0.0837 | 0.0379 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.3) | 32 | 2.8e-14 | L, Us, law | 2.7e-08 | 0.0462 | 0.0236 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.3) | 64 | 9.9e-14 | law | 9.5e-09 | 0.024 | 0.0134 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.03) | 8 | 6.1e-15 | L, Us, law | 3.2e-08 | 0.0549 | 0.0278 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.03) | 16 | 4.9e-14 | L, Us, law | 1.0e-07 | 0.0272 | 0.014 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.03) | 32 | 6.0e-14 | law | 2.9e-07 | 0.0135 | 0.00701 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.03) | 64 | 8.5e-14 | law | 4.7e-08 | 0.0067 | 0.00351 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.3) | 8 | 3.3e-15 | L, Us, law | 3.9e-08 | 0.369 | 0.218 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.3) | 16 | 5.3e-15 | L, Us, law | 3.1e-08 | 0.295 | 0.148 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.3) | 32 | 9.4e-15 | Us, law | 4.3e-08 | 0.184 | 0.0915 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.3) | 64 | 7.4e-14 | law | 5.3e-09 | 0.0818 | 0.0523 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.03) | 8 | 2.9e-15 | L, Us, law | 2.9e-08 | 0.053 | 0.0406 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.03) | 16 | 0.0e+00 | law | 2.5e-08 | 0.0246 | 0.0215 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.03) | 32 | 1.4e-14 | law | 5.4e-08 | 0.0118 | 0.011 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.03) | 64 | 1.4e-14 | law | 1.2e-07 | 0.00578 | 0.00559 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.3) | 8 | 9.1e-16 | L, Us, law | 1.1e-08 | 0.369 | 0.218 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.3) | 16 | 1.7e-15 | L, Us, law | 6.2e-08 | 0.295 | 0.148 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.3) | 32 | 2.4e-14 | law | 2.6e-08 | 0.184 | 0.0915 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.3) | 64 | 1.9e-13 | law | 5.0e-09 | 0.0818 | 0.0523 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.03) | 8 | 3.9e-15 | L, Us, law | 6.1e-08 | 0.053 | 0.0406 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.03) | 16 | 5.9e-15 | law | 6.1e-08 | 0.0246 | 0.0215 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.03) | 32 | 1.8e-14 | law | 1.8e-08 | 0.0118 | 0.011 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.03) | 64 | 2.2e-13 | law | 1.1e-07 | 0.00578 | 0.00559 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.3) | 8 | 8.3e-14 | L, Us, law | 2.1e-07 | 0.114 | 0.617 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.3) | 16 | 2.5e-13 | L, Us, law | 7.5e-08 | 0.0438 | 0.962 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.3) | 32 | 4.6e-13 | L, Us, law | 3.3e-07 | 0.0188 | 1.3 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.3) | 64 | 7.7e-13 | L, Us, law | 2.7e-07 | 0.00825 | 1.66 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.03) | 8 | 7.7e-13 | L, Us, law | 3.5e-12 | 0.095 | 0.931 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.03) | 16 | 4.0e-12 | L, Us, law | 1.4e-07 | 0.0413 | 1.36 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.03) | 32 | 3.2e-12 | L, Us, law | 1.8e-07 | 0.0204 | 1.86 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.03) | 64 | 7.4e-12 | L, Us, law | 8.3e-08 | 0.0106 | 2.45 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.3) | 8 | 6.0e-14 | L, Us, law | 1.4e-09 | 0.114 | 0.617 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.3) | 16 | 2.8e-13 | L, Us, law | 1.2e-07 | 0.0438 | 0.962 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.3) | 32 | 6.6e-14 | L, Us, law | 2.5e-08 | 0.0188 | 1.3 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.3) | 64 | 6.0e-13 | L, Us, law | 3.6e-07 | 0.00825 | 1.66 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.03) | 8 | 1.4e-12 | L, Us, law | 3.0e-11 | 0.095 | 0.931 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.03) | 16 | 1.5e-12 | L, Us, law | 1.2e-07 | 0.0413 | 1.36 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.03) | 32 | 3.5e-12 | L, Us, law | 2.6e-07 | 0.0204 | 1.86 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.03) | 64 | 1.8e-12 | L, Us, law | 3.5e-08 | 0.0106 | 2.45 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.3) | 8 | 4.0e-15 | L, Us, law | 2.1e-07 | 0.264 | 0.615 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.3) | 16 | 7.2e-15 | L, Us, law | 3.3e-07 | 0.204 | 0.88 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.3) | 32 | 4.9e-14 | L, Us, law | 1.3e-07 | 0.102 | 1.21 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.3) | 64 | 1.5e-13 | L, Us, law | 4.7e-08 | 0.0363 | 1.65 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.03) | 8 | 7.5e-15 | L, Us, law | 1.2e-09 | 0.103 | 0.817 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.03) | 16 | 1.6e-14 | L, Us, law | 1.2e-07 | 0.0465 | 1.22 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.03) | 32 | 5.9e-14 | Us, law | 5.9e-08 | 0.0252 | 1.72 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.03) | 64 | 1.6e-13 | law | 2.7e-09 | 0.0154 | 2.36 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.3) | 8 | 3.3e-15 | L, Us, law | 3.6e-08 | 0.264 | 0.615 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.3) | 16 | 1.8e-14 | L, Us, law | 2.8e-07 | 0.204 | 0.88 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.3) | 32 | 4.0e-14 | L, Us, law | 3.5e-08 | 0.102 | 1.21 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.3) | 64 | 1.5e-13 | L, Us, law | 7.4e-09 | 0.0363 | 1.65 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.03) | 8 | 3.3e-15 | L, Us, law | 5.4e-08 | 0.103 | 0.817 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.03) | 16 | 1.1e-14 | L, Us, law | 6.4e-07 | 0.0465 | 1.22 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.03) | 32 | 1.2e-13 | Us, law | 3.2e-07 | 0.0252 | 1.72 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.03) | 64 | 3.1e-13 | law | 9.5e-07 | 0.0154 | 2.36 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.2) | 8 | 1.1e-13 | L, Us, law | 5.0e-08 | 0.0828 | 0.0828 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.2) | 16 | 1.2e-13 | L, Us, law | 1.3e-08 | 0.0415 | 0.0415 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.2) | 32 | 2.6e-13 | L, Us, law | 6.7e-08 | 0.0208 | 0.0208 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.2) | 64 | 7.6e-14 | law | 2.8e-08 | 0.0104 | 0.0104 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.05) | 8 | 4.9e-13 | L, Us, law | 1.9e-06 | 0.0669 | 0.0669 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.05) | 16 | 5.9e-13 | L, Us, law | 7.7e-07 | 0.0335 | 0.0335 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.05) | 32 | 5.6e-13 | L, Us, law | 4.5e-08 | 0.0168 | 0.0168 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.05) | 64 | 1.0e-12 | law | 7.2e-08 | 0.00839 | 0.00839 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.02) | 8 | 2.7e-12 | L, Us, law | 6.3e-07 | 0.0425 | 0.0425 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.02) | 16 | 1.3e-12 | L, Us, law | 6.5e-07 | 0.0213 | 0.0213 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.02) | 32 | 1.8e-12 | law | 1.3e-07 | 0.0107 | 0.0107 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.02) | 64 | 2.2e-12 | law | 5.9e-08 | 0.00534 | 0.00534 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.005) | 8 | 1.9e-11 | L, Us, law | 4.4e-06 | 0.00709 | 0.00709 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.005) | 16 | 1.7e-11 | law | 5.7e-08 | 0.00356 | 0.00356 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.005) | 32 | 2.0e-11 | law | 2.6e-08 | 0.00178 | 0.00178 | 0 |
| vp | exp-euler-data | 0 | kl | G(0.005) | 64 | 9.8e-12 | law | 1.5e-06 | 0.000893 | 0.000893 | 0 |
| vp | exp-euler-data | 0 | kl | spectrum | 8 | 1.9e-14 | L, Us, law | 6.3e-08 | 0.059 | 0.0635 | 0 |
| vp | exp-euler-data | 0 | kl | spectrum | 16 | 5.9e-14 | L, Us, law | 4.1e-08 | 0.0296 | 0.0335 | 0 |
| vp | exp-euler-data | 0 | kl | spectrum | 32 | 1.8e-14 | L, Us, law | 5.9e-09 | 0.0147 | 0.0171 | 0 |
| vp | exp-euler-data | 0 | kl | spectrum | 64 | 7.6e-14 | L, Us, law | 2.9e-08 | 0.00735 | 0.00865 | 0 |
| vp | exp-euler-data | 0 | kl | two-scale | 8 | 4.0e-14 | L, Us, law | 1.5e-08 | 0.0886 | 0.0806 | 0 |
| vp | exp-euler-data | 0 | kl | two-scale | 16 | 7.3e-14 | L, Us, law | 5.5e-08 | 0.0457 | 0.0409 | 0 |
| vp | exp-euler-data | 0 | kl | two-scale | 32 | 4.4e-14 | L, Us, law | 6.1e-09 | 0.0221 | 0.0207 | 0 |
| vp | exp-euler-data | 0 | kl | two-scale | 64 | 1.2e-13 | L, Us, law | 8.0e-09 | 0.0107 | 0.0105 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.2) | 8 | 2.0e-13 | L, Us, law | 3.1e-07 | 0.0828 | 0.0828 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.2) | 16 | 1.2e-13 | L, Us, law | 4.6e-08 | 0.0415 | 0.0415 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.2) | 32 | 3.2e-13 | L, Us, law | 6.5e-08 | 0.0208 | 0.0208 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.2) | 64 | 6.9e-14 | Us, law | 1.1e-09 | 0.0104 | 0.0104 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.05) | 8 | 3.8e-13 | L, Us, law | 8.0e-07 | 0.0669 | 0.0669 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.05) | 16 | 5.1e-13 | L, Us, law | 3.9e-07 | 0.0335 | 0.0335 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.05) | 32 | 6.8e-13 | L, Us, law | 1.5e-07 | 0.0168 | 0.0168 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.05) | 64 | 9.1e-13 | law | 1.6e-07 | 0.00839 | 0.00839 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.02) | 8 | 2.6e-12 | L, Us, law | 8.7e-08 | 0.0425 | 0.0425 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.02) | 16 | 9.2e-13 | L, Us, law | 4.8e-07 | 0.0213 | 0.0213 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.02) | 32 | 9.0e-13 | law | 2.5e-08 | 0.0107 | 0.0107 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.02) | 64 | 2.2e-12 | law | 3.5e-08 | 0.00534 | 0.00534 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.005) | 8 | 2.0e-11 | L, Us, law | 1.3e-07 | 0.00709 | 0.00709 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.005) | 16 | 1.6e-11 | law | 1.8e-06 | 0.00356 | 0.00356 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.005) | 32 | 1.5e-11 | law | 3.4e-07 | 0.00178 | 0.00178 | 0 |
| vp | exp-euler-data | 0 | w2 | G(0.005) | 64 | 3.1e-11 | law | 1.7e-06 | 0.000892 | 0.000893 | 0 |
| vp | exp-euler-data | 0 | w2 | spectrum | 8 | 1.9e-14 | L, Us, law | 4.4e-08 | 0.0881 | 0.0717 | 0 |
| vp | exp-euler-data | 0 | w2 | spectrum | 16 | 2.0e-14 | L, Us, law | 1.1e-07 | 0.0442 | 0.0361 | 0 |
| vp | exp-euler-data | 0 | w2 | spectrum | 32 | 2.1e-14 | L, Us, law | 4.6e-08 | 0.0225 | 0.0179 | 0 |
| vp | exp-euler-data | 0 | w2 | spectrum | 64 | 3.1e-14 | L, Us, law | 9.2e-10 | 0.0114 | 0.00885 | 0 |
| vp | exp-euler-data | 0 | w2 | two-scale | 8 | 2.7e-14 | L, Us, law | 1.7e-07 | 0.0885 | 0.0752 | 0 |
| vp | exp-euler-data | 0 | w2 | two-scale | 16 | 2.5e-14 | L, Us, law | 8.7e-08 | 0.0489 | 0.0396 | 0 |
| vp | exp-euler-data | 0 | w2 | two-scale | 32 | 9.3e-14 | L, Us, law | 4.8e-08 | 0.029 | 0.0209 | 0 |
| vp | exp-euler-data | 0 | w2 | two-scale | 64 | 1.5e-13 | L, Us, law | 1.4e-08 | 0.0131 | 0.0102 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.2) | 8 | 2.3e-14 | L, Us, law | 1.4e-08 | 0.133 | 0.0454 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.2) | 16 | 1.6e-14 | L, Us, law | 1.5e-09 | 0.0747 | 0.0301 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.2) | 32 | 2.1e-14 | L, Us, law | 5.9e-08 | 0.0393 | 0.0178 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.2) | 64 | 5.9e-14 | law | 1.1e-08 | 0.0199 | 0.00973 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.05) | 8 | 1.3e-14 | L, Us, law | 1.2e-07 | 0.0778 | 0.0295 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.05) | 16 | 1.6e-13 | L, Us, law | 7.3e-08 | 0.0388 | 0.0149 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.05) | 32 | 2.7e-14 | law | 8.6e-09 | 0.0192 | 0.00751 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.05) | 64 | 8.1e-14 | law | 7.4e-08 | 0.00956 | 0.00376 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.02) | 8 | 9.1e-14 | L, Us, law | 9.7e-07 | 0.0385 | 0.0241 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.02) | 16 | 1.0e-13 | L, Us, law | 1.3e-08 | 0.019 | 0.0122 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.02) | 32 | 9.9e-14 | law | 2.7e-08 | 0.00942 | 0.0061 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.02) | 64 | 4.7e-13 | law | 4.7e-08 | 0.00469 | 0.00306 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.005) | 8 | 2.2e-14 | L, Us, law | 1.4e-06 | 0.00538 | 0.00482 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.005) | 16 | 1.4e-01 | law | 3.0e-07 | 0.00265 | 0.00243 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.005) | 32 | 4.5e-13 | law | 3.4e-08 | 0.00131 | 0.00122 | 0 |
| vp | exp-euler-data | 0.5 | kl | G(0.005) | 64 | 7.7e-13 | law | 1.9e-07 | 0.000649 | 0.000612 | 0 |
| vp | exp-euler-data | 0.5 | kl | spectrum | 8 | 1.2e-14 | L, Us, law | 8.4e-08 | 0.0734 | 0.0271 | 0 |
| vp | exp-euler-data | 0.5 | kl | spectrum | 16 | 9.0e-15 | L, Us, law | 3.8e-08 | 0.0394 | 0.0163 | 0 |
| vp | exp-euler-data | 0.5 | kl | spectrum | 32 | 8.8e-16 | L, Us, law | 1.2e-08 | 0.0198 | 0.00891 | 0 |
| vp | exp-euler-data | 0.5 | kl | spectrum | 64 | 6.9e-15 | L, Us, law | 1.9e-09 | 0.00984 | 0.00464 | 0 |
| vp | exp-euler-data | 0.5 | kl | two-scale | 8 | 6.1e-03 | L, Us, law | 4.8e-08 | 0.263 | 0.0468 | 0 |
| vp | exp-euler-data | 0.5 | kl | two-scale | 16 | 1.2e-14 | L, Us, law | 6.5e-08 | 0.065 | 0.0265 | 0 |
| vp | exp-euler-data | 0.5 | kl | two-scale | 32 | 2.1e-14 | L, Us, law | 1.3e-08 | 0.031 | 0.013 | 0 |
| vp | exp-euler-data | 0.5 | kl | two-scale | 64 | 3.9e-14 | L, Us, law | 1.5e-08 | 0.0148 | 0.00636 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.2) | 8 | 1.3e-14 | L, Us, law | 1.9e-07 | 0.133 | 0.0454 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.2) | 16 | 3.9e-14 | L, Us, law | 2.5e-09 | 0.0747 | 0.0301 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.2) | 32 | 4.9e-15 | L, Us, law | 4.7e-09 | 0.0393 | 0.0178 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.2) | 64 | 9.6e-14 | law | 1.7e-08 | 0.0199 | 0.00973 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.05) | 8 | 1.7e-14 | L, Us, law | 2.9e-08 | 0.0778 | 0.0295 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.05) | 16 | 3.3e-13 | L, Us, law | 2.7e-07 | 0.0388 | 0.0149 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.05) | 32 | 3.2e-14 | law | 1.0e-08 | 0.0192 | 0.00751 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.05) | 64 | 1.6e-13 | law | 7.3e-08 | 0.00956 | 0.00376 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.02) | 8 | 1.1e-13 | L, Us, law | 5.4e-07 | 0.0385 | 0.0241 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.02) | 16 | 2.3e-14 | L, Us, law | 1.3e-07 | 0.019 | 0.0122 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.02) | 32 | 3.3e-14 | law | 1.0e-07 | 0.00942 | 0.0061 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.02) | 64 | 6.1e-13 | law | 5.2e-08 | 0.00469 | 0.00306 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.005) | 8 | 6.6e-14 | L, Us, law | 1.2e-07 | 0.00538 | 0.00482 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.005) | 16 | 1.4e-01 | law | 6.7e-09 | 0.00265 | 0.00243 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.005) | 32 | 1.7e-12 | law | 9.7e-09 | 0.00131 | 0.00122 | 0 |
| vp | exp-euler-data | 0.5 | w2 | G(0.005) | 64 | 7.7e-13 | law | 1.9e-07 | 0.000649 | 0.000612 | 0 |
| vp | exp-euler-data | 0.5 | w2 | spectrum | 8 | 1.4e-14 | L, Us, law | 6.4e-08 | 0.146 | 0.0538 | 0 |
| vp | exp-euler-data | 0.5 | w2 | spectrum | 16 | 1.3e-14 | L, Us, law | 8.3e-08 | 0.0809 | 0.0359 | 0 |
| vp | exp-euler-data | 0.5 | w2 | spectrum | 32 | 1.6e-14 | L, Us, law | 1.7e-08 | 0.043 | 0.0213 | 0 |
| vp | exp-euler-data | 0.5 | w2 | spectrum | 64 | 4.4e-14 | law | 3.6e-08 | 0.0218 | 0.0117 | 0 |
| vp | exp-euler-data | 0.5 | w2 | two-scale | 8 | 3.0e-14 | L, Us, law | 1.1e-07 | 0.155 | 0.0786 | 0 |
| vp | exp-euler-data | 0.5 | w2 | two-scale | 16 | 2.1e-14 | L, Us, law | 8.8e-09 | 0.105 | 0.0596 | 0 |
| vp | exp-euler-data | 0.5 | w2 | two-scale | 32 | 2.5e-14 | L, Us, law | 2.1e-08 | 0.068 | 0.0334 | 0 |
| vp | exp-euler-data | 0.5 | w2 | two-scale | 64 | 2.8e-13 | law | 4.0e-08 | 0.0293 | 0.0166 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.2) | 8 | 4.1e-15 | L, Us, law | 6.7e-08 | 0.35 | 0.193 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.2) | 16 | 8.2e-15 | L, Us, law | 1.2e-07 | 0.253 | 0.125 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.2) | 32 | 2.0e-14 | law | 1.2e-08 | 0.129 | 0.0741 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.2) | 64 | 6.5e-14 | law | 5.6e-09 | 0.0546 | 0.0408 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.05) | 8 | 7.3e-15 | L, Us, law | 1.5e-07 | 0.123 | 0.078 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.05) | 16 | 4.5e-15 | law | 7.6e-08 | 0.0551 | 0.0429 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.05) | 32 | 2.6e-14 | law | 2.7e-08 | 0.0255 | 0.0225 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.05) | 64 | 5.8e-14 | law | 1.2e-07 | 0.0123 | 0.0115 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.02) | 8 | 3.6e-15 | L, Us, law | 1.5e-07 | 0.0236 | 0.0201 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.02) | 16 | 2.1e-14 | law | 1.5e-07 | 0.0113 | 0.0104 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.02) | 32 | 1.4e-14 | law | 1.7e-07 | 0.0055 | 0.00528 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.02) | 64 | 8.0e-14 | law | 9.0e-08 | 0.00272 | 0.00266 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.005) | 8 | 3.2e-14 | L, law | 2.3e-08 | 0.000381 | 0.000373 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.005) | 16 | 8.5e-14 | law | 3.8e-08 | 0.00019 | 0.000188 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.005) | 32 | 2.5e-13 | law | 3.6e-07 | 9.49e-05 | 9.45e-05 | 0 |
| vp | exp-euler-data | 1 | kl | G(0.005) | 64 | 6.3e-13 | law | 1.0e-09 | 4.74e-05 | 4.73e-05 | 0 |
| vp | exp-euler-data | 1 | kl | spectrum | 8 | 1.2e-15 | L, Us, law | 5.8e-09 | 0.147 | 0.142 | 0 |
| vp | exp-euler-data | 1 | kl | spectrum | 16 | 4.9e-16 | L, Us, law | 4.1e-08 | 0.0761 | 0.076 | 0 |
| vp | exp-euler-data | 1 | kl | spectrum | 32 | 6.2e-15 | L, Us, law | 2.1e-08 | 0.0339 | 0.0398 | 0 |
| vp | exp-euler-data | 1 | kl | spectrum | 64 | 3.5e-15 | law | 5.1e-09 | 0.0157 | 0.0204 | 0 |
| vp | exp-euler-data | 1 | kl | two-scale | 8 | 3.4e-15 | L, Us, law | 1.8e-09 | 0.681 | 0.152 | 0 |
| vp | exp-euler-data | 1 | kl | two-scale | 16 | 2.4e-03 | L, Us, law | 9.9e-09 | 0.356 | 0.102 | 0 |
| vp | exp-euler-data | 1 | kl | two-scale | 32 | 1.1e-14 | L, Us, law | 3.9e-08 | 0.0877 | 0.0586 | 0 |
| vp | exp-euler-data | 1 | kl | two-scale | 64 | 9.3e-15 | law | 4.1e-08 | 0.0377 | 0.0313 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.2) | 8 | 1.6e-15 | L, Us, law | 1.3e-08 | 0.35 | 0.193 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.2) | 16 | 1.9e-14 | L, Us, law | 1.0e-07 | 0.253 | 0.125 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.2) | 32 | 2.8e-14 | law | 3.2e-08 | 0.129 | 0.0741 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.2) | 64 | 3.3e-14 | law | 1.0e-07 | 0.0546 | 0.0408 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.05) | 8 | 7.2e-15 | L, Us, law | 2.3e-08 | 0.123 | 0.078 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.05) | 16 | 1.4e-14 | law | 5.0e-08 | 0.0551 | 0.0429 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.05) | 32 | 6.1e-14 | law | 6.6e-08 | 0.0255 | 0.0225 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.05) | 64 | 2.5e-14 | law | 6.3e-08 | 0.0123 | 0.0115 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.02) | 8 | 1.3e-15 | Us, law | 1.1e-07 | 0.0236 | 0.0201 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.02) | 16 | 2.5e-15 | law | 1.2e-07 | 0.0113 | 0.0104 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.02) | 32 | 1.4e-14 | law | 1.6e-07 | 0.0055 | 0.00528 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.02) | 64 | 1.3e-13 | law | 9.9e-08 | 0.00272 | 0.00266 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.005) | 8 | 3.2e-14 | L, law | 1.3e-07 | 0.000381 | 0.000373 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.005) | 16 | 6.3e-14 | law | 1.4e-07 | 0.00019 | 0.000188 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.005) | 32 | 1.9e-13 | law | 3.0e-07 | 9.49e-05 | 9.45e-05 | 0 |
| vp | exp-euler-data | 1 | w2 | G(0.005) | 64 | 7.6e-13 | law | 1.6e-07 | 4.74e-05 | 4.73e-05 | 0 |
| vp | exp-euler-data | 1 | w2 | spectrum | 8 | 9.1e-16 | L, Us, law | 5.7e-09 | 0.383 | 0.232 | 0 |
| vp | exp-euler-data | 1 | w2 | spectrum | 16 | 4.7e-15 | L, Us, law | 4.7e-08 | 0.253 | 0.149 | 0 |
| vp | exp-euler-data | 1 | w2 | spectrum | 32 | 5.1e-15 | L, Us, law | 1.5e-08 | 0.128 | 0.0878 | 0 |
| vp | exp-euler-data | 1 | w2 | spectrum | 64 | 3.4e-14 | law | 1.7e-08 | 0.0556 | 0.0484 | 0 |
| vp | exp-euler-data | 1 | w2 | two-scale | 8 | 5.0e-15 | L, Us, law | 6.5e-08 | 0.384 | 0.248 | 0 |
| vp | exp-euler-data | 1 | w2 | two-scale | 16 | 3.9e-15 | L, Us, law | 8.7e-08 | 0.34 | 0.173 | 0 |
| vp | exp-euler-data | 1 | w2 | two-scale | 32 | 2.3e-14 | L, law | 6.8e-08 | 0.282 | 0.106 | 0 |
| vp | exp-euler-data | 1 | w2 | two-scale | 64 | 5.9e-14 | law | 5.5e-08 | 0.0913 | 0.0599 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.2) | 8 | 3.3e-13 | L, Us, law | 6.2e-08 | 0.116 | 0.64 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.2) | 16 | 3.5e-13 | L, Us, law | 2.2e-07 | 0.0443 | 1 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.2) | 32 | 1.3e-13 | L, Us, law | 2.2e-07 | 0.0194 | 1.38 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.2) | 64 | 1.7e-12 | L, Us, law | 1.9e-07 | 0.00873 | 1.78 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.05) | 8 | 1.3e-12 | L, Us, law | 3.1e-06 | 0.106 | 0.833 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.05) | 16 | 6.0e-13 | L, Us, law | 5.7e-08 | 0.0432 | 1.25 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.05) | 32 | 4.1e-12 | L, Us, law | 7.5e-08 | 0.0206 | 1.72 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.05) | 64 | 1.3e-01 | L, Us, law | 3.0e-07 | 0.0102 | 2.28 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.02) | 8 | 3.7e-12 | L, Us, law | 5.9e-08 | 0.0863 | 1 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.02) | 16 | 4.9e-12 | L, Us, law | 2.5e-06 | 0.0388 | 1.44 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.02) | 32 | 2.7e-12 | L, Us, law | 1.2e-06 | 0.0199 | 1.95 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.02) | 64 | 5.3e-12 | L, Us, law | 5.1e-07 | 0.0106 | 2.58 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.005) | 8 | 2.2e-11 | L, Us, law | 5.6e-07 | 0.0389 | 1.12 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.005) | 16 | 3.7e-11 | L, Us, law | 2.5e-05 | 0.0246 | 1.58 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.005) | 32 | 9.6e-11 | L, Us, law | 5.4e-06 | 0.0156 | 2.13 | 0 |
| vp | exp-midpoint-data | 0 | kl | G(0.005) | 64 | 2.2e-10 | law | 2.5e-06 | 0.00947 | 2.8 | 0 |
| vp | exp-midpoint-data | 0 | kl | spectrum | 8 | 7.0e-14 | L, Us, law | 1.0e-10 | 0.147 | 0.889 | 0 |
| vp | exp-midpoint-data | 0 | kl | spectrum | 16 | 7.4e-14 | L, Us, law | 9.4e-08 | 0.0505 | 1.26 | 0 |
| vp | exp-midpoint-data | 0 | kl | spectrum | 32 | 1.8e-13 | L, Us, law | 2.2e-07 | 0.0213 | 1.69 | 0 |
| vp | exp-midpoint-data | 0 | kl | spectrum | 64 | 1.2e-13 | L, Us, law | 2.0e-08 | 0.00919 | 2.17 | 0 |
| vp | exp-midpoint-data | 0 | kl | two-scale | 8 | 1.1e-13 | L, Us, law | 1.5e-07 | 0.124 | 0.558 | 0 |
| vp | exp-midpoint-data | 0 | kl | two-scale | 16 | 1.9e-13 | L, Us, law | 6.2e-09 | 0.0596 | 0.892 | 0 |
| vp | exp-midpoint-data | 0 | kl | two-scale | 32 | 5.5e-13 | L, Us, law | 3.2e-08 | 0.0218 | 1.22 | 0 |
| vp | exp-midpoint-data | 0 | kl | two-scale | 64 | 6.3e-13 | L, Us, law | 3.7e-08 | 0.00912 | 1.57 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.2) | 8 | 3.3e-13 | L, Us, law | 1.0e-07 | 0.116 | 0.64 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.2) | 16 | 5.4e-13 | L, Us, law | 1.6e-07 | 0.0443 | 1 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.2) | 32 | 1.0e-13 | L, Us, law | 3.8e-08 | 0.0194 | 1.38 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.2) | 64 | 3.0e-13 | L, Us, law | 3.2e-07 | 0.00873 | 1.78 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.05) | 8 | 1.6e-12 | L, Us, law | 1.0e-06 | 0.106 | 0.833 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.05) | 16 | 1.2e-12 | L, Us, law | 4.2e-07 | 0.0432 | 1.25 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.05) | 32 | 4.4e-13 | L, Us, law | 5.4e-08 | 0.0206 | 1.72 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.05) | 64 | 3.8e-12 | L, Us, law | 4.6e-07 | 0.0102 | 2.28 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.02) | 8 | 4.3e-12 | L, Us, law | 9.2e-07 | 0.0863 | 1 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.02) | 16 | 4.4e-12 | L, Us, law | 1.9e-07 | 0.0388 | 1.44 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.02) | 32 | 4.7e-12 | L, Us, law | 2.6e-08 | 0.0199 | 1.95 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.02) | 64 | 1.6e-11 | L, Us, law | 1.6e-06 | 0.0106 | 2.58 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.005) | 8 | 1.7e-11 | L, Us, law | 3.7e-10 | 0.0389 | 1.12 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.005) | 16 | 3.3e-11 | L, Us, law | 1.1e-06 | 0.0246 | 1.58 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.005) | 32 | 1.6e-11 | L, Us, law | 1.5e-06 | 0.0156 | 2.13 | 0 |
| vp | exp-midpoint-data | 0 | w2 | G(0.005) | 64 | 2.4e-10 | law | 8.5e-07 | 0.00947 | 2.8 | 0 |
| vp | exp-midpoint-data | 0 | w2 | spectrum | 8 | 3.4e-14 | L, Us, law | 2.7e-10 | 0.118 | 0.613 | 0 |
| vp | exp-midpoint-data | 0 | w2 | spectrum | 16 | 1.0e-13 | L, Us, law | 1.5e-09 | 0.0486 | 0.936 | 0 |
| vp | exp-midpoint-data | 0 | w2 | spectrum | 32 | 2.5e-13 | L, Us, law | 1.3e-08 | 0.02 | 1.26 | 0 |
| vp | exp-midpoint-data | 0 | w2 | spectrum | 64 | 5.8e-13 | L, Us, law | 2.1e-08 | 0.0084 | 1.58 | 0 |
| vp | exp-midpoint-data | 0 | w2 | two-scale | 8 | 5.2e-14 | L, Us, law | 4.6e-09 | 0.11 | 0.601 | 0 |
| vp | exp-midpoint-data | 0 | w2 | two-scale | 16 | 1.3e-13 | L, Us, law | 1.9e-07 | 0.0425 | 0.921 | 0 |
| vp | exp-midpoint-data | 0 | w2 | two-scale | 32 | 2.6e-13 | L, Us, law | 6.1e-07 | 0.0221 | 1.22 | 0 |
| vp | exp-midpoint-data | 0 | w2 | two-scale | 64 | 4.0e-13 | L, Us, law | 7.8e-09 | 0.0119 | 1.52 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.2) | 8 | 1.1e+01 | L, Us, law | 6.7e-09 | 0.25 | 0.621 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.2) | 16 | 8.0e-15 | L, Us, law | 3.7e-07 | 0.167 | 0.899 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.2) | 32 | 6.5e-14 | L, Us, law | 6.0e-08 | 0.0709 | 1.25 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.2) | 64 | 2.7e-13 | L, Us, law | 1.7e-07 | 0.0258 | 1.72 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.05) | 8 | 3.6e-15 | L, Us, law | 1.8e-08 | 0.139 | 0.72 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.05) | 16 | 7.3e-15 | L, Us, law | 5.5e-07 | 0.058 | 1.08 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.05) | 32 | 2.5e-14 | L, Us, law | 1.1e-07 | 0.0275 | 1.55 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.05) | 64 | 2.3e-13 | law | 2.8e-07 | 0.0159 | 2.14 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.02) | 8 | 8.6e-15 | L, Us, law | 3.5e-08 | 0.0836 | 0.913 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.02) | 16 | 0.0e+00 | L, Us, law | 6.2e-08 | 0.0413 | 1.34 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.02) | 32 | 2.5e-13 | law | 7.7e-09 | 0.0239 | 1.87 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.02) | 64 | 9.7e-13 | law | 6.1e-07 | 0.0151 | 2.53 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.005) | 8 | 7.9e-14 | L, Us, law | 3.3e-06 | 0.0404 | 1.12 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.005) | 16 | 2.8e-13 | Us, law | 1.2e-07 | 0.0278 | 1.59 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.005) | 32 | 7.0e-01 | law | 6.2e-06 | 0.0192 | 2.17 | 0 |
| vp | exp-midpoint-data | 1 | kl | G(0.005) | 64 | 6.7e-12 | law | 5.2e-06 | 0.0134 | 2.9 | 0 |
| vp | exp-midpoint-data | 1 | kl | spectrum | 8 | 1.2e-16 | L, Us, law | 3.4e-08 | 0.209 | 0.847 | 0 |
| vp | exp-midpoint-data | 1 | kl | spectrum | 16 | 6.5e-15 | L, Us, law | 2.8e-08 | 0.0863 | 1.12 | 0 |
| vp | exp-midpoint-data | 1 | kl | spectrum | 32 | 2.6e-14 | L, Us, law | 1.3e-08 | 0.0362 | 1.58 | 0 |
| vp | exp-midpoint-data | 1 | kl | spectrum | 64 | 1.2e-14 | L, Us, law | 7.8e-08 | 0.0179 | 2.23 | 0 |
| vp | exp-midpoint-data | 1 | kl | two-scale | 8 | 2.0e-15 | L, Us, law | 2.2e-12 | 0.497 | 0.493 | 0 |
| vp | exp-midpoint-data | 1 | kl | two-scale | 16 | 7.8e-15 | L, Us, law | 8.6e-09 | 0.143 | 0.765 | 0 |
| vp | exp-midpoint-data | 1 | kl | two-scale | 32 | 2.9e-14 | L, Us, law | 1.7e-08 | 0.0626 | 1.11 | 0 |
| vp | exp-midpoint-data | 1 | kl | two-scale | 64 | 8.6e-14 | L, Us, law | 9.2e-08 | 0.0222 | 1.55 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.2) | 8 | 9.0e+00 | L, Us, law | 7.6e-09 | 0.25 | 0.621 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.2) | 16 | 1.1e-14 | L, Us, law | 4.8e-08 | 0.167 | 0.899 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.2) | 32 | 2.4e-14 | L, Us, law | 3.6e-08 | 0.0709 | 1.25 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.2) | 64 | 1.8e-13 | L, Us, law | 5.0e-08 | 0.0258 | 1.72 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.05) | 8 | 3.3e-15 | L, Us, law | 4.1e-10 | 0.139 | 0.72 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.05) | 16 | 1.1e-14 | L, Us, law | 2.1e-07 | 0.058 | 1.08 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.05) | 32 | 4.1e-14 | L, Us, law | 6.0e-08 | 0.0275 | 1.55 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.05) | 64 | 2.3e-13 | law | 8.3e-08 | 0.0159 | 2.14 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.02) | 8 | 2.3e-15 | L, Us, law | 9.2e-10 | 0.0836 | 0.913 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.02) | 16 | 1.6e-14 | L, Us, law | 1.3e-09 | 0.0413 | 1.34 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.02) | 32 | 0.0e+00 | law | 3.0e-08 | 0.0239 | 1.87 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.02) | 64 | 9.7e-13 | law | 1.8e-08 | 0.0151 | 2.53 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.005) | 8 | 1.1e-13 | L, Us, law | 3.7e-09 | 0.0404 | 1.12 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.005) | 16 | 2.8e-13 | Us, law | 1.4e-07 | 0.0278 | 1.59 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.005) | 32 | 1.1e-12 | law | 2.5e-07 | 0.0192 | 2.17 | 0 |
| vp | exp-midpoint-data | 1 | w2 | G(0.005) | 64 | 6.7e-12 | none | 1.4e-07 | 0.0134 | 2.9 | 0 |
| vp | exp-midpoint-data | 1 | w2 | spectrum | 8 | 7.2e-16 | L, Us, law | 1.9e-08 | 0.331 | 0.672 | 0 |
| vp | exp-midpoint-data | 1 | w2 | spectrum | 16 | 2.7e-15 | L, Us, law | 3.9e-08 | 0.202 | 0.895 | 0 |
| vp | exp-midpoint-data | 1 | w2 | spectrum | 32 | 1.8e-14 | L, Us, law | 1.1e-07 | 0.0809 | 1.21 | 0 |
| vp | exp-midpoint-data | 1 | w2 | spectrum | 64 | 8.4e-14 | L, Us, law | 8.0e-09 | 0.0292 | 1.66 | 0 |
| vp | exp-midpoint-data | 1 | w2 | two-scale | 8 | 2.7e-15 | L, Us, law | 3.4e-08 | 0.273 | 0.616 | 0 |
| vp | exp-midpoint-data | 1 | w2 | two-scale | 16 | 1.9e-15 | L, Us, law | 2.3e-07 | 0.248 | 0.866 | 0 |
| vp | exp-midpoint-data | 1 | w2 | two-scale | 32 | 4.9e-14 | L, Us, law | 2.1e-07 | 0.165 | 1.17 | 0 |
| vp | exp-midpoint-data | 1 | w2 | two-scale | 64 | 1.8e-13 | L, Us, law | 3.2e-07 | 0.0488 | 1.56 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.3) | 8 | 6.1e-14 | L, Us, law | 9.2e-08 | 0.0877 | 0.0877 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.3) | 16 | 2.0e-14 | L, Us, law | 4.0e-14 | 0.0439 | 0.0439 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.3) | 32 | 9.3e-14 | L, Us, law | 1.8e-08 | 0.022 | 0.022 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.3) | 64 | 3.9e-14 | L, Us, law | 5.9e-08 | 0.011 | 0.011 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.03) | 8 | 4.5e-13 | L, Us, law | 1.1e-06 | 0.0814 | 0.0814 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.03) | 16 | 7.5e-13 | L, Us, law | 1.6e-07 | 0.0408 | 0.0408 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.03) | 32 | 6.9e-13 | L, Us, law | 3.3e-08 | 0.0204 | 0.0204 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.03) | 64 | 1.4e-12 | law | 6.6e-08 | 0.0102 | 0.0102 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.3) | 8 | 6.4e-14 | L, Us, law | 1.1e-08 | 0.0877 | 0.0877 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.3) | 16 | 2.0e-14 | L, Us, law | 3.8e-14 | 0.0439 | 0.0439 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.3) | 32 | 1.5e-13 | L, Us, law | 3.6e-08 | 0.022 | 0.022 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.3) | 64 | 1.4e-13 | L, Us, law | 3.5e-08 | 0.011 | 0.011 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.03) | 8 | 2.9e-13 | L, Us, law | 4.9e-07 | 0.0814 | 0.0814 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.03) | 16 | 1.7e-13 | L, Us, law | 1.4e-07 | 0.0408 | 0.0408 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.03) | 32 | 5.4e-13 | L, Us, law | 1.6e-07 | 0.0204 | 0.0204 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.03) | 64 | 1.1e-12 | law | 8.7e-09 | 0.0102 | 0.0102 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.3) | 8 | 8.8e-15 | L, Us, law | 8.7e-09 | 0.158 | 0.0772 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.3) | 16 | 4.1e-15 | L, Us, law | 6.7e-08 | 0.102 | 0.0632 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.3) | 32 | 3.1e-14 | L, Us, law | 5.6e-08 | 0.0654 | 0.0461 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.3) | 64 | 7.4e-14 | law | 2.3e-08 | 0.0411 | 0.0306 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.03) | 8 | 2.1e-14 | L, Us, law | 1.8e-07 | 0.126 | 0.0408 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.03) | 16 | 4.6e-15 | L, Us, law | 9.0e-08 | 0.0686 | 0.0257 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.03) | 32 | 5.4e-14 | L, law | 2.6e-08 | 0.0353 | 0.0147 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.03) | 64 | 1.3e-13 | law | 1.2e-08 | 0.0177 | 0.0079 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.3) | 8 | 4.9e-15 | L, Us, law | 9.7e-08 | 0.158 | 0.0772 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.3) | 16 | 1.2e-14 | L, Us, law | 1.1e-07 | 0.102 | 0.0632 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.3) | 32 | 7.9e-15 | L, Us, law | 8.3e-08 | 0.0654 | 0.0461 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.3) | 64 | 7.3e-14 | law | 9.8e-08 | 0.0411 | 0.0306 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.03) | 8 | 1.6e-15 | L, Us, law | 4.9e-09 | 0.126 | 0.0408 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.03) | 16 | 1.2e-14 | L, Us, law | 4.1e-09 | 0.0686 | 0.0257 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.03) | 32 | 2.5e-13 | law | 1.2e-08 | 0.0353 | 0.0147 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.03) | 64 | 3.1e-14 | law | 4.1e-08 | 0.0177 | 0.0079 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.3) | 8 | 0.0e+00 | L, Us, law | 6.5e-08 | 0.385 | 0.267 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.3) | 16 | 3.9e-15 | L, Us, law | 1.4e-07 | 0.334 | 0.2 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.3) | 32 | 2.3e-14 | Us, law | 3.6e-08 | 0.268 | 0.143 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.3) | 64 | 3.7e-14 | law | 8.7e-08 | 0.199 | 0.0961 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.03) | 8 | 0.0e+00 | L, Us, law | 1.5e-08 | 0.33 | 0.176 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.03) | 16 | 1.1e-14 | law | 4.0e-08 | 0.217 | 0.111 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.03) | 32 | 2.8e-14 | law | 1.8e-08 | 0.0997 | 0.0638 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.03) | 64 | 2.4e-14 | law | 3.9e-08 | 0.0431 | 0.0345 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.3) | 8 | 3.1e-15 | L, Us, law | 5.4e-08 | 0.385 | 0.267 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.3) | 16 | 1.6e-14 | L, Us, law | 1.3e-07 | 0.334 | 0.2 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.3) | 32 | 2.7e-14 | L, Us, law | 4.2e-08 | 0.268 | 0.143 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.3) | 64 | 1.6e-14 | law | 4.9e-08 | 0.199 | 0.0961 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.03) | 8 | 5.0e-15 | L, Us, law | 5.0e-08 | 0.33 | 0.176 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.03) | 16 | 2.0e-14 | law | 1.1e-07 | 0.217 | 0.111 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.03) | 32 | 4.9e-14 | law | 1.5e-07 | 0.0997 | 0.0638 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.03) | 64 | 1.4e-14 | law | 2.7e-08 | 0.0431 | 0.0345 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.3) | 8 | 2.1e+01 | L, Us, law | 3.7e-09 | 0.109 | 0.635 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.3) | 16 | 3.1e+02 | L, Us, law | 5.6e-07 | 0.0443 | 0.959 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.3) | 32 | 4.8e+03 | L, Us, law | 8.6e-10 | 0.0189 | 1.27 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.3) | 64 | 2.3e-13 | L, Us, law | 2.8e-08 | 0.00814 | 1.57 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.03) | 8 | 1.6e-12 | L, Us, law | 6.8e-08 | 0.12 | 0.679 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.03) | 16 | 7.9e-13 | L, Us, law | 1.0e-06 | 0.0467 | 1.07 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.03) | 32 | 1.4e-12 | L, Us, law | 8.4e-08 | 0.0218 | 1.5 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.03) | 64 | 5.0e-12 | L, Us, law | 3.0e-07 | 0.0108 | 2.01 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.3) | 8 | 1.7e+01 | L, Us, law | 6.5e-07 | 0.109 | 0.635 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.3) | 16 | 2.5e+02 | L, Us, law | 8.0e-09 | 0.0443 | 0.959 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.3) | 32 | 3.8e+03 | L, Us, law | 4.0e-08 | 0.0189 | 1.27 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.3) | 64 | 1.1e-12 | L, Us, law | 7.1e-08 | 0.00814 | 1.57 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.03) | 8 | 6.9e-13 | L, Us, law | 4.5e-06 | 0.12 | 0.679 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.03) | 16 | 1.5e-12 | L, Us, law | 1.1e-06 | 0.0467 | 1.07 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.03) | 32 | 2.4e-12 | L, Us, law | 5.5e-08 | 0.0218 | 1.5 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.03) | 64 | 2.5e-12 | L, Us, law | 3.7e-07 | 0.0108 | 2.01 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.3) | 8 | 9.5e+00 | L, Us, law | 3.7e-10 | 0.275 | 0.612 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.3) | 16 | 9.5e+01 | L, Us, law | 1.6e-07 | 0.257 | 0.858 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.3) | 32 | 1.0e+03 | L, Us, law | 2.2e-07 | 0.208 | 1.16 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.3) | 64 | 2.5e-13 | L, Us, law | 1.1e-07 | 0.129 | 1.54 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.03) | 8 | 3.5e-15 | L, Us, law | 1.6e-07 | 0.238 | 0.628 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.03) | 16 | 1.5e-14 | L, Us, law | 1.4e-07 | 0.142 | 0.917 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.03) | 32 | 4.5e-14 | L, Us, law | 7.9e-08 | 0.0569 | 1.29 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.03) | 64 | 3.3e-13 | law | 2.2e-08 | 0.0219 | 1.78 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.3) | 8 | 7.8e+00 | L, Us, law | 1.2e-07 | 0.275 | 0.612 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.3) | 16 | 7.6e+01 | L, Us, law | 2.8e-08 | 0.257 | 0.858 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.3) | 32 | 8.2e+02 | L, Us, law | 2.8e-07 | 0.208 | 1.16 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.3) | 64 | 1.0e+04 | L, Us, law | 1.6e-07 | 0.129 | 1.54 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.03) | 8 | 3.4e-15 | L, Us, law | 7.5e-08 | 0.238 | 0.628 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.03) | 16 | 1.1e-14 | L, Us, law | 3.8e-08 | 0.142 | 0.917 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.03) | 32 | 9.7e-14 | L, Us, law | 4.9e-08 | 0.0569 | 1.29 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.03) | 64 | 1.3e-13 | law | 8.5e-08 | 0.0219 | 1.78 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.2) | 8 | 1.2e-13 | L, Us, law | 4.8e-09 | 0.0874 | 0.0874 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.2) | 16 | 1.5e-13 | L, Us, law | 6.7e-08 | 0.0438 | 0.0438 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.2) | 32 | 2.1e-13 | L, Us, law | 3.4e-08 | 0.0219 | 0.0219 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.2) | 64 | 1.9e-13 | L, law | 4.6e-08 | 0.011 | 0.011 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.05) | 8 | 2.2e-13 | L, Us, law | 7.6e-09 | 0.0843 | 0.0843 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.05) | 16 | 5.0e-13 | L, Us, law | 2.7e-07 | 0.0422 | 0.0422 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.05) | 32 | 3.4e-13 | L, Us, law | 1.5e-07 | 0.0211 | 0.0211 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.05) | 64 | 3.7e-13 | law | 6.3e-08 | 0.0106 | 0.0106 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.02) | 8 | 1.0e-12 | L, Us, law | 4.2e-07 | 0.0778 | 0.0778 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.02) | 16 | 1.6e-12 | L, Us, law | 7.1e-07 | 0.039 | 0.039 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.02) | 32 | 6.1e-13 | L, Us, law | 2.4e-09 | 0.0195 | 0.0195 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.02) | 64 | 6.6e-13 | law | 7.9e-08 | 0.00976 | 0.00976 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.005) | 8 | 1.2e-12 | L, Us, law | 3.5e-08 | 0.0509 | 0.0509 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.005) | 16 | 3.9e-12 | L, Us, law | 5.2e-08 | 0.0255 | 0.0255 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.005) | 32 | 7.8e-12 | law | 1.3e-06 | 0.0128 | 0.0128 | 0 |
| ve | exp-euler-data | 0 | kl | G(0.005) | 64 | 4.3e-12 | law | 1.1e-07 | 0.00639 | 0.00639 | 0 |
| ve | exp-euler-data | 0 | kl | spectrum | 8 | 7.1e-15 | L, Us, law | 2.1e-07 | 0.0746 | 0.0775 | 0 |
| ve | exp-euler-data | 0 | kl | spectrum | 16 | 1.0e-14 | L, Us, law | 4.1e-08 | 0.0384 | 0.0394 | 0 |
| ve | exp-euler-data | 0 | kl | spectrum | 32 | 3.9e-14 | L, Us, law | 3.8e-08 | 0.0194 | 0.0198 | 0 |
| ve | exp-euler-data | 0 | kl | spectrum | 64 | 2.4e-14 | L, Us, law | 1.1e-08 | 0.00972 | 0.00993 | 0 |
| ve | exp-euler-data | 0 | kl | two-scale | 8 | 3.9e-14 | L, Us, law | 1.3e-08 | 0.195 | 0.119 | 0 |
| ve | exp-euler-data | 0 | kl | two-scale | 16 | 2.3e-14 | L, Us, law | 4.4e-08 | 0.0695 | 0.0576 | 0 |
| ve | exp-euler-data | 0 | kl | two-scale | 32 | 4.0e-14 | L, Us, law | 2.4e-08 | 0.0297 | 0.0292 | 0 |
| ve | exp-euler-data | 0 | kl | two-scale | 64 | 1.1e-13 | L, Us, law | 1.6e-10 | 0.0146 | 0.0146 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.2) | 8 | 1.2e-13 | L, Us, law | 3.8e-08 | 0.0874 | 0.0874 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.2) | 16 | 1.5e-13 | L, Us, law | 9.4e-08 | 0.0438 | 0.0438 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.2) | 32 | 6.8e-14 | L, Us, law | 1.5e-08 | 0.0219 | 0.0219 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.2) | 64 | 1.8e-13 | L, Us, law | 5.3e-08 | 0.011 | 0.011 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.05) | 8 | 1.5e-13 | L, Us, law | 1.0e-06 | 0.0843 | 0.0843 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.05) | 16 | 4.6e-13 | L, Us, law | 1.7e-07 | 0.0422 | 0.0422 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.05) | 32 | 1.6e-13 | L, Us, law | 6.4e-08 | 0.0211 | 0.0211 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.05) | 64 | 7.8e-14 | law | 3.1e-09 | 0.0106 | 0.0106 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.02) | 8 | 9.5e-13 | L, Us, law | 1.2e-07 | 0.0778 | 0.0778 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.02) | 16 | 1.4e-12 | L, Us, law | 8.0e-07 | 0.039 | 0.039 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.02) | 32 | 7.6e-13 | L, Us, law | 1.7e-08 | 0.0195 | 0.0195 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.02) | 64 | 1.5e-12 | law | 1.1e-07 | 0.00976 | 0.00976 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.005) | 8 | 8.2e-13 | L, Us, law | 8.5e-08 | 0.0509 | 0.0509 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.005) | 16 | 3.3e-12 | L, Us, law | 7.8e-07 | 0.0255 | 0.0255 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.005) | 32 | 4.0e-12 | law | 1.4e-07 | 0.0128 | 0.0128 | 0 |
| ve | exp-euler-data | 0 | w2 | G(0.005) | 64 | 1.4e-12 | law | 3.9e-08 | 0.00639 | 0.00639 | 0 |
| ve | exp-euler-data | 0 | w2 | spectrum | 8 | 5.9e-15 | L, Us, law | 2.1e-07 | 0.101 | 0.0766 | 0 |
| ve | exp-euler-data | 0 | w2 | spectrum | 16 | 4.0e-14 | L, Us, law | 8.8e-08 | 0.0519 | 0.0374 | 0 |
| ve | exp-euler-data | 0 | w2 | spectrum | 32 | 3.2e-14 | L, Us, law | 2.0e-08 | 0.027 | 0.0181 | 0 |
| ve | exp-euler-data | 0 | w2 | spectrum | 64 | 7.2e-14 | L, Us, law | 8.8e-09 | 0.0138 | 0.00885 | 0 |
| ve | exp-euler-data | 0 | w2 | two-scale | 8 | 4.5e-14 | L, Us, law | 1.1e-07 | 0.123 | 0.0779 | 0 |
| ve | exp-euler-data | 0 | w2 | two-scale | 16 | 3.5e-14 | L, Us, law | 2.0e-08 | 0.169 | 0.0407 | 0 |
| ve | exp-euler-data | 0 | w2 | two-scale | 32 | 5.7e-14 | L, Us, law | 2.2e-09 | 0.044 | 0.026 | 0 |
| ve | exp-euler-data | 0 | w2 | two-scale | 64 | 1.0e-13 | L, Us, law | 1.5e-08 | 0.0302 | 0.0159 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.2) | 8 | 2.1e-14 | L, Us, law | 9.5e-09 | 0.156 | 0.0732 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.2) | 16 | 5.9e-14 | L, Us, law | 3.1e-08 | 0.0996 | 0.0586 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.2) | 32 | 1.9e-14 | L, Us, law | 1.7e-07 | 0.0626 | 0.0415 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.2) | 64 | 2.2e-13 | law | 3.4e-08 | 0.0377 | 0.0266 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.05) | 8 | 4.5e-14 | L, Us, law | 1.8e-07 | 0.14 | 0.0508 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.05) | 16 | 6.9e-14 | L, Us, law | 6.1e-08 | 0.0809 | 0.0353 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.05) | 32 | 5.0e-14 | L, Us, law | 1.4e-07 | 0.0439 | 0.0216 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.05) | 64 | 4.9e-14 | law | 3.6e-08 | 0.0226 | 0.0121 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.02) | 8 | 7.8e-14 | L, Us, law | 6.8e-08 | 0.111 | 0.0343 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.02) | 16 | 1.6e-13 | L, Us, law | 1.6e-07 | 0.0578 | 0.0197 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.02) | 32 | 4.4e-14 | law | 1.8e-08 | 0.0291 | 0.0106 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.02) | 64 | 1.3e-13 | law | 3.5e-08 | 0.0145 | 0.00552 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.005) | 8 | 1.6e-14 | L, Us, law | 4.3e-07 | 0.0492 | 0.0269 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.005) | 16 | 2.5e-13 | L, Us, law | 3.3e-07 | 0.0244 | 0.0135 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.005) | 32 | 1.9e-13 | law | 2.5e-08 | 0.0121 | 0.00678 | 0 |
| ve | exp-euler-data | 0.5 | kl | G(0.005) | 64 | 9.8e-14 | law | 8.4e-08 | 0.006 | 0.0034 | 0 |
| ve | exp-euler-data | 0.5 | kl | spectrum | 8 | 8.2e-15 | L, Us, law | 4.4e-08 | 0.129 | 0.0622 | 0 |
| ve | exp-euler-data | 0.5 | kl | spectrum | 16 | 2.0e-15 | L, Us, law | 4.6e-08 | 0.0846 | 0.0453 | 0 |
| ve | exp-euler-data | 0.5 | kl | spectrum | 32 | 9.8e-15 | L, Us, law | 3.5e-09 | 0.0494 | 0.0291 | 0 |
| ve | exp-euler-data | 0.5 | kl | spectrum | 64 | 1.1e-14 | L, Us, law | 1.6e-08 | 0.0265 | 0.0169 | 0 |
| ve | exp-euler-data | 0.5 | kl | two-scale | 8 | 3.6e-15 | L, Us, law | 4.5e-09 | 0.296 | 0.0829 | 0 |
| ve | exp-euler-data | 0.5 | kl | two-scale | 16 | 9.5e-15 | L, Us, law | 3.2e-08 | 0.116 | 0.0345 | 0 |
| ve | exp-euler-data | 0.5 | kl | two-scale | 32 | 8.3e-15 | L, Us, law | 1.9e-08 | 0.0418 | 0.0163 | 0 |
| ve | exp-euler-data | 0.5 | kl | two-scale | 64 | 3.1e-14 | L, Us, law | 5.8e-09 | 0.02 | 0.0078 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.2) | 8 | 1.7e-14 | L, Us, law | 5.7e-08 | 0.156 | 0.0732 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.2) | 16 | 1.6e-14 | L, Us, law | 3.6e-08 | 0.0996 | 0.0586 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.2) | 32 | 3.9e-14 | L, Us, law | 1.3e-08 | 0.0626 | 0.0415 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.2) | 64 | 9.1e-14 | law | 6.0e-08 | 0.0377 | 0.0266 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.05) | 8 | 3.7e-14 | L, Us, law | 4.0e-08 | 0.14 | 0.0508 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.05) | 16 | 2.4e-14 | L, Us, law | 1.1e-07 | 0.0809 | 0.0353 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.05) | 32 | 2.2e-14 | Us, law | 2.3e-08 | 0.0439 | 0.0216 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.05) | 64 | 4.3e-14 | law | 4.5e-08 | 0.0226 | 0.0121 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.02) | 8 | 2.1e-14 | L, Us, law | 3.2e-08 | 0.111 | 0.0343 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.02) | 16 | 2.4e-14 | L, Us, law | 9.6e-09 | 0.0578 | 0.0197 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.02) | 32 | 5.3e-14 | Us, law | 1.8e-08 | 0.0291 | 0.0106 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.02) | 64 | 1.7e-13 | law | 3.5e-08 | 0.0145 | 0.00552 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.005) | 8 | 5.1e-14 | L, Us, law | 3.7e-07 | 0.0492 | 0.0269 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.005) | 16 | 2.4e-13 | L, law | 4.4e-11 | 0.0244 | 0.0135 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.005) | 32 | 6.0e-14 | law | 1.6e-08 | 0.0121 | 0.00678 | 0 |
| ve | exp-euler-data | 0.5 | w2 | G(0.005) | 64 | 1.6e-13 | law | 6.0e-08 | 0.006 | 0.0034 | 0 |
| ve | exp-euler-data | 0.5 | w2 | spectrum | 8 | 6.8e-15 | L, Us, law | 6.6e-08 | 0.182 | 0.09 | 0 |
| ve | exp-euler-data | 0.5 | w2 | spectrum | 16 | 5.4e-15 | L, Us, law | 3.9e-08 | 0.114 | 0.0702 | 0 |
| ve | exp-euler-data | 0.5 | w2 | spectrum | 32 | 3.2e-14 | L, Us, law | 1.6e-08 | 0.0718 | 0.0486 | 0 |
| ve | exp-euler-data | 0.5 | w2 | spectrum | 64 | 2.3e-14 | L, Us, law | 3.6e-08 | 0.0424 | 0.0306 | 0 |
| ve | exp-euler-data | 0.5 | w2 | two-scale | 8 | 1.0e-14 | L, Us, law | 1.1e-07 | 0.209 | 0.12 | 0 |
| ve | exp-euler-data | 0.5 | w2 | two-scale | 16 | 2.0e-14 | L, Us, law | 3.2e-08 | 0.281 | 0.0634 | 0 |
| ve | exp-euler-data | 0.5 | w2 | two-scale | 32 | 1.1e-14 | L, Us, law | 8.6e-08 | 0.0911 | 0.0512 | 0 |
| ve | exp-euler-data | 0.5 | w2 | two-scale | 64 | 1.9e-13 | L, Us, law | 3.8e-08 | 0.0601 | 0.0319 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.2) | 8 | 5.6e-15 | L, Us, law | 3.1e-08 | 0.384 | 0.26 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.2) | 16 | 3.9e-15 | L, Us, law | 1.0e-07 | 0.332 | 0.192 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.2) | 32 | 7.0e-14 | law | 1.5e-08 | 0.263 | 0.134 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.2) | 64 | 5.8e-14 | law | 8.0e-09 | 0.186 | 0.0873 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.05) | 8 | 1.6e-15 | L, Us, law | 1.8e-07 | 0.365 | 0.21 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.05) | 16 | 4.0e-15 | L, law | 3.0e-08 | 0.284 | 0.141 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.05) | 32 | 1.4e-14 | law | 3.6e-08 | 0.166 | 0.0857 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.05) | 64 | 4.4e-14 | law | 1.9e-08 | 0.0715 | 0.0484 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.02) | 8 | 1.3e-14 | L, Us, law | 1.4e-08 | 0.274 | 0.143 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.02) | 16 | 3.1e-15 | law | 4.3e-08 | 0.146 | 0.0854 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.02) | 32 | 3.4e-14 | law | 3.4e-08 | 0.0631 | 0.0472 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.02) | 64 | 2.2e-14 | law | 5.9e-08 | 0.0287 | 0.0249 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.005) | 8 | 4.6e-15 | L, Us, law | 7.6e-08 | 0.0411 | 0.0328 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.005) | 16 | 4.4e-15 | law | 2.7e-07 | 0.0193 | 0.0172 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.005) | 32 | 8.7e-15 | law | 3.7e-08 | 0.00933 | 0.00881 | 0 |
| ve | exp-euler-data | 1 | kl | G(0.005) | 64 | 3.4e-14 | law | 5.3e-08 | 0.00458 | 0.00445 | 0 |
| ve | exp-euler-data | 1 | kl | spectrum | 8 | 6.4e-16 | L, Us, law | 5.7e-10 | 0.301 | 0.268 | 0 |
| ve | exp-euler-data | 1 | kl | spectrum | 16 | 6.4e-16 | L, Us, law | 1.7e-08 | 0.278 | 0.179 | 0 |
| ve | exp-euler-data | 1 | kl | spectrum | 32 | 8.9e-16 | L, Us, law | 1.8e-08 | 0.201 | 0.113 | 0 |
| ve | exp-euler-data | 1 | kl | spectrum | 64 | 7.3e-15 | Us, law | 1.9e-08 | 0.103 | 0.0665 | 0 |
| ve | exp-euler-data | 1 | kl | two-scale | 8 | 2.0e-01 | L, Us, law | 9.4e-09 | 0.523 | 0.18 | 0 |
| ve | exp-euler-data | 1 | kl | two-scale | 16 | 3.5e-02 | L, Us, law | 3.8e-08 | 0.408 | 0.127 | 0 |
| ve | exp-euler-data | 1 | kl | two-scale | 32 | 5.1e-14 | L, Us, law | 1.1e-08 | 0.151 | 0.0728 | 0 |
| ve | exp-euler-data | 1 | kl | two-scale | 64 | 3.1e-14 | law | 1.5e-08 | 0.051 | 0.0396 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.2) | 8 | 2.7e-15 | L, Us, law | 2.8e-09 | 0.384 | 0.26 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.2) | 16 | 3.8e-14 | L, Us, law | 4.9e-08 | 0.332 | 0.192 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.2) | 32 | 3.0e-14 | law | 2.8e-08 | 0.263 | 0.134 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.2) | 64 | 2.5e-14 | law | 3.1e-08 | 0.186 | 0.0873 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.05) | 8 | 1.3e-14 | L, Us, law | 6.4e-08 | 0.365 | 0.21 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.05) | 16 | 3.1e-14 | L, Us, law | 3.6e-08 | 0.284 | 0.141 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.05) | 32 | 2.0e-14 | law | 4.9e-08 | 0.166 | 0.0857 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.05) | 64 | 1.2e-13 | law | 2.0e-08 | 0.0715 | 0.0484 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.02) | 8 | 5.1e-15 | L, Us, law | 2.3e-08 | 0.274 | 0.143 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.02) | 16 | 0.0e+00 | law | 1.1e-08 | 0.146 | 0.0854 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.02) | 32 | 1.1e-14 | law | 6.3e-08 | 0.0631 | 0.0472 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.02) | 64 | 3.7e-13 | law | 3.5e-08 | 0.0287 | 0.0249 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.005) | 8 | 3.3e-15 | L, law | 3.0e-08 | 0.0411 | 0.0328 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.005) | 16 | 1.3e-14 | law | 1.0e-07 | 0.0193 | 0.0172 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.005) | 32 | 0.0e+00 | law | 9.9e-08 | 0.00933 | 0.00881 | 0 |
| ve | exp-euler-data | 1 | w2 | G(0.005) | 64 | 1.2e-13 | law | 5.7e-08 | 0.00458 | 0.00445 | 0 |
| ve | exp-euler-data | 1 | w2 | spectrum | 8 | 1.6e-14 | L, Us, law | 1.9e-08 | 0.429 | 0.309 | 0 |
| ve | exp-euler-data | 1 | w2 | spectrum | 16 | 3.2e-14 | L, Us, law | 5.1e-08 | 0.335 | 0.224 | 0 |
| ve | exp-euler-data | 1 | w2 | spectrum | 32 | 1.1e-14 | L, Us, law | 3.3e-08 | 0.258 | 0.155 | 0 |
| ve | exp-euler-data | 1 | w2 | spectrum | 64 | 6.2e-14 | law | 3.3e-08 | 0.183 | 0.1 | 0 |
| ve | exp-euler-data | 1 | w2 | two-scale | 8 | 3.6e-15 | L, Us, law | 6.9e-08 | 0.431 | 0.291 | 0 |
| ve | exp-euler-data | 1 | w2 | two-scale | 16 | 3.0e-15 | L, Us, law | 4.4e-08 | 0.526 | 0.212 | 0 |
| ve | exp-euler-data | 1 | w2 | two-scale | 32 | 3.9e-14 | none | 6.6e-08 | 0.737 | 0.153 | 0 |
| ve | exp-euler-data | 1 | w2 | two-scale | 64 | 2.2e-13 | law | 2.8e-08 | 0.175 | 0.0959 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.2) | 8 | 2.1e+01 | L, Us, law | 3.8e-07 | 0.112 | 0.627 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.2) | 16 | 3.1e+02 | L, Us, law | 5.4e-07 | 0.0451 | 0.959 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.2) | 32 | 4.7e+03 | L, Us, law | 3.4e-07 | 0.0194 | 1.28 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.2) | 64 | 7.4e+04 | L, Us, law | 6.2e-08 | 0.00843 | 1.6 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.05) | 8 | 5.6e-13 | L, Us, law | 1.8e-10 | 0.12 | 0.642 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.05) | 16 | 7.7e-13 | L, Us, law | 6.6e-07 | 0.0467 | 1.02 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.05) | 32 | 2.9e-01 | L, Us, law | 2.2e-08 | 0.0213 | 1.41 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.05) | 64 | 2.3e-12 | L, Us, law | 2.8e-08 | 0.0101 | 1.86 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.02) | 8 | 3.2e-13 | L, Us, law | 1.7e-07 | 0.119 | 0.725 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.02) | 16 | 6.6e-13 | L, Us, law | 4.1e-07 | 0.0463 | 1.14 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.02) | 32 | 9.6e-13 | L, Us, law | 1.2e-08 | 0.0221 | 1.59 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.02) | 64 | 5.1e-12 | L, Us, law | 2.1e-07 | 0.0112 | 2.13 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.005) | 8 | 2.8e-12 | L, Us, law | 1.1e-08 | 0.0937 | 0.965 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.005) | 16 | 1.4e-11 | L, Us, law | 7.1e-07 | 0.0419 | 1.41 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.005) | 32 | 1.2e-12 | L, Us, law | 5.5e-07 | 0.0217 | 1.93 | 0 |
| ve | exp-midpoint-data | 0 | kl | G(0.005) | 64 | 1.4e-11 | L, law | 4.7e-07 | 0.0121 | 2.57 | 0 |
| ve | exp-midpoint-data | 0 | kl | spectrum | 8 | 4.2e-14 | L, Us, law | 1.5e-07 | 0.171 | 0.644 | 0 |
| ve | exp-midpoint-data | 0 | kl | spectrum | 16 | 1.6e-13 | L, Us, law | 1.5e-07 | 0.054 | 0.982 | 0 |
| ve | exp-midpoint-data | 0 | kl | spectrum | 32 | 8.0e-15 | L, Us, law | 5.2e-09 | 0.0219 | 1.33 | 0 |
| ve | exp-midpoint-data | 0 | kl | spectrum | 64 | 2.9e-13 | L, Us, law | 1.7e-07 | 0.0092 | 1.68 | 0 |
| ve | exp-midpoint-data | 0 | kl | two-scale | 8 | 2.1e+01 | L, Us, law | 1.8e-13 | 0.317 | 0.502 | 0 |
| ve | exp-midpoint-data | 0 | kl | two-scale | 16 | 2.4e+02 | L, Us, law | 1.7e-07 | 0.0811 | 0.81 | 0 |
| ve | exp-midpoint-data | 0 | kl | two-scale | 32 | 2.6e-13 | L, Us, law | 1.4e-07 | 0.0262 | 1.1 | 0 |
| ve | exp-midpoint-data | 0 | kl | two-scale | 64 | 2.1e-13 | L, Us, law | 4.1e-08 | 0.0104 | 1.39 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.2) | 8 | 1.7e+01 | L, Us, law | 1.2e-10 | 0.112 | 0.627 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.2) | 16 | 2.5e+02 | L, Us, law | 2.2e-07 | 0.0451 | 0.959 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.2) | 32 | 3.8e+03 | L, Us, law | 3.7e-07 | 0.0194 | 1.28 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.2) | 64 | 5.9e+04 | L, Us, law | 8.3e-08 | 0.00843 | 1.6 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.05) | 8 | 3.8e-13 | L, Us, law | 3.2e-07 | 0.12 | 0.642 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.05) | 16 | 6.7e-01 | L, Us, law | 1.7e-08 | 0.0467 | 1.02 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.05) | 32 | 1.5e-12 | L, Us, law | 4.6e-07 | 0.0213 | 1.41 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.05) | 64 | 9.6e-13 | L, Us, law | 7.0e-08 | 0.0101 | 1.86 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.02) | 8 | 2.5e-12 | L, Us, law | 1.7e-09 | 0.119 | 0.725 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.02) | 16 | 2.7e-12 | L, Us, law | 1.7e-06 | 0.0463 | 1.14 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.02) | 32 | 4.2e-12 | L, Us, law | 3.8e-07 | 0.0221 | 1.59 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.02) | 64 | 5.2e-12 | L, Us, law | 1.4e-06 | 0.0112 | 2.13 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.005) | 8 | 3.2e-12 | L, Us, law | 4.5e-08 | 0.0937 | 0.965 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.005) | 16 | 4.2e-12 | L, Us, law | 1.0e-06 | 0.0419 | 1.41 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.005) | 32 | 5.5e-12 | L, Us, law | 2.6e-07 | 0.0217 | 1.93 | 0 |
| ve | exp-midpoint-data | 0 | w2 | G(0.005) | 64 | 3.1e-11 | law | 2.6e-07 | 0.0121 | 2.57 | 0 |
| ve | exp-midpoint-data | 0 | w2 | spectrum | 8 | 1.6e+01 | L, Us, law | 1.0e-11 | 0.125 | 0.575 | 0 |
| ve | exp-midpoint-data | 0 | w2 | spectrum | 16 | 2.1e+02 | L, Us, law | 5.1e-09 | 0.0481 | 0.944 | 0 |
| ve | exp-midpoint-data | 0 | w2 | spectrum | 32 | 3.1e+03 | L, Us, law | 1.2e-07 | 0.0197 | 1.3 | 0 |
| ve | exp-midpoint-data | 0 | w2 | spectrum | 64 | 2.4e-13 | L, Us, law | 9.3e-09 | 0.00812 | 1.59 | 0 |
| ve | exp-midpoint-data | 0 | w2 | two-scale | 8 | 1.8e+01 | L, Us, law | 7.5e-10 | 0.104 | 0.596 | 0 |
| ve | exp-midpoint-data | 0 | w2 | two-scale | 16 | 2.6e+02 | L, Us, law | 3.6e-08 | 0.0649 | 0.869 | 0 |
| ve | exp-midpoint-data | 0 | w2 | two-scale | 32 | 1.8e-13 | L, Us, law | 2.0e-07 | 0.0877 | 1.23 | 0 |
| ve | exp-midpoint-data | 0 | w2 | two-scale | 64 | 2.9e-13 | L, Us, law | 5.7e-08 | 0.0234 | 2.09 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.2) | 8 | 9.6e+00 | L, Us, law | 4.8e-09 | 0.275 | 0.613 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.2) | 16 | 9.6e+01 | L, Us, law | 4.4e-08 | 0.253 | 0.863 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.2) | 32 | 1.1e+03 | L, Us, law | 2.5e-07 | 0.194 | 1.17 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.2) | 64 | 1.4e+04 | L, Us, law | 3.8e-07 | 0.103 | 1.56 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.05) | 8 | 5.1e-15 | L, Us, law | 2.0e-10 | 0.261 | 0.619 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.05) | 16 | 1.5e-14 | L, Us, law | 3.2e-07 | 0.193 | 0.889 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.05) | 32 | 1.3e+03 | L, Us, law | 1.9e-07 | 0.0908 | 1.23 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.05) | 64 | 2.5e-13 | Us, law | 3.3e-07 | 0.0324 | 1.68 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.02) | 8 | 1.3e-15 | L, Us, law | 6.5e-10 | 0.208 | 0.645 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.02) | 16 | 1.4e-14 | L, Us, law | 1.2e-07 | 0.102 | 0.955 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.02) | 32 | 7.1e-14 | L, Us, law | 6.2e-09 | 0.0401 | 1.35 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.02) | 64 | 1.3e-13 | law | 9.2e-08 | 0.018 | 1.88 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.005) | 8 | 3.2e-15 | L, Us, law | 1.4e-08 | 0.0963 | 0.848 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.005) | 16 | 3.2e-14 | L, Us, law | 1.4e-07 | 0.0447 | 1.26 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.005) | 32 | 2.5e-14 | law | 2.3e-07 | 0.0248 | 1.77 | 0 |
| ve | exp-midpoint-data | 1 | kl | G(0.005) | 64 | 6.8e-13 | law | 8.9e-07 | 0.0154 | 2.42 | 0 |
| ve | exp-midpoint-data | 1 | kl | spectrum | 8 | 1.2e-15 | L, Us, law | 1.1e-08 | 0.221 | 0.836 | 0 |
| ve | exp-midpoint-data | 1 | kl | spectrum | 16 | 3.8e-15 | L, Us, law | 1.1e-07 | 0.19 | 1.02 | 0 |
| ve | exp-midpoint-data | 1 | kl | spectrum | 32 | 3.1e-15 | L, Us, law | 8.7e-09 | 0.122 | 1.36 | 0 |
| ve | exp-midpoint-data | 1 | kl | spectrum | 64 | 5.0e-14 | L, Us, law | 1.2e-08 | 0.0483 | 1.85 | 0 |
| ve | exp-midpoint-data | 1 | kl | two-scale | 8 | 7.4e+00 | L, Us, law | 6.1e-12 | 0.56 | 0.563 | 0 |
| ve | exp-midpoint-data | 1 | kl | two-scale | 16 | 6.1e+01 | L, Us, law | 6.4e-08 | 0.299 | 0.742 | 0 |
| ve | exp-midpoint-data | 1 | kl | two-scale | 32 | 6.1e+02 | L, Us, law | 1.1e-07 | 0.0865 | 1.01 | 0 |
| ve | exp-midpoint-data | 1 | kl | two-scale | 64 | 9.4e-14 | L, Us, law | 5.9e-08 | 0.03 | 1.4 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.2) | 8 | 7.9e+00 | L, Us, law | 2.5e-10 | 0.275 | 0.613 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.2) | 16 | 7.7e+01 | L, Us, law | 9.6e-08 | 0.253 | 0.863 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.2) | 32 | 8.4e+02 | L, Us, law | 1.4e-07 | 0.194 | 1.17 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.2) | 64 | 1.1e+04 | L, Us, law | 3.0e-07 | 0.103 | 1.56 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.05) | 8 | 3.0e-15 | L, Us, law | 2.4e-09 | 0.261 | 0.619 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.05) | 16 | 8.8e+01 | L, Us, law | 5.8e-08 | 0.193 | 0.889 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.05) | 32 | 1.0e+03 | L, Us, law | 3.1e-10 | 0.0908 | 1.23 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.05) | 64 | 3.4e-13 | law | 1.4e-07 | 0.0324 | 1.68 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.02) | 8 | 4.5e-15 | L, Us, law | 3.0e-10 | 0.208 | 0.645 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.02) | 16 | 6.5e-15 | L, Us, law | 2.1e-08 | 0.102 | 0.955 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.02) | 32 | 6.8e-14 | L, Us, law | 5.5e-07 | 0.0401 | 1.35 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.02) | 64 | 3.0e-13 | law | 3.1e-07 | 0.018 | 1.88 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.005) | 8 | 3.7e-15 | L, Us, law | 5.7e-08 | 0.0963 | 0.848 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.005) | 16 | 2.0e-14 | L, Us, law | 2.9e-08 | 0.0447 | 1.26 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.005) | 32 | 1.0e-13 | law | 1.4e-06 | 0.0248 | 1.77 | 0 |
| ve | exp-midpoint-data | 1 | w2 | G(0.005) | 64 | 4.8e-13 | law | 2.1e-08 | 0.0154 | 2.42 | 0 |
| ve | exp-midpoint-data | 1 | w2 | spectrum | 8 | 6.1e+00 | L, Us, law | 1.5e-09 | 0.375 | 0.662 | 0 |
| ve | exp-midpoint-data | 1 | w2 | spectrum | 16 | 5.4e+01 | L, Us, law | 7.7e-09 | 0.275 | 0.853 | 0 |
| ve | exp-midpoint-data | 1 | w2 | spectrum | 32 | 5.6e+02 | L, Us, law | 3.4e-08 | 0.191 | 1.11 | 0 |
| ve | exp-midpoint-data | 1 | w2 | spectrum | 64 | 1.5e-13 | L, Us, law | 5.4e-08 | 0.101 | 1.44 | 0 |
| ve | exp-midpoint-data | 1 | w2 | two-scale | 8 | 8.2e+00 | L, Us, law | 3.9e-08 | 0.281 | 0.632 | 0 |
| ve | exp-midpoint-data | 1 | w2 | two-scale | 16 | 7.8e+01 | L, Us, law | 6.2e-07 | 0.328 | 0.853 | 0 |
| ve | exp-midpoint-data | 1 | w2 | two-scale | 32 | 7.2e+02 | L, Us, law | 1.2e-07 | 0.682 | 1.09 | 0 |
| ve | exp-midpoint-data | 1 | w2 | two-scale | 64 | 1.1e-13 | L, Us, law | 5.5e-08 | 0.103 | 1.54 | 0 |
