# E064 (Theorist): what the exact chain at L = 12 (K16) does to the chain of ten cycles at L = 17

2026-12-18. Pen and paper on the printed table of E061, plus one integral (`E064_theorist_law.py`, no data
read). Everything here was worked out after seeing K16: **post hoc**. Written to be read without E060.

**Words.** A *cycle* is T of evolution with the NV driven at 4.0 MHz, then the NV is put back in −X. dE(m)
is the energy the P1 bath gives up in cycle m; r_m = dE(m)/dE(1). p₊ is the probability of finding the NV
at +X at the end of a cycle. A *line* is one transition of the bath that the NV can drive. Run (a) is my
first choice of E060 for the cluster: ten cycles at L = 17 with independent reset draws.

## Short answers

1. **I do not keep the energy lines of E060.** The W = 0 line ("above a third") sits exactly on the value
   that independent lines give for any bath, 0.27 to 0.36. New lines below, with one decision value, 0.5.
   Whether ten cycles can decide anything at L = 17 can be found out **before the run and for free**: the
   ratio of cycle 2 to cycle 1 in the existing L = 17 chains, which are valid up to cycle 2.
2. **The NV's lost polarisation in the stopped seeds comes out of the NV–P1 term, and the reset puts it
   back.** Derived. The stopped state, as a hypothesis: the bath has no transition left at the NV's own
   splitting. The arm's guess, a state trapped by the spin-flip symmetry, cannot hold at L = 12: derived.
   One test: go on from the stopped state at another drive frequency.
3. **The cycle length does not matter because the lines that carry the energy are saturated within
   20 μs.** Then the transfer per cycle depends on coupling and detuning only. Derived for two levels; that
   the lines are that strong is read off the data.
4. **Headline: sentence 10 changes.** Nothing else.

## 1. A law with no parameter that the L = 12 chain follows

**Derivation.** Take one line of the bath, coupled to the NV with strength g and detuned by δ from the NV's
splitting. Once g·T is above 1 the exchange has gone round several times, and averaged over the cycle
length the NV has taken the fraction

    ε = g² / [ 2 (g² + δ²) ]

of what the upper level still holds. T is not in it. The reset removes the quantum; the next cycle takes
the same fraction of what is left. For lines that do not feed each other, with detunings spread evenly,

    r_m = ∫ ε (1 − ε)^(m−1) dδ / ∫ ε dδ,        large m:  r_m → √(2/(π m)).

g drops out, so any mix of couplings gives the same curve. The slow fall is the Lorentzian tail: far
detuned lines give a little in every cycle and are never used up.

| m | law | L = 12, W = 10, pooled (T = 20 / 50 / 200 μs) | L = 12, W = 0, pooled |
|---|---|---|---|
| 2 | 0.750 | 0.73 / 0.70 / 0.70 | 0.74 / 0.71 / 0.68 |
| 5 | 0.423 | 0.50 / 0.47 / 0.47 | 0.43 / 0.38 / 0.35 |
| 10 | 0.272 | 0.38 / 0.36 / 0.35 | 0.25 / 0.21 / 0.20 |
| 30 | 0.149 | 0.22 / 0.21 / 0.20 | 0.105 / 0.089 / 0.081 |
| 100 | 0.080 | 0.101 / 0.091 / 0.089 | 0.038 / 0.029 / 0.025 |

- At W = 10 the law is right at m = 2 and m = 100 and 20 to 30 % low in between. The dispatcher's m^−0.45
  is this law.
- At W = 0 it holds to m = 10 and then the data fall below it: the supply of lines ends (section 2).
- **So over ten cycles the energy record at L = 12 measures the tail of a Lorentzian, at both W.** It says
  how the NV exchanges with a line. It says nothing about the bath. That is why ten cycles do not tell
  W = 0 from W = 10 there.
- Limits: two-level lines, rotating-wave, even spread of detunings. Post hoc: I had the pooled numbers
  before I wrote the integral.

**The other limit, for contrast.** In a bath that refills, each level is the upper end of one line and the
lower end of another, and the bath cools as a whole. Then dE(m) falls only as the whole bath gets colder:
with the L = 17 numbers at W = 0 (1.04 MHz per cycle, variance of the bath energy 86 to 158 MHz²)
**r₂ = 0.98 and r₁₀ = 0.78 to 0.88**, against 0.75 and 0.27 for independent lines.

## 2. Question 1: the energy lines of run (a)

**Withdrawn:** "W = 10: cycle 10 below half of cycle 1. W = 0: above a third." A third is the independent
line value itself.

**Also withdrawn:** "the probability of + at reset m" as a second measure of the energy per cycle. K16
shows it is not one: in 311 and 314 the NV ends every late cycle 30 % depolarised and the bath gives
nothing. Only the recorded bath energy counts.

