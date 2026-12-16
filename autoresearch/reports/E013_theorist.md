# E013 (Theorist): amendment to the sweep prediction (E011) after E010

Written 2026-12-16, about 17:45, before any block A or D1 result exists locally. No sweep result is in this
file. E011 stays on file unchanged; this file says what of it I withdraw, keep or replace.

All numbers below that are called "reference" come from the **existing** ω_c = 4.0 MHz spectra
(`results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1`). Script: `E013_theorist_controls.py`, numbers:
`E013_theorist_controls.json`. No simulation.

## Why an amendment

E011 item 1 placed the hole at the configuration-shifted NV splitting (C3). E010 tested that on the two seeds
where the shift is large and the model had not been calibrated, with a rule on file first. Both failed
(r311: D = −0.06, +0.01, +0.01; r318: +0.03, +0.09, −0.04). So I no longer have a derived rule for where the
hole sits when a P1 is strongly coupled to the NV. What the 4.0 data do show is a dip at ω_c itself in the
five weakly coupled seeds.

Two readings are left, and the sweep can separate them:

- **Drive.** The hole follows ω_c in the weakly coupled seeds (309, 310, 312, 315, 317) and there is no
  localized hole in the others.
- **Shift.** The hole sits at the shifted splitting. In the weak seeds that is ω_c + 0.03 to 0.07, which
  cannot be told from ω_c. In the others it is displaced by 0.5 MHz or more.

**I now predict Drive.** I hold this at about 2 to 1, not more: r314 at W = 10 has a displaced dip at 4.0
that Drive does not explain (see item A4).

## The statistic (same as E010, no free choice)

Code: `spectra()` and `depth()` in `autoresearch/reports/E010_theorist_holes.py`, unchanged.

- Spectra: Hann window over τ′ = 0 to 200 μs, C conjugated on load, cooling side (ω < 0), |ω| grid of
  0.01 MHz, per initial state. S₀ = the existing Haar spectra of the same seed and initial states; S₁ = after
  one cycle at the stated ω_c.
- **Window** = centre ± 0.2 MHz. **Flanks** = 0.6 to 1.0 MHz from the centre, both sides.
- **D** = R(flanks) − R(window), R = (band sum of S₁ over the 50 inits) / (band sum of S₀).
- **σ** = paired bootstrap over the 50 inits, 400 resamples.
- **Controls** = the same D at centres 2.0, 2.5, …, 11.0 MHz on the same spectrum, leaving out centres within
  1.2 MHz of the test centre. **New in this file, fixed before any sweep data:** also leave out centres within
  1.2 MHz of the cooling frequency of that spectrum, so that a real hole does not enter its own controls.
- **Classes.** dip: D ≥ 0.05, D ≥ 3σ and D above the 90th percentile of the controls. absent: D < 2σ or D
  below the 75th percentile. unmeasurable: σ > 0.1. Otherwise inconclusive.
- **Centres are fixed here**, per item. None is tuned per seed after the data are seen.
- A known weakness, stated before the data: a flank that contains another hole lowers D. This affects centre
  4.0 in a spectrum cooled at 3.0 or 5.0 and the reverse. I therefore use only centres whose flanks are clear
  of ω_c, except where said.

The dynamite arm's own statistic (window ± 0.10, flanks ± [0.30, 0.60], centred at ω_c, fixed in `plan.md` at
17:35) is theirs and stands beside this one. My thresholds refer to the form above.

## Reference at ω_c = 4.0, centre 4.00 (existing data)

| seed | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 309 | +0.086 dip | +0.171 dip | +0.142 dip |
| 310 | +0.140 dip | +0.190 dip | +0.199 dip |
| 312 | +0.016 absent | +0.083 inconclusive | +0.166 dip |
| 315 | −0.013 absent | +0.154 dip | +0.057 absent |
| 317 | +0.063 inconclusive | +0.052 inconclusive | +0.116 inconclusive |
| mean of the five | +0.058 | +0.130 | +0.136 |

