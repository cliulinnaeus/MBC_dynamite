# E056 (Theorist): what sorts the ten seeds of K12

2026-12-18. **Post hoc on ten seeds.** The two groups were known before I looked for what separates them, so
sections 1 to 3 are a description that fits, not a test. Section 4 is a test on numbers not used so far; its
prediction was written before I read them.

Arithmetic only (`E056_theorist_check.py`, numbers `E056_theorist_numbers.json`): the couplings of the ten
seeds, all 65 536 P1 configurations, and the bare (Haar) field correlators at W = 0, 5, 10. Nothing evolved.
Read: K12, `E038_dynamite.md`, `E053b_dynamite.md`, my E027. No D2 result file opened; of
`E038_numbers.json` only the key names before section 4 was written. E049, E011, E013 are untouched.

## Short answer

1. **The arm's single-field tilt is a fair statement of E027 as I wrote it, and that statement is wrong.**
   The full average is a little lower (0.30 to 0.45 at 1.0 MHz in the five, against 0.38 to 0.59) but says
   the same: at 1.0 MHz the five are tilted on average. The mean tilt at ω_c does not sort the seeds.
2. **What sorts them is the share of bath configurations in which the NV sees almost no field**, F. It has
   no ω_c in it. Five seeds: 25 to 42 % of the configurations have |2b| < 0.5 MHz. The other five: 0 to 2 %.
   The mean tilt hid this because it is set by the configurations with a large field.
3. **With W: the field must also stay put.** F times the frozen fraction of the bare field gives the K12
   lists at W = 10 and W = 0 and puts 317 inside the list at W = 5. I cannot explain why 317 drops at
   W = 5; the data call that cell soft too.
4. **In the tilted seeds the on − off statistic is blind, not looking at nothing.** The NV probe carries the
   same tilt when it cools and when it probes, so its peak is at ω_c in every seed (K9). The bare spectrum is
   read at a fixed frequency and sees only the untilted configurations.
5. *Added after section 5:* the test I could run on unused numbers **does not confirm this**. For the
   tilted seeds it is inconclusive (+0.11, p 0.22). In the five that follow, F gives the list but the wrong
   line shape: the feature is narrower than the static field allows. F is a sorter that fits ten seeds, with
   a mechanism that is not established.

## 1. The tilt at ω_c: full average against the single-field estimate

⟨sin²θ⟩ = ⟨4b²/(ω_c² + 4b²)⟩ over all configurations; in brackets the single-field estimate (b² from the value
at 4.0 MHz), as E038 used it.

| seed | 1.0 MHz | 2.0 MHz | 4.0 MHz | 8.0 MHz | K12, W = 10 |
|---|---|---|---|---|---|
| 309 | 0.30 (0.38) | 0.12 (0.13) | 0.04 | 0.01 | follows |
| 310 | 0.45 (0.57) | 0.22 (0.25) | 0.08 | 0.02 | follows |
| 312 | 0.44 (0.59) | 0.23 (0.27) | 0.08 | 0.02 | follows |
| 315 | 0.40 (0.54) | 0.19 (0.22) | 0.07 | 0.02 | follows |
| 317 | 0.43 (0.58) | 0.21 (0.25) | 0.08 | 0.02 | follows |
| 311 | 0.85 (0.91) | 0.66 (0.71) | 0.38 | 0.15 (0.13) | no |
| 314 | 0.86 (0.91) | 0.66 (0.71) | 0.38 | 0.15 (0.13) | no |
| 318 | 0.95 (0.97) | 0.85 (0.88) | 0.64 | 0.36 (0.31) | no |
| 316 | 0.99 | 0.97 | 0.89 | 0.68 | no |
| 313 | 1.00 | 0.98 | 0.93 | 0.78 | no |

