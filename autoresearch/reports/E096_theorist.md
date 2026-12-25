# E096 (Theorist): what sets the level the probe keeps with the NV detached, and why it falls with size

2026-12-24, started 18:40. Pen and paper on the K19 blocks of E090, E092, E093, E094 in `findings.md`; one
numpy fit to the ten numbers of the E094 table. No report or output of E095 opened. Every statement is
marked **derived**, **guess** or **post hoc**. Almost all of this note is after the fact; the lines that can
fail are in section 4.

**Words.** *Kept share* K = the probe's narrow excess after an infinite (or 100 μs) detached wait over its
zero-wait value. n = number of P1 = L − 1. H_B = Hamiltonian of the P1 alone. *Configuration* = a product
state of the P1 in σz. By E091 section 0 (derived, and E092 confirms 100 μs = infinite time): K is the
share of the probe's peak carried by the part of the bath state that is diagonal in the eigenbasis of H_B.

## 1. The mechanism I propose

**In one sentence (guess):** the cycle moves population on local two-level transitions of the bath whose
splitting is the cooling frequency, it writes this in the basis the bath has while the NV is attached, and
what the probe finds after the wait is the part of those local populations that the bath's own Hamiltonian
conserves.

- **Which degrees of freedom hold it (guess).**
  - *W = 10:* populations of single spins in σz. A transition at 4 MHz is a flip-flop of two spins whose
    onsite energies differ by 4 MHz and whose coupling is far smaller. Burning it leaves one spin more down
    and the other more up. Single σz are nearly conserved by H_B at W = 10, each up to its resonances with
    the other spins.
  - *W = 0:* there is no onsite energy. A 4 MHz transition is then either a flip-flop of two spins in
    different Ising fields of frozen neighbours (again σz populations, less well conserved), or the internal
    transition of a strongly coupled pair or cluster. Internal populations of a tight pair are conserved as
    long as nothing else is resonant with its splitting. I cannot say which of the two dominates; the test
    in section 4 decides.
  - *Not collective, not energy:* the bath energy terms do not move in the wait (E093), and a state that
    only has the right energy carries no narrow peak at ω_c (derived: a thermal state does not know ω_c).
- **Why the level depends on W (guess).** K is the overlap of those local populations with what H_B
  conserves. Disorder detunes each spin from its neighbours, so a σz population loses less of itself to
  resonances at W = 10.
- **In line with it, on file (post hoc):** at W = 10 the probe share is the same from seed to seed (0.67 to
  0.88, E093), as it should be when it is set by typical detunings against typical couplings. At W = 0 and
  5 it runs from 0.06 to 0.79, as it should when a few resonant neighbours or one tight pair decide.
- **Why the loss takes 5 to 7 μs at both W (post hoc).** Coherence between two bath levels split by Δ
  turns at Δ. A read-out loses its coherent part at the inverse of the frequency window it is sensitive to.
  The probe's peak has a half width of about 0.03 to 0.04 MHz, set by the NV–P1 coupling and not by W:
  1/(2π · 0.03 MHz) = 5 μs. The spectral mark is a difference against windows 1 MHz away: 0.16 μs, "gone
  within 1 μs" in E092. So the time belongs to the read-out, the level to the bath. That is why one depends
  on W and the other does not.

## 2. Why K falls with size, and infinite size

- **Not the coupling scale (derived from numbers on file).** In the size series every coupling is 16/n
  times its L = 17 value, so a smaller system is the same as the L = 17 couplings at a lower cooling
  frequency and a longer burn. K19: K does not rise toward lower ω_c (0.40, 0.44, 0.48 at 3, 4, 5 MHz at
  W = 0; flat at W = 10). K15: a longer burn gives a smaller population share. Both go the wrong way to
  explain a *larger* K at small n. So the fall is an effect of the number of spins.
- **Why the number of spins (guess).** Each added P1 is one more partner that can be resonant with the
  local transition holding the mark, and one more spin whose configuration shifts it. The more partners,
  the smaller the part of a local population that H_B conserves.
- **Form (a fit, not derived).** K = c_W (n/12)^(−γ):

| W | c_W | γ | L = 17 | L = 19 | L = 21 | found at L = 17 |
|---|---|---|---|---|---|---|
| 0 | 0.50 | 0.90 ± 0.32 | 0.38 | 0.35 | 0.31 | 0.44 ± 0.09 |
| 10 | 0.73 | 0.82 ± 0.19 | 0.58 | 0.52 | 0.48 | 0.60 ± 0.05 |

  A pure 1/n law (K·n = 5.9 at W = 0, 8.5 at W = 10; K·n is 5.6 to 6.1 and 8.3 to 8.8 over L = 9 to 13)
  gives 0.37, 0.33, 0.29 and 0.53, 0.47, 0.43. The mechanism does not give the exponent. I have no
  derivation of 1/n and do not claim one.
- **Infinite size.**
  - *W = 0: zero (derived if the bath thermalizes, which is a guess).* A thermalizing bath conserves its
    energy and the P1's S_z and nothing else local, and neither carries a narrow peak at ω_c. At these
    sizes the bath is far from that limit: tight pairs and clusters act as conserved quantities.
  - *W = 10: I expect zero, two to one (guess).* Dipolar coupling in three dimensions gives every spin
    resonant partners at every distance, their number growing with the logarithm of the volume, so no
    σz population is conserved for ever. A floor up to 0.3 fits the data as well (the dispatcher's
    0.08 ± 0.17). Nothing on file can tell.
  - Either way the approach is slow: from L = 17 to L = 21 the form gives a fall of 0.07 to 0.10, about
    one error bar of the L = 17 point. **A larger cluster size will not decide it.**

