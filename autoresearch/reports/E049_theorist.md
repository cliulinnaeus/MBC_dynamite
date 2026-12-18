# E049 (Theorist): blind prediction of the fit-free tail ratio for cooling at 3.0 and 5.0 MHz

2026-12-17. Script `E049_theorist_predict.py` (3 s, 4 threads), numbers `E049_theorist_numbers.json` (every
seed, W and probe frequency). **Closed to the dynamite arm until its block B and C table is on file.**

**What I opened.** The D1 autocorrelators after cooling at 3.0 and 5.0 MHz
(`results/nv_field_autocorr_L17_W{0,5,10}_Oc{2.121,3.536}_s1`), the Haar snapshots of the 4.0 MHz run as the
null, the couplings, the *names* of the block C configs, and `E041_numbers.json` for the calibration.
**What I did not open:** any file of the probe blocks B or C, any D2 file. Note for the dispatcher: folders
`results/detect_W*_Oc*_Od*` and the six D2 autocorrelator folders are present in the local `results/`; I saw
their names in a directory listing and read nothing in them. The script reads two explicit folder patterns.

Blind to: every probe run at 3.0 and 5.0 MHz. Not blind to: E041, E043, E044, E045, E047, E048 (4.0 MHz).

## Definitions

- Probe frequencies of block C (from the config names): ω_c + δ, δ = 0, ± 0.0125, ± 0.0375, ± 0.25, ± 0.5 MHz.
- Tail ratio κ₊/κ₋, plateau c = x(2 μs), plateau ratio c₋/c₊: as E041.
- R = S₁(+ω_d)/S₁(−ω_d) of the bare bath after the cycle, per seed, initial states averaged, Hann 200 μs.
- **GR0 = R. GR2 = (c + a·m)/(c − a·m)**, a = (R − 1)/(R + 1), c = ⟨cos²θ⟩, m = ⟨cos θ⟩ from the couplings at
  ω_d. No free parameter in either.
- **K here** = value on resonance over the median of the four points at ± 0.25 and ± 0.5 MHz. Block C has no
  points at ± 0.0625 and ± 0.125, so this is not E041's K with eight off points; at 4.0 MHz the two differ
  by a few percent.
- "Seeds with a tail": all but those listed in section 4.

**Noise of each predicted R (null).** The same ratio on the Haar snapshots of the same seeds, which must be
1: rms over seeds and the nine frequencies 0.08, 0.07, 0.06 (3.0 MHz; W = 0, 5, 10) and 0.13, 0.08, 0.11
(5.0 MHz); largest single value 0.55. So one predicted R carries ± 0.06 to ± 0.13, a predicted K about 1.4
times that, a median over eight seeds about ± 0.04. Dividing the Haar ratio out (R/R₀) did not reduce the
scatter of tail over prediction at 4.0 MHz (0.18 against 0.15 at W = 10 over all points, 0.17 against 0.16
on resonance), so I do not use it; it is in the json.

## 1. Prediction on resonance and off, per seed

On resonance **GR0 / GR2**; in brackets the median of GR0 over the four off points. Last column: K of the
spectrum itself.

**Cooling at 3.0 MHz**