**New lines for L = 17, one decision value.**

| | independent lines | a bath that refills | decision |
|---|---|---|---|
| r₂ | 0.70 to 0.75 | 0.95 or more | 0.85 |
| r₁₀ | 0.27 to 0.38 | 0.75 or more | 0.5 |

- *W = 10, weak five, median:* r₁₀ between 0.25 and 0.42. **Wrong if** above 0.5.
- *W = 0:* **if r₁₀ ≥ 0.5 the clean bath at L = 17 refills** and the energy record separates W within ten
  cycles. **If r₁₀ < 0.45 it does not**, L = 17 behaves as L = 12, and the energy record of ten cycles
  decides nothing.
- I do not predict which. See the next paragraph.

**On what ground would L = 17 differ from L = 12?**
- *For a difference:* at L = 12 there is less than one bath level per line width, so no line can feed
  another, whatever W is. At L = 17 each sector has about 30 times as many levels. And three L = 17
  results at W = 0 have no counterpart in an independent-line bath: the tail ratio away from the cooling
  frequency is 1.3 to 1.5 after one cycle (K9), it grows during the probe (E052), and the bath gives up
  twice the energy of W = 10 in one cycle (K3).
- *Against:* the exact small sizes show no difference between W = 0 and W = 10 in anything computed so
  far (K15, K16), and at L = 17 seed 309 keeps a narrow hole at W = 0 (K12).
- I hold "r₁₀ ≥ 0.5 at W = 0, L = 17" at about even odds. A guess.

**The check that costs nothing and should come first.** The existing L = 17 chains are biased only from
cycle 3 on (N6). So dE(2)/dE(1) of the bath energy at L = 17 is on disk, at whichever W those chains were
run. Independent lines give 0.70 to 0.75, a refilling bath 0.95 or more. Tier A for the dynamite arm.
- **r₂(W = 0) above 0.85 and r₂(W = 10) below 0.8:** L = 17 separates the two already at cycle 2. Run (a)
  as specified in E060, with the lines above. Ten cycles are enough.
- **Both near 0.7:** L = 17 looks like L = 12. Then the energy record of ten cycles is known in advance
  (0.3 at both W) and run (a) should not be made for it. The difference would show only when the lines
  run out, at 30 to 100 cycles at L = 12 and later at L = 17. A hundred cycles at L = 17 is ten times
  stage 1: about 30 million steps, 100 to 200 thousand core-hours on CPU or about 1 500 GPU-hours. I would
  not ask for that; I would follow the many-cycle question exactly at L ≤ 14 and put the snapshot run of
  E062 first on the cluster.
- **Both above 0.85:** neither W is an independent-line bath at L = 17. Then ten cycles show a slow fall
  at both, and the run rests on its stage 2 (the probes after 1, 5, 10 cycles).

**Does the click record alone carry run (a)?** No, not at the size proposed.
- In the weak five the clicks are a mix. At L = 12, W = 10 the bath energy per cycle divided by the NV's
  quantum is 0.4, 0.55, 0.1, 0.55, 0.35 of p₊ in 309, 310, 312, 315, 317. The rest of the clicks is tilt,
  with no quantum taken. (At L = 17, K3 puts the bath's share at 57 to 72 %.)
- The two parts pull the correlation of successive clicks in opposite directions, and under the law of
  section 1 one click uses up one line among many. So the expected difference P(+|+) − P(+|−) is small,
  of order 0.02 on 0.1. With 200 trajectories and ten resets a seed has about 240 clicks: an error of
  0.02 per seed, 0.009 for five pooled. Two errors at best.
- My sign prediction of E060 for the weak five (fewer + after a +) stays on file, but it is weaker than I
  wrote there, and I would not make the run for it.
- In 311 and 314 the click record works (P₊ near 0.3, a step of 0.1 or more expected). There it tests the
  erasure by resets found at L = 7 (K11, E057), the echo thread, not the cooling.

**So where does run (a) stand.** Still the only candidate that reaches the many-cycle question at L = 17.
But I no longer ask for it unconditionally. Order: (1) the free r₂ check; (2) run (a) only if r₂ separates
the two W or both are high; (3) otherwise the snapshot run of E062 moves to first place. The decision is
the human's.

## 3. Question 2: the three W = 0 seeds that stop

**Where the NV's energy goes. Derived.** Within a cycle the total energy is conserved: (NV term) + (NV–P1
term) + (bath) = constant. Right after a reset the NV–P1 term is zero for any bath state, because σz has
no mean in −X. If the bath gives nothing, the NV term's gain, ω·p₊, is exactly the NV–P1 term's loss. The
reset then takes ω·p₊ out of the NV term and puts the same amount back into the NV–P1 term by setting it
to zero. Net energy removed per cycle: none. In 311 and 314 this is 4 × 0.28 to 0.30 = 1.1 to 1.2 MHz
going round every cycle. It is the static tilt of the NV in the field of its neighbours (K2).

