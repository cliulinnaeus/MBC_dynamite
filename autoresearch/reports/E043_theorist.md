# E043 (Theorist): which of C2, C5 and N4 survive the fit-free numbers

2026-12-17. Existing numbers only: `E041_numbers.json` (tail ratio, plateaus) and the stored field
autocorrelators after one cycle at 4.0 MHz. Script `E043_theorist_check.py` (2 s, 4 threads), numbers
`E043_theorist_numbers.json`. Nothing is evolved. **Not blind to anything except E044**; every comparison
below was made after seeing E041, so none of it is a test. Section 6 is the only prediction.

## Short answer

| claim | verdict | number that decides |
|---|---|---|
| **C2** golden rule fails at W = 10 | **withdraw** | tail ratio over S₁(+ω)/S₁(−ω) at 4.0 MHz, per seed: median **1.04** at W = 10 (range 0.89 to 1.31), was 3.74 (1.8 to 8.5) with fitted T₋/T₊. The misfit is now at W = 0: 1.34 (up to 2.45) |
| **N4** the spectrum at the probe frequency does not explain the resonance | **withdraw for the five weak-tilt seeds, keep for 311, 314, 318** | contrast of the spectral ratio itself at W = 10: 1.30 to 1.78 in the five (tail contrast 1.35 to 1.57); 0.95 to 0.98 in 311, 314, 318 (tail 1.24 to 1.45) |
| **C5** sharp resonance only where the field is frozen | **weaken** to "the contrast grows with the frozen fraction" | contrast 1.24 to 1.25 at a frozen fraction of 0.22 to 0.26 (W = 0; 309, 310, 318), below the old threshold of 0.7. Spearman of contrast against frozen fraction +0.87 (24 points) |

- **Does the golden rule now give 1.6 on resonance? Yes.** Seed mean of S₁(+4)/S₁(−4) over the 8 seeds with a
  tail: 1.52 at W = 10 and 1.48 at W = 5, against a tail ratio of 1.62 and 1.62. With the tilt correction
  below: 1.60 and 1.55. The 1.30 of N4 was a ± 0.10 MHz band on spectra summed over seeds (recomputed here:
  1.26, 1.19, 1.20); the feature is narrower than the band and the sum is weighted towards the strongly
  coupled seeds.
- **Is a frozen field still needed? Not for a peak, yes for a peak that stands alone.** The value on
  resonance is the same at W = 5 and 10 and larger at W = 0. What the frozen field changes is the
  off-resonance level, which falls to 1.

## 1. The golden rule in tail form

Two-level NV in its dressed basis, rates down and up ∝ S₁(+ω) and S₁(−ω), R = S₁(+ω)/S₁(−ω), steady
polarization a = (R − 1)/(R + 1). Both resets relax to the same steady state, so for a slow tail
κ₊/κ₋ = (1 + a)/(1 − a) = R: the tail ratio is the spectral ratio, with no fit. With a tilt (the reset state
is not a dressed state: polarization starts at ∓cos θ, the energy is its projection):

    κ₊/κ₋ = (c + a·m)/(c − a·m),   c = ⟨cos²θ⟩ (the plateau), m = ⟨cos θ⟩.

Three versions, none with a free parameter: **GR0** = R; **GR1** with the measured plateau, m = √c; **GR2**
with c and m from the couplings (static tilt, uniform configurations). R per seed at the single frequency
±ω_d, Hann window of 200 μs (resolution about 0.045 MHz), spectra averaged over the 50 initial states.

Noise of R: the same ratio on the Haar snapshots, which must be 1, has an rms of 0.06 to 0.08 per seed and
frequency (largest 0.29). Errors of the tail ratio: E041.

Check of the tilt part (no parameter): the measured plateau against ⟨cos²θ⟩ from the couplings, 10 seeds,
Spearman 0.92 to 0.93 at every W. Within 0.12 in 8 of 10 seeds; r311 is 0.21 to 0.27 below (0.34 to 0.40
against 0.62), r316 0.12 above.

## 2. C2

**Old.** (T₋/T₊)/(S₁(+)/S₁(−)) at 4.0 MHz: median 1.37, 1.46, 3.74 for W = 0, 5, 10. Fails at W = 10.

**Restated with tail-only numbers** (8 seeds with a defined tail; 313 and 316 out):

