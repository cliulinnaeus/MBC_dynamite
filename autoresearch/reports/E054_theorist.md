# E054 (Theorist): why the order of the outcomes matters at L = 7, and a prediction for ten new seeds

2026-12-18. Theory and matrix arithmetic only (`E054_theorist_predict.py`, 1 s, 4 threads; numbers
`E054_theorist_numbers.json`): three 64 × 64 diagonalizations per seed, no time evolution, no density matrix.

**What I read before the prediction below was written:** `E042_density_matrix.md` (whole file: the history
tables of 309–313 at W = 10 **and at W = 0**, the additive fit for 309–313 at W = 10, the comparison with
E040). **Not opened:** `E042_density_matrix_output.txt`, `E042.pkl`, `E042_vs_E040_output.txt`, K11 in
findings.md. So: blind for seeds 314–323 at both W. Not blind for 309–313 at W = 0: I saw the raw table, I
did not compute a fit from it.

Sections 1 to 4 were written first. Section 5 (the score) was added after opening the output.

## 1. Which assumption breaks, and the mechanism

**The assumption:** "a reset only reweights the labels". In E040 a label fixed one field, the NV precessed
in it, and the outcome multiplied the label's weight. That is exact only if the bath Hamiltonian commutes
with the field the NV sees.

**What really happens in a cycle.** After the reset the NV is at −X, which in a tilted field is a
superposition of its two dressed states: cos(θ/2) on the lower branch, sin(θ/2) on the upper. The bath does
not see the same Hamiltonian on the two branches:

    H_∓ = H_B ∓ ½·ω_b(B),   ω_b(B) = √(ω² + 4B²)   (diagonal in the z-configurations).

The flip-flops of H_B do not commute with ω_b(B). So the bath's eigenstates on the lower branch (the
labels, |a⟩) are not eigenstates on the upper branch. The X measurement at T recombines the branches,

    K_− = C e^{−iH_−T} C + S e^{−iH_+T} S,   K_+ = S e^{−iH_−T} C − C e^{−iH_+T} S,   C = cos(θ/2), S = sin(θ/2),

and what comes out is not |a⟩ again: part of the weight has moved to other labels. That part has lost the
comb.

**So it is the reset writing over the label, not loss in the bath during T.**
- With no reset the populations on each branch are conserved exactly: no refilling over 50 periods (K4),
  and ten idle periods cost little (K7: 0.84 at W = 10), because idle time is one long cycle with one
  recombination at its end.
- The period is still stored (K7), because the weight that stays in |a⟩ keeps its phase.
- The loss is per reset, not per unit of time. **Test, not yet done:** put idle periods between two resolved
  resets (one reset every 2T or 3T). The weight of the older outcome should not drop further. Wrong if it
  drops as it does with a reset in each period.
- The comb-carrying labels are the tilted ones, and they are the ones with weight on the upper branch, so
  the forgetting hits exactly the part that carries the echo.

A second route, smaller in most seeds in my estimate: flip-flops that take the NV from one branch to the
other (energy exchange, the cooling itself). It is in the script as x; I do not use it for the numbers.

## 2. What sets the factor kept per reset

**The overlap between the bath's eigenstates on the two branches**, weighted with the comb each label
carries: O = Σ_a g_a·max_d |⟨a|d⟩|² / Σ_a g_a, with |d⟩ the eigenstates of H_+ and g_a = ⟨a|sin²θ|a⟩².
From the couplings alone. It is small when the P1 that tilts the NV has a flip-flop partner whose resonance
is moved by the NV's branch, that is when the difference of ω_b between the two configurations is
comparable to the detuning of that flip-flop.

Against the five seeds I had seen (W = 10; per step = (b₄/b₁)^⅓). **This is a calibration, not a test.**

