# E024 scan — the period of the earlier resets against the last one (exact density matrix, L = 7)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commits `8db378a` (runner, choices fixed before
the run) and `ebd66d3` (report script, statistics fixed before any number was seen; legend moved after the first
look at the figure, no number changed). Data: `MBC_density_matrix/data/echo_shift_L7/E024scan.pkl` (local).
Printed output: `autoresearch/reports/E024scan_density_matrix_output.txt`. Run time: 1158 s on 4 processes
(615 (seed, T) × 151 shifts).

Before writing the runner I read the one-line summary of the Theorist's E024 in `queue.md` (row E024). The
prediction file itself was opened only after this table was committed.

## Setup

- The cross-period chain of E023, scanned: resets 1–99 at period T′ = T + δ, the cycle that ends with reset 100 at
  period T, the cycle after reset 100 read at t = T ("A", read at T) and at t = T′ ("B", read at T′). δ = 0 is the
  ordinary m = 100 chain.
- δ: 0, ±0.05 … ±3 µs in steps of 0.05, ±4 … ±10 in steps of 1, ±12 … ±40 in steps of 4 (151 values).
- "P(d)", time profile: the ordinary chain (δ = 0) read with the same statistic at t = T + d, on the same grid.
- L = 7, ω = 4 MHz, W = 10, seeds 309–323, 41 periods T = 120 … 280 µs, K6 statistic (one 0.2 µs sample minus the
  mean over ±10 µs), error = scatter over periods / √41. W = 0 was left out: one (seed, T) takes 11 s at the
  planned 179 shifts, so 20 (seed, W) would have exceeded 30 min on 4 processes.

## Checks (all pass)

| check | worst |
|---|---|
| weighted outcomes of reset 100 = non-selective curve | 4.7e-15 MHz |
| δ = 0 against the E017 m = 100 curves | 2.6e-11 MHz |
| δ = ±40 against the E023 X+/X− curves | 0 |

## Results

Per seed (kHz, µs). "zero" = first sign change of the period mean away from δ = 0 (interpolated), per side;
"hw" = smallest |δ| beyond which |x| < |S0|/2 for good (grid value); corr over |δ| ≤ 3 µs.

| seed | S0 | A zero +/− | P zero +/− | A hw +/− | P hw +/− | corr(A, P(−δ)) | corr(A, P(δ)) | A/S0 at 4, 10, 20, 40 | B/S0 at 4, 10, 20, 40 |
|---|---|---|---|---|---|---|---|---|---|
| 309 | −5.2 ± 1.9 | 0.58 / 0.72 | 2.16 / 4.66 | 2.95 / 4 | 4 / 2.85 | 0.96 | 0.48 | 0.17, 0.09, −0.04, −0.03 | 0.90, 1.09, 0.89, 0.98 |
| 310 | −7.1 ± 3.9 | 0.60 / 0.62 | 0.39 / 0.76 | 10 / 10 | 10 / 24 | 0.63 | 0.72 | 0.02, −0.18, −0.37, −0.01 | 0.88, 1.25, 0.99, 1.19 |
| 311 | −140 ± 22 | 0.19 / 0.18 | 0.19 / 0.16 | 0.65 / 0.1 | 0.45 / 0.7 | 0.91 | 0.94 | 0.04, 0.29, 0.01, 0.07 | 0.80, 0.88, 0.74, 0.74 |
| 312 | −55 ± 10 | 0.36 / 0.35 | 0.37 / 0.39 | 0.75 / 0.75 | 1.35 / 2.55 | 0.98 | 0.98 | −0.08, −0.03, −0.21, −0.26 | 0.83, 0.83, 0.83, 0.90 |
| 313 | −64 ± 15 | 0.23 / 0.24 | 0.23 / 0.24 | 2.2 / 2.2 | 2.2 / 2.2 | 0.93 | 0.92 | 0.20, 0.03, 0.09, 0.12 | 0.92, 0.82, 0.92, 0.85 |
| 314 | −4.4 ± 1.1 | 0.85 / 0.87 | 0.79 / 0.69 | 4 / 4 | 4 / 4 | 0.98 | 0.98 | −0.09, −0.05, −0.06, 0.06 | 0.88, 0.93, 0.87, 0.90 |
| 315 | −14.9 ± 2.8 | 0.50 / 0.44 | 0.36 / 0.44 | 5 / 4 | 1.6 / 10 | 0.94 | 0.93 | 0.48, 0.05, 0.00, 0.20 | 0.93, 0.72, 1.02, 1.01 |
| 316 | −14.6 ± 3.5 | 1.77 / 1.71 | 1.62 / 1.72 | 0.45 / 0.45 | 0.4 / 40 | 0.97 | 0.96 | 0.19, 0.07, −0.10, 0.23 | 0.99, 0.95, 0.98, 0.98 |
| 317 | −17.8 ± 7.4 | 0.28 / 0.24 | 0.37 / 0.49 | 36 / 36 | 40 / 36 | 0.89 | 0.87 | −0.28, −0.37, −0.45, −0.17 | 0.88, 0.88, 1.21, 0.94 |
| 318 | −69 ± 13 | none / none | 0.61 / 0.27 | 1.7 / 2.65 | 10 / 36 | **0.20** | 0.76 | 0.22, 0.14, 0.13, 0.21 | 0.82, 0.25, 0.83, 0.81 |
| 319 | −33 ± 11 | 0.38 / 0.33 | 0.44 / 0.27 | 8 / 2.9 | 4 / 5 | 0.85 | 0.94 | −0.29, −0.09, 0.18, −0.11 | 0.91, 0.96, 0.88, 0.83 |
| 320 | −127 ± 22 | 0.11 / 0.10 | 0.10 / 0.13 | 2.55 / 2.3 | 2.5 / 3 | 0.83 | 0.88 | 0.02, −0.21, −0.21, 0.04 | 0.95, 1.12, 0.89, 0.91 |
| 321 | −85 ± 14 | 0.47 / 0.57 | 0.44 / 0.32 | 0.25 / 0.2 | 7 / 7 | 0.82 | 0.88 | 0.05, 0.13, 0.05, 0.08 | 0.49, 0.63, 0.49, 0.53 |
| 322 | −3.8 ± 0.9 | 7.19 / 4.95 | 4.98 / 4.60 | 2.25 / 2.2 | 1.65 / 1.85 | 0.93 | 0.94 | 0.28, 0.11, −0.13, 0.20 | 0.97, 0.86, 0.91, 0.92 |
| 323 | −12.5 ± 1.4 | 4.63 / 4.44 | 4.11 / 4.25 | 1.8 / 1.9 | 1.8 / 1.65 | 0.98 | 0.98 | 0.08, 0.00, 0.09, 0.06 | 0.93, 0.77, 0.84, 0.89 |

