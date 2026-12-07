# Step-size control against fixed grids, Heun's method, eta = 0

Entries are the error of the grid divided by the error of the numerically optimized fixed grid at the same budget. The controlled runs may use fewer evaluations than the budget.

| process | target | measure | grid | N = 8 | N = 16 | N = 32 | N = 64 |
|---|---|---|---|---|---|---|---|
| vp | G(0.3) | kl | Us | 1.34e+27 | 2.76e+30 | 2.59e+24 | 4.95e+24 |
| vp | G(0.3) | kl | L | 2.45e+26 | 1.47e+30 | 8.99e+23 | 1.36e+24 |
| vp | G(0.3) | kl | K | 4.93e+27 | 2.14e+30 | 2.37e+24 | 4e+24 |
| vp | G(0.3) | kl | law | 9.1e+27 | 3.1e+31 | 3.47e+25 | 1.09e+26 |
| vp | G(0.3) | kl | controlled (spread) | 2.25e+28 | 9.31e+30 | 2.78e+23 | 1.08e+23 |
| vp | G(0.3) | kl | controlled (absolute) | 8.44e+27 | 4.35e+30 | 4.63e+23 | 5.01e+23 |
| vp | G(0.3) | w2 | Us | 3.19e+11 | 8.88e+14 | 5.65e+12 | 2.45e+12 |
| vp | G(0.3) | w2 | L | 1.7e+11 | 8.17e+14 | 4.39e+12 | 1.69e+12 |
| vp | G(0.3) | w2 | K | 4.51e+11 | 1e+15 | 6.91e+12 | 2.74e+12 |
| vp | G(0.3) | w2 | law | 8.78e+11 | 3.09e+15 | 2.37e+13 | 1.43e+13 |
| vp | G(0.3) | w2 | controlled (spread) | 1.55e+12 | 2.08e+15 | 2.44e+12 | 4.78e+11 |
| vp | G(0.3) | w2 | controlled (absolute) | 9.72e+11 | 1.27e+15 | 2.96e+12 | 8.76e+11 |
| vp | G(0.2) | kl | Us | 6.68e+26 | 2.23e+27 | 2.87e+26 | 4.53e+24 |
| vp | G(0.2) | kl | L | 2.79e+26 | 6.22e+26 | 3.36e+25 | 3.7e+23 |
| vp | G(0.2) | kl | K | 9.09e+26 | 8.2e+26 | 9.37e+25 | 1.2e+24 |
| vp | G(0.2) | kl | law | 5.87e+27 | 3.47e+28 | 2.83e+27 | 6.03e+25 |
| vp | G(0.2) | kl | controlled (spread) | 3.34e+27 | 1.71e+28 | 1.12e+25 | 4.07e+22 |
| vp | G(0.2) | kl | controlled (absolute) | 2.02e+27 | 1.02e+27 | 2.61e+25 | 2.81e+23 |
| vp | G(0.2) | w2 | Us | 2.42e+12 | 6.14e+12 | 1.12e+12 | 1.23e+13 |
| vp | G(0.2) | w2 | L | 1.89e+12 | 3.89e+12 | 5.17e+11 | 4.77e+12 |
| vp | G(0.2) | w2 | K | 1.99e+12 | 4.75e+12 | 8.52e+11 | 8.07e+12 |
| vp | G(0.2) | w2 | law | 8.59e+12 | 2.07e+13 | 3.86e+12 | 5.42e+13 |
| vp | G(0.2) | w2 | controlled (spread) | 6.27e+12 | 2e+13 | 3e+11 | 1.56e+12 |
| vp | G(0.2) | w2 | controlled (absolute) | 4.96e+12 | 4.68e+12 | 4.11e+11 | 3.36e+12 |
| vp | G(0.05) | kl | Us | 8.72e+24 | 5.85e+25 | 1.16e+30 | 1.4e+27 |
| vp | G(0.05) | kl | L | 4.28e+24 | 2.27e+24 | 4.54e+27 | 1.57e+24 |
| vp | G(0.05) | kl | K | 2.78e+23 | 1.19e+25 | 1.78e+28 | 6.38e+24 |
| vp | G(0.05) | kl | law | 4.89e+26 | 2.36e+27 | 6.91e+30 | 1.22e+28 |
| vp | G(0.05) | kl | controlled (spread) | 5.48e+24 | 1.35e+26 | 2.45e+27 | 4.34e+23 |
| vp | G(0.05) | kl | controlled (absolute) | 1.68e+27 | 5.4e+25 | 1.82e+28 | 1.33e+25 |
| vp | G(0.05) | w2 | Us | 8.04e+12 | 4.12e+13 | 5.99e+13 | 5.2e+14 |
| vp | G(0.05) | w2 | L | 5.46e+12 | 7.87e+12 | 4.54e+12 | 2.32e+13 |
| vp | G(0.05) | w2 | K | 1.37e+12 | 1.9e+13 | 9.21e+12 | 4.49e+13 |
| vp | G(0.05) | w2 | law | 6.01e+13 | 2.77e+14 | 1.76e+14 | 1.4e+15 |
| vp | G(0.05) | w2 | controlled (spread) | 5.89e+12 | 6.77e+13 | 3.39e+12 | 1.17e+13 |
| vp | G(0.05) | w2 | controlled (absolute) | 1.12e+14 | 4.14e+13 | 7.62e+12 | 5.09e+13 |
| vp | G(0.03) | kl | Us | 2.51e+24 | 5.39e+28 | 2.55e+28 | 2.67e+30 |
| vp | G(0.03) | kl | L | 1.12e+23 | 3.83e+26 | 5.77e+25 | 1.49e+27 |
| vp | G(0.03) | kl | K | 1.15e+23 | 2.89e+27 | 2.23e+26 | 5.06e+27 |
| vp | G(0.03) | kl | law | 3.57e+25 | 1.86e+30 | 6.2e+29 | 1.16e+31 |
| vp | G(0.03) | kl | controlled (spread) | 1.64e+24 | 7.97e+27 | 2.98e+25 | 4.13e+26 |
| vp | G(0.03) | kl | controlled (absolute) | 4.36e+26 | 2.53e+28 | 3.73e+26 | 2.15e+28 |
| vp | G(0.03) | w2 | Us | 2.93e+13 | 2.59e+14 | 1.06e+13 | 5.37e+15 |
| vp | G(0.03) | w2 | L | 6.03e+12 | 1.91e+13 | 5.39e+11 | 1.58e+14 |
| vp | G(0.03) | w2 | K | 6.31e+12 | 5.59e+13 | 1.12e+12 | 2.98e+14 |
| vp | G(0.03) | w2 | law | 1.11e+14 | 1.5e+15 | 5.67e+13 | 1.4e+16 |
| vp | G(0.03) | w2 | controlled (spread) | 2.38e+13 | 9.29e+13 | 4.08e+11 | 8.36e+13 |
| vp | G(0.03) | w2 | controlled (absolute) | 3.89e+14 | 1.74e+14 | 1.17e+12 | 4.66e+14 |
| vp | G(0.02) | kl | Us | 2.61e+24 | 8.97e+26 | 1.12e+28 | 5.21e+28 |
| vp | G(0.02) | kl | L | 1.24e+22 | 1.01e+24 | 1.3e+25 | 5.29e+25 |
| vp | G(0.02) | kl | K | 1.37e+23 | 7.69e+24 | 4.74e+25 | 1.45e+26 |
| vp | G(0.02) | kl | law | 1.37e+25 | 1.33e+28 | 3.92e+29 | 1.15e+30 |
| vp | G(0.02) | kl | controlled (spread) | 1.73e+24 | 7.86e+25 | 5.51e+24 | 1.05e+25 |
| vp | G(0.02) | kl | controlled (absolute) | 1.73e+24 | 6.44e+25 | 4.53e+25 | 4.46e+26 |
| vp | G(0.02) | w2 | Us | 5.88e+15 | 5.35e+12 | 7.58e+13 | 5.75e+13 |
| vp | G(0.02) | w2 | L | 3.93e+14 | 1.52e+11 | 2.33e+12 | 1.94e+12 |
| vp | G(0.02) | w2 | K | 1.35e+15 | 4.48e+11 | 4.79e+12 | 3.46e+12 |
| vp | G(0.02) | w2 | law | 1.35e+16 | 2.05e+13 | 4.38e+14 | 3.02e+14 |
| vp | G(0.02) | w2 | controlled (spread) | 4.81e+15 | 1.58e+12 | 1.66e+12 | 9.46e+11 |
| vp | G(0.02) | w2 | controlled (absolute) | 4.81e+15 | 1.41e+12 | 4.32e+12 | 4.85e+12 |
| vp | G(0.005) | kl | Us | 1.03e+30 | 3.56e+30 | 7.51e+04 | 5.98e+04 |
| vp | G(0.005) | kl | L | 9.65e+26 | 2.08e+26 | 6.29 | 5.84 |
| vp | G(0.005) | kl | K | 6.13e+28 | 8.48e+26 | 99 | 61.2 |
| vp | G(0.005) | kl | law | 6.97e+29 | 6.4e+30 | 3.3e+05 | 2.99e+05 |
| vp | G(0.005) | kl | controlled (spread) | 6.92e+29 | 1.02e+28 | 11.6 | 5.05 |
| vp | G(0.005) | kl | controlled (absolute) | 6.92e+29 | 3.18e+28 | 4.37 | 639 |
| vp | G(0.005) | w2 | Us | 1.74e+18 | 5.61e+16 | 382 | 315 |
| vp | G(0.005) | w2 | L | 5.24e+16 | 2.46e+14 | 2.59 | 2.54 |
| vp | G(0.005) | w2 | K | 4.24e+17 | 8.58e+14 | 8.67 | 7.83 |
| vp | G(0.005) | w2 | law | 1.43e+18 | 7.51e+16 | 806 | 743 |
| vp | G(0.005) | w2 | controlled (spread) | 1.42e+18 | 2.95e+15 | 3.45 | 2.32 |
| vp | G(0.005) | w2 | controlled (absolute) | 1.42e+18 | 5.19e+15 | 2.7 | 23.5 |
| ve | G(0.3) | kl | Us | 5.24e+03 | 4.12e+04 | 2.12e+05 | 8.51e+05 |
| ve | G(0.3) | kl | L | 26.6 | 27.5 | 27.3 | 26.4 |
| ve | G(0.3) | kl | K | 30.1 | 32.4 | 34.3 | 34.6 |
| ve | G(0.3) | kl | law | 360 | 265 | 118 | 45.3 |
| ve | G(0.3) | kl | controlled (spread) | 413 | 80.5 | 16.8 | 6.16 |
| ve | G(0.3) | kl | controlled (absolute) | 413 | 92.8 | 30.3 | 4.46 |
| ve | G(0.3) | w2 | Us | 95.1 | 271 | 595 | 1.13e+03 |
| ve | G(0.3) | w2 | L | 5.77 | 5.44 | 5.27 | 5.15 |
| ve | G(0.3) | w2 | K | 6.17 | 5.91 | 5.92 | 5.9 |
| ve | G(0.3) | w2 | law | 23.5 | 18 | 11.1 | 6.75 |
| ve | G(0.3) | w2 | controlled (spread) | 25.3 | 9.54 | 4.12 | 2.48 |
| ve | G(0.3) | w2 | controlled (absolute) | 25.3 | 10.3 | 5.55 | 2.11 |
| ve | G(0.2) | kl | Us | 1.03e+04 | 8.66e+04 | 4.66e+05 | 2.01e+06 |
| ve | G(0.2) | kl | L | 17 | 25.4 | 25.9 | 25.4 |
| ve | G(0.2) | kl | K | 30.6 | 38.6 | 41.7 | 42.2 |
| ve | G(0.2) | kl | law | 668 | 504 | 231 | 84.1 |
| ve | G(0.2) | kl | controlled (spread) | 818 | 342 | 14.8 | 5.46 |
| ve | G(0.2) | kl | controlled (absolute) | 818 | 111 | 30.3 | 4.48 |
| ve | G(0.2) | w2 | Us | 134 | 398 | 904 | 1.8e+03 |
| ve | G(0.2) | w2 | L | 4.54 | 5.22 | 5.13 | 5.05 |
| ve | G(0.2) | w2 | K | 6.25 | 6.49 | 6.53 | 6.51 |
| ve | G(0.2) | w2 | law | 32.7 | 25.6 | 15.6 | 9.21 |
| ve | G(0.2) | w2 | controlled (spread) | 36.3 | 20.7 | 3.87 | 2.34 |
| ve | G(0.2) | w2 | controlled (absolute) | 36.3 | 11.3 | 5.56 | 2.12 |
| ve | G(0.05) | kl | Us | 1.11e+05 | 1.14e+06 | 6.77e+06 | 3.25e+07 |
| ve | G(0.05) | kl | L | 18.3 | 20.8 | 22.9 | 23.4 |
| ve | G(0.05) | kl | K | 13.1 | 79.4 | 85.3 | 88.7 |
| ve | G(0.05) | kl | law | 5.92e+03 | 4.63e+03 | 2.37e+03 | 862 |
| ve | G(0.05) | kl | controlled (spread) | 29.1 | 328 | 10.6 | 6.02 |
| ve | G(0.05) | kl | controlled (absolute) | 8.9e+03 | 258 | 29.5 | 4.07 |
| ve | G(0.05) | w2 | Us | 443 | 1.48e+03 | 3.6e+03 | 7.78e+03 |
| ve | G(0.05) | w2 | L | 4.76 | 4.72 | 4.83 | 4.85 |
| ve | G(0.05) | w2 | K | 3.97 | 9.53 | 9.4 | 9.46 |
| ve | G(0.05) | w2 | law | 101 | 85.7 | 52.9 | 29.8 |
| ve | G(0.05) | w2 | controlled (spread) | 6.12 | 20.4 | 3.28 | 2.46 |
| ve | G(0.05) | w2 | controlled (absolute) | 124 | 17.9 | 5.48 | 2.02 |
| ve | G(0.03) | kl | Us | 2.73e+05 | 2.98e+06 | 1.84e+07 | 9.01e+07 |
| ve | G(0.03) | kl | L | 17.1 | 20.5 | 22.5 | 23.4 |
| ve | G(0.03) | kl | K | 21.3 | 103 | 115 | 120 |
| ve | G(0.03) | kl | law | 1.3e+04 | 1.04e+04 | 5.42e+03 | 2.06e+03 |
| ve | G(0.03) | kl | controlled (spread) | 68.6 | 859 | 8.73 | 5.69 |
| ve | G(0.03) | kl | controlled (absolute) | 68.6 | 858 | 29 | 4.29 |
| ve | G(0.03) | w2 | Us | 692 | 2.4e+03 | 5.98e+03 | 1.31e+04 |
| ve | G(0.03) | w2 | L | 4.6 | 4.69 | 4.79 | 4.85 |
| ve | G(0.03) | w2 | K | 5.18 | 11 | 11 | 11 |
| ve | G(0.03) | w2 | law | 150 | 132 | 82.5 | 46.3 |
| ve | G(0.03) | w2 | controlled (spread) | 9.76 | 34.5 | 2.97 | 2.39 |
| ve | G(0.03) | w2 | controlled (absolute) | 9.76 | 34.5 | 5.44 | 2.07 |
| ve | G(0.02) | kl | Us | 5.62e+05 | 6.49e+06 | 4.11e+07 | 2.05e+08 |
| ve | G(0.02) | kl | L | 12.4 | 19.3 | 22.8 | 24 |
| ve | G(0.02) | kl | K | 40 | 100 | 147 | 157 |
| ve | G(0.02) | kl | law | 2.38e+04 | 1.94e+04 | 1.02e+04 | 4.02e+03 |
| ve | G(0.02) | kl | controlled (spread) | 144 | 2.01e+03 | 14.3 | 7.37 |
| ve | G(0.02) | kl | controlled (absolute) | 144 | 2.01e+03 | 22.7 | 5.73 |
| ve | G(0.02) | w2 | Us | 992 | 3.55e+03 | 8.98e+03 | 1.99e+04 |
| ve | G(0.02) | w2 | L | 3.86 | 4.55 | 4.81 | 4.91 |
| ve | G(0.02) | w2 | K | 7.3 | 10.8 | 12.4 | 12.6 |
| ve | G(0.02) | w2 | law | 202 | 183 | 116 | 65.3 |
| ve | G(0.02) | w2 | controlled (spread) | 14.5 | 54.7 | 3.8 | 2.72 |
| ve | G(0.02) | w2 | controlled (absolute) | 14.5 | 54.7 | 4.8 | 2.39 |
| ve | G(0.005) | kl | Us | 6.98e+06 | 1.01e+08 | 7.13e+08 | 3.75e+09 |
| ve | G(0.005) | kl | L | 14 | 28 | 36.4 | 40.2 |
| ve | G(0.005) | kl | K | 496 | 503 | 543 | 601 |
| ve | G(0.005) | kl | law | 1.26e+05 | 1.2e+05 | 6.55e+04 | 2.88e+04 |
| ve | G(0.005) | kl | controlled (spread) | 1.86e+03 | 474 | 10 | 5.38 |
| ve | G(0.005) | kl | controlled (absolute) | 1.86e+03 | 1.55e+03 | 22.6 | 7.8 |
| ve | G(0.005) | w2 | Us | 3.51e+03 | 1.41e+04 | 3.76e+04 | 8.62e+04 |
| ve | G(0.005) | w2 | L | 4.11 | 5.48 | 6.09 | 6.36 |
| ve | G(0.005) | w2 | K | 28 | 25.4 | 24.2 | 24.7 |
| ve | G(0.005) | w2 | law | 471 | 471 | 313 | 179 |
| ve | G(0.005) | w2 | controlled (spread) | 55.5 | 24.6 | 3.17 | 2.32 |
| ve | G(0.005) | w2 | controlled (absolute) | 55.5 | 46.9 | 4.78 | 2.79 |

