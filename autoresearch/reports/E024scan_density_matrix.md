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

(After this table is committed.)
