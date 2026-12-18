# E057 — E055 on 13 new seeds, rule on the older weight alone (exact density matrix, L = 7)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `885b35b` (`tools/autoresearch_E057.py`:
runner and scoring together, frozen before the run, unchanged since). Data: `MBC_density_matrix/data/echo_idle_L7/E057.pkl`
(local). Printed output: `autoresearch/reports/E057_density_matrix_output.txt`. Run time: 89 s on 4 processes (53 s
chains, the rest the E042 check).

## Setup

- New seeds 324–336, exported 2026-12-18 with `tools/export_realization.py` (N6, ppm 100, d_min 1 nm, Ω as for 309–323;
  the exporter reproduces the existing R309 N6 files at W = 10 and 0 exactly). No seed rejected. Not used before.
- E055 protocol: reset 1 closes a cycle T (s₁). **Idle**: n free periods, reset 2 closes a cycle (n + 1)T.
  **Resets**: n further resets at period T, outcomes Born-summed (non-selective map applied n times), reset 2 closes a
  cycle T. s₂ resolved. n = 0, 1, 2, 3, 5, 9 for both. W = 10 and 0, ω = 4 MHz, 41 periods T = 120 … 280 µs.
- Statistics frozen from the E055 after-the-fact script: K6 echo at t = T after reset 2;
  r(n) = mean b_old(n) / mean b_old(0), jackknife over the periods; idle − resets at n = 2 as a fraction of b_old(0),
  jackknife. Usable seed: |b_old(0)| > 3 × its error (scatter / √41).
- Not part of the rule: b_new of the idle protocol read at its own cycle length t = (n + 1)T, as b_new(n)/b_new(0).

## Checks (all pass)

| check | worst |
|---|---|
| idle n = 0 = resets n = 0 | 0 kHz |
| Born weights sum to 1 | 9.3e-15 |
| weighted histories = non-selective curve | 4.4e-15 MHz |
| direct "resets" construction against the E042 Born-summed histories, 309–313, both W, n = 1, 2 | 3.4e-12 kHz |

## Results

All 13 seeds are usable at both W (seed 332 only barely: b_old(0) = 3.5 ± 0.6 kHz at W = 10, 1.8 ± 0.3 at W = 0).

### W = 10 MHz

