# Projected gradient iteration from the grid uniform in time, in the variable lambda and in the time t

First order exponential step in data form. The values are the Kullback-Leibler divergences at which the two iterations end. The exact optimum is the divergence on the optimal grid, which is known for these targets with one scale and eta = 0 or eta = 1. The last column names the variables in which the iteration met its stopping test.

| process | eta | target | steps | exact optimum | value reached in lambda | value reached in t | met its stopping test in |
|---|---|---|---|---|---|---|---|
| VP | 0 | G(0.3) | 16 | 0.005166 | 0.005166 | 0.005166 | lambda |
| VP | 0 | G(0.3) | 64 | 0.0003338 | 0.0003338 | 0.0003490 | neither |
| VP | 0 | G(0.03) | 16 | 0.002201 | 0.002201 | 0.03153 | lambda |
| VP | 0 | G(0.03) | 64 | 0.0001406 | 0.0001466 | 0.002852 | neither |
| VP | 1 | G(0.3) | 16 | 0.01040 | 0.01040 | 0.01153 | lambda |
| VP | 1 | G(0.3) | 64 | 0.0007935 | 0.0008438 | 0.0009518 | neither |
| VP | 1 | G(0.03) | 16 | 0.003758 | 0.004258 | 0.08623 | neither |
| VP | 1 | G(0.03) | 64 | 0.0002445 | 0.0002916 | 0.01140 | neither |
| VE | 0 | G(0.3) | 16 | 0.005524 | 0.005524 | 0.009361 | lambda |
| VE | 0 | G(0.3) | 64 | 0.0003574 | 0.0003574 | 0.01626 | neither |
| VE | 0 | G(0.03) | 16 | 0.004781 | 0.004781 | 0.06972 | lambda and t |
| VE | 0 | G(0.03) | 64 | 0.0003086 | 0.0003155 | 0.2699 | t |
| VE | 1 | G(0.3) | 16 | 0.01065 | 0.01065 | 0.1649 | lambda |
| VE | 1 | G(0.3) | 64 | 0.0008460 | 0.0008860 | 0.007907 | neither |
| VE | 1 | G(0.03) | 16 | 0.009805 | 0.01101 | 0.3100 | t |
| VE | 1 | G(0.03) | 64 | 0.0007125 | 0.002286 | 0.3100 | t |
