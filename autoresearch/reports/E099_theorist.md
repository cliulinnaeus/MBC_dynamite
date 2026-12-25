# E099 (Theorist): the kept level after E095 and E097, a revised mechanism

2026-12-24, started 19:16. Pen and paper on the K19 blocks of E095 and E097, the Hamiltonian as written in
`dynamite_simulation.py`, and arithmetic on the couplings of three seeds and on the E097 table. No E098
file exists at the time of writing (checked 19:18:45: none in `reports/`). Marks: **derived**, **guess**,
**post hoc**.

**Words.** K = share of the probe's narrow excess kept after an infinite detached wait. Z∞ = the same for
the state cut down to its σz configuration populations. C = K − Z∞. *Configuration* = product state of the
P1 in σz. b_i = J₀ᵢ/4, the field of P1 i on the NV; B = Σ b_i σz_i. ω_c = cooling frequency.

## 0. What E096 got wrong

"At W = 10 single-spin σz populations hold the mark" is refuted (Z/K = 0.40 to 0.51). I had named
exchange-coupled pairs for W = 0 only. The data say the pair part is the larger part at both W.

## 1. The Hamiltonian as coded, and what follows from it

**Found in `dynamite_simulation.py`, `build_hamiltonian` (lines 133 to 162), not assumed:**

- NV–P1: `Jzz[0, i] * sigmaz(0) * sigmaz(i) / 4`. **Ising only.** The NV has no flip-flop with any P1.
- P1–P1: `Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4` plus `Jpm[i, j] * (sigmax(i) sigmax(j) + sigmay(i)
  sigmay(j)) / 2`, which is Jpm (σ⁺ᵢσ⁻ⱼ + h.c.).
- Onsite: `omegas[i] * sigmaz(i) / 2`. NV drive: `(Omega / sqrt(2)) * sigmax(0)`.
- From the coupling matrices (`P11.geometry`, seeds 309, 312, 313): **Jpm = −Jzz/4 exactly**, for every
  pair. So the Ising coefficient of a pair and its flip-flop coefficient have the same size, |Jzz|/4 = |Jpm|.

**Derived from this form.**

1. B is diagonal in configurations. The NV can change the bath only on transitions that the flip-flop term
   of H_B opens. For two spins i, j in a fixed configuration of the others, the block {↑↓, ↓↑} has detuning
   Δ (onsite difference plus the difference of the Ising fields of the other spins) and coupling Jpm. Its
   eigenstates are split by √(Δ² + 4 Jpm²) and mixed by an angle φ with sin φ = 2|Jpm|/splitting.
2. The NV's matrix element on that transition is (b_i − b_j) sin φ. **At resonance the splitting is ω_c, so
   sin φ = 2|Jpm_ij|/ω_c: fixed by the pair and the cooling frequency, whatever supplied the detuning.**
   Onsite disorder and the neighbours' Ising field do the same job.
3. A pair can be resonant only if 2|Jpm_ij| ≤ ω_c. Pairs with a larger exchange cannot be burned on their
   own transition.
4. The hole on a resonant pair is a population difference between its two eigenstates. In configuration
   language that is cos φ times a σz part, (σz_i − σz_j)/2, plus sin φ times an exchange part,
   σ⁺ᵢσ⁻ⱼ + h.c. Read by a probe through the same transition, the σz part carries cos²φ of the pair's mark
   and the exchange part sin²φ = 4 Jpm²/ω_c².
5. The burn goes with [(b_i − b_j) · 2 Jpm/ω_c]², so the mark is weighted toward pairs whose exchange is
   close below ω_c and whose two spins sit at different distances from the NV.

**From the couplings (arithmetic, L = 17 scale; ×1.33 at L = 13):** 2|Jpm| of the strongest pairs is 10.1,
8.6, 4.6, 3.5, 3.1 MHz in seed 313; pairs with 2|Jpm| above 1 MHz: 13, 7, 8 of 120 in 309, 312, 313; pairs
between 3 and 5 MHz: 4, 0, 3. So each seed has a handful of pairs with sin φ between 0.25 and 1 at 4 MHz,
and its one or two strongest pairs are above ω_c.

## 2. The revised mechanism