| seed | b_old(0) (kHz) | idle r(1) | idle r(2) | idle r(9) | resets r(1) | resets r(2) | resets r(9) | idle − resets at 2 | b_new at (n+1)T / b_new(0), n = 2, 9 |
|---|---|---|---|---|---|---|---|---|---|
| 324 | 115.1 ± 3.6 | 1.05 ± 0.03 | 1.20 ± 0.03 | 1.17 ± 0.03 | 0.87 ± 0.03 | 0.80 ± 0.02 | 0.49 ± 0.02 | +0.41 ± 0.03 (+15.8σ) | 1.05, 1.06 |
| 325 | 51.9 ± 2.3 | 0.75 ± 0.03 | 0.96 ± 0.03 | 0.97 ± 0.04 | 1.00 ± 0.03 | 0.98 ± 0.02 | 0.94 ± 0.02 | -0.01 ± 0.02 (-0.5σ) | 0.89, 0.95 |
| 326 | 84.1 ± 3.2 | 0.92 ± 0.03 | 1.23 ± 0.04 | 1.23 ± 0.04 | 1.03 ± 0.02 | 0.98 ± 0.01 | 0.92 ± 0.01 | +0.24 ± 0.03 (+8.4σ) | 1.12, 1.12 |
| 327 | 280.4 ± 5.5 | 1.15 ± 0.02 | 1.21 ± 0.02 | 1.20 ± 0.02 | 0.89 ± 0.01 | 0.85 ± 0.01 | 0.64 ± 0.01 | +0.36 ± 0.02 (+23.7σ) | 1.05, 1.04 |
| 328 | 16.9 ± 1.8 | 0.59 ± 0.08 | 0.74 ± 0.09 | 0.75 ± 0.10 | 0.93 ± 0.06 | 0.90 ± 0.05 | 0.88 ± 0.06 | -0.16 ± 0.09 (-1.8σ) | 1.01, 1.00 |
| 329 | 293.8 ± 5.3 | 1.12 ± 0.02 | 1.25 ± 0.02 | 1.25 ± 0.02 | 0.93 ± 0.01 | 0.91 ± 0.01 | 0.75 ± 0.01 | +0.34 ± 0.01 (+24.8σ) | 1.15, 1.15 |
| 330 | 55.6 ± 2.9 | 0.83 ± 0.05 | 1.05 ± 0.06 | 0.95 ± 0.06 | 1.02 ± 0.04 | 1.07 ± 0.04 | 0.90 ± 0.03 | -0.03 ± 0.05 (-0.6σ) | 0.91, 0.92 |
| 331 | 50.5 ± 2.3 | 0.76 ± 0.03 | 1.09 ± 0.04 | 1.03 ± 0.04 | 0.97 ± 0.02 | 0.97 ± 0.02 | 0.88 ± 0.02 | +0.12 ± 0.03 (+3.9σ) | 0.99, 1.04 |
| 332 | 3.5 ± 0.6 | 0.75 ± 0.17 | 0.85 ± 0.17 | 0.99 ± 0.20 | 0.91 ± 0.08 | 0.82 ± 0.07 | 0.78 ± 0.10 | +0.03 ± 0.17 (+0.2σ) | 1.01, 0.87 |
| 333 | 50.4 ± 2.0 | 0.75 ± 0.03 | 1.04 ± 0.03 | 0.97 ± 0.04 | 0.99 ± 0.02 | 0.97 ± 0.02 | 0.89 ± 0.02 | +0.07 ± 0.02 (+2.9σ) | 0.98, 1.04 |
| 334 | 24.4 ± 2.8 | 1.14 ± 0.14 | 1.27 ± 0.14 | 1.04 ± 0.12 | 0.98 ± 0.08 | 0.88 ± 0.07 | 0.65 ± 0.05 | +0.39 ± 0.12 (+3.3σ) | 0.77, 0.83 |
| 335 | 205.1 ± 5.7 | 1.04 ± 0.02 | 1.22 ± 0.03 | 1.25 ± 0.03 | 0.95 ± 0.01 | 0.92 ± 0.01 | 0.83 ± 0.01 | +0.30 ± 0.02 (+13.2σ) | 1.24, 1.28 |
| 336 | 80.4 ± 2.9 | 0.90 ± 0.03 | 1.12 ± 0.03 | 1.15 ± 0.04 | 0.97 ± 0.02 | 0.93 ± 0.02 | 0.85 ± 0.02 | +0.19 ± 0.02 (+7.8σ) | 1.17, 1.00 |
| median | | 0.905 | 1.120 | 1.039 | 0.965 | 0.924 | 0.850 | | 1.015, 1.038 |

### W = 0 MHz

