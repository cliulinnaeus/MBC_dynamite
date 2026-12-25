# E104 (Numerics, density matrix): do far spins lower the kept level? Nearest-n series

Task received during E101 (about 19:50) and started after E101 was reported (20:11:12). Runner `MBC_density_matrix/tools/autoresearch_E104.py`, frozen at 84a9f11 before the run, with these later changes:
- dff18c3: the report reads E094's L = 13 from E092's files.
- 048b9a9: the figure drops pools with a jackknife error above 0.3.

Full output is in `E104_density_matrix_output.txt`. The figure is `autoresearch/figures/E104_nearest_n.png`.

**Blindness, disclosed:**
- The E104 lines of the predictions were in front of me before this run. Row E102p of results.tsv holds the Theorist's E104 line, and row E104 of queue.md was read with it.
- I opened both at 20:10:45 for E101's comparison, as instructed then; this run started at 20:13:18.
- So this report is **not blind** to them. The runner and statistics were fixed by the task text, not by the line.

**Addendum done in the same run:**
- Probe times 0, 4, 100, 200, 400 and 800 µs, so K and the zero-wait excess are given at t_end = 100, 200, 400 and 800 µs.
- E101 jobs at L = 9 and 10 (4 s) complete the rescaled series off the match.

## How E094's sizes were built (the rescaled series)

Each size is its own call to `export_realization.build_realization(n, seed, Ω, 100 ppm, d_min = 1 nm, W)`:
- The box is sized to hold n P1 at 100 ppm, box = (n/ρ)^(1/3), with the NV at the centre.
- The n P1 are placed by rejection sampling with the legacy MT19937 seed = realization seed.
- Couplings come from minimum-image dipolar geometry.
- Onsite fields are `default_rng(seed).uniform(−W, W, n)`.

The same seed gives the same uniform numbers in box units. So, unless a hard-core rejection falls differently, the n-P1 draw is the first n P1 of the L = 17 draw with every length scaled by (n/16)^(1/3). Every coupling is then the L = 17 one × 16/n, and the onsite fields are the first n of the L = 17 ones.

Checked against the L = 17 draw built in memory (output, first block):
- Jzz(n file) = 16/n × Jzz17[:n+1, :n+1] holds to ≤ 9e−12 in 41 of the 50 (seed, n) at n = 8–12.
- It does not hold in 9 (seed, n), where the rejection history differs and the draw is a different set of P1: (309, 8), (310, 12), (316, 10–12), (318, 8–11).

So the rescaled series is "first n in draw order, couplings × 16/n" in most cells, not "nearest n".

## New series (nearest n)

- Per seed, the L = 17 realization (16 P1) is built in memory with the same call.
- The n P1 with the largest |Jzz[0, i]| are kept, with couplings unscaled and their own onsite fields from the L = 17 draw.
- **The distance order gives a different set from the coupling order for almost every seed and n** (the dipolar angle factor):
  - 311 differs at n = 8, 9, 11, 12;
  - 313 at 9–12;
  - 315 at 8, 9, 12;
  - all other seeds at every n.
- The coupling order is used throughout.

## Setup

- Cycle 200 µs at 4.0 MHz; probe as in E101.
- States: zero wait, infinite wait (K), Z_inf (σz populations of ρ_B, then infinite wait), and a 100 µs wait.
- Ten seeds pooled, jackknife; the weak five are in the output.

## Checks

- tr ρ = 1 to 8.9e−16.
- |⟨σx⟩(0)| = 1 to 1.8e−15.
- The E101 form at t_end = 200 reproduces E094's stored K at every L = 9–13 (0.7403, 1.059, 0.6174, … identical to 4 digits; output, last two blocks).

## Run

| run | wall |
|---|---|
| E101 jobs L = 9, 10 | 4 s |
| n = 8–11 | 52 s |
| n = 12 | 407 s (84 s per job, four processes) |

