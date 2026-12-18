# E069 (Theorist): why a + outcome is followed by more + outcomes (K17), and what that does to the ten-cycle chain

2026-12-18. Pen and paper on the printed table of E065, plus arithmetic on the NV–P1 couplings
(`E069_theorist_tilt.py`, output `E069_theorist_tilt_output.txt`; no bath Hamiltonian, no data read).

**What I had seen and what not.**
- Seen: all of E065 (K17) and the table of E066 (K18). So sections 1 to 3 are **post hoc** for seeds 309 to
  318 at L = 12.
- Not seen: `E068_*` (new seeds 324 to 336) and `E070_*` (L = 17). Both appeared in `reports/` while I
  wrote. I did not open them. The numbers in sections 1.4 and 4.2 are filed blind against them.
- Couplings looked at: the five largest NV–P1 couplings of 309, 313, 314 at L = 12 and L = 17. From the
  three largest of 313 and 314 I worked two numbers by hand (section 1.3). I did not compute my number
  for 309 to 318 at L = 12; the arm does that.

**Status of the sections.** Sections 1 to 6 were written before the dispatcher's addendum and before I
opened E068 and E070 (file time of this report 17:17:23; the two tables are from 17:13). They are left as
filed. **Section 7 scores their lines; section 8 replaces section 4.3. Where they differ, 7 and 8 hold.**
In one line: the configuration is the slow property and the lines on the order at W = 10 and on L = 17
hold, but "at W = 0 the phase averages" is wrong at L = 12, and in the weakly tilted seeds at L = 17 the
tilt is too small to carry the correlation.

**Words.** A *cycle* is T with the NV driven at ω = 4.0 MHz, then the NV is read in X and put back in −X.
p₊ is the probability of reading +. C(l; m) = P(+ at m + l | + at m) − P(+ at m + l | − at m). A
*configuration* s is the up/down pattern of the P1 along z. b_s = Σᵢ (J₀ᵢ/4) sᵢ is the field it puts on
the NV. *Tilt*: in that field the NV turns about an axis tilted by θ_s, sin²θ_s = 4b_s²/(ω² + 4b_s²), and
is found at + with probability sin²θ_s · sin²(ω_b T/2), with no energy taken from the bath.

## Short answers

1. **The sign is positive because a click is news about the bath's configuration, and the configuration
   is still there one cycle later.** Exact identity below: C(1) = (spread of p₊ over the bath) + (what a +
   cycle does to the next p₊). The second term is negative for quanta taken from a supply. It is the one
   I kept in E060. The first is positive, and I left it out. The slow property x is the configuration,
   through the tilt. One number per seed from the couplings: Q10, section 1.4.
2. **The persistence is counted in cycles, not in microseconds, so it is not a memory time of the free
   bath.** Cycles ten times longer lose the same share. It measures how much of the spread of p₊ sits in
   things the cycles do not change. Disorder gives the bath more of them.
3. **The bath gives more after a + because the configurations in which the NV clicks more are the ones
   in which the bath gives more.** A selection, not a depletion. In 314 the + selects the configurations
   in which the NV is most tilted, and there the NV starts each cycle hot in its own frame and gives
   energy to the bath. Hypothesis; one printed number supports it.
4. **The click record can carry the chain, but only if the probability of + is stored per trajectory at
   every reset.** Then the noise is not that of counting clicks. Statistic: the spread of that probability
   over trajectories, S(m). At L = 17 I expect the correlation in the five weakly tilted seeds to be a
   third of the L = 12 value: the couplings are 0.70 times those of L = 12. Lines in section 4.
5. **Headline: sentence 9 gains one clause, sentence 10 one, and the proposal changes.**

## 1. Why positive in every seed

### 1.1 Exact identity (derived)

Let K₊ and K₋ be the two operators that one cycle with outcome + or − applies to the bath, and
E = K₊†K₊. Then p₊ = ⟨E⟩, and with p₊′ the probability of + one cycle later without conditioning,

    C(1) = [ ⟨E²⟩ − ⟨E⟩²  +  ⟨K₊†E K₊ − E²⟩ − p₊(p₊′ − p₊) ] / (p₊ p₋).

- **First term: the spread of p₊ over the bath state.** Never negative. If the bath is a mixture of
  states x, each with its own p(x), and a cycle does not change x, the rest vanishes and
  **C(1) = Var_x(p) / (p̄(1 − p̄))**, the same at every lag.
