# Run summary

Generated 2026-12-04 14:18 by analyze_runs.py. Mean ± sd over runs.

## Results per design

| dataset | design | runs | test set | insights | hold up | hold up % | real % | real cols /7 | noise insights | trap | gap on test (pp) |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| songs | two-agent: analyst | 3 | half B | 6.0 ± 0.0 | 5.0 ± 1.0 | 83% ± 17% | 89% ± 10% | 4.7 ± 0.6 | 0.7 ± 0.6 | 0.0 ± 0.0 | 10.7 ± 3.1 |
| songs | two-agent: final | 3 | half B | 5.7 ± 0.6 | 5.0 ± 1.0 | 88% ± 11% | 94% ± 10% | 4.7 ± 0.6 | 0.3 ± 0.6 | 0.0 ± 0.0 | 11.6 ± 3.1 |
| songs | single | 7 | 3,000 fresh songs | 6.3 ± 0.8 | 6.3 ± 0.8 | 100% ± 0% | 100% ± 0% | 5.4 ± 0.5 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.1 ± 0.8 |
| songs | split: analysts | 6 | 3,000 fresh songs | 11.8 ± 0.4 | 10.8 ± 0.4 | 92% ± 5% | 93% ± 6% | 6.5 ± 0.5 | 1.0 ± 0.9 | 0.0 ± 0.0 | 9.3 ± 0.4 |
| songs | split: final | 6 | 3,000 fresh songs | 9.5 ± 0.5 | 9.5 ± 0.5 | 100% ± 0% | 100% ± 0% | 6.0 ± 0.0 | 0.0 ± 0.0 | 0.0 ± 0.0 | 10.7 ± 0.8 |
| vg | two-agent: analyst | 1 | half B | 6.0 | 6.0 | 100% | n/a | n/a | n/a | 0.0 | 9.1 |
| vg | two-agent: final | 1 | half B | 6.0 | 6.0 | 100% | n/a | n/a | n/a | 0.0 | 9.1 |
| vg | single | 6 | 20% of games | 5.8 ± 1.0 | 5.3 ± 1.2 | 91% ± 10% | n/a | n/a | n/a | 0.0 ± 0.0 | 10.5 ± 2.6 |
| vg | split: analysts | 6 | 20% of games | 11.7 ± 0.8 | 11.3 ± 0.8 | 97% ± 4% | n/a | n/a | n/a | 0.0 ± 0.0 | 13.7 ± 2.2 |
| vg | split: final | 6 | 20% of games | 10.3 ± 1.4 | 10.0 ± 1.3 | 97% ± 5% | n/a | n/a | n/a | 0.0 ± 0.0 | 13.9 ± 1.8 |

## How they got there, and how consistent the runs are

