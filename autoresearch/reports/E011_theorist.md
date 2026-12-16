# E011 (Theorist): predictions for the cooling-frequency sweep

Written 2026-12-16, before block A of the sweep (plan step F6) is submitted. L = 17, r309–318 × i14–63,
W = 0, 5, 10, T = 200 μs. No simulation.

Script: `autoresearch/reports/E011_theorist_predict.py` (numpy and h5py, 2 minutes). Numbers:
`autoresearch/reports/E011_theorist_numbers.json`. P1 number k means the k-th point after the NV in the
geometry helper's order (1-based).

**Derived** means from the couplings with no adjustable number. **Calibrated** means scaled to the existing
ω_c = 4.0 data. Each item says which.

## 1. Hole in the bare spectrum (block D1)

### Model (derived, shape only)

A flip-flop of P1 pair (i, j) changes the NV field from b to b′. With the NV–P1 term kept, energy conservation
puts it at the bath frequency (ω_b + ω_b′)/2, ω_b = √(ω_c² + 4b²). Its weight in the spectrum of b_z is
(J₀ᵢ − J₀ⱼ)²·Jpm_ij², times the NV flip weight ω_c²/(ω_b·ω_b′). The weighted histogram over all pairs and
configurations is the predicted hole profile, smoothed to the 0.06 MHz Hann resolution. It predicts position
and width. It does not predict depth.

### Table (derived): peak position in |ω| (offset from ω_c), 16–84 % width, all in MHz

| seed | max \|J₀ᵢ\| | ω_c = 3.0 | ω_c = 4.0 | ω_c = 5.0 | localized dip? |
|---|---|---|---|---|---|
| 309 | 1.25 | 3.03 (+0.03), 0.19 | 4.03 (+0.03), 0.15 | 5.03 (+0.03), 0.13 | yes |
| 310 | 1.98 | 3.03 (+0.03), 0.35 | 4.03 (+0.03), 0.28 | 5.03 (+0.03), 0.23 | yes |
| 312 | 1.56 | 3.07 (+0.07), 0.36 | 4.05 (+0.05), 0.30 | 5.05 (+0.05), 0.25 | yes, weaker |
| 315 | 1.49 | 3.07 (+0.07), 0.23 | 4.05 (+0.05), 0.18 | 5.05 (+0.05), 0.16 | yes, weaker |
| 317 | 1.53 | 3.03 (+0.03), 0.34 | 4.03 (+0.03), 0.28 | 5.03 (+0.03), 0.24 | yes, weaker |
| **314** | 6.46 | **3.71 (+0.71)**, 0.15 | **4.57 (+0.57)**, 0.14 | **5.47 (+0.47)**, 0.14 | **yes, displaced** |
| 311 | 6.52 | 3.79 (+0.79), 0.64 | 4.63 (+0.63), 0.62 | 5.53 (+0.53), 0.56 | no: smeared over 0.6 MHz |
| 318 | 12.5 | 6.85, 0.28 | 7.35, 0.34 | 7.95, 0.38 | no dip near ω_c |
| 313 | 32.5 | 13.7, 4.0 | 14.0, 3.9 | 14.3, 3.9 | no dip near ω_c |
| 316 | 23.8 | 13.4, 0.06 | 13.7, 0.06 | 14.0, 0.07 | no dip near ω_c |

Where this refines my O2: for the five weakly coupled seeds the peak sits at the lower edge, 0.03 to 0.07 MHz
above ω_c at all three frequencies, which is below the resolution. The 1/ω_c scaling shows in the **width**
(r309: 0.19, 0.15, 0.13) and in the **offset of the displaced seeds** (r314: +0.71, +0.57, +0.47).

### Calibration at ω_c = 4.0 (existing data; minimum of S₁/S₀ for |ω| in 3.9–4.6, value, baseline in brackets)

| seed | predicted | W = 0 | W = 5 | W = 10 |
|---|---|---|---|---|
| 309 | 4.03 | 4.06, 0.72 (0.92) | 4.03, 0.68 (0.94) | 4.04, 0.62 (0.95) |
| 310 | 4.03 | 4.04, 0.62 (0.84) | 4.10, 0.64 (0.90) | 4.08, 0.67 (0.96) |
| 312 | 4.05 | 4.40, 0.67 (0.75) | 4.14, 0.75 (0.93) | 4.12, 0.74 (0.94) |
| 315 | 4.05 | 4.04, 0.86 (0.93) | 3.99, 0.67 (0.80) | 4.02, 0.79 (1.00) |
| 317 | 4.03 | 4.37, 0.70 (0.91) | 4.10, 0.81 (0.94) | 4.06, 0.72 (0.92) |
| 314 | 4.57 | 4.59, 0.69 (0.73) | 4.24, 0.78 (0.88) | 4.43, 0.67 (0.90) |
| 311 | 4.63 | none (0.92 against 0.93) | none | none |