## Evaluations used by the controlled runs

| process | target | measure | scale | N = 8 | N = 16 | N = 32 | N = 64 |
|---|---|---|---|---|---|---|---|
| vp | G(0.3) | kl | spread | 6 (0 rejected) | 16 (4 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.3) | kl | absolute | 6 (0 rejected) | 16 (2 rejected) | 31 (5 rejected) | 63 (7 rejected) |
| vp | G(0.3) | w2 | spread | 6 (0 rejected) | 16 (4 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.3) | w2 | absolute | 6 (0 rejected) | 16 (2 rejected) | 31 (5 rejected) | 63 (7 rejected) |
| vp | G(0.2) | kl | spread | 4 (0 rejected) | 15 (5 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.2) | kl | absolute | 6 (0 rejected) | 15 (3 rejected) | 31 (5 rejected) | 63 (7 rejected) |
| vp | G(0.2) | w2 | spread | 4 (0 rejected) | 15 (5 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.2) | w2 | absolute | 6 (0 rejected) | 15 (3 rejected) | 31 (5 rejected) | 63 (7 rejected) |
| vp | G(0.05) | kl | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.05) | kl | absolute | 4 (0 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.05) | w2 | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.05) | w2 | absolute | 4 (0 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.03) | kl | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.03) | kl | absolute | 4 (0 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.03) | w2 | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.03) | w2 | absolute | 4 (0 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.02) | kl | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.02) | kl | absolute | 7 (1 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.02) | w2 | spread | 7 (1 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (8 rejected) |
| vp | G(0.02) | w2 | absolute | 7 (1 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.005) | kl | spread | 7 (1 rejected) | 16 (4 rejected) | 30 (6 rejected) | 63 (11 rejected) |
| vp | G(0.005) | kl | absolute | 7 (1 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| vp | G(0.005) | w2 | spread | 7 (1 rejected) | 16 (4 rejected) | 30 (6 rejected) | 63 (11 rejected) |
| vp | G(0.005) | w2 | absolute | 7 (1 rejected) | 15 (3 rejected) | 32 (6 rejected) | 63 (7 rejected) |
| ve | G(0.3) | kl | spread | 4 (0 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (10 rejected) |
| ve | G(0.3) | kl | absolute | 4 (0 rejected) | 15 (3 rejected) | 31 (7 rejected) | 63 (9 rejected) |
| ve | G(0.3) | w2 | spread | 4 (0 rejected) | 16 (4 rejected) | 32 (6 rejected) | 64 (10 rejected) |
| ve | G(0.3) | w2 | absolute | 4 (0 rejected) | 15 (3 rejected) | 31 (7 rejected) | 63 (9 rejected) |
| ve | G(0.2) | kl | spread | 4 (0 rejected) | 16 (6 rejected) | 32 (6 rejected) | 64 (10 rejected) |
| ve | G(0.2) | kl | absolute | 4 (0 rejected) | 15 (3 rejected) | 31 (7 rejected) | 64 (10 rejected) |
| ve | G(0.2) | w2 | spread | 4 (0 rejected) | 16 (6 rejected) | 32 (6 rejected) | 64 (10 rejected) |
| ve | G(0.2) | w2 | absolute | 4 (0 rejected) | 15 (3 rejected) | 31 (7 rejected) | 64 (10 rejected) |
| ve | G(0.05) | kl | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (6 rejected) | 63 (11 rejected) |
| ve | G(0.05) | kl | absolute | 4 (0 rejected) | 16 (4 rejected) | 31 (7 rejected) | 63 (9 rejected) |
| ve | G(0.05) | w2 | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (6 rejected) | 63 (11 rejected) |
| ve | G(0.05) | w2 | absolute | 4 (0 rejected) | 16 (4 rejected) | 31 (7 rejected) | 63 (9 rejected) |
| ve | G(0.03) | kl | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (6 rejected) | 63 (11 rejected) |
| ve | G(0.03) | kl | absolute | 7 (1 rejected) | 16 (4 rejected) | 31 (7 rejected) | 64 (10 rejected) |
| ve | G(0.03) | w2 | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (6 rejected) | 63 (11 rejected) |
| ve | G(0.03) | w2 | absolute | 7 (1 rejected) | 16 (4 rejected) | 31 (7 rejected) | 64 (10 rejected) |
| ve | G(0.02) | kl | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (11 rejected) |
| ve | G(0.02) | kl | absolute | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (11 rejected) |
| ve | G(0.02) | w2 | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (11 rejected) |
| ve | G(0.02) | w2 | absolute | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (11 rejected) |
| ve | G(0.005) | kl | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (13 rejected) |
| ve | G(0.005) | kl | absolute | 7 (1 rejected) | 16 (4 rejected) | 32 (8 rejected) | 63 (13 rejected) |
| ve | G(0.005) | w2 | spread | 7 (1 rejected) | 13 (3 rejected) | 32 (8 rejected) | 63 (13 rejected) |
| ve | G(0.005) | w2 | absolute | 7 (1 rejected) | 16 (4 rejected) | 32 (8 rejected) | 63 (13 rejected) |

## M-narrow: largest trusted weak error over eight test functions

| process | grid | N = 16 | N = 32 | N = 64 |
|---|---|---|---|---|
| vp | Us | 0.483 | 0.357 | 0.0509 |
| vp | L | 0.0408 | 0.00786 | 0.00204 |
| vp | K | 0.0782 | 0.0146 | n/a |
| vp | law (mixture width) | 0.365 | 0.0464 | 0.00484 |
| vp | law (narrow component) | 0.653 | 0.513 | 0.186 |
| vp | controlled (spread) | 0.386 | 0.00383 | 0.000661 |
| vp | controlled (absolute) | 0.493 | 0.00388 | 0.000677 |
| ve | Us | 24.8 | 6.05 | 1.4 |
| ve | L | 0.384 | 0.0673 | 0.0147 |
| ve | K | 0.298 | 0.0521 | 0.0115 |
| ve | law (mixture width) | 0.302 | n/a | 0.00681 |
| ve | law (narrow component) | 1.61e+03 | 1.65e+03 | 2.97e+03 |
| ve | controlled (spread) | 1.28 | 0.0362 | 0.00657 |
| ve | controlled (absolute) | 0.527 | 0.0342 | 0.00486 |