| dataset | design | runs | columns used | column overlap | insights CV | shrink (pp) | claim error (pp) | reviewer keep/revise/drop | data issues | cost $ | turns | minutes |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| songs | two-agent: analyst | 3 | 5.3 ± 0.6 | 0.69 | 0% | 3.1 ± 1.2 | 4.6 ± 0.9 | 4.0 / 1.7 / 0.3 | - | 0.017 ± 0.003 | 11.0 ± 1.7 | 2.1 ± 1.0 |
| songs | two-agent: final | 3 | 5.0 ± 1.0 | 0.68 | 10% | 2.6 ± 0.9 | 4.2 ± 0.6 | - | - | 0.017 ± 0.003 | 11.0 ± 1.7 | 2.1 ± 1.0 |
| songs | single | 7 | 5.4 ± 0.5 | 0.90 | 12% | 0.5 ± 0.6 | 1.6 ± 0.4 | - | 3.7 ± 1.3 | 0.015 ± 0.004 | 9.0 ± 2.6 | 1.3 ± 0.4 |
| songs | split: analysts | 6 | 7.5 ± 0.8 | 0.76 | 3% | 2.4 ± 0.6 | 4.5 ± 0.7 | 2.0 / 7.5 / 2.3 | 6.5 ± 2.1 | 0.031 ± 0.003 | 19.8 ± 2.7 | 2.6 ± 0.2 |
| songs | split: final | 6 | 6.0 ± 0.0 | 0.90 | 6% | 2.0 ± 0.5 | 2.8 ± 0.5 | - | 6.5 ± 2.1 | 0.031 ± 0.003 | 19.8 ± 2.7 | 2.6 ± 0.2 |
| vg | two-agent: analyst | 1 | 3.0 | - | - | 1.4 | 1.8 | 4.0 / 2.0 / 0.0 | - | 0.023 | 15.0 | 1.8 |
| vg | two-agent: final | 1 | 3.0 | - | - | 1.5 | 2.3 | - | - | 0.023 | 15.0 | 1.8 |
| vg | single | 6 | 2.5 ± 0.5 | 0.73 | 17% | 0.3 ± 0.9 | 1.8 ± 1.5 | - | 9.5 ± 1.9 | 0.020 ± 0.003 | 10.8 ± 2.4 | 1.7 ± 0.3 |
| vg | split: analysts | 6 | 3.8 ± 0.4 | 0.92 | 7% | -0.7 ± 0.9 | 3.4 ± 0.2 | 4.0 / 6.3 / 1.3 | 11.8 ± 1.9 | 0.034 ± 0.005 | 17.8 ± 2.3 | 2.8 ± 0.4 |
| vg | split: final | 6 | 3.3 ± 0.5 | 0.87 | 13% | -0.4 ± 0.6 | 3.0 ± 0.4 | - | 11.8 ± 1.9 | 0.034 ± 0.005 | 17.8 ± 2.3 | 2.8 ± 0.4 |

*column overlap*: mean Jaccard similarity of the columns used, over pairs of runs (1 = identical). *insights CV*: sd / mean of insights per run. *shrink*: gap on seen data minus gap on test set.

## Run-level regressions: split (final) minus single