Reading it honestly:
- At W = 5 and 10 the minimum of the five weak seeds sits within 0.1 MHz of the prediction, on the high side,
  with a localized depth (baseline minus minimum) of 0.13 to 0.33. At W = 0 two of them (312, 317) have their
  minimum 0.35 MHz away.
- r314 was not known to me before the script printed it: its minimum is at 4.43 (W = 10) and 4.59 (W = 0), not
  at 4.0, against a predicted 4.57. That is one seed and a 0.14 MHz miss at W = 10, so it is encouraging and
  nothing more.
- The search window ends at 4.6 and the baseline window overlaps the predicted r311 hole, so r311 is not
  tested by this table.

### Predictions for 3.0 and 5.0

- **P1a, position (derived).** The dip of 309, 310, 312, 315, 317 sits between ω_c and ω_c + 0.12 at W = 5 and
  10. The dip of r314 sits at **3.71 ± 0.15** and **5.47 ± 0.15**. r311 shows a broad depletion centred near
  3.8 and 5.5 with no localized dip. r313, r316, r318 show nothing localized within 1 MHz of ω_c.
- **P1b, width (derived).** Measured FWHM of r309: wider at 3.0 than at 5.0, in the ratio 0.19 : 0.13 before
  resolution, so about 1.3 after it. Same direction for 310, 312, 315, 317.
- **P1c, depth (calibrated, and it assumes the burn is equally strong at the three frequencies).** Localized
  depth at 3.0 and 5.0 within ±30 % of the same seed's depth at 4.0; shallower at 3.0 (factor 0.75–0.95),
  deeper at 5.0 (1.0–1.25). The differences are inside the per-point error, so only "present, same size" is
  testable.
- **P1d, W.** No systematic W dependence of depth, as at 4.0 (N1).

Wrong if:
- the r314 dip stays at a fixed offset or sits at ω_c itself, at either frequency;
- any of 311, 313, 316, 318 shows a localized dip (depth above 0.15 against its local baseline, width below
  0.3 MHz) within 0.2 MHz of ω_c;
- fewer than 3 of the 5 weak seeds show a dip within [ω_c − 0.05, ω_c + 0.15] at W = 10, at either frequency;
- the r309 dip is narrower at 3.0 than at 5.0.

## 2. Probe resonance (blocks B and C)

- **P2a, position (derived).** The sharp ±X resonance sits at Ω_d = Ω_c, offset zero, at 3.0 and at 5.0. It
  does **not** move to the displaced hole frequency of item 1. Reason: burn and probe select the same
  configurations when the two drives are equal, whatever b is.
- **P2b, line shape (derived).** Fourier-limited in T = 200 μs, so the same at 3.0, 4.0 and 5.0. The excess
  over the baseline falls as sinc²(δ·T/2): 0.58 of the peak at δ = ±0.0125 MHz, 0.02 at ±0.0375, zero at ±0.25
  and ±0.5. Check at 4.0 on the fitted ratio: r309 gives 0.50 and 0.03, r310 gives 0.51 and 0.05.
- **P2c, which seeds (calibrated on 4.0).** The same five (309, 310, 312, 315, 317) at both frequencies, the
  ones with c_pred above 0.85. r311 and r314 stay without a sharp peak at 5.0 although their c_pred rises to
  0.70. W dependence as at 4.0: none at W = 0, weak at W = 5, sharp at W = 10.
- **P2d, contrast against ω_c (direction derived, size not).** Per seed, 5.0 ≥ 4.0 ≥ 3.0. Two reasons: the
  reset state is closer to a dressed eigenstate at larger ω (c_pred below), and the NV frequency is less
  sensitive to a drifting field (dω_b/db ∝ b/ω). Guess for the size: 0.6–1.0 of the 4.0 contrast at 3.0, and
  1.0–1.5 at 5.0.