- **Second term: what a cycle that ended in + does to the next click.** For quanta taken from independent
  lines (my picture of E064) the two terms together are −Σ εₐ² n̄ₐ² / (p₊p₋): negative and small. That is
  the line I filed in E060. It fails in all five seeds.
- So the sign says: **the spread wins over the depletion, in every seed.**

### 1.2 What x is (derived for the tilt part; that it dominates is read off the data)

- For a fixed configuration s the NV clicks by tilt with p(s) = sin²θ_s · sin²(ω_b T/2). The operator is
  a function of b alone, it does not change s, and it takes no energy. So the tilt clicks have spread and
  no depletion.
- **x is the configuration of the P1, seen through the field b_s.** It is not the mean tilt that
  matters but how much the tilt differs between configurations.
- In E064 I wrote that 45 to 90 % of the clicks in the weakly tilted seeds are tilt at L = 12, and then
  estimated C from the quanta alone (0.02). That was the error.
- Size, for a seed with many weak couplings (b roughly Gaussian, tilt small): Var(p) is 2 to 3.5 times
  p̄_tilt², so C(1) is of the order of p̄ itself. Found at W = 10, m = 10: C(1)/p₊ = 1.07, 0.75, 1.17,
  1.13, 1.15 in 309, 310, 312, 315, 317.

### 1.3 Why larger at W = 10 (hypothesis, from two seeds by hand)

Two limits of the same formula:
- **The bath moves during the cycle.** The precession phase averages: p(s) = ½ sin²θ_s. Spread V_avg.
- **The bath holds still during the cycle.** Each configuration has its own definite phase, unrelated to
  its neighbour's: the factor sin²(ω_b T/2) is anywhere between 0 and 1. Spread
  V_frz = (3/8)⟨sin⁴θ⟩ − ¼⟨sin²θ⟩², always larger.

By hand, three largest couplings, with the printed p₊ of cycle 1:

| L = 12 | phase averaged | found W = 0 | found W = 10 | phase definite |
|---|---|---|---|---|
| 313 | 0.14 | 0.109 | 0.166 | 0.33 |
| 314 | 0.04 | 0.014 | 0.100 | 0.23 |

- W = 0 sits at or below the averaged value. W = 10 sits between the two, 15 to 30 % of the way up.
- Reading: **disorder holds part of the configurations still for a whole cycle, and that adds spread.**
- It also fits that C(1) is the same for cycles of 20 and 200 μs (0.084 against 0.087 in the median): a
  phase that is definite but unrelated between configurations gives the same spread at any T.
- Two seeds, rough numbers, after the fact. Not more than a hypothesis.

### 1.4 The number, and the lines

From the couplings J₀ᵢ and ω alone, over all 2¹¹ configurations with equal weight:

    f̄ = mean_s ½ sin²θ_s,   V_avg = var_s ½ sin²θ_s,   V_frz = (3/8) mean_s sin⁴θ_s − f̄²
    Q0  = V_avg / (f̄(1 − f̄))                              for W = 0
    Q10 = [V_avg + 0.2 (V_frz − V_avg)] / (f̄(1 − f̄))      for W = 10   ← the one number

The 0.2 is the share read off the table above. It is fixed here and not to be tuned.

**Seeds 309 to 318 (form not blind; the arm computes: `python E069_theorist_tilt.py l12 309 318`).**
- Rank correlation of Q10 with C(1; 10) at W = 10, T = 200 μs, ten seeds. **Wrong if below 0.5.**
- It must also beat the mean tilt f̄ (same output). If f̄ orders the ten better than Q10, my number adds
  nothing to "more tilt, more correlation". For reference, the printed p₊ itself gives 0.79.

**Seeds 324 to 336 (blind: E068 not opened).**

| seed | f̄ | Q0 | Q10 | | seed | f̄ | Q0 | Q10 |
|---|---|---|---|---|---|---|---|---|
| 324 | 0.132 | 0.046 | 0.065 | | 331 | 0.022 | 0.029 | 0.034 |
| 325 | 0.275 | 0.017 | 0.057 | | 332 | 0.115 | 0.012 | 0.026 |
| 326 | 0.038 | 0.038 | 0.045 | | 333 | 0.021 | 0.029 | 0.034 |
| 327 | 0.346 | 0.024 | 0.080 | | 334 | 0.067 | 0.064 | 0.078 |
| 328 | 0.117 | 0.039 | 0.056 | | 335 | 0.128 | 0.107 | 0.132 |
| 329 | 0.215 | 0.079 | 0.114 | | 336 | 0.073 | 0.069 | 0.083 |
| 330 | 0.488 | 0.000 | 0.095 | | | | | |

