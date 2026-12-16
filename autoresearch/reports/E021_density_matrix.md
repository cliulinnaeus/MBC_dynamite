# E021 · density matrix · reset periods beyond 280 μs: does the echo fall? L = 7

Date 2026-12-16. Tier A: local build, no source change, new data directories only.

## Answer

- **The drop does not go on.** The low block at 244–280 μs (0.73) is followed by 0.95, 0.85, 0.93, 0.87. A steady decay would give
  R_cs = 0.51; measured 0.90 ± 0.07 at W = 10 and 1.03 ± 0.12 at W = 0.
- **(a) holds at W = 10 only just:** 0.901 ± 0.067 against the mark of 0.9. The second way of pooling, also fixed beforehand, gives
  0.884 ± 0.065, which would be "undecided". Neither is near the "wrong" mark of 0.8. An echo lower by about 10 % at long
  periods is not excluded.
- **(b) holds clearly:** the difference between the two outcomes is flat from 120 to 440 μs: **1.003 ± 0.025** at W = 10,
  **1.000 ± 0.034** at W = 0.

## Question and prediction

Set by the dispatcher in the task, before the run: R = [mean over T = 284–440] / [mean over 120–240], pooled over the 13 seeds with
the E018 weights. (a) control-subtracted echo ≥ 0.9, wrong if ≤ 0.8 at W = 10. (b) outcome difference within 0.9–1.1, wrong outside
0.8–1.2. (c) recorded echo, no verdict. E018 also says flat at L = 7.

## Method

- 1200 new chains: 15 seeds × W = 10, 0 × 40 periods (284 to 440 μs, step 4), m = 0 and 100, 0.2 μs.
  `data/echo_Tscan_L7_longT/`. The recording runs to T + 80 μs instead of 2T + 80; the read-out at T does not use the rest.
- Outcome-resolved curves as in E017, `data/echo_branches_L7_longT/`. Sum check passed in all 1200 cases: largest deviation
  4 × 10⁻¹⁰ MHz, pass mark 10⁻⁹.
- **Fixed while the chains ran, before any new number was seen:** the ratio is formed per seed and then pooled, as x was in E018. The
  ratio of the pooled echoes is given next to it, because a seed with a small short-period mean can spoil the first. Errors as in
  E019, the larger of two.
- Decay curve: exp(−T/τ) with τ = 265 μs, which gives 0.78 in the 244–280 block.
- Script: `MBC_density_matrix/tools/autoresearch_E021.py`.

## Figure

`figures/E021_echo_vs_long_period.png`: block means against T from 120 to 440 μs, each seed faint, pooled bold, with prediction and
decay curve. Both W; control subtracted, outcome difference, as recorded.

## Results

| quantity | W | R (verdict) | ratio of pooled echoes | seeds with R < 1 | decay would give |
|---|---|---|---|---|---|
| (a) control subtracted | 10 | **0.901 ± 0.067** | 0.884 ± 0.065 | 9 of 13 | 0.51 |
| (a) control subtracted | 0 | **1.026 ± 0.116** | 1.011 ± 0.118 | 3 of 13 | 0.51 |
| (b) outcome difference | 10 | **1.003 ± 0.025** | 1.000 ± 0.025 | 6 of 13 | 0.51 |
| (b) outcome difference | 0 | **1.000 ± 0.034** | 0.996 ± 0.033 | 6 of 13 | 0.51 |
| (c) as recorded | 10 | 0.919 ± 0.107 | 0.875 ± 0.097 | 9 of 13 | 0.51 |
| (c) as recorded | 0 | 1.088 ± 0.141 | 1.073 ± 0.144 | 5 of 13 | 0.51 |

Pooled block means, divided by the 120–240 mean. Errors are those of the block alone:

| quantity | W | 120–160 | 164–200 | 204–240 | 244–280 | 284–320 | 324–360 | 364–400 | 404–440 | error |
|---|---|---|---|---|---|---|---|---|---|---|
| (a) | 10 | 0.97 | 1.06 | 0.97 | **0.73** | 0.95 | 0.85 | 0.93 | 0.87 | 0.08–0.10 |
| (a) | 0 | 0.92 | 1.01 | 1.08 | 0.99 | 0.98 | 1.20 | 0.94 | 0.98 | 0.13–0.20 |
| (b) | 10 | 1.00 | 1.02 | 0.97 | 1.00 | 1.00 | 1.00 | 1.00 | 1.01 | 0.03–0.04 |
| (b) | 0 | 0.96 | 1.02 | 1.03 | 0.94 | 1.00 | 0.99 | 1.08 | 0.94 | 0.04–0.05 |
| (c) | 10 | 0.86 | 1.10 | 1.05 | 0.70 | 0.96 | 0.93 | 0.90 | 0.89 | 0.12–0.17 |
| (c) | 0 | 0.94 | 1.00 | 1.07 | 0.92 | 1.16 | 1.31 | 0.83 | 1.05 | 0.14–0.27 |

