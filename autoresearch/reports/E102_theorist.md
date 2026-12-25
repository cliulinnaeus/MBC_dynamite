# E102 (Theorist): after E098 and E100, what is withdrawn and what is left

2026-12-24. Clock at the start of the task: 19:44:20 (`date`). Read: the dispatcher's summary of E098 and
E100 in the task message. Computed: level spacings of the bath from the couplings,
`E102_theorist_heisenberg.py`, output `E102_theorist_heisenberg_output.txt` (exact diagonalization of the
S_z = 0 sector at 12 P1, 924 states; illustration grade). Marks: **derived**, **guess**, **post hoc**.

**Blindness of section 3.** Clock at 19:46:59 (`date`), just before this file was written. At that moment
one file matching `E101` or `E103` existed in `reports/` (a count, from `ls | grep | wc -l`). I have not
opened it and have not read its name. The file stamp of this note is the record, not this sentence.

**Words.** K = share of the probe's narrow excess kept after an infinite detached wait. t_H = Heisenberg
time of the bath, 2π over the mean level spacing in the largest S_z sector (energies in the code's units,
times in μs). b_s = the field the P1 configuration s puts on the NV; ω_b(s) = √(ω_c² + 4 b_s²), the NV's
splitting in that field.

## 1. Withdrawn

- **E099 section 2, the mechanism:** "the kept level is mostly the population of single exchange-coupled
  pairs". At W = 0 one-pair coherences plus populations give 0.35 to 0.55 of K and less at larger size. At
  W = 10 they give 0.73 to 0.87: the pair picture is most of the level there and not at W = 0.
- **E099 section 1, point 3:** "a pair with 2|Jpm| above ω_c cannot be burned". Refuted at L = 17 (bonds at
  3.8 and 4.0 MHz hold 60 to 70 % of their 5.0 MHz value when cooled at 3.0).
- **E099 section 5, the check, and its weighting.** I weighted bonds by (b_i − b_j)². That hands the sum to
  the seeds with one P1 next to the NV (313, 316: 74 to 85 %), which are the seeds my derivation does not
  cover. A badly designed statistic, apart from the mechanism being wrong.
- **E099 section 3:** the split K = C + Z∞ as two holders with their own size laws, and the sentence "what
  disorder adds falls faster with size". Shares of cut states do not add (E098), so the parts have no
  separate meaning. The numbers for K at L = 17 and 21 stand only as a fit of K.
- **Which assumption the data break (asked).** Two, and the first is the one that matters:
  1. *The NV's quantum is ω_c.* I took a weakly coupled NV that exchanges exactly ω_c. The NV's splitting
     is ω_b(s), above ω_c by the field of the configuration, and it changes when a P1 flips. In 313 and 316
     the nearest P1 alone gives 2b of 16 and 12 MHz against ω_c of 3 to 5. Then a flip-flop of that P1 with
     a neighbour changes the NV's energy by megahertz with no NV flip, and a pair of any small splitting
     can be on resonance. That is where E100 finds the weight: low-splitting bonds with a spin next to the
     NV. I had this dressing in E060 sentence 6 (K14) and left it out of the derivation.
  2. *A frozen neighbourhood.* It fails wherever the neighbours themselves flip during 200 μs.
- **Post hoc, one sentence, not a claim:** with ω_b(s) in place of ω_c the rule reads 2|Jpm| ≤ ω_b(s). A
  3.8 MHz pair is then reachable at ω_c = 3.0 in configurations with b_s near 1.2 MHz, which are common;
  the 5.07 MHz bond of the weakly coupled seed 315 needs b_s of 2.0 at 3.0 MHz, which is rare there, and it
  is the one bond that follows the rule (0.014, 0.049, 0.151).
- **Stands of E099:** the code reading (NV–P1 Ising only, Jpm = −Jzz/4); line (d) (the three strongest
  pairs carry little); the thermal state carries none of the narrow excess (E095).