- **A.** Rank correlation of Q10 with C(1; 10) at W = 10 over the 13 seeds. **Wrong if below 0.5.**
- **B.** Seed 330 has one P1 that tilts the NV fully in both of its states (f̄ = 0.49, Q0 = 0). If the phase
  averages, a click there carries no news. So: C(1; 10) at W = 0 at most 0.04, and at W = 10 at least
  twice the W = 0 value. **Wrong if** the W = 0 value is above 0.06 or the ratio is below 1.5. This is
  the one seed that separates "the phase matters" from "the tilt alone".
- **C.** Rank correlation of Q0 with C(1; 10) at W = 0. **Wrong if below 0.3.** A weaker line: at W = 0
  more of the clicks are quanta.
- The sizes are not predicted from the couplings alone: clicks that are quanta dilute C by the factor
  f̄(1 − f̄)/(p₊(1 − p₊)), and p₊ needs the bath.

## 2. The persistence C(4)/C(1)

**Derived.** C(l) is the covariance of E with E carried l − 1 cycles forward by the cycle without
read-out. What does not change under the cycles keeps its share for ever. One such thing is exact: every
cycle conserves the total S_z of the P1. So C(l) has a floor that never decays, the spread of p₊ between
S_z sectors.

**Read off the data.**
- **It is counted in cycles, not in time.** At W = 10 the median C(4)/C(1) is 0.78 for cycles of 20 μs
  and 0.76 for 200 μs: 60 μs or 600 μs of waiting, the same loss. At W = 0, 0.57 against 0.45: a small
  part is time. This is K11 and E057 again at L = 12: resets erase, waiting does not.
- **It is not one rate.** 312 at W = 10: C = 0.089, 0.075, 0.072, 0.071 at lags 1 to 4, a step down and
  then flat. At W = 0: 0.041, 0.021, 0.016, 0.014, still falling.

**So what does it measure?** Not a memory time. It measures **how much of the spread of p₊ sits in
quantities the cycles leave alone.** With disorder more configurations are held (section 1.3), so more
of the spread is kept. A count of what the bath keeps, taken without a spectrum, at one frequency.

**A split the arm can make exactly, if wanted.** Project on the S_z sectors of the P1: C(l) = part
between sectors + part within. The part between cannot decay.
- Guess: at W = 10 the part within sectors is more than half of C(4; 10) in at least 7 of 10 seeds (the
  memory is more than the conservation law). At W = 0 the part within sectors falls by more than half
  from lag 1 to lag 4 in at least 7 of 10.

**L = 17. Guess.**
- W = 10: C(4)/C(1) between 0.6 and 0.85. What holds a configuration is local and does not know the size.
  Lower than at L = 12 because more of the clicks are quanta (section 4.1).
- W = 0: below the W = 10 value in the same seed, in at least 7 of 10. I give no number: if the clean
  bath at L = 17 keeps only its S_z, C(1) falls to the floor and the ratio rises again.

## 3. Why the bath gives more after a +, and why 314 is the exception

**Derived.** The same identity with the energy in place of the second click:
dE₊ − dE₋ = Cov(p₊, energy given)/(p₊p₋) over the bath state, plus the depletion term. Depletion says:
after a quantum is taken, less is left, so less after a +. Found: more after a +, in 9 of 10.

**Reading.** The probability of a quantum also depends on the configuration: which lines sit at the NV's
splitting depends on the field b_s, and on which P1 are up. A + is evidence for a configuration that
gives. So the lines of E064 are not independent of x. That law still gives the fall of the energy with
m; it does not give the click record.

**314. Hypothesis.**
- At L = 12, 314 has one P1 with J₀ᵢ/4 = 2.35 MHz, above ω/2 = 2. The NV is tilted by 50 to 60° in every
  configuration; the other P1 move that by ±15°.
- The NV is reset to −X, which is not its lower state in the tilted frame. It starts each cycle with a
  weight sin²(θ/2) = 0.1 to 0.25 in its upper state. That part can give its quantum to the bath.
