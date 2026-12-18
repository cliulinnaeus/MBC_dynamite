# E030 (Numerics, dynamite): the end-of-cycle echo when nobody reads the reset outcome

2026-12-17. Tier A, existing data only (traj_conv, `../MBC_dynamite_gpu/results`, read only).

## Question

Sorted by the outcome of the preceding reset, s(T) splits by ±40 kHz (r312) and ±290 kHz (r313) (E029, K8). What
is left when the outcome is not read, i.e. Born-weighted over the outcome histories? This is the quantity of the
density-matrix findings D1, K5 and K6: the recorded echo is the uncancelled remainder.

## Prediction on file (queue.md, commit 7027667, before the run; from K6 at L = 7)

- Net s(T) = Born-weighted mean over outcome histories minus the cycle 1 level, and it is ≤ 0 in both seeds.
- After one reset, |net| is below 2 % of the outcome split.
- After two resets, net is more negative than after one.
- **Wrong if** net is positive beyond 2 errors, or if it does not grow in size from one reset to two in either
  seed.

## Method

- **Statistic and outcomes.** Same data, s(t) and outcome rebuild as E029 (`scripts/ar_E029_echo_by_reset_outcome.py`).
  - Seeds r312 and r313; block 1 and block 2 separately, and the two pooled.
- **Cycle 2, one reset.** net = P₊ m₊ + (1 − P₊) m₋ − c₁.
  - P₊ is the mean prob_X of the reset over all trajectories, not the sampled fraction.
  - m± is the mean s over each outcome group.
- **Cycle 3, fresh draws, two resets.** net = Σ P(σ₂) P(σ₃ | σ₂) m(σ₂, σ₃) − c₁.
  - P(σ₃ = + | σ₂) is the mean prob_X of reset 3 over the trajectories of group σ₂. It comes from the recorded
    E_NV at the end of cycle 2.
  - This is a ratio estimator: group σ₂ is itself drawn with probability prob_X of reset 2, so its mean is already
    Born-weighted.
- **c₁.** The cycle 1 level of the same block, from the same statistic.
- **Errors**, combined in quadrature:
  - (a) within-group sem, with the weights fixed;
  - (b) weights: standard deviation over 2 000 bootstrap resamples of the trajectories, with the group means fixed;
  - (c) sem of c₁.
- **Null.** The same net at the control times 160, 170, 180 and 190 μs.
- **Files.** Script `scripts/ar_E030_unread_echo.py`, numbers `autoresearch/reports/E030_numbers.json`.

## Result

Net s(T) in kHz. Error parts: (a) groups / (b) weights / (c) the c₁ sem.

| Seed | Data | c₁ | One reset: net | Error (a / b / c) | \|net\| / split | Two resets: net | Error (a / b / c) |
|---|---|---|---|---|---|---|---|
| r312 | block 1 | −2.18 ± 0.17 | +0.16 ± 0.25 | 0.18 / 0.00 / 0.17 | 0.3 % | −0.38 ± 0.24 | 0.17 / 0.00 / 0.17 |
| r312 | block 2 | −2.46 ± 0.17 | +0.23 ± 0.24 | 0.17 / 0.00 / 0.17 | 0.5 % | +0.19 ± 0.24 | 0.17 / 0.00 / 0.17 |
| r312 | pooled | −2.32 ± 0.12 | **+0.18 ± 0.17** | 0.12 / 0.00 / 0.12 | 0.4 % | **−0.10 ± 0.17** | 0.12 / 0.00 / 0.12 |
| r313 | block 1 | +1.49 ± 0.59 | −0.24 ± 0.84 | 0.60 / 0.03 / 0.59 | 0.04 % | −2.55 ± 0.85 | 0.61 / 0.05 / 0.59 |
| r313 | block 2 | +0.98 ± 0.60 | −0.06 ± 0.86 | 0.61 / 0.03 / 0.60 | 0.01 % | −1.71 ± 0.86 | 0.61 / 0.04 / 0.60 |
| r313 | pooled | +1.23 ± 0.42 | **−0.10 ± 0.60** | 0.43 / 0.02 / 0.42 | 0.02 % | **−2.11 ± 0.60** | 0.43 / 0.03 / 0.42 |

- **Your hand values check out.** For r312 cycle 2 you had +0.15 ± 0.25 and +0.23 ± 0.25; I get +0.16 ± 0.25
  (block 1) and +0.23 ± 0.24 (block 2).
- **The weights carry almost no error.** prob_X is nearly the same for every trajectory of a seed (P₊ = 0.150 for
  r312 and 0.474 for r313, standard deviation about 1e-3). So the weight part is ≤ 0.05 kHz. The error is set by
  the group sems and by c₁.
- **Null at the control times.** Over 160–190 μs, pooled, the nets span:
  - r312: −0.12 to +0.26 (one reset) and −0.28 to +0.65 (two resets);
  - r313: −0.27 to +0.59 (one reset) and −0.51 to +0.82 (two resets).

Against the prediction:

- **Net ≤ 0.**
  - One reset: r312 gives +0.18 ± 0.17 (1.1 errors) and r313 −0.10 ± 0.60. Both are zero within errors and
    inside the control band. Nothing is positive beyond 2 errors.
  - Two resets: r312 gives −0.10 ± 0.17 and r313 −2.11 ± 0.60 (3.5 errors below zero, outside its control band).
  - Holds.
- **|net| < 2 % of the split after one reset.** It is 0.4 % in r312 and 0.02 % in r313. Even at net + 2 errors the
  bounds are 1.0 % and 0.2 %.
  - **Holds:** the ±40 to ±290 kHz echo cancels to better than 1 % when the outcome is not read.
- **More negative after two resets than after one.**
  - r313: from −0.10 to −2.11, a change of −2.0 ± 0.85 (2.4 errors). Holds, and both blocks agree (−2.55 and
    −1.71).
  - r312: from +0.18 to −0.10, a change of −0.28 ± 0.24. The sign is right, but this is 1.2 errors and within
    the control band, so the growth is **not resolved**.
  - By the letter of the rule ("wrong if it does not grow in size … in either seed"), r312 does not show growth.
    At its precision (±0.17 kHz) a remainder below 1 % of its 50 kHz split, i.e. 0.5 kHz, may or may not show.

## Figure

`autoresearch/figures/I4_unread_echo_net.png`: net s(T) against the number of resets before the cycle (0 = the
cycle 1 level, zero by definition). Red is pooled; open circles are blocks 1 and 2. The grey bands span the nets at
the control times 160–190 μs.

- In r313, two resets lie below its band.
- Everything else lies in or near its band.

## Verdict

**Supports the K6 picture at L = 17, with one part unresolved in r312.**

- Unread, the outcome-resolved echo cancels to ≤ 1 % of its split after one reset.
- After two resets a negative remainder appears in r313: −2.1 ± 0.6 kHz, 0.4 % of its split. It is reproduced in
  both blocks and lies outside the null band.
- r312 is consistent with zero at both reset counts (±0.17 kHz), so its growth from one reset to two is not
  resolved.