σ is 0.01 to 0.04 throughout. False-positive rate of the rule: the same five seeds at centres 3.0 and 5.0, where
they were not cooled, give 1 "dip" in 30 cases (r315, W = 10, centre 3.0: +0.061) and 1 "inconclusive".

## A. Hole in the bare spectrum (replaces E011 item 1 for 3.0 and 5.0 MHz)

### A1. Weak seeds, centre = ω_c (3.00 and 5.00). **Replaces P1a, first sentence.**

Prediction, for each of the two frequencies separately:

- **309 and 310, W = 5 and 10** (4 cases per frequency): D between +0.10 and +0.25, class "dip" in at least 3
  of the 4.
- **312, 315, 317, W = 5 and 10** (6 cases per frequency): D positive in at least 5 of the 6, between +0.03
  and +0.18; "dip" or "inconclusive" in at least 4 of the 6.
- **All five, W = 5 and 10 together** (10 cases per frequency): at least 4 "dip", at most 3 "absent", D
  positive in at least 8.
- **W = 0:** 309 and 310 show D between +0.05 and +0.17 and are not "absent" in at least 3 of the 4 cases
  (2 seeds × 2 frequencies). No call for 312, 315, 317 at W = 0.

Wrong if, at either frequency, the 10 cases at W = 5 and 10 hold 2 "dip" or fewer, or D is positive in fewer
than 6. Between that and the prediction: inconclusive.

### A2. The hole is where the bath was cooled, not elsewhere (new)

In the spectrum cooled at 3.0, evaluate the five weak seeds at centre 5.00; in the spectrum cooled at 5.0,
evaluate them at centre 3.00 (flanks clear of ω_c in both). Prediction: at most 1 "dip" among the 10 cases at
W = 5 and 10, each way. Wrong if 3 or more: then the rule finds dips where nothing was cooled, and A1 means
little.

### A3. Depth against frequency and against W. **Replaces P1c and P1d.**

- Depth (calibrated on 4.0): for 309 and 310 at W = 5 and 10, D at 3.0 and at 5.0 lies between 0.5 and 1.6
  times the same case's reference D at 4.0. I withdraw the direction "shallower at 3.0, deeper at 5.0": it was
  inside the error and came from the withdrawn model.
