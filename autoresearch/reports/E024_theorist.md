# E024 (Theorist): how far the earlier reset period may differ before the echo is lost, and the misses of E020

Written 2026-12-16 after reading `E023_density_matrix.md` and its two figures. I know the E023 numbers at
T′ = T ± 40 μs. I know nothing at any other mismatch.

Tools: pen and paper, and `E024_theorist_predict.py` (numpy, formulas over the 64 P1 z-configurations from the
couplings; nothing is evolved). Numbers: `E024_theorist_numbers.json`.

## Short answers

1. **E020.** The comb locked to the earlier period stays. The P1-only eigenbasis, the z basis at W = 0 and
   "+X part flat" at W = 0 are withdrawn. "Stored in populations of the full Hamiltonian" is a tautology at
   L = 7 on its own; the content is in *which* populations, and I give a test for that.
2. **The scan.** The loss is **not monotonic**. Read at t = T, the stored echo oscillates in δ at the tilt
   frequency and changes sign after half a tilt period (0.25 to 0.76 μs). Its envelope is the locked packet of
   E018: same function, same half-widths within 25 %, 0.5 μs (320) to 17 μs (314). The scan needs steps of
   0.05 μs to see this.
3. **A check on my own formula that already fails:** at δ = 40 μs it has no skill per seed (correlation with
   the E023 residuals 0.0). So I am confident in the shape near δ = 0 and not in the far tail.

## Part 1: E020 after E023

| statement of E020 | now |
|---|---|
| a comb locked to the earlier period, stored between resets | **keep** (cross-period: −X part 0.86 and 0.88 of m = 1; read at T′ the echo is back) |
| "cold bath only" is not enough | **keep** (excluded) |
| split, m dependence and P₊ ranges at W = 10 | **keep** (all items hold) |
| the P1-only eigenbasis holds ≥ 60 % of the growth | **withdrawn** (0.44, 0.47; 0.52 with the fair baseline) |
| z basis keeps 0.65 to 0.9 of that at W = 0 | **withdrawn** (lost entirely). My h from the P1-only Hamiltonian has no value as a predictor, like g before it |
| +X part flat or slightly down | **withdrawn at W = 0** (up by over 10 % in 6 of 8) |
| direction of the pumping | still only argued in words |

**Replacement, from E023's numbers after the fact.** The recorded echo is a sum of two parts that hardly
interact:

- S(m) = S_one + S_stored. Three independent numbers agree at W = 10: m = 100 minus m = 1 gives −35.8; the
  cross-period chain read at T′ gives −35.2; the conserved populations alone give −36.0.
- At W = 0 the same three are −41.7, −38.9, −35.9. They agree less well.

**Is "stored in populations of the full Hamiltonian" a statement with content? Not by itself.** In a closed
system of 128 levels anything that outlives a long wait is such a population, by construction. The waiting
test and the infinite-time average are then the same test done twice (0.84 and 0.83 at W = 10; 0.61 and 0.62
at W = 0). What has content:

1. **That the store is a comb in the period** (cross-period test). Tested, holds.
2. **That it is addressed by time alone**: prediction 4 below. Not yet tested.
3. **Which populations.** Claim: eigenstate α gains population in proportion to
   c_α(T′) = Σ_β |⟨α|σx|β⟩|²·cos((E_α − E_β)·T′), the NV's own transition comb seen from that state. Test for
   the arm, on states it already has: correlate p_α(m = 100) − p_α(m = 1) with c_α(T′) over the 128 states, per
   chain. I predict a positive correlation in the mean over periods in at least 12 of 15 seeds at each W.
   **Wrong if the mean correlation is zero or negative.** If it fails, the store exists but is not the NV's comb.
4. **That it is more than level bookkeeping.** A real store must survive when exact conservation is broken.
   That is L = 17 (part 3), or L = 10 on data that exist (`echo_Tscan_L10_m1000`): does S still grow from m = 1 to
   m = 1000 by a comparable factor? I do not remember the number, so I make no prediction; it is the cheapest check.

**What is left unexplained at W = 0.**

- Why the z basis loses everything there. My reading: without disorder the bath eigenstates are spread over
  z-configurations with different fields, so the NV's frequency is not a function of the z-configuration. Then
  the static tilt frequencies I use below are also only approximate at W = 0.
- A remainder. With the one-reset level taken from the cold bath (cross-period read at T: −2.2 and −12.7), the
  conserved populations leave 5 kHz (W = 10) and 9 kHz (W = 0) of the m = 100 echo unaccounted for. It is gone
  after ten periods of waiting. My guess: the last reset acting on a bath that already holds the comb, a
  second-order term. Not derived.
