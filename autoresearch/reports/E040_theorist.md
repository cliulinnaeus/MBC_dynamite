# E040 (Theorist): the echo at t = T against the full outcome history at L = 7

2026-12-17. Pen and paper plus one script (`E040_theorist_predict.py`, 0.6 s, 4 threads; numbers
`E040_theorist_numbers.json`). No Hamiltonian with the NV in it is evolved; the only matrix diagonalized is
the 64 × 64 P1-only Hamiltonian, as in E020. **Closed to both numerics arms until the density-matrix table
is on file.**

Blind to: any L = 7 result with more than the last reset resolved (none exists). Not blind to: K6 (E017),
K7 (E023), D2, and the L = 17 tables of E029, E030, E034.

## System

The systems of K6 and K7: L = 7 (NV + 6 P1, 100 ppm), couplings from the exported realization files
`R{seed}_N6_W{W}.txt`, ω = √2·Ω = 4 MHz, reset to −X, **41 periods T = 120, 124, …, 280 μs, the same T in
every cycle of a chain**. Echo statistic of K6: NV energy at t = T of the cycle after the last reset, single
0.2 μs sample, minus the mean over T ± 10 μs; plain mean over the 41 periods. Tables below: **seeds 309–313,
W = 10**. In the json also: 309–313 at W = 0, and 314–323 at W = 10.

History = outcomes of resets 1 … m, oldest first, every reset resolved (branch ρ_σ = ⟨σX|ρ|σX⟩, restart from
|−X⟩⟨−X| ⊗ ρ_σ/P_σ).

## Short answer

- **Yes.** The stored-comb picture gives a number for every history and for every conditional probability,
  and at L = 7 all of them are large enough for an exact test.
- **The step of P(+) towards the last outcome is the same picture, not an extra effect.** A label that gave +
  once is more likely to give + again: P(+ | +) − P₊ = Var(p₊)/P₊ and P(+ | −) − P₊ = −Var(p₊)/P₋, with
  p₊ the outcome probability of a label. The step and the echo are two moments of the same reweighting.
- New and testable only here: **the order of the outcomes does not matter.** Histories with the same number
  of + give the same echo and the same P(+ next). At L = 17 the older outcome counts 0.65 to 0.90 of the
  newer one; at L = 7 I predict 1, because nothing refills (K4, K7).
- The mean over outcomes is zero in the picture at every m. The recorded non-selective echo of D2 is
  outside it; I interpolate it from D2 and do not derive it.

## The picture, as used

A label survives the reset and fixes what the NV does in a cycle. Per label with static field b:
ω_b = √(ω² + 4b²), sin²θ = 4b²/ω_b², E(t) = −(ω/2)[cos²θ + sin²θ cos ω_b t], p₊ = sin²θ sin²(ω_b T/2).
A reset with outcome σ multiplies the weight of every label by p_σ:

    P(history) = ⟨Π_k p_σk⟩,   echo(history) = ⟨stat·Π p⟩/⟨Π p⟩,   P(+ next | history) = ⟨p₊·Π p⟩/⟨Π p⟩.

Retention between cycles is 1. Three variants:

| variant | labels | from |
|---|---|---|
| Z | 64 z-configurations, b_s = Σ(J₀ᵢ/4)sᵢ | couplings alone (E014; upper bound) |
| E | 64 eigenstates of the P1-only H, b_n = ⟨n\|B\|n⟩ (the part of the field constant in time) | couplings alone |
| **E+** (tables) | E, plus ε (label-independent extra probability of +) and κ (scale of the comb signal) | ε and κ per seed **calibrated on K6, one reset** |

**How E does against K6, one reset (not blind).** + branch positive in 15 of 15 seeds (measured 14 of 15;
323 is at −0.8 ± 3.4), − branch negative in 14 of 15 (312 at +0.3, below the model's own m = 0 level of
+29). Spearman of g against the measured g 0.71 (W = 10, 15 seeds). Size too large: median g 0.90 against 0.50 measured. Most of the gap is
that the real P₊ is above the model's (0.059 against 0.036 in 309, 0.421 against 0.297 in 311): extra +
outcomes that carry no comb dilute the + branch. With ε set to the measured P₊, κ comes out 0.71 to 1.07 in
14 of 15 seeds at W = 10 (323: 2.2, a seed with no tilt). At W = 0: κ 0.51 to 1.25, ε 1.5 to 2.5 times
larger; E alone is 2.7 times too large there.

