# E074 (Theorist): the click-record chain at L = 17, final form of the proposal

2026-12-18. For the human's choice of the next cluster run. One page, then the lines. Sources: E065, E068,
E070 to E073 (K17), E066 (K18), my E069. Feasibility and cost are the dynamite arm's (E073), not mine.

**Words.** A *cycle*: 200 μs with the NV driven at 4.0 MHz, then the NV is read in X and reset to −X.
C(l; m): probability of + at reset m + l after a + at reset m, minus the same after a −. K(l): the mean of
C(l; m) over m = 1 to 6. **Persistence P = K(4)/K(1).**

## 1. The run

| | |
|---|---|
| seeds | 313, 316 (one dominant P1), 311, 318 (tilted), 312, 309 (weakly tilted) |
| W | 0 and 10 |
| drive | 4.0 MHz |
| length | 10 cycles of 200 μs, 100 steps each |
| trajectories | 100 Haar states per seed and W |
| stored | what default/chunk mode writes already, per trajectory and cycle: reset outcome, its probability, ⟨σx⟩ of the NV, the bath energy terms. States after every cycle, cycle 10 included (23 + 2.5 GB) |
| draws | `reset_seed_policy: per_trajectory`, a distinct `cycle_index` per cycle, a different init range per W, no `reset_sampling_epsilon` (E073) |
| cost (E073) | 1.2 million steps. **About 3 600 core-hours, 8 300 as the ceiling.** 30 to 40 h of wall time, 15 to 25 h with 2 pairs per task. No GPU. No change to the four core files. Cycle 1 rerun whole |

- **One change against E069: 309 in place of 315.** At W = 0, 315 has no lag-1 correlation to follow
  (+0.003 at L = 17); 309 has +0.032.
- **S(m) is dropped.** My count line for it failed at L = 12 (E072: larger at W = 10 in 2 of 10 seeds). By
  the rule I set in E069 the run rests on C(l; m) alone.
- Keeping the states costs nothing and leaves the probes of E060 and the snapshot of E062 open on the
  same trajectories later.

**Would 50 trajectories do?** For lag 1 and for the energy, yes: the error at lag 1 is 1e-4 from 50
states (E070). For the persistence, no. From the 1 000-trajectory run of 313 the error of P per seed is
about ±0.07 at 100 trajectories and ±0.10 at 50; at W = 0, where K(1) is 0.02 to 0.03, about ±0.15 and
±0.21. The gap between W = 0 and W = 10 is expected at 0.25. With 100 it is seen at about 2.5 errors
over four seeds, with 50 at under 2. **Lost with 50: the comparison of W = 0 with W = 10, which is the
point of the run.** These errors are my estimates, not measured.

## 2. The three sentences

- **It decides** whether a disordered bath at L = 17 still holds, four to nine cycles later, what one
  reset outcome reported about it, and whether the clean bath holds it for a shorter time: exactly, up to
  L = 13, the persistence is larger at W = 10 by 0.25 at every size, but it falls with size at both W.
- **It cannot decide** what the remembered property is, anything about the spectral mark or how long it
  lives, or whether many cycles cool a disordered bath differently: the energy of ten cycles is known not
  to separate W (K16, K18).
- **If it is not run:** the snapshot run of E062 (about 1 500 core-hours, how much of the mark is
  population), and the exact persistence carried to L = 13 on all ten seeds and to L = 14 on a few, at no
  cluster cost, to see whether the fall at W = 10 goes on.

## 3. Lines for L = 17, 4.0 MHz

Statistic for all of them: P = K(4)/K(1), from the same m = 1 to 6 in both.

**L1. 313, W = 10: P at least 0.75. Wrong if below 0.6. Kept.**
- Ground: the one direct number at L = 17. In 313 the second lag keeps 0.95 ± 0.03 of the first
  (E070, 1 000 trajectories). Even if every further lag lost as much, P = 0.86.
- E071's fall with size is a median over systems that are not this one: at L ≤ 13 the dominant P1 of 313
  is not in the system, and every coupling is 17/L times larger than at L = 17.

**L2. 316, W = 10: P at least 0.6. Wrong if below 0.45. Lowered from 0.75.**
- Ground: no second lag exists for 316. Same build as 313 (one dominant P1, the largest lag-1 value,
  0.17), so I expect it to hold; without a number I do not claim 0.75.