- The single-field estimate is too high by 0.05 to 0.15 at 1.0 MHz and right elsewhere. It changes nothing.
- 310, 312, 317 at 1.0 MHz (0.43 to 0.45) are as tilted as 311 and 314 at 4.0 MHz (0.38), and they carry
  the feature while 311 and 314 do not. 311 and 314 at 8.0 MHz (0.15) are less tilted than 309 at 1.0 MHz
  (0.30), and they carry none. **So "weak mean tilt gives a narrow slice" is dead in any form that uses
  the mean.** E027 said it at 3 to 5 MHz only, where the mean tilt and the list could not be told apart.

**What survives.** The physics of E027 is unchanged: in a configuration with field b the NV exchanges
energy at ω_b = √(ω_c² + 4b²), not at ω_c. A feature inside ω_c ± 0.10 MHz needs configurations with
4b² < 0.2·ω_c, a small field. What counts is how many such configurations there are, not the mean.

## 2. What sorts the seeds

**F(δ): the fraction of the 65 536 configurations with |2b| < δ.** Couplings only, no ω_c, no W.

| seed | largest coupling J/2 (MHz) | largest minus sum of the others | smallest \|2b\| | F(0.25) | **F(0.5)** | F(1.0) | in window at 1.0 / 4.0 / 8.0 MHz |
|---|---|---|---|---|---|---|---|
| 309 | 0.63 | −0.81 | 0 | 0.23 | **0.42** | 0.74 | 0.39 / 0.67 / 0.89 |
| 310 | 0.99 | −0.93 | 0 | 0.13 | **0.25** | 0.51 | 0.23 / 0.45 / 0.65 |
| 312 | 0.78 | −1.99 | 0 | 0.15 | **0.29** | 0.54 | 0.27 / 0.49 / 0.65 |
| 315 | 0.74 | −1.99 | 0 | 0.16 | **0.32** | 0.59 | 0.29 / 0.54 / 0.72 |
| 317 | 0.77 | −2.38 | 0 | 0.15 | **0.30** | 0.56 | 0.27 / 0.51 / 0.67 |
| 311 | 3.26 | −0.67 | 0 | 0.011 | **0.024** | 0.061 | 0.02 / 0.05 / 0.09 |
| 314 | 3.23 | +0.20 | 0.20 | 0.000 | **0.002** | 0.029 | 0.00 / 0.02 / 0.07 |
| 318 | 6.24 | +1.40 | 1.40 | 0 | **0** | 0 | 0 / 0 / 0 |
| 316 | 11.9 | +7.05 | 7.05 | 0 | **0** | 0 | 0 / 0 / 0 |
| 313 | 16.3 | +7.67 | 7.67 | 0 | **0** | 0 | 0 / 0 / 0 |

"In window": fraction of configurations whose NV splitting lies inside ω_c ± 0.10 MHz, the read-out window
of E038.

- **The five that follow have F(0.5) = 0.25 to 0.42. The others have 0 to 0.024.** A factor 10 apart, and
  the same at every ω_c.
- **Why the feature stays at 1.0 MHz:** a quarter to a third of the configurations still put the NV inside
  the window there (0.23 to 0.39). The mean tilt is high because the remaining configurations are far out.
- **Why 313, 316, 318 have nothing:** one P1 is coupled more strongly than all the others together. The
  field cannot cancel, so no configuration leaves the NV at ω_c (smallest |2b| = 1.4 to 7.7 MHz).
- **311 and 314** have one P1 at 3.2 MHz that the others can almost cancel: 2 to 9 % in the window, growing
  with ω_c. The two largest z among the five "no" seeds in K12 sit where this is largest (311 at 8.0 MHz,
  z 2.5; 314 at 6.0 MHz, z 2.7). I knew those two numbers before computing this.
- **Limit of the ten seeds.** The largest coupling, the rms field and the mean tilt at 4.0 MHz split the
  seeds just as cleanly (0.6 to 1.0 against 3.2 to 16 MHz). No seed lies in between. F is preferred only
  because it explains 1.0 MHz and has no ω_c in it; these ten seeds cannot tell it from "largest coupling
  below about 2 MHz". A seed with two strong P1 of nearly equal coupling would: large coupling, yet F > 0.