## 2. What holds the kept level at W = 0

**Heisenberg time from the couplings** (median over seeds 309 to 318, range in brackets):

| | W = 0 | W = 10 |
|---|---|---|
| L = 13, exact sector spacing | 300 μs (100 to 640) | 157 μs (104 to 203) |
| L = 17, Gaussian estimate with the L = 13 correction (0.8 to 1.1) | 2 800 μs (1 000 to 5 400) | 2 000 μs (800 to 2 400) |
| levels of the largest sector inside the probe's resolution 2π/200 μs | L = 13: 0.3 to 2; L = 17: 10 to 14 | same order |

At W = 10 the onsite fields in the files have an rms of 4.8 to 6.7 MHz (uniform over ±10). At W = 0 two or
three close pairs make most of the energy spread, so the spectrum is in bands and the true spacing inside a
band is smaller than the mean; the W = 0 times are lower bounds.

**Set beside the two facts.**

- *L = 13: the fall is over by about 40 μs, and 100 μs equals infinite time.* 40 μs is 0.06 to 0.4 of t_H.
  If the level were held by single many-body levels, the loss would run until the wait reaches t_H, because
  that is when coherence between neighbouring levels goes. It stops well before.
- *L = 17: the share moves by 2 to 4 % between 100 and 200 μs.* There t_H is 10 to 25 times the wait and
  the probe. The probe cannot resolve single levels (10 to 14 per resolution), and K is still 0.44 and
  0.60, only 15 to 18 % below L = 13, where it can resolve them.
- **Both facts favour candidate (i), something local, over candidate (ii), single eigenstates (guess, three
  to one).** Under (ii) K should drop sharply between the size where the probe resolves levels and the
  size where it does not. It falls smoothly as n^(−0.8) from L = 9 (t_H about 50 μs) to L = 17 (2 to 3 ms)
  with no step.
- **But (i) as "small clusters" does not fit E098 either:** at W = 0 more than half of K is in coherences
  of four or more spins, and more so at larger size. A fixed small cluster would not grow with the bath.
- **What I think it is (guess).** The cycle burns a transition only in those configurations of all the
  other spins for which ω_b(s) matches it. The field of a far P1 shifts ω_b by about 4 b_s b_far/ω_b,
  which exceeds the burn window 2π/200 μs = 0.03 for any P1 with b above about 0.03. Every P1 of these
  baths qualifies. So the mark is a local population tied to the configuration of all n spins: a
  many-spin coherence that grows with n, written through the NV, blind to W. It would explain the common
  size factor of E094. It is the candidate of E096 section 3, still untested.
- **One caution for L = 17 (derived).** A wait of 100 to 200 μs dephases coherence between levels further
  apart than 2π/t_w = 0.03 to 0.06, which at L = 17 is 10 to 30 levels of a sector. Coherence inside that
  is intact. So "kept at 100 μs" at L = 17 is an upper bound on the infinite-wait level, unlike at L = 13
  where the two agree because t_H is about the wait. If the drift of 2 to 4 % per doubling continues to
  t_H (3 to 4 doublings), K∞ at L = 17 is 0.35 to 0.40 and 0.50 to 0.56 (guess).

## 3. My lines for E101 and E103 (clock 19:46:59; see the blindness note at the top)

**E101, exact, L = 11 to 13.**

| quantity | my line | refuted if |
|---|---|---|
| K against the end of the tail window, 50 to 400 μs | flat: all four within 0.10 of each other at each W; the 25 μs window within 0.20 | K rises steadily with the window by more than 0.20 from 50 to 400 μs at W = 0. Then single-level resolution matters and candidate (ii) is right |
| K against the cycle length, 100 → 400 μs | falls by 0.08 to 0.25 at W = 0 and by 0.05 to 0.20 at W = 10; the 50 μs cycle gives a K at least 0.05 above the 200 μs cycle | K rises by more than 0.05 from a 100 μs to a 400 μs cycle |
| wait at which the fall is 90 % done | 12 to 30 μs at L = 11, 12 and 13 (W = 0, pooled); **it does not follow t_H**: it grows by less than a factor 2 from L = 11 to 13 while t_H grows by about 4 | it grows by a factor 3 or more from L = 11 to 13 |

