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