| seed | W = 0 | W = 5 | W = 10 | spectral K (W = 0, 5, 10) |
|---|---|---|---|---|
| 309 | 1.49 / 1.51 [1.16] | 1.45 / 1.47 [1.09] | 2.11 / 2.17 [1.19] | 1.29, 1.33, 1.77 |
| 310 | 1.48 / 1.52 [1.25] | 1.52 / 1.56 [1.20] | 1.49 / 1.53 [1.11] | 1.18, 1.26, 1.35 |
| 312 | 1.40 / 1.43 [1.42] | 1.26 / 1.28 [1.12] | 1.70 / 1.76 [1.18] | 0.98, 1.13, 1.44 |
| 315 | 1.27 / 1.29 [1.10] | 1.30 / 1.32 [1.17] | 1.39 / 1.42 [1.16] | 1.15, 1.11, 1.20 |
| 317 | 1.26 / 1.28 [1.22] | 1.18 / 1.19 [1.10] | 1.59 / 1.64 [1.14] | 1.03, 1.07, 1.40 |
| 311 | 1.08 / 1.11 [1.09] | 1.11 / 1.15 [1.09] | 1.22 / 1.31 [1.17] | 0.99, 1.01, 1.04 |
| 314 | 1.21 / 1.31 [1.18] | 1.14 / 1.20 [1.17] | 1.22 / 1.32 [1.29] | 1.03, 0.98, 0.95 |
| 318 | 1.17 / 1.34 [1.18] | 1.21 / 1.44 [1.16] | 1.21 / 1.43 [1.23] | 0.99, 1.04, 0.98 |
| 313 | 1.00 / 1.02 | 1.08 / 1.47 | 1.08 / 1.46 | no decaying tail expected |
| 316 | 1.09 / 1.42 | 1.07 / 1.28 | 1.15 / 1.75 | no decaying tail expected |

**Cooling at 5.0 MHz**

| seed | W = 0 | W = 5 | W = 10 | spectral K (W = 0, 5, 10) |
|---|---|---|---|---|
| 309 | 1.51 / 1.51 [1.24] | 1.78 / 1.79 [1.08] | 1.82 / 1.83 [1.18] | 1.21, 1.65, 1.54 |
| 310 | 1.82 / 1.85 [1.23] | 1.80 / 1.83 [1.19] | 2.27 / 2.33 [1.02] | 1.47, 1.51, 2.24 |
| 312 | 1.31 / 1.32 [1.46] | 1.49 / 1.51 [1.03] | 1.47 / 1.48 [1.02] | 0.89, 1.46, 1.43 |
| 315 | 1.77 / 1.80 [1.67] | 1.59 / 1.61 [1.62] | 1.75 / 1.78 [1.36] | 1.06, 0.98, 1.29 |
| 317 | 1.37 / 1.38 [1.42] | 1.51 / 1.53 [1.19] | 1.52 / 1.54 [1.03] | 0.96, 1.27, 1.47 |
| 311 | 1.25 / 1.31 [1.25] | 1.26 / 1.31 [1.23] | 1.40 / 1.49 [1.35] | 1.00, 1.02, 1.04 |
| 314 | 1.60 / 1.75 [1.65] | 1.34 / 1.42 [1.37] | 1.58 / 1.72 [1.78] | 0.97, 0.98, 0.89 |
| 318 | 1.44 / 1.71 [1.39] | 1.42 / 1.68 [1.35] | 1.56 / 1.93 [1.54] | 1.03, 1.05, 1.01 |
| 313 | 0.89 / 0.70 | 1.14 / 1.51 | 1.25 / 2.01 | no decaying tail expected |
| 316 | 1.14 / 1.38 | 1.27 / 1.82 | 1.24 / 1.74 | see section 4 |

Medians over the eight seeds 309–312, 314, 315, 317, 318, on resonance, GR0 (GR2):

| | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 3.0 MHz | 1.27 (1.32) | 1.24 (1.30) | 1.44 (1.48) |
| 5.0 MHz | 1.47 (1.61) | 1.50 (1.57) | 1.57 (1.75) |

Each block C frequency per seed: `R` and `GR2` in the json, nine values each.

## 2. What I expect the measurement to be, and wrong-if lines

**(i) On resonance, W = 5 and 10. The test of the rule.** Median over the seeds with a tail of
(measured tail ratio)/GR0:

| | expected | wrong if outside |
|---|---|---|
| W = 10, at 3.0 and at 5.0 MHz | 1.04 | 0.85 to 1.25 |
| W = 5, at 3.0 and at 5.0 MHz | 1.06 | 0.85 to 1.30 |

In absolute terms: seed-median tail ratio on resonance 1.50 at 3.0 MHz and 1.63 at 5.0 MHz for W = 10
(GR0 × 1.04); 1.31 and 1.59 for W = 5. Per seed I expect 6 of 8 within ± 30 % of GR0 at W = 10.
The rule also says the tail ratio is **larger at 5.0 than at 3.0 MHz** at every W (1.57 against 1.44 at
W = 10). Wrong if the W = 10 seed median at 5.0 is below that at 3.0 by more than 0.1.