- **P2e, plateau (derived, deficit calibrated on K2).** Plateau = c_pred − 0.28·c_pred(1 − c_pred), ± 0.04,
  the same for +X and −X to 2 %.

  | seed | 1.0 | 2.0 | 3.0 | 3.5 | 4.0 | 4.5 | 5.0 | 6.0 | 8.0 |
  |---|---|---|---|---|---|---|---|---|---|
  | 309 | 0.698 | 0.877 | 0.937 | 0.952 | 0.962 | 0.970 | 0.975 | 0.983 | 0.990 |
  | 310 | 0.549 | 0.778 | 0.876 | 0.903 | 0.922 | 0.937 | 0.948 | 0.962 | 0.978 |
  | 311 | 0.154 | 0.344 | 0.501 | 0.564 | 0.618 | 0.664 | 0.704 | 0.766 | 0.847 |
  | 312 | 0.562 | 0.774 | 0.869 | 0.896 | 0.916 | 0.931 | 0.943 | 0.959 | 0.976 |
  | 313 | 0.005 | 0.018 | 0.039 | 0.052 | 0.067 | 0.083 | 0.100 | 0.137 | 0.216 |
  | 314 | 0.139 | 0.340 | 0.502 | 0.567 | 0.622 | 0.668 | 0.708 | 0.771 | 0.851 |
  | 315 | 0.601 | 0.807 | 0.892 | 0.916 | 0.932 | 0.945 | 0.954 | 0.967 | 0.981 |
  | 316 | 0.008 | 0.030 | 0.065 | 0.086 | 0.109 | 0.134 | 0.160 | 0.214 | 0.323 |
  | 317 | 0.574 | 0.785 | 0.877 | 0.903 | 0.922 | 0.936 | 0.946 | 0.961 | 0.977 |
  | 318 | 0.045 | 0.146 | 0.255 | 0.307 | 0.356 | 0.402 | 0.444 | 0.520 | 0.637 |

  (c_pred itself; subtract the deficit term.)
- **P2f, tail ratio κ₊/κ₋ (calibrated on E007: 1.61 on resonance, 1.11–1.31 in the wings at 4.0).** On
  resonance at 3.0 and 5.0, median over the ten seeds between 1.4 and 1.9 at W = 5 and 10, with 5.0 ≥ 3.0. At
  δ = ±0.25 and ±0.5 it is the wing value, 1.1 to 1.3. At W = 0: 1.2 to 1.5 on resonance (no calibration
  exists; low confidence).

Wrong if:
- the maximum of the fine scan is at a non-zero offset in 3 or more of the five sharp seeds, at either
  frequency;
- the excess at ±0.0375 MHz is above 0.25 of the peak (the line is wider than the Fourier limit), or the
  excess at ±0.0125 is below 0.3 (narrower than it can be);
- r311 or r314 shows a contrast above 3 at 5.0;
- the plateau misses the table by more than 0.1 in more than 2 of 10 seeds at any frequency;
- the on-resonance tail ratio at 3.0 or 5.0 equals its wing value within errors (no frequency-selective
  blocking in the fit-free measure).

## 3. Diagonal against off-diagonal (task 2)

**I predict the second cycle is blocked only where the first one cooled.** Off the cooled frequency the probe
sees only the broad tilt of a slightly colder bath.

- **Off-diagonal (cooled at 4.0, probed at ω), calibrated.** The broad tilt at 4.0 is consistent with one
  effective temperature, S₁(+ω)/S₁(−ω) ≈ exp(0.047·ω): 1.10 at 2 MHz and 1.2 at 4 MHz in N1, and it gives
  1.18 and 1.24 at 3.5 and 4.5, inside the measured wing range 1.11–1.31. So the off-diagonal tail ratio
  should follow exp(0.047·ω): 1.05, 1.10, 1.15, 1.18, 1.24, 1.27, 1.33, 1.46 at ω = 1, 2, 3, 3.5, 4.5, 5, 6, 8.
- **Diagonal over off-diagonal, D/O of the tail ratio.** 1 at 4.0 by construction. **1.3 (1.15 to 1.6) at
  3.0, 3.5, 4.5, 5.0** for W = 5 and 10. Lower, 1.0 to 1.2, at 1 and 2 MHz, where the reset state is far from a
  dressed eigenstate (c_pred 0.55–0.88 even for the weak seeds). At 6 and 8 MHz: about 1.3 at W = 10, and
  close to 1 at W = 0, where the bath has little weight that high.
- **In the fitted T₋/T₊ of the five sharp seeds at W = 10:** diagonal 4.5 to 10, off-diagonal 1.1 to 1.5, so
  D/O of 3 to 8.
- **Energy absorbed in the second cycle (fit-free, calibrated on cycles 1 and 2 at 4.0, which are unbiased):**
  diagonal over off-diagonal 0.90 to 0.96 at 3.0 to 5.0.