**With W.** The frozen fraction f is the part of the bare field correlator that has not decayed after
150 to 200 μs, C₀(∞)/C₀(0). It is the zero-frequency line of the bare spectrum, with no ω_c in it.

| seed | f at W = 0 / 5 / 10 | F(0.5)·f at W = 0 | at W = 5 | at W = 10 | K12 at W = 0 / 5 / 10 |
|---|---|---|---|---|---|
| 309 | 0.26 / 0.53 / 0.79 | **0.109** | **0.219** | **0.328** | yes / yes / yes |
| 315 | 0.23 / 0.45 / 0.68 | 0.072 | **0.141** | **0.216** | no / yes / yes |
| 310 | 0.22 / 0.49 / 0.77 | 0.054 | **0.121** | **0.189** | no / yes / yes |
| 317 | 0.11 / 0.41 / 0.75 | 0.031 | **0.120** | **0.220** | no / **no (soft)** / yes |
| 312 | 0.09 / 0.40 / 0.72 | 0.027 | **0.115** | **0.208** | no / yes / yes |
| 311 | 0.17 / 0.24 / 0.42 | 0.004 | 0.006 | 0.010 | no / no / no |
| 314, 318, 316, 313 | 0.16 to 0.39 / 0.30 to 0.63 / 0.57 to 0.83 | 0.000 | 0.000 | ≤ 0.001 | no / no / no |

- **One threshold, anywhere between 0.073 and 0.108, gives 29 of the 30 cells.** The miss is 317 at W = 5:
  0.120, level with 310 (0.121) and 312 (0.115), which follow. The answer does not depend on δ: with
  F(0.25) or F(1.0) the same 29 cells and the same miss.
- **Why W = 0 keeps only 309:** the field must be small and stay small for the whole cycle. At W = 0 only
  9 to 26 % of the field is frozen. 309 has the largest F and the largest f among the five.
- **Why W = 5 drops 317: I do not know.** Nothing here separates 317 from 312. K12 itself calls the W = 5
  list soft (317 passes 2 of 6 with the fixed cut and 5 of 6 against its own nulls; 315 the reverse).
- **This is a fit.** Three choices (δ, the product, the threshold) on 30 cells, of which 20 are the easy
  zeros. The thin part is five cells at W = 0. The frozen fraction alone does not sort (316: 0.39 at W = 0).
- Another reading of the W dependence, which these data cannot tell from the frozen fraction: in an
  ergodic bath each level is the upper level of one resonant pair and the lower level of another, so the
  net change is smooth in frequency. A narrow slice then needs a localized bath, whatever F is.

## 3. K9 and the reworded C6

- **K9 (probe peak at ω_c in 138 of 150 realizations) needs no small field.** In a configuration with
  field b the NV cools the bath transitions at √(ω_c² + 4b²). The probing NV, in the same configuration,
  looks at √(ω_p² + 4b²). The two agree at ω_p = ω_c for every b. The tilt drops out, so the probe has its
  peak at ω_c in every seed. That is why the NV probe finds 138 of 150 and the bare spectrum 5 of 10.
- **The bare spectrum has no such cancellation.** It is read at a fixed frequency. Where the change sits,
  quartiles of the NV splitting over configurations (MHz):

| seed | cooled at 1.0 | 2.0 | 4.0 | 6.0 | 8.0 |
|---|---|---|---|---|---|
| 309 | 1.02 to 1.28 | 2.01 to 2.21 | 4.01 to 4.12 | 6.01 to 6.08 | 8.00 to 8.06 |
| 310, 312, 315, 317 | 1.03 to 1.46 | 2.02 to 2.38 | 4.02 to 4.26 | 6.01 to 6.19 | 8.01 to 8.15 |
| 311, 314 | 1.3 to 3.1 | 2.4 to 3.9 | 4.4 to 5.5 | 6.3 to 7.2 | 8.3 to 9.0 |
| 318 | 2.8 to 5.0 | 3.4 to 5.5 | 5.0 to 7.8 | 6.8 to 9.5 | 8.6 to 11.1 |
| 316 | 9.5 to 12.5 | 9.7 to 12.7 | 10.4 to 13.2 | 11.4 to 14.0 | 12.6 to 15.0 |
| 313 | 11.0 to 16.9 | 11.2 to 17.0 | 11.8 to 17.5 | 12.8 to 18.2 | 14.1 to 19.1 |