| seed | b_old(0) (kHz) | idle r(1) | idle r(2) | idle r(9) | resets r(1) | resets r(2) | resets r(9) | idle − resets at 2 | b_new at (n+1)T / b_new(0), n = 2, 9 |
|---|---|---|---|---|---|---|---|---|---|
| 324 | 106.6 ± 4.8 | 1.10 ± 0.04 | 1.16 ± 0.05 | 1.23 ± 0.05 | 0.89 ± 0.03 | 0.79 ± 0.03 | 0.48 ± 0.02 | +0.37 ± 0.03 (+10.9σ) | 0.84, 0.79 |
| 325 | 40.9 ± 3.0 | 0.88 ± 0.07 | 0.81 ± 0.06 | 0.91 ± 0.06 | 1.05 ± 0.05 | 1.03 ± 0.05 | 0.85 ± 0.05 | -0.22 ± 0.07 (-3.1σ) | 0.69, 0.73 |
| 326 | 21.2 ± 2.5 | 0.95 ± 0.10 | 0.88 ± 0.09 | 0.91 ± 0.09 | 0.90 ± 0.08 | 0.80 ± 0.07 | 0.47 ± 0.05 | +0.08 ± 0.07 (+1.2σ) | 0.77, 0.75 |
| 327 | 217.1 ± 7.8 | 1.18 ± 0.03 | 1.18 ± 0.04 | 1.19 ± 0.04 | 0.91 ± 0.02 | 0.86 ± 0.02 | 0.61 ± 0.02 | +0.32 ± 0.03 (+9.6σ) | 0.79, 0.80 |
| 328 | 26.3 ± 2.4 | 0.61 ± 0.05 | 0.82 ± 0.06 | 0.84 ± 0.06 | 0.96 ± 0.04 | 0.96 ± 0.04 | 0.81 ± 0.04 | -0.14 ± 0.04 (-3.2σ) | 0.60, 0.62 |
| 329 | 136.2 ± 6.1 | 1.08 ± 0.05 | 1.14 ± 0.05 | 1.17 ± 0.04 | 0.80 ± 0.03 | 0.77 ± 0.03 | 0.51 ± 0.03 | +0.37 ± 0.04 (+8.8σ) | 0.75, 0.88 |
| 330 | 45.1 ± 2.5 | 0.90 ± 0.06 | 0.99 ± 0.06 | 1.00 ± 0.05 | 0.97 ± 0.03 | 0.98 ± 0.03 | 0.88 ± 0.04 | +0.01 ± 0.04 (+0.3σ) | 0.69, 0.82 |
| 331 | 28.7 ± 2.8 | 0.80 ± 0.06 | 0.92 ± 0.06 | 1.09 ± 0.08 | 0.96 ± 0.04 | 0.89 ± 0.04 | 0.80 ± 0.04 | +0.02 ± 0.05 (+0.4σ) | 0.97, 1.05 |
| 332 | 1.8 ± 0.3 | 0.50 ± 0.20 | 0.72 ± 0.20 | 0.59 ± 0.19 | 0.77 ± 0.13 | 0.95 ± 0.15 | 1.02 ± 0.14 | -0.22 ± 0.16 (-1.4σ) | 0.70, 0.35 |
| 333 | 32.6 ± 2.6 | 0.85 ± 0.05 | 1.08 ± 0.05 | 1.16 ± 0.07 | 0.97 ± 0.03 | 0.95 ± 0.02 | 0.77 ± 0.03 | +0.13 ± 0.04 (+3.2σ) | 0.86, 1.08 |
| 334 | 16.9 ± 4.1 | 1.56 ± 0.38 | 1.49 ± 0.30 | 1.29 ± 0.33 | 1.14 ± 0.22 | 0.94 ± 0.17 | 1.01 ± 0.20 | +0.55 ± 0.22 (+2.5σ) | 0.78, 0.76 |
| 335 | 170.7 ± 6.6 | 1.14 ± 0.03 | 1.26 ± 0.02 | 1.25 ± 0.04 | 0.95 ± 0.02 | 0.91 ± 0.01 | 0.75 ± 0.02 | +0.35 ± 0.02 (+14.3σ) | 0.77, 0.86 |
| 336 | 63.1 ± 3.8 | 0.69 ± 0.05 | 0.84 ± 0.05 | 0.83 ± 0.06 | 0.81 ± 0.05 | 0.74 ± 0.04 | 0.55 ± 0.03 | +0.09 ± 0.04 (+2.3σ) | 0.65, 0.54 |
| median | | 0.899 | 0.992 | 1.085 | 0.951 | 0.907 | 0.769 | | 0.767, 0.789 |

Counts over the 13 usable seeds, idle against resets at n = 2:

| W | idle above resets by > 3 errors | below by > 3 errors | idle above (point values) | median idle r(2) | median idle r(9) | median resets r(2), r(9) |
|---|---|---|---|---|---|---|
| 10 | 8 (324, 326, 327, 329, 331, 334, 335, 336) | 0 | 10 | 1.120 | 1.039 | 0.924, 0.85 |
| 0 | 5 (324, 327, 329, 333, 335) | 2 (325, 328) | 10 | 0.992 | 1.085 | 0.907, 0.77 |

- **A reset in each period lowers the older weight steadily.** Median r(n) for resets is 0.97 → 0.92 → 0.80 at
  n = 1, 2, 9 (W = 10), and 0.95 → 0.91 → 0.77 at W = 0. At n = 9 it is 0.49 and 0.64 in 324 and 327 at W = 10,
  0.47–0.61 in 324, 326, 327, 329 and 336 at W = 0, and 0.75–0.94 in most other seeds.