**The arm's guess, spin-flip symmetry. Derived: not at L = 12.** At W = 0 the bath Hamiltonian is
unchanged when every P1 is flipped. But the chain conserves the total S_z of the P1, and with 11 P1 there
is no sector with S_z = 0: the flip maps each sector onto a different one. It makes the sectors +m and −m
behave alike and gives no conserved quantity inside any sector. So it cannot hold weight back.

**What the stopped state is. Hypothesis.** The bath state has stopped changing (step per cycle 3·10⁻⁶ to
6·10⁻⁵ at cycle 100, against 7·10⁻⁵ to 5·10⁻⁴ in the other W = 0 chains) with energy left in it (314 and
316 gave up 2.7 and 3.9 MHz in all, below the median of 5.7; 311 gave 7.7). I read it as: **no transition of the bath at the NV's
splitting has anything left to give.**
- These three have a strongly coupled neighbour (p₊ of 0.10 to 0.30 from tilt alone), so the NV's
  splitting is not 4 MHz but several MHz higher and depends on that neighbour's state.
- At W = 0 the bath's transitions end at a few MHz (K12: at W = 0 several seeds have no spectral weight at
  8 MHz). Few lines reach the NV's splitting, and they are used up within 30 cycles.
- At W = 10 the onsite fields spread the bath's transitions out to 20 MHz, so there is always another far
  line: the same seeds keep giving.
- Not explained by this: 313 at W = 0 is as tilted (p₊ = 0.28) and does not stop (r₁₀₀ = 0.08 to 0.10).

**One test** (E061 code; about a minute of computing). Take the bath state after 100 cycles of the stopped
chains (311, 314, 316; W = 0; T = 50 μs) and continue for 10 cycles with the drive at ω′ = 2, 3, 6 and
8 MHz, and at 4 MHz as the null.
- *Statistic:* g(ω′) = dE in the first cycle at ω′, divided by dE(1) of the original chain.
- *If the slice is used up:* the bath gives again at another frequency. g ≥ 0.05 at one ω′ or more in
  each of the three seeds, and g(4 MHz) < 0.003. The size is a guess.
- **Wrong if** g < 0.01 at all four ω′ in two or more of the three seeds. Then the state is dark at every
  drive: the bath is as cold as this NV can make it at any frequency, or something is conserved that I
  have not found.

## 4. Question 3: why the cycle length does not matter between 20 and 200 μs

**Derived, two levels.** A line with coupling g and detuning δ exchanges with the NV at the frequency
√(g² + δ²). For T well above the inverse of that, the transfer averaged over T is ε = g²/[2(g² + δ²)],
with no T in it. The width of a line in detuning is then its own coupling g, not 2π/T. The Fourier window
2π/T is the width only for lines with g·T below 1.

**Read off the data.** The energy of the first cycle at T = 20 μs is already 65 % (W = 0) and 80 % (W = 10)
of that at 200 μs. So the lines that carry most of the energy have g above about 1/(20 μs). The 20 to 35 %
that longer cycles add come from weaker lines, and they do not change the shape of dE(m).

**Guess.** That the chain depends on T only through this, at every m. I have not checked it beyond the
three numbers per chain that are printed.

**Two consequences.**
- "Levels per burn window", the count I used in E036 and that E037 was organised by, is the wrong count
  for saturated lines. The right one is levels per coupling width. This may be why F∞ in K15 did not
  order by it.
- T = 200 μs was meant as the control in which nothing refills. It is not a control: T does not set the
  width.

## 5. Question 4: the headline note

- **Sentence 10 changes.** Old: "Not known: what ten or a hundred cycles do, …". New: *at L = 12 the
  energy given up per cycle falls about as 1/√m at W = 0 and 10 alike for ten cycles, as independent
  saturated lines do; the two W part only later, and with the clean bath giving less (three of ten seeds
  stop within 30 cycles) (K16: keep for the numbers; the law is post hoc). At L = 17 nothing beyond two
  cycles is known.*
- **One clause is added to it:** the polarisation the NV loses per cycle is not a measure of cooling
  (K16).
- Sentences 1 to 9: no change. They are statements about one cycle or about L = 7.
- Outside the ten sentences: the predictions for run (a) in section 4 of E060 are replaced by section 2
  above, and my expectation there ("at W = 10 the cooling stops at the slice, at W = 0 the bath keeps
  feeding") has no support at L = 12, where it is the clean bath that stops.