- **So in the tilted seeds the statistic is blind in two ways.**
  1. The part that follows ω_c sits above ω_c and is spread over 1 to 3 MHz (311, 314, 318). Per 0.2 MHz
     window that is a tenth of what the five show, about one σ_W. In 313 and 316 it sits at 10 to 19 MHz
     and hardly moves with ω_c, so on − off removes it.
  2. The broad tilt of E027 (0.04 to 0.07 MHz⁻¹ in 311, 314, 316, 318, the same in every window) does not
     follow ω_c, so on − off removes it by construction.
- **There is something there.** The tail of the NV probe has a peak in 311, 314, 318 (E043). The bonds of
  the two strongest P1 carry 22 to 78 % of the bath's energy change in 311, 313, 314, 316, and about none in
  309, 310, 312, 317 (E053b). Exceptions to that split: 315 (0.32, a "narrow" seed) and 318 (−0.09).
- **E043's rewording of C6 stands and gets its number:** two groups by where the slice sits. "At ω_c" means
  F(0.5) ≥ 0.25. "Above ω_c and spread out" means F(0.5) ≤ 0.02.

## 4. Test on numbers not used so far (prediction written before reading them)

`E038_numbers.json` holds, per seed, 24 null values: the on − off statistic of the six D2 runs read at
1.5, 2.5, 5.5 and 7.0 MHz. E038 used them only as a noise floor. If the slice in 311 and 314 sits at
√(ω_c² + 4b²), these values are not pure noise: a null window that falls inside the spread of the on run
gets a positive value, one inside the spread of an off run a negative value.

**Prediction, no free parameter for the pattern.** With p_c(w) = fraction of configurations, weighted with
cos²θ, whose NV splitting under cooling at c lies in w ± 0.10 MHz:

    D_null(w; c) ∝ { p_c(w) − ½ [p_c1(w) + p_c2(w)] } / w          (c1, c2: the off runs of E038)

- **Seeds 311 and 314, W = 10, 48 values pooled:** the correlation between this pattern and the measured
  D_null is positive. Expected size per value about one σ_W, so I expect a weak correlation (0.2 to 0.5),
  not a detection in any single value.
- **Wrong if** the pooled correlation is zero or negative. Then the shifted slice is not seen; whether it
  is absent or below the floor this test cannot say.
- 318: same sign expected, weaker (its spread is 2 to 3 MHz wide). 313, 316: the pattern is identically
  zero in these windows, nothing to test.
- The five that follow: the pattern is the upper wing of their feature. One thing I already know goes
  against it: K12 reports −0.14 and −0.07 at 1.5 MHz for the 1.0 MHz run in 309 and 315, where this
  pattern gives a small positive number.

## 5. Result of that test (`E056_theorist_nulltest.py`, run after section 4 was on file)

**In one line: no support for the shifted slice in 311 and 314, and the same pattern fails outright in the
five seeds that follow.**

| seeds, W = 10 | values | correlation of D_null with the pattern | one-sided p (permutation) |
|---|---|---|---|
| 311 + 314 | 48 | +0.11 (311 alone +0.31, 314 alone +0.04) | 0.22 |
| 311 + 314 + 318 | 72 | +0.12 | 0.16 |
| 309, 310, 312, 315, 317 | 120 | **−0.36** | 1.00 |

- **311 and 314: inconclusive.** The sign is as predicted, so the wrong-if line is not met, but +0.11 on 48
  values is not different from zero and is below the 0.2 to 0.5 I expected. The predicted size was about
  one σ_W per value; these windows cannot decide it. At W = 5 and 0 the same number is +0.01 and +0.08.
