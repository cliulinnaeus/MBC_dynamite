# E026 (Numerics, dynamite): does the coupling model predict where the hole sits, tested with the E005 statistic?

2026-12-17. Tier A, existing data only (December, ω_c = 4.0 MHz, r309–318 × i14–63, W = 0, 5, 10).

## Question

C3 says the hole sits at a position predicted from the couplings, which for some seeds is displaced from ω_c. E010
(Theorist) tested this with its own statistic and found C3 contradicted beyond the weakly coupled seeds. Does the
E005 statistic agree?

## Predictions and what I read

- Predicted |ω| per seed, from `autoresearch/reports/E010_theorist.md` (E011 item 1 at 4.0 MHz):

  | Seeds | Predicted \|ω\| (MHz) |
  |---|---|
  | r309, r310, r317 | 4.03 |
  | r312, r315 | 4.05 |
  | r314 | 4.57 |
  | r311 | 4.63 |
  | r318 | 7.35 |
  | r316 | 13.67 |
  | r313 | 13.99 |

  Reading E010 exposed these 4.0 MHz positions of E011 to me. It gives no positions at 3.0 or 5.0 MHz.
- E010's verdict: absent at r311 and r318, with r314 at W = 10 the single displaced success (6.0σ with its
  statistic).

## Method

- **Statistic.** The E005 statistic, unchanged:
  - dip c ± 0.10 MHz; flanks c ± [0.30, 0.60];
  - depth = 1 − R(dip) / mean R(flanks);
  - err_total = err_boot (2 000 resamples of the 50 initial states) ⊕ err_flank (9 flank choices);
  - z = depth / err_total.
- **Cuts.** z > 3 nominal, and z > 7.1 calibrated on the E005 controls (z spread 2.4).
- **Centres.** All on the cooling side.
  - The predicted centre, and −4.0.
  - Control (a): both shifted by ±1 MHz.
  - Control (b), the scan: the centre of largest z in −4.0 ± 0.6 MHz, on the 0.005 MHz grid. That is 241
    centres, about 6 independent dip windows.
  - Look-elsewhere: the same scan run around −2.0 and −6.0, where no hole is expected.
- **Script.** `scripts/ar_E026_predicted_hole_positions.py`. Numbers in `autoresearch/reports/E026_numbers.json`.
  - It reproduces the E005 z values at −4.0; small differences come from new bootstrap draws (r309 W = 5: 9.4
    against 9.3).

## Result

z at the predicted centre (depth in brackets) and at −4.0. * marks z > 3, ** marks z > 7.1. "unmeas." means
err_total ≥ 0.12, where S₀ is too weak.

| Seed | Predicted | W = 0 pred / −4.0 | W = 5 pred / −4.0 | W = 10 pred / −4.0 |
|---|---|---|---|---|
| r309 | 4.03 | 3.9* / 4.5* | 9.4** / 9.4** | 7.6** / 7.8** |
| r310 | 4.03 | 3.0* / 2.7 | 6.5* / 5.6* | 6.8* / 6.3* |
| r312 | 4.05 | −2.0 / −0.4 | 4.9* / 3.3* | 4.4* / 3.3* |
| r315 | 4.05 | 0.1 / 1.1 | 7.0* / 6.5* | 2.6 / 1.3 |
| r317 | 4.03 | 0.8 / 0.7 | 2.1 / 1.2 | 2.2 / 2.2 |
| **r311** | **4.63** | −0.9 (−0.007) / 1.0 | 0.4 (+0.003) / 0.5 | 1.4 (+0.015) / −3.9 |
| **r314** | **4.57** | 0.3 (+0.004) / 2.8 | −0.1 (−0.006) / −1.6 | 1.7 (+0.091 ± 0.054) / 1.8 |
| **r318** | **7.35** | 1.9 (+0.070) / −0.8 | 1.9 (+0.102) / 0.1 | −0.9 (−0.050) / −0.1 |
| r313 | 13.99 | unmeas. / 0.6 | unmeas. / 0.6 | unmeas. / 0.6 |
| r316 | 13.67 | unmeas. / −0.7 | unmeas. / 1.0 | unmeas. / 2.9 |