| tail ratio over prediction | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| on resonance, GR0: median (range) | 1.34 (1.03 to 2.45) | 1.06 (0.80 to 1.65) | **1.04 (0.89 to 1.31)** |
| on resonance, GR2 | 1.32 (1.03 to 2.25) | 1.04 (0.79 to 1.59) | 0.99 (0.88 to 1.22) |
| off resonance (3.5, 4.5), GR0 | 1.28 (1.02 to 2.65) | 1.04 (0.88 to 1.30) | 0.95 (0.76 to 1.06) |
| seed mean on resonance: tail / GR0 / GR2 | 2.02 / 1.35 / 1.41 | 1.62 / 1.48 / 1.55 | 1.62 / 1.52 / 1.60 |
| seed mean off resonance: tail / GR0 / GR2 | 1.82 / 1.24 / 1.29 | 1.30 / 1.22 / 1.27 | 1.09 / 1.20 / 1.28 |

Per seed at W = 10, on resonance, tail against R: 309 1.75 / 1.97; 310 1.71 / 1.65; 312 1.61 / 1.36;
315 1.45 / 1.53; 317 1.55 / 1.56; 311 1.64 / 1.27; 314 1.52 / 1.45; 318 1.75 / 1.34.

**Verdict: withdraw.** The factor 3.7 at W = 10 was the fitted T₋/T₊. Fit-free, the bare spectrum of each
seed gives the tail ratio on resonance at W = 10 to 4 % in the median and within 31 % in every seed.

**What takes its place (post hoc, a candidate, not a claim).** The golden rule from the bare spectrum
*under*-predicts at W = 0: by 1.3 in the median, by 1.4 to 2.5 in 311, 312, 314, 318 on resonance and by 1.2
to 2.7 off it. The tilt correction hardly closes the gap (median 1.34 → 1.32). Two things do not fit at W = 10 either:
- off resonance the three tilted seeds have less asymmetry in the tail than in the spectrum (311 1.2 against
  1.3; 314 1.2 against 1.4 to 1.6; 318 1.03 to 1.13 against 1.3 to 1.5);
- in the five weak seeds the spectral ratio is 1.13 to 1.29 at 3.5 MHz and 0.88 to 1.09 at 4.5 MHz (below 1
  in 4 of 5), while the tail ratio is 1.03 to 1.08 at both. A lopsided spectrum around the resonance that
  the NV does not report. Unexplained; the difference of the two means over five seeds (0.26) is several
  times its noise (about 0.05).

## 3. N4

**Old.** S₁(+)/S₁(−) at 4.0 MHz is 1.30 at every W while the probe ratio changes, so the spectrum does not
explain the resonance.

**Restated.** Contrast of the spectral ratio itself, R(4.0) over the mean of R(3.5) and R(4.5), per seed,
next to the tail contrast K of E041:

| seed | W = 0: R contrast / K | W = 5 | W = 10 |
|---|---|---|---|
| 309 | 1.31 / 1.25 | 1.71 / 1.37 | 1.78 / 1.57 |
| 310 | 1.33 / 1.24 | 1.42 / 1.36 | 1.57 / 1.54 |
| 312 | 1.01 / 1.07 | 1.28 / 1.21 | 1.33 / 1.46 |
| 315 | 1.04 / 1.10 | 1.15 / 1.16 | 1.30 / 1.35 |
| 317 | 1.09 / 1.06 | 1.19 / 1.16 | 1.51 / 1.43 |
| 311 | 1.04 / 1.13 | 0.98 / 1.20 | **0.98 / 1.29** |
| 314 | 0.99 / 1.03 | 1.01 / 1.09 | **0.97 / 1.24** |
| 318 | 1.00 / 1.24 | 1.04 / 1.27 | **0.95 / 1.45** |

**Verdict.** Withdraw for the five weak-tilt seeds: their own bare spectrum has the peak at the probe
frequency, of the right size, growing with W as the tail peak does, down to its presence at W = 0 in 309
and 310 only. N4 was a statement about a band ratio of the disorder average, and that one is flat
(1.26, 1.19, 1.20 recomputed). **Keep, for three seeds:** in 311, 314 and 318 the bare spectrum at ±4.0 MHz
has no peak at any W, and the tail has one. That is where "the spectrum at the probe frequency does not
explain the resonance" still holds, and section 5(b) says why I expect it.