**In one sentence (guess, built on the derived points):** the kept level is mostly the population
difference between the two exchange eigenstates of a few moderately strongly coupled P1 pairs, those with
2|Jpm| a good fraction of ω_c but below it; in configuration language this is a coherence between two
configurations that differ by one up-down exchange, and H_B conserves it because it is a population of
H_B's own pair eigenstates.

- **What the coherences are:** eigenstate populations of exchange-coupled pairs (for three or four spins
  coupled in a row, of that small cluster). Not of the whole bath: a thermal state carries none of the
  narrow excess (E095, my line held), and the bath's flip-flop energy does not move in the wait (E093),
  which is what conserved pair populations require.
- **Why the same pairs at both W (derived, points 2 and 5):** the weight of a pair and its mixing angle at
  resonance contain Jpm, b_i − b_j and ω_c only. Disorder does not enter.
- **What disorder adds (guess):** with onsite detuning up to 10 MHz *any* pair can be brought to 4 MHz,
  also the many weakly coupled ones. Those have small sin φ, so their holes are almost pure σz. Each is
  burned weakly, but they are many. That is Z∞: 0.04 to 0.10 without disorder (only the neighbours' Ising
  field can detune, and Jzz/4 is no larger than Jpm), 0.24 to 0.41 with it.
- **Why some of it is lost (guess):** a pair's detuning depends on the configuration of its neighbours.
  When those flip, the pair's eigenbasis turns, and only the part of its population that is the same in
  every neighbour configuration is conserved by H_B. More spins, more neighbours that can flip: the fall
  with size.
- **Not derived: that the pair part C is the same share at W = 0 and W = 10.** My account gives the same
  pairs with the same angle; it does not give the same *share* of a zero-wait mark that is twice as large at
  W = 10. In my account there is a trade: at W = 10 less of the mark is exchange-type at zero wait (1 − Z is
  0.46 to 0.71 against 0.81 to 0.93 at W = 0) and frozen neighbours protect more of it. Equality to 0.03
  at five sizes is then partly luck. If E098 (a) holds it to 0.03 again with paired errors, that is a fact
  I do not explain.

## 3. Additive form or constant ratio

- **The additive form follows from the mechanism in kind (two holders, pairs and single σz), not in its
  exact equality of C.** The constant ratio does not follow at all.
- **Post hoc arithmetic on the E097 table:** Z∞ falls faster with size than C. C goes as n^(−0.76) (0.64 to
  0.47 from L = 9 to 13), Z∞ at W = 10 as n^(−1.4) (0.41 to 0.24), Z∞ at W = 0 as n^(−2.2).
- **So I expect the additive form to survive and the ratio to creep up toward 1:**

| L | C | Z∞, W = 0 | Z∞, W = 10 | K, W = 0 | K, W = 10 | ratio |
|---|---|---|---|---|---|---|
| 13 (found) | 0.47, 0.49 | 0.04 | 0.24 | 0.51 | 0.73 | 0.70 |
| 17 | 0.38 | 0.02 | 0.16 | 0.40 | 0.54 | 0.75 |
| 21 | 0.32 | 0.01 | 0.12 | 0.33 | 0.44 | 0.76 |

  Found at L = 17: 0.44 ± 0.09 and 0.60 ± 0.05, ratio 0.73. Both forms pass at L = 17; they separate by
  0.05 in the ratio at L = 21, which no run on hand can see. **The two cannot be told apart by size. They
  can be told apart by the cut of E098.**
- **W = 5 at L = 17.** The detuning from disorder adds to that from the Ising field in quadrature, so the
  σz part grows as W² at small W: the step from W = 0 to 5 is a quarter to two fifths of the step from 0 to
  10. With the found end points: **K(W = 5) = 0.48 to 0.50** (found 0.49 ± 0.06; E090's paired steps are
  +0.06 and +0.11, ratio 0.35). This uses the L = 17 end points, so it is a consistency check, not a
  prediction. What it predicts: **Z∞ at W = 5 lies at 0.25 to 0.4 of the way from W = 0 to W = 10 at every
  size, not half way** (exact code, once a W = 5 realization is exported).
- **A consequence I did not expect and state as the fit gives it:** what disorder adds falls *faster* with
  size than the part that is blind to it.

