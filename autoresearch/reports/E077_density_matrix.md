# E077 — click persistence at L = 14, cycle 10 only, seeds 312 and 313 (exact density matrix)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `70d0b2a` (`tools/autoresearch_E077.py`).
E071's job is unchanged; the only change is the module constant `autoresearch_E065.M_LIST = (10,)`, set in the worker
the same way E071 sets `N_P1`. Data: `MBC_density_matrix/data/chain_clicks/E077_N13.pkl` (local). Printed output:
`E077_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 18:17:26; runner committed 18:17:54.
- Timing and the L = 12 check ran in parallel, 18:17:55–18:19:30 (95 s).
- L = 14 round, four jobs at once: 18:19:35–18:30:10, wall 634 s (632–634 s per job). Report 18:30:16.

## Setup and checks

- T = 200 µs, 4.0 MHz drive, non-selective chain from the maximally mixed bath, to cycle 14.
- The two branches are taken at m = 10; lags 1–4; P = C(4; 10)/C(1; 10).
- L = 14 (13 P1), seeds 312 and 313, W = 0 and 10.
- **The m = 10-only path reproduces E071.** An L = 12 job (313, W = 10) run with it gives C(1..4; 10) = 0.20566,
  0.187532, 0.170521, 0.161894, identical to the stored E065 values (max difference 0.0).
- **Timing before the round** (one job alone): build 41.2 s, one cycle 17.9 s. Estimated with E076's four-at-once
  cycle time (24.2 s): 590 s. The round took 634 s, 7 % more (the energies were not in the estimate). It ended at
  minute 13 of the task, before the limit of 27.
- **E065 checks:** mixture identity to 5.6e-17; branch weights to 6.2e-15.

## Results

**L = 14:**

| seed | W | p₊(10) | C(1; 10) | C(4; 10) | P | P at L = 13 | change |
|---|---|---|---|---|---|---|---|
| 312 | 0 | 0.082 | 0.0308 | 0.00591 | **0.192** | 0.263 | −0.071 |
| 313 | 0 | 0.476 | 0.0927 | 0.0527 | **0.569** | 0.610 | −0.042 |
| 312 | 10 | 0.074 | 0.0650 | 0.0404 | **0.622** | 0.719 | −0.097 |
| 313 | 10 | 0.478 | 0.2072 | 0.1540 | **0.743** | 0.795 | −0.052 |

**Gap per seed**, P(W = 10) − P(W = 0):

| seed | L = 8 | 10 | 12 | 13 | 14 |
|---|---|---|---|---|---|
| 312 | 0.042 | 0.481 | 0.464 | 0.457 | 0.430 |
| 313 | 0.212 | 0.198 | 0.089 | 0.185 | 0.175 |

- **P falls from L = 13 to 14 in all four cases.** At W = 10 the fall is larger than at W = 0 in both seeds
  (−0.097 vs −0.071 in 312, −0.052 vs −0.042 in 313).
- **The per-seed gap shrinks a little from 13 to 14** (312 0.457 → 0.430, 313 0.185 → 0.175). The ratio
  P(W 10)/P(W 0) grows in 312 (2.74 → 3.24) and stays flat in 313 (1.30 → 1.31).
- **C(1; 10) falls in all four from 13 to 14**: 312 W 0 0.043 → 0.031, 313 W 0 0.120 → 0.093, 312 W 10 0.071 →
  0.065, 313 W 10 0.221 → 0.207.
- **P is larger at W = 10 in both seeds**, as at every L from 8.
- Two seeds only, and these two are not typical. 313 is the most strongly coupled seed (p₊ = 0.48, the largest C),
  and 312 W = 0 is the lowest-but-one P at L = 13. The ten-seed medians cannot be extended from them.

## Figure

`autoresearch/figures/E077_persistence_L14.png`: P against L = 8, 10, 12, 13, 14 for 312 (circles) and 313 (squares).
W = 0 is navy and W = 10 crimson. The ten-seed medians to L = 13 are drawn in grey behind (W = 0 dashed).

## Comparison with E077p (dispatcher)

Written after the table was committed (`6c3bec5`, 18:30:41). Prediction: `results.tsv` row E077p and `queue.md`
row E077 (commit `9c0a9ba`).

| line | predicted | found | verdict |
|---|---|---|---|
| (a) P larger at W = 10, both seeds | 2 of 2 | 312: 0.622 > 0.192; 313: 0.743 > 0.569 | holds |
| (b) P at W = 10: 312 in 0.60–0.75 | 0.60–0.75 | 0.622 | holds, 0.022 above the lower edge |
| (b) P at W = 10: 313 in 0.70–0.85 | 0.70–0.85 | 0.743 | holds |
| (c) gap ≥ 0.15 in each | ≥ 0.15 | 312 0.430, 313 0.175 | holds, 313 by 0.025 |

All four lines hold, so the prediction stands. Two of them hold by a small margin:
- 312's P at W = 10 fell by 0.097 from L = 13 and sits near the lower edge of its window.
- 313's gap is only just above 0.15. It has been 0.09–0.21 at every size, because its W = 0 value is high: this is
  the strongly coupled seed, and its W = 0 persistence stays near 0.6.

**What does not fit, or is not settled:**
- **The W = 10 persistence keeps falling at L = 14, in both seeds, faster than at W = 0.** In E076's ten-seed medians
  W = 0 fell faster from 12 to 13. With two seeds from 13 to 14 it is the other way round, and the per-seed gaps
  shrink slightly (by 0.027 and 0.010). Two seeds cannot tell whether the median gap still grows at L = 14.
- **No clear plateau at W = 10 up to L = 14.** In 312, P at W = 10 falls at both steps from L = 12 (−0.081,
  −0.097). In 313 it rises by 0.008 from 12 to 13, then falls by 0.052.