## 3. The ratio W = 0 over W = 10, constant near 0.7

- **My mechanism does not give it (said plainly).** If σz populations at W = 10 are better protected, K
  should also fall more slowly with size at W = 10, and the ratio should fall with n. It does not: 0.70,
  0.67, 0.73, 0.67, 0.70, 0.73.
- **How strong the fact is.** Each ratio has an error near 0.1, but the two W share seeds and the scatter
  of the six values is 0.03. A drift of 0.1 over the range would show. I take the constancy as real over
  L = 9 to 17 and not as proof beyond.
- **What it says (post hoc).** K factorizes: K = c_W · f(n). Like the time, f(n) does not know W. So the
  size-dependent loss is not resonance counting in the bath, which would know W. It sits on the side that
  is the same at both W: the couplings to the NV and the positions. One candidate: the transition is burned
  only in those configurations of all the other spins that put the right field on the NV, so the mark is a
  correlation between a local population and the field of n spins, and that correlation is spread over
  more spins as n grows, whatever W is.
- **So section 2 stands as a description, and its ground "more resonant partners" is half withdrawn the
  moment it is written.** The fit and the numbers at L = 17 to 21 do not depend on the ground.

## 4. Tests

**Test A, the one I put forward (exact code, the E094 run with one line changed).** In place of the wait,
remove from the bath state after the cycle everything that is not diagonal in the configuration basis (set
the off-diagonal elements in σz to zero), then probe. Statistic: Z = narrow excess of that probe over the
zero-wait excess, ten seeds pooled, L = 9 to 13, next to K of E094.

| | predicted Z | refuted if |
|---|---|---|
| W = 10, each L | between K and K + 0.15 (L = 13: 0.73 to 0.88) | Z < 2K/3 (L = 13: below 0.49): single-spin populations do not hold the mark |
| W = 0, each L | below K; my guess 0.1 to 0.35 at L = 13 (K = 0.51) | Z ≥ K at L = 11 to 13: then σz populations hold the W = 0 mark too, and tight pairs are not needed |
| ratio Z(W = 0)/Z(W = 10) | below 0.5 | — |

- If Z ≈ K at both W, the whole kept level is "configuration populations" and the constant 0.7 is then a
  statement about how well configurations are conserved, at W = 0 by the Ising fields of the neighbours.
- Cost: the same as E094 without the infinite-time average.

**Test B, for the time (exact code, E092 at smaller sizes).** Half-time of the probe's fall at L = 9 and 11,
sampled every 1 μs to 30 μs. If the time is the inverse width of the probe's peak and that width goes with
the couplings (16/n): **3.5 μs at L = 9, 4.3 μs at L = 11** (5.2 at L = 13 found 4.8 to 5.6; 6.9 μs
expected at L = 17). Refuted if the half-time at L = 9 is within 15 % of that at L = 13, or longer.

**E095, my line, written 18:44 on 2026-12-24 before opening any E095 file.** The thermal state of the bath
with the energy and S_z sector weights of the cycle's state carries **at most 0.05 of the zero-wait narrow
excess in absolute value, at both W and every size**, and 0.1 to 0.3 of the background excess (ln) at
W = 0. Wrong if the narrow share is above 0.15 anywhere with more than two errors. I agree with the
dispatcher's sign and go lower.

**Existing L = 17 data.** I find no number in it that tests section 1; it has no time course and no
state. It did test the time's W independence (through E092 only at L = 13).

## 5. What these results withdraw of mine

- **E091 section 4, the slow tail.** The 1/t law, the in-window share of 0.12 to 0.25, "at 30 μs still 0.08
  to 0.17 above the 100 μs value" and "200 → 400 μs falls by half of 100 → 200". At L = 13 there is no slow
  tail (0.015 to 0.024). The fall of 2 to 4 % from 100 to 200 μs at L = 17 is then unexplained.
- **E091 section 6:** "half of the fall by 3 μs" and its ground (shifts of 0.1 to 0.3 MHz set the time).
  The loss is smooth with a half-time of 5 to 7 μs. Held: no W dependence of the time. The short-wait
  cluster run is no longer needed for the question I named; the exact code answered it at L = 13.
- **E091 section 1, the bet on conversion** of flip-flop energy into onsite or Ising energy: failed at
  W = 10 (E093). What the tilt of the spectrum loses is still not known. The derived part (the tilt is not
  the bath energy) stands.
- **E091 section 3, second candidate** (far control windows): refuted (E093). The first candidate's line
  held (310 and 317 at 0.73 and 0.70), which supports only that the probe share is uniform at W = 10.
- **E089 section 2:** "the share is the same at W = 5 and 10 within 0.25" was written for the spectrum and
  held there; I carried it to the probe in T2, where the share depends on W (0.44, 0.49, 0.60). And "the
  coherence is gone before 20 μs" is right for the spectral mark only; the probe is flat from about 40 μs.
- **E089 "this run measures a share, not a lifetime" and E091 section 0** (what is kept is what the
  populations carry) **stand**, and E091 section 5 ("not localization; one size") stands with E094 added:
  the level falls with size at both W.

## Limits

- Sections 1 and 3 disagree with each other on the size dependence and I have left both in: the mechanism
  for *what holds the level* (section 1) is testable by A; the *size law* has no mechanism of mine behind
  it, only a fit.
- The fit treats five sizes that share their seeds as independent.
- My record on this run: of the lines I filed before data (E089, E091), about a third failed.