**L3. 311, 318, 312, 309 at W = 10: median P at least 0.3. Wrong if below 0.2. New.**
- Ground: E071 at W = 10 gives 0.84, 0.84, 0.75, 0.69 at L = 8, 10, 12, 13. A fall of 0.03 to 0.06 per
  spin puts L = 17 at 0.45 to 0.57. And 312 at L = 17 keeps 0.57 at the second lag: 0.19 if every lag
  loses as much, up to 0.57 if the loss stops after the first step, as it does at L = 12.
- Below 0.2 means: at L = 17 an outcome is forgotten within four cycles even with disorder.
- Replaces "312: C(4; 1) at least 0.7 of C(2; 1)" of E069, which a single seed cannot carry at this error.

**L4. W = 0 against W = 10: the gap G.** G = median of P(W = 10) − P(W = 0) over the seeds whose |K(1)| at
W = 0 is above 0.01 (expected: 313, 316, 318, 309, 312).
- Expected: 0.15 to 0.35. Ground: 0.21 to 0.32 at every size from L = 8 to 13, not shrinking (E071).
- **"The difference does not survive at L = 17" means: G below 0.10, or P larger at W = 10 in fewer
  than 3 of the usable seeds.**
- **Undecided** if fewer than 3 seeds are usable at W = 0, or the error of G is above 0.10. At 4.0 MHz
  the lag-1 value at W = 0 is small, so this can happen; it is the weak point of the run.

**L5. C(1; m) grows with m at W = 10:** C(1; 9) above C(1; 1) in at least 4 of 6 seeds. Wrong if in 2 or
fewer. Kept from E069. Ground: at L = 12 the median goes from 0.064 to 0.087.

**L6. Energy, unchanged from E064:** W = 10, energy of cycle 10 over cycle 1 between 0.25 and 0.42; wrong
if above 0.5. The law gives 0.27.

**Worthless if** the run is made in batch mode, the cycle configs lack the two draw keys, or
`reset_sampling_epsilon` is set (E073, its list of five).

## 4. The headline note, changed sentences only

- **Sentence 9, added at its end:** *A reset outcome is also remembered by the outcomes that follow: a +
  raises the probability of + at later resets, in 23 of 23 seeds at L = 12 and in 10 of 10 at L = 17 and
  W = 10, more and for longer with disorder. The memory is counted in cycles, not in time, and it is not
  the conservation of the P1's total S_z. **(K17, E068, E070, E071, E072: keep. That the click reads the
  P1 configuration: E069, hypothesis; its order at W = 10 holds, its two lines for W = 0 failed.)***
- **Sentence 10, in full:** *Not known: whether an outcome is remembered beyond two cycles at L = 17, and
  whether the difference between W = 0 and W = 10 survives there (up to L = 13 the persistence falls with
  size at both W and the gap stays at 0.25); how long the mark lives after the cooling stops; anything
  about the bath away from the NV. Known and negative: the energy given up per cycle does not separate
  W = 0 from W = 10, neither over ten cycles at L = 12 nor over two at L = 17 (0.78 of the first at
  both). The polarisation the NV loses per cycle is not a measure of cooling. **(K16, K18: keep.)***
- **The proposal (third of the three sentences that matter most):** *a chain of ten cycles at L = 17 that
  keeps, per trajectory, every reset outcome and its probability: six seeds, W = 0 and 10, 100
  trajectories, about 3 600 core-hours. It asks one question: does the disordered bath remember an
  outcome for longer than the clean one at this size?*

## 5. Corrections after E075, E076 and E067 (added 2026-12-18, after the report was logged)

No line of section 3 changes. Three statements of fact do.

- **Section 2, "if it is not run".** The snapshot run of E062 costs about 3 300 core-hours on packed
  nodes, not 1 500, and as specified it answers for W = 5 and 10 only: at W = 0 the error of its ratio
  would be 0.28 to 0.34, above the 0.2 I set as its limit (E075). W = 0 would need 1 800 to 3 500
  core-hours more. **So the two runs cost the same, and the snapshot run no longer answers at W = 0.**
  The exact persistence at L = 13 on all ten seeds is done (E076); what is left of that alternative is
  L = 14.