| seed | 309 | 310 | 311 | 312 | 313 |
|---|---|---|---|---|---|
| seen, per step | 0.93 | 0.95 | 0.80 | 0.72 | 0.93 |
| overlap O | 0.98 | 0.99 | 0.78 | 0.86 | 0.95 |
| return probability R (formula in the script) | 1.00 | 1.00 | 0.82 | 0.95 | 0.91 |
| return probability given outcome + | 0.96 | 0.96 | 0.63 | 0.71 | 0.72 |

- **Why 313 forgets little and 311 much, at equal coupling:** in 313 the branches have nearly the same
  eigenstates (0.95), in 311 they do not (0.78). The strongly coupled P1 of 313 has no partner near
  resonance; that of 311 has.
- **312 is not explained.** The overlap gives 0.86, seen is 0.72, and its first step alone is 0.58. The
  return probability given outcome + (0.71) is close, but the same quantity fails for 311 and 313.
- Weak seeds: the overlap is 0.03 to 0.05 too high.
- No variant fits all five. I use the overlap, the simplest one with the smallest misfit (rms 0.07, rank
  order right in 4 of 5 places), with one offset from these five: **r = O − 0.04, b₄/b₁ = r³.**

## 3. Does the same correction explain the low P step and the weak saturation?

- **P step: partly.** After a + the label must survive that reset, so the step should be the E040 value
  times the return probability given + : 0.96, 0.96, 0.63, 0.71, 0.72. Measured over predicted: 0.48, 0.88,
  0.55, 0.85, 0.70. Right for 311 and 313, near for 310 and 312, wrong for 309. P(+,+) low for the same
  reason. No new parameter, but not a fit either.
- **Weak saturation of all −: no.** After a − the label is kept almost always (0.94 for 311, 0.99 for 313),
  so an all-− history refreshes its labels too slowly to undo the saturation. 2.82 and 2.37 against 1.8 to
  1.95 need another cause. My suspect: with eigenstate labels the outcome probabilities are less extreme
  than E040's, so fewer labels are used up. Not computed.

## 4. Prediction (written before the output file was opened)

Rule: r = O − 0.04, b₄/b₁ = r³. Uncertainty of r from the five seeds: ± 0.07, so b₄/b₁ ± 0.17.

**W = 10, seeds 314–323 (blind).**

| seed | 314 | 315 | 316 | 317 | 318 | 319 | 320 | 321 | 322 | 323 |
|---|---|---|---|---|---|---|---|---|---|---|
| overlap O | 0.993 | 0.919 | 0.975 | 0.909 | 0.912 | 0.914 | 0.867 | 0.884 | 0.999 | 0.999 |
| predicted per step | 0.95 | 0.88 | 0.94 | 0.87 | 0.87 | 0.87 | 0.83 | 0.84 | 0.96 | 0.96 |
| **predicted b₄/b₁** | **0.87** | **0.68** | **0.82** | **0.66** | **0.66** | **0.67** | **0.57** | **0.60** | (0.88) | (0.88) |

322 and 323 have almost no tilt (echo of a few kHz); I do not count them.

Wrong if, over the eight seeds 314–321:
1. the rank correlation of predicted and measured b₄/b₁ is below +0.3;
2. fewer than 5 of 8 lie within ± 0.20 of the prediction;
3. the median of the measured b₄/b₁ is outside 0.50 to 0.85 (predicted median 0.665);
4. any b_j is negative or b₄ > b₁ in 3 or more seeds (then "the later outcome counts more" is not general).

**W = 0.**
- *Seeds 314–321 (blind):* O = 0.982, 0.774, 0.915, 0.847, 0.660, 0.868, 0.642, 0.794, so b₄/b₁ = 0.84,
  0.40, 0.67, 0.53, 0.24, 0.57, 0.22, 0.43. **W = 0 keeps less than W = 10 in at least 6 of 8.** Wrong if in 3
  or fewer. Largest drops expected in 318, 320, 315.
