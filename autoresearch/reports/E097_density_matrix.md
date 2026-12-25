# E097 — what holds the probe's kept level: σ_z configuration populations (A), and the fall time against size (B)

Numerics (density matrix), 2026-12-24. Code: `MBC_density_matrix` commit `4b1681d` (`tools/autoresearch_E097.py`).
Test A is E095's job with other bath states; test B is E092's job unchanged, with a finer wait list. Figure-only fixes
after the run: `7f18d54` and `c258a74` (legend, size, label). Data: `MBC_density_matrix/data/hole_split/E097A/`,
`E097B/` (local). Printed output: `E097_density_matrix_output.txt`.

**Run time** (from `date`, commit stamps and the run log):
- Task started 18:56:22; runner committed 18:57:21 (smoke test of one L = 9 job, 0.05 s).
- A at L = 11–13: 60 jobs in 838 s, from 18:57:26.
- B at L = 9 and 11: 40 jobs in 30 s.
- A at L = 9 and 10: 40 jobs in 3 s. The run ended at 19:11:59.
- A hard stop at 19:23:20 was armed and not reached. Report: 19:12:06.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the
comparison, a later commit.

## Setup and checks

- **Cycle:** T = 200 µs at 4.0 MHz, NV from −X, bath 1/2ⁿ, non-selective, NV traced out → ρ_B.
- **Test A:** four bath states, each probed (±X; 3.75, 4.0, 4.25 MHz; E092's narrow excess):
  - ρ_B (zero wait, the denominator);
  - ρ_B dephased in the H_B eigenbasis → **K** (E094's share; reproduced exactly);
  - ρ_B with every element off-diagonal in the σ_z configuration basis set to zero → **Z**;
  - that diagonal state, then dephased in the H_B eigenbasis → **Z_∞**.
- **Pooling and errors:** ten seeds pooled (x averaged, then κ) and the weak five. Jackknife over the ten seeds;
  Z − K and Z_∞ − K are paired.
- **Test B:**
  - E092's job, waits 0, 0.5, …, 10 µs, then 11, …, 30, 40, 50, 100 µs and ∞, at L = 9 and 11, both W.
  - Half-time of the pooled probe narrow excess as in E092; L = 13 from E092's files with the same definition.
    Jackknife over seeds.
  - The 0.5 µs steps to 10 µs were included from the start at both sizes.
- **Checks:**
  - A: traces = 1 to 6.7e-16. The σ_z populations of the diagonal state equal those of ρ_B to 2.8e-17.
  - B: trace = 1 to 4.4e-16; bath energy constant over t_w to 1.6e-15.

## Results

### Test A: shares of the zero-wait narrow excess (ten seeds pooled ± jackknife)

| L | W | K (∞ wait) | Z (σ_z-diagonal, no wait) | Z_∞ (σ_z-diagonal, ∞ wait) | Z − K (paired) | Z_∞ − K (paired) | weak five: K / Z / Z_∞ |
|---|---|---|---|---|---|---|---|
| 9 | 0 | 0.740 ± 0.076 | 0.192 ± 0.030 | 0.104 ± 0.021 | −0.549 ± 0.077 | −0.636 ± 0.072 | 0.706 / 0.187 / 0.134 |
| 9 | 10 | 1.059 ± 0.140 | 0.536 ± 0.099 | 0.413 ± 0.085 | −0.523 ± 0.126 | −0.646 ± 0.127 | 0.980 / 0.440 / 0.390 |
| 10 | 0 | 0.617 ± 0.058 | 0.150 ± 0.017 | 0.076 ± 0.016 | −0.468 ± 0.059 | −0.541 ± 0.046 | 0.671 / 0.115 / 0.077 |
| 10 | 10 | 0.924 ± 0.041 | 0.474 ± 0.053 | 0.402 ± 0.042 | −0.450 ± 0.034 | −0.522 ± 0.034 | 0.877 / 0.420 / 0.373 |
| 11 | 0 | 0.612 ± 0.075 | 0.113 ± 0.011 | 0.073 ± 0.011 | −0.498 ± 0.069 | −0.538 ± 0.067 | 0.644 / 0.103 / 0.079 |
| 11 | 10 | 0.837 ± 0.030 | 0.375 ± 0.038 | 0.303 ± 0.027 | −0.462 ± 0.056 | −0.534 ± 0.046 | 0.856 / 0.314 / 0.277 |
| 12 | 0 | 0.531 ± 0.046 | 0.106 ± 0.019 | 0.066 ± 0.016 | −0.425 ± 0.036 | −0.466 ± 0.034 | 0.558 / 0.101 / 0.072 |
| 12 | 10 | 0.797 ± 0.036 | 0.372 ± 0.040 | 0.306 ± 0.032 | −0.425 ± 0.041 | −0.491 ± 0.032 | 0.823 / 0.313 / 0.284 |
| 13 | 0 | 0.508 ± 0.056 | 0.068 ± 0.014 | 0.043 ± 0.014 | −0.440 ± 0.045 | −0.466 ± 0.044 | 0.525 / 0.068 / 0.048 |
| 13 | 10 | 0.727 ± 0.032 | 0.293 ± 0.037 | 0.235 ± 0.031 | −0.433 ± 0.050 | −0.491 ± 0.039 | 0.770 / 0.240 / 0.205 |

- **The σ_z configuration populations do not hold the kept level.**
  - Z_∞/K is 0.08–0.14 at W = 0 and 0.32–0.44 at W = 10.
  - Z_∞ − K is −0.47 to −0.65, at 8–15 paired jackknife errors (5.1 at W = 10, L = 9).
- **The kept level is mostly in the coherences between configurations** that survive the dephasing in the H_B
  eigenbasis, i.e. in the populations of the H_B eigenstates. The configuration populations carry about a tenth of
  K at W = 0 and a third to two fifths at W = 10.
- **Z is above Z_∞ at every point.** The configuration-diagonal state carries more narrow excess before the wait
  than after.
- Z and Z_∞ fall with L at both W, like K.

### Test B: half-time of the probe's fall (ten seeds pooled; E092's definition; ± jackknife)

| L | W | t½ (µs) | share at 100 µs | share at ∞ | fall done at 3 / 10 / 30 µs |
|---|---|---|---|---|---|
| 9 | 0 | 2.9 ± 1.3 | 0.664 | 0.740 | 0.54 / 0.68 / 0.94 |
| 9 | 10 | (3.6 ± 1.4; not usable: no fall, share at 100 µs is 1.135) | 1.135 | 1.059 | — |
| 11 | 0 | 3.5 ± 0.9 | 0.625 | 0.612 | 0.35 / 0.95 / 1.06 |
| 11 | 10 | 2.5 ± 1.2 | 0.830 | 0.837 | 0.17 / 0.93 / 0.89 |
| 13 (E092) | 0 | 5.6 ± 0.7 | 0.503 | 0.508 | 0.29 / 0.71 / 0.95 |
| 13 (E092) | 10 | 4.8 ± 1.6 | 0.737 | 0.727 | 0.29 / 0.76 / 0.91 |

- **At W = 0 the half-time grows with size:** 2.9 ± 1.3, 3.5 ± 0.9, 5.6 ± 0.7 µs at L = 9, 11, 13.
  - A time proportional to n (the inverse of couplings × 16/n) would give 3.7 and 4.7 µs at L = 9 and 11 from L = 13's
    5.6. The measured values are below that by 0.6σ and 1.2σ; consistent, but not a test with these errors.
- **At W = 10 the small sizes do not give a clean fall.**
  - L = 9 has no fall: the share at 100 µs is above 1, and the curve beats between 0.9 and 1.4.
  - L = 11 falls by only 0.17 and is noisy, so its half-time (2.5 ± 1.2) is weak.
  - L = 13 is 4.8 ± 1.6.
- The curves at L = 9 and 11 are not smooth: there are beats of ±0.1–0.3 from one wait to the next (figure), where
  L = 13 is smooth. The pooled curve at small L is dominated by few levels.

## Figure

`autoresearch/figures/E097_tests.png`:
- Left: K (filled), Z (open) and Z_∞ (crosses) against L, with jackknife errors.
- Right: the probe's narrow excess over its zero-wait value against the wait, for L = 9 (dotted), 11 (dashed) and
  13 (solid), with the half-times marked.
- W = 0 is navy and W = 10 crimson.

## Comparison with E096p (Theorist)

**Prediction first opened at 19:13:20** (by `date`). That was after the table commit `facedec` (19:13:06) and its fix
`4cfde4b` (19:13:20). Read: `results.tsv` row E096p and `E096_theorist.md` section 4 (commit `274f33b`).

| line | predicted | found | verdict |
|---|---|---|---|
| A, W 10: Z between K and K + 0.15 at each L; refuted if Z < 2K/3 | 0.73–0.88 at L = 13 | Z/K = 0.51, 0.51, 0.45, 0.47, 0.40 (L = 9–13); L = 13: Z = 0.29 ± 0.04 | **refuted at every L** |
| A, W 0: Z below K; guess 0.1–0.35 at L = 13; refuted if Z ≥ K at L = 11–13 | below K | Z = 0.11, 0.11, 0.07 at L = 11–13 (K 0.61, 0.53, 0.51) | holds (below K); the guess range is missed at L = 13 (0.068 < 0.1) |
| A: Z(W 0)/Z(W 10) < 0.5 | < 0.5 | 0.36, 0.32, 0.30, 0.29, 0.23 | holds |
| B: t½ 3.5 µs (L = 9), 4.3 µs (L = 11); refuted if L = 9 within 15 % of L = 13 or longer | as stated | W 0: 2.9 ± 1.3, 3.5 ± 0.9 (L = 13: 5.6 ± 0.7); W 10: L = 9 not usable, L = 11 2.5 ± 1.2 (L = 13: 4.8 ± 1.6) | holds at W 0 (L = 9 is 48 % shorter than L = 13; within 0.5σ and 0.9σ of 3.5 and 4.3); not testable at W 10, L = 9 |

**Reading:**
- The mechanism "single-spin σ_z populations hold the mark at W = 10" is refuted:
  - the configuration-diagonal state keeps only 0.40–0.51 of K at W = 10;
  - after the wait it keeps 0.32–0.44.
- At W = 0 the configuration populations hold about a tenth of K.
- At both W, most of the kept level sits in coherences between configurations that the bath's own eigenstates
  conserve: the populations of the H_B eigenstates.
- The time line (B) agrees at W = 0, within errors too large to separate "∝ n" from other slow growth. W = 10 is
  too noisy at L ≤ 11 to test.

**The Theorist's E095 line**, read now (it is in the same section; I had kept it closed so E097 stayed blind; E095's
table was committed at `acca808`):
- "The thermal state carries at most 0.05 of the zero-wait narrow excess at both W and every size": **holds.**
  Found |share| ≤ 0.028 (W = 0, L = 10, thermal (i)), and ≤ 0.003 at W = 10.
- "… and 0.1 to 0.3 of the background excess (ln) at W = 0": **fails.**
  - In ln terms, ln(1 + B_th)/ln(1 + B_∞) for thermal (ii) is 0.76, 0.58, 0.70, 0.62, 0.70 at L = 9–13.
  - Taking B itself, the fraction is 0.52–0.73.
  - The thermal state carries well over 0.3 of the W = 0 background.
