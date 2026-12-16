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

**Verdict: C3 is contradicted beyond r309 and r310, by the rule above.** Both seeds are "absent" at W = 10
with σ below 0.05. Neither prediction held.

Script `E010_theorist_holes.py`, numbers `E010_theorist_numbers.json`, figure
`autoresearch/figures/C3_predicted_hole_positions.png`. Statistic and thresholds unchanged from the section
above.

| seed | W | predicted | D | σ | D/σ | controls p75 / p90 | rank among controls | smoothed minimum | D heating side | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| r311 | 0 | 4.63 | −0.064 | 0.006 | −11.5 | +0.018 / +0.041 | 14 of 15 | 5.22 | −0.071 | absent |
| r311 | 5 | 4.63 | +0.008 | 0.006 | +1.4 | +0.012 / +0.038 | 7 of 15 | 4.85 | −0.013 | absent |
| r311 | 10 | 4.63 | +0.008 | 0.006 | +1.4 | +0.013 / +0.039 | 5 of 15 | 4.61 | +0.006 | absent |
| r318 | 0 | 7.35 | +0.029 | 0.030 | +0.9 | +0.033 / +0.085 | 5 of 15 | 7.29 | +0.009 | absent |
| r318 | 5 | 7.35 | +0.088 | 0.030 | +3.0 (2.96) | +0.018 / +0.043 | 1 of 15 | 7.22 | +0.002 | inconclusive |
| r318 | 10 | 7.35 | −0.037 | 0.033 | −1.1 | +0.029 / +0.045 | 13 of 15 | 6.85 | +0.116 | absent |

- **r311: no dip in any W** (predicted: at least 2 of 3, among them W = 10, D 0.05 to 0.15). The measurement is
  sharp here (σ = 0.006), so this is a clean miss, not a noisy one. At W = 0 the window sits higher than its
  flanks. The curve is flat at 0.90 to 0.95 from 4 to 6 MHz.
- **r318: no dip at W = 10** (predicted: a dip there). W = 5 is the one case that comes close: D = +0.088,
  largest of all 15 centres on that seed, but 2.96σ against the 3σ threshold, so "inconclusive" stands. W = 0 is
  absent.
- **Position criterion:** met in 4 of 6 cases (r311 W = 5 and 10; r318 W = 0 and 5), but in none of them is
  there a dip by the rule, so it carries no weight.
- **Secondary (heating-side mirror):** not testable, since there is no dip to mirror.

### The other eight seeds (context for the figure, not part of the test; these I had seen before)

Verdicts by the same rule at the predicted position, W = 0 / 5 / 10:

| seed | predicted | D (W = 0, 5, 10) | verdicts |
|---|---|---|---|
| r309 | 4.03 | +0.08, +0.17, +0.13 | inconclusive, dip, dip |
| r310 | 4.03 | +0.13, +0.19, +0.21 | dip, dip, dip |
| r312 | 4.05 | +0.01, +0.09, +0.14 | absent, inconclusive, dip |
| r315 | 4.05 | −0.02, +0.14, +0.09 | absent, dip, inconclusive |
| r317 | 4.03 | +0.07, +0.05, +0.11 | inconclusive, absent, inconclusive |
| r314 | 4.57 | +0.02, +0.04, +0.23 | inconclusive, absent, dip (6.0σ, rank 1 of 15, minimum at 4.70) |
| r313 | 13.99 | +0.19, +0.10, — | inconclusive (2.2σ), absent (1.4σ), unmeasurable; rank 1 of 20 in both measurable W |
| r316 | 13.67 | — | unmeasurable in all three W (S₀ too weak) |

Of the 30 seed × W cases: 8 dip, 8 inconclusive, 10 absent, 4 unmeasurable. All 8 dips are in seeds I had
already looked at; 7 of them are within 0.1 MHz of ω_c = 4.0 MHz, where a hole at the drive frequency and a
hole at the tilted splitting cannot be told apart. The only displaced case that passes is r314 at W = 10, one
of three W on a seed that was used for the E011 calibration.

### What this means for C3

- What the data support: a dip in S₁/S₀ at ≈ ω_c for weakly coupled seeds, clearer with disorder
  (W = 5, 10) than without.
- What they do not support: that the hole moves to the configuration-shifted splitting for strongly coupled
  seeds. The two seeds chosen to test exactly that both fail. C3 should be marked **contradicted at r311 and
  r318**, with r314 at W = 10 as its single displaced success.
- Consequence for E011: the hole-position table of E011 item 1 for 311, 314, 318 (and by extension 313, 316) at
  ω_c = 3 and 5 MHz rests on the same model and should now be read as likely wrong for those seeds. The
  plateau formula (K2) and the echo-frequency predictions do not depend on this; they use the tilt of the NV,
  not where the bath spectrum is depleted.

### Seen afterwards (post hoc, not tests)

- r318 shows a broad depression (S₁/S₀ ≈ 0.7 to 0.9) from about 5.5 to 7.4 MHz in all three W, ending in a rise
  near 7.4 MHz. A broad deficit with an edge near the predicted frequency is not what I predicted (a dip
  centred there), and the statistic is built so that features wider than about 1 MHz cancel between window and
  flanks.
- r311 at W = 10 has its lowest point at 3.2 to 3.8 MHz (≈ 0.80), below ω_c, not above.
- The statistic cannot see a hole wider than about 1 MHz. E011 called the r311 profile "smeared, width ≈ 0.6";
  I still predicted D ≥ 0.05 for it, so this does not rescue the prediction.

### Limits

- One cooling cycle, one ω_c, 10 seeds, 50 inits. S₁/S₀ is from the P1-only correlator (NV–P1 term dropped in
  the evolution of b_z), as in the production notebook.
- The controls are 15 centres on the same curve, so "rank 1 of 15" is at best a 7 % statement.
- The first two runs of the script were killed (machine overload at the time of the window crash, plus a
  stacked complex matmul that bypassed BLAS). Fixed by a 2-D product; no change to the statistic.