- Why the +X part grows at W = 0.

## Part 2: prediction for the scan in δ = T′ − T

### What the picture says

The store holds cos(ω_b·T′) per bath state. A read-out at time t after the last reset multiplies by
cos(ω_b·t). Averaged over the 41 periods only the difference survives:

  S_stored(t; T′) = S_stored(0)·F(t − T′), F(x) = ⟨w·cos(ω_b·x)⟩/⟨w⟩.

Consequences, in order of how much I trust them:

1. **The stored echo sits at t = T′, whatever the length of the last period.** (E023 saw this at ± 40 μs.)
2. **The loss curve in δ and the time profile of the echo are the same curve**, mirrored: reading at T with
   earlier period T + δ gives F(−δ) = F(δ).
3. F is a cosine at the tilt frequency inside an envelope. The envelope is the Fourier transform of the
   distribution of ω_b, which is what E018 called the locked packet.

Derived: the form of F and points 1 to 3. Fitted: nothing. Assumed: static tilt frequencies of the
z-configurations, and the weight w = sin²θ (a uniform comb); sin⁴θ changes the half-widths by at most 25 %.

### Numbers (W = 10; static formula)

Normalize as G(δ) = [S(δ) − S_far]/[S(0) − S_far], with S the recorded echo read at t = T and S_far its mean
over δ = 30 to 40 μs.

| seed | tilt frequency (cycles/μs) | first zero of G (μs) | G at half a tilt period | envelope half-width (μs) | E018 value (μs) |
|---|---|---|---|---|---|
| 320 | 2.00 | 0.13 | −0.87 | 0.5 | 0.5 |
| 311 | 1.56 | 0.17 | −0.83 | 0.6 | 0.6 |
| 313 | 1.16 | 0.22 | −0.87 | 0.9 | 1.0 |
| 321 | 0.93 | 0.27 | −0.91 | 1.5 | 1.9 |
| 317 | 0.83 | 0.31 | −0.92 | 1.7 | 1.8 |
| 312 | 0.80 | 0.32 | −0.95 | 2.3 | 2.6 |
| 318 | 0.80 | 0.32 | −0.96 | 2.5 | 2.6 |
| 315 | 0.70 | 0.36 | −0.99 | 5.0 | 5.4 |
| 316 | 0.69 | 0.37 | −0.99 | 6.4 | 6.9 |
| 310 | 0.69 | 0.37 | −0.99 | 6.8 | 6.9 |
| 319 | 0.83 | 0.31 | −0.97 | 7.2 | 8.4 |
| 309 | 0.68 | 0.37 | −1.00 | 8.5 | 11 |
| 314 | 0.66 | 0.39 | −1.00 | 17 | 21 |
| 322, 323 | 0.64, 0.65 | 0.39 | −1.00 | > 40 | > 40 |

- **Shape: oscillating, with sign changes.** At δ equal to half a tilt period the echo at t = T is a maximum of
  almost the full size, not a reduced minimum.
- **The envelope is not monotonic either.** Six spins give recurrences: 321 returns to 0.5 near 20 μs and 309 to
  0.5. At 40 μs the envelope is 0.03 to 0.23 in the 13 seeds, which fits "lost" in E023.
- **Same width as the locked packet? Yes, it is the same function.** The half-widths in the last two columns
  differ only by the weight.
- **Step.** Seed 320 has a period of 0.5 μs and its first zero at 0.13 μs: **0.05 μs** from 0 to 3 μs. For the
  other seeds 0.1 μs is enough. With steps of 0.25 μs or more the oscillation aliases and only the envelope
  (rms of G over a window) can be tested. Beyond 3 μs, steps of 0.1 μs in blocks around 5, 10, 20 and 40 μs give
  the envelope.

### What counts as wrong (W = 10, the 13 seeds with A ≥ 50 kHz)

1. **Sign change.** G ≤ −0.4 at half a tilt period in at least 9 of 13. **Wrong if G stays positive through
   the first tilt period in more than 4 seeds**, that is, if the loss is monotonic.
2. **Frequency.** The oscillation of G in δ is at the tilt frequency within 10 %, in at least 9 of the 12
   seeds the step resolves.
3. **Width.** The envelope half-width is within a factor 2 of the table in at least 9 of 13, and its rank
   order across seeds follows the table (Spearman ≥ 0.7). **Wrong if below 0.4, or if all seeds have the same
   width within a factor 2.** The table spans a factor 35.
