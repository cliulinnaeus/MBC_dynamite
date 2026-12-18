# E031 (Numerics, dynamite): calibrated on/off test of the odd part at ±ω_c, 2 seeds or 5?

2026-12-17. Tier A, existing data only: December runs (S₀, and S₁ cooled at 4.0 MHz) and D1 (S₁ cooled at 3.0
and 5.0 MHz). r309–318, 50 initial states each. Nothing from block A.

- Pre-registered script: `scripts/ar_E031_on_off_calibrated.py`, committed as 2f842fb before its first run.
- Post-hoc script: `scripts/ar_E031_posthoc.py`.
- Numbers: `E031_numbers.json` and `E031_posthoc.json`.
- Figure: `autoresearch/figures/C6_on_off_calibrated.png`.

## Answer

**As pre-registered: 1, 0 and 1 seeds** at W = 0, 5 and 10 (r309, none, r315). No seed passes at all three
cooling frequencies.

**This count comes from the error model, not from a lack of signal.** The null spread of z is heavy-tailed:

- The standard deviation of the null z is k = 3.2 / 6.4 / 6.5 at W = 0 / 5 / 10.
- A robust estimate from the median absolute deviation gives 2.5 / 1.7 / 2.1.
- A few null windows have tiny bootstrap errors (0.002 MHz⁻¹), so z reaches 41 to 43 there (r315, r311), and
  these set k.
- In MHz⁻¹ the null is small and has a floor of its own: rms 0.021 / 0.015 / 0.018, and the largest |D| over all
  90 null values of a W is 0.054 / 0.048 / 0.057.

**Post hoc, the answer at W = 10 is 5.** I modelled the null as a fixed systematic (b), or simply required D to
exceed the largest null (c). Both count exactly **309, 310, 312, 315, 317** at W = 10, each at **all three**
cooling frequencies. These are the Theorist's five. The on values are 0.076 to 0.215 MHz⁻¹, against 0.057 for the
largest null of the row.

## Pre-registered statistic (unchanged after the commit)

Per seed, cooling run c ∈ {3, 4, 5} MHz, and read-out window w:

- R(±w) is the band sum of ⟨S₁⟩ divided by the band sum of ⟨S₀⟩ over ±w ± 0.10 MHz (the brackets are means
  over the initial states).
- β(w; c) = ln[R(+w)/R(−w)]/w.
- D(w; c) = β(w; c) minus the mean of β(w; c′) over the two other runs c′.
- The error is a paired bootstrap over the initial states (2 000 resamples).

The test:

- **On:** w = c.
- **Null:** w ∈ {2, 6, 7} MHz, with each run in turn taken as "on". That gives 90 values per W.
- **Calibration:** k_W is the standard deviation of the null z. A window passes if z/k_W > 3, one-sided.
- **Count:** a seed counts if it passes at ≥ 2 of the 3 cooling frequencies.
- **Width check:** half-widths 0.05 and 0.15 MHz are also reported.

**Changes after the commit.** None of them touches the statistic, the windows or the cut.

1. A cast to int for the JSON write: the first run crashed before writing.
2. Non-finite null z are now excluded from k. This affects only H = 0.05 at W = 0, where 3 of 90 values are
   non-finite because a band ratio is ≤ 0.
3. The figure layout: the grey bands are now the raw null range of each seed. The first version showed the null
   ± 3·k·error, which hid everything.

**Disclosure.** I had read the per-seed table of E027 and my own E005 numbers before writing the statistic. The
null distribution was examined only after the on values had been printed. Everything marked post hoc below was
chosen after both were seen.

## Results

Per seed. "On" is β(c; c) averaged over the 3 runs. "Off" is β averaged over the 15 window and run pairs that
were not cooled.

- **Pre-registered:** the number of the 3 cooling frequencies that pass the cut (z/k_W > 3).
- **(b) floor:** D/√(err² + σ_W²) > 3, where σ_W = 0.017 / 0.013 / 0.015 MHz⁻¹ (W = 0 / 5 / 10) is set so that the
  null z have standard deviation 1.
- **(c) max:** D above the largest null |D| of that W.
- **E005 flank test:** the dip at −ω_c, as z with the flank error, at 3 / 4 / 5 MHz. Its calibrated cut is 7.1.

### W = 10