| W = 10 | 309 | 310 | 311 | 312 | 313 |
|---|---|---|---|---|---|
| ε | 0.023 | 0.014 | 0.124 | 0.069 | 0.079 |
| κ | 1.00 | 0.99 | 0.72 | 0.78 | 0.86 |
| one reset, E+ (δ₊ / δ₋) | +70 / −4 | +99 / −6 | +346 / −251 | +119 / −24 | +408 / −179 |
| K6 minus its m = 0 control | +68 / −6 | +98 / −7 | +329 / −268 | +111 / −33 | +393 / −194 |

## (1), (2) Echo and Born weight per history, W = 10

δ = echo statistic of the history minus the cycle-1 (m = 0) level, kHz, variant E+. In brackets: Born weight
of **one** history of the class. Histories with the same number of + are equal in the picture, so 14 classes
cover the 30 histories.

**Predicted statistic = m = 0 control (measured: +0.2, +0.1, −25.4, +8.3, −2.6) + δ + n(m)**, with n(m) the
non-selective remainder of section (4).

| resets | number of + (histories) | 309 | 310 | 311 | 312 | 313 |
|---|---|---|---|---|---|---|
| 1 | 1 (1) | +70 [0.059] | +99 [0.061] | +346 [0.42] | +119 [0.17] | +408 [0.30] |
| 1 | 0 (1) | −4 [0.94] | −6 [0.94] | −251 [0.58] | −24 [0.83] | −179 [0.70] |
| 2 | 2 (1) | +143 [0.0053] | +179 [0.0062] | +588 [0.25] | +225 [0.039] | +706 [0.15] |
| 2 | 1 (2) | +63 [0.054] | +90 [0.055] | +7 [0.18] | +87 [0.13] | +128 [0.16] |
| 2 | 0 (1) | −8 [0.89] | −13 [0.88] | −365 [0.40] | −45 [0.70] | −268 [0.54] |
| 3 | 3 (1) | +197 [0.00066] | +231 [0.00085] | +731 [0.17] | +298 [0.011] | +876 [0.090] |
| 3 | 2 (3) | +136 [0.0047] | +171 [0.0054] | +265 [0.075] | +195 [0.028] | +440 [0.057] |
| 3 | 1 (3) | +56 [0.049] | +82 [0.049] | −186 [0.10] | +58 [0.10] | −50 [0.10] |
| 3 | 0 (1) | −12 [0.84] | −18 [0.83] | −424 [0.30] | −62 [0.60] | −318 [0.44] |
| 4 | 4 (1) | +231 [9.6e-05] | +267 [0.00014] | +819 [0.13] | +348 [0.0037] | +977 [0.062] |
| 4 | 3 (4) | +191 [0.00056] | +225 [0.00071] | +455 [0.041] | +274 [0.0076] | +661 [0.029] |
| 4 | 2 (6) | +129 [0.0041] | +162 [0.0047] | +36 [0.034] | +166 [0.020] | +218 [0.028] |
| 4 | 1 (4) | +49 [0.045] | +73 [0.045] | −300 [0.066] | +31 [0.081] | −156 [0.071] |
| 4 | 0 (1) | −16 [0.79] | −23 [0.79] | −459 [0.24] | −77 [0.52] | −349 [0.37] |

Reading it:
- **Equal outcomes add up, less than linearly.** All +: 1.7 to 2.05 times the one-reset value after two,
  2.4 to 3.3 after four. All −: in the weak seeds 309, 310, 312 nearly linear (1.9, 2.8, 3.2 to 3.6); in 311
  and 313 it saturates (1.45 to 1.5, 1.7 to 1.8, 1.8 to 1.95).
- **Mixed histories.** Weak seeds: the sum of the two one-reset values within 10 % (one + dominates). Strong
  seeds: + and − nearly cancel, 311 to +7, 313 to +128, both below the plain sum (+94, +229).
- **The dependence on the variant.** Ratios within the all-+ and all-− rows change little from E to E+
  (all + after two: 1.4 to 1.6 in E). The mixed histories of 311 and 313 change a lot: E gives +373 and +391,
  E+ gives +7 and +128. That entry rests on ε, a calibrated number used in a way K6 did not test.
- Spread over the 41 periods of a single-period value: 27 to 113 kHz for (+, +). Only the period mean is
  predicted.
- Weights below 10⁻³ (three and four + in 309, 310): fine for an exact code, of no weight in any mean.

## (3) P(+ at the next reset | history), W = 10, variant E+