- An NV in a mixture of its two states cannot cool the bath's lines at its splitting below its own
  polarisation, cos θ. In a strongly tilted configuration that limit is reached soon.
- A + selects the most tilted configurations (hottest NV): the bath takes. A − selects the least tilted:
  the bath gives.
- **Printed number that supports it** (314, W = 0, T = 200 μs, m = 30): after + the bath *takes*
  0.117 MHz (weight 0.30), after − it *gives* 0.053 MHz (weight 0.70). Sum −0.002 MHz. **The stopped
  chain of 314 has not stopped: two flows of 0.035 MHz cancel.**
- Not explained: 311 has also stopped at W = 0 and there the bath gives after a + (−0.069) and takes a
  little after a − (+0.007).

**This contradicts my E064 for 314.** I wrote that in the stopped seeds "no transition of the bath at the
NV's splitting has anything left to give". In 314 they exchange 0.05 to 0.12 MHz per cycle in each
branch. My lines for E067 stay as filed; the dispatcher should read its result with this in mind.

## 4. The ten-cycle chain

### 4.1 Why L = 17 should differ from L = 12 (derived from the files)

- The L = 12 system of a seed is the first 11 P1 of the same points in a smaller box. Every coupling is
  1.42 times its L = 17 value (checked on 309, 313, 314: 1.40 to 1.50).
- So b² is half, the tilt of a weakly tilted seed is half, and its spread a quarter. Q10 at 4 MHz:
  0.02 to 0.06 in the five weakly tilted seeds at L = 17.
- At L = 17 only 28 to 43 % of the NV's clicks in those seeds are tilt (K3), which dilutes further.
- **Expected C(1; 1) at L = 17, W = 10, weakly tilted five: 0.005 to 0.035**, against 0.03 to 0.07 at
  L = 12. Counting clicks would need 10 000 to 50 000 pairs per seed. 1 800 are not enough.
- P1 number 12 to 16 are missing at L = 12. In 313 the missing one is the dominant P1 (J₀ᵢ/4 = 8.1 MHz at
  L = 17). **Group names made at L = 17 do not carry to L = 12, and sizes of C do not carry back.**

### 4.2 Lines for L = 17, lag 1, on file against E070 (not opened)

From `E069_theorist_tilt_output.txt`, L = 17, ω_c = 3.5 and 4.5 MHz:

| seed | 309 | 310 | 312 | 315 | 317 | 311 | 314 | 318 | 313 | 316 |
|---|---|---|---|---|---|---|---|---|---|---|
| Q0, 3.5 MHz | 0.025 | 0.042 | 0.059 | 0.050 | 0.058 | 0.061 | 0.054 | 0.040 | 0.001 | 0.001 |
| Q10, 3.5 MHz | 0.030 | 0.051 | 0.070 | 0.060 | 0.069 | 0.095 | 0.087 | 0.097 | 0.091 | 0.085 |
| Q10, 4.5 MHz | 0.020 | 0.035 | 0.050 | 0.042 | 0.050 | 0.082 | 0.075 | 0.098 | 0.087 | 0.078 |
| Q10, 2 / 6 MHz | 6.0 | 4.4 | 3.8 | 4.1 | 3.7 | 1.7 | 1.7 | 1.0 | 1.2 | 1.4 |

- **D.** 313 and 316, W = 0: C(1; 1) at most 0.03 (mean of 3.5 and 4.5 MHz). One P1 tilts the NV fully
  in both of its states, so a click carries no news unless the phase is held. **Wrong if** above 0.05 in
  either seed.
- **E.** Weakly tilted five, W = 10: median C(1; 1) between 0.005 and 0.035. **Wrong if** above 0.05 (as
  large as at L = 12) or not positive.
- **F.** Weakly tilted five, W = 10: C(1; 1) at ω_c = 2 MHz is more than twice that at 6 MHz in at least
  4 of 5. **Wrong if** the ratio is below 1.3 in three or more. A tilt falls as 1/ω²; clicks that are
  quanta have no reason to.
- **G.** 311, 314, 318 at W = 10: each above the median of the weakly tilted five. **Wrong if** two of
  the three are below it.

### 4.3 Does the click record carry the run?