4. **Same curve three ways (does not need my frequencies; I hold this at both W).** For each seed, G(δ) equals
   (a) the time profile of the cross-period chain around t = T′, mirrored, and (b) the profile of the ordinary
   m = 100 echo around T minus that of m = 1, both normalized. Correlation ≥ 0.8 over |δ| ≤ 5 μs in at least 10 of
   13 seeds. If this fails, the store is not addressed by time alone and the picture is wrong at its base.
5. **Read at T + δ in the same chains.** Flat in δ at the stored level once δ exceeds twice the half-width:
   −29 to −43 kHz in the mean at W = 10, −33 to −50 at W = 0, with no trend out to 40 μs. Below that δ it rises
   to the full m = 100 value at δ = 0, because the last reset's own echo at t = T overlaps. **Wrong if it falls by
   more than 30 % between δ = 5 and δ = 40 μs.**
6. **Not predicted:** 322 and 323. Their echo is the broad dip. The formula says they keep 0.2 to 0.6 at
   40 μs; E023 shows they do not.

### W = 0

- Items 1, 4 and 5 as above.
- Frequencies and widths: the z-configuration formula is not reliable here (see part 1). I expect the same
  tilt frequency within 15 % and an envelope **as wide as at W = 10 or narrower** (half-width 0.5 to 1 times
  the table in at least 9 of 13), because flip-flops split each line. This is a guess, marked as such.

### A check that already fails

E023 gives, per seed, the residual at δ = 40 μs: [S(T′→T) − S(m = 1)]/[S(m = 100) − S(m = 1)]. Against F(40):

| | W = 10 | W = 0 |
|---|---|---|
| correlation over 15 seeds | −0.01 | +0.08 |
| same sign | 7 of 15 | 3 of 15 |
| mean predicted / measured | +0.06 / −0.19 | +0.06 / −0.13 |

- No skill. Both are small (|F| ≤ 0.15 in the 13 seeds, residuals mostly within ± 0.5), so "lost at 40 μs" is right and the
  detail is not.
- The measured residual is negative in 11 of 15 seeds at W = 10. Part of that is the baseline: the one-reset
  echo in a cold bath is smaller than S(m = 1) (−2.2 against −7.8 in the mean). That is why G above is
  normalized to S_far and not to m = 1.
- At 40 μs the phase ω_b·δ is about 160 rad. An error of 1 % in a frequency turns the sign. So the far tail tests
  the frequencies to a precision the static formula does not have. The first few μs do not.

## Part 3: L = 17, where the bath can relax (estimates, not results)

- **Does the store decay?** Yes. It lives as long as the field at the NV keeps its value to within the comb's
  fineness, 2π/T = 0.03 rad/μs at 200 μs; one flip-flop of almost any P1 near the NV is enough to erase its
  share.
- **Time scale.** The share of the field that is still the same after one period is the field autocorrelation
  C₀(200 μs)/C₀(0): 0.42 to 0.83 at W = 10 and 0.24 to 0.62 at W = 5 over r309 to r318 (existing data). Taken as
  the survival per period q, the lifetime is T/ln(1/q): **about 400 μs at W = 10 (230 to 1100), about 220 μs at
  W = 5 (140 to 420)**, shorter at W = 0. The store then saturates after 1/(1 − q), 2 to 6 resets, instead of
  growing for 100.
- **Existing L = 17 data.** None shows it directly: the chains have 2 μs steps, and the tilt oscillation has a
  period of 0.5 to 1.5 μs. What exists is consistent with a small store: the mean revival after 3 cycles is
  −1.7 ± 0.7 kHz and did not replicate (I4). The run with ten or more resets followed by a run without resets
  that "still shows the reset signature" is the same experiment as E023's waiting test; I have not been told
  where that data is.

## Derived, fitted, failed

| | status |
|---|---|
| F(t − T′): stored echo at T′, loss curve = time profile | derived (static model, average over periods) |
| tilt frequencies, zeros, half-widths | derived from the couplings, no free number; weight assumed uniform |
| sign change at half a tilt period | derived; the sharpest test here |
| S = S_one + S_stored | read from E023 after the fact |
| F at 40 μs per seed | **fails** against E023 (no skill) |
| W = 0 widths | guess |
| L = 17 lifetime | estimate from the field autocorrelation, one line of reasoning |

## Limits

- L = 7. Recurrences and exact conservation are small-system properties.
- The E018 half-widths fitted about half of the E008 panels by eye. The same function is used here, so the
  width test (item 3) may fail where the sign change and the frequency (items 1, 2) hold.
- Items 1 to 3 at W = 10 rest on the static frequencies; item 4 does not.
