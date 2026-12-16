# E018 (Theorist): answer to E008, and a prediction for the echo against the reset period

Written 2026-12-16, before anyone analysed the period scans for a dependence on T. I have seen
`E008_density_matrix.md` and `E008_profiles_new_seeds.png` (means over the 41 periods). I have not seen any
per-period value.

Tools: pen and paper, and `E018_theorist_predict.py` (numpy, under a second). The script evaluates formulas over
the 64 P1 z-configurations from the couplings. It evolves no state and applies no reset. Numbers:
`E018_theorist_numbers.json`, `E018_theorist_slow_spins.json`.

## Short answers

1. **E008.** The order, the sign and the frequency stay. Both size laws go. The replacement is one line,
   |S| = κ·A, fitted after the fact. At L = 7 the tilt amplitude and "the nearest P1" are the same quantity for
   11 of 15 seeds, so no existing run separates them. A scan in the drive strength would.
2. **Echo against T.** I predict **no fall** at L = 7: the pooled echo changes by less than 25 % between the
   short and the long periods, at W = 0 and at W = 10. This goes **against my own suggestion in E016**. The scans
   can tell "no change" from "falls by half" only when the seeds are pooled; a single seed cannot show a trend.

## Part 1: what survives of E006 part 1

| statement of E006 part 1 | now |
|---|---|
| order of the seeds by A | **keep** (ρ = +0.98, +0.92) |
| sign negative | **keep** (15 of 15) |
| two groups, A > 400 above A < 200 | **keep** |
| fast frequency follows ω_b, not ω | **keep**, with less weight: 7 of 9, and 0.2 μs steps cannot resolve seed 320 |
| W = 10: \|S\| = 0.0098·A^1.29 | **withdrawn.** The exponent came from seeds 309 and 310 lying low |
| W = 0: \|S\| = 0.10·A within a factor 1.6 | **withdrawn** as a range (2 of 7); the factor itself is close |
| "below 10 kHz" for A < 60 | **withdrawn.** There the single sample reads the broad dip (322, 323), which my picture does not contain |
| weak-tilt seeds gain most at W = 0 | **withdrawn.** The ratio S(W = 0)/S(W = 10) is 0.8 to 3.2 with no order in A |

**Replacement (fitted to the 13 seeds with A ≥ 50 kHz after seeing them, so not a prediction):**
|S| = κ·A with κ = 0.08 at W = 10 (quartiles 0.05 to 0.10, range 0.035 to 0.13) and κ = 0.11 at W = 0 (quartiles
0.10 to 0.16, range 0.05 to 0.23). Linear in A, as E008's remark on a "common share" says. I have no derivation
of κ. The larger κ at W = 0 fits the reading that the non-selective echo needs the bath eigenstates to depend
on the NV state, which is easier when no disorder detunes the pairs; that is a reading after the fact.

### Tilt amplitude against "the nearest P1"

They are not rival mechanisms at L = 7. With A₁ the tilt amplitude of the nearest P1 alone:

| seeds | A₁/A |
|---|---|
| 309, 310, 311, 312, 313, 316, 317, 318, 319, 320, 321 | 0.83 to 1.05 |
| 315, 322 | 0.62 |
| 314, 323 | 0.50, 0.48 |

- **Existing data.** The two orders differ in only two pairs: (315, 309) and (323, 322). In both, A puts the
  first seed higher and |J₀ᵢ|max the second. Measured: the first is higher in 4 of 4 cases (two pairs, two W).
  I do not count it: A differs by 3 % and 12 % in these pairs, and 322 and 323 show the broad dip.
- **An observable that separates them: the drive strength.** A = ⟨(ω/2)·sin²θ⟩ falls as 1/ω for weak coupling
  and rises with ω once |J₀ᵢ|max > 2ω. A rule "the size is set by |J₀ᵢ|max" has no such reversal.