**Yes, on one condition, and for a different statistic.**
- **Condition:** the run stores, per trajectory, the outcome and the probability of + at every reset
  (⟨σx⟩ of the NV at the end of each cycle). A trajectory at L = 17 is one pure state in 131 072
  dimensions, so its probability of + is that of its whole outcome record, to a part in a few hundred.
  The noise of counting clicks is gone. The existing chain files do not have this (E034).
- **Statistic: S(m) = variance over trajectories of the probability of + at reset m, divided by
  p̄(1 − p̄).** S(1) = 0. S(2) ≈ C(1; 1)². If the bath keeps x, every click adds news and S(m) grows; if x
  is lost between cycles, S stays where it is.
- Rough rule (clicks as small, independent pieces of news; persistence λ per lag):
  S(m)/S(2) ≈ (1 − λ^(2(m−1)))/(1 − λ²). With the L = 12 medians, λ = 0.91 at W = 10 and 0.77 at W = 0:
  **S(10)/S(2) ≈ 5.8 against 2.4.**
- With it the lags come for free: C(l; m) for l up to 9 from the same trajectories.
- **Seeds:** 311, 314, 318 singly; 309, 310, 312, 315, 317 pooled. W = 0 and 10. 313 and 316 only if
  line D holds (then they test the phase).

**Lines for the chain at L = 17 (guess, from L = 12 numbers and the rough rule).**
- W = 10: S(10)/S(2) at least 3.5 in two or more of 311, 314, 318. **Wrong if** below 2.5 in two of the
  three.
- W = 0: S(10)/S(2) below the W = 10 value of the same seed in at least two of the three. **Wrong if**
  it is above in two or more.
- **Worthless if** the reset draws are shared between trajectories or cycles (N6, K18 caveat), or the
  probability of + is stored only as an average over trajectories.

**Cost.** 8 seeds, 2 W, 100 trajectories, 10 cycles of 100 steps: 1.6 million steps, 6 to 11 thousand
core-hours on CPU. No probes. Half of stage 1 of E060.

**Order I would follow. The decision is the human's.**
1. E070 (on disk). If C(1; 1) at L = 17, W = 10 is not positive in 311, 314, 318, drop the chain.
2. S(m) exactly at L = 12 (tier A, density-matrix arm: all 512 records of nine resets, or 1 000 sampled
   trajectories). It tests the rough rule before anything is spent. My line: S(10)/S(2) larger at W = 10
   than at W = 0 in at least 8 of 10 seeds; median at W = 10 above 3.5. **Wrong if** fewer than 6 of 10,
   or the W = 10 median is below 2.5.
3. If both come out: the chain goes back to first place, for S(m) and C(l; m). It would say whether the
   disordered bath at L = 17 keeps its configuration over ten cycles while the clean one forgets. That is
   the many-cycle question, put to the click record and no longer to the energy.
4. If either fails: the snapshot run of E062 stays first.

## 5. The headline note

- **Sentence 9, one clause added:** *at L = 12 a + at one reset raises the probability of + at the next
  resets in every seed, more and for longer at W = 10 (K17: keep). Reading: the click is a weak
  measurement of the bath's configuration through the tilt of the NV (hypothesis, E069).*
- **Sentence 10 (as rewritten in E064), one clause added:** *at L = 17 the second cycle takes 0.78 of the
  energy of the first at W = 0 and 10 alike (K18).*
- **The proposal** (third of "the three sentences that matter most"): no longer "a chain of ten cycles
  recording the energy per cycle". Now: *a chain of ten cycles that stores the probability of + per
  trajectory at every reset, after two free checks (section 4.3).*
- Sentences 1 to 8: no change.

## 6. What was wrong in my earlier reports

- **E060, click line for the weakly tilted seeds: wrong.** I counted every + as a quantum from a supply.
- **E064, "expected difference about 0.02": wrong by a factor 2 to 4 at L = 12**, for the same reason,
  although the same report said most of those clicks are tilt.
- **E064, section 3, the stopped state:** contradicted for 314 by the printed branch energies (section 3
  above).
- **Seed groups across sizes:** I used "weak five" for L = 12 in E064 as if the systems were those of
  L = 17. They are not (section 4.1).

## 7. Score of the lines of 1.4 and 4.2 (after the addendum; `E069_theorist_score.py`)

**L = 12, seeds 324 to 336 (E068), T = 200 μs, m = 10.**