Started 20:13:18, ended 20:21:03.

## K per n, ten seeds pooled ± jackknife

"unusable": the pooled zero-wait excess is near zero or negative, so K has no meaning. At n = 8, W = 0, ex0 at t_end = 200 is −10 ± 37; at n = 8, W = 10 and t_end = 400, K is 0.24 ± 5.1.

W = 0:

| n | 100 µs | 200 µs (match) | 400 µs | 800 µs |
|---|---|---|---|---|
| 8 | unusable | unusable | unusable | unusable |
| 9 | 0.58 ± 0.15 | 0.70 ± 0.17 | 0.84 ± 0.19 | 0.56 ± 0.20 |
| 10 | 0.60 ± 0.10 | 0.65 ± 0.07 | 0.59 ± 0.10 | 0.58 ± 0.08 |
| 11 | 0.52 ± 0.08 | 0.63 ± 0.06 | 0.52 ± 0.08 | 0.48 ± 0.07 |
| 12 | 0.49 ± 0.08 | 0.58 ± 0.06 | 0.46 ± 0.08 | 0.46 ± 0.07 |

W = 10:

| n | 100 µs | 200 µs (match) | 400 µs | 800 µs |
|---|---|---|---|---|
| 8 | 0.76 ± 0.12 | 0.94 ± 0.10 | unusable | 0.80 ± 0.19 |
| 9 | 0.74 ± 0.11 | 0.93 ± 0.08 | 0.75 ± 0.09 | 0.70 ± 0.09 |
| 10 | 0.66 ± 0.09 | 0.85 ± 0.07 | 0.64 ± 0.08 | 0.62 ± 0.10 |
| 11 | 0.65 ± 0.09 | 0.78 ± 0.06 | 0.65 ± 0.08 | 0.65 ± 0.08 |
| 12 | 0.62 ± 0.09 | 0.73 ± 0.07 | 0.62 ± 0.09 | 0.62 ± 0.09 |

**Paired steps in K, n = 10 → 12** (jackknife of the paired difference):

| W | 100 µs | 200 µs (match) | 400 µs | 800 µs |
|---|---|---|---|---|
| 0 | −0.105 ± 0.058 | −0.068 ± 0.055 | −0.129 ± 0.071 | −0.122 ± 0.053 |
| 10 | −0.031 ± 0.048 | −0.119 ± 0.039 | −0.025 ± 0.040 | −0.006 ± 0.031 |

Single steps n → n + 1 are in the output. From 11 to 12 at the match: −0.049 ± 0.027 (W = 0) and −0.051 ± 0.033 (W = 10).

**Rescaled series** (n = L − 1; matched from E094, off-match from the E101 form). It runs below nearest-n at W = 0 and on top of it at W = 10.

| n | W = 0, 200 µs | W = 0, 800 µs | W = 10, 200 µs | W = 10, 800 µs |
|---|---|---|---|---|
| 8 | 0.74 ± 0.08 | 0.53 ± 0.06 | 1.06 ± 0.14 | 0.75 ± 0.07 |
| 9 | 0.62 ± 0.06 | 0.49 ± 0.05 | 0.92 ± 0.04 | 0.72 ± 0.05 |
| 10 | 0.61 ± 0.07 | 0.47 ± 0.09 | 0.84 ± 0.03 | 0.70 ± 0.04 |
| 11 | 0.53 ± 0.05 | 0.42 ± 0.06 | 0.80 ± 0.04 | 0.65 ± 0.06 |
| 12 | 0.51 ± 0.06 | 0.40 ± 0.06 | 0.73 ± 0.03 | 0.62 ± 0.05 |

## Zero-wait narrow excess, background, Z_inf, share at 100 µs (nearest n)