| Seed | D on, 3 / 4 / 5 | On / off β | Pre-registered | (b) floor | (c) max | Reading | E005 z |
|---|---|---|---|---|---|---|---|
| 309 | 0.215 / 0.138 / 0.080 | 0.157 / 0.012 | 1 | 3 | 3 | narrow | **18.0 / 7.9** / 2.8 |
| 310 | 0.112 / 0.130 / 0.147 | 0.131 / 0.005 | 0 | 3 | 3 | narrow | 5.4 / 6.3 / 6.9 |
| 312 | 0.133 / 0.088 / 0.092 | 0.111 / 0.009 | 0 | 3 | 3 | narrow | 5.0 / 3.4 / 4.0 |
| 315 | 0.111 / 0.076 / 0.099 | 0.098 / 0.010 | 2 | 3 | 3 | narrow | 4.8 / 1.3 / 1.8 |
| 317 | 0.124 / 0.087 / 0.084 | 0.104 / 0.009 | 0 | 3 | 3 | narrow | 5.0 / 2.3 / 1.7 |
| 311 | 0.015 / 0.005 / 0.023 | 0.054 / 0.033 | 0 | 0 | 0 | broad | |
| 314 | 0.023 / 0.000 / 0.066 | 0.085 / 0.032 | 0 | 1 | 1 | broad | |
| 316 | 0.002 / 0.005 / 0.008 | 0.050 / 0.040 | 0 | 0 | 0 | broad | |
| 318 | 0.012 / −0.008 / 0.011 | 0.082 / 0.071 | 0 | 0 | 0 | broad | |
| 313 | −0.005 / 0.005 / 0.033 | 0.023 / 0.013 | 0 | 0 | 0 | neither | |

Null false passes at W = 10, above / below:

- pre-registered: 1 / 1 of 90;
- (b): 1 / 1;
- the robust k: 2 / 4.

### W = 5

- **(b) gives 4 seeds:** 309, 310, 312 and 315.
  - 309 and 310 are narrow: off/on is 0.14.
  - 312 and 315 sit on a broad part: off/on is 0.36 and 0.45.
- **317 does not pass:** D is 0.030 to 0.031, z_b is 2.0 to 2.3, and D is below the largest null (0.048).
- **(c) gives the same 4.**
- **Pre-registered: 0.** Null false passes under (b): 0 / 3.

### W = 0

- **(b) gives 1 seed (310)**, at 3 and 4 MHz, where off/on is 0.51.
- **309** passes at 3.0 (z_b 5.2), and is at 3.0 at 5.0 MHz. It is the only narrow case at W = 0 (off/on 0.21).
- **315** passes at 5.0 only, with D 0.091 and z_b 5.3.
- **Pre-registered: 309.**

### The E005 flank test at its calibrated cut of 7.1

Only r309 passes: at 3.0 and 4.0 MHz, for W = 5 and W = 10. 310, 312 and 317 at W = 10 sit at z = 5 to 7. The
count of 2 from E005 was a statement about this less sensitive test. It does not contradict 5.

## Width check (pre-registered k)

| Half-width | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 0.05 MHz | k 2.5: [309] | k 4.9: [] | k 4.2: [315] |
| 0.15 MHz | k 4.2: [] | k 7.1: [315] | k 7.8: [315] |

The same heavy tail is there at every width.

## What does not fit

1. **The pre-registered calibration is unusable as a count.** It scales the bootstrap error by k, but the null
   has a floor of about 0.015 MHz⁻¹ in D that does not shrink with the bootstrap error. This floor matches
   E027's observation that the broad tilt differs between cooling runs (ordered 3 < 4 < 5).
   - The windows with the smallest bootstrap errors therefore set k.
   - This penalises the seeds with large D, whose errors are 0.008 to 0.011.
   - The floor model (b) and the threshold (c) remove this. Both are post hoc.
2. **At W = 5 the count is 4, not 5.** r317 has a consistent D of 0.03 at all three frequencies, which is below
   the null floor.
3. **At W = 0 the narrow slice is not established in 5 seeds.** Only r309 is clearly narrow. r310 and r315 carry
   on/off excesses together with a large broad part.
4. **r314 at W = 10, cooled at 5.0 MHz:** D is 0.066, above the largest null, at one frequency only.

## Verdict

**5 at W = 10, post hoc; the pre-registered test does not decide it.** The five weak-tilt seeds carry a
narrow feature that follows ω_c, with off/on ≤ 0.09. Their on values sit above every null value of the row at
all three cooling frequencies. At W = 5 four of them pass; at W = 0 the feature is mostly mixed with a broad
part.

To make this a pre-registered result, I propose fixing the floor model (b) with σ_W from the null windows, and
counting with it on the D2 data (6 new cooling frequencies). That run would be blind to these on values.