| line | filed | found | verdict |
|---|---|---|---|
| A | rank correlation of Q10 with C(1; 10) at W = 10, wrong if below 0.5 | **+0.87** | holds |
| | must beat the mean tilt f̄ | f̄ gives +0.80, the printed p₊ +0.82 | a small gain, not a clear one |
| B | 330 at W = 0 at most 0.04; wrong if above 0.06 | **0.102** | **wrong** |
| | 330 at W = 10 at least twice W = 0 | 0.315, ratio 3.1 | holds |
| C | rank correlation of Q0 with C(1; 10) at W = 0, wrong if below 0.3 | **−0.12** | **wrong** |

**L = 17 (E070), C(1; 1), mean of ω_c = 3.5 and 4.5 MHz.**

| line | filed | found | verdict |
|---|---|---|---|
| D | 313, 316 at W = 0 at most 0.03; wrong if above 0.05 | 0.025, 0.033 | 313 holds; 316 between the two marks |
| E | weakly tilted five, W = 10: median in 0.005 to 0.035; wrong if above 0.05 | **0.0335** (0.029 to 0.035) | holds, at the upper edge |
| F | same five, W = 10: C at 2 MHz over C at 6 MHz above 2 in at least 4 of 5 | 3.5, 3.8, 2.3, 7.9, 3.0 | holds, 5 of 5 |
| G | 311, 314, 318 at W = 10 each above the median of the five; wrong if two below | 0.034, 0.027, 0.074 | **not met**: 314 below, 311 level. Not wrong by the letter |

Seven lines: four hold, two are wrong, one is not met.

**What the two wrong lines say.** Both are the same statement: "at W = 0 the precession phase averages,
so only the tilt's size counts". At L = 12 it does not average:
- 330, where the tilt's size is the same in every configuration, has C = 0.10 at W = 0.
- C exceeds the phase-averaged tilt value in 9 of 13 seeds at W = 0.
- After the fact: with the phase taken as definite, the scale V_frz/(p₊(1 − p₊)) fits both W. C(1; 10)
  is 0.66 of it at W = 10 (quartiles 0.56 to 0.89) and 0.45 at W = 0 (0.28 to 0.68). The number
  V_frz/(f̄(1 − f̄)) orders the 13 seeds with +0.92 at W = 10 and +0.35 at W = 0. So my 0.2 was too low, and
  the plain definite-phase number would have been the better one to file.
- A reading, not tested: a small clean bath moves fast, and the NV then sees a mean field that is again
  definite. The phase is lost only when the bath moves at about the rate of its coupling to the NV.

**What L = 17 adds.**
- **313 and 316 are the clean case.** One P1 tilts the NV fully in both of its states, so the size of
  the tilt carries no news (Q0 = 0.001). Found: 0.025 and 0.033 at W = 0, 0.079 and 0.158 at W = 5,
  **0.138 and 0.172 at W = 10**, which is 0.3 to 0.4 of the definite-phase scale. In these two seeds the
  correlation at W = 10 can only come from a field that holds still for a whole cycle of 200 μs. At
  L = 17 the clean bath does lose the phase (0.06 to 0.08 of the scale) and the disordered one does not.
- **The weakly tilted five do not fit the tilt.** Their C at W = 10 is 0.9 to 3.2 times the
  definite-phase scale, which is a ceiling for tilt clicks. So there most of the news is in the quanta:
  whether the bath gives depends on the configuration (section 3). The fall with ω_c (line F) fits a
  tilt, but I cannot claim it for the tilt.
- **311 and 314 sit low** (0.2 of the scale). Not explained.
- At W = 0 the sign turns negative above 4.5 MHz (E070). This is the identity of 1.1 at work: the spread
  falls as 1/ω² or faster, the depletion does not, and at high ω_c the depletion wins. Post hoc.

**So, for question 1:** x is the configuration of the P1 (stands). It reaches the NV's click in two
ways: through the phase of the NV's precession in a field that holds still (seen cleanly in 313, 316,
330), and through which quanta are on offer (the weakly tilted seeds at L = 17). The size of the tilt
alone is not it.

**E066 and my law (E064).** r₂ at L = 17 is 0.78 at W = 0 and 0.75 at W = 10: the branch "both near 0.7"
of E064, so the energy record of ten cycles would not separate W. r₃ at W = 10: 0.648 (312) and 0.493
(313) against 0.594 from the law. One above, one below, each by 0.05 to 0.10. With two seeds neither a
confirmation nor a failure.