| outcome | scope | runs | single | split | difference | 95% CI | p (t, HC3) | p (permutation) |
|:--|:--|--:|--:|--:|--:|--:|--:|--:|
| insights per run | both datasets | 13 + 12 | 6.08 | 9.92 | 3.83 | [2.96, 4.71] | <0.001 | <0.001 |
| insights per run | songs | 7 + 6 | 6.29 | 9.5 | 3.21 | [2.35, 4.08] | <0.001 | <0.001 |
| insights per run | vg | 6 + 6 | 5.83 | 10.33 | 4.5 | [2.82, 6.18] | <0.001 | <0.001 |
| insights that hold up | both datasets | 13 + 12 | 5.85 | 9.75 | 3.91 | [3, 4.83] | <0.001 | <0.001 |
| insights that hold up | songs | 7 + 6 | 6.29 | 9.5 | 3.21 | [2.35, 4.08] | <0.001 | <0.001 |
| insights that hold up | vg | 6 + 6 | 5.33 | 10 | 4.67 | [2.92, 6.41] | <0.001 | <0.001 |
| % that hold up | both datasets | 13 + 12 | 95.8 | 98.5 | 2.9 | [-2.1, 7.8] | 0.200 | 0.200 |
| % that hold up | songs | 7 + 6 | 100 | 100 | 0 | - | - | 1.000 |
| % that hold up | vg | 6 + 6 | 91 | 96.9 | 6 | [-5.2, 17.1] | 0.300 | 0.200 |
| real insights | songs | 7 + 6 | 6.29 | 9.5 | 3.21 | [2.35, 4.08] | <0.001 | <0.001 |
| % real | songs | 7 + 6 | 100 | 100 | 0 | - | - | 1.000 |
| real-effect columns found (of 7) | songs | 7 + 6 | 5.43 | 6 | 0.57 | [0.09, 1.05] | 0.020 | 0.070 |
| distinct columns used | both datasets | 13 + 12 | 4.08 | 4.67 | 0.7 | [0.3, 1.09] | <0.001 | <0.001 |
| distinct columns used | songs | 7 + 6 | 5.43 | 6 | 0.57 | [0.09, 1.05] | 0.020 | 0.070 |
| distinct columns used | vg | 6 + 6 | 2.5 | 3.33 | 0.83 | [0.08, 1.58] | 0.030 | 0.080 |
| mean gap on test set (pp) | both datasets | 13 + 12 | 10.31 | 12.3 | 1.93 | [0.33, 3.53] | 0.020 | 0.010 |
| mean gap on test set (pp) | songs | 7 + 6 | 10.1 | 10.7 | 0.59 | [-0.49, 1.67] | 0.250 | 0.210 |
| mean gap on test set (pp) | vg | 6 + 6 | 10.55 | 13.91 | 3.37 | [0.16, 6.57] | 0.040 | 0.030 |
| mean gap shrinkage seen->test (pp) | both datasets | 13 + 12 | 0.37 | 0.83 | 0.5 | [-0.27, 1.28] | 0.190 | 0.170 |
| mean gap shrinkage seen->test (pp) | songs | 7 + 6 | 0.47 | 2.03 | 1.56 | [0.79, 2.33] | <0.001 | <0.001 |
| mean gap shrinkage seen->test (pp) | vg | 6 + 6 | 0.26 | -0.37 | -0.63 | [-1.7, 0.43] | 0.220 | 0.190 |
| mean \|claimed - test gap\| (pp) | both datasets | 13 + 12 | 1.68 | 2.89 | 1.2 | [0.48, 1.91] | <0.001 | <0.001 |
| mean \|claimed - test gap\| (pp) | songs | 7 + 6 | 1.59 | 2.79 | 1.2 | [0.6, 1.8] | <0.001 | <0.001 |
| mean \|claimed - test gap\| (pp) | vg | 6 + 6 | 1.78 | 2.98 | 1.2 | [-0.35, 2.74] | 0.110 | 0.090 |
| data issues reported | both datasets | 13 + 12 | 6.38 | 9.17 | 2.57 | [0.99, 4.15] | <0.001 | <0.001 |
| data issues reported | songs | 7 + 6 | 3.71 | 6.5 | 2.79 | [0.45, 5.12] | 0.020 | 0.030 |
| data issues reported | vg | 6 + 6 | 9.5 | 11.83 | 2.33 | [-0.35, 5.02] | 0.080 | 0.080 |
| cost per run ($) | both datasets | 13 + 12 | 0.0173 | 0.0326 | 0.0151 | [0.0119, 0.0184] | <0.001 | <0.001 |
| cost per run ($) | songs | 7 + 6 | 0.0146 | 0.0308 | 0.0162 | [0.012, 0.0204] | <0.001 | <0.001 |
| cost per run ($) | vg | 6 + 6 | 0.0204 | 0.0344 | 0.014 | [0.0081, 0.0199] | <0.001 | 0.002 |
| agent turns per run | both datasets | 13 + 12 | 9.85 | 18.83 | 8.99 | [6.62, 11.36] | <0.001 | <0.001 |
| agent turns per run | songs | 7 + 6 | 9 | 19.83 | 10.83 | [7.26, 14.41] | <0.001 | <0.001 |
| agent turns per run | vg | 6 + 6 | 10.83 | 17.83 | 7 | [3.68, 10.32] | <0.001 | <0.001 |
| minutes per run | both datasets | 13 + 12 | 1.49 | 2.66 | 1.15 | [0.86, 1.44] | <0.001 | <0.001 |
| minutes per run | songs | 7 + 6 | 1.28 | 2.55 | 1.27 | [0.85, 1.69] | <0.001 | <0.001 |
| minutes per run | vg | 6 + 6 | 1.74 | 2.76 | 1.02 | [0.54, 1.5] | <0.001 | <0.001 |
