# E038 (Numerics, dynamite): pre-registration of the on/off count on D2, written before any D2 data exists locally

2026-12-17 22:45. At this time all 18 D2 result folders under `results/` are empty and the runs are still on
the cluster. I have opened no D2 file.

Inputs used here are the E031 nulls (σ_W) and December S₀ (spectral weight, below), both already open. I also
used E027's ⟨sin²θ⟩ at 4.0 MHz for the expectation in point 6.

## 1. Statistic and band width (as E031, unchanged)

For seed r, cooling run c and read-out window w:

- R(±w) is the band sum of ⟨S₁⟩ divided by the band sum of ⟨S₀⟩ over ±w ± **0.10 MHz**, with averages over the
  50 initial states.
- β(w; c) = ln[R(+w)/R(−w)]/w.
- D(w; c) = β(w; c) − ½[β(w; c₁) + β(w; c₂)], where c₁ and c₂ are the off runs of point 3.
- The error is the std over 2 000 paired bootstrap resamples of the initial states.
- Spectra are computed as in `scripts/sweep_D1_first_look.py`.
- S₀ is the December Haar snapshot.

## 2. Cut and the two counts

- **Main cut:** D/√(err² + σ_W²) > 3, one-sided, with σ_W = **0.017 / 0.013 / 0.015 MHz⁻¹** at W = 0 / 5 / 10.
  These are the E031 values; they are not refit on D2.
- **Second count, rule (c):** D is above the largest |D| over all null values of that W in D2 (point 3, 240
  values).

## 3. On, off and null windows

The cooling runs are √2Ω_c = 1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0 and 8.0 MHz. D2 adds 1.0, 2.0, 3.5, 4.5, 6.0
and 8.0.

**On:** the window w = c of each D2 run. That gives 6 values per seed and W.

**Off:** the two cooled runs nearest to c that bracket it, so that the run-to-run broad tilt (ordered with ω_c,
E027) cancels to first order. Where there is no bracket, the two nearest on one side are used.

| D2 run (MHz) | 1.0 | 2.0 | 3.5 | 4.5 | 6.0 | 8.0 |
|---|---|---|---|---|---|---|
| Off runs | 2.0, 3.0 | 1.0, 3.0 | 3.0, 4.0 | 4.0, 5.0 | 5.0, 8.0 | 5.0, 6.0 |

**Null windows**, never cooled anywhere in the set: **1.5, 2.5, 5.5 and 7.0 MHz.** Each is at least 0.5 MHz from
every cooled frequency, against a dip half-width of 0.10.

- 2.0 and 6.0 MHz from E031 are dropped as nulls because they are now cooled.
- 9.0 MHz is dropped because S₀ is below 0.01 % there for most seeds.
- For each null window and each D2 run c, D_null = β(w_n; c) − ½[β(w_n; c₁) + β(w_n; c₂)], with the off runs of
  c. That gives 4 × 6 × 10 = 240 null values per W.
- Reported: the false-pass rate of the main cut on the nulls, above and below. If it is above 5 %, I say so, but
  the count is not refit.

**Measurable window.** The S₀ weight in the 0.2 MHz band must be at least 0.005 % of the seed's total, at both
+c and −c. This is checked from the December S₀, so it is fixed now; the table is in point 5.

- E031's smallest weight that still passed was r312 at W = 10: 0.01 to 0.02 % at 4.0 to 5.0 MHz.
- A second condition, which needs D2: err(D) ≤ 0.05 MHz⁻¹ (3 σ_W).
- A window that fails either condition is "unmeasurable". It is excluded from the count, not counted as a fail.

## 4. Count rule over the six D2 frequencies

- M_r is the number of measurable D2 windows of seed r; P_r is the number of those that pass.
- The seed **follows ω_c in D2** if P_r ≥ max(2, ⌈M_r/2⌉).
- Done separately with the main cut and with rule (c).
- The E031 data (3, 4 and 5 MHz) are not part of this count.

## 5. Prediction

The NV tilt depends only on the NV–P1 couplings, not on W. With E027's ⟨sin²θ⟩ at 4.0 MHz, a single-b
approximation gives sin²θ(ω_c) = 4b²/(ω_c² + 4b²), with b² = 4s/(1 − s). E027 found a narrow slice for
sin²θ ≤ 0.08 and a broad tilt for sin²θ ≥ 0.38. sin²θ at the six D2 frequencies:

| Seed | 1.0 | 2.0 | 3.5 | 4.5 | 6.0 | 8.0 |
|---|---|---|---|---|---|---|
| 309 | 0.40 | 0.14 | 0.05 | 0.03 | 0.02 | 0.01 |
| 310, 312, 317 | 0.58 | 0.26 | 0.10 | 0.06 | 0.04 | 0.02 |
| 315 | 0.55 | 0.23 | 0.09 | 0.06 | 0.03 | 0.02 |
| 311, 314 | 0.91 | 0.71 | 0.44 | 0.33 | 0.21 | 0.13 |
| 318 | 0.97 | 0.88 | 0.70 | 0.58 | 0.44 | 0.31 |
| 313, 316 | ≥ 0.99 | ≥ 0.97 | ≥ 0.91 | ≥ 0.86 | ≥ 0.78 | ≥ 0.67 |

S₀ weight per 0.2 MHz band (minimum of ±), % of total, at W = 10:

- 1.0 MHz: ≥ 0.10 in all seeds.
- 8.0 MHz: 0.00 (below 0.005) in 310, 312 and 314; 0.01 to 0.08 in the rest.
- At W = 0 and 5, 8.0 MHz is also below threshold in several seeds (W = 0: 310, 312, 313, 314; W = 5: 310).
- So 8.0 MHz is expected to be unmeasurable in about a third of the seeds, which is how M_r becomes 5 rather
  than 6.

### Prediction per W

**W = 10.** The five seeds 309, 310, 312, 315 and 317 follow ω_c, passing at 3.5, 4.5 and 6.0 MHz, and at 8.0
where it is measurable. They do not pass at 1.0 MHz, and they pass at 2.0 MHz in at most 2 of the five. The other
five do not follow ω_c. 311 at 8.0 MHz (sin²θ 0.13, weight 0.05 %) is the one place where a single pass among
them is possible. With the count rule, that is 5 of 5, and 0 of the others.

**W = 5.** 309, 310, 312 and 315 follow ω_c (E031 floor count). 317 does not: D was 0.03 in E031, below the
floor. None of the others follows ω_c.

**W = 0.** 309 follows ω_c. At most one of 310 and 315 does; they had large broad parts in E031. None of the
others does.

### Results that would make C6's two groups wrong

- At W = 10, **fewer than 4 of the five** follow ω_c, or **2 or more of the other five** do.
- At W = 5, fewer than 3 of 309, 310, 312 and 315 follow ω_c, or 2 or more of 311, 313, 314, 316 and 318 do.
- W = 0 is not used to test C6. E031 gave no clean group there.

## 6. When ω_c leaves the seed's spectral band, and at small ω_c

- **Where S₀ has no weight at ±ω_c** (8.0 MHz in 310, 312 and 314), the exchange has no bath transitions to
  act on. D is then zero within a large error, or the window is unmeasurable by the rule in point 3.
  - I expect no pass at such windows, at more than the null false-pass rate.
  - A pass where the weight is below threshold cannot happen by construction. A pass at a weight just above
    threshold (0.005 to 0.02 %) would be noted as fragile.
- **At small ω_c** (1.0 and 2.0 MHz) the weight is largest, but the NV is strongly tilted in every seed
  (sin²θ ≥ 0.40 at 1.0).
  - If E027's tilt mechanism is right, the narrow slice disappears there and at most a broad, untargeted change
    remains.
  - Expected at 1.0 MHz: **at most 1 of the five passes.**
  - If 3 or more of the five pass at 1.0 MHz, the tilt explanation of the two groups is wrong. C6, as a list of
    seeds, need not be.
- **Caveat on the low windows.** β divides the log-ratio by ω. At 1.0 MHz a fixed σ_W in MHz⁻¹ may be too small
  if the null floor is really a floor in the log-ratio. The nulls at 1.5 and 2.5 MHz will show this; I will
  report their false-pass rate separately from 5.5 and 7.0 MHz, but not change the cut.

## What happens next

Once F9 has downloaded D2, a script implementing exactly the above will be committed before it is first run.
Any difference from this note will be listed in its report.

---

# Results (2026-12-18, F10 step b)