- **The five: the predicted upper wing is not there.** The static-field picture says that 0.5 MHz above
  ω_c the change is still about a third of that on the window, about +0.04 MHz⁻¹. Measured at the two
  windows that test it:

| window, run | 309 | 310 | 312 | 315 | 317 |
|---|---|---|---|---|---|
| 1.5 MHz, cooled at 1.0 | −0.138 | +0.024 | +0.016 | −0.070 | 0.000 |
| 2.5 MHz, cooled at 2.0 | −0.011 | −0.062 | −0.044 | +0.048 | −0.004 |

  Three of ten are positive, six are negative, one is zero, and four of the negative ones are beyond
  2 σ_W. **So F gets the list
  of seeds right and the line shape wrong:** the feature is narrower than the spread of the NV splitting
  over configurations, and in 309 and 315 (1.0 MHz) and 310 and 312 (2.0 MHz) the neighbouring window moves
  the other way.

## 6. What does not fit, and the tests I would name

**Does not fit.**
1. **The line shape in the five** (section 5). A feature confined to less than 0.5 MHz at ω_c = 1.0 MHz,
   where the static field should spread half of it above 1.2 MHz. Either the tilted configurations exchange
   much less than cos²θ allows, or the field that tilts the NV is not static for the pairs that exchange.
   I have no derivation for the negative wing.
2. **317 at W = 5** (section 2).
3. **D against ω_c.** The share of configurations in the window rises with ω_c (309: 0.39 at 1.0 MHz to
   0.89 at 8.0 MHz). D falls in 309, 315, 317 and is flat in 310, 312. F says nothing about the size.
4. **315 and 318 in E053b:** 315 has a share of 0.32 on the bonds of the two strongest P1, 318 has −0.09.
   They sit on the wrong sides of the split.
5. **The ten seeds are not typical.** Over the 150 seeds 309 to 458 (`E056_theorist_newseeds.py`, couplings
   only), F(0.5) is ≥ 0.20 in 50, below 0.05 in 57 and **in between in 43**. Our ten have none in between.
   "Two kinds of seed, no in-between" (K12) is then a property of these ten, and the true picture is a
   continuum. This is a prediction, not a finding.

**Tests on data not used for this.**
- **A. Existing D2 spectra, tier A for the dynamite arm.** In 311 and 314 at W = 10, sum the on − off odd
  part over the whole predicted band instead of a ± 0.10 window: 2.4 to 3.9 MHz for cooling at 2.0,
  4.9 to 5.9 for 4.5, 6.3 to 7.2 for 6.0, 8.3 to 9.0 for 8.0. Predicted: positive in at least 6 of these 8
  values (fewer if a band has no spectral weight: then three quarters of the measurable ones), and zero
  in the same bands of 313 and 316. **Wrong if** half or fewer are positive. This is the
  decisive version of section 4; it has not been computed by anyone.
- **B. New seeds, tier B (needs the user).** Seeds where F and the largest coupling disagree:

| seed | largest J/2 (MHz) | second | F(0.5) | F says | "largest coupling" says |
|---|---|---|---|---|---|
| 376 | 3.03 | 2.89 | 0.155 | follows, about half the size of the five | does not follow |
| 320 | 4.42 | 3.76 | 0.118 | follows, weaker | does not follow |
| 332 | 1.50 | 0.41 | 0.037 | weak or none | follows |
| 398 | 2.00 | 0.54 | 0.042 | weak or none | follows |

  One cooling cycle at two frequencies and the field spectrum, W = 10, these four seeds. **Wrong if** 332
  and 398 both follow and 376 and 320 both do not. That would leave "all couplings small" as the sorter and
  remove F.

## Files

`E056_theorist_check.py` (sections 1 to 3), `E056_theorist_nulltest.py` (section 5),
`E056_theorist_newseeds.py` (section 6), with `E056_theorist_numbers.json`, `E056_theorist_nulltest.json`,
`E056_theorist_newseeds.json`. Not committed by me.