Seed means over the 15 seeds (bootstrap over seeds): corr(A, P(−δ)) 0.85 ± 0.05, corr(A, P(δ)) 0.88 ± 0.03,
rms(A − P(−δ))/rms(A) 0.54 ± 0.08. A/S0 at |δ| = 4, 10, 20, 40 µs: +0.07 ± 0.05, −0.00 ± 0.04, −0.07 ± 0.05,
+0.05 ± 0.04. B/S0: 0.87 ± 0.03, 0.88 ± 0.06, 0.88 ± 0.03, 0.89 ± 0.04.

Reading:
1. **Read at T, the echo is gone after a mismatch of a fraction of a µs** and does not come back up to 40 µs
   (A/S0 consistent with 0 from 4 µs on). The first sign change is at 0.10–0.25 µs in the strong-tilt seeds
   (320, 311, 313), 0.24–0.87 µs in 309, 310, 312, 314, 315, 317, 319, 321, and 1.7–7 µs only in 316, 322, 323
   (slow or no oscillation); 318 has none.
2. **The loss curve A(δ) is the time profile of the echo**: first sign changes of A and P agree within 0.05 µs in
   311, 312, 313, 320 and within 0.15 µs on both sides in 7 of 15 seeds; correlation 0.85 on average, ≥ 0.8 in
   13 of 15.
   The profile is nearly symmetric around T, so "mirrored" and "not mirrored" cannot be told apart
   (0.85 ± 0.05 against 0.88 ± 0.03). Exceptions: 318 (A never changes sign, correlation with P(−δ) 0.20) and
   310 (S0 is 2σ, correlation 0.63).
3. **Read at T′, the echo stays**: 0.87–0.89 of S0 at every mismatch from 4 to 40 µs, never changes sign in 14 of
   15 seeds (318 does). Below 1 because cycle 100 itself has period T, not T′. Exceptions: 321 (0.49–0.63) and 318 at 10 µs
   (0.25), where B oscillates with δ (figure).
4. Seed 318: B(δ) oscillates with amplitude ≈ S0 and period ≈ 1 µs while A stays negative; the stored comb is
   read at T′ there, not at T.

## Figures

- `autoresearch/figures/E024scan_three_curves_3us.png`: A (read at T), B (read at T′) and the mirrored profile
  P(−δ), |δ| ≤ 3 µs, every seed.
- `autoresearch/figures/E024scan_three_curves_40us.png`: the same out to 40 µs.

## Comparison with E024