- Script `scripts/ar_E038_d2_on_off.py`, committed as a6ac63a before its first run. Numbers in
  `autoresearch/reports/E038_numbers.json`, figure `autoresearch/figures/C6_D2_on_off.png`.
- **Differences from the note.**
  1. The note did not define the seed's "total" S₀ weight. The script uses the band sum of the init-averaged S₀
     over −25 to 25 MHz on the same 0.005 MHz grid. With it, the measurable windows come out as the note
     expected: at W = 10, 8.0 MHz is unmeasurable in 310, 312 and 314 and measurable elsewhere, and 1.0 MHz is
     ≥ 0.10 % in every seed.
  2. Figure layout only, after the first run: the ⊕ glyph (mathtext), the legend moved above the top panel, and
     the "follows" labels moved above each panel. The statistic, the cut and the count did not change.

## Counts

| W | Follows ω_c in D2, main cut | Rule (c) | Prediction | Wrong-if triggered? |
|---|---|---|---|---|
| 10 | **309, 310, 312, 315, 317** | 309 | the five, 0 others | no (5 of 5; 0 of the other five) |
| 5 | **309, 310, 312, 315** | 309, 310 | 309, 310, 312, 315; not 317 | no (317: 2 passes, needs 3) |
| 0 | **309** | none | 309; at most one of 310, 315 | — (W = 0 not used for C6) |

**The two C6 groups hold at all six new frequencies.** At W = 10, none of 311, 313, 314, 316 and 318 passes
anywhere (largest z 2.7, r314 at 6.0 MHz). 311 at 8.0 MHz, the one place the note allowed a pass, gives
z = 2.5.

## Null windows

| W | Max \|D\| (240 nulls) | rms | False passes, + / − (all) | Low windows (1.5, 2.5) | High windows (5.5, 7.0) |
|---|---|---|---|---|---|
| 0 | 0.115 | 0.020 | 0 / 4 of 240 | 0 / 2 of 120 | 0 / 2 of 120 |
| 5 | 0.092 | 0.014 | 1 / 2 of 240 | 1 / 0 of 120 | 0 / 2 of 120 |
| 10 | 0.138 | 0.022 | 3 / 6 of 240 | 3 / 4 of 120 | 0 / 2 of 120 |

The positive false-pass rate is 0–1.3 % (below 5 %). It is higher in the low windows at W = 10 (2.5 %), which
is the caveat of point 6: there σ_W in MHz⁻¹ is a little too small. Rule (c) is stricter than needed because
one null value per W sets it; r309's own null box at W = 10 reaches 0.10.

## Per frequency, against point 5

At W = 10, the five seeds pass at 3.5, 4.5 and 6.0 MHz in 14 of 15 cases. The one miss is r315 at 4.5 MHz
(z = 2.5). At 8.0 MHz, 315 and 317 pass; 309 does not (z 2.1), and 310 and 312 are unmeasurable there.

**The low-frequency prediction failed:**

- At 1.0 MHz all five pass, with z = 8 to 12 and D = 0.17 to 0.35 MHz⁻¹, all above rule (c). The note
  predicted at most one.
- At 2.0 MHz all five pass, with z = 7 to 18. The note predicted at most two.
- By the note's own criterion (3 or more at 1.0 MHz), **the tilt explanation of the two groups is wrong.**
- The list of seeds is not. The five keep passing at 1.0 MHz, where sin²θ ≥ 0.40 in all of them, while the
  other five stay at zero there. So the tilt sin²θ(ω_c) does not separate the groups. Something that does
  not change with ω_c does.

D is largest at 1.0 MHz and falls with ω_c in the five. In log-ratio units (D·ω), the 1.0 and 4.5 MHz values
are similar: 309 at W = 10 gives 0.35 and 0.45. So the odd part per window is roughly flat in ω.

Same at W = 5 and W = 0:

- **W = 5.** 309 passes at all six frequencies, 310 and 315 at 1.0 MHz, 312 from 2.0 MHz.
- **W = 0.** 309 passes at 1.0 to 6.0 MHz.

## What this changes

- **C6 as a list of seeds holds:** at W = 10 the same five, now at 9 cooling frequencies from 1 to 8 MHz.
- **E027's tilt mechanism for the split is falsified by its own pre-registered test.** The narrow feature
  persists where the NV is most tilted. Any explanation of the split must hold for ω_c from 1 to 8 MHz.