## 4. C5

**Old.** T₋/T₊ ≥ 7.3 only when C₀(200 μs)/⟨b_z²⟩ ≥ 0.7; Spearman 0.79 within W = 10.

**Restated** (frozen fraction recomputed from the Haar correlators; 8 seeds per W):
- Spearman of the tail contrast K against the frozen fraction: +0.81, +0.67, +0.86 within W = 0, 5, 10;
  +0.87 pooled (24 points).
- K ≥ 1.35 occurs only at a frozen fraction of 0.49 or more: six seeds at W = 10 (309, 310, 312, 315, 317,
  318; 0.67 to 0.79) and 309, 310 at W = 5 (0.52, 0.49).
- But K = 1.24 to 1.25 occurs at a frozen fraction of 0.22 to 0.26 (W = 0: 309, 310, 318).

**Verdict: weaken.** "Only where frozen" does not survive; a peak of 1.24 needs no frozen field. What
survives is a monotone relation, as confounded with W as before (the frozen fraction is mostly W: 0.09 to
0.38, 0.24 to 0.62, 0.42 to 0.83). And the reading changes. The value on resonance does not grow with the
frozen fraction (seed mean 2.02, 1.62, 1.62). The contrast grows because the off-resonance ratio falls
(1.82, 1.30, 1.09). So the frozen field is not what makes the resonance; it is what removes the broad part
around it.

## 5. The three side questions

**(a) Why is c₋/c₊ above 1 only in tilted seeds; does the tilt picture give 1.2 and 1.30?**
- The static tilt picture gives **exactly 1**: the plateau is ⟨cos²θ⟩ for either reset. So no.
- A ratio above 1 needs energy exchange inside the first 2 μs: part of the relaxation towards the common
  steady state has already happened when the plateau is read. That needs a P1 that is strongly coupled to
  the NV and flips within 2 μs, which only the tilted seeds have. Spearman of c₋/c₊ − 1 against ⟨sin²θ⟩:
  +0.70 to +0.72 (10 seeds, each W).
- An estimate without a fitted number, but with one measured input: take the fraction relaxed by 2 μs from
  the plateau deficit, g = 1 − c(measured)/c(couplings), and a from the bare spectrum. Then
  c₋/c₊ = [c − (c − a·m)g]/[c − (c + a·m)g]:

  | | r311 (W = 0, 5, 10) | r314 | r318 |
  |---|---|---|---|
  | estimate | 1.18, 1.13, 1.17 | 1.16, 1.007, 1.003 | 1.06, 1.14, 1.11 |
  | measured | 1.233, 1.202, 1.205 | 1.297, 1.040, 1.018 | 1.116, 1.160, 1.128 |

  Right sign, right order, the drop of r314 from W = 0 to 5 reproduced (its plateau returns to the static
  value, 0.45 → 0.61 against 0.62: disorder stops that P1 from flipping). Where the effect is large (311,
  318, 314 at W = 0) the size is low by a factor 1.2 to 2 in c₋/c₊ − 1. It fails in the weak seeds (W = 10:
  estimate 1.02 to 1.04, measured 1.001 to 1.004; their small plateau deficit is not energy exchange) and
  in r313 at W = 0 and 5 (estimate 1.00, measured 1.15 and 1.10).
- The tail of r313 and r316 rising after a −X reset is the same thing seen from the other side: the steady
  value a·m lies above the plateau c when the tilt is strong (c = 0.06 to 0.24), so the −X curve relaxes
  upwards. With R = 1.2 from the spectrum, a·m is 0.02 to 0.03 against c = 0.07 (313) and 0.11 (316, from
  couplings; 0.23 measured): too small by a factor 3 or more. Sign explained, size not.

**(b) Does the tail resonance of r318 contradict the two groups of C6? No for the data, yes for my
reading of them.**
- C6's groups are groups of the bare spectrum at ±ω_c. r318 has no peak there (contrast 0.95 to 1.04,
  section 3). That stands.
- My reading "broad seeds carry no slice" does not stand. Expected from C3: in a tilted configuration the NV
  burns at ω_b = √(ω_c² + 4b²), not at ω_c (r318: edge at 7.35 MHz), so the slice is not at ±4 MHz of the
  bare spectrum. The probing NV has the same tilt and meets the same ω_b exactly when ω_d = ω_c. The
  resonance in ω_d is then at 4.0 for every configuration, and wider by 1/cos θ.
