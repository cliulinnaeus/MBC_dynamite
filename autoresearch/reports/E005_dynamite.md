# E005 (Numerics, dynamite): is the hole at −4.0 MHz localized in 2 seeds or in 5?

2026-12-17. Tier A, analysis of existing data only.

## Question

After one cooling cycle at √2Ω_c = 4.0 MHz, in which realizations does S₁/S₀ have a dip at −4.0 MHz that stands
out against its own local baseline?

## Predictions on file

| Source | Seeds with a localized dip |
|---|---|
| Theorist | r309, r310, r312, r315, r317 (\|ω\| 4.0–4.12 MHz); r314 displaced to about 4.57; r311 smeared; none in r313, r316, r318 |
| Dispatcher | r309 and r310 only |

## Method

- **Data.** December runs `results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1`, r309–318 × i14–63, read only.
  S₀ is the Haar-state spectrum and S₁ the spectrum after one cycle. The spectrum is taken as in the notebook
  `notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb`: Hann window over 200 μs, ω grid
  0.005 MHz.
- **Windows.** Fixed before any per-seed number was seen:
  - dip: c ± 0.10 MHz;
  - flanks: c ± [0.30, 0.60] MHz;
  - R(window) = band sum of S₁ / band sum of S₀;
  - depth = 1 − R(dip) / mean of the two flank R values.
- **Errors.**
  - err_boot: bootstrap over the 50 initial states, 2 000 resamples, S₀ and S₁ resampled together.
  - err_flank: standard deviation of the depth over 9 flank choices (inner edge 0.25, 0.30, 0.35 MHz × outer edge
    0.50, 0.60, 0.70 MHz).
  - err_total = √(err_boot² + err_flank²), and z = depth / err_total.
  - A dip passes if z > 3.
- **Centres.**
  - c = −4.0: the question.
  - c = +4.0: the mirror; a peak there gives z < 0.
  - c = −2.0 and −6.0: controls, where any pass is false.
- **Scripts.** `scripts/ar_E005_dip_vs_local_baseline.py` (depth, err_boot) and `scripts/ar_E005_flank_spread.py`
  (err_flank, err_total, figure).
- **Numbers.** `autoresearch/reports/E005_dip_numbers.json` and `E005_flank_numbers.json`.

## Result

Depth at −4.0 MHz ± err_total, with z in brackets; * marks z > 3.

| Seed | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| r309 | +0.150 ± 0.033 (4.5)* | +0.241 ± 0.026 (9.3)* | +0.238 ± 0.030 (7.8)* |
| r310 | +0.130 ± 0.050 (2.6) | +0.198 ± 0.037 (5.4)* | +0.251 ± 0.041 (6.1)* |
| r311 | +0.010 ± 0.011 (1.0) | +0.004 ± 0.008 (0.5) | −0.044 ± 0.012 (−3.8) |
| r312 | −0.017 ± 0.046 (−0.4) | +0.115 ± 0.035 (3.2)* | +0.168 ± 0.052 (3.2)* |
| r313 | +0.040 ± 0.061 (0.6) | +0.025 ± 0.042 (0.6) | +0.024 ± 0.038 (0.6) |
| r314 | +0.023 ± 0.008 (2.9) | −0.049 ± 0.033 (−1.5) | +0.078 ± 0.044 (1.8) |
| r315 | +0.049 ± 0.044 (1.1) | +0.126 ± 0.020 (6.5)* | +0.074 ± 0.061 (1.2) |
| r316 | −0.038 ± 0.055 (−0.7) | +0.034 ± 0.034 (1.0) | +0.072 ± 0.025 (2.9) |
| r317 | +0.027 ± 0.039 (0.7) | +0.047 ± 0.041 (1.2) | +0.123 ± 0.054 (2.3) |
| r318 | −0.016 ± 0.020 (−0.8) | +0.001 ± 0.021 (0.1) | −0.003 ± 0.022 (−0.1) |

- **The flank choice adds little.** The median err_flank / err_boot is 0.24, so err_total is close to err_boot.
  - Passes at −4.0 change in one place only: r314 at W = 0 drops out (z 3.1 → 2.9).
- **The controls still give false passes.**
  - At −2.0 there are none: the 30 z values have a standard deviation of 1.07, as expected.
  - At −6.0 there are 2 of 30: r317 at W = 0 (z = 4.6) and r315 at W = 5 (z = 16). The standard deviation there is
    3.1.
  - Over both controls: 2 of 60 false passes, against 0.08 expected at 3 errors. The z spread is 2.4 instead of 1.
  - The errors therefore leave out part of the per-seed spectral structure, and it is not the flank choice.
  - Calibrated on the controls (z / 2.4 > 3, i.e. z > 7.1), only r309 at W = 5 and 10 passes. r310 at W = 10
    (z = 6.1) is just below.
- **Mirror at +4.0.**
  - No dip passes there except r314 at W = 0, with a depth of 0.024: shallow, and the same seed that fails at −4.0.
  - Two-sided, the hole seeds show a peak (z < −3): r309 and r310 at W = 5, and r309, r312, r317 at W = 10.
    The dip at −4.0 comes with a peak at +4.0, which the one-sided test of the first run did not count.

Reading per seed:

- **r309 and r310: established.** They pass at W = 5 and 10, the dip sits in the window in all three W (figure),
  and both have a mirror peak. r310 at W = 0 is below threshold (z = 2.6), with the same visible shape.
- **r312: marginal.** z = 3.2 at W = 5 and 10, below the control-calibrated threshold. In the figure the dip is not
  separate from a low left flank at W = 0 and 10.
- **r315: not localized.** It passes only at W = 5. That same spectrum gives the largest false pass of all at −6.0
  (z = 16): the W = 5 curve of r315 lies below 1 over the whole window and dips broadly, so what the test picks up
  is broad structure.
- **r317: no dip.** z ≤ 2.3 in every W. Only at W = 10 is there a mirror peak.
- **r311:** a negative depth at W = 10 (z = −3.8), so S₁/S₀ is slightly higher in the window than on its flanks.
  This fits "smeared", not a hole.
- **r313, r316, r318:** no dip. This agrees with both predictions.

## Figure

`autoresearch/figures/N1_dip_vs_local_baseline_v2.png` replaces the draft `N1_dip_vs_local_baseline.png`, which is
kept.

- Top two rows: S₁/S₀ per seed, three W, with the dip window (dark) and the flanks (light). No text over the
  curves.
- Bottom row: depth ± err_total per seed and W; filled circles mark z > 3, open circles z ≤ 3.

## Verdict

**The localized dip at −4.0 MHz is established in 2 seeds, r309 and r310, which supports the dispatcher's reading.**

- r312 is marginal; r315 and r317 do not hold up. The Theorist's prediction of 5 seeds is not supported.
- The Theorist's negatives (r313, r316, r318) are confirmed.
- r314 shows no displaced dip at 4.57 MHz in this test. It was not tested there, because the windows were fixed at
  4.0 before.
- The control rate (2 of 60) shows that err_boot + err_flank still underestimates the per-seed scatter by about
  2.4×. Any "z > 3" from this statistic, including those of the F8 first look on D1, should be read with that
  factor.
