# E091 (Theorist): the hole-relaxation run (E088, K19) against my prediction E089, and what it changes

2026-12-24. Pen and paper. Read: `E088_dynamite.md`, `E088_vs_E089_numbers.json`, K19 in `findings.md`.
Nothing run on the new data; the only arithmetic is on numbers printed in the json. Every answer is
marked **derived**, **guess** or **post hoc**.

**Words.** As in E089. *Detached* = NV–P1 interaction off. *Population* = the part of the bath state
diagonal in the eigenbasis of the P1 Hamiltonian H_B; *coherence* = the rest. *Tilt* = the broad odd part of
S/S₀ read at the control windows 1 MHz to either side of ω_c. *Background* = the tail ratio κ₊/κ₋ away from
the peak. B = the field the P1 put on the NV, b_i the coupling of P1 i to the NV.

## 0. One exact statement that orders everything below (derived)

The probe starts with a reset of the NV, so each probe curve x₊(t), x₋(t) is **linear in the bath state** the
probe meets, exactly as the spectrum is. Split that state into population and coherence. After 100 μs
detached the far coherences have random phases and give nothing, in the probe as in the spectrum. So:

- **What a number keeps after the wait is the share of it that the bath populations carry.** This holds for
  the peak, the background, the tilt, the plateau ratio, each separately.
- "The reattached NV re-forms the mark" is not a separate effect. The waited probe *is* the probe of the
  population part, with whatever the NV does to it during the probe included.
- The run therefore gives four population shares at L = 17:

| number | share carried by populations (kept at 100 to 200 μs) |
|---|---|
| background of the tail ratio | 0.98 to 1.00 at every W |
| probe peak (ln K, weak five) | 0.42 to 0.60 (W = 0), 0.50 to 0.61 (W = 5), 0.68 to 0.76 (W = 10) |
| narrow spectral mark (P) | 0.25 to 0.38 (W = 0, errors 0.09 to 0.26), 0.19 to 0.40 (W = 5), 0.39 to 0.51 (W = 10) |
| tilt of S/S₀ | 0.49 to 0.66 (W = 0), 0.23 to 0.33 (W = 5), 0.13 to 0.56 (W = 10) |

## 1. S6: where my argument broke

- **The break (derived).** Conservation of the bath energy fixes one number, ⟨H_B⟩. The tilt is another
  number. Its first moment is the expectation of O₁ = Σ J±_ij (b_i − b_j)² × (flip-flop of bond ij): the
  flip-flop energy only, and weighted by (b_i − b_j)², which falls as the sixth power of the distance from
  the NV. So the tilt measures how cold the flip-flop bonds next to the NV are, as seen through B. That is
  not conserved by H_B.
- **Also derived:** the NV does work on the bath through the flip-flop term alone, because B commutes with
  the onsite and the Ising terms. The energy leaves through exactly the bonds the tilt weighs.
- **In E089 I named both ways out** (the coherence part dephases; energy spreads) and judged them worth 15
  to 20 %. The judgement was the error. I assumed that 200 μs of cycle leave the bath in local equilibrium.
  The NV draws on the near bonds until the last moment of the cycle, so the imbalance is kept up by the
  drive and is as large at the end as at any time.
- **Two readings of the fall, both post hoc, both are "dephasing" in exact terms:**
  - *Spreading:* the deficit moves from the bonds near the NV to bonds far away, at fixed flip-flop energy.
  - *Conversion:* the flip-flop deficit near the NV is paid back out of the onsite and Ising energy of the
    same spins, with no transport.
- **A number on disk that favours conversion (post hoc).** The zero-wait tilt is the same at the three W:
  0.058, 0.051, 0.054 at 3.0 MHz, 0.073, 0.070, 0.068 at 4.0, 0.131, 0.116, 0.113 at 5.0 (W = 0, 5, 10). The
  waited tilt is not: 0.034, 0.012, 0.021 to 0.030 at 3.0; 0.039, 0.018, 0.010 at 4.0; 0.087, 0.038, 0.015
  at 5.0. So the cycle writes the same tilt whatever the disorder, and what survives is smaller the more
  onsite energy there is to share it with. Spreading alone would do the opposite: transport is slowest at
  W = 10, and the tilt falls most there.
- **The test, on numbers the run recorded (named, not run).**
  1. From the bond energies of block E and of the wait segments, form O₁(t) with the weights
     J±_ij (b_i − b_j)² from the couplings. *Expected if the tilt is this bond energy:* O₁(t_w)/O₁(0) equals
     the tilt ratio per W within its error (about 0.5 to 0.66, 0.23 to 0.33, 0.13 to 0.56). *If it does not:*
     the control windows do not follow the first moment and the reading stops here.
  2. Split the energy during the wait into onsite, Ising and flip-flop. *Conversion:* the total flip-flop
     energy relaxes toward zero and the onsite (W = 5, 10) or Ising (W = 0) energy falls by the same amount.
     *Spreading:* the total flip-flop energy is flat while O₁ falls, and the deficit of the far bonds grows.
  3. The wait segments have a time grid. Steps 1 and 2 give the **time course of the fall inside 0 to
     100 μs with no new run.**
