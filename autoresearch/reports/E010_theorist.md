# E010 (Theorist): is there a dip at the predicted hole positions of r311 and r318?

2026-12-16. Existing data only: `results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1`, r309–318 × 50 inits,
one cooling cycle at ω_c = 4.0 MHz.

## Prediction, written before opening the spectra at these positions

**Positions (E011 item 1, derived from the couplings).** r311: |ω| = 4.63 MHz. r318: |ω| = 7.35 MHz. Both on
the cooling side (ω < 0).

**Statistic.** Hann-window spectra, summed over inits. Window = prediction ± 0.2 MHz. Baseline = the two
flanks 0.6 to 1.0 MHz away on either side (r311: 3.63–4.03 and 5.23–5.63; r318: 6.35–6.75 and 7.95–8.35), which
do not overlap the window. Depth D = (S₁/S₀ of the flanks) − (S₁/S₀ of the window), each a ratio of band sums.
Error σ from a paired bootstrap over the 50 inits. Control: the same D at centres every 0.5 MHz from 2 to
11 MHz on the same seed and W, leaving out centres within 1.2 MHz of the prediction.

**What counts.**
- Dip: D ≥ 0.05, D ≥ 3σ, and D above the 90th percentile of that seed's controls.
- Absent: D < 2σ, or D below the 75th percentile of the controls.
- Unmeasurable: σ > 0.1 (S₀ too weak there). Anything else: inconclusive.
- Position: the minimum of S₁/S₀ smoothed over 0.2 MHz, searched within ± 0.6 MHz, lies within ± 0.25 MHz of
  the prediction.

**What I predict.**
- r311: a dip in at least 2 of the 3 W, among them W = 10. Expected D 0.05 to 0.15. The model profile is broad
  (16–84 % width 0.62 MHz), so the dip should be wide and shallow.
- r318: a dip at W = 10 and in at least 2 of the 3 W among the measurable ones. Expected D 0.05 to 0.2.
- Secondary: where there is a dip, the mirrored window on the heating side shows the opposite sign.

**Verdict rule.** C3 holds beyond r309 and r310 if both seeds pass. It is contradicted if both are absent at
W = 10 with σ below 0.05. Otherwise inconclusive.

**What I had already seen, so this is not blind.**
- On 2026-12-08 a coarse search for the most significant dip per seed (0.15 MHz smoothing, |ω| from 1.5 to
  19 MHz) returned for r311: 4.98 (W = 0), 4.58 (W = 5, ratio 0.94), 3.54 (W = 10); and for r318: 4.46, 6.22
  (ratio 0.70), 2.39. So one of three r311 cases already pointed near 4.63, and no r318 case pointed at 7.35.
- Band averages over the wide ranges 4.23–6.53 (r311: 0.97, 0.94, 0.90) and 4.89–10.46 (r318: 0.85, 0.89, 0.92).
- The E011 calibration looked only at 3.9 to 4.6 MHz.

## Result

Pending: follows below in this file.