| seed | \|J₀ᵢ\|max | A(ω = 2)/A(4) | A(ω = 8)/A(4) |
|---|---|---|---|
| 314 | 0.95 | 1.70 | 0.52 |
| 309, 310, 315, 316 | 1.8 to 2.5 | 1.40 to 1.49 | 0.55 to 0.57 |
| 312, 317, 318, 319 | 4.0 to 5.1 | 0.96 to 1.02 | 0.69 to 0.72 |
| 313 | 11.3 | 0.68 | 1.03 |
| 311 | 17.4 | 0.58 | 1.31 |
| 320 | 23.6 | 0.55 | 1.51 |

  Prediction if someone runs it (L = 7, ω = 8 MHz, i.e. Ω = 5.66; a few minutes of chains): the echo of 311
  and 320 grows, the echo of 309, 310, 314, 315, 316 halves. The ratio of the two changes is 2.3 to 2.9; a common
  dependence of κ on ω cancels in it. "Nearest P1 alone" gives 1. I know of no existing L = 7 data at another
  drive strength; the dynamite frequency sweeps have 2 μs steps, where the echo is not visible.
- Same content, second form: A cannot exceed ω/2 = 2000 kHz. A seed with |J₀ᵢ|max of 50 MHz would give no more
  than seed 320.

### Does the picture predict the width of the locked packet? Yes at the static level, and it is seed dependent

The comb in the bath is cos(ω_b·T) per configuration, read out as cos(ω_b·t). Around t = T that leaves

  packet(d) ∝ −⟨sin⁴θ·cos(ω_b·d)⟩, d = t − T.

- Trough at d = 0, symmetric in d, oscillating at the tilt frequency. This matches the dispatcher's reading.
- Width = inverse spread of ω_b over the configurations. Not one number: time for the envelope to fall to half,

| seed | 320 | 311 | 313 | 317 | 321 | 312 | 318 | 315 | 316 | 310 | 319 | 309 | 314 | 322, 323 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| half-width (μs) | 0.5 | 0.6 | 1.0 | 1.8 | 1.9 | 2.6 | 2.6 | 5.4 | 6.9 | 6.9 | 8.4 | 11 | 21 | > 40 |

- So "at least 6 μs wide" should hold for the weak seeds and **fail for 320, 311, 313, 317, 321**, where the
  packet should collapse within ±2 μs (it can return later: 64 configurations give recurrences).
- Against the E008 figure, which I saw before computing this: by eye it fits 315, 319, 316 and 318 at W = 0, and
  321 at W = 10. It does not fit 317 and 320 (no collapse visible, but the control is large there), nor 316 at
  W = 10 and 321 at W = 0. The formula has no W in it, and the figure shows a width that changes with W in 316
  and 321. So: **shape and frequency yes, width only roughly.**
- Clean test on data that exist: the 0.02 μs fine scan of seeds 309 to 313 at W = 10. Predicted order of
  widths 309 > 310 > 312 > 313 > 311, values above. I may have seen its seed-averaged figure earlier today.

## Part 2: the echo against the reset period

### Statistic

Per seed and W, m = 100: s_j = NV energy, 20 μs running mean removed, single sample at exactly t = T_j, for each
of the 41 periods. S̄ = mean of the 41 (the E008 value).

- lo = mean of s_j over the 14 shortest periods (120 to 172 μs), hi = over the 14 longest (228 to 280 μs).
- **x = (hi − lo)/S̄.** x < 0: the echo is smaller at long T. x = −0.5 is a ratio hi/lo of 0.6.
- Pooled: x̄ = Σ w·x / Σ w over the 13 seeds with A ≥ 50 kHz, w = (S̄/background)² from the E008 table (fixed
  numbers, already on file). Seeds 322 and 323 are left out: their sample is the broad dip.
- Secondary: the same with the m = 0 control subtracted.

### How large is the scatter of one period? Larger than the echo

One period shows the NV's own tilt oscillation, which at L = 7 never dephases fully (about 15 to 30 distinct
frequencies). Its rms in the static model, σ₁ = (ω/2)·√(Σ aₖ²/2), is 0.12 to 0.18 of A.

- Check on numbers already published: σ₁/√41 against E008's background of the 41-period mean. Ratio
  background/(σ₁/√41): median 0.67 at W = 10 and 1.07 at W = 0, range 0.4 to 3.3. So the background is this
  oscillation averaged over 41 nearly independent periods.
- **Echo over the scatter of one period: median 0.7, range 0.26 to 1.4**, at both W. A single period cannot show
  the echo (E003 found the same).
- **Prediction for the scatter:** the rms of s_j around S̄ over the 41 periods is σ₁ within a factor 2.5 for at
  least 9 of the 13 seeds (σ₁ per seed in the json; 24, 30, 202, 69, 163 kHz for 309 to 313).

