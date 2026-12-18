# E068 — click correlation of E065 on new seeds 324–336 (exact density matrix, L = 12)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `9bd29e1`
(`tools/autoresearch_E068.py`; E065 code unchanged, statistics frozen before the run). Figure-only fix after the
run (axis range and legend place, no statistic touched): `8f6209d`. Data:
`MBC_density_matrix/data/chain_clicks/E068_W{0,10,5}.pkl` (local). Printed output: `E068_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 17:05:22; 39 realizations exported (N11, W = 0, 10, 5, seeds 324–336) by 17:05:26.
- Four jobs timed at once at 17:06: 31.9 s wall, so W = 0 and 10 take about 3.7 min and W = 5 about 2.1 min.
- Runner commit 17:06:28. Runs: W = 0, 10 took 218 s; W = 5 took 138 s; finished 17:12:25.

## Setup

E065 unchanged: L = 12, T = 200 µs, non-selective chain to cycle m − 1, X read-out branches at m, then each
branch is carried non-selectively. C(l; m) = P(+ at m + l | + at m) − P(+ at m + l | − at m), l = 1…4,
m = 1, 10, 30. Seeds 324–336 were never used for E065. W = 0, 10 and (time left) 5.

Checks: mixture identity, worst 1.1e-16; branch weights sum to 1, worst 1.1e-14.

## Results

**Fixed statistics, m = 10:**

| statistic | value |
|---|---|
| n_a: C(1; 10) larger at W = 10 than at W = 0 | **11 of 13** (not in 331, 333) |
| n_b: C(4)/C(1) larger at W = 10 than at W = 0 | **13 of 13** (all 13 have C(1; 10) > 0 at both W) |
| n_c: C(1; 10) > 0 | **13 of 13** at W = 0, 5 and 10 |

At m = 30: n_a = 11 of 13, n_b = 13 of 13, n_c = 13 of 13 at every W.

**Medians (m = 10):**

| W | C(1; 10) | C(4)/C(1) | N3 (range) |
|---|---|---|---|
| 0 | 0.057 | 0.36 | 3 218 (864–21 477) |
| 5 | 0.073 | 0.45 | 2 237 (195–7 642) |
| 10 | 0.083 | 0.72 | 1 826 (82–10 408) |

**Per seed, m = 10:**

| seed | C(1) W 0 | W 5 | W 10 | C(4)/C(1) W 0 | W 5 | W 10 | N3 W 0 | N3 W 10 | p₊ W 10 |
|---|---|---|---|---|---|---|---|---|---|
| 324 | 0.057 | 0.073 | 0.080 | 0.35 | 0.43 | 0.58 | 3 218 | 1 736 | 0.159 |
| 325 | 0.088 | 0.095 | 0.097 | 0.63 | 0.67 | 0.72 | 1 222 | 1 011 | 0.300 |
| 326 | 0.039 | 0.048 | 0.055 | 0.40 | 0.66 | 0.76 | 9 521 | 5 493 | 0.050 |
| 327 | 0.023 | 0.042 | 0.095 | 0.35 | 0.41 | 0.56 | 17 753 | 1 010 | 0.362 |
| 328 | 0.047 | 0.057 | 0.071 | 0.36 | 0.44 | 0.72 | 4 720 | 2 312 | 0.135 |
| 329 | 0.062 | 0.092 | 0.127 | 0.45 | 0.55 | 0.68 | 2 504 | 640 | 0.242 |
| 330 | 0.102 | 0.210 | 0.315 | 0.66 | 0.77 | 0.86 | 864 | 82 | 0.476 |
| 331 | 0.044 | 0.045 | 0.040 | 0.21 | 0.32 | 0.43 | 7 758 | 10 408 | 0.039 |
| 332 | 0.047 | 0.053 | 0.060 | 0.72 | 0.76 | 0.88 | 4 737 | 3 255 | 0.122 |
| 333 | 0.077 | 0.069 | 0.065 | 0.24 | 0.30 | 0.38 | 2 666 | 4 104 | 0.054 |
| 334 | 0.022 | 0.073 | 0.083 | 0.30 | 0.36 | 0.59 | 21 477 | 2 007 | 0.097 |
| 335 | 0.077 | 0.099 | 0.126 | 0.50 | 0.65 | 0.84 | 1 937 | 839 | 0.135 |
| 336 | 0.065 | 0.081 | 0.091 | 0.28 | 0.45 | 0.72 | 2 837 | 1 826 | 0.090 |

**W = 5** (time left, not a fixed statistic): C(1; 10) at W = 5 lies between W = 0 and W = 10 in 12 of 13 seeds.
The exception is 331, where all three are within 0.005. C(4)/C(1) rises from W = 0 to 5 to 10 in all 13.

**The two exceptions to n_a** (331, 333) have small p₊ at W = 10: 331 the smallest (0.039), 333 the third smallest (0.054; 326 has 0.050). In both,
C(1; 10) is a little *smaller* at W = 10 (0.040 vs 0.044; 0.065 vs 0.077), yet the ratio C(4)/C(1) is still larger.

## Figure

`autoresearch/figures/E068_click_new_seeds.png`: C(1; 10) and C(4)/C(1), W = 10 against W = 0, one point per seed.
Old seeds 309–318 (E065) are grey, new seeds 324–336 crimson; the diagonal is dashed.

## Comparison with the dispatcher's prediction (E068p)

Written after the table was committed (`b52136e`, 17:13:10; one rank statement corrected in `5eb93e5`, no
number changed). Prediction: `results.tsv` row E068p.

| line | predicted | found | verdict |
|---|---|---|---|
| (a) C(1; 10) larger at W = 10 than at W = 0 | ≥ 10 of 13 | 11 of 13 | holds (one above the bar) |
| (b) C(4)/C(1) larger at W = 10 | ≥ 10 of 13 | 13 of 13 | holds |
| (c) C(1; 10) > 0 at both W | 13 of 13 | 13 of 13 (also at W = 5) | holds |
| wrong if (a) or (b) < 10, or any C(1; 10) ≤ 0 | — | not met | **keep** |

**Old and new seeds together** (309–318 from E065 plus 324–336): n_a = 21 of 23, n_b = 23 of 23, n_c = 23 of 23 at
both W.

**What does not fit, or needs care:**
- n_a has two exceptions, 331 and 333, both with small p₊ (0.039, 0.054 at W = 10). There C(1; 10) is a little
  smaller at W = 10. The persistence C(4)/C(1) is the cleaner separator: 23 of 23, with no exception.
- The W = 10 values spread widely: C(1; 10) from 0.040 to 0.315 (330), and N3 from 82 to 10 400. A trajectory run
  would see the effect in a few seeds with a few hundred click pairs, but needs thousands in most. The W = 0
  medians need about 3 000.
- W = 5 sits between W = 0 and W = 10 in 12 of 13 (C(1)) and 13 of 13 (C(4)/C(1)). This was not part of the
  prediction.
