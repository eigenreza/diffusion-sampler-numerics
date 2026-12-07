# The closed-form grid with the scale from the covariance on held-out mixtures, against usual schedules

First order exponential step in data form. The targets are mixtures of two equal components with component widths 0.2 and 0.02. The error is the largest trusted weak error over the test functions. Each entry is the largest ratio of that error on the closed-form grid to that on the schedule. It is taken over the forward processes, the component widths and the budgets from 8 to 256. The verdict is gain when the largest ratio to L is below 0.8. Us is the grid uniform in time, L the grid uniform in lambda and K the polynomial grid in the noise-to-signal ratio with exponent 7.

| eta | largest ratio to L | verdict | largest ratio to K | largest ratio to Us |
|---|---|---|---|---|
| 0 | 0.52 | gain | 0.56 | 0.78 |
| 0.5 | 0.74 | gain | 0.77 | 0.75 |
| 1 | 3.47 | no gain | 2.72 | 0.76 |
