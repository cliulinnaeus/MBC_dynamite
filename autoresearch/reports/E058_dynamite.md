# E058 (dynamite): band-summed on-off test in the tilted seeds (E056 test A) on the D2 spectra

Script `scripts/ar_E058_band_on_off.py`, committed as e667044 before its first run; not changed since. Numbers in
`E058_numbers.json`; figure `autoresearch/figures/E058_band_on_off.png`. Data are the existing December S₀ and the
D1/D2 S₁ (r309–318 × i14–63), so this is tier A analysis only.

## What was fixed before computing (in the script)

- **Statistic.** E038's statistic, unchanged except the window:
  - R(±B) = band sum of ⟨S₁⟩ / band sum of ⟨S₀⟩ over ±[lo, hi];
  - β = ln[R(+B)/R(−B)]/w_B, where w_B is the band centre;
  - D = β(run c) − ½[β(c₁) + β(c₂)], with E038's off runs;
  - err from 2000 paired bootstrap resamples of the initial states (rng 38).
- **On bands:** 2.0 → [2.4, 3.9]; 4.5 → [4.9, 5.9]; 6.0 → [6.3, 7.2]; 8.0 → [8.3, 9.0] MHz.
- **Null bands:**
  - (a) the on band shifted up by its own width;
  - (b) the on bands of the other three runs, evaluated on this run.
  - Dropped wherever a slice can sit: a null band that contains an off run's ω_c, or that is an off run's own band.
  - That leaves 11 null values per seed and W: 4 for 2.0, 4 for 4.5, 1 for 6.0, 2 for 8.0.
- **Measurable:** E038's rule on the band. The S₀ weight must be ≥ 0.005 % of the seed's total at both +B and −B, and err ≤ 0.05.
- **Pass:** z = D / √(err² + rms²) > 3, where rms is over that seed's null values.
- **Prediction:** "zero" in 313 and 316 is read as |z| ≤ 3.
- **Secondary, not part of the rule, fixed in advance:** two on bands contain the cooling frequency of one of their own off runs (3.0 lies in [2.4, 3.9] and 5.0 in [4.9, 5.9]). For these, D is also given with that off run dropped.

## W = 10, the test

| Seed | 2.0: [2.4, 3.9] | 4.5: [4.9, 5.9] | 6.0: [6.3, 7.2] | 8.0: [8.3, 9.0] | null rms (n) |
|---|---|---|---|---|---|
| r311 | +0.003 ± 0.002 (z +0.4) | +0.002 ± 0.001 (+0.3) | +0.017 ± 0.001 (+2.2) | **+0.042 ± 0.003 (+5.1)** | 0.008 (11) |
| r314 | +0.017 ± 0.003 (+1.4) | +0.019 ± 0.006 (+1.5) | **+0.045 ± 0.005 (+3.6)** | +0.030 ± 0.010 (+1.9) | 0.011 (11) |
| r313 | +0.001 (+0.2) | −0.001 (−0.1) | −0.003 (−0.5) | +0.012 (+1.9) | 0.004 |
| r316 | −0.000 (−0.0) | −0.001 (−0.2) | +0.011 (+1.6) | +0.005 (+0.8) | 0.005 |

Units are MHz⁻¹. All 16 values are measurable.

**Verdict by the rule on file: holds.**
- 311 and 314 are positive in 8 of 8 values. The rule needs 6; it is wrong at 4 or fewer.
- 313 and 316 have |z| ≤ 3 in 4 of 4 each.

**Nulls.** The pass rule is crossed (|z| > 3) by 1 of 110 null values at W = 10, 1 of 110 at W = 5 and 2 of 104 at W = 0. At W = 10, 8 of the 22 null values of 311 and 314 are positive, and 46 of 110 over all seeds.

## What does not fit, or limits the result

1. **Only two of the eight values pass the cut:** r311 at 8.0 (z 5.1) and r314 at 6.0 (z 3.6).
   - In the 2.0 and 4.5 bands the positive values are small: 0.002–0.003 for r311, 0.017–0.019 for r314. They do not stand out from the null scatter.
   - The rule counts signs only, so it holds on signs.
2. **The sign is not specific to W = 10.** 311 and 314 are positive in 6 of 8 at W = 0 and in 7 of 8 at W = 5.
   - At W = 0 the passes are r311 at 8.0 (z 5.8) and r314 at 6.0 (3.3).
   - At W = 5 they are r311 at 6.0 (3.2) and 8.0 (7.6), and r314 at 8.0 (3.1).
   - The E056 slice, if this is it, does not need disorder.
3. **The off runs bias the 2.0 and 4.5 bands down.** The off run at 3.0 (or 5.0) has its own −ω_c dip and +ω_c peak inside the band. That raises its β and lowers D.
   - Dropping that off run (secondary) raises the W = 10 values to r311 +0.023 (z 2.9) and +0.012 (1.5), and r314 +0.047 (3.9) and +0.070 (5.4).
   - With it, 314 passes in 3 of 4 bands and 311 in 2 of 4.
   - The same change also lifts r313 and r316 to +0.008 to +0.014 (z ≤ 1.6). They stay "zero".
4. **Contrast, the five weak seeds (not part of the rule).** At W = 10 the 2.0 band is strongly negative in four of them: r309 −0.035 (z −5.6), r310 −0.033 (−5.6), r312 −0.026 (−4.7), r317 −0.016 (−3.2).
   - This is the bias of item 3. Their own 3.0 MHz hole and mirror peak sit in the off run.
   - With the secondary off run, r309 becomes +0.020 (+3.2) and the other three come out between −0.006 and +0.007.
   - Otherwise the weak seeds sit near zero, except r315: +0.019 at 6.0 (z 4.1) and −0.014 at 4.5 (−3.2).
   - Weak seeds positive: 6 of 20 at W = 10, against 8 of 8 for 311 and 314.

## Reading

The band-summed odd part is positive in every band of 311 and 314 at W = 10, and nothing passes the cut in 313 or 316. This is what E056 test A asked for.

Its strength rests on two bands: 8.0 for r311 and 6.0 for r314. With E038's off runs, the 2.0 and 4.5 bands are near zero and below the null scatter. With the in-band off run removed, r314 passes there too.

The same signs at W = 0 and W = 5 say the slice is not created by disorder.
