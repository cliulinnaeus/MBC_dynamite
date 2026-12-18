# F10 step e (E033): E028 edge statistic in D1, blind scan

step = 1 − R(c, c + 0.6) / R(c − 0.6, c); err = bootstrap ⊕ width spread; measurable if err < 0.1. Scan c ∈ [−10, −1.5] MHz in steps of 0.05. The 4.0 MHz run is the December run of E028.

## Summary (own, written before opening C3_band_theorist.*)

- **The scan's largest z is not a clean statistic.** In the seven non-test seeds it reaches 4 to 21, from holes
  near −ω_c and from noisy far wings. The fixed-centre controls are better behaved: std z 1.5–1.9, at most 2 of
  54 above 3, but one reaches +9.0 (r311, W = 10, 3.0 MHz, at c + 1, on the r311 feature below).
- **r318 at the E028 centre −7.35.** The positive step is there when cooled at 3.0 MHz (z = 3.5, 4.5, 2.9 at
  W = 0, 5, 10) as at 4.0. When cooled at 5.0 MHz it is gone (z = 1.2, 1.0, 0.8).
  - The scan puts the W = 10 edge at **−7.00, −7.30 and −8.10 MHz** for 3.0, 4.0 and 5.0 MHz: it moves outward
    with ω_c.
  - At W = 0 it is at −7.40 (3.0 and 4.0); at 5.0 MHz the largest z is at −9.05.
  - At W = 5 the scan maximum sits at the inner edge of the range (−1.5 to −1.6 MHz), not at an edge near −7.
- **r314 at W = 10: an edge that moves with ω_c.** It sits at **−4.30, −5.10 and −5.95 MHz**, with step
  +0.26, +0.30 and +0.36 (z = 8.4, 8.4, 9.6). It moves about 0.8 MHz per MHz of ω_c.
  - The E028 centre −4.57 catches it only at 3.0 MHz (z = 4.1). E028's zero at 4.0 MHz was a centre 0.5 MHz too
    close to the origin.
  - At W = 0 the step at −4.57 is negative at all three ω_c (z −3.3, −5.4, −9.2), on a smooth slope; at W = 5
    there is nothing above z = 3.
- **r311: a fixed feature, not an edge at the prediction.** At W = 0 and 10 the scan peaks at **−3.95 to −4.00
  MHz in all three runs** (z = 8–13), with a dip just below −4.6 (the negative step at the E028 centre).
  - It does not move with ω_c, so it is a structure of the seed's spectrum.
  - Read as an edge it has the wrong sign at the predicted centre; there is nothing at W = 5.
- **Post hoc, seen in the scan and not tested:** an outward shift of about 0.8 MHz per MHz is what a tilted
  splitting √(ω_c² + Δ²) gives for Δ of about 4–6 MHz. No centre was predicted from it here.

## Controls (E028's: c ± 1, ± 2 MHz in the test seeds; −7.35 in the nine others), measurable only

| Run | n | mean z | std z | z > 3 | max z |
|---|---|---|---|---|---|
| 3.0 MHz | 54 | -0.31 | 1.85 | 1 | +9.0 |
| 4.0 MHz | 54 | -0.25 | 1.51 | 1 | +3.3 |
| 5.0 MHz | 54 | -0.04 | 1.75 | 2 | +5.5 |

## Look-elsewhere null: largest z over the scan in the seven non-test seeds

| Run | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 3.0 MHz | 2.7, 2.5, 1.4, 3.2, 3.5, 2.4, 2.7 | 3.7, 4.4, 3.4, 1.7, 7.5, 2.0, 2.6 | 14.7, 7.9, 5.7, 2.3, 4.8, 2.9, 4.1 |
| 4.0 MHz | 2.8, 2.1, 1.3, 2.0, 2.4, 1.9, 4.4 | 5.4, 5.1, 2.9, 2.1, 10.9, 1.3, 2.7 | 4.9, 7.1, 4.5, 3.4, 3.8, 2.2, 2.9 |
| 5.0 MHz | 3.7, 1.6, 1.0, 3.5, 3.8, 1.5, 4.0 | 3.2, 2.5, 3.6, 2.6, 10.1, 2.3, 2.9 | 2.5, 6.3, 4.0, 2.2, 21.2, 1.7, 2.3 |

## Test seeds

