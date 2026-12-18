# E041 (Numerics, dynamite): the sharp probe resonance of N3, fit-free, in the tail or the plateau?

2026-12-17. Tier A, existing data, one process. Script `scripts/ar_E041_tail_ratio_fine_scan.py`, numbers
`E041_numbers.json`, figure `autoresearch/figures/N3_tail_ratio_fine_scan.png`.

## Answer

**The resonance is in the tail, not in the plateau, but it is about 1.5, not 4.5 to 10.**

- **Plateau.** The plateau ratio c₋/c₊ is the same on resonance and off, to within 0.007 in every seed and at
  every W.
- **Tail.** The tail ratio κ₊/κ₋ has a narrow peak at 4.0 MHz. Its contrast at W = 10 is 1.35 to 1.57 in r309,
  r310, r312, r315 and r317, which is z = 4.0 to 6.0 against the null. r318 is at 1.45 (z 4.9).
- **What happened in N3.** The fitted contrast of 4.5 to 10 came from the stretched-exponential model, which has
  no plateau. Fit-free, no seed reaches a contrast of 2 at any W.

## Definitions (E007, fixed in the script before any per-frequency value was computed)

**Per realization and probe:**

- x(t) = ⟨E_NV(t)⟩/⟨E_NV(0)⟩, averaged over the 50 initial states.
- Plateau c = x(2 μs).
- Tail rate κ = −ln[x(200)/x(4)]/196 μs.
- Tail ratio κ₊/κ₋, the analogue of T₋/T₊.
- Plateau ratio c₋/c₊.

**Contrast:**

- K = tail ratio at 4.0 MHz divided by the median over the 8 off-resonance points (|ω_d − 4.0| ≥ 0.06 MHz).
- The N3 FWHM is at most 0.04 MHz.

**Null:**

- Each off point in turn is treated as a pseudo-resonance against the median of the other 7.
- σ_null is the std of ln K over 10 seeds × 8 points, per W.

**Bootstrap** (W = 0 and 5 only; per-init files, 1 000 resamples):

- It underestimates the null spread by k = 7.6 (W = 0) and 6.7 (W = 5), as in E005 and E031.
- The null spread is therefore the error used.

**Data:**

- W = 0 and 5: the December fine scan (`results/detect_cycle1_W{0,5}_*`, per init).
- W = 10: the July fine scan (`../MBC_dynamite_gpu/results/detect_cycle1_W10_*`).
  - These files are averaged over the initial states, so there is no bootstrap at W = 10.
  - Its −X run at exactly 4.0 MHz is missing. I took it from the July coarse probe
    `prod_reset_L17_Omega2.828_W10_resetmX`, which uses the same protocol: its +X run equals the fine-scan +X to
    7.5e-15.

## Results

Null σ of ln K:

| | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| All seeds | 0.173 | 0.070 | 0.075 |
| Robust | 0.048 | 0.041 | 0.068 |
| Without r313 and r316 | 0.075 | 0.035 | 0.058 |

The W = 0 std comes from r313 and r316 (see below).

### Contrast K of the tail ratio

z uses σ_null over all seeds.

| Seed | W = 0: K (z) | W = 5: K (z) | W = 10: K (z) |
|---|---|---|---|
| 309 | 1.25 (1.3) | **1.37 (4.5)** | **1.57 (6.0)** |
| 310 | 1.24 (1.2) | **1.36 (4.4)** | **1.54 (5.7)** |
| 311 | 1.13 | 1.20 (2.5) | 1.29 (3.4) |
| 312 | 1.07 | 1.21 (2.7) | **1.46 (5.0)** |
| 313 | undefined | undefined | undefined |
| 314 | 1.03 | 1.09 | 1.24 (2.9) |
| 315 | 1.10 | 1.16 (2.1) | **1.35 (4.0)** |
| 316 | undefined | 0.38 (κ₋ ≈ 0) | 0.33 (κ₋ ≈ 0) |
| 317 | 1.06 | 1.16 (2.1) | **1.43 (4.7)** |
| 318 | 1.24 (1.3) | 1.27 (3.4) | **1.45 (4.9)** |

