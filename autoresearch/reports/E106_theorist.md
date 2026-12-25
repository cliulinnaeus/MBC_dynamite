# E106 (Theorist): the bump at window end = cycle length

2026-12-24. Clock at the start of the task: 20:13:48 (`date`). Read: the task message (E101, E103 in the
dispatcher's summary) and `findings.md`, section "Density matrix: the echo, with the exact reset" (D1 to
D5). Nothing computed; the arithmetic is on numbers quoted in the message. Marks: **derived**, **guess**,
**post hoc**.

**Blindness of section 4.** Clock at 20:16:30 (`date`), before this file was written: **0 files** matching
`E104` or `E105` in `reports/`. The file stamp of this note is the record.

**Words.** T = length of the cooling cycle. t_end = end of the probe's tail window. *Matched* = t_end = T.
K = share of the probe's narrow excess kept after a detached wait. x₋(t), x₊(t) = the probe curves after a
reset to −X and to +X. b_s = field of the P1 configuration s on the NV; ω_b(s) = √(ω² + 4 b_s²).

## 1. Is the bump the echo of D1 to D5

**Yes, for x₋, by construction (derived).** The −X probe at the cooling frequency is: the cycle, the NV
traced out and set to −X, the same Hamiltonian again. That is D1's protocol with one exact reset. D1: a dip
in the NV energy a few μs wide at t = T, at both sizes, none without a reset, moving with T; D2: it does
not need disorder. A dip in the NV energy after a reset to −X is a raised x₋(T). The tail rate
κ₋ = −ln[x₋(t_end)/x₋(4)]/(t_end − 4) is then lowered when t_end = T and only then, and κ₊/κ₋ is raised.
"A weaker second bump at 2T" has its counterpart in the section's last line (an echo at 2T).

**What a probe of length T refocuses (argued; exact to second order in the coupling, a picture beyond).**

- During the cycle every bath transition, with detuning x from the NV's splitting, receives an amplitude
  proportional to (e^{ixT} − 1)/x. So the state the cycle leaves carries the factor e^{ixT} on each
  transition, in the populations (as 1 − cos xT) and in the coherences.
- A second evolution of length t under the same Hamiltonian multiplies by (e^{−ixt} − 1)/x. The cross
  term is e^{ix(T − t)}. Summed over the many transitions with different x it cancels unless t = T, where
  every term has phase zero whatever its detuning. The width of the peak in t is the inverse of the range
  of x that contributes: megahertz, so a fraction of a μs to a few μs. That is D1's "few μs" and D2's
  "one sample".
- So the probe of length T refocuses **the phase that the cycle's own duration wrote on each transition**:
  the fringes of the burned line shape, period 2π/T in detuning.
- **It needs the same drive frequency.** With the probe detuned by δ the NV's splitting changes by
  δ·ω/ω_b(s), which depends on the configuration. The phases then differ from configuration to
  configuration by δT · 2b_s²/ω², and the refocusing is lost once that is of order 1: δ of order
  ω²/(2 b² T), about 0.05 to 0.1 for these couplings. **So the echo is narrow in probe frequency and adds
  to the narrow excess, not to the background.** This is also the order of the probe peak's own width
  (about ±0.04): part of "the sharp probe resonance" may be this selectivity (guess).
- **It is not symmetric in the probe's sign (argued).** For the +X probe the NV starts in the other state
  and the phases of cycle and probe do not cancel term by term. I expect the bump to come from κ₋ (a
  raised x₋(T)), with x₊(T) moving little.
- **One difference from D1:** there the NV is reset and nothing waits. Here a detached wait sits between.
  The fringes in the *populations* are untouched by the wait (derived: populations of H_B are conserved),
  so the echo stays at t = T and does not move to T + t_w. E103 finds it at 200 μs after a 100 μs wait.

**A check on data already made (not run by me):** in E101 and E103, split the bump into κ₋ and κ₊. My line:
at least two thirds of the change of ln(κ₊/κ₋) at t_end = T comes from κ₋. Refuted if κ₊ carries half or
more.

