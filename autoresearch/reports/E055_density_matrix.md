# E055 — is an older reset outcome forgotten per reset or per unit of time? (exact density matrix, L = 7)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `70e7a8e` (runner and report script, decision
rule fixed before the run); label fixes in the figures afterwards; `tools/autoresearch_E055_after.py` written **after**
the table was seen. Data: `MBC_density_matrix/data/echo_idle_L7/E055.pkl` (local). Printed output:
`E055_density_matrix_output.txt` (pre-set), `E055_density_matrix_after_output.txt` (after the fact). Run time: 30 s
on 4 processes (1066 (seed, W, T) × 6 values of n).

## Setup

- Two resolved resets. Start |−X⟩⟨−X| ⊗ 1/64; reset 1 closes a cycle of length T (outcome s₁); then n idle periods
  (NV and bath free, drive on); reset 2 closes a cycle of length (n + 1)T (outcome s₂). Four histories per n,
  n = 0, 1, 2, 3, 5, 9. The cycle after reset 2 is read with the K6 statistic at t = T; P(+) at a further reset one
  T later.
- b_new = ½ mean over s₁ of [e(s₁,+) − e(s₁,−)], b_old = ½ mean over s₂ of [e(+,s₂) − e(−,s₂)], per period;
  R = mean(b_old)/mean(b_new); jackknife errors over the 41 periods.
- "With resets": E042 histories of n + 2 resets, first and last resolved, middle outcomes summed with their Born
  weights (n = 0, 1, 2); and the E042 additive fit b_{n+2}/b₁.
- Seeds 309–321, W = 10 and 0, ω = 4 MHz, T = 120 … 280 µs.
- Pre-set rule (n = 2, per seed): "per reset" if |R_idle(2) − R(0)| < 2 errors and R(0) − R_reset(2) > 3 errors;
  "per time" if |R_idle(2) − R_reset(2)| < 2 errors and R(0) − R_idle(2) > 3 errors; verdict needs 9 of 13. My one
  change from the dispatcher's suggestion (in the runner before the run): "per time" also requires the idle ratio
  itself to fall.

## Checks (all pass)

| check | worst |
|---|---|
| n = 0 = the two-reset histories of E042 (curves, weights, P(+ next)) | 0 (same arithmetic) |
| Born weights sum to 1 | 1.8e-15 |
| weighted histories = non-selective curve of the same protocol | 4.0e-15 MHz |

## Pre-set result: the ratio b_old/b_new

W = 10 (echo). R(0) is the same for idle and resets.

| seed | R(0) | idle n = 1 | idle n = 2 | idle n = 9 | resets n = 1 | resets n = 2 | fit b₂/b₁, b₃/b₁, b₄/b₁ | rule |
|---|---|---|---|---|---|---|---|---|
| 309 | 0.859 ± 0.018 | −6.95 | 8.2 ± 2.8 | 5.8 | 0.790 | 0.756 ± 0.018 | 0.90, 0.84, 0.79 | neither |
| 310 | 0.918 ± 0.030 | −3.84 | 31 ± 58 | 42 | 0.911 | 0.866 ± 0.024 | 0.94, 0.91, 0.87 | neither |
| 311 | 0.770 ± 0.020 | 34.4 | 17 ± 11 | 12.5 | 0.636 | 0.577 ± 0.015 | 0.80, 0.60, 0.51 | per reset |
| 312 | 0.608 ± 0.032 | −4.19 | −32 ± 234 | 31 | 0.529 | 0.468 ± 0.028 | 0.58, 0.45, 0.37 | per reset |
| 313 | 0.921 ± 0.016 | −9.76 | 56 ± 105 | −1090 | 0.856 | 0.833 ± 0.014 | 0.97, 0.85, 0.81 | per reset |
| 314 | 0.812 ± 0.031 | −2.42 | 12 ± 15 | 4.9 | 0.769 | 0.740 ± 0.022 | 0.77, 0.71, 0.74 | per reset |
| 315 | 0.830 ± 0.029 | −5.35 | 52 ± 1640 | 10.9 | 0.779 | 0.727 ± 0.024 | 0.85, 0.82, 0.74 | per reset |
| 316 | 0.862 ± 0.028 | −5.18 | 1200 ± 6110 | 27 | 0.820 | 0.781 ± 0.020 | 0.82, 0.77, 0.71 | per reset |
| 317 | 0.932 ± 0.017 | −5.17 | 13.3 ± 6.6 | 11.2 | 0.889 | 0.883 ± 0.017 | 0.94, 0.86, 0.86 | per reset |
| 318 | 0.724 ± 0.048 | −3.52 | −5.2 ± 1.7 | −4.3 | 0.573 | 0.542 ± 0.030 | 0.85, 0.60, 0.48 | neither |
| 319 | 0.940 ± 0.024 | −3.66 | 25 ± 22 | 47 | 0.879 | 0.837 ± 0.018 | 0.91, 0.83, 0.82 | per reset |
| 320 | 0.876 ± 0.019 | −41.6 | 1030 ± 5320 | 17.1 | 0.730 | 0.664 ± 0.016 | 0.91, 0.68, 0.59 | per reset |
| 321 | 0.725 ± 0.046 | 13.2 | 17.5 ± 22.6 | 10.2 | 0.623 | 0.587 ± 0.033 | 0.98, 0.70, 0.59 | per reset |
| median | 0.859 | | 17.5 | | 0.779 | 0.740 | b₄/b₁ 0.736 | **10 of 13 "per reset" → PER RESET** |