Per seed, R (322 and 323 not pooled):

| seed | (a) W = 10 | (a) W = 0 | (b) W = 10 | (b) W = 0 | (c) W = 10 | (c) W = 0 |
|---|---|---|---|---|---|---|
| 309 | 1.20 ± 0.35 | 1.02 ± 0.44 | 0.98 ± 0.05 | 1.07 ± 0.11 | 1.36 ± 0.63 | 1.03 ± 0.50 |
| 310 | 0.88 ± 0.31 | 1.01 ± 0.17 | 1.01 ± 0.04 | 0.93 ± 0.05 | 0.74 ± 0.61 | 1.18 ± 0.31 |
| 311 | 0.71 ± 0.19 | 1.00 ± 0.17 | 0.95 ± 0.05 | 1.05 ± 0.09 | 0.69 ± 0.22 | 1.14 ± 0.32 |
| 312 | 0.74 ± 0.13 | 0.74 ± 0.22 | 0.95 ± 0.07 | 0.93 ± 0.07 | 0.90 ± 0.22 | 0.99 ± 0.36 |
| 313 | 1.14 ± 0.31 | 1.07 ± 0.17 | 1.00 ± 0.05 | 1.01 ± 0.06 | 1.20 ± 0.38 | 1.39 ± 0.30 |
| 314 | 0.96 ± 0.20 | 1.21 ± 0.17 | 1.04 ± 0.10 | 0.90 ± 0.08 | 0.93 ± 0.39 | 1.17 ± 0.26 |
| 315 | 0.86 ± 0.22 | 1.12 ± 0.12 | **1.47 ± 0.10** | 0.90 ± 0.13 | −0.11 ± 0.18 | 1.20 ± 0.19 |
| 316 | 1.07 ± 0.26 | 0.96 ± 0.24 | 1.04 ± 0.05 | 0.86 ± 0.08 | 0.89 ± 0.25 | 0.81 ± 0.14 |
| 317 | 0.56 ± 0.14 | 1.06 ± 0.31 | 0.97 ± 0.05 | 1.00 ± 0.07 | 1.62 ± 0.87 | 0.87 ± 0.19 |
| 318 | 0.60 ± 0.15 | 1.04 ± 0.17 | 0.89 ± 0.06 | 1.11 ± 0.08 | 0.80 ± 0.22 | 0.96 ± 0.21 |
| 319 | 1.15 ± 0.28 | 1.72 ± 1.57 | 1.00 ± 0.04 | 0.93 ± 0.08 | 1.15 ± 0.51 | 1.73 ± 2.25 |
| 320 | 0.84 ± 0.15 | 1.31 ± 0.22 | 1.10 ± 0.04 | 1.08 ± 0.05 | 0.78 ± 0.23 | 1.46 ± 0.45 |
| 321 | 0.99 ± 0.25 | 0.98 ± 0.18 | 0.94 ± 0.10 | 1.04 ± 0.11 | 0.69 ± 0.18 | 0.90 ± 0.19 |
| 322 | 0.89 ± 0.33 | 1.07 ± 0.27 | 0.97 ± 0.09 | 1.12 ± 0.12 | 0.95 ± 0.32 | 1.09 ± 0.31 |
| 323 | 1.04 ± 0.18 | 1.01 ± 0.30 | 1.38 ± 0.58 | 1.06 ± 0.33 | 0.93 ± 0.16 | 0.94 ± 0.18 |

## Added after seeing the data

- **E019's hint was a local dip.** The trend negative in 13 of 13 seeds came from the 244–280 block, which lay at the end of the old
  range. Why that block is low in (a) at W = 10 I do not know; nothing at the same periods shows in (b) at W = 10.
- **Seed 315 at W = 10** is the one seed whose outcome difference clearly changes: it grows by 47 ± 10 % at long periods. E018 allows
  slow changes of either sign in single seeds at W = 10, so this fits, but I did not trace its origin. It has 2 % of the weight.
- **Single periods have no fixed sign.** The dispatcher's reading is right. Over 120–280 μs the sample at t = T is negative in 78 %
  of the periods at W = 10 and 83 % at W = 0 (median over seeds). "Negative in 15 of 15 seeds" is about the period average only.

## Verdict

Supports E018: at L = 7 the echo does not decay with the reset period up to 440 μs. Firm for the outcome difference. For the recorded
and the control-subtracted echo a steady decay is excluded, a 10 to 20 % reduction at W = 10 is not.

## Caveats

- (a) at W = 10 passes its mark by 0.001, so "holds" there means "not wrong", not "confirmed flat".
- L = 7, six P1. Says nothing about a bath with a continuum.
- m = 100 in every chain, so the total time grows with T, from 12 to 44 ms.
- Cost: 12 min of chains and 2.5 min of branches at 4 processes, about 17 min in all.

## Next

The period question is closed for L = 7. Next is the open one from E017: which part of the state makes the −X part grow with the
number of resets.