**(ii) The five weak-tilt seeds: the peak.** Tail K at W = 10: median 1.40 (3.0) and 1.47 (5.0) from the
spectrum; I expect 1.3 to 1.6. Wrong if the median is below 1.2 or above 1.8 at either frequency. Seed by
seed the spectral K is noisy (± 0.15): 310 at 5.0 MHz (2.24) will come out lower. Off resonance at W = 10
the spectrum gives 1.11 to 1.19 (3.0) and 1.02 to 1.36 (5.0); from 4.0 MHz I expect the tail below that,
**1.00 to 1.15**. Wrong if the weak-five median off resonance at W = 10 is above 1.25.

**(iii) The three tilted seeds 311, 314, 318: a peak in the tail without a peak in the spectrum.** Their
spectral K is 0.95 to 1.04 (3.0) and 0.89 to 1.05 (5.0) at every W: no peak. I predict a tail K at W = 10
of **1.2 to 1.5** in each, at both frequencies. Wrong if K is below 1.10 in 2 of the 3 at either frequency
(a seed without a defined tail does not count). On resonance their tail ratio should sit near GR2 (1.31,
1.32, 1.43 at 3.0; 1.49, 1.72, 1.93 at 5.0, ± 25 %), off resonance below it by the factor K.

**(iv) W = 0: the rule falls short again.** Expected median of tail/GR0 on resonance over the seeds with a
tail: **1.34, range 1.2 to 1.5**, at both frequencies. Wrong if it is below 1.10 at both (then the
shortfall at 4.0 MHz was particular to 4.0) or above 1.8 at either. By group: weak five 1.0 to 1.4; 311,
314, 318 at 1.4 or more in at least 2 of 3. Off resonance the weak five should read 1.2 to 1.45 (3.0) and
1.3 to 1.7 (5.0): the broad part is there, and no weak-five seed is within 0.05 of 1.
A peak at W = 0: only where the spectrum has one: 309 (K 1.29) and 310 (1.18) at 3.0; 309 (1.21) and 310
(1.47) at 5.0; tail K 1.15 to 1.4 there, below 1.15 in 312 and 317.

## 3. Peak width

Not from the spectrum (the window is as wide as the peak). From 4.0 MHz: a Lorentzian of half width
h₀ = 0.020 MHz in an untilted seed, wider by 1/cos θ with tilt, h = h₀/√(plateau). **Independent of the
cooling frequency.**

| share of the peak height left at | ± 0.0125 MHz | ± 0.0375 MHz | half width (MHz) |
|---|---|---|---|
| weak five, 3.0 and 5.0 | 0.73 to 0.77 | 0.23 to 0.27 | 0.021 to 0.023 |
| 311 (3.0 / 5.0) | 0.89 / 0.85 | 0.47 / 0.38 | 0.035 / 0.030 |
| 314 (W = 10) | 0.84 / 0.79 | 0.36 / 0.29 | 0.028 / 0.024 |
| 318 | 0.92 / 0.88 | 0.58 / 0.44 | 0.044 / 0.033 |

Wrong if the weak-five median share at ± 0.0375 MHz (W = 10) is outside 0.12 to 0.45 at either frequency,
or differs between 3.0 and 5.0 by more than 0.12; or if fewer than 2 of the 3 tilted seeds are wider than
the weak-five median at 3.0 MHz.

## 4. Seeds without a decaying tail

At 4.0 MHz the −X tail did not decay where the measured plateau was 0.24 or less.

- **313:** none at 3.0 and 5.0, every W (plateau 0.04 and 0.10).
- **316:** none at 3.0 (plateau from couplings 0.06). At 5.0 uncertain: 0.16 from couplings, and at 4.0 the
  measured plateau was twice the static one. My call: no decaying tail at W = 5 and 10, tail ratio above 2
  or of meaningless sign.