Counts over 30 seed × W cases:

| Centre | z > 3 | z > 7.1 |
|---|---|---|
| predicted | 9 | 2 |
| −4.0 | 8 | 2 |
| predicted ± 1 MHz (60 cases) | 3 | 0 |
| −4.0 ± 1 MHz (60 cases) | 0 | 0 |
| scan, best in −4.0 ± 0.6 | 18 | 6 |
| scan around −2.0 (control) | 4 | 0 |
| scan around −6.0 (control) | 2 | 1 (r315 W = 5, z = 17.3) |

- **Displaced predictions: no dip at any of them.**
  - **r311 (4.63):** z −0.9, 0.4 and 1.4, with err_total ≈ 0.01, so this is a sharp miss, as E010 found.
  - **r314 (4.57):** z 0.3, −0.1 and 1.7, so **no dip at 4.57 by this statistic, in any W.** At W = 10 the depth
    is +0.091 ± 0.054.
    - E010 reported a 6σ dip here at W = 10. Its window is wider (±0.2 MHz) and its flanks lie 0.6 to 1.0 MHz
      away. It measures a broad low region around 4.6 to 4.8 MHz that the narrow E005 window does not resolve
      as a localized dip (see the figure).
    - So r314's displaced "success" depends on the statistic and does not hold with this one.
  - **r318 (7.35):** z 1.9, 1.9 and −0.9. Absent.
  - **r313, r316 (13.7 to 14.0):** not measurable; S₀ is too weak there.
- **Predicted ≈ 4.03 to 4.05: the test cannot separate the prediction from the drive frequency.** The two centres
  are 0.03 to 0.05 MHz apart, inside the ±0.10 MHz dip window, and give the same verdicts.
  - The predicted centre is slightly better in r312 (4.9 and 4.4 against 3.3 and 3.3) and r310. That fits a hole
    sitting just above 4.0 in |ω|.
- **Where the hole sits, from the scan.** Calibrated passes (z > 7.1):
  - r309 at −4.065 and −4.005;
  - r310 at −4.070 and −4.105;
  - r315 W = 5 at −4.025 (the spectrum that also fails the −6.0 control);
  - r311 W = 10 at **−3.52** (z = 8.8). This lies below ω_c, on the other side from the prediction of 4.63. It is
    a post hoc find inside a scan: the control scans give 1 calibrated pass in 60, so one such case is roughly
    the level expected by chance.
- **Look-elsewhere.** The scan multiplies the false-pass rate: 6 of 60 at z > 3 in the control scans, against
  0.08 per single centre. So the 18 of 30 nominal scan passes around −4.0 overstate the evidence. The calibrated
  passes around −4.0 (6 of 30, against 1 of 60 in the controls) are what stands.

## Figure

`autoresearch/figures/C3_hole_position_E005_statistic.png`: one panel per seed, S₁/S₀ for three W (0.05 MHz
boxcar, display only). The red band is the predicted dip window and the dotted line marks −4.0 MHz.

- r309 and r310: a clear dip at 4.0 to 4.1.
- r311: flat at the red band.
- r314: no localized dip at 4.57; only a broad low region at W = 10.
- r318: a broad depression from 5.5 to 7.3 MHz, with no dip at the band.
- r313 and r316: the spectra become noise above about 10 MHz, where S₀ vanishes.

## Verdict

**The hole sits at ω_c, not at the coupling-predicted displaced positions.**

- With the E005 statistic, all three measurable displaced predictions are absent in every W (r311, r314, r318).
- The E010 verdict "contradicted beyond the weakly coupled seeds" therefore stands, and becomes stronger: E010's
  one displaced success, r314 at W = 10, does not hold with a ±0.1 MHz window (z = 1.7).
- Where a hole is established (r309, r310), it is at |ω| = 4.00 to 4.11 MHz.
- This is consistent with a hole at the drive frequency, possibly displaced by up to about 0.1 MHz towards
  larger |ω|.
- With ω_c = 4.0 alone, the prediction and the drive frequency cannot be told apart for the five seeds predicted
  near 4.03 to 4.05. The sweep at 3.0 and 5.0 MHz (D1, F10) can tell them apart.