What the test can resolve:

| level | error of x | can tell |
|---|---|---|
| one seed | 0.27 (best) to 1.4, median 0.55 | nothing short of a full loss |
| 13 seeds pooled, one W | 0.14 if periods are independent; I allow 0.2 | x̄ = 0 from x̄ ≤ −0.5 |
| change below 25 % | — | **not resolvable** |

### Prediction

**x̄ lies between −0.25 and +0.25 at W = 10 and at W = 0.** In words: no fall of the echo with T that this test
can see. Ratio of the echo at T = 280 to T = 120, extrapolated from x̄: between 0.7 and 1.4.

- **Wrong if** x̄ < −0.35 at either W (the echo falls, and my argument below fails), or x̄ > +0.35.
  Between −0.35 and −0.25: undecided.
- **W = 0 against W = 10:** no difference, x̄(0) − x̄(10) within ±0.35, which is the resolution. I do not
  predict a difference that the test cannot see.
- **Per seed:** drifts of either sign, no common sign. Wrong if x < 0 in 12 or more of the 13 seeds at either W.
- **Not predicted:** seeds 322 and 323; anything at L = 10 or L = 17.

For comparison, the continuum picture gives a fall: with the survival factor of E014 (g = 0.35 at T = 200 μs)
read as exp(−T/τ), τ = 190 μs and x̄ ≈ −0.55 (ratio 280/120 about 0.43); read as exp(−(T/T₀)³), x̄ below −1.
So the two readings are 2.5 or more expected errors apart.

### Why I predict against my own suggestion

- A finer comb is erased faster only if the field keeps drifting on the scale of T. That needs a bath with a
  continuum of slow modes.
- At L = 7 the bath is six spins. At W = 0 every P1 has a flip-flop partner with coupling × 200 μs between 30
  and 1900 (`E018_theorist_slow_spins.json`). All bath motion is far faster than the period, and T = 120 μs is
  already far beyond the time at which the levels of a 128-level system are resolved.
- In that regime the echo at t = T, written in exact eigenstates, is a constant (the phase-conjugate terms) plus
  terms that oscillate in T at differences of level spacings, with zero mean. Those terms are the scatter
  above. Nothing is left to produce a monotone fall.
- At W = 10 the disorder detunes pairs, and some flip-flops slow to about one per period (coupling² / detuning,
  of order 0.005 to 0.05 per μs). In a closed six-spin bath that is a slow oscillation in T, of either sign per
  seed, not a decay. It makes single-seed drifts larger at W = 10; the test cannot resolve that, so I leave it
  as a remark.
- Eight seeds (six of the 13 used) have a P1 so weakly coupled that its flip shifts ω_b by about 1/T (starred in the json). It could
  cost part of the echo over the scan, but only if it flips about once per period, and at W = 0 none does.

### What rests on whom

| part | rests on |
|---|---|
| "a finer comb is erased faster", fall with T | Çakır and Takagahara, Eq. (61): diffusion of a continuous field. Their picture, not tested here |
| the numbers −0.55 and "below −1" for the fall | their functional form with my own g from E014 |
| no fall at L = 7 | my argument (finite closed bath, period beyond the level-resolution time). Pen and paper, no simulation |
| scatter of one period | my static tilt model, checked against E008's backgrounds |
| statistic and thresholds | chosen here, before any per-period number was looked at |

## Limits

- If x̄ comes out near zero, that is weak support: it is what a test with no power would also give. The scatter
  prediction says the pooled test has power against a fall by half, not against 25 %.
- The argument is for L = 7. At L = 17 the bath has a continuum for practical purposes, and the E016
  suggestion stands there, untested. A flat result at L = 7 says nothing about it.
- The weights use E008's backgrounds, which were measured on the same chains. They fix the weighting only.
- Neighbouring periods (4 μs apart) are treated as independent. Slow modes at W = 10 can correlate them; that is
  the reason for 0.2 in place of 0.14.
- I did not derive κ or the non-selective echo itself. Only its shape, order and lack of T dependence.

## Next (suggestions)

- Density-matrix arm, analysis only, a few minutes: x per seed and x̄ from `echo_Tscan_L7` and
  `echo_Tscan_L7_newseeds`, and the rms of s_j per seed.
- Same arm, new chains, tier A: 15 seeds at ω = 8 MHz, to separate the tilt from "nearest P1".