## 8. The chain, as I would now specify it (replaces 4.3)

**What is already known at L = 17 without it.** Lag 1 from the first reset, every seed, W and eight
frequencies (E070). Lag 2 in two seeds at W = 10: 312 keeps 0.57, 313 keeps 0.95. The energy of cycles 1
and 2 everywhere, cycle 3 in two seeds.

**What only a chain decides.**
1. **Whether the disordered bath at L = 17 keeps what the clicks report for ten cycles, and the clean
   bath does not.** Lags 3 to 9 do not exist, and at W = 0 and 5 not even lag 2.
2. Whether the record adds up: S(m), the spread over trajectories of the probability of + at reset m.
3. As a by-product, the energy per cycle to m = 10 at L = 17 (the lines of E064 stay on file).

**Specification.**
- **Seeds, six:** 313, 316 (one dominant P1; largest signal; the phase test), 311, 318 (tilted), 312,
  315 (weakly tilted).
- **W = 0 and 10.** W = 5 only for 313 and 316 if there is room: there W = 5 already sits near W = 10.
- **Cooling frequency 4.0 MHz**, the frequency of all other long data. At 4.0 MHz the lag-1 correlation
  at W = 0 is near zero in most seeds and 0.03 to 0.17 at W = 10: the largest contrast on file.
- **Ten cycles of 200 μs. 100 trajectories** (Haar states) per seed and W.
- **Stored per trajectory and cycle:** the reset outcome, ⟨σx⟩ of the NV at the end of the cycle, the
  three bath energy terms. No states, no probes.
- **Reset draws independent between trajectories and between cycles** (the shared 50 draws of K18 and
  the reused draw of N6 would void it).

**Cost.** 6 × 2 × 100 × 10 × 100 = 1.2 million steps: 4 to 8 thousand core-hours on CPU at 13 to 25 s
per step. With 50 trajectories half of that; lag 1 needs no more (error 1e-4 in E070), but the classes
of records at lags 3 to 9 get thin.

**Lines (L = 17, 4.0 MHz). The sizes are guesses from L = 12 and from the two seeds with lag 2.**
- **313, 316, W = 10:** C(4; 1) at least 0.75 of C(1; 1). **Wrong if** below 0.6 in either.
- **312, W = 10:** after the first step the loss stops, as at L = 12: C(4; 1) at least 0.7 of C(2; 1).
  **Wrong if** below 0.5.
- **W = 0 against W = 10:** C(4; 1)/C(1; 1) is lower at W = 0 in 313, 316 and 318. **Wrong if** it is
  higher at W = 0 in two of the three. (In the others C(1; 1) at W = 0 is too near zero for a ratio.)
- **S(m), W = 10:** S(10)/S(2) at least 3 in 313 and 316. **Wrong if** below 2 in either.
- **S(m), W = 0:** S(10)/S(2) below the W = 10 value in both. **Wrong if** above in both.
- **C(1; m) grows with m** at W = 10, as at L = 12 (0.064 to 0.087): C(1; 9) above C(1; 1) in at least 4
  of 6 seeds. **Wrong if** in 2 or fewer.
- **Worthless if** the draws are shared, or ⟨σx⟩ is stored only as an average over trajectories.

**Before it, free (tier A, density-matrix arm):** S(m) exactly at L = 12, all 512 records of nine
resets or 1 000 sampled trajectories, seeds 309 to 318, W = 0 and 10. My line stays as in 4.3: larger
S(10)/S(2) at W = 10 in at least 8 of 10 seeds, median at W = 10 above 3.5; wrong if fewer than 6 of 10
or the median is below 2.5. If that fails, S is not the statistic and the chain should rest on C(l; 1).

**Where it stands against the snapshot run of E062.** The lag-1 result at L = 17 has the sign, the
W order in 10 of 10 seeds and an error of 1e-4. That was the condition I set in 4.3. **I put the chain,
in this form, back in first place**, at about a third of the cost I gave in E060 and with no probes.
The snapshot run stays second. The decision is the human's.

**Headline, in addition to section 5.** The clause for sentence 9 should carry L = 17: *at L = 17 the
same holds after the first reset: positive in 10 of 10 seeds at W = 10 and larger than at W = 0 in 10 of
10; near zero at W = 0 around 4.5 MHz (K17, E070).*