- Where I differ from the dispatcher: "within a third of t_H" is a statement in units of t_H. Mine is that
  the time is not tied to t_H at all (it belongs to the read-out, E096). At L = 13 mine gives 0.03 to 0.3
  of t_H; at L = 11, where t_H is about 70 μs (W = 0) and 35 μs (W = 10), it can exceed a third.
- The longer cycle lowering K is K15's trend (a shorter burn gives a larger population share).

**E103, L = 17, data on disk, 100 μs wait.**

- Window ended at 100 μs within 0.10 of the window ended at 200 μs, at each W. Window ended at 50 μs within
  0.15.
- Order W = 0 < 5 < 10 at the windows ending at 100, 150, 200 μs. W = 10 minus W = 0 between 0.08 and 0.25
  there.
- **Refuted if** the share at W = 10 changes by more than 0.15 between the 50 and the 200 μs window.
- **This run cannot tell the two candidates apart** (said before its result): at L = 17 every one of these
  windows is 10 to 50 times shorter than t_H, so both candidates predict a flat answer. Only E101 can.

## 4. Can anything short of a cluster run say whether the level survives in a large bath

**Plainly: no single result can.** The exact code stops at L = 13 or 14, and the question is about sizes
where t_H is far beyond every time in the protocol; L = 17 is the only such size on hand. The size series
(E094) already cannot tell zero from 0.2.

**The one result that would say the most, exact code, under 30 minutes (my estimate from E094):**

- *K against n for the n P1 nearest the NV, with the L = 17 couplings unscaled, n = 8 to 12, W = 0 and 10.*
  In the series so far every size has all couplings rescaled by 16/n and a different set of neighbours.
  Here the neighbourhood of the NV is the same at every n and only farther spins are added.
- *If K is flat from n = 10 to 12 (change below 0.03):* far spins do not matter, the level is a property
  of the neighbourhood, and the L = 17 value is close to the large-bath value for as long as the bath stays
  non-ergodic.
- *If K keeps falling by 0.06 or more per two spins:* far spins matter and nothing protects the level.
- *My line (guess, even odds only):* it falls, less than half as fast as the rescaled series (which fell
  by 0.11 and 0.11 from n = 10 to 12 at W = 0 and 10): by 0.02 to 0.06.
- Its limit: it says whether far spins lower K. It cannot say what an ergodic bath does at times beyond
  t_H.

**The smallest cluster run that could tell something, for the human only:**

- *Not a larger size.* L = 19 costs about 5 to 8 times L = 17 per step, and the fit moves K by 0.03 to
  0.05 from L = 17 to 19, less than the L = 17 error bar.
- *Longer waits at L = 17 on the saved states:* 500, 1 000, 2 000 μs (up to t_H), probe on resonance, 4.0
  MHz, W = 0 and 10. It answers whether the 100 μs level at L = 17 is the infinite-wait level or an upper
  bound (section 2, caution). By the dynamite arm's figure of 3 000 core-hours per waiting time for three
  W and three frequencies, about 2 000 core-hours for the three waits. It does not answer the large-bath
  question either; it removes one way the L = 17 point could mislead.

## Limits

- Section 2's Heisenberg times use the mean spacing of the middle half of one sector; per seed they spread
  by a factor 6 at W = 0.
- The mechanism in section 2 is my third in two days for this number. The first two were refuted within
  the hour by cuts of the exact state. It has no test on file yet; the nearest-n series and E101 are the
  ones that bear on it.
- Every statement about L = 17 beyond the shares themselves is extrapolation.