- **Ground of L3.** With ten seeds the persistence at W = 10 is 0.859, 0.841, 0.765, 0.679 at L = 8, 10,
  12, 13 (E076). The last step is 0.09 per spin, not 0.03 to 0.06. Extrapolated, L = 17 lies at 0.33 to
  0.52, not 0.45 to 0.57. The line (median at least 0.3, wrong below 0.2) stays; it now sits closer to
  what the small sizes suggest, and it can fail.
- **Ground of L4, and sentence 10 of the headline.** The gap is not flat at 0.25. With ten seeds it grows:
  0.22, 0.27, 0.32, 0.34 (E076); the flat value was the six seeds of E071. In sentence 10 read: *"up to
  L = 13 the persistence falls with size at both W, faster at W = 0, and the gap grows from 0.22 to
  0.34"*. The definition of "does not survive" (G below 0.10) stays. If P at W = 0 goes on falling at
  this pace it is near zero at L = 17; the run then shows it as a lag-4 value at W = 0 that is zero
  within its error.
- **E067.** My line for the stopped chains failed: "used up" holds in 311 only. It touches no line of
  this proposal. The hypothesis of E064, section 3, is withdrawn for 314 and 316.

### Added 2026-12-18, after E079 and E080

- **L1 is changed. It now reads: 313, W = 10: P at least 0.65. Wrong if below 0.5.** (Section 3 has the
  old line: at least 0.75, wrong below 0.6.)
  - Ground of the change: the old line rested on "lag 2 keeps 0.95 at L = 17, so even if every further
    lag lost as much, P = 0.86". The exact chain refutes that for this seed (E079): at L = 14 lag 2 keeps
    0.957 and lag 4 only 0.744; at L = 13, 0.999 and 0.794. The loss comes after lag 2. L = 17 has the
    same lag-2 value as L = 14, and L = 13, 14 are the only exact sizes with the surroundings 313 has at
    L = 17 (table below). 0.79 and 0.74, falling 0.05 per spin, put L = 17 at 0.6 to 0.75.
  - L2 to L6 are unchanged.
- **Correction of a factor.** The n-spin system of a seed is the first n P1 of its L = 17 draw with every
  coupling multiplied by 16/n, not 17/L as I wrote in L1's ground and in E069. Checked against the
  realization files for n = 7 to 13 to 3e-14 MHz (E080). At L = 12 the factor is 1.45, not 1.42.
- **Which exact sizes show a seed as it is at L = 17** (E080, couplings only). A seed's click
  correlation at L = 17 is largest where one P1 dominates the field at the NV; that P1 is the k-th draw
  and is absent from every system with fewer than k P1.

| seed | largest \|J₀ᵢ\|/4 at L = 17 (index of the P1) | enters at | mean tilt click probability before → after | exact sizes with the L = 17 surroundings |
|---|---|---|---|---|
| 313 | 8.13 MHz (12) | n = 12, L = 13 | 0.235 → 0.480 | L = 13, 14 |
| **316** | 5.94 MHz (15) | **n = 15, L = 16** | 0.101 → 0.451 | **none** |
| **318** | 3.12 MHz (16) | **n = 16, L = 17** | 0.139 → 0.322 | **none** (a first step at n = 12: 0.061 → 0.179) |
| 311 | 1.63 MHz (1) | from the start | smooth, 0.377 → 0.191 over n = 7 to 16 | all |
| 312 | 0.39 MHz (9) | n = 9 | smooth | all from L = 10 |
| 309 | 0.31 MHz (8) | n = 8 | smooth | all from L = 9 |

- **What this does to the proposal.**
  - The lines for 313, 316 and 318 (L1, L2, and 318's part of L3 and L4) rest on L = 17 data: lag 1 for
    all three, lag 2 for 313 only. The exact size series cannot check 316 or 318 at any size reached.
  - These are the three seeds with the largest click correlation at L = 17, and three of the five that
    L4 counts on at W = 0. For them only the run can answer.
  - **A size series for one seed is also a coupling series** (its couplings fall by 16/n as P1 are
    added, 2.3 times from L = 8 to 17, until a near P1 arrives and they jump). **For a median over seeds
    this evens out:** the n-spin systems are draws at one density, so the medians of E071 and E076 to
    E078 are a fair size trend. I wrote this too broadly in E080; the dispatcher's reading is right. The
    caveat that remains: with six to ten seeds it matters which seed changes kind at which size.