- Seen in E041 at W = 10 (post hoc): share of the peak height still present at ± 0.0375 MHz: 0.25 to 0.31
  in the five weak seeds, 0.36 (314), 0.48 (311), 0.52 (318). Narrow part (4.0 over ± 0.0375): 1.25 to 1.39
  against 1.16 to 1.23.
- So C6 should say: two groups by where the slice sits in the bare spectrum, set by the tilt. Not: seeds
  with and without a slice.

**(c) The W = 0 tail ratio of 2 across the scan and the target question.**
- The seed mean of 2 is carried by 311, 312, 313, 314, 318 (2.0 to 4.5). The weakly tilted 309, 310, 315
  are at 1.12 to 1.32 off resonance.
- In tilted seeds the tail ratio is not a clean thermometer (plateau factor, and the excess over the golden
  rule of section 2). For the target question read the weak-tilt seeds 309, 310, 315, 317 off resonance:
  1.12 to 1.61 (W = 0), 1.06 to 1.23 (W = 5), 1.03 to 1.08 (W = 10).
- **Meaning:** at W = 0 the NV finds the bath colder at every frequency in the scan, not only at ω_c; at
  W = 10 only at ω_c. This is the off-resonance share of C6 (0.55, 0.33, 0.05) seen a second time, by the
  NV itself and without a fit. It is the answer the target question asks for, in its strongest form so
  far: broad cooling without disorder, a slice with it. Still post hoc, four seeds, a 1 MHz window.

## 6. Expected width per W, written before E044 (the only blind part)

From the bare spectra and the tilt (GR2; curves per seed at 1 to 8 MHz in the json), raised at W = 0 by the
misfit of section 2. Median tail ratio over the weak-tilt seeds 309, 310, 315, 317 (312 apart, it runs high
at W = 0), outside 4.0 ± 0.25 MHz:

| | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 1 to 2.5 MHz | 1.05 to 1.35 | 1.00 to 1.10 | 0.97 to 1.10 |
| 3 to 3.5 MHz | 1.15 to 1.6 | 1.05 to 1.25 | 1.00 to 1.10 |
| 4.5 to 6 MHz | 1.15 to 1.6 | 1.05 to 1.3 | 0.95 to 1.10 |
| 6.5 to 8 MHz | 1.1 to 1.6 | 1.05 to 1.3 | 0.95 to 1.15 |

- **W = 10: no width beyond the peak.** Full width at half height at most 0.1 MHz in the weak seeds, 0.2 in
  311, 314, 318; flat within ± 0.1 of 1 from 1 to 8 MHz otherwise.
- **W = 5:** the same peak on a broad part of half the W = 0 height, rising slowly with frequency.
- **W = 0: no peak with a width.** The broad part does not come back to 1 anywhere between 3 and 8 MHz. It
  is lower at the low end: half of its 4 MHz value (in ratio minus 1) is reached between 1.5 and 3.5 MHz on
  the low side and not at all up to 8 MHz on the high side. A width cannot be quoted; if one must, above 4 MHz.
- Tilted seeds (311, 313, 314, 316, 318): largest at the low end, where the plateau is small; κ₋ ≤ 0
  (undefined ratio) in more seeds below 3 MHz than at 4.
- **Wrong if:** at W = 0 the median over the weak-tilt seeds is below 1.10 at both 2 MHz and 7 MHz with a
  maximum near 4. Then W = 0 is also a slice, a few MHz wide, and "broad cooling without disorder" goes.
  Also wrong if at W = 10 any weak-tilt seed is above 1.2 anywhere outside 4.0 ± 0.25 MHz.

## Limits

- Every comparison in sections 1 to 5 was chosen after seeing E041. Single-frequency R per seed has a noise
  of 0.06 to 0.08; per-seed agreement closer than that means nothing.
- Eight seeds with a tail, five of them weak-tilt; one cooling frequency; the probe scan covers 3.5 to 4.5.
- The golden rule here uses the bare spectrum at ω_d. For tilted seeds the right frequency is ω_b per
  configuration; I did not do that.
- The withdrawn claims were mine (C2, C5). The fitted T₋/T₊ should not be used for any further argument.