- *Seeds 309–313 (not blind, raw table seen):* O = 0.940, 0.959, 0.725, 0.775, 0.974 against 0.978, 0.985,
  0.782, 0.862, 0.949 at W = 10. **W = 0 keeps less in 309, 310, 311, 312; 313 about the same.** Predicted
  b₄/b₁ at W = 0: 0.73, 0.78, 0.32, 0.40, 0.81. Wrong if W = 0 keeps more (by more than 0.1 in b₄/b₁) in 3 or
  more of the 5.
- Reason for the direction: without disorder the flip-flops are near resonance, so the branch shift of the
  NV changes the eigenstates more.

## 5. Score (after opening `E042_density_matrix_output.txt`, additive fit at its end)

Script: `E054_theorist_score.py`. Sections 1 to 4 are unchanged since the file was opened. Opened after the
prediction: only that output file (lines 2676 to 2711). `E042.pkl` never opened.

**In one line: every wrong-if line holds, but seed by seed at W = 10 the prediction is hardly better than
one number for all seeds. The direction with W is right in 12 of 13.**

**W = 10, seeds 314–321, b₄/b₁** (error from the mean error of the histories):

| seed | 314 | 315 | 316 | 317 | 318 | 319 | 320 | 321 |
|---|---|---|---|---|---|---|---|---|
| predicted | 0.87 | 0.68 | 0.82 | 0.66 | 0.66 | 0.67 | 0.57 | 0.60 |
| measured | 0.74 ± 0.07 | 0.74 ± 0.05 | 0.71 ± 0.05 | 0.86 ± 0.04 | 0.48 ± 0.04 | 0.82 ± 0.03 | 0.59 ± 0.02 | 0.59 ± 0.04 |
| difference | −0.13 | +0.07 | −0.11 | +0.20 | −0.18 | +0.16 | +0.02 | −0.01 |

| wrong-if line | measured | verdict |
|---|---|---|
| 1. rank correlation below +0.3 | +0.31 | holds, **by 0.01**; with 8 seeds this is not different from zero |
| 2. fewer than 5 of 8 within ± 0.20 | 7 of 8 (317 out by 0.004) | holds |
| 3. median outside 0.50 to 0.85 | 0.72 (predicted 0.665) | holds |
| 4. a negative b_j or b₄ > b₁ in 3 or more | none in 314–321 | holds: the later outcome counts more in all 8 |

Rms difference 0.13. A single number for all eight (their own median) gives 0.12, the median of the five seen
seeds (0.79) gives 0.16. So the overlap adds little here.
- 322, 323 (not counted, as said): 322 gives 0.62 ± 0.14 against 0.88; 323 has no echo to fit.

**W = 0.**

| | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 | 319 | 320 | 321 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| predicted b₄/b₁ | 0.73 | 0.78 | 0.32 | 0.40 | 0.81 | 0.84 | 0.40 | 0.67 | 0.53 | 0.24 | 0.57 | 0.22 | 0.43 |
| measured | 0.50 | 0.69 | 0.42 | 0.42 | 0.68 | 0.66 | 0.39 | 0.65 | 0.71 | 0.42 | 0.68 | 0.39 | 0.55 |
| measured, W = 0 minus W = 10 | −0.29 | −0.18 | −0.09 | +0.05 | −0.13 | −0.08 | −0.35 | −0.05 | −0.15 | −0.06 | −0.15 | −0.19 | −0.04 |

- *314–321 (blind):* W = 0 keeps less in **8 of 8** (wrong if 3 or fewer): holds. Seed by seed the prediction
  is better here: rank correlation +0.71, all 8 within 0.20. But it is too low by 0.12 in the median: the
  offset fitted at W = 10 does not carry over.
- *309–313 (not blind):* less in 4 of 5, and 312 the same within error: holds.

**What failed, plainly:**
1. **Seed-by-seed size at W = 10.** 317 and 319 keep more than predicted (0.86, 0.82 against 0.66, 0.67),
   318 less (0.48 against 0.66). The overlap does not see what sets them apart.