- **My guess for the outcome:** conversion at W = 5 and 10 (two to one), a mix at W = 0; most of it inside
  the first 20 μs.

## 2. The background does not move, the tilt falls: what each is made of

- **Derived (section 0):** the background is carried by bath populations to 98 % or more; the tilt is
  carried by coherence to between a third and nearly all. They are different properties of the state.
- **Derived, and it withdraws a ground of mine:** in E089 I grounded T4 on "the off-resonance tail ratio
  is the broad tilt read by the NV". T4 held and its ground is wrong. The background cannot be the
  spectral ratio: the tilt falls and the background does not. E060 sentences 4 and 8 already said so for
  W = 0 (the probe exceeds the spectral ratio; the energy pays for 1.03 to 1.08 of 1.3 to 1.5).
- **What the background is not (derived from numbers on disk):** not the bath energy as a temperature
  (sentence 8), not the bond energy next to the NV (it relaxes, the background does not), not coherence.
- **What it is: a guess.** A population property written through B: the NV empties the bath states it
  couples to most strongly, and a probe that weighs states by the same coupling finds them empty, by more
  than a temperature would give. I cannot name the operator.
- **A second guess, with a test on old data.** The tail ratio compares two approaches to an asymptote, not
  two rates: a cold bath pulls x₋ toward +p and x₊ toward −p with one common rate. Then the background
  measures p. *Test, zero-wait curves on disk:* the difference x₋(t) − x₊(t) off resonance. It levels off at
  2p if the asymptote reading is right and decays to zero if the two-rate reading is right.
- **Post hoc, the pattern across the four numbers:** what is read at one instant (the tilt, the plateau
  ratio at 2 μs, which keeps 0.48 to 0.68 at W = 5 and 10) falls; what the NV integrates over 200 μs (the
  background) does not. The plateau ratio at W = 0 keeps 0.78 to 0.97 and does not fit this cleanly.

## 3. T3: why the probe keeps more of the mark than the bare spectrum

- **First, how strong the fact is.** Per case the ratio is 1.4 to 1.9 with errors 0.3 to 0.4, one to three
  errors from 1. It has the same sign in all six W = 10 cases, which share their seeds. I take it as real
  at about two to one.
- **Derived (section 0):** populations carry 0.68 to 0.76 of the probe peak and 0.39 to 0.51 of the
  spectral mark. So the bare spectrum counts coherence more heavily than the NV does. My E089 argument
  (both lose the same, "matched filter") assumed the two read the same operator. They do not.
- **Mechanism I bet on (guess, even odds).** The bare spectrum contains a term that is the off-diagonal
  element of B on a burned transition times the difference of the static field on the NV between its two
  ends (E062, section 3). It is pure coherence. For the attached NV that field difference is not an
  exchange of a quantum: it shifts the NV's own resonance. The probe absorbs it as a shift; the spectrum
  counts it as mark. The stronger the couplings, the larger this term, so the more the spectrum loses.
- **Already on disk and in line with it (post hoc, seen before I wrote this):** per-seed spectral shares at
  W = 10, 4.0 MHz, 100 μs are 0.64 (309), 0.63 (315), 0.44 (312), 0.27 (310), 0.25 (317). 309 and 315 are
  the two most weakly coupled of the five (E038 table).
- **The number that would refute it (not seen by me):** the per-seed probe share ln K(100)/ln K(0) of 310
  and 317 at W = 10, 4.0 MHz. The mechanism says the probe share is nearly the same in the five seeds, so
  **at least 0.6 in both**. If both are below 0.5, the probe follows the spectrum seed by seed with a
  constant factor, and the mechanism is wrong.
- **Second candidate (three in ten):** the statistic. P uses a band of ±0.10 MHz and controls 1 MHz away;
  the probe peak is ±0.04 MHz wide with controls 0.06 to 0.25 MHz away. The tilt, which falls to 0.13 to
  0.56, leaks into P through its curvature. *Test on the E088 spectra:* P with controls at ±0.3 MHz. If it
  rises to 0.6 or more at W = 10, this is the cause.

## 4. T6: what can still fall between 100 and 200 μs

- **Derived.** With populations fixed, only coherence between bath levels closer than about 1/(2π t_w) can
  still change: 1.6 kHz at 100 μs, 0.8 kHz at 200 μs. Between the two waits the pairs split by 0.8 to
  1.6 kHz drop out.