W = 0: R(0) median 0.749; idle n = 2 median 3.85 (errors 0.3 to 891); resets n = 2 median 0.574. Rule: 2 of 13
"per reset", 0 "per time" → **UNDECIDED**. Seeds 311, 312, 313: R(0) 0.810, 0.668, 0.800; idle(2) 5.06 ± 1.44,
4.57 ± 2.32, 5.03 ± 0.89; resets(2) 0.474 ± 0.023, 0.490 ± 0.029, 0.665 ± 0.015.
From P(+ next) instead of the echo: undecided at both W (1 of 13).

**The pre-set rule does not measure what it was meant to.** With idle periods, b_new collapses: median 93 kHz at
n = 0, then −10, +1.8, +3.1 kHz at n = 1, 2, 9 (W = 10); 54 → 6–14 kHz at W = 0. The ratio then runs to ±10–1000
with errors of the same size, so "|R_idle(2) − R(0)| < 2 errors" is met because the errors are huge. The 10 of 13 at
W = 10 comes from that, not from a stable idle ratio. Reason, from the E024 scan: an outcome's echo sits at
t = the length of the cycle that the reset closed. Reset 2 closes a cycle of (n + 1)T, so its echo sits at
(n + 1)T, and read at t = T it is gone. This is the "known subtlety" of the task, and it is larger than a change of
kick: it removes b_new from the read-out almost entirely.

## After the fact: b_old alone

The older outcome's comb sits at t = T in both protocols, so b_old read at t = T can be compared directly:
b_old(n)/b_old(0), jackknife errors (script `autoresearch_E055_after.py`, written after the table above was seen).

| W | median b_old(n)/b_old(0), idle, n = 1, 2, 9 | median, resets, n = 1, 2 | idle(2) above resets(2) by > 3 errors | below by > 3 | idle(2)/idle(0) within 2 errors of 1 |
|---|---|---|---|---|---|
| 10 | 0.96, 1.18, 1.20 | 0.96, 0.94 | 11 of 13 | 0 | 3 of 13 (most are above 1) |
| 0 | 0.97, 1.03, 1.02 | 0.90, 0.93 | 7 of 13 | 0 | 9 of 13 |

Seeds 311, 312, 313, W = 10: idle(2)/idle(0) = 1.16 ± 0.02, 1.17 ± 0.07, 1.20 ± 0.01; resets(2) = 0.81 ± 0.01,
0.85 ± 0.05, 0.94 ± 0.01. W = 0: idle 1.03 ± 0.03, 1.08 ± 0.06, 1.18 ± 0.02; resets 0.65 ± 0.02, 0.83 ± 0.04,
0.93 ± 0.01.

- **Idle periods do not erase the older outcome.** Its weight stays (W = 0) or grows by 15–25 % (W = 10, n ≥ 2). With a
  reset in each period it falls instead (0.65–1.06 at n = 2), and in no seed is idle below resets by more than 3 errors.
- n = 1 is special: several seeds dip at n = 1 (314 0.73, 315 0.79 at W = 10) and recover by n = 2.
- b_old/b_new from P(+ next) shows the same collapse of b_new (it is also read one T after reset 2).

## Figures

- `autoresearch/figures/E055_idle_vs_resets.png`, `E055_idle_vs_resets_W0.png`: the pre-set ratio b_old/b_new
  against n, idle and with resets, one panel per seed (13). The idle values run far off scale, as explained above.
- `autoresearch/figures/E055_old_weight.png`, `E055_old_weight_W0.png` (after the fact): b_old(n)/b_old(0), idle and with
  resets, per seed.

## Comparison with E054

The table above was committed as `a5f9ff4`. E054 (commit a2bfaaa) was open to me before the run, as the dispatcher
said; its prediction for this test is one line (section 1).

| E054 line | prediction | measured | verdict |
|---|---|---|---|
| section 1, test | "the loss is per reset, not per unit of time": with idle periods between two resolved resets, the weight of the older outcome does not drop further; wrong if it drops as with a reset in every period | pre-set ratio rule: 10 of 13 "per reset" at W = 10, undecided at W = 0 (2 of 13), but the ratio is ill-conditioned (b_new → 0 with idle periods). b_old alone: idle(2)/idle(0) median 1.18 (W = 10), 1.03 (W = 0); resets(2)/resets(0) 0.94, 0.93; idle above resets by > 3 errors in 11 and 7 of 13, below in 0 | **holds**, on b_old. The decisive pre-set number gives the same answer at W = 10 for the wrong reason, and none at W = 0 |
| section 1, mechanism | the reset writes over the label | consistent: no reset, no loss; but at W = 10 the older weight **grows** by 15–25 % with idle time, which "no further drop" does not contain | partly |
| "ten idle periods cost little (K7: 0.84 at W = 10)" | — | here the older outcome keeps 1.20 (W = 10) and 1.02 (W = 0) after 9 idle periods, read at T | consistent |

### What does not fit

1. **The pre-set test was ill-posed.** Reset 2 closes a longer cycle, and its echo sits at that cycle length, so
   b_new read at t = T is near zero. A fair version reads b_new at t = (n + 1)T and b_old at t = T in the same
   cycle, which needs two read-outs. I did not run that.
2. **The older weight grows with idle time at W = 10** (1.13–1.25 in 10 of 13 seeds from n = 2 on). A plain
   "overwrite per reset" does not predict growth. One reading: the reset closing a cycle of (n + 1)T no longer
   writes its own comb at T, so less of the older comb is overwritten there than after a reset closing a cycle of
   T. That reading is not derived.
3. **The dip at n = 1** (314 0.73, 315 0.79, 309 0.86 at W = 10; 309 0.70, 315 0.71 at W = 0) recovers by n = 2.
   It is not explained.