2. **318 at W = 0.** Predicted the largest drop (−0.42); measured −0.06. "Largest drops in 318, 320, 315":
   315 and 320 right, 318 wrong.
3. **313 at W = 0.** Predicted about the same as at W = 10; it keeps less (0.68 against 0.81).
4. **The form r³ is wrong.** The loss per step is not constant. In the weak seeds the first step is the
   largest (b₂/b₁, b₃/b₂, b₄/b₃ = 0.58, 0.78, 0.83 in 312; 0.77, 0.93, 1.03 in 314; 0.59, 0.87, 0.98 in 309 at
   W = 0), as if one part is lost at the first reset and the rest is kept. In the strong seeds 311, 318, 320,
   321 the second step is the largest (0.98, 0.72, 0.84 in 321). A mixture of labels with different retention
   gives the first shape, not the second.
5. **312 stays unexplained** (section 2), and the estimate of the branch-coupling loss (x) is useless (rank
   correlation −0.13 at W = 0).

After the fact, both W pooled, 26 cells including the five calibration seeds: rank correlation of the
measured per-step factor with the overlap +0.71, with the return probability given + also +0.71, with the
tilt ⟨sin²θ⟩ −0.27. So the forgetting does follow how different the two branches are, and not how strongly
the NV is coupled. That supports the mechanism. It does not make the number.

**Status of the mechanism: a hypothesis with one right direction (W) and a weak number.** The idle-period
test of section 1 decides it, in seconds on the density-matrix arm.

## 6. What this changes for L = 17

- **The 0.65 to 0.90 per cycle quoted for L = 17 is not a lifetime of the hole.** Six P1 with nothing to
  refill them forget at the same rate: per step 0.72 to 0.95 at W = 10 (median 0.90), 0.73 to 0.89 at W = 0
  (median 0.82), 13 seeds. So the per-cycle loss at L = 17 can be all reset back-action, with no spectral
  diffusion in the bath.
- **Two losses must be separated: per reset and per unit of time.** The lifetime run (cool, then wait with
  no reset, then probe) measures only the second. A chain with a reset in every period measures the sum.
  Neither alone gives both.
- **Expected at L = 17, if the mechanism is right:** W = 0 forgets more per reset than W = 10. Wrong if the
  per-cycle factor at W = 0 is above that at W = 10.
- The label picture stays useful for the class means (E040 lines 2 to 8 held). What goes is "the comb only
  sharpens": each reset also blurs it, so the echo should level off with the number of resets at a value
  set by r, not by the number of labels left. E032's numbers for L = 17 need this factor before use.

## 7. What this changes for the tier B chain (ranked first in E051)

**Yes, it needs the outcome record of every trajectory.** Reason: the recorded mean echo is exactly the Born
average over histories (E042, to 2e-12 kHz), and in that average the order of the outcomes is gone. With the
mean alone, forgetting per reset cannot be told from anything else that lowers the echo.

Smallest version that is enough:
1. **The outcome bit of every reset, per trajectory** (10 bits each; nothing extra to compute). This alone
   gives P(+ at reset k | outcome at reset k − j), the weights b_j for P. At L = 7 these fall like the echo
   weights (b₄/b₁ of P 0.33 to 0.83 over 13 seeds, of the echo 0.37 to 0.87).
2. Better: also the NV energy curve of the last cycle per trajectory, or summed per class of the last two
   outcomes (4 classes), with the weights if importance sampling is used. Gives b₁, b₂ of the echo.
3. Independent reset draws in every cycle (N6); otherwise the histories are locked and the test is void.
4. One arm with a reset every second period, same total time, to split loss per reset from loss per time.

Cost in statistics: the class "+ at the last two resets" holds 1 to 15 % of the trajectories (P₊ 0.1 to 0.4),
so b₂ of the echo needs about ten times the trajectories of the mean. The bits-only test (item 1) does not.

This is a spec, not a request: the run is tier B and needs the user's approval and a plan.