## 2. Why the share kept is larger on the bump

- **Arithmetic (post hoc, L = 13, numbers of the message).** Write the excess at the match as base plus
  echo, with the echo r = 0.5 to 1.3 times the base at zero wait (the excess is 1.5 to 2.3 times larger).
  Then the echo part alone keeps

  | | base keeps (off match) | match keeps | **echo part keeps** |
  |---|---|---|---|
  | W = 0 | 0.42 | 0.51 | 0.58 to 0.69 |
  | W = 10 | 0.62 | 0.73 | 0.81 to 0.95 |

- **What it says (derived from E091 section 0, to the extent shares add, which E098 showed is not exact).**
  What a number keeps after the wait is what bath populations carry of it. So **the echo is read mostly
  from populations of H_B's eigenstates: six to seven tenths at W = 0, eight to nine tenths at W = 10**,
  more than the base (four and six tenths).
- **This is the opposite of what the word "echo" suggests.** It is not coherence that a wait would destroy.
  It is the fringe pattern of the hole: which transitions were emptied and which were not, as a function
  of their detuning, with period 2π/T. That pattern is population, the wait cannot touch it, and only a
  probe of the same length reads it.
- **Not derived: why the fringes are more nearly population than the base is.** To second order both come
  from the same term and should keep the same share.

## 3. Which share is the meaningful one

**My answer: the off-match share, and the echo's share reported next to it as a second number.**

- *For the off-match share.*
  1. It does not depend on the window (25 to 800 μs) or on the cycle length (50 to 400 μs). A number that
     describes the state should not depend on when the read-out stops.
  2. The matched share mixes two things with different survival (section 2). Its value moves with their
     proportion, which moved with size: that produced the "fall with size" of E094.
  3. An experiment that fits the whole decay curve does not single out t = T.
- *For the matched share.*
  1. The echo is also a mark of the cycle, and the most specific one: it knows the frequency and the
     duration. If the question is "does the bath still know it was cooled at ω_c for a time T", the matched
     read-out is the sensitive detector, and its answer is "yes, to six to nine tenths".
  2. Every number of the L = 17 record so far is matched (below). For continuity with K9, K13, K19 the
     matched value has to be quoted too.
- **So: two numbers.** "The hole keeps 0.4 (W = 0) and 0.6 (W = 10); the echo of the cycle keeps 0.6 to 0.7
  and 0.8 to 0.95."

**A consequence the dispatcher should check, beyond K19.** The fit-free tail ratio is defined with
x(200 μs) as its end point (E041), and every L = 17 cycle is 200 μs long. So **the probe peak of K9, K13
and N3, and E060 sentences 1 and 3, are matched-window numbers**: their heights contain the echo, by the
factor 1.5 to 2.3 if L = 17 behaves as L = 13. E103 has the zero-wait curves; the peak height with the
window ended at 150 μs is the off-match value.

## 4. My lines for E105 (clock 20:16:30, 0 files matching E104 or E105)

Off the match (windows to 100 and 400 μs, cycle 200 μs), exact, L = 9 to 13.

| quantity | my line | refuted if |
|---|---|---|
| K at L = 9 and 10 against L = 13 | a mild fall remains: K(L = 9) above K(L = 13) by 0.02 to 0.17 (W = 0) and 0.03 to 0.23 (W = 10); so 0.45 to 0.60 and 0.65 to 0.85 | K(L = 9) below K(L = 13) by more than 0.05 at both W; or the fall from L = 9 to 13 is as steep as matched (above 0.20 at W = 0, above 0.28 at W = 10) |
| thermal share | at most 0.05 in absolute value, both W, every size, both windows | above 0.10 at more than two errors |
| Z∞/K (σz populations) | **higher than at the match**: 0.12 to 0.28 at W = 0 (matched 0.08 to 0.14), 0.35 to 0.70 at W = 10 (matched 0.32 to 0.44) | lower than the matched value by more than 0.03 at both W at L = 11 to 13 |
| Z2∞/K (plus one-pair coherences) | **W = 0: at least 0.55 at L = 11 to 13** (matched 0.42, 0.45, 0.35); W = 10: 0.80 to 1.0 | W = 0: below 0.50 at two of the three sizes |
| K − Z∞ across W | not equal by necessity: W = 10 minus W = 0 between −0.15 and +0.05 | W = 10 above W = 0 by more than 0.08 |