| resets | number of + | 309 | 310 | 311 | 312 | 313 |
|---|---|---|---|---|---|---|
| 0 | – | 0.059 | 0.061 | 0.421 | 0.169 | 0.304 |
| 1 | 1 | 0.090 | 0.101 | 0.581 | 0.231 | 0.482 |
| 1 | 0 | 0.057 | 0.058 | 0.304 | 0.156 | 0.226 |
| 2 | 2 | 0.122 | 0.134 | 0.691 | 0.285 | 0.608 |
| 2 | 1 | 0.087 | 0.098 | 0.428 | 0.215 | 0.363 |
| 2 | 0 | 0.055 | 0.056 | 0.250 | 0.145 | 0.185 |
| 3 | 3 | 0.144 | 0.157 | 0.755 | 0.323 | 0.677 |
| 3 | 2 | 0.119 | 0.131 | 0.547 | 0.270 | 0.499 |
| 3 | 1 | 0.084 | 0.094 | 0.339 | 0.200 | 0.285 |
| 3 | 0 | 0.054 | 0.054 | 0.220 | 0.136 | 0.163 |
| 4 | 4 | 0.158 | 0.172 | 0.794 | 0.348 | 0.717 |
| 4 | 0 | 0.052 | 0.052 | 0.202 | 0.128 | 0.148 |

(Row 0 is the measured P₊ of K6 by construction. Plain means over the periods of the per-period value; all
classes with four resets are in the json.)

- **Does the step follow from the picture? Yes, in sign always:** ⟨p₊²⟩ ≥ ⟨p₊⟩² for any distribution of
  labels. Size: P(+ | +) − P(+ | −) = Var(p₊)/(P₊P₋): 0.033, 0.043, 0.277, 0.075, 0.256 (E+); 0.053, 0.055,
  0.324, 0.117, 0.311 (E, couplings alone).
- The step keeps going: every further + raises P(+ next), every − lowers it; in the strong seeds the
  increments shrink (311, all +: +0.16, +0.11, +0.06, +0.04).
- What the picture does not have: a drift of the mean P₊ with the number of resets (the NV plateau cools; K6
  has P₊ at m = 100 below m = 1 by 0.01 to 0.09). It shifts both conditional values together and leaves
  their difference.

## (4) Mean over outcomes after 1 to 4 resets

- **In the picture: zero, exactly, at every m** (Σ_σ p_σ = 1 for every label). Checked in the script: the
  Born-weighted sum of the table equals the m = 0 level to rounding, per period.
- **What is recorded is not zero** (D2), and that part is outside the picture. Interpolation between the D2
  values at m = 1 and m = 10, linear in log m. This is a guess at a curve, calibrated on D2:

| recorded echo S(m), kHz | 309 | 310 | 311 | 312 | 313 |
|---|---|---|---|---|---|
| m = 1 (D2, measured) | −1.4 | −0.8 | −42.3 | −0.6 | −18.1 |
| m = 2 | −2.2 | −1.7 | −56 | −10 | −28 |
| m = 3 | −2.6 | −2.2 | −64 | −16 | −33 |
| m = 4 | −3.0 | −2.6 | −70 | −20 | −37 |
| m = 10 (D2, measured) | −4.0 | −3.8 | −88.0 | −32.9 | −49.4 |

- n(m) = S(m) − control. I add it to every history equally. K6 found the growth in the − branch, so the
  better guess may be: all of it in histories ending in −. I cannot size that. It matters for the all-−
  rows of 309, 310, 312, where n(m) is as large as δ; hardly anywhere else.
- Exact by linearity, whatever the physics: Σ P(history)·E_history(t) = the recorded curve. A check of the
  code, not of the picture.

## (5) Wrong if (W = 10, seeds 309–313, period means, statistic minus the m = 0 control)

1. **Order.** Within a class (same m, same number of +) the echoes differ by more than 25 % of the one-reset
   split δ₊ − δ₋ (that is more than 18, 26, 149, 36, 147 kHz) in 3 or more of the 5 seeds, for m = 2 or 3.
   Then the labels forget between cycles at L = 7 too. If it fails, I expect the later outcome to count more.
2. **Signs.** All-+ positive and all-− negative at m = 1 to 4; wrong if any of the 40 values has the other
   sign, leaving out all-− of 309 and 310 if within 3 kHz of zero.