- W (calibrated on 4.0; this statistic, unlike N1's, does show a W dependence at 4.0): the mean D of the five
  weak seeds at W = 0 is 0.3 to 0.7 of the mean at W = 10; W = 5 and W = 10 agree within 30 %. Wrong if the
  W = 0 mean is as large as the W = 10 mean at both frequencies.

### A4. r314: the one observation that separates Drive from Shift. **Replaces the r314 row and its "wrong if".**

At 4.0, r314 at W = 10 has a dip that is displaced: D = +0.226 at centre 4.57 and +0.200 at 4.70, 6σ. At W = 0
and 5 it is not there (+0.02, +0.04). Shift put it at 4.57 and moves it to 3.71 at ω_c = 3.0 and to 5.47 at
ω_c = 5.0.

**The observation: r314, W = 10, cooled at 3.0 MHz, D at centre 3.71** (window 3.51–3.91, flanks 2.71–3.11
and 4.31–4.71), together with D at centre 4.70 in the same spectrum. Reference in the 4.0 spectrum:
D(3.71) = +0.007 (absent).

| outcome in the spectrum cooled at 3.0 | reading |
|---|---|
| "dip" at 3.71 | Shift. C3 is reinstated for seeds with one strong P1 and a narrow model profile. |
| not "dip" at 3.71, "dip" at 4.70 | The 4.70 feature belongs to the realization, not to the cooling frequency. The agreement at 4.0 was a coincidence. Drive. |
| neither | The 4.70 dip was made by cooling at 4.0 but does not follow the shift rule. Drive for position; the r314 dip stays unexplained. |

**My prediction: not "dip" at 3.71.** Odds about 2 to 1. Secondary, same seed and W, cooled at 5.0: not "dip"
at centre 5.47. That one is a weaker test, because the 4.0 spectrum already has D(5.47) = −0.291 there (a
bump); if D rises above +0.05 with 3σ it counts for Shift all the same. Position as a cross-check: the minimum
of S₁/S₀ smoothed over 0.2 MHz, searched from ω_c + 0.2 to ω_c + 1.3; Shift needs it within 0.25 MHz of 3.71
(or 5.47).

Stated before the data so that it is not a rescue later: if both 3.71 (at 3.0) and 5.47 (at 5.0) come out as
"dip", my prediction is wrong and Shift holds for r314. If exactly one does, inconclusive.

At centre ω_c itself r314 shows no dip at any W at either frequency (6 cases; reference at 4.0: absent,
absent, inconclusive). Wrong if 2 or more are "dip". **Kept from E011.**

### A5. r311, r313, r316, r318 at centre ω_c. **Kept, with the E010 statistic in place of the old depth rule.**

No "dip" at centre ω_c in any of the 24 cases (4 seeds × 3 W × 2 frequencies). Reference at 4.0: 0 "dip" and 1
"inconclusive" in 12. Wrong if 2 or more are "dip".

### A6. Displaced positions of 311, 318, 313, 316. **Withdrawn.**

- **r318:** I withdraw 6.85 (at 3.0) and 7.95 (at 5.0). Under Drive I predict no "dip" at centre 7.95 in the
  spectrum cooled at 5.0, at any W (reference at 4.0: −0.06, −0.10, −0.05). A "dip" there in 2 or more W
  counts for Shift. Centre 6.85 cannot be used: the 4.0 spectrum already has a "dip" there at W = 10
  (+0.115), so a dip at 6.85 after cooling at 3.0 proves nothing.
- **r311:** I withdraw "a broad depletion centred near 3.8 and 5.5". E011 already said there is no localized
  dip; that part stands, and A5 covers ω_c. The statistic cannot see a feature wider than about 1 MHz, so I
  make no claim about a broad one.
- **r313, r316:** the predicted positions (13 to 14 MHz) are where S₀ is too weak to measure. Withdrawn as
  untestable.

### A7. Width. **P1b withdrawn.**

"r309 wider at 3.0 than at 5.0, ratio about 1.3" came from the same profile model. Its positions failed
where they could be checked, so I do not stand behind its widths. No width prediction.

## B. What I keep unchanged from E011

- **Item 2, probe resonance (P2a to P2f), kept.** None of it uses the hole-position model. P2a already said
  the sharp probe resonance sits at Ω_d = Ω_c and does not move to a displaced hole frequency; that follows
  from burn and probe selecting the same configurations, and holds under Drive and under Shift. The plateau
  table (P2e) rests on the tilt formula, which K2 confirmed.
- **Item 3, diagonal against off-diagonal, kept.**
- **Item 4, bond-resolved energies (P4a to P4d), kept.**

## Summary of the changes

| E011 item | now | where |
|---|---|---|
| P1a weak seeds (dip between ω_c and ω_c + 0.12) | replaced: centre ω_c, counts and D ranges | A1 |
| P1a r314 (3.71 and 5.47 ± 0.15) | replaced: now predicted **not** to be there; made the separating test | A4 |
| P1a r311 broad depletion near 3.8 and 5.5 | withdrawn | A6 |
| P1a r313, r316, r318 nothing localized near ω_c | kept, new statistic | A5 |
| Position table rows 311, 313, 316, 318 | withdrawn | A6 |
| P1b width ratio | withdrawn | A7 |
| P1c depth | replaced: range kept, direction withdrawn | A3 |
| P1d no W dependence | replaced: W = 0 shallower in this statistic | A3 |
| new: hole only where cooled | added | A2 |
| Items 2, 3, 4 | kept | B |

## Limits

- Not blind to the 4.0 data: every reference number here is from spectra I have looked at, and A1 and A3 are
  calibrated on them. Blind only with respect to 3.0 and 5.0.
- The separating test rests on one seed at one W. Whatever it gives is one case.
- Ten seeds, five of them weak. "At least 4 of 10" style thresholds are coarse on purpose.
- Lowering exposure is a cost of this amendment: A6 and A7 withdraw statements that could have been tested.
  They are listed so that the withdrawal is on record before the data.