- **Ground for the two bold lines (guess).** At W = 0 the matched waited excess at L = 13 is 0.51 in units
  of the matched zero-wait excess, of which the σz part is 0.04 and the one-pair part 0.18. Off the match
  the waited excess is 0.18 to 0.29 in the same units. If the echo sits in the coherences of two or more
  exchanges, the σz and one-pair parts are unchanged and become a larger share of a smaller total: 0.15 to
  0.24 and 0.6 to 1. **That is: the "coherences of four or more spins" of E098 at W = 0 are the echo.**
- At W = 10 the same arithmetic would put the one-pair part above the total, so there the echo must sit
  inside the σz and one-pair parts. My W = 10 lines are correspondingly loose.
- Where I differ from the dispatcher: Z2∞/K at W = 0 (I say at least 0.55, the dispatcher below 0.65; the
  two overlap between 0.55 and 0.65), and K − Z∞ (I do not expect equality to survive).

## 5. E096, E099, E102: what goes and what stays

**Withdrawn.**
- **E096 section 2, the size law** K ∝ n^(−0.8 to −0.9), its values at L = 17, 19, 21, and "infinite size:
  zero at two to one at W = 10". All fitted on the bump. Off the match W = 0 shows no fall from L = 12 to
  17 (0.41, 0.43, 0.39 to 0.43) and W = 10 a mild one (0.65, 0.62, 0.54).
- **E096 section 3 and E099 section 3:** everything about the constant ratio 0.7, K = c_W f(n), the
  exponents of the "parts", and the W = 5 numbers. Made on the bump.
- **E102 section 2, the numbers of the caution** (K∞ at L = 17 of 0.35 to 0.40 and 0.50 to 0.56): the
  2 to 4 % drift they extrapolate was measured at the matched window.
- **E102 section 3, my cycle-length line** (a fall of 0.08 to 0.25): found 0.05 and 0.01. K15's trend for
  the spectral mark does not carry to the probe.
- **E096 "the loss takes 5 μs at both W, the time belongs to the read-out":** the half-time was matched,
  and the 90 % time is W dependent off my line (17 to 21 μs at W = 0, 40 to 50 μs at W = 10). Unproven
  either way; I no longer state it.

**Kept.**
- **E102: local over single eigenstates, now with better ground.** Off the match K is the same for windows
  from 25 to 800 μs at L = 11 to 13, where the Heisenberg time (2π convention) is 70 to 300 μs. Windows
  shorter and longer than the Heisenberg time give the same share. My refutation clause for this was not
  met.
- **E102, Heisenberg times** (the dispatcher's 47 and 25 μs are mine without the 2π).
- **E102, the derived half of the caution:** at L = 17 a 100 μs wait leaves coherence among 10 to 30
  neighbouring levels intact.
- **E096 section 3's candidate, moved.** "A mark tied to the field of all n spins through ω_b(s), blind to
  W, larger share at small size" is a description of the echo: its phase is ω_b(s) T. It was offered for
  the size factor of K; it belongs to the bump.
- **E091 section 0** (what is kept is what populations carry), the thermal state carrying none of the
  narrow excess, the code reading of E099.

**Changed question.** "Does the kept level survive in a large bath" was asked of a level that fell with
size. Off the match it does not fall at W = 0 between L = 12 and 17. That is not evidence that it survives;
it removes the evidence that it does not.

## Limits

- Section 1 is second-order reasoning plus the tilt picture; the burn is known not to be second order
  (E063). The identification with D1 rests on the protocol being the same, which is exact for x₋.
- Section 2 splits a ratio of rates into two additive parts. E098 showed such shares do not add exactly.
- Section 4's bold lines rest on that same additivity. If they fail, the first thing to doubt is the
  arithmetic, before the physics.