The table above was committed as `743e52e` before `E024_theorist.md` was opened. E024 names the statistics but
not every estimator. I fixed these in the scoring script before computing them; they are in its docstring
(`autoresearch/reports/E024scan_vs_E024_score.py`, output `E024scan_vs_E024_output.txt`):
G(δ) = (A − S_far)/(S0 − S_far), with S_far = mean of A over |δ| = 32, 36, 40 µs, and ±δ averaged.
Frequency: the peak of the Hann power of G over |δ| ≤ 3 µs. Envelope: the largest |G| within half a tilt period.
In the first scoring pass I correlated G with the profiles before normalizing them. That gave correlations of
about −0.9, which is only the sign of a negative echo. E024 asks for both curves normalized, so each profile
is now divided by its value at d = 0. Only that changed.

W = 10, the 13 seeds 309–321 (322, 323 not predicted, as E024 says).

| E024 line | prediction | measured | verdict |
|---|---|---|---|
| short answer 2 / item 1: sign change | loss not monotonic; G ≤ −0.4 at half a tilt period in ≥ 9 of 13; wrong if G stays positive through the first tilt period in > 4 | G(half period): −0.09, −0.06, −0.37, −0.32, −0.50, +0.10, −0.53, −0.09, −0.66, +0.07, −0.62, −0.79, −0.08 (309–321). ≤ −0.4 in 5 of 13; stays positive through the first period in 1 (318) | **wrong-if not met** (oscillates, changes sign in 12 of 13); **target missed**: the swing at half a period is 0.06–0.79, not the predicted 0.83–1.0 |
| item 2: frequency | oscillation at the tilt frequency within 10 % in ≥ 9 of 12 | within 10 % in 8 of 13 (309, 310, 312, 315, 317, 318, 319, 320); 311 0.84×, 313 0.83×, 321 0.80×, 314 0.56×, 316 0.45× | **missed by one** (8 against 9); the misses are below the table, never above |
| item 3: width | half-width within ×2 in ≥ 9 of 13, Spearman ≥ 0.7; wrong if Spearman < 0.4 or all within ×2 of each other | within ×2 in 7 of 13; Spearman 0.53; measured 0.7–4.0 µs (span ×6), table 0.5–17 µs (span ×35) | **wrong-if not met; target missed.** Strong seeds fit (311 1.13×, 312 0.84×, 318 1.22×, 320 2.0×); weak-tilt seeds are 2–14× narrower than predicted (314 1.2 vs 17, 316 1.1 vs 6.4, 319 2.7 vs 7.2, 310 2.0 vs 6.8) |
| item 4: same curve three ways (held "at both W") | G = (a) profile of the cross-period chain around T′, mirrored, and (b) profile of m = 100 minus m = 1 around T; correlation ≥ 0.8 over \|δ\| ≤ 5 µs in ≥ 10 of 13 | (a) 11 of 13 (318 0.14, 321 0.77); (b) 10 of 13 (309 0.57, 318 0.71, 321 0.34). Also, from the table: A against the m = 100 profile itself, 0.85 ± 0.05 | **holds** at W = 10. W = 0 was not run |
| item 5: read at T′ | flat at the stored level beyond twice the half-width, −29 to −43 kHz in the mean at W = 10; wrong if it falls > 30 % between δ = 5 and 40 µs | mean over 15 seeds −35.6 at 5 µs, −35.2 at 40 µs (drop 1 %); −35.3 over all \|δ\| ≥ 5 | **holds** |
| part 2, point 1: stored echo sits at t = T′ | yes | B/S0 = 0.87–0.89 from 4 to 40 µs; A/S0 consistent with 0 | **holds** |
| part 2, point 2: loss curve = time profile, mirrored | yes | correlation 0.85 ± 0.05 mirrored, 0.88 ± 0.03 unmirrored (the profile is nearly symmetric, so the mirror cannot be tested) | **holds** (mirroring not decidable) |
| check that already failed: F(40) per seed | no skill | A/S0 at 40 µs: +0.05 ± 0.04 in the mean, all seeds within ±0.26 | consistent with "lost"; no per-seed test made |
| W = 0 | items 1, 4, 5; envelope as wide or narrower | not run (time limit) | not tested |

### What does not fit

1. **The swing is shallow.** At half a tilt period G goes only to −0.06 … −0.79, against the predicted −0.83 …
   −1.0. Where the oscillation is clean (312, 315, 317, 319, 320) the period is right, but the curve does not
   swing symmetrically about S_far. The static picture with a uniform comb puts too much weight on one frequency.
2. **The weak-tilt seeds lose the echo much faster than their tilt spread predicts**: 0.7–4 µs against 6–17 µs
   (314, 316, 319, 310, 309). 314 and 316 also oscillate at about half the table frequency (0.37, 0.31
   cycles/µs). Something other than the static tilt distribution sets the width there. Flip-flops (E054) are one
   candidate.
3. **Seed 318** does not follow the picture. Read at T, the echo never changes sign (correlation 0.14). Read at
   T′, it oscillates with δ, with an amplitude about S0 and a period of about 1 µs.
4. **Seed 321**: read at T′ it keeps only 0.49–0.63 of S0 (others 0.8–1.0), and both profile correlations miss.
