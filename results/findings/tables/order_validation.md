# Validation of the integrators on problems with known solutions

A check passes when the observed order is at least the classical order minus 0.2. The last two columns give the smallest and the largest difference between the observed and the classical order among the checks that passed.

| part | passed | failed | not assessed | smallest difference | largest difference |
|---|---|---|---|---|---|
| V1, linear equation, exact moments | 64 | 0 | 32 | -0.088 | +0.031 |
| V2, mixture, largest weak error over the test functions | 48 | 0 | 0 | -0.189 | +0.338 |
| V3, strong error on coupled paths, eta = 1 | 48 | 0 | 0 | -0.079 | +0.089 |
