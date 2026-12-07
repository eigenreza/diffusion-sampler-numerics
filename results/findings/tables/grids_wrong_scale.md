# The closed-form grid built for a wrong width of the data

First order exponential step in data form. The grid is built for the width of the data times the factor in the first column and used on the data. The second column is the range of the Kullback-Leibler divergence on this grid, divided by that on the grid built for the right width. The next columns give the largest ratio of the divergence on this grid to that on the grid L, uniform in lambda. Ranges and largest values are taken over the forward processes, 6 Gaussian targets with one scale and the budgets from 8 to 1024. The count is the number of cases with a smaller divergence than on grid L. The verdict is gain when the largest ratio to L is below 0.8 for the divergence and for the Wasserstein-2 distance.

| factor | ratio to the right width | largest ratio to L, eta = 0 | largest ratio to L, eta = 0.5 | largest ratio to L, eta = 1 | below L in | verdict |
|---|---|---|---|---|---|---|
| 0.1 | 1.01 to 545 | 5.01 | 9.49 | 75.57 | 112 of 288 | no gain |
| 0.25 | 1.01 to 19.00 | 1.05 | 1.29 | 2.64 | 196 of 288 | no gain |
| 0.5 | 1.00 to 2.51 | 0.41 | 0.42 | 0.53 | 288 of 288 | gain |
| 1 | 1 | 0.27 | 0.24 | 0.22 | 288 of 288 | gain |
| 2 | 1.04 to 1.80 | 0.41 | 0.33 | 0.27 | 288 of 288 | gain |
| 4 | 1.40 to 5.92 | 1.14 | 1.01 | 0.89 | 269 of 288 | no gain |
| 10 | 4.31 to 35.87 | 6.00 | 5.71 | 5.08 | 26 of 288 | no gain |