**With z > 4:**

- W = 10: 309, 310, 312, 315, 317 and 318.
- W = 5: 309 and 310.
- W = 0: none.

With the robust σ, the W = 0 contrasts of r309, r310 and r318 (1.24 to 1.25) would be at z ≈ 4.5. The tail peak
is visible at W = 0 in the figure in those seeds, smaller than at W = 10.

### Plateau ratio c₋/c₊

On resonance against the mean ± std over the off points:

- **Weakly tilted seeds** (309, 310, 312, 315, 317): 1.000 to 1.010, on = off within 0.001 at every W.
- **Strongly tilted seeds:** c₋/c₊ is not 1, but it is flat in frequency. On resonance:

  | Seed | W = 0 | W = 5 | W = 10 |
  |---|---|---|---|
  | 311 | 1.233 | 1.202 | 1.205 |
  | 314 | 1.297 | 1.040 | 1.018 |
  | 318 | 1.116 | 1.160 | 1.128 |
  | 313 | 1.150 | 1.101 | 1.041 |
  | 316 | 1.021 | 1.018 | 1.026 |

  On minus off is at most 0.007 everywhere.

### r313 and r316 (the empty panels of N3)

- **What happens:** their plateau is low (c = 0.06 to 0.24), and the −X energy rises over the tail.
  x(200)/x(4) = 1.01 to 1.08 for −X at 4.0 MHz, so κ₋ ≤ 0.
- **Why N3 was empty:** a decaying stretched exponential cannot be fitted to that, so the panels were empty.
- **Tail ratio:** κ₊/κ₋ is undefined or of meaningless sign there, so the tail ratio says nothing for these two
  seeds.
- **The spike:** the r313 value of 9 at W = 5 in the figure is κ₋ passing near 0, not a resonance.

### N2 in tail-only form

Mean κ₊/κ₋ over the 8 seeds with a defined tail at 3.5 / 4.0 / 4.5 MHz:

- W = 0: 1.97 / 2.02 / 1.66
- W = 5: 1.31 / 1.62 / 1.29
- W = 10: 1.10 / 1.62 / 1.09

All have errors of 0.02 to 0.37. The value on resonance does not grow from W = 5 to 10. The contrast grows
because the wings fall toward 1.

## Against the prediction on file (91f28d2)

1. **c₋/c₊ = 1 within errors at every probe frequency: wrong as stated.** It holds in the five weakly tilted
   seeds. In 311, 313, 314, 316 and 318 it is 1.02 to 1.30, far outside its errors. The part that matters
   holds: on resonance equals off in every seed, so **there is no resonance in the plateau.**
2. **At W = 10 the resonance is in the tail: yes, but the numbers are wrong.**
   - The five seeds have contrast 1.35 to 1.57, not ≥ 3.
   - r318 (1.45) is as high as the five, and r311 (1.29, z 3.4) is above the null.
   - "No other above 2" holds only because nothing is above 2.
   - The two groups of C6 do not separate cleanly in the tail at W = 10.
3. **W = 5, only r309 and r310 exceed 2: no seed exceeds 2.** r309 and r310 are the largest (1.36 to 1.37,
   z 4.4), with r318 next (1.27, z 3.4). W = 0: none by the pre-chosen σ, but see the robust σ above.

## What does not fit

- **Fitted against fit-free.** The fitted T₋/T₊ contrast (N3: 4.5 to 10) is 3 to 6 times the fit-free tail
  contrast. Most of the "sharp resonance" size came from forcing a plateau-free model on a curve with a plateau.
- **r318.** It is a strongly tilted seed (⟨sin²θ⟩ 0.64) in the broad group of C6, yet it has a tail resonance as
  large as the weak-tilt seeds, at every W.
- **W = 0.** The tail peak exists in r309, r310 and r318 (contrast 1.24). N3 reported no peak at W = 0. Whether
  it passes depends on the choice of σ (std 0.173 against robust 0.048), because the std is inflated by r313 and
  r316.