Wrong if:
- D/O of the tail ratio is 1.05 or less at both 3.0 and 5.0 (the cooling is global, not frequency-selective);
- the off-diagonal ratio at 3.5 or 4.5 is as large as the diagonal one (the hole is wider than 0.5 MHz);
- the off-diagonal tail ratio falls with ω instead of rising (the broad tilt is not thermal-like).

## 4. Bond-resolved energies (block E: one cycle at 4.0, W = 5 and 10)

Pair rate model as in E001(c), here for **one** cycle and 16 P1, with the onsite fields of the run
(`default_rng(seed).uniform(−W, W, 16)`). Crude: independent pairs, configurations treated as eigenstates.

### What carries over from L = 7

- **The onsite term carries most of it in the weakly coupled seeds.** Model, W = 10: onsite share 0.88, 1.06,
  0.86, 0.72 for 309, 310, 312, 315; median over all ten 0.67. W = 5: median 0.57.
- **Several pairs share it.** 3 to 10 sites take part; the top two sites carry 0.3 to 0.7 of the change.

### What is new at L = 17

- **Distance to the NV matters after all.** Rank correlation between |energy change per site| and closeness
  to the NV: positive in 8 of 10 seeds at W = 10 (mean +0.46) and in 10 of 10 at W = 5 (mean +0.52). At L = 7
  all six P1 sat at similar distances and 1000 resets reached every pair; here the couplings span three
  orders of magnitude and one cycle reaches only pairs that contain a P1 close to the NV. My L = 7 statement
  "distance does not matter" does not carry over.
- **Where a single P1 is strongly coupled (313, 316, 318) the Ising term carries the energy**, not the onsite
  term: model onsite share 0.44, 0.04, 0.06 at W = 10.
- **Size.** Bath energy removed in one cycle: 0.1 to 0.25 MHz for the five weak seeds, 0.4 to 0.75 MHz for
  311, 314, 318, below 0.2 for 313 and 316 (W = 10). About 1.5 times more at W = 5 in the median.

### Named pairs (model, W = 10 / W = 5), the bond that gives up most

| seed | W = 10 | W = 5 |
|---|---|---|
| 309 | 6–9 | 2–9 |
| 310 | 2–8 | 2–8 |
| 311 | 1–15 | 1–15 |
| 312 | 1–16 | 7–14 |
| 313 | 4–12 | 10–12 |
| 314 | 7–8 | 7–9 |
| 315 | 13–16 | 7–8 |
| 316 | 7–15 | 7–15 |
| 317 | 8–12 | 10–15 |
| 318 | 9–16 | 10–16 |

How to see a pair in the bond data: an active pair of flip-flop coupling Jpm and frequency ω_pair lowers its
own flip-flop bond energy by the fraction 4·Jpm²/ω_pair² of what it gives up. The rest is onsite and Ising
energy of the two sites.

### Predictions

- **P4a.** Onsite share of the removed bath energy above 0.5 in the seed median at W = 10, and above 0.7 for
  309, 310, 312, 315. Below 0.3 for 316 and 318.
- **P4b.** In at least 7 of 10 seeds the bond with the largest drop of flip-flop energy contains one of the
  three P1 closest to the NV.
- **P4c.** The named pair is among the three bonds with the largest flip-flop energy drop in at least 5 of 10
  seeds at W = 10.
- **P4d.** More energy leaves the bath at W = 5 than at W = 10 in at least 6 of 10 seeds.

Wrong if:
- the onsite share is below 0.3 in the seed median at W = 10 (the cold is in the bonds);
- the active bonds are unrelated to closeness (fewer than 4 of 10 seeds in P4b);
- the named pair is in the top three in 2 seeds or fewer. Then the pair model has no skill at this size, and
  only the statements about terms and distance stand.

## Caveats

- Depths in item 1 and sizes in items 2 and 3 are calibrated on ω_c = 4.0 and assume the burn is equally
  strong at 3.0 and 5.0. The plan notes S₀ there is 0.75 to 1.0 of its value at 4.0.
- Ten seeds, and half of them have a strongly coupled P1. Statements about "the five weak seeds" rest on five.
- The hole model weights pairs by couplings only. It ignores how many pairs actually have a frequency near ω,
  which depends on W. That is why I trust its positions at W = 5 and 10 more than at W = 0.
- Item 4 is one cycle. Nothing here says where the cold ends up after many cycles at L = 17.