| n | W | ex0 at 200 µs (match) | ex0 at 800 µs | bg0 at 200 µs | Z_inf (match) | share at 100 µs wait (match) | seeds with ex0 < 0.02 at 200 µs |
|---|---|---|---|---|---|---|---|
| 8 | 0 | −10 ± 37 | 17 ± 56 | 0.12 | – | – | 311, 314, 316, 318 |
| 9 | 0 | 1.74 ± 0.94 | 0.62 ± 0.15 | 0.31 | 0.09 ± 0.06 | 0.90 ± 0.23 | 311, 313, 318 |
| 10 | 0 | 1.64 ± 0.46 | 0.73 ± 0.10 | 0.33 | 0.06 ± 0.03 | 0.63 ± 0.07 | 316, 318 |
| 11 | 0 | 1.02 ± 0.15 | 0.66 ± 0.08 | 0.43 | 0.07 ± 0.02 | 0.60 ± 0.05 | 316, 318 |
| 12 | 0 | 0.83 ± 0.10 | 0.53 ± 0.03 | 0.53 | 0.05 ± 0.02 | 0.55 ± 0.06 | 316 |
| 8 | 10 | 1.79 ± 1.25 | 0.49 ± 0.18 | 0.08 | 0.43 ± 0.10 | 0.98 ± 0.17 | 315 |
| 9 | 10 | 1.55 ± 0.50 | 0.73 ± 0.10 | 0.12 | 0.39 ± 0.07 | 0.85 ± 0.09 | 318 |
| 10 | 10 | 1.13 ± 0.15 | 0.66 ± 0.06 | 0.10 | 0.35 ± 0.05 | 0.90 ± 0.08 | none |
| 11 | 10 | 0.95 ± 0.11 | 0.56 ± 0.04 | 0.10 | 0.28 ± 0.03 | 0.79 ± 0.06 | 316 |
| 12 | 10 | 0.89 ± 0.11 | 0.51 ± 0.05 | 0.12 | 0.25 ± 0.03 | 0.73 ± 0.08 | 313 |

The unscaled mark is larger at small n and shrinks toward the rescaled series' value (L = 13: 0.73 and 0.81 at the match, 0.46 and 0.48 at 800 µs) by n = 12. Off the match, Z_inf is within 0.05 of its matched value at n = 9–12 (output).

## Summary

1. **W = 0: far spins lower K, at both windows.**
   - Nearest-n K falls from n = 10 to 12 by 0.07 ± 0.06 at the match and by 0.11–0.13 (± 0.05–0.07) off it.
   - This is as steep as the rescaled series, which falls 0.10 at the match and 0.07 at 800 µs.
   - Nearest-n sits 0.03–0.11 above the rescaled series at n = 10–12.
2. **W = 10: the dependence on n is in the bump, not in the kept level.**
   - At the match K falls 0.12 ± 0.04 from n = 10 to 12.
   - Off the match it is flat: −0.006 ± 0.031 at 800 µs and −0.025 ± 0.040 at 400 µs, 0.62–0.66 from n = 10 on.
   - The rescaled series off the match falls 0.70 → 0.62 over the same n.
3. **What does not fit:**
   - n = 8 is unusable at W = 0 (four seeds without a mark).
   - Many seeds lose the mark at small n at W = 0.
   - The W = 0 off-match fall is only 1.8–2.3σ per window.

## Comparison with the prediction (seen before the run, see above)

**Theorist, E102p, E104 line: "K falls by 0.02–0.06 from n = 10 to 12 at both W". Compared at the matched window as instructed, it fails at W = 10.**
- W = 0: the fall is 0.068 ± 0.055. Just above the range, inside it within one error.
- W = 10: the fall is 0.119 ± 0.039. Above the range by 1.5σ: **fails**.
- Off the match, beside it:
  - W = 0 falls 0.105–0.129, outside the range;
  - W = 10 falls 0.006–0.031, inside or below.

The queue.md row E104 gives "against 0.11 in the rescaled series". The rescaled matched step from n = 10 to 12 here is 0.10 (W = 0) and 0.11 (W = 10).