- **Size from the level spacing (illustration grade).** The largest S_z sector of 16 P1 has 12 870 levels
  over a band of 10 to 40 MHz: mean spacing 1 to 3 kHz, 2 to 5 levels of one sector per burn window of
  5 kHz. With level pairs spread evenly in splitting, the in-window coherence left at time t goes as
  T/(2π t): 0.32 of it at 100 μs, 0.16 at 200 μs. So the fall from 100 to 200 μs is 0.16 of the in-window
  share.
- **Against the data.** Found: 2 to 4 % of the peak (ln K: 0.008 to 0.014 of 0.38 to 0.51). That needs an
  in-window share of 0.12 to 0.25 of the peak. At L ≤ 12 it was at most 0.08 (W = 0) and 0.02 (W = 10) of
  the spectral mark. So it is 2 to 10 times larger at L = 17, or in the probe, than at small sizes. Not
  absurd (at L ≤ 12 and 200 μs there are fewer than two levels per window), but **I did not predict it**,
  and my line "below 0.05" was right only for its size, not its ground.
- **What follows if this reading is right (guess, with a wrong-if).** The fall halves with each doubling of
  the wait and ends near the inverse level spacing, 0.3 to 1 ms. From 200 to 400 μs: half of the fall from
  100 to 200. Left to fall after 200 μs in all: 2 to 4 % of the peak. *Wrong if* the fall from 200 to
  400 μs is as large as from 100 to 200 or larger: then it is not the tail of dephasing.
- **And backwards:** the same law puts the peak at 30 μs above its 100 μs value by 0.08 to 0.17 of its
  zero-wait height. Used in section 6.

## 5. The share kept and W (written before the errors of E090)

- **Expectation.** Share of the narrow excess kept at 100 μs, ten seeds, mean over the three ω_c, paired
  over seeds: **W = 10 minus W = 0 = +0.18, between +0.10 and +0.26, with an error of 0.06 to 0.10**, so
  two to three errors. Positive at each of the three ω_c. I have seen the weak-five errors in the json
  (ln K share 0.47 ± 0.08 at W = 0 against 0.73 ± 0.02 at W = 10, at 4.0 MHz), so this is informed.
- **Wrong if** the paired difference is below +0.05 or above +0.30. **Unread if** its error exceeds 0.15.
- **What a real difference would mean (derived from section 0):** at L = 17 the bath populations carry more
  of the probe's mark with disorder, 0.6 against 0.4. The cycle writes the mark more nearly diagonal in the
  bare bath's eigenbasis at W = 10. That is what one expects if the eigenstates at W = 10 are close to the
  spin configurations the NV addresses, and it is the first statistic of this kind that separates the W at
  any size.
- **What it would not mean.**
  - Not a longer lifetime. Both W are on their plateau by 100 μs; the run has no time scale in it.
  - Not a slower refill. Detached, nothing refills at any W; the kept share is fixed at the end of the
    cycle by a conservation law that holds with or without disorder.
  - Not localization. It is one size. K15 has the population share of the spectral mark falling with size
    at both W up to L = 14. A gap at L = 17 says nothing about the limit unless the gap grows with size.
  - Not in conflict with K15: that was the spectral mark, whose shares at L = 17 also lean the same way
    (0.39 to 0.51 at W = 10, 0.19 to 0.40 at W = 5) inside the 0.25 I allowed.
- **Caution on W = 0.** The peak there is small (excess 0.2 on a background of 1.5, K₀ = 1.12 to 1.15) and
  the background itself moves by 0.016 to 0.031, a seventh to a quarter of the change of the peak at 3.0
  and 4.0 MHz. How the background is subtracted matters at W = 0 and not at W = 10.

## 6. A short-wait run (2 to 50 μs): what would decide something

- **What it can decide.** (a) The time of the fast loss at L = 17, which E088 bounds only by 100 μs. (b)
  Whether that time depends on W. (b) is the only outcome with physics in it: a loss that is slower with
  disorder would be the first *time scale* that separates the W.
- **My prediction (guess).**
  - The fast loss is set by the NV–P1 couplings, not by disorder: shifts of 0.1 to 0.3 MHz, so times of
    0.5 to 2 μs. **By 3 μs at least half of the fall from 0 to 100 μs is done, at both W.**
  - **At 10 μs:** the peak keeps 0.65 to 0.95 at W = 10 (100 μs: 0.61) and 0.45 to 0.80 at W = 0 (0.44).
  - **At 30 μs:** above the 100 μs value by 0.08 to 0.17 of the zero-wait height (the slow tail of
    section 4): 0.69 to 0.78 at W = 10, 0.52 to 0.61 at W = 0.
  - **No W dependence of the time course:** the fraction of the fall completed at each wait is the same at
    W = 0 and W = 10 within 0.2.