| Seed | W | Run | at the E028 centre: step ± err (z) | shifts ±1, ±2 (z) | scan: best centre, step, z |
|---|---|---|---|---|---|
| r318 | 0 | 3.0 | +0.118 ± 0.034 (+3.5) | +1.9 -0.7 +2.1 -1.7 | -7.40, +0.140, 4.0 |
| r318 | 0 | 4.0 | +0.091 ± 0.033 (+2.8) | +1.0 -0.2 -0.9 -0.5 | -7.40, +0.110, 3.4 |
| r318 | 0 | 5.0 | +0.038 ± 0.033 (+1.2) | +2.7 +0.2 -1.9 -0.2 | -9.05, +0.260, 4.1 |
| r318 | 5 | 3.0 | +0.138 ± 0.031 (+4.5) | -0.6 +0.2 +0.7 -2.2 | -1.60, +0.025, 4.8 |
| r318 | 5 | 4.0 | +0.156 ± 0.037 (+4.3) | +0.3 +1.1 +0.0 -2.5 | -1.55, +0.053, 10.6 |
| r318 | 5 | 5.0 | +0.045 ± 0.047 (+1.0) | +0.9 +3.0 -0.8 -2.6 | -1.50, +0.076, 12.2 |
| r318 | 10 | 3.0 | +0.132 ± 0.045 (+2.9) | +0.5 +0.4 +1.3 -0.3 | -7.00, +0.222, 5.2 |
| r318 | 10 | 4.0 | +0.228 ± 0.035 (+6.5) | +0.8 +1.3 +1.6 -1.3 | -7.30, +0.233, 7.1 |
| r318 | 10 | 5.0 | +0.034 ± 0.045 (+0.8) | +1.3 +2.4 -0.4 +0.8 | -8.10, +0.255, 8.4 |
| r311 | 0 | 3.0 | -0.047 ± 0.006 (-8.3) | +1.1 -1.9 +2.1 -3.1 | -4.00, +0.060, 10.4 |
| r311 | 0 | 4.0 | -0.063 ± 0.006 (-11.3) | +2.2 -1.6 +1.6 -2.8 | -3.95, +0.082, 12.2 |
| r311 | 0 | 5.0 | -0.075 ± 0.006 (-12.5) | +1.3 -1.2 +1.7 -3.7 | -3.95, +0.091, 13.4 |
| r311 | 5 | 3.0 | -0.008 ± 0.007 (-1.2) | +0.2 +0.0 +2.0 -1.5 | -5.10, +0.018, 3.0 |
| r311 | 5 | 4.0 | -0.016 ± 0.006 (-2.5) | +0.9 +0.5 +0.1 -1.8 | -5.25, +0.011, 1.6 |
| r311 | 5 | 5.0 | -0.030 ± 0.007 (-4.4) | +2.1 -0.6 +1.5 -1.9 | -6.60, +0.040, 2.7 |
| r311 | 10 | 3.0 | +0.015 ± 0.011 (+1.4) | +0.7 +0.0 +9.0 -1.4 | -3.65, +0.068, 9.0 |
| r311 | 10 | 4.0 | -0.005 ± 0.009 (-0.5) | +1.3 +2.6 +2.7 -0.8 | -3.95, +0.070, 8.8 |
| r311 | 10 | 5.0 | -0.028 ± 0.008 (-3.7) | +5.5 -0.9 +1.5 -0.9 | -4.00, +0.056, 7.7 |
| r314 | 0 | 3.0 | -0.037 ± 0.011 (-3.3) | +0.3 +0.3 -3.2 -1.7 | -7.70, +0.137, 1.7 |
| r314 | 0 | 4.0 | -0.063 ± 0.012 (-5.4) | -2.0 +0.3 -3.7 -2.7 | -6.20, +0.126, 2.9 |
| r314 | 0 | 5.0 | -0.093 ± 0.010 (-9.2) | -0.5 -0.3 -4.1 -2.3 | -6.15, +0.169, 3.6 |
| r314 | 5 | 3.0 | +0.060 ± 0.025 (+2.4) | -0.6 -2.2 -1.1 -0.7 | -4.45, +0.062, 2.8 |
| r314 | 5 | 4.0 | +0.003 ± 0.034 (+0.1) | +0.4 -2.5 -0.8 -0.8 | -6.40, +0.021, 1.6 |
| r314 | 5 | 5.0 | -0.024 ± 0.045 (-0.5) | +0.3 -2.6 -0.2 -1.2 | -9.10, +0.075, 2.9 |
| r314 | 10 | 3.0 | +0.224 ± 0.054 (+4.1) | -0.8 -1.8 -3.2 -2.2 | -4.30, +0.261, 8.4 |
| r314 | 10 | 4.0 | +0.006 ± 0.068 (+0.1) | -1.0 +0.7 -2.9 -1.2 | -5.10, +0.295, 8.4 |
| r314 | 10 | 5.0 | -0.013 ± 0.044 (-0.3) | -0.4 +1.8 -2.3 -1.4 | -5.95, +0.359, 9.6 |