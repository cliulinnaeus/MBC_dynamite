# E032 (Theorist): the echo at L = 17 as a function of the history of reset outcomes

2026-12-17. Pen and paper plus one enumeration in numpy (`E032_theorist_predict.py`, 7 s, numbers
`E032_theorist_numbers.json`). Inputs: the two tables of E029 only. Written before any chain with four or
more cycles was sorted by history; `reports/E030_*` not read.

## Short answer

- **Yes, the table is what the stored-comb picture gives, in its product form.** The outcome of a reset does
  not add a signal, it reweights the bath: s(T | history) is a posterior mean with one factor per reset.
  Additivity is the weak-comb limit of that.
- A model with three numbers per seed (fraction of slow bath labels q, their retention per period r, signal
  scale Z) fitted to the six numbers of E029 reproduces them to 2.6 kHz rms (r312) and 11.6 kHz rms (r313).
  That is a fit, not a test. The test is the chain with more resets, numbers below.
- **Age.** The reset two periods back counts 0.90 (r313) and 0.65 (r312) of the last one. In the model the
  slow labels keep their phase with r = 0.92 and 0.76 per period, a lifetime of 2400 and 730 μs. My E024
  estimate (400 μs, range 230 to 1100) holds for r312 and is too short by a factor 2 or more for r313.
- **Born-weighted mean.** In this picture it is the cycle-1 level after any number of resets, exactly.

## (a) Form

**Derivation.** Take the picture of K7: the bath carries a label that survives the reset (static model: the
z-configuration, with tilt angle θ and phase φ = ω_b T). For a given label the NV restarts from −X in every
cycle and does the same thing, so the outcome probability at the end of a cycle, p_σ(label), and the sharp
part of the NV energy at t = T, z(label) = −Z cos φ, are fixed functions of the label. A reset with outcome
σ multiplies the weight of each label by p_σ. After m resets

    s(T | σ₁ … σ_m) = base + E[ z · Π_k p_{σ_k} ] / E[ Π_k p_{σ_k} ],      P(history) = E[ Π_k p_{σ_k} ].

Products of weights, not sums of signals. Three consequences that need no parameter:

1. **Born-weighted mean.** Σ_σ p_σ = 1 for every label, so Σ_histories P(history)·s = base + E[z] = base. The
   outcome-resolved echoes cancel exactly, for any m.
2. **One reset, ratio of the two outcomes.** s₊ − base = −(P₋/P₊)(s₋ − base). Measured (not blind):
   r312: 43.1 / 7.4 = 5.8 against P₋/P₊ = 6.1; r313: 291 / 261 = 1.12 against 1.17.
3. **Weak comb.** If p_σ = P_σ(1 + small), the product is a sum: s − base = Σ_k u(σ_k)·ρ(age_k), with
   u(+) = −(P₋/P₊)·u(−) and ρ the retention. The first correction makes same-sign histories sub-additive and
   mixed histories super-additive.

**The E029 tables in that form** (σ₂ = older, σ₃ = newer reset, kHz):

    r313:  s = 26 + 247 σ₃ + 223 σ₂ − 7 σ₂σ₃
    r312:  s = 31 + 25.5 σ₃ + 16.5 σ₂ − 5 σ₂σ₃

So the r312 table is additive too, once the offset is kept: the cross term is 20 % of the newer weight. The
offset is there because + is the rare outcome (P₊ = 0.14) and carries the larger shift. The cross term is
negative in both seeds, as consequence 3 says.

**The comb is not weak in r313.** With every label carrying the comb, two equal outcomes would give 4/3 of
one (static model with full tilt: ½ → ⅔ of the full signal). Measured is 1.68 (+) and 1.73 (−). Purely
additive with equal weights gives 2. Both are wrong; what gives 1.7 is a **slow fraction**: a fraction q of
the labels keeps its phase from one cycle to the next and carries the comb with full contrast, the rest
loses it within a period and only dilutes the probabilities. Then two equal outcomes give 4/(2 + q) of one:
1.73 for q = 0.31, and mixed histories give zero. One number from cycle 2 (q r = 0.30) therefore gives the
cycle-3 table of r313 as about ±480, 0, 0, against +488, −451, +9, +57.

**Model used for the numbers.** Slow labels (fraction q): p₊ = P₊(1 − cos φ), signal −Z cos φ, phase kept
between consecutive cycles with probability r, redrawn otherwise. Fast labels: p₊ = P₊, no signal. P₊ and
base from E029 (0.14, −2.3 kHz for r312; 0.46, +0.5 kHz for r313). Fit of q, r, Z to the six numbers:

| seed | q | r | Z (kHz) | fitted (measured): +, −, ++, +−, −+, −− | rms |
|---|---|---|---|---|---|
| r312 | 0.47 | 0.76 | 264 | +45 (+40), −10 (−10), +68 (+68), +27 (+27), +40 (+44), −16 (−16) | 2.6 |
| r313 | 0.29 | 0.92 | 2208 | +295 (+292), −250 (−260), +499 (+488), +23 (+9), +72 (+58), −439 (−451) | 11.6 |

**What does not fit.**
- r313: both mixed histories come out 14 kHz too high, and the − branch 10 too low in size. The model has one
  tilt angle for all labels; the real distribution of sin²θ is not in it.
- r312: the one-reset + echo is 5 kHz too high and (−, +) 4 too low. In the data the echo after a + outcome is
  larger in cycle 3 than in cycle 2 even when the older outcome was − (+44.5 against +40). A pure selection
  model cannot do that; it would need the comb to be written by the reset itself, whatever the outcome (the
  non-selective part of K7). 4 kHz, 10 % of the echo.
- Z should equal (ω/2)·2P₊ if the statistic caught the whole echo and the slow labels had full contrast:
  1840 kHz for r313 (fitted 2208, 20 % high) and 560 kHz for r312 (fitted 264, half). For r312 the second
  difference at 2 μs steps catches part of a wider echo, or the contrast is not full. Z is a free scale here.
- Slow or fast is a two-class caricature of a distribution of lifetimes.

## (b) Predictions for four or more cycles

s(T) at the end of cycle m + 1, in kHz, by the history of the m resets (oldest first). Central value from the
fit; the range is r lower and higher by 0.1.

**Histories with all outcomes equal** (the ones that reused draws produce):

| resets m | 1 (fit) | 2 (fit) | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| r313, all + | +295 | +499 | **+729** (604 to 837) | **+974** (791 to 1133) | +1203 | +1391 | +1626 | +1731 |
| r313, all − | −250 | −439 | **−636** | **−848** | −1059 | −1249 | −1520 | −1662 |
| r312, all + | +45 | +68 | **+88** (71 to 106) | **+106** (84 to 129) | +120 | +131 | +145 | +152 |
| r312, all − | −10 | −16 | **−20** | **−23** | −26 | −28 | −31 | −33 |

The growth slows and stops: 90 % of the limit after 7 to 8 equal outcomes, limit about 0.8 Z (r313) and 0.6 Z (r312). (E024 said
2 to 6 resets; this is later.)

**All histories of three resets** (fresh draws needed for the mixed ones), with their probabilities:

| history | r313: s | r313: P | r312: s | r312: P |
|---|---|---|---|---|
| +++ | +729 | 0.135 | +88 | 0.004 |
| −++ | +202 | 0.105 | +64 | 0.019 |
| +−+ | +162 | 0.102 | +58 | 0.018 |
| ++− | +111 | 0.105 | +43 | 0.019 |
| −−+ | −5 | 0.118 | +37 | 0.099 |
| −+− | −56 | 0.116 | +23 | 0.098 |
| +−− | −101 | 0.118 | +13 | 0.099 |
| −−− | −636 | 0.202 | −20 | 0.644 |

Sixteen histories of four resets are in the json.

**Wrong if** (each line on its own; errors of the group means as in E029):

1. All-equal histories do not grow from cycle 3 to cycle 4: r313 all + below 560 or all − above −500; r312
   all + below 70. Or they grow as if nothing saturated or decayed: r313 all + above 900, r312 all + above 112
   at cycle 4.
2. r313, cycle 5, all +: outside 750 to 1180.
3. The ratio of the all + to the all − echo (after subtracting base) changes by more than 25 % between
   cycle 3 and cycle 5 in r313 (model: 1.14, 1.15, 1.15).
4. Mixed histories of three resets, r313: within the group with two + and one −, the echo is not largest
   when the − is the oldest reset and smallest when it is the newest (model: +202, +162, +111); the same
   reversed for two − and one + (−5, −56, −101). Any of the six values off by more than 60 kHz.
5. Mixed histories, r312: any of the six values off by more than 12 kHz, or +−− and −−+ in the wrong order.
6. Outcome correlations, same data: the probability of a third + after two + is 0.56 in r313 (0.46
   unconditioned) and after two − it is 0.37. Wrong if these differ from the model by more than 0.05 with
   that precision available.

What these lines do not separate: a purely additive rule with weights 1, 0.9, 0.81 gives +745 for r313 all +
at three resets, the same as the product model. Only the mixed histories separate them (additive: ++− = +195,
−−+ = −154; product: +111, −5), so line 4 needs fresh draws.

**Reused draws.** Conditioning on the history gives the same state whether the uniform numbers were reused or
not (E029: reused cycle 3 gives +487 and −451 in r313, +68 and −16 in r312, equal to the fresh ++ and −−). So
the all-equal lines can be tested on the cool_cycle chains as they are. The mixed lines cannot.

## (c) Born-weighted mean

After 2 and 3 resets it equals the cycle-1 level: −2.3 kHz (r312) and about +0.5 kHz (r313), consequence 1
above. Two remarks for the measurement.

- The weights must be the joint probabilities of the histories, and these are correlated (table above: +++
  has 0.135 in r313 where independent outcomes would give 0.097). Weighting cycle 3 with products of
  single-reset probabilities gives a spurious offset of about −10 kHz in r313.
- A deviation from the cycle-1 level is the non-selective echo, which this picture does not contain. K8 bounds
  it at 0.3 (r312) and 1 kHz (r313) after one reset. If it grows as at L = 7 it is negative and at most
  linear in m: I expect a deviation below 1.5 kHz (r312) and 4 kHz (r313) after 2 and 3 resets. Wrong if it
  exceeds 3 kHz (r312) or 8 kHz (r313) with an error that resolves it.

## Limits

- Three parameters fitted to six numbers per seed; for one and two resets nothing here is a prediction.
- Two seeds, W = 10, ω_c = 4.0 MHz, dt = 2 μs: the statistic is a second difference over 4 μs, not the echo
  height.
- The slow labels are not identified with anything in the bath. For r313 the natural candidate is the
  orientation of the one strongly coupled P1 and its partners; not checked.
- A classical label is the static-bath picture. The 4 kHz misfit in r312 points at the part it lacks.