- **Idle periods do not.** From n = 2 on, the idle r(n) stays flat: in no seed does it fall from n = 2 to n = 9 by more than 3 errors.
  It sits at 1.1–1.25 in 6 seeds at W = 10, near 1 in 4, and at 0.75–0.85 in 328 (and 336 at W = 0).
- **n = 1 dip**: idle r(1) is below 1 by more than 3 errors in 7 of 13 seeds at W = 10 (325, 326, 328, 330, 331, 333,
  336) and in 4 of 13 at W = 0 (328, 331, 333, 336). Every dipping seed recovers at least partly at n = 2.
- **W = 10 growth** (idle r(2) above 1 by more than 3 errors): 6 of 13 at W = 10 (324, 326, 327, 329, 335, 336), 3 of 13 at W = 0 (324, 327, 335).
- **b_new read at its own cycle length (n + 1)T**, idle: kept. Median 1.02, 1.02, 1.04 of b_new(0) at n = 1, 2, 9
  (W = 10); 0.81, 0.77, 0.79 at W = 0. So E055's collapse of b_new came from reading at t = T: the newer outcome's
  echo sits at (n + 1)T and is full size there at W = 10.

## Figures

`autoresearch/figures/E057_old_weight_new_seeds.png` and `_W0.png`: r(n), idle and resets, one panel per seed.

## Comparison with the prediction on file (E057, dispatcher)

Written after the table was committed (`b6b842c`; four typed numbers corrected in `45c73e1`, none of them a count
below). Prediction: `queue.md` row E057, `results.tsv` row E057p. Scoring code frozen in `885b35b` before the run.

| line | predicted | W = 10 | W = 0 |
|---|---|---|---|
| (a) idle above resets at n = 2 by > 3 errors | ≥ 8 (W = 10), ≥ 6 (W = 0) | 8 of 13 — holds (exactly at the bar) | 5 of 13 — **fails** |
| (b) below by > 3 errors | ≤ 1 | 0 — holds | 2 (325, 328) — **fails** |
| (c) median idle r(2) | 1.08–1.30 / 0.95–1.12 | 1.120 — holds | 0.992 — holds |
| (d) median idle r(9) | ≥ 0.95 | 1.039 — holds | 1.085 — holds |
| wrong if median idle r(2) < 0.9 or idle not above resets in a majority at W = 10 | — | 1.120; above in 10 of 13 — not met | (not part of the wrong-if) |

- **W = 10: all four lines hold; the wrong-if is not met.** Idle periods do not lower the older weight; a reset in each
  period does. Count (a) is exactly at the bar (8): one seed fewer would have failed it.
- **W = 0: (c) and (d) hold, (a) and (b) fail.** Idle is above resets in 10 of 13 by point value, but only 5 by more
  than 3 errors; 325 and 328 go the other way (d2 = −0.22 ± 0.07 and −0.14 ± 0.04). In 325 the idle
  r(n) falls to 0.81–0.89 for n = 1–5; in 328 it dips to 0.61 at n = 1 and recovers only to 0.82. In both, the
  resets curve stays at 0.96–1.05 for n ≤ 2.
  E055 at W = 0 (7 of 13 above, none below) was already the weaker case.
- **What does not fit the "per reset, not per time" picture in its plain form**: the n = 1 dip. One idle period lowers
  the older weight by more than 3 errors in 7 of 13 seeds at W = 10 and 4 at W = 0, more than a reset does in most of
  them, and the weight then comes back at n = 2. A plain count of resets cannot give a dip that recovers. Seed 328
  (W = 10 and 0) stays low (0.75–0.85) at all n ≥ 1.
- **Newer weight, read at its own cycle length (n + 1)T**: kept at W = 10 (median 1.02–1.04 of b_new(0) for n = 1–9),
  about 0.8 at W = 0, flat in n beyond n = 1. This confirms that E055's ratio rule failed because b_new was read at
  t = T.

Verdict: W = 10 `keep` (prediction holds on new seeds, all lines). W = 0 partly: medians hold, the count lines fail
(5 vs ≥ 6, 2 vs ≤ 1). The n = 1 dip is a new, unpredicted feature, seen in E055 too (314, 315, 309) and now in 7 of
13 new seeds at W = 10.