3. **Growth with equal outcomes.** (+, +) over (+): predicted 1.7 to 2.05 (E: 1.4 to 1.6). Wrong if below
   1.2 or above 2.5 in 3 or more seeds. (+,+,+,+) over (+): 2.4 to 3.3 (E: 1.8 to 2.2); wrong if below 1.5 or
   above 4 in 3 or more seeds.
4. **Saturation of all −** in 311 and 313: (−,−,−,−) over (−) predicted 1.8 to 1.95. Wrong if above 3 (no
   saturation) or below 1.2 in both.
5. **Mixed history after two resets.** Weak seeds 309, 310, 312: +63, +90, +87; wrong if outside 0.6 to 1.4
   times that in 2 of 3. Strong seeds: 311 between −90 and +150 (central +7), 313 between 0 and +270
   (central +128); wrong if above the + value of one reset divided by 1.5 (+230, +270). Variant E gives +373
   and +391 there, so that outcome would say: the label picture stands in its couplings-only form, and my ε
   (extra + outcomes that select nothing) is the wrong correction.
6. **Step of P(+).** P(+ | +) − P(+ | −) after one reset: 0.033, 0.043, 0.277, 0.075, 0.256. Wrong if zero
   or negative in any of 311, 312, 313, or off by more than a factor 2 in 3 or more of 5. After four equal
   outcomes: 311 at 0.79 (all +) and 0.20 (all −); wrong if all-+ is below 0.60 or all-− above 0.33.
7. **Born weights.** P(+, +) = 0.0053, 0.0062, 0.25, 0.039, 0.15, against the uncorrelated P₊² = 0.0035,
   0.0037, 0.18, 0.029, 0.092. Wrong if P(+, +) ≤ P₊² in 2 or more seeds.
8. **Not a test of the picture:** S(m) of section (4). The interpolation is wrong if S(4) lies outside the
   interval between S(1) and S(10) in 311, 312 or 313.

At W = 0 (json): same signs and the same symmetry predicted; sizes less safe (κ 0.5 to 1.25, ε up to 0.21).

## What comes from where

| | source |
|---|---|
| signs; rank order across seeds; order of outcomes irrelevant; Born-weighted mean zero; P step positive towards the last outcome and step₊·P₊ = −step₋·P₋; all ratios quoted for E | **couplings alone** |
| retention 1 between cycles | assumption, motivated by K4 and K7 (seen) |
| all absolute numbers in the tables (ε from the measured P₊, κ from the measured δ₊ − δ₋, m = 0 control) | **calibrated on K6**, one reset, per seed |
| S(m) for m = 2, 3, 4 | interpolated from **D2** (m = 1, 10), not derived |

Nothing here is calibrated on K7 numbers.

## (c) at L = 17: does it agree? **Not blind.**

- **Sign: yes.** In the picture P(+) must step towards the last outcome, for any label distribution.
- **Size, r313: yes, within 25 %.** With the E032 fit (q = 0.29, r = 0.92; fitted to echoes, not to
  probabilities) Var(p₊) = q·r·P₊²/2 gives +0.061 after + and −0.052 after −. Measured +0.070 and −0.068.
- **Size, r312: yes for the difference, no for the mean.** E032 (q = 0.47, r = 0.76) gives +0.025 and
  −0.004, a difference of 0.029; measured difference 0.152 − 0.119 = 0.033. But the measured values are not
  centred on 0.150: their Born-weighted mean is 0.124. The whole distribution moved down by 0.026 from the
  first reset to the second, which is the NV level at the end of the cycle dropping by about 100 kHz. That
  is a non-selective change (cooling of the plateau) and is not in the picture. Around 0.124 the steps are
  +0.028 and −0.005, ratio 5.6 against P₋/P₊ = 5.7 to 7.
- So (c) is the selection step I would have written down, plus in r312 a drift of the mean that the
  selection picture cannot give. The same drift is what section (3) leaves out at L = 7.

## Limits

- A static field per label. Everything that moves energy between NV and bath (the non-selective echo, the
  growth with m, the cooling of the plateau) is absent and enters only through D2 and ε.
- E overestimates the one-reset contrast by a factor 1.6 (W = 10) from couplings alone; the absolute numbers
  are E+ and lean on two calibrated numbers per seed. ε as a label-independent probability is the simplest
  choice, not a derived one; the mixed histories of 311 and 313 are the entries most sensitive to it.
- Retention 1 is the L = 7 assumption. If resets themselves scramble labels, the order of outcomes will
  matter (wrong-if 1).
- Five seeds, two of them (311, 313) carry most of the signal.
- Not committed by me: under `program.md` the Theorist makes no commits.
