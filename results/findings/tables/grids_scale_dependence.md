# A grid optimized for one Gaussian target, used on another target

First order exponential step in data form. Each entry is the Kullback-Leibler divergence on the grid optimized for the first target, divided by that on the grid optimized for the target itself. G(s) is the Gaussian target with width s, and two-scale is a Gaussian target with two widths. N is the number of score evaluations.

| process | eta | grid of G(0.3) on G(0.005), N = 8 | grid of G(0.3) on G(0.005), N = 64 | grid of G(0.03) on two-scale, N = 8 | grid of G(0.03) on two-scale, N = 64 |
|---|---|---|---|---|---|
| VP | 0 | 32.5 | 154 | 16.0 | 23.2 |
| VP | 0.5 | 42.4 | 230 | 18.7 | 58.3 |
| VP | 1 | 56.6 | 590 | 19.8 | 245 |
| VE | 0 | 54.8 | 584 | 8.71 | 13.9 |
| VE | 0.5 | 56.8 | 834 | 9.58 | 34.6 |
| VE | 1 | 45.8 | 1532 | 9.66 | 116 |
