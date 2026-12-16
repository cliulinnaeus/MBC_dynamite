# E020 (Theorist): why the −X part of the echo grows with the number of resets

Written 2026-12-16, after reading `E017_density_matrix.md` and its W = 10 figure. I know the E017 numbers at
m = 1 and m = 100 for seeds 309 to 313, the m = 1 numbers for 314 to 323, and the 15-seed means. I do **not**
know any branch number at m = 10 or m = 1000, nor the m = 100 branch numbers of seeds 314 to 323.

Tools: pen and paper; `E020_theorist_bath.py` (diagonalizes the 64 × 64 P1-only Hamiltonian, evolves nothing,
NV absent: an illustration, not a result); a few formula lines over the 64 configurations
(`E020_theorist_split.json`).

## Short answer

- **Proposal: a comb stored in conserved populations of the bath.** Each reset leaves a little more population
  in bath states whose NV precession closes at t = T. Between resets nothing at L = 7 erases it (K4: no
  refill). The last reset hands the stored comb to the −X branch almost untouched, because −X is the likely
  outcome and filters little. The +X branch is dominated by its own filter and does not see it.
- **Restart test:** with the coherences removed in the eigenbasis of the bath Hamiltonian, the −X part keeps at
  least 70 % of its m = 100 value. If it drops back to the m = 1 value, I am wrong and the growth is carried
  by coherences.
- **Weak point, stated now:** the size of the stored comb is taken from the recorded echo, again. What I derive
  is how a given comb splits between the branches, a bound that one reset cannot exceed, and what the two
  restart tests must show.

## 1. Mechanism

s² = sin²θ per configuration, c = cos(ω_b·T), averages ⟨·⟩ over configurations, g the survival factor.

**Static model (E014).** The last reset writes +½s²·c into the −X branch and −½s²·c into the +X branch. They
cancel in the sum, and the non-selective bath populations never change.

**What is added.** In the real system the joint eigenstates do not factor: the tilt depends on the bath state,
and the bath eigenstate depends on the NV's dressed state. A non-selective reset then moves a small amount of
population between conserved states, and the amount depends on the phase ω_b·T. The reset changes ⟨σz⟩ of the
NV by sinθ·cosθ·(1 − c): zero where the precession closes at T (c = 1), largest where it is half-way (c = −1).
States that are kicked lose population to states that are not. Populations of exact eigenstates do not move
between resets, so the increments add until loss balances gain.

**Derived: how a stored comb splits.** Let the populations before the last reset be p·(1 + ε·c) with ε ≥ 0 any
function of the configuration. Then, to first order in ε,

- P₊ = ½⟨s²·(1 − ε/2)⟩
- +X part = +(ω/2)·g·¼⟨s⁴·(1 − ε)⟩
- −X part = −(ω/2)·g·[¼⟨s⁴⟩ + ½⟨ε·s²·(1 − ½s²)⟩]
- sum S = −(ω/2)·g·½⟨ε·s²⟩

So for every kHz that |S| grows, **the −X part grows by 1 + c and the +X part shrinks by c**, with
c = ⟨ε·s⁴⟩/(2⟨ε·s²⟩) between 0 and ½. For a uniform comb c is 0.03 to 0.08 in the weak-tilt seeds (309, 310,
314 to 316), 0.17 to 0.25 in 312, 317 to 319, 321, and 0.33 to 0.44 in 313, 311, 320. That is why the growth sits
in the −X part.

**Derived, with numbers that exist: one reset cannot write this much.** The largest comb a single reset can
put into one branch is B = (ω/2)·¼⟨s⁴⟩ (g = 1, uniform populations). The recorded echo at m = 100 alone exceeds
B in 7 of the 13 seeds with A ≥ 50 kHz, and equals it in one more: 314 (4.4 against 0.8), 315 (14.9 against 6.2), 316 (14.6 against
6.2), 312 (55 against 38), 318 (69 against 52), 309 (5.2 against 4.6), 321 (85 against 81), 310 (equal). The
−X part of 309, 310 and 312 is 1.8 to 1.9 times B. Better survival of the last comb cannot give that; a comb
from earlier resets can.

**Second change, with no T in it: the bath gets cold.** P₊ falls by 14 to 44 %. The comb gives at most
ε/2, a few per cent to 15 %. The rest is cooling:

- At m = 1, P₊ is above the static value ½⟨s²⟩ in 14 of 15 seeds (0.059 against 0.038 in 309): the hot bath
  excites the NV during the period. These +X outcomes carry no comb. They raise P₊ and dilute ΔE₊.
- A cold bath stops doing that, and pulls the NV toward its dressed ground state, whose floor is
  ⟨sin²(θ/2)⟩. The five known m = 100 values lie between floor and static: 0.035 (0.019 to 0.038), 0.051 (0.026
  to 0.049), 0.360 (0.283 to 0.402), 0.095 (0.061 to 0.110), 0.215 (0.204 to 0.319).
- So P₊ falls, the +X part hardly moves, and ΔE₊ = part/P₊ rises. E017 shows this in 4 of 5 seeds.

### Predictions for the m dependence

| quantity | sign | size |
|---|---|---|
| P₊ | falls with m in every seed | at m ≥ 100 between ⟨sin²(θ/2)⟩ and 1.05 × ½⟨s²⟩ |
| +X part | flat or slightly down | between its m = 1 value × 1.1 and that value minus ½·Δ\|S\| |
| ΔE₊ | up | 0.85 to 1.6 times its m = 1 value, above 1 in the mean |
| −X part | more negative | m = 1 value minus (1 to 1.5)·Δ\|S\| |
| ΔE₋ | more negative | follows from the line above and P₋ |

Δ|S| = growth of the recorded echo from m = 1 to that m.

**m = 100, seeds 314 to 321, W = 10 (not shown to me).** P₊: 314: 0.007 to 0.015; 315: 0.020 to 0.041;
316: 0.023 to 0.046; 317: 0.066 to 0.123; 318: 0.080 to 0.151; 319: 0.067 to 0.126; 320: 0.335 to 0.466;
321: 0.096 to 0.170. +X part with the uniform-comb c, kHz: 0.5, 2.9, 4.1, 33, 22, 27, 176, 21 (m = 1 values:
0.6, 3.8, 4.8, 38, 33, 33, 234, 31). **Wrong if** P₊ is outside its range in more than 2 of 8, or the +X part
grows by more than 10 % in more than 2 of 8.

**m = 1000.** Equal to m = 100 within 15 % for P₊, +X part and −X part: the pumping has saturated.

**m = 10.** I cannot derive the number of resets it takes. Rough estimate from the energy a reset removes
against what six spins can give: 5 to 20 resets. So at m = 10 the −X part and P₊ have each made 30 to 90 % of
their change from m = 1 to m = 100, **and the two fractions agree within 0.3**, because the same resets pump
both. Wrong if the mean fractions differ by more than 0.4, or if either is below 0.2.

## 2. The restart test

**Which state and which basis.** Take the branch states ρ± = ⟨±X|ρ|±X⟩ of the m = 100 pre-reset state (64 × 64,
bath only), remove their off-diagonal elements in a bath basis, restart from |−X⟩⟨−X| ⊗ diag(ρ±), read the echo
at t = T. This is the same as removing the bath coherences of the joint state and keeping the NV block. If
the NV's own coherences were removed as well, the outcome would no longer know the bath state; that is a third
test and not the one I answer here.

**Test E, eigenbasis of the P1-only Hamiltonian (disorder included). This is the one I ask for.** In my
picture the stored comb is in these populations, up to the difference between this basis and the one the NV
dresses.

| quantity after removing coherences | prediction | wrong if |
|---|---|---|
| −X part, mean over seeds | ≥ 70 % of the full m = 100 value, both W | within 25 % of the m = 1 value (−52 at W = 10, −40 at W = 0) |
| grown part of the −X part (m = 100 minus m = 1) | ≥ 60 % kept | < 30 % kept |
| +X part | 70 to 110 % of full | sign change |
| signs | −X negative in ≥ 13 of 15, +X positive in ≥ 12 of 15 | fewer |
| recorded sum S | ≥ 50 % kept (it is a difference, so noisier) | below the m = 1 value |

**Test Z, z-configurations of the P1.** A different test. The filter of the last reset is nearly diagonal in z
and passes. The stored comb is not: bath eigenstates spread over several z-configurations (mean inverse
participation 0.5 to 0.9 at W = 10, 0.3 to 0.5 at W = 0). From the P1-only Hamiltonian, the share of a conserved
comb that survives a z-dephasing is h = 0.86 at W = 10 and 0.76 at W = 0 (medians; range 0.66 to 0.93). So:

- Test Z keeps a little less than test E: the grown part × 0.75 to 0.95 at W = 10, × 0.65 to 0.9 at W = 0.
- The two tests differ by less than 0.2 of the full value. A large gap between them would be news to me.

## 3. Alternatives, and what separates them

| reading | test E (remove coherences) | cross-period test |
|---|---|---|
| **mine:** comb stored in populations | growth kept | growth lost |
| **A:** growth carried by coherences locked to T | growth lost, −X part back at its m = 1 value | growth lost |
| **B:** cold bath only, no stored comb; the populations at m = 100 differ from m = 1 in a way that has no T in it | growth kept | **growth kept** |

**Cross-period test** (separates mine from B; new chains in the arm's script, cheap): resets 1 to m − 1 with
period T′ = T ± 40 μs, the last period with length T, branches read at t = T. A comb stored at T′ does not match
T. Mine: the −X part falls back to within 30 % of its m = 1 value and S to the m = 1 level. B: unchanged from
the normal m = 100 run. 40 μs because the weak-tilt seeds have packets up to 20 μs wide (E018).

A third check with no dephasing: stop after m = 100, wait ten periods without a reset, apply one reset, read at
T after it. Mine: the excess of the −X part is still there (the comb sits in populations, which do not refill at
L = 7). A: gone.

## The dispatcher's observation: the +X branch sits higher over the whole window

**Yes, the picture gives it, with no T and no free number.** Outcome +X selects strong-tilt configurations
(weight s²), whose NV plateau is higher. Offset of the +X plateau above the −X plateau, static:
(ω/2)·[⟨s⁴⟩/⟨s²⟩ − (⟨s²⟩ − ½⟨s⁴⟩)/(1 − ½⟨s²⟩)].

| seed | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 | 319 | 320 | 321 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| offset (MHz) | 0.10 | 0.10 | 0.03 | 0.29 | 0.09 | 0.07 | 0.17 | 0.12 | 0.33 | 0.15 | 0.35 | 0.01 | 0.42 |

- Largest in 321, 319, 317, 312; near zero in 311 and 320. The dispatcher names 312, 317, 321, which are three of
  my top four. I expect the measured offset at 0.4 to 1 times these (the bath moves, as for g).
- **Prediction not yet looked at:** 319 shows it too (0.15 to 0.35 MHz); 320 and 311 do not (below 0.05).
- Misses, from the W = 10 figure: 313 shows 0.2 to 0.3 against 0.09, and 309 shows none against 0.10.

## Derived, fitted, failed

| | status |
|---|---|
| split of a given comb between branches; c between 0 and ½ | derived (static filter at the last reset) |
| bound B for one reset, exceeded at m = 100 | derived, compared with numbers that exist |
| offset of the +X branch | derived, static |
| P₊ between floor and static at large m | bounds derived; that the cold bath gets there is read from five seeds |
| size of the stored comb, ε | **not derived**: taken from the recorded echo |
| direction of the pumping (toward c = +1) | argued in words from the kick; not calculated |
| number of resets to saturate | rough estimate only |
| g from the P1-only Hamiltonian | **failed as a per-seed prediction**: it gives 0.70 against 0.50 measured (median, W = 10), above the measured value in 14 of 15 seeds, rank correlation 0.24. Usable as an upper bound only |

**Where the split already fails (E017 numbers, after the fact).** With a uniform comb the +X part of 311 should
have fallen by about 40 kHz from m = 1 to 100; it fell by 3. In 313 it fell by 46, as much as |S| grew, and
the −X part did not grow at all. Pooled over 15 seeds the formula gives a fall of about 10 kHz at W = 10
(measured 6) and 10 to 12 kHz at W = 0 (measured: a rise of 2). So the split is right in direction and roughly in the
mean at W = 10, and not per seed for the strong-tilt seeds. There the cold-bath change and the comb are of the
same size and I cannot separate them without the restart tests.

## Limits

- All numbers are for L = 7. "Conserved populations" is a finite-size statement: at L = 17 the bath refills
  and the stored comb would have a lifetime.
- The picture formed after seeing E017's m = 100 table for five seeds. Only the items marked as not yet looked
  at are blind.
- The eigenbasis for test E is that of the P1-only Hamiltonian. The exact conserved basis also contains the
  NV; the 0.70 against 0.50 above may be that difference. If test E keeps 50 to 70 %, it is undecided, not a
  failure.