- **Wrong if:** at 3 μs less than a quarter of the fall is done at W = 10; or at 30 μs the peak is within
  0.04 of its 100 μs value (then the slow part is not a 1/t tail); or the fraction completed differs
  between W = 0 and W = 10 by more than 0.25 and 3 errors at 10 or 30 μs.
- **What to run, if it is run.** Probe on resonance only, ω_c = 4.0 only (K19: the share does not depend
  on ω_c), W = 0 and 10, t_w = 3, 10, 30 μs. The background does not move, so it can be taken from the
  waits on disk and the off-resonance probes are not needed. If the arm's 3 000 core-hours per waiting
  time are for three W and three ω_c, this is about 2 000 core-hours in all.
- **The spectra are not worth 10 000 core-hours per waiting time** under any outcome I can name: the error
  of P is 0.04 to 0.12 at W = 10 and unreadable at W = 0, and the question they answer (when does the bare
  mark lose its coherence) can be had exactly at L ≤ 14.
- **What would make the run not worth its cost.**
  1. All three waits give the 100 μs value within error at both W. Then the loss is over before 3 μs and
     the run adds an upper bound to K15's 20 μs, nothing else. By my prediction this is likely for the
     bulk of the loss.
  2. The error of the kept share at W = 0 (E090) exceeds 0.15. Then (b) cannot be read and only W = 10 is
     left, a time scale without a comparison.
- **Cheaper first, both tier A.** The time course of the tilt inside the wait is already recorded (section
  1, step 3). And the exact code at L = 13 or 14 can sample the detached wait every 1 μs at W = 0 and 10.
  If neither shows a W-dependent time, I would not spend the cluster time. This is advice to the human,
  not a request to an arm.

## 7. My headline notes: what changes

**E060, section 1.**
- **Sentence 2, added:** *and it sits in the populations of the bare bath: after 100 or 200 μs with the NV
  detached it has changed by 2 % at most (K19).*
- **Sentence 3, changed:** the height of the peak equals the ratio of the bare spectra *at zero wait and in
  the median only. After a detached wait the probe keeps 0.68 to 0.76 of its peak where the spectral mark
  keeps 0.39 to 0.51 (W = 10): the two are not the same quantity (K19).*
- **Sentence 5** (as amended in E062: "the share at L = 17 is not known"): *now known. At L = 17 the narrow
  spectral mark keeps 0.39 to 0.51 at W = 10 and 0.19 to 0.40 at W = 5; the broad tilt keeps 0.13 to 0.66.*
- **Sentence 8, added:** *The bond energy next to the NV relaxes within 100 μs once the NV is detached (the
  tilt of the spectrum falls); the background of the tail ratio does not. So the background is neither.*
- **Sentence 10** (E074 version), the clause "how long the mark lives after the cooling stops" is replaced:
  *With the NV detached, 0.42, 0.49 and 0.60 of the probe's peak (W = 0, 5, 10) is still there after 200 μs
  and, being population of the bare bath, stays apart from a slow part of a few per cent. The rest is gone
  before 100 μs. Not known: the time of that loss at L = 17, whether the kept share truly depends on W, and
  what happens with the NV attached between cycles.*
- Sentences 1, 4, 6, 7, 9: no change. Sentence 1 gains a fact from E088: at W = 0 the ten-seed curve has a
  narrow excess of 0.20 to 0.22 ± 0.04 at zero wait. My E089 premise "no peak at W = 0" was wrong.

**E074.** Section 1 (the chain) does not change. One clause is overtaken: "keeping the states leaves the
snapshot of E062 open". The snapshot's question is answered by E088 at 100 and 200 μs (E062 guessed 0.3 to
0.5; found 0.39 to 0.51 at W = 10), so the choice "chain or snapshot" no longer exists; the chain stands
alone.

**Withdrawn outright.**
- E089 S6 and its ground (the tilt stays because the energy is conserved).
- The ground of E089 T4 (the background is the tilt read by the NV). The line held; the ground did not.
- E089 T3's argument that probe and spectrum must lose the same share.
- E062, "the slow part is one error bar at L = 17": true for the spectrum, false for the probe, where
  paired errors resolve a fall of 0.01 in ln K at 5 to 9 errors.

## Limits

- Sections 1 to 3 explain after the fact. The only statements made before the data are in E089, and five
  of its sixteen lines failed or missed.
- Section 0 assumes the far coherences give nothing after 100 μs. The slow part (section 4) is the size of
  the error in that: 2 to 4 % of the peak.
- The level-spacing estimate uses a band width I did not compute; the factor between its ends is 4.
