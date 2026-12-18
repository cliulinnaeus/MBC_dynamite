# E044 (Numerics, dynamite): how wide in probe frequency is the ±X asymmetry after one cycle?

2026-12-17. Tier A, existing pre-sweep data, one process. Script `scripts/ar_E044_tail_ratio_width.py`, numbers
`E044_numbers.json`, figure `autoresearch/figures/N2_tail_ratio_width.png`.

## Answer

**At W = 0 the asymmetry is broad; at W = 10 it is confined to ω_c.**

- **W = 0:** the mean tail ratio κ₊/κ₋ is 1.55 to 2.26 everywhere from 1 to 8 MHz. The peak at 4.0 MHz is
  small (2.15, against 1.89 and 1.75 at 3.5 and 4.5).
- **W = 10:** the mean is 1.12 to 1.19 at every point 0.5 MHz or more from 4.0, 1.30 at 3.75, and 1.80 at 4.0.
- **W = 5 is in between:** the background is 1.32 to 1.43 and the value on resonance is 1.70.

**Both parts of the prediction (9e4d7be) pass.** At W = 10, 2.0 and 3.5 MHz pass only narrowly:
1.18 ± 0.03 and 1.19 ± 0.04 against the 1.2 line.

## Data

All runs are July, read only, from `../MBC_dynamite_gpu/results`. **The files are averaged over the initial
states, so all errors come from the spread over realizations.**

| W | Runs | Probe frequencies (MHz) | Realizations × initial states | 4.0 MHz point |
|---|---|---|---|---|
| 0 | `prod_reset_L17_Omega{Od}_reset{p,m}X` | 1, 2, 3, 3.5, 4.5, 5, 6, 8 | 150 (r309–458) × **150** | `prod_cooling_L17_Omega2.828_reset{p,m}X`, a different job (chain runs B/C) of the same protocol |
| 5, 10 | `prod_reset_L17_Omega{Od}_W{W}_reset{p,m}X` | 2, 3, 3.5, 3.75, 4, 4.25, 4.5, 5, 6 | 150 × **50** | the same set |

**Missing realizations.** Some July tasks never finished, leaving only a checkpoint file.

- Up to 38 of 150 realizations are missing per point: W = 10, 3.5 MHz has 112 present.
- Realizations present at all 9 points: 148 (W = 0), 112 (W = 5), 80 (W = 10).
- The mean over that complete subset agrees with the full mean within errors at every point, so the missing
  files do not visibly bias the result.

## Method

- **Definitions:** E041, unchanged. x = ⟨E_NV(t)⟩/⟨E_NV(0)⟩; κ = −ln[x(200)/x(4)]/196 μs; TR = κ₊/κ₋.
- **Undefined:** TR is undefined if κ₊ ≤ 0 or κ₋ ≤ 0.
- **Seed mean:** the mean and median over the realizations with a defined TR. The error is std/√n.
- **Null, as in E041, on 9 points:** 4.0 MHz is "on" and the other 8 are "off".
  - Each off point in turn is compared with the median of the other 7: K_j = TR(j)/median.
  - σ_null is the std of ln K_j over all realizations × 8.
  - σ_null = 0.234 / 0.170 / 0.128 (W = 0 / 5 / 10); robust 0.109 / 0.034 / 0.035.
  - These apply to one realization at one point. They are heavy-tailed, as in E041.
- **Control:** dropped as a data test. For a maximally mixed bath, x₊(t) = x₋(t) = C(t)/C(0) by linearity, so a
  no-cycle control predicts TR = 1 and tests nothing. No such run exists anyway.

## Results

Mean TR ± error over realizations, with the percentage undefined among those present.

| ω_d (MHz) | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 1.0 | 2.07 ± 0.16 (**37 %**) | | |
| 2.0 | 2.26 ± 0.14 (12 %) | 1.61 ± 0.14 (5 %) | 1.18 ± 0.03 (3 %) |
| 3.0 | 2.01 ± 0.07 (3 %) | 1.40 ± 0.03 (2 %) | 1.14 ± 0.02 (5 %) |
| 3.5 | 1.89 ± 0.06 (3 %) | 1.90 ± 0.48 (3 %) | 1.19 ± 0.04 (6 %) |
| 3.75 | | 1.40 ± 0.03 (4 %) | 1.30 ± 0.10 (2 %) |
| 4.0 | 2.15 ± 0.08 (6 %) | 1.70 ± 0.02 (7 %) | 1.80 ± 0.06 (8 %) |
| 4.25 | | 1.39 ± 0.02 (3 %) | 1.19 ± 0.02 (3 %) |
| 4.5 | 1.75 ± 0.05 (4 %) | 1.37 ± 0.02 (2 %) | 1.15 ± 0.01 (3 %) |
| 5.0 | 1.71 ± 0.04 (5 %) | 1.37 ± 0.02 (3 %) | 1.12 ± 0.01 (3 %) |
| 6.0 | 1.63 ± 0.03 (4 %) | 1.32 ± 0.02 (2 %) | 1.12 ± 0.01 (2 %) |
| 8.0 | 1.55 ± 0.04 (3 %) | | |

**Undefined fractions** are 2 to 8 % everywhere except W = 0 at 1.0 MHz (37 %) and 2.0 MHz (12 %). At those two
points the mean is a selected sample: it leaves out the realizations whose −X or +X energy does not decay.

**Medians** are 0.1 to 0.4 below the means, which are pulled up by a tail of large single values. They show the
same shape: 1.43 to 1.98 at W = 0, 1.08 to 1.15 off resonance at W = 10.

**Outliers.** W = 5 at 3.5 MHz (1.90 ± 0.48) comes from a few realizations; the median there is 1.31.

**Plateau ratio c₋/c₊**, mean over realizations: 1.03 to 1.26 at W = 0 (largest at 1.0 and 8.0 MHz), and 1.03 to
1.09 at W = 5 and 10. It has no peak at 4.0 MHz larger than its spread across frequency.

## Against the prediction

1. **W = 0, mean TR > 1.5 over at least ±1 MHz: passes.** The values at 3.0 to 5.0 MHz are 2.01, 1.89, 2.15,
   1.75 and 1.71. It stays above 1.5 over the whole 1 to 8 MHz range.
2. **W = 10, mean TR < 1.2 at every point more than 0.25 MHz from 4.0: passes**, at 2.0, 3.0, 3.5, 4.5, 5.0 and
   6.0 MHz. 2.0 and 3.5 MHz are within 1 error of 1.2.
3. **The no-cycle control** is not a data test (see Method).

## What does not fit, or limits

- **The W = 0 peak at 4.0 MHz.** It comes from a different job than its neighbours. A step between jobs cannot
  be excluded from this data alone. The December fine scan (E041) does show a tail peak at W = 0 in r309, r310
  and r318.
- **The W = 10 background (1.12 to 1.19) is not 1.** A small broad asymmetry remains away from ω_c.
- **Errors are realization spreads** with heavy tails (see the medians). No bootstrap over initial states is
  possible on these files.