- **318 at 3.0 MHz: at risk.** Predicted plateau 0.20 to 0.23, where 316 sat at 4.0. I expect κ₋ small and
  the tail ratio above 2, possibly undefined, at one or more W. At 5.0 (0.35 to 0.39) a normal tail.
- All others decay.

Wrong if 313 has a tail ratio between 1 and 2 with κ₋ > 0 at both frequencies, or if a weak-tilt seed has
κ₋ ≤ 0 anywhere.

## 5. Plateau and plateau ratio

Plateau: c = ⟨cos²θ⟩(1 − g), g = fraction relaxed in the first 2 μs, **carried over from 4.0 MHz** per seed
and W (0.35 to 0.44 for 311, 0.27 for 314 at W = 0, 0.12 to 0.21 for 318, at most 0.13 elsewhere).
Plateau ratio with the 2-μs-exchange estimate, c₋/c₊ = [c − (c − a·m)g]/[c − (c + a·m)g], a on resonance:

| seed | plateau, couplings (3.0 / 5.0) | predicted plateau W = 0, 5, 10 (3.0; 5.0) | c₋/c₊ estimate W = 0, 5, 10 (3.0; 5.0) |
|---|---|---|---|
| 311 | 0.50 / 0.70 | 0.28, 0.29, 0.33; 0.39, 0.41, 0.46 | 1.09, 1.11, 1.16; 1.24, 1.22, 1.24 |
| 314 | 0.50 / 0.71 | 0.37, 0.49, 0.50; 0.52, 0.69, 0.70 | 1.10, 1.004, 1.003; 1.22, 1.007, 1.005 |
| 318 | 0.26 / 0.44 | 0.22, 0.20, 0.21; 0.39, 0.35, 0.36 | 1.04, 1.10, 1.08; 1.07, 1.15, 1.15 |
| weak five | 0.87 to 0.94 / 0.94 to 0.98 | 0.78 to 0.92; 0.83 to 0.96 | 1.01 to 1.04; 1.01 to 1.09 |

- At 4.0 MHz this estimate was low by a factor 1.2 to 2 in c₋/c₊ − 1 for the tilted seeds and ten times too
  high for the weak ones. So what I expect to be measured: **311 at 1.12 to 1.35, 318 at 1.07 to 1.25, 314
  at 1.13 to 1.45 at W = 0 and below 1.06 at W = 5 and 10; weak five below 1.012.**
- Flat in probe frequency: on resonance minus off within 0.01 in every seed (no resonance in the plateau).
- Wrong if 311 is below 1.05 anywhere; if 314 at W = 0 is not above its W = 5 and 10 values at both
  frequencies; if 2 or more of the weak five exceed 1.02; or if the measured plateau of the weak five
  differs from the predicted one by more than 0.10 in 2 or more seeds.

## 6. Calibrated on the 4.0 MHz comparison, and not

| not calibrated (D1 spectra and couplings only) | calibrated on 4.0 MHz (E041, E043, E044) |
|---|---|
| R, GR0, GR2 per seed, W and frequency | the expected medians of tail/GR0: 1.04, 1.06, 1.34 |
| spectral K; "no peak in the spectrum of 311, 314, 318" | tail K of 1.2 to 1.5 in 311, 314, 318 |
| plateau from couplings; ordering of widths by tilt | h₀ = 0.020 MHz; g per seed and W |
| the null R₀ | choice of R over R/R₀; the 0.24 plateau mark for "no tail" |
| "larger at 5.0 than at 3.0" | off-resonance level at W = 10 below the spectral one; weak-seed c₋/c₊ below 1.012 |

## Limits

- One number per seed and frequency with a noise of 0.06 to 0.13; the medians carry the test, single seeds
  do not.
- GR2 uses the bare spectrum at ω_d, not at the tilted splitting; for 311, 314, 318 it is right on resonance
  at 4.0 MHz within 20 % and too high off it.
- The W = 0 excess has no mechanism. Line (iv) says it repeats, not why.
- Ten seeds, eight with a tail, five weak-tilt.