## 4. My lines for E098 (c) and (d), written 19:19 to 19:24 on 2026-12-24, no E098 output in existence

**(c) Configuration populations plus single-pair exchange coherences, infinite wait, share Z2∞.**

- **Z2∞ ≥ 0.8 K at both W, L = 11 to 13** (W = 0: at least 0.49, 0.42, 0.41; W = 10: at least 0.67, 0.64,
  0.58). Put the sharper way: Z2∞ − Z∞ ≥ 0.75 C.
- **Refuted if Z2∞ < 0.65 K at either W at two of the three sizes.** Then the kept level sits in coherences
  of more than one exchange, the pair picture is wrong and "cluster" or "whole bath" is right.
- I agree with the dispatcher's direction and go slightly higher.

**(d) Only the 1, 2, 3 most strongly coupled pairs.** Here my line differs.

- If the pairs are ranked by |Jpm|: **the three strongest pairs give less than half of the pair part,
  (Z2∞ − Z∞) ≤ 0.5 C, pooled over ten seeds, at both W, L = 11 to 13;** one pair at most 0.2 C, two at most
  0.35 C. Ground: point 3. At these sizes the strongest pair of a seed has 2|Jpm| of 8 to 24 MHz, above
  ω_c, and cannot be resonant at 4 MHz; the holders are the pairs ranked about fourth to tenth.
- **Refuted if the three strongest pairs give 0.7 C or more.**
- If the pairs are ranked by something else (coupling to the NV, or their own contribution), this line is
  void and I have none.
- A sharper form the same code can give at no cost: rank by |Jpm| but keep only pairs with
  2|Jpm| ≤ 1.2 ω_c. Then three pairs should give 0.6 C or more.

## 5. One check on the L = 17 data on disk

**There is one, on states already local (E075: cycle-1 states at nine cooling frequencies, 500 per W).**

- *Statistic:* the exchange correlation of each P1 bond after one cycle, c_ij = ⟨σxᵢσxⱼ + σyᵢσyⱼ⟩/2, mean
  over states, at ω_c = 3.0 and 5.0 MHz. It is zero before the cycle. Where pairwise correlations were
  written (the `cool1_pairwise` runs at 4.0 MHz) it is on disk; elsewhere it is one measurement on a saved
  state, no evolution.
- *Predicted (point 3):* bonds with 3 MHz < 2|Jpm_ij| < 5 MHz can be burned at ω_c = 5.0 and not at 3.0.
  Their |c_ij|, weighted by (b_i − b_j)², is **at least twice as large after cooling at 5.0 as at 3.0**, at
  W = 0 most clearly. Bonds with 2|Jpm| below 2.5 MHz change by less than 30 % between the two.
- *At 4.0 MHz alone:* bonds with 2|Jpm| above 5 MHz carry less than a quarter of Σ (b_i − b_j)² |c_ij|.
- *Refutes the mechanism:* the same bonds carry the change at 3.0 and at 5.0, or the strongest bond of
  each seed carries most of it at 4.0.
- The hole-relaxation run itself (spectra and probe curves only) cannot test this. I see no check in it.

## 6. What stands and what falls

- **Falls:** E096 section 1 for W = 10 (single σz hold the mark); its guess for Z at W = 0 (0.1 to 0.35;
  found 0.07); my E095 line on the background (0.1 to 0.3 at W = 0; found 0.54 to 0.73). With that, E091
  section 2 changes: at W = 0 **more than half of the background is the bath's temperature after all**,
  and E060 sentence 8 ("this is not a colder bath") is too strong at W = 0 at L ≤ 13. At W = 10 it holds
  (0.10 to 0.23).
- **Stands:** the thermal state carries none of the narrow excess; the time belongs to the read-out (test B
  in line, not shown); the size law of E096 as a fit (now better read as two laws, section 3).
- **Open, and mine to explain:** why C is the same share at both W; why the probe's loss takes 5 μs.

## Limits

- Section 1 treats one pair in a frozen neighbourhood. The same seed's pairs share spins, and the fall
  with size is exactly where that fails.
- The exponents in section 3 come from five sizes that share seeds, with errors of 5 to 20 % per point.
- The narrow excess is a ratio of rates and does not add exactly over parts of the state; E098 (b) tests
  that, and every share in this note leans on it.
