# Findings

The claims we currently hold, each with the figure that is supposed to show it. This file changes only when an
experiment is logged as `keep` in `results.tsv`, or when an owner corrects its own claim.

How to read an entry:

- **Status** says who stands behind the claim and whether a second arm has checked it. Only the entries under
  "Established by this loop" at the end are `keep` (so far: K1 to K19), together with the E005 block under N1.
- **Owner** names the arm that produced the numbers, the experiments behind the entry, and the prediction
  that was on file first. Entries without this line belong to the arm named in their section heading. The
  Obsidian page of each agent is built from these lines.
- **Figure** is made by the owning arm from its data. A claim with "Figure: missing" has no visible evidence
  yet and cannot become `keep`.
- **Dispatcher's reading** is what the dispatcher sees when it looks at the figure with the claim next to it.
  Where the two do not match, it says so. It is a reading of a picture, not a new result.

Energies are NV energies in kHz unless a unit is given. Errors are the spread over Hamiltonians (sem over
seeds), not over initial states. m = number of resets. ω = √2·Ω in MHz.

Figures still missing: C5.

---

## Numerics (dynamite): one cooling cycle at L = 17

L = 17, r309–318 × i14–63, one cycle at ω_c = 4.0 MHz. Source for all:
`notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb` and its `_report.md`, sections 3.3 to 3.7;
figures from `report_figs/` there (made 2026-12-08 and 12-09). Owner's caveats: 10 realizations whose spread is
physical, so the means are not ensemble means; fits fail for r313 and r316; r318 shows an inverted dip.

### N1 = C1 · One cycle lowers the bare-bath spectrum near −4 MHz at every W

**Owner.** Numerics (dynamite); Theorist. Experiments: E005.

**Claim.** One cycle burns a hole in the bare-bath spectrum at every W, with no systematic W dependence. So the
existence of the hole is not evidence of localization. (N1 from dynamite and C1 from the Theorist are the same
data and the same numbers: one result, not two.)

**Numbers.** S₁/S₀ averaged over [−4.1, −3.9] MHz = 0.68–0.97 in 30 of 30 cases (10 realizations × 3 W). Mirror
band [+3.9, +4.1]: 1.03–1.35 in 29 of 30 (exception r314, W = 0: 0.985 ± 0.004). r309: 0.78 / 0.74 / 0.74 at
W = 0 / 5 / 10. Disorder average about 0.8 at −4.0 MHz for every W.

**Status.** Owner-confirmed (dynamite, Theorist). No second-arm check.

![N1 band-averaged S1/S0 per realization](figures/N1_band_ratios.png)

*Band-averaged S₁/S₀ per realization and W. Left two panels: the narrow bands at ∓4 MHz that the numbers above
come from. Right two: 1 MHz wide bands.*

![N1 S1/S0 near ±4 MHz per realization](figures/N1_hole_per_realization.png)

*Raw S₁/S₀ against ω for each realization; "cooling side" is ω < 0.*

**Dispatcher's reading.** The numbers are supported: every point in the left panel is below 1. But the word
"hole" is stronger than what the figures show.
- In the raw curves a dip localized at −4 MHz is clear only in r309 and r310. In r311, r314, r316 and r318 the
  ratio is below 1 across the whole window from −5 to −3 MHz, with no dip.
- The 1 MHz wide band gives almost the same ratios as the 0.2 MHz band (third panel against first).
- In the disorder average (figure under N2) S₁/S₀ is about 0.9 over all of ω < 0 and about 1.1 over ω > 0,
  with a dip to 0.8 at −4 on top.

So "below 1 in 30 of 30" measures mostly a broad shift of weight from negative to positive frequency. The
localized hole is the extra 0.1 on the disorder average, and visible in 2 of 10 realizations. Open for the
owner: the depth of the dip against its local baseline, per realization.

**Update, E005 part 1 (dynamite, 2026-12-16; provisional: numbers and a draft figure, no report yet).** Depth of
the dip = 1 − R(dip)/R(flanks), dip window −4.0 ± 0.10 MHz, flanks at ± 0.30 to 0.60 MHz from the centre,
windows written before the run; a dip counts above 3 bootstrap errors (over initial states only).

| Realization | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| r309 | 0.150 ± 0.033 * | 0.241 ± 0.026 * | 0.238 ± 0.029 * |
| r310 | 0.130 ± 0.049 | 0.198 ± 0.035 * | 0.251 ± 0.041 * |
| r312 | −0.017 ± 0.045 | 0.115 ± 0.034 * | 0.168 ± 0.052 * |
| r315 | 0.049 ± 0.044 | 0.126 ± 0.015 * | 0.074 ± 0.058 |
| r314 | 0.023 ± 0.007 * | −0.049 ± 0.033 | 0.078 ± 0.043 |
| r317 | 0.027 ± 0.038 | 0.047 ± 0.040 | 0.123 ± 0.052 |

No dip in r311, r313, r316, r318 (all within 3 errors, mostly within 1). False positives at the control
frequencies −2.0 and −6.0 MHz: 2 of 60, so the error bar is too small in places and 3 to 4 errors is weak.
Neither prediction on file is settled: the dispatcher read a dip in 2 seeds (r309, r310), the Theorist
predicted 5 (r309, r310, r312, r315, r317). r309 and r310 are clear; r312 is marginal (3.4 and 3.2 errors);
r315 passes at one W of three; r317 at none.

![N1_dip_vs_local_baseline](figures/N1_dip_vs_local_baseline.png)
*Raw S₁/S₀ near −4 MHz per realization with the dip window (dark) and the flanks (light). Draft by the owner:
the annotations overlap some curves.*

**Dispatcher's reading.** The table is what the figure shows for r309 and r310: a dip of 0.2 to 0.3 centred
at −4.0 to −4.1 MHz at every W, visible by eye (r310 at W = 0 is as clear to the eye as the starred ones, at
2.7 errors). For the other stars the figure does not show a dip. In r312 the curves are noisy with no feature
at −4.0, and the left flank is raised by peaks up to 1.4, so the positive depth comes from the baseline, not
from the dip window. In r315 at W = 5 the curve is a smooth trough 0.65 to 0.75 over the whole window, lowest
near −4.1; the star comes from a very small error bar on a shallow feature. In r314 at W = 0 the curve is flat
at 0.72 and 0.023 is a slope. So a localized hole at the cooling frequency is established in 2 of 10
realizations, and "hole in 30 of 30" should not be used. For the owner, when E005 resumes: an error bar that
includes the choice of flank, and a figure without the overlap.

**E005, final (dynamite, 2026-12-17, `keep`): a localized hole at −4.0 MHz is established in 2 of 10
realizations, r309 and r310.** Report `reports/E005_dynamite.md`, numbers `reports/E005_dip_numbers.json` and
`reports/E005_flank_numbers.json`, script `scripts/ar_E005_flank_spread.py`. Same windows as above; the error
now includes the choice of flank (9 flank choices), which adds little (median err_flank/err_boot = 0.24).

| Seed | W = 0 | W = 5 | W = 10 | verdict |
|---|---|---|---|---|
| r309 | 0.150 ± 0.033 (4.5) | 0.241 ± 0.026 (9.3) | 0.238 ± 0.030 (7.8) | established |
| r310 | 0.130 ± 0.050 (2.6) | 0.198 ± 0.037 (5.4) | 0.251 ± 0.041 (6.1) | established |
| r312 | −0.017 ± 0.046 (−0.4) | 0.115 ± 0.035 (3.2) | 0.168 ± 0.052 (3.2) | marginal |
| r315 | 0.049 ± 0.044 (1.1) | 0.126 ± 0.020 (6.5) | 0.074 ± 0.061 (1.2) | broad structure, not a hole |
| r317 | 0.027 ± 0.039 (0.7) | 0.047 ± 0.041 (1.2) | 0.123 ± 0.054 (2.3) | no dip |

Depth ± total error, z in brackets. Controls, where every pass is false: 0 of 30 at −2.0 MHz (z spread 1.07),
2 of 30 at −6.0 MHz (r317 at W = 0, z = 4.6; r315 at W = 5, z = 16; z spread 3.1). Over both, the z spread is
2.4 instead of 1, so the error bar misses per-seed spectral structure by that factor. With the threshold
calibrated on the controls (z > 7.1) only r309 at W = 5 and 10 passes. Two-sided mirror test at +4.0 MHz: a
peak (z < −3) in r309 and r310 at W = 5 and in r309, r312, r317 at W = 10. No dip in r313, r316, r318; r311 at
W = 10 has a negative depth (z = −3.8).

![N1_dip_vs_local_baseline_v2](figures/N1_dip_vs_local_baseline_v2.png)
*Top two rows: S₁/S₀ per seed for the three W, dip window dark, flanks light. Bottom: depth ± total error per
seed and W, filled above 3 errors.*

**Dispatcher's reading.** Supported, and the figure is now readable. r309 and r310 are the only panels where
all three curves fall together inside the dark band and come back on both sides (to about 0.6 to 0.7). r312
is noise of ±0.2 with a raised left flank and nothing one would call a dip by eye. r315 at W = 5 is one
smooth trough across the whole panel, lowest near −4.05; its tiny error bar is what gives z = 6.5. r311 and
r314 at W = 0 are smooth lines with no feature. So the count is 2, the Theorist's 5 on file is not supported
(its three negatives are), and "hole in 30 of 30" stays withdrawn. Two limits. The dispatcher's "2" was read
off the draft figure, so it was not a blind prediction; what makes this a `keep` is the control-calibrated
test, not that agreement. And r310 does not pass the calibrated threshold either (z = 6.1 against 7.1): it
is counted because the same dip is visible at all three W, which is a judgement by eye.

**Update 2026-12-17, first look at block D1 of the frequency sweep (dynamite, tier B step F8; provisional, not
a `keep`).** One cooling cycle at √2·Ω_c = 3.0 and 5.0 MHz (new, block D1) and 4.0 MHz (December), 10
realizations × 50 initial states, the hole statistic fixed in `plan.md` before the data were opened (the E005
windows, centred at −ω_c, significant = depth above 3 errors). Script `scripts/sweep_D1_first_look.py`, numbers
`reports/F8_D1_numbers.json`.

| W | holes at −ω_c, cooled at 3.0 / 4.0 / 5.0 (of 10) | the same spectra tested at the two other frequencies (of 60) |
|---|---|---|
| 0 | 2 / 2 / 1 | 1 |
| 5 | 5 / 4 / 3 | 3 |
| 10 | 5 / 3 / 2 | 1 |

Disorder average of S₁/S₀ in the dip window at −ω_c and +ω_c, for 3.0, 4.0, 5.0: W = 0: 0.97/1.03, 0.84/1.06,
0.89/1.11; W = 5: 0.95/1.05, 0.93/1.10, 0.88/1.12; W = 10: 0.93/1.04, 0.87/1.07, 0.84/1.07.

![F8_D1_first_look](figures/F8_D1_first_look.png)
*Disorder-averaged S₁/S₀ after one cooling cycle, one panel per W, one curve per cooling frequency; dotted
lines at ±ω_c.*

**Dispatcher's reading.** Two statements, and the figure supports only one of them.

- *The localized hole follows the cooling frequency: supported by the per-seed numbers, not by this figure.*
  27 of 90 tests at the cooled frequency pass, against 5 of 180 at the two frequencies where the same
  spectrum was not cooled. The seeds that pass at W = 5 and 10 are r309, r310, r312, r315, and r317 at 3.0
  only; at W = 0 it is r309 and r310 at 3.0, r309 and r314 at 4.0 (r310 at 2.7 errors), r315 alone at 5.0, so
  "the same seeds at all three frequencies" is loose at W = 0. The count falls with ω_c (5, 4, 3 and 5, 3, 2),
  but the error bars at −5.0 are about twice those at −3.0, so part of that is lost sensitivity. Five passes
  in 180 controls is far above the 0.2 expected for a 3-error cut: as in E005 the error bar is too small for
  some seeds (r314 and r311 have errors below 0.01 and pass or fail by 4 errors at frequencies that were not
  cooled).
- *The figure shows no hole that moves.* The three curves lie on top of each other in every panel: a smooth
  tilt, below 1 for ω < 0 and above 1 for ω > 0, the same for the three cooling frequencies within the noise.
  The only localized feature is the dip at −4 MHz of the 4.0 curve at W = 0. So the disorder-averaged change
  of the spectrum is a broad tilt that does not depend on where the NV was driven, and the numbers
  "0.97, 0.84, 0.89" are mostly the same tilt read at three different places. The statement "the ratio grows
  from 3.0 to 4.0–5.0" needs the control that is not in the file: the 3.0 spectrum read in the ±5.0 window,
  and the reverse.
- *Missed by the count:* the mirror test counts dips only. At +ω_c the same seeds show a **peak**: r309 at
  −4.0, −6.3, −10.1 errors (W = 0, 5, 10, cooled at 3.0), r310 at −3.0 to −6.3 errors. So the feature is
  antisymmetric, a dip at −ω_c and a bump at +ω_c, and "mirror: 0 to 1 of 10" hides it. A two-sided test
  belongs in F10.

**Added after E005 (2026-12-17).** The same statistic gives a z spread of 2.4 at control frequencies, so the
counts above are too generous. With z > 7.1 the passes at the cooled frequency are 6 of 90 (r309 at 3.0 for
W = 5 and 10 and at 4.0 for W = 5 and 10; r310 at 5.0 for W = 10; r315 at 4.0 for W = 5, which E005 reads as
broad structure) against 0 of 180 at the other frequencies. The hole still follows the cooling frequency,
but on this cut it is shown by r309 at 3.0 and 4.0 and by r310 at 5.0, not by five seeds.

**Corrected by E027 (Theorist, 2026-12-17; see C6).** Two points of the reading above do not hold as written.
The three averaged curves are not the same: above 3 MHz the tilt is ordered 3.0 < 4.0 < 5.0, as the energy
removed. And the smooth average is a mixture: at W = 10 five seeds carry a feature at ±ω_c that moves with
the cooling frequency, and four carry a broad tilt that does not. The dip at −4 MHz at W = 0 is partly a
seed-weighting effect.

**After E031 (2026-12-17; see C6).** The calibrated on/off test did not decide between 2 and 5 seeds as
pre-registered (its error model fails on a heavy-tailed null). Post hoc, at W = 10 the five seeds 309, 310,
312, 315, 317 lie above every null value at all three cooling frequencies. The count of 2 above belongs to
the dip-against-flanks test, which is less sensitive. The headline of N1 is left as it is until the rule,
fixed beforehand, is counted on D2.

A figure with one panel per seed (the five seeds, three cooling frequencies) is what would show the moving
hole; requested for F10. The comparison with the predictions on file (`reports/E011_theorist.md`,
`reports/E013_theorist.md`) is made at F10, not here.

### N2 · Mean T₋/T₊ on resonance against W

**Claim.** The mean ±X probe ratio at ω_d = 4.0 MHz is largest at W = 10, but that mean is dominated by five
realizations and differs from the W = 0 mean by only 1.1 σ. The W dependence is carried by N3, not by this
mean.

**Numbers.** T₋/T₊ at 4.0 MHz, mean over realizations: 2.94 ± 0.57 (W = 0), 2.62 ± 0.46 (W = 5), 8.18 ± 4.7
(W = 10). Wings at 3.5 / 4.5 MHz: 2.05 / 2.78, 1.64 / 1.93, 1.59 / 1.67.

**Status.** Owner-confirmed (dynamite). No second-arm check.

![N2 and N4 disorder average](figures/N2_N4_disorder_average.png)

*Top: disorder-averaged spectra before and after one cycle. Middle: their ratio. Bottom: probe ratio T₋/T₊
(dots) and spectral ratio S̄₁(+)/S̄₁(−) (lines) on the coarse grid (left) and the fine grid (centre), and one
against the other (right).*

**Dispatcher's reading.** Supported: bottom centre shows the W = 10 mean reaching about 8 at 4.0 MHz with a
large error bar, and W = 0 and 5 near 2 to 3.

**Revised by E041 and E044 (2026-12-17; see N3 and K9).** The fitted means above mix plateau and tail. In
fit-free form the mean tail ratio at 4.0 MHz is 2.15 ± 0.08, 1.70 ± 0.02, 1.80 ± 0.06 at W = 0, 5, 10 (150
realizations): it does not grow with W. What changes is the level away from resonance, which falls from
about 2 to 1.15.

### N3 · The sharp probe resonance grows with W

**Claim.** After one cycle the ±X probe ratio has a sharp resonance at ω_d = ω_c that is absent at W = 0, weak
at W = 5 and sharp at W = 10.

**Numbers.** Contrast (on resonance over baseline) ≤ 1.7 at W = 0, no peak. 2.5–2.6 with FWHM 0.04 MHz in 2 of 8
fittable realizations at W = 5. 4.5–10 with FWHM 0.025–0.036 MHz (upper bounds, grid-limited) in 5 of 8 at
W = 10.

**Status.** Owner-confirmed (dynamite). No second-arm check.

![N3 fine probe scan per realization](figures/N3_fine_probe_per_realization.png)

*Rows 1 and 3: probe T₋/T₊ against probe frequency per realization. Rows 2 and 4: the spectral ratio
S₁(+ω)/S₁(−ω) of the same realization.*

![N3 fine probe summary](figures/N3_fine_probe_summary.png)

*Left: T₋/T₊ at 4.0 MHz against W per realization. Centre: the contrast. Right: probe ratio against spectral
ratio, all points.*

**Dispatcher's reading.** Supported. Centre panel: five realizations (r309, r310, r312, r315, r317) reach 4.5 to
10 at W = 10; r309 and r310 are at about 2.5 at W = 5; nothing above 1.7 at W = 0. The peaks are visible in the
raw scans. Three realizations (r311, r314, r318) show no peak or an inverted one, and r313 and r316 have empty
panels, so this is 5 of 10 realizations.

**Revised by E041 (Numerics (dynamite), 2026-12-17): fit-free, the resonance is real and in the tail, but
its size is 1.35 to 1.57, not 4.5 to 10.** The dispatcher's prediction was on file first (queue.md, commit
91f28d2) and fails as written, so the ledger entry is `discard`; what the data show is recorded here as the
owner's revision of N3.

- *Definitions (those of E007, fixed in the script before any value per frequency):* x(t) = E_NV(t)/E_NV(0)
  averaged over the 50 initial states; plateau c = x(2 μs); tail rate κ = −ln[x(200)/x(4)]/196 μs; tail ratio
  κ₊/κ₋ (the analogue of T₋/T₊); contrast K = tail ratio at 4.0 MHz over the median of the 8 points at least
  0.06 MHz away. Error: the spread of ln K when each off-resonance point is treated as the resonance, 0.173 /
  0.070 / 0.075 at W = 0 / 5 / 10 (the bootstrap over initial states is 7 times too small, as in E005 and
  E031).
- *Plateau:* c₋/c₊ on resonance equals its off-resonance value within 0.007 in every seed and at every W.
  There is no resonance in the plateau.
- *Tail, W = 10:* K = 1.57, 1.54, 1.46, 1.35, 1.43 for r309, r310, r312, r315, r317 (4.0 to 6.0 errors), and
  1.45 for r318 (4.9 errors); r311 1.29 (3.4), r314 1.24 (2.9). *W = 5:* r309 1.37 and r310 1.36 (4.4 to 4.5
  errors); r318 1.27 (3.4). *W = 0:* 1.24 to 1.25 in r309, r310, r318, which is 1.3 errors with the spread
  above and about 4.5 with the robust spread (0.048); the spread at W = 0 is inflated by r313 and r316.
- *Where the 4.5 to 10 came from:* the stretched exponential has no plateau; forced on a curve with one, it
  turns a change of 1.5 in the tail rate into a change of 4.5 to 10 in the fitted time.
- *r313 and r316 (empty panels above):* after a −X reset the NV energy rises over the tail (x(200)/x(4) =
  1.01 to 1.08), so there is no decay rate and no ratio. The spikes in their panels below are κ₋ passing
  through zero.
- *N2 in the same form* (mean tail ratio of the 8 seeds with a defined tail, at 3.5 / 4.0 / 4.5 MHz):
  W = 0: 1.97 / 2.02 / 1.66; W = 5: 1.31 / 1.62 / 1.29; W = 10: 1.10 / 1.62 / 1.09. The value on resonance
  does not grow with W. The wings fall towards 1.
- *Data caveat:* at W = 10 the files are averaged over the initial states (July GPU run), and the −X run at
  exactly 4.0 MHz comes from the July coarse probe; its +X twin equals the fine-scan +X to 7.5e-15.

![N3_tail_ratio_fine_scan](figures/N3_tail_ratio_fine_scan.png)
*Per realization (columns) and W (rows): tail ratio κ₊/κ₋ (red) and plateau ratio c₋/c₊ (blue) against the
probe frequency, log scale. Crosses at the bottom: tail rate undefined.*

**Dispatcher's reading.**
- *The blue curves are flat in every panel; the red curves carry a small peak at 4.0 MHz in most of them.*
  That part of the prediction held: the resonance is a property of the slow tail.
- *My prediction failed on all three numbered clauses.* (i) The plateau ratio is not 1 in the strongly
  tilted seeds: 1.2 in r311 at every W, 1.30 in r314 at W = 0, 1.13 in r318. I had taken K2's c₋/c₊ = 1 as
  exact; it is not. It is flat in frequency, which is what matters here. (ii), (iii) No seed reaches a
  contrast of 2, let alone 3. I had carried the fitted sizes of N3 over to the tail.
- *The claim of N3 changes in two ways.* The size: a factor 1.4 to 1.6 in the tail rate, at 4 to 6 errors,
  not "4.5 to 10". And "absent at W = 0" does not hold as written: the peak is visible in the top row in
  r309, r310 and r318 (and in r311, r315 more weakly); whether it passes depends on which spread is used.
- *What grows with W is the contrast, not the peak.* Top row: the red curves sit at 1.2 to 4 across the
  whole scan. Bottom row: they sit at 1.0 to 1.2 and rise only at 4.0 MHz. At W = 0 one cycle changes the
  probe asymmetry over the whole ±0.5 MHz window; at W = 10 only on resonance. For the target question
  this is the cleanest statement so far from the probe side, and it agrees in direction with C6. The scan
  is only 1 MHz wide.
- *r318 does not fit the two groups of C6.* It is in the broad group there, and here its peak is as large as
  the five at every W. With r311 at 3.4 errors, the tail resonance does not separate the groups. My remark
  under C6 that N3 and E031 pick the same five seeds holds for the fitted contrast only.
- *What inherits the fitted times:* C2 (golden rule against T₋/T₊), C5 (the sharp resonance and the frozen
  field), N4. Sent to the Theorist for a second look (E043).

Report `reports/E041_dynamite.md`, numbers `reports/E041_numbers.json`, script
`scripts/ar_E041_tail_ratio_fine_scan.py`.

### N4 · The spectrum at the probe frequency does not explain the resonance

**Claim.** The spectral ratio S₁(+)/S₁(−) at 4.0 MHz does not change with W, while the probe ratio does.

**Numbers.** S₁(+)/S₁(−) at 4.0 MHz, disorder average: 1.30, 1.30, 1.31 for W = 0, 5, 10 (no error bar in the
report).

**Status.** Owner-confirmed (dynamite). No second-arm check. No error bar.

**Figure.** Bottom row of the figure under N2 (lines flat near 1.3; dots peak at 4.0 for W = 10), and rows 2
and 4 of the first figure under N3.

**Dispatcher's reading.** Supported for the disorder average. Per realization it is less clean: in r309 and
r310 the spectral ratio does have a bump of 2 to 3.5 near 4.0–4.1 MHz, at every W.

**Restricted by its owner (E048, 2026-12-17), after the Theorist's re-reading (E043).** New wording by the
owner: "In strongly tilted realizations (311, 314, 318) the bare spectrum at ±ω_d has no peak at the cooling
frequency, while the tail ratio does; in weakly tilted ones the per-seed spectrum accounts for the peak." The
arm's own numbers agree with the Theorist's within 0.04 in every cell (W = 10: 1.30 to 1.77 in the five,
0.96 to 0.98 in the three). The Theorist's reason for the three is untested. The re-reading: N4 is a statement about
a ±0.10 MHz band of the disorder-summed spectrum, and that ratio is flat (recomputed 1.26, 1.19, 1.20). Per
seed and at the single probe frequency it reads differently. Contrast of the spectral ratio (4.0 MHz over the
mean of 3.5 and 4.5) next to the tail contrast of E041, at W = 10: r309 1.78 / 1.57, r310 1.57 / 1.54, r312
1.33 / 1.46, r315 1.30 / 1.35, r317 1.51 / 1.43; r311 0.98 / 1.29, r314 0.97 / 1.24, r318 0.95 / 1.45. In the
five weak-tilt seeds the bare spectrum has the peak, of the right size; in the three tilted seeds it has none
and the probe does. So N4 holds for the tilted seeds only. The Theorist's explanation for those: the slice
sits at the tilted splitting √(ω_c² + 4b²), not at ω_c, in the bare spectrum, and a probing NV with the same
tilt meets it when ω_d = ω_c (see C6).

### N5 · Method checks

**Claim.** Two separate checks. (i) The autocorrelation computed from a saved state equals the in-run snapshot,
at L = 9 and, since plan step F5 (2026-12-16), at L = 17. (ii) CPU reproduces the July GPU probe run.

**Numbers.** (i) max |ΔC| = 0 at L = 9 (`tests/freq_sweep_local_check.py`, 2026-12-16); at L = 17, W = 10,
r309, 5 initial states, 200 μs: max |ΔC| = 7.4e-11 against |C| of about 0.15 (array 2979575). (ii)
Init-averaged NV energy of the probe run, W = 10, r309, L = 17: relative agreement 1e-8.

![N5_method_checks](figures/N5_method_checks.png)
*Left: C(t′) from the in-run snapshot and from the saved state, real and imaginary part, r309, i14. Right:
|ΔC| between the two paths for 5 initial states, with |C| and the difference between the Haar and the cooled
correlator for scale. Script `scripts/ar_N5_method_check_figure.py`.*

**Dispatcher's reading.** Check (i) is supported: the two paths differ by 1e-12 to 1e-10 over the full 200 μs,
flat in time, seven orders below the change that cooling makes to the correlator (dotted, about 1e-3). One
realization and one W. Check (ii) has no figure: the owner has not located the July GPU data, so the 1e-8 is
still a number without evidence here.

**Check (ii) now has its evidence (E050, 2026-12-17).** CPU run
`results/detect_cycle1_W10_Omega2.828_reset{p,m}X_val` (2026-12-08, 50 per-init files) against the GPU file
`prod_reset_L17_Omega2.828_W10_reset{p,m}X/r309.h5` (the "July" run; the file is dated 2026-05-26).
Init-averaged NV energy over the 101 time points, relative to its value at t = 0: +X max 5.4e-11, rms
2.1e-11; −X max 3.6e-11, rms 1.6e-11. The "1e-8" above is the worst observable (P1–P1 energy, 1.03e-8), not
the NV energy. The total energy differs only by the P1 on-site term that the CPU run adds (5e-10 after
subtracting it). The pair that E041 found equal to 7.5e-15 (fine-scan +X against coarse +X) is GPU against
GPU: the same file for r309, byte-identical in 5 of 10 seeds.

![N5_cpu_gpu_check](figures/N5_cpu_gpu_check.png)
*(a) Init-averaged NV energy after one cycle, +X and −X probe, GPU (lines) and CPU (points). (b) Their
relative difference.*

**Dispatcher's reading.** (a): points on lines for both probes over the full 200 μs. (b): the difference
stays between 1e-13 and 1e-10, flat in time, no drift. One realization, one W, the probe step only. The
splitting between the two curves in (a), 0.83 against 0.75 at 200 μs, is the probe asymmetry that K9 is
about; it is seven orders above the CPU–GPU difference.

**Status.** Owner-confirmed (dynamite). Figures for (i) and (ii). Report `reports/E050_dynamite.md`.

### N6 · A reused reset draw biases chained cycles from cycle 3 on

**Claim.** With the reset draw reused in every cycle, chained cycles are biased from cycle 3 on; the 1 → 2
boundary is clean. Runs with a single reset are unaffected, which covers N1 to N5 and every run of the
frequency-sweep plan.

**Numbers.** Reused draw, `traj_conv_cycle3`: P1-sector jumps across the reset of up to 127 σ (r313 flip-flop);
corr(per-trajectory jump, reused draw) ≈ 0.6. Distinct draw per cycle (`reset_seed_offset` 30000): every P1
observable continuous within 2.5 σ.

**Status.** Owner-confirmed (dynamite), from its notes of 2026-08-19, not re-run. Notebook
`notebooks/analysis/MBC_reset/traj_conv_cycles.ipynb`. Figure: added by E039, below.

**Added by E034 (Numerics (dynamite), 2026-12-17): what the reused draw does to the outcome histories.**
Observation by the owner on existing data (traj_conv, block 1, 500 trajectories per seed); no prediction was
on file, so this is not a `keep`. Cycle 3 exists twice on the same cycle 2 states, once with the reused draw
(offset 0) and once with a fresh one (offset 30 000).

| Seed | Draw | (+, +) | (+, −) | (−, +) | (−, −) |
|---|---|---|---|---|---|
| r312 | reused | 63 | **0** | **0** | 437 |
| r312 | fresh | 8 | 55 | 39 | 398 |
| r312 | Born, of 500 | 9.6 | 53.4 | 52.0 | 385.0 |
| r313 | reused | 211 | **0** | **0** | 289 |
| r313 | fresh | 118 | 93 | 110 | 179 |
| r313 | Born, of 500 | 114.7 | 96.3 | 117.4 | 171.6 |

- *With the reused draw the mixed histories do not exist:* 0 of 500 in both seeds, against 105 and 214
  expected. The all-plus history gets 6.6 times (r312) and 1.8 times (r313) its Born weight.
- *Mechanism, measured:* the probability of + at the next reset steps towards the last outcome (r312: 0.150,
  then 0.152 after + and 0.119 after −; r313: 0.474, then 0.544 and 0.406), and the step is 20 to 70 times
  the spread of that probability between trajectories (about 0.001). The same uniform number u then gives
  the same outcome again.
- *Inference for cycles 4 and later (not measured):* the production `cool_cycle` chains hold only the two
  constant histories, with the all-plus history weighted by P₊ of the first reset instead of the Born
  product (r312 at cycle 5: 0.15 against about 5e-4). Their init-averaged curves from cycle 3 on are a
  mixture of two locked histories with the wrong weights. Cycle 2 is clean.
- *The outcomes are correlated:* a + makes the next + more likely by 0.07 (r313). That is a property of the
  physics, not of the draw, and it is the outcome memory of K8 seen in the probabilities.

![N6_reused_draw_histories](figures/N6_reused_draw_histories.png)
*Top: fraction of the 500 trajectories in each history of resets 2 and 3, reused draw, fresh draw and Born.
Bottom: probability of + at reset 3 per trajectory against its draw u, coloured by the outcome of reset 2;
dotted: mean probability at reset 2; dashed: the diagonal, above which the same u gives + again.*

**Dispatcher's reading.**
- *Top: the red bars exist only at (+, +) and (−, −).* Blue and grey agree in every history; red is 6.6
  times (r312) and 1.8 times (r313) the grey bar at (+, +).
- *Bottom: the mechanism is visible.* Every red point lies above the diagonal and every blue point below
  it; the two bands are flat and separated by 0.033 (r312) and 0.14 (r313), their thickness is about 0.002.
  A reused u cannot cross the gap. Only trajectories with u inside a band of that width around the dotted
  line could flip, and the bands step away from it.
- *The low + counts I flagged are settled (E039).* The outcome rebuild is exact: 0 mislabelled trajectories
  of 2000 at reset 2 (the s(T) groups are 27 and 469 kHz apart at a spread of 5 and 15), and the code lines
  agree (commit 92dbfbf, `dynamite_simulation.py` 498 to 510, checked by me). The deficit belongs to one set
  of 500 uniform numbers (block 1, offset 0: 63 below 0.15 where 75 are expected, KS p = 0.016, 0.064 after
  the four sets looked at); both seeds share that set, so my 2.8 errors counted one fluctuation twice.
  Block 2 gives 75 against 75.0 and 250 against 236.9.
- *What inherits it:* nothing in the Born-weighted numbers (E030). Unweighted sampled means of block 1
  under-represent + by 63 against 75 (r312) and 211 against 237 (r313).
- *Not a `keep`:* one arm, no prediction on file. The claim itself needs no statistics (0 of 500 against
  105 and 214).

Reports `reports/E034_dynamite.md`, `reports/E039_dynamite.md`; scripts
`scripts/ar_E034_reused_draw_histories.py`, `scripts/ar_E039_plus_count_check.py`.

---

## Theorist: readings of the same L = 17 data

Source: the same notebook, plus the Theorist's own arithmetic of 2026-12-08 on its printed tables (scripts lost,
numbers can be recomputed). The Theorist's view of the data ends 2026-12-08. C1 is merged into N1 above.

### C2 · The golden rule from the bare spectrum fails at W = 10

**Claim.** The lowest-order golden rule, T₋/T₊ = S₁(+)/S₁(−), works at W = 0 and 5 and fails at W = 10.

**Numbers.** (T₋/T₊) / (S₁(+)/S₁(−)) at 4.0 MHz: median 1.37 / 1.46 / 3.74, range 0.7–2.5 / 0.9–2.4 / 1.8–8.5
(8 realizations; W = 0 and 5 from the coarse probe grid).

**Status.** Owner-confirmed (Theorist). No second-arm check.

![C2 T-/T+ against spectral asymmetry at W = 10](figures/C2_Tratio_vs_asym_W10.png)

*W = 10 only. Left: probe ratio against spectral ratio at the same frequency, one point per realization and
probe frequency; dashed line is the golden rule y = x. Right: both ratios against frequency near 4.0 MHz.*

**Dispatcher's reading.** Supported at W = 10: nearly every point is above y = x, by up to a factor of 10. This
figure does not show W = 0 and 5. For those, the right panel of the second figure under N3 shows the W = 0 and 5
points also sitting above y = x, by less. A figure of the ratio itself per W is missing.

**Withdrawn by its owner (E043, Theorist, 2026-12-17).** The failure at W = 10 was the fitted T₋/T₊. With the
fit-free tail ratio of E041 and the spectral ratio of each seed at the single probe frequency, tail ratio
over S₁(+ω)/S₁(−ω) at 4.0 MHz has a median of 1.04 at W = 10 (range 0.89 to 1.31, 8 seeds), 1.06 at W = 5 and
1.34 at W = 0 (up to 2.45); it was 3.74 at W = 10 with the fitted times. Seed mean on resonance, tail against
spectrum: 1.62 against 1.52 (W = 10), 1.62 against 1.48 (W = 5), 2.02 against 1.35 (W = 0). So the golden rule
from the bare spectrum now gives the on-resonance value at W = 5 and 10, and falls short at W = 0. Post hoc,
from the Theorist's own script on the stored correlators; the noise of a single-seed spectral ratio is 0.06 to
0.08. **Reproduced by the dynamite arm with its own script and estimator (E048):** median 1.34 / 1.06 / 1.04
at W = 0 / 5 / 10 with a Blackman and with a Hann window; null rms of the spectral ratio 0.088 / 0.065 / 0.066.
One correction: off resonance at W = 10 the range is 0.69 to 1.19 (median 0.92), not 0.76 to 1.06. Both
computations are post hoc on the same data; the blind test is the same comparison at the cooling frequencies
3.0 and 5.0 MHz, whose probe scans (block C) nobody has opened (E049, prediction requested). Not explained:
at W = 0 the tilted seeds have a tail asymmetry 1.4 to 2.4 times the spectral ratio (r311: 2.40 against
1.17). About a third of the lopsidedness noted below is shared with the uncooled spectra of the same seeds
(1.04 at 3.5 MHz, 0.96 at 4.5 MHz); the rest, 0.16 against a null spread of 0.09, remains. Figure under K9,
panel (b). Unexplained by its author: at
W = 10 the spectral ratio of the weak-tilt seeds is 1.13 to 1.29 at 3.5 MHz and below 1 at 4.5 MHz in 4 of 5,
while the tail ratio reads 1.03 to 1.08 at both. Report `reports/E043_theorist.md`.

### C3 · The NV splitting depends on the P1 configuration

**Owner.** Theorist; Numerics (dynamite). Experiments: E010, E026.

**Claim.** With the NV–P1 Ising term kept, ω_NV(b) = 2√(Ω²/2 + b²), b = Σᵢ (J₀ᵢ/4)·sᵢ per P1 z-configuration.
The bare S(ω) neglects this. The formula is exact for static b. That it causes the gap in C2 is a
**hypothesis**.

**Numbers.** Median ω_NV: 4.05 (r309), 4.12 (r310), 5.1 to 16.7 MHz for r311, r314, r318, r316, r313. Support: in
r309 and r310 the deepest 0.06 MHz bin of S₁/S₀ is at 4.03 or 4.09 in 6 of 6 cases, never below 4.0 (at the
resolution limit). Not supported in r313, r316 (no hole at 12–17 MHz).

**Status.** The formula stands (exact for static b; K2 rests on it and holds). **As a rule for where the hole
sits, C3 is contradicted beyond the weakly coupled seeds (E010, 2026-12-16, `keep` as a failed prediction).**

**Test (E010, Theorist).** Two seeds whose predicted position lies outside the window the model was
calibrated on: r311 at 4.63 MHz and r318 at 7.35 MHz. Window, flanks, thresholds and the verdict rule were
committed before the spectra were opened at these positions (commit 942021a). Depth D = S₁/S₀ of the flanks
minus S₁/S₀ of the window; error from a paired bootstrap over 50 initial states.

| Seed | Predicted | D at W = 0 | W = 5 | W = 10 | σ | Verdict |
|---|---|---|---|---|---|---|
| r311 | 4.63 MHz | −0.064 | +0.008 | +0.008 | 0.006 | absent in all three (predicted: dip of 0.05 to 0.15 in at least two) |
| r318 | 7.35 MHz | +0.029 | +0.088 | −0.037 | 0.030 to 0.033 | absent, inconclusive (2.96σ), absent (predicted: dip at W = 10) |

By the rule on file, "contradicted" needs both seeds absent at W = 10 with σ below 0.05: met. Over all ten
seeds: 8 dips in 30 seed × W cases, 7 of them within 0.1 MHz of ω_c = 4.0 MHz, where a hole at the drive
frequency and a hole at the shifted splitting cannot be told apart. The only displaced dip is r314 at W = 10
(D = +0.23, 6σ, minimum at 4.70 against 4.57 predicted), on a seed used for calibration.

Limits, from the owner: not blind (a coarse search on 2026-12-08 had pointed near 4.63 for one r311 case);
the statistic cancels any feature wider than about 1 MHz; the analysis is the Theorist's own script on the
dynamite arm's spectra, to be repeated with the arm's E005 statistic when its tier A work resumes.

![C3_predicted_hole_positions](figures/C3_predicted_hole_positions.png)
*S₁/S₀ on the cooling side for the ten realizations, three W. Red: predicted position and test window; grey:
flanks; grey dashed line: ω_c = 4.0 MHz; triangles: smoothed minimum within ± 0.6 MHz.*

**Dispatcher's reading.** The figure supports the verdict.
- r311: the three curves are flat at 0.88 to 0.95 through the red window; at W = 0 the window is higher than
  its flanks. No dip.
- r318: no dip centred at 7.35 at W = 10. What is there is a broad depression (0.7 to 0.9) from 5.5 to 7.4 MHz
  that ends in a rise near 7.5, in all three W. The owner reports this as seen afterwards, not as a success.
- r309 and r310: a narrow dip to 0.65 to 0.75 at 4.0 to 4.1 MHz at every W, the clearest features in the
  figure. This agrees with E005 part 1 under N1, which used a different statistic.
- r314 at W = 10: the curve falls from 0.95 at 4.0 to 0.68 at 4.7 and rises to 1.2 by 5.5. It reads as much
  as an edge as a dip; one case in three W.
- r313 and r316: above 10 MHz the ratio is noise (S₀ too weak); nothing can be said there.

What is left of C3 as an explanation: the hole is seen at the cooling frequency in the seeds whose NV is
weakly coupled, and not at the shifted frequency in the seeds that are strongly coupled. Whether the hole
follows ω_c is what the frequency sweep tests.

**E026 (dynamite, 2026-12-17, `keep`): the second arm, with its own statistic, finds no hole at any displaced
position.** December data at 4.0 MHz, the E005 depth (dip ± 0.10 MHz against flanks at 0.30 to 0.60 MHz,
error with the flank choice), centred at the position the couplings predict and at −4.0. Report
`reports/E026_dynamite.md`, numbers `reports/E026_numbers.json`, script
`scripts/ar_E026_predicted_hole_positions.py`.

| Seed | predicted \|ω\| (MHz) | z at the predicted centre, W = 0 / 5 / 10 | z at −4.0, W = 0 / 5 / 10 |
|---|---|---|---|
| r311 | 4.63 | −0.9 / 0.4 / 1.4 | 1.0 / 0.5 / −3.9 |
| r314 | 4.57 | 0.3 / −0.1 / 1.7 | 2.8 / −1.6 / 1.8 |
| r318 | 7.35 | 1.9 / 1.9 / −0.9 | −0.8 / 0.1 / −0.1 |
| r309 | 4.03 | 3.9 / 9.4 / 7.6 | 4.5 / 9.4 / 7.8 |
| r310 | 4.03 | 3.0 / 6.5 / 6.8 | 2.7 / 5.6 / 6.3 |
| r312 | 4.05 | −2.0 / 4.9 / 4.4 | −0.4 / 3.3 / 3.3 |

r313 and r316 (predicted near 13.7 to 14.0 MHz) cannot be measured, S₀ is too weak there. Controls: the
centres shifted by ±1 MHz give 3 of 60 above 3 errors for the predicted centres and 0 of 60 for −4.0; none
of 120 above the calibrated cut of 7.1. A scan for the best centre within −4.0 ± 0.6 MHz gives 6 of 30 above
7.1 against 1 of 60 in the same scan around −2.0 and −6.0: r309 at 4.005 and 4.065, r310 at 4.070 and 4.105,
r315 at 4.025 (the spectrum that also passes at −6.0), and r311 at 3.52 for W = 10, which is at the level the
controls give by chance. **The 6-error dip of r314 at W = 10 in E010 does not hold with the narrower window**
(depth 0.091 ± 0.054): E010's ±0.2 MHz window with flanks 0.6 to 1.0 MHz away picked up a broad low region.

![C3_hole_position_E005_statistic](figures/C3_hole_position_E005_statistic.png)
*S₁/S₀ per seed for the three W (0.05 MHz boxcar, display only). Red band: the predicted dip window. Dotted
line: −4.0 MHz.*

**Dispatcher's reading.** Supported, with one thing the statistic cannot see. r311: flat through the red
band. r314: nothing localized in the band; at W = 10 a low stretch of 0.6 to 0.75 from −4.9 to −4.5 that is
wider than the band. r309 and r310: the dip, with band and dotted line on top of each other, so at 4.0 MHz
alone the prediction and the drive frequency are the same statement for the five weak seeds; cooling at 3.0
and 5.0 (block D1) separates them. **r318 is not a plain miss:** in all three W the curve steps down from
about 1.05 to about 0.75 right at the red band and stays low from −7.3 to about −5. That is an edge at the
predicted frequency, not a dip, and a dip-against-flanks statistic returns zero for an edge by construction.
So "absent at r318" holds for a localized hole, and the figure raises a different question: whether the
strongly coupled seeds lose weight over a band that ends at the predicted splitting. Passed to the Theorist.
r313 and r316 are noise beyond 10 MHz, as the owner says. With E010 and E026 together, C3 as a rule for the
position of a *localized* hole is contradicted by both arms.

**E028 part 1 (dynamite, 2026-12-17, an observation in one seed, not a `keep`): r318 has an edge at its
predicted splitting.** Edge statistic: step = 1 − R(inside)/R(outside), inside = the 0.6 MHz next to the
predicted position on the side of −ω_c, outside = the 0.6 MHz beyond it; error from the bootstrap over
initial states and from three widths. Controls fixed before the run (the same seeds shifted by ±1 and ±2 MHz,
and −7.35 MHz in the nine other seeds): 62 measurable, z spread 1.48, largest +3.3. Report
`reports/E028_dynamite.md`, numbers `reports/E028_numbers.json`, script `scripts/ar_E028_edge_statistic.py`.

| Seed | predicted position | step ± err (z), W = 0 | W = 5 | W = 10 |
|---|---|---|---|---|
| r318 | −7.35 | +0.091 ± 0.033 (2.7) | +0.156 ± 0.038 (4.1) | +0.228 ± 0.036 (6.4) |
| r311 | −4.63 | −0.063 ± 0.006 (−11.4) | −0.016 ± 0.006 (−2.6) | −0.005 ± 0.009 (−0.5) |
| r314 | −4.57 | −0.063 ± 0.012 (−5.4) | +0.003 ± 0.033 (0.1) | +0.006 ± 0.067 (0.1) |

r313 and r316 cannot be measured. For r318 the W = 5 and W = 10 values lie above all 62 controls; divided by
the control spread they are 2.8 and 4.3.

![C3_edge_statistic](figures/C3_edge_statistic.png)
*S₁/S₀ for r318, r311, r314 from beyond the predicted position to −3 MHz, three W (0.1 MHz boxcar, display
only). Red: inside window; grey: outside window; red line: predicted position; dotted: −4.0 MHz.*

**Dispatcher's reading.** The r318 panel shows it: the three curves are near 1 in the grey window and fall
to 0.65 to 0.85 within about 0.1 MHz of the red line, then stay low to about −5 MHz and come back slowly
towards −4. In r311 and r314 nothing happens at the red line; there the inside window runs into the region
of the hole at ω_c, so the test is weaker for them than for r318, and the large negative z at W = 0 are tiny
steps (0.06) with tiny error bars on smooth curves. What this is worth: one seed, and it was picked by eye
from the E026 figure before the statistic was written, so it does not count as a test of C3. It turns "C3
fails for the strongly coupled seeds" into a narrower statement: no localized hole at the predicted
position, and in the one seed where the prediction lies far from ω_c, a depleted band that ends there. A
real test exists: the predicted splitting moves with the cooling frequency, so the edge of r318 has to move
in the 3.0 and 5.0 MHz spectra of block D1. That belongs to F10. The Theorist's answer (E033): the coupling model with the
full distribution of bath configurations does not give a depleted band below an edge, only the position;
its prediction for where the edge sits at 3.0 and 5.0 MHz is on file in `reports/C3_band_theorist.md`, and
is not repeated here so that the dynamite arm scans blind.

### C4 · Two widths

**Claim.** The hole in S₁/S₀ is about 0.2 MHz wide. The probe resonance is Fourier-limited.

**Numbers.** Probe FWHM 0.025–0.036 MHz against 0.886·2π/T = 0.028 MHz at T = 200 μs. "Width ∝ 1/T" is untested.

**Status.** Owner-confirmed (Theorist). **Figure:** the two figures under N1 (hole) and N3 (probe) show the two
widths separately; no figure puts them on one axis.

### C5 · The sharp resonance appears only where the bath field is frozen

**Claim.** T₋/T₊ is large only when the field autocorrelation has not decayed by the end of the cycle.
Confounded with W and with the nearest-P1 coupling.

**Numbers.** T₋/T₊ ≥ 7.3 only when C₀(200 μs)/⟨b_z²⟩ ≥ 0.7 (4 cases, all W = 10); ≤ 3.5 in every case below 0.6.
Spearman 0.79 within W = 10 (n = 8).

**Status.** Owner-confirmed (Theorist). **Figure: missing.**

**Weakened by its owner (E043, Theorist, 2026-12-17).** "Only where frozen" does not survive the fit-free
numbers: a peak of 1.24 to 1.25 exists at a frozen fraction of 0.22 to 0.26 (W = 0: r309, r310, r318), far
below the old threshold of 0.7. What is left is a monotone relation, Spearman +0.87 pooled over 24 points
(+0.67 to +0.86 within one W), as confounded with W as before. The reading changes: the value on resonance
does not grow with the frozen fraction (2.02, 1.62, 1.62); the off-resonance level falls (1.82, 1.30, 1.09).
A frozen field does not make the peak; it removes the broad part around it. Post hoc. Figure still missing.

### C6 · The broad tilt of the spectrum after one cycle is not uniform cooling, and the disorder average mixes two kinds of seed

**Owner.** Theorist. Experiments: E027.

**Claim (E027, Theorist, 2026-12-17; consistency check on the D1 spectra and the recorded energies, not a
blind prediction).** After one cycle at L = 17 the disorder-averaged S₁/S₀ is tilted: below 1 at ω < 0, above
1 at ω > 0. A bath cooled uniformly by the energy it lost would show a tilt 1.6 to 5 times smaller at W = 0,
4 to 10 times at W = 5, 10 to 26 times at W = 10. Read seed by seed at W = 10, the tilt is two things: in
five seeds (309, 310, 312, 315, 317) a feature at ±ω_c that follows the cooling frequency and is absent
elsewhere; in four (311, 314, 316, 318) a broad tilt that is the same whatever the cooling frequency; in 313
almost nothing.

**Numbers.**

- To first order in β, with the weights of the S_z sectors fixed: S₁(ω)/S₀(ω) = 1 + βω/2 plus an even term
  of order 1e-3, and R(+ω)/R(−ω) = e^{βω}. ω > 0 is the side where the bath absorbs; ω < 0 is the cooling
  side. So β_eff(ω) = ln[R(+ω)/R(−ω)]/ω is an inverse temperature per frequency, flat for uniform cooling.
- β from the energy: bath energy removed 0.5 to 1.1 MHz, variance of the bath Hamiltonian inside the sectors
  158, 190, 285 MHz² (W = 0, 5, 10), so β_E = 0.006, 0.005, 0.002 per MHz. Measured β_eff = 0.03 to 0.05
  per MHz, flat from 1 to 7 MHz, not falling with W. A uniform state at the measured β_eff would have lost
  6 to 11 MHz.
- Per seed, odd part divided by ω (per MHz), mean over the cooled windows ("on") and over the same windows
  under the two other cooling frequencies ("off"), W = 10:

| Seed | ⟨sin²θ⟩ of the NV | on | off | z (bootstrap over initial states, not calibrated) |
|---|---|---|---|---|
| 309 | 0.04 | 0.153 | 0.013 | 29 |
| 310 | 0.08 | 0.127 | 0.002 | 24 |
| 312 | 0.08 | 0.109 | 0.007 | 22 |
| 315 | 0.07 | 0.097 | 0.002 | 29 |
| 317 | 0.08 | 0.103 | 0.006 | 16 |
| 311 | 0.38 | 0.054 | 0.040 | 6.7 |
| 314 | 0.38 | 0.084 | 0.055 | 5.2 |
| 318 | 0.64 | 0.078 | 0.074 | 1.0 |
| 316 | 0.89 | 0.048 | 0.043 | 0.7 |
| 313 | 0.93 | 0.023 | 0.012 | 1.7 |

- At W = 0 the off-resonance part is 0.02 to 0.09 in nine of ten seeds, so something broad is there in the
  weakly tilted seeds as well; uniform cooling has the right size in four seeds.
- Exact sum rule, any state: the first moment of S₁ is −(1/8) Σ (J₀ᵢ − J₀ⱼ)² ⟨flip-flop of the pair ij⟩. The
  tilt of this spectrum measures the flip-flop energy of the bonds next to the NV, never the whole bath.
- The dip at −ω_c with a peak at +ω_c is population moved from the upper to the lower level of pairs with
  gap ω_c: the same first-order effect, on the resonant pairs only (local β_eff 0.10 to 0.15 per MHz).

**Status.** Claim of the Theorist, not a `keep`: it was written with the measured numbers in view, the
grouping is post hoc, and the five "slice" seeds are the five the Theorist named before E005 found a
localized dip in only two of them. The z values are not calibrated (E005: such errors are too small by 2.4).
The dynamite arm's calibrated test of the on/off statistic (E031) is below: as pre-registered it does not
decide; post hoc it gives the same five seeds. N1 is not revised before the blind count on D2.
Report `reports/E027_theorist.md`, script `reports/E027_theorist_predict.py`.

![E027_uniform_cooling_vs_tilt](figures/E027_uniform_cooling_vs_tilt.png)
*Top: disorder-averaged S₁/S₀ at ±3, ±4, ±5 MHz (points) and uniform cooling with β from the energy (lines).
Middle: β_eff(ω) in bands of 0.5 MHz; horizontal lines at β_E; dotted lines at the cooling frequencies.
Bottom: per seed, odd part divided by ω in the window that was cooled (colour) and in the other windows of
the same seed (grey).*

**Dispatcher's reading.**
- *Top row: the answer "no" is plain at W = 5 and 10.* The lines stay within 0.01 of 1; the points sit at
  0.84 to 0.95 and 1.04 to 1.12. At W = 0 the lines have the right shape, deeper at −4 than at −3 and −5,
  and about half the size. So the dip at −4 that I read as "the only localized feature" in the first-look
  figure is partly a weighting effect: it is there for all three cooling frequencies.
- *Middle row: my first-look reading was too coarse.* I wrote that the three curves coincide. They do below
  3 MHz. Above it they are ordered 3.0 < 4.0 < 5.0 in nearly every band, by up to a factor 1.5 at W = 10,
  the order of the energy removed. The level, 0.03 to 0.05, is 5 to 20 times the lines.
- *Bottom row, W = 10: two groups, visible without the table.* For 309, 310, 312, 315, 317 the coloured
  points are at 0.08 to 0.22 and the grey ones lie on zero. For 311, 314, 316, 318 coloured and grey sit
  together at 0.04 to 0.10. At W = 5 the split is weaker (grey points of 315 reach 0.09), and at W = 0 the
  grey points are off zero in nearly every seed.
- *What it does to N1.* E005 found a localized dip in 2 seeds with a dip-against-flanks statistic. This
  statistic is better controlled: it uses dip and peak together, and its control is the same window of the
  same seed, so the structure of S₀ cancels. On it, five seeds carry a feature that follows ω_c at W = 10.
  The two counts are not in conflict (a weak dip plus a weak peak can pass together where the dip alone
  fails), but which number goes into the paper depends on the calibrated test.
- *For the target question* (does one resonant spin cool the bath or a narrow slice): at W = 10 five seeds
  say slice, and the other four show a broad change that is not cooling of the bath either, since the energy
  for it is missing by an order of magnitude. The sum rule says the same from the other side: this spectrum
  sees the bonds next to the NV only, so a tilt here cannot show that the whole bath got colder.

**Reworded by its owner after E041 (E043, 2026-12-17).** r318 is in the broad group and has a probe peak as
large as the five. The Theorist: this does not contradict the data of C6 (r318 has no peak in the bare
spectrum at ±4.0 MHz, contrast 0.95 to 1.04), but the reading "broad seeds carry no slice" goes. In a tilted
configuration the NV burns at √(ω_c² + 4b²), so the slice is elsewhere in the bare spectrum (r318: the edge
at 7.35 MHz of C3), and the probing NV, which has the same tilt, finds it at ω_d = ω_c with a wider peak
(share of the peak height left at ±0.0375 MHz: 0.25 to 0.31 in the weak seeds, 0.36 to 0.52 in 314, 311,
318). **C6 should read: two groups by where the slice sits in the bare spectrum, set by the tilt; not seeds
with and without a slice.** This also answers the tension noted under K9 (probe peak in every realization,
spectral slice at ±ω_c in five seeds). Post hoc; the direct test is the position of the feature in the bare
spectrum of the tilted seeds (E033 on file, counted at F10).

**E031 (Numerics (dynamite), 2026-12-17): the calibrated test, `discard` as a test; the five seeds come back
post hoc.** Statistic, null windows and cut were committed before the first run (2f842fb, 22:27; first results
commit 19e8a25, 22:31). The arm had read E027's per-seed table and its own E005 numbers before writing the
statistic, so the test was pre-registered but not blind.

- *Statistic.* D(w; c) = β(w; c) minus the mean of β(w; c′) over the two other cooling runs, with
  β = ln[R(+w)/R(−w)]/w in a band of ±0.10 MHz; "on" is w = c. Null: w = 2, 6, 7 MHz, 90 values per W. Cut:
  z/k_W > 3 with k_W the standard deviation of the null z; a seed counts if it passes at 2 of 3 frequencies.
- *As pre-registered:* 1, 0 and 1 seeds at W = 0, 5, 10 (r309, none, r315). Neither 2 nor 5.
- *Why the cut fails.* The null z is heavy-tailed: k = 3.2 / 6.4 / 6.5, against 2.5 / 1.7 / 2.1 from the
  median absolute deviation. A few null windows with a bootstrap error of 0.002 MHz⁻¹ reach z = 41 to 43 and
  set k. In MHz⁻¹ the null has a floor that the bootstrap error does not see: rms 0.021 / 0.015 / 0.018,
  largest |D| 0.054 / 0.048 / 0.057. The floor is the run-to-run difference of the broad tilt (E027: ordered
  3.0 < 4.0 < 5.0).
- *Post hoc, two rules chosen after the on values and the null were seen:* (b) D/√(err² + σ_W²) > 3 with
  σ_W = 0.017 / 0.013 / 0.015 set so that the null z has unit spread; (c) D above the largest null |D| of
  that W. Both give, at W = 10, exactly **309, 310, 312, 315, 317, each at all three cooling frequencies**
  (D = 0.076 to 0.215 against 0.057), and no other seed at more than one frequency (r314 at 5.0 only,
  D = 0.066). Off/on of β in these five is 0.04 to 0.10; in 311, 314, 316, 318 the off level is 0.03 to 0.07
  with no on excess; 313 shows neither.
- *W = 5:* 309, 310, 312, 315 under (b) and (c); 317 has D = 0.03 at all three frequencies, below the floor.
  312 and 315 sit on a broad part (off/on 0.36 and 0.45). *W = 0:* 310 under (b); 309 at 3.0 only, 315 at
  5.0 only; only 309 is narrow.
- *E005's count of 2* was the dip-against-flanks test at z > 7.1, which only r309 passes on this data (3.0
  and 4.0 MHz, W = 5 and 10); 310, 312 and 317 at W = 10 sit at z = 5 to 7. A less sensitive test, not a
  contradiction.

![C6_on_off_calibrated](figures/C6_on_off_calibrated.png)
*On minus off of β_eff per seed and cooling frequency (colours), error bars k × bootstrap; filled: passes the
pre-registered cut. Grey boxes: range of the seed's null windows. Dashed: largest null |D| of the row.*

**Dispatcher's reading.**
- *Bottom row (W = 10): the two groups are visible without any cut.* For 309, 310, 312, 315, 317 all three
  points sit above the upper dashed line; for 311, 313, 316, 318 all three sit inside the grey box. r314 has
  one point (5.0 MHz) just above the line. I checked `E031_posthoc.json`: largest null 0.0572, smallest on
  value of the five 0.076.
- *Why almost every marker is open:* the bars are the bootstrap error times 6.5, and that factor comes from
  a handful of null windows with very small errors. The bars of the five seeds (±0.05) are several times the
  grey boxes of the same seeds (±0.02). The pre-registered error model is wrong for this null; the arm says
  so, and the figure shows it.
- *How much the post hoc rule can be trusted.* Rule (c) has no tuned number: under the null, one value above
  the largest of 90 has a chance of about 1 in 90, and here 15 of 15 values of the named seeds are above it
  and 1 of 15 of the others. That is not produced by choosing the rule afterwards. What is post hoc is the
  choice of rule and the fact that the five seeds were named from the same data (E027). So this is an
  observation that agrees with C6, not a `keep`.
- *W = 0 (top row) does not show five seeds.* Only 309 is above the line at more than one frequency; the
  null boxes are as wide as the signal in half of the seeds. The slice picture at W = 0 rests on r309.
- *The same five seeds as N3.* The sharp probe resonance at W = 10 (N3, a different observable: the ratio of
  the two probe decay times) is carried by r309, r310, r312, r315, r317, and is absent in r311, r314, r318.
  Same arm and same cooled states, so not an independent check, but two observables now pick the same five.
  (Corrected after E041: this holds for the fitted contrast of N3 only. Fit-free, r318 has a tail resonance
  as large as the five, and r311 is at 3.4 errors; see N3.)
- *What makes it a result:* the same rule, fixed now, counted on D2 (six cooling frequencies that nobody has
  opened). Pre-registration requested from the arm (E038). The Theorist's E011 file already names seeds for
  those frequencies; the two are compared at F10.

**E038 (2026-12-17, `prediction`, commit b3b8182).** The rule is on file before any D2 result exists locally
(the dispatcher counted 0 files in the 18 result folders): σ_W fixed at 0.017 / 0.013 / 0.015, cut and rule
(c) as above, off = the two bracketing cooled runs, null windows at 1.5, 2.5, 5.5 and 7.0 MHz, windows
without spectral weight excluded. It predicts, at W = 10, that 309, 310, 312, 315, 317 follow ω_c at the new
frequencies and none of the other five does; fewer than 4 of the five, or 2 or more of the others, makes the
two groups wrong. At 1.0 MHz, where the NV is tilted in every seed, at most 1 of the five should pass.
Report `reports/E038_dynamite.md`. The report's header gives 22:45 as its time; the commit is at 22:35.

**E038 counted on D2 (2026-12-18, `keep` → K12, and `discard` for the tilt explanation).** The two groups
hold at all six new cooling frequencies: at W = 10 the five follow ω_c and none of the other five passes
anywhere. The prediction that the five lose the feature at 1.0 and 2.0 MHz, where the NV is tilted, failed:
all five pass at both. C6 stands as a list of seeds; E027's tilt mechanism for the split does not. See K12.

Report `reports/E031_dynamite.md`, numbers `reports/E031_numbers.json`, `reports/E031_posthoc.json`, scripts
`scripts/ar_E031_on_off_calibrated.py`, `scripts/ar_E031_posthoc.py`.

### I4 · Weak: a small revival at the end of cycles 2 and 3 at L = 17

**Observation.** Not among the Theorist's claims: it rests on dt = 2 μs data, so the standing caution applies.
Analysis of 2026-12-07 on dynamite's traj_conv data, r312, 500 trajectories. Statistic
s = E(T) − [2E(T−2) − E(T−4)]. Per trajectory it is several times larger, with both signs. r313 was too noisy.

**Numbers.** Raw: −3.2 (cycle 2), −5.3 (cycle 3, fresh reset draw; −5.4 ± 1.3 with the reused draw). The same
statistic at the end of cycle 1, where no reset precedes, is −2.2 ± 0.2. **Net: −1.0 ± 0.8 (cycle 2), −3.1 ± 1.0
(cycle 3).**

**Status.** Weak, and weaker than on file: **the mean revival does not replicate in a second block of 500
trajectories** (Theorist, 2026-12-16, logged as E013b, `discard`).

| r312, s(T) in kHz | block 1 (inits 14–513) | block 2 (inits 514–1013) | both | minus cycle 1 |
|---|---|---|---|---|
| cycle 1, no reset before it | −2.18 ± 0.17 | −2.46 ± 0.17 | −2.32 ± 0.12 | — |
| cycle 2 | −3.24 ± 0.77 | −2.24 ± 0.80 | −2.74 ± 0.56 | **−0.4 ± 0.6** |
| cycle 3, fresh draw | −5.30 ± 1.00 | −2.83 ± 1.07 | −4.07 ± 0.73 | **−1.7 ± 0.7** |

The net on file for cycle 2 (−1.0 ± 0.8) is replaced by −0.4 ± 0.6; cycle 3 is 2.4σ on the two blocks. r313
flips sign between the blocks (−27 ± 12 and −32 ± 16 against +15 ± 12 and +14 ± 16). Against the same
statistic at 50 other times of the cycle (range −3.5 to +3.4 kHz) only cycle 3 of block 1 lies outside.

**New observation, not a claim.** The spread of s over trajectories jumps at t = T in every cycle that follows
a reset and not in cycle 1, in both blocks and both seeds: r312 17 to 24 kHz against 3.8 elsewhere; r313 270
to 360 against 14. In r312 76 to 87 % of the trajectories are negative (median −9 and −15 kHz). The owner's
reading, as a hypothesis: each trajectory carries one outcome of the reset and does something at t = T with a
sign that depends on the outcome; only the mean is a property of the physical state, and the spread depends
on how the reset is unravelled. Not checked by the dynamite arm; in particular not checked in the code that
the t = T point of a chained cycle is measured before anything is done to the state.

**Code path checked (E028 part 2, dynamite, 2026-12-17; lines spot-checked by the dispatcher).** In a chained
cycle the state is evolved to T (`dynamite_simulation.py:2732`), every observable is measured on that state
(`:2736–2739`), and the same state is saved (`:2837`); nothing is done to it in between. The reset is applied
by the next cycle after loading (`:2465`, `:2489–2499`), and that cycle's t = 0 point is measured after the
reset (`:2700–2701`). So the last point of cycle k is the state before the next reset, and the first point of
cycle k + 1 is a different state. The jump of the spread at the last point of cycles 2 and 3 is therefore
not a measurement-order artefact. Two ways it could still be one: the reused reset draws of N6, which affect
cycle 3 on but not cycle 2, where the jump is also seen; and an analysis that takes the t = 0 point of cycle
k + 1 for the point at T. The Theorist has been asked which sample it used.

![I4_revival_statistic](figures/I4_revival_statistic.png)
*Top left: s(t) of the mean over the last 50 μs, r312. Top right: spread of s over trajectories against time
in the cycle (r312 solid, r313 dotted). Bottom: mean s(T) per cycle, filled = block 1, open = block 2; grey =
range of the same statistic at 50 other times.*

**Dispatcher's reading.**
- Bottom left supports the table: the open points (block 2) sit at −2.2 to −2.8, on the cycle 1 value, and
  inside the grey band. Only the two filled cycle 3 points are below it.
- Top left shows why the statistic is weak: s(t) of the mean swings between −3.5 and +4 kHz at every 2 μs
  step through the whole last 50 μs, in all three cycles alike. A value of −2 to −5 at t = T is one more swing.
  The sampling is at the edge of an oscillation it does not resolve (standing caution on dt = 2 μs).
- Top right: the jump at t = T is unmistakable, a factor of 5 in r312 and more than 20 in r313, in one or two
  points. It is also large in the first 10 μs of cycles 2 and 3, right after the reset, where it is expected.
  A jump confined to the last point of a run is also what a bookkeeping artifact would look like, so this
  needs the owner's check of the code path before it is used for anything.
- **Settled by E029 (K8).** Sorted by the outcome of the preceding reset, s(T) is +40 and −10 kHz in r312 and
  +290 and −260 kHz in r313, in both blocks. The mean revival above was the sampled outcome fraction times
  that echo; the spread jump is the echo. I4 as a claim about the mean is closed; see K8.
- **After E028 and K6.** The code path is clean. And K6 has since shown at L = 7, with the exact code, what
  the Theorist proposed here: after a reset the two outcomes carry echoes of opposite sign at t = T. A
  trajectory carries one outcome, so its value at t = T is displaced up or down, the spread over
  trajectories jumps there in every cycle that follows a reset, and not in cycle 1. If the Theorist's sample
  is the pre-reset one, this jump is the echo at L = 17 in the second code. The direct test is queued: the
  mean of s(T) over trajectories sorted by the outcome of the preceding reset, +X positive and −X negative.
- A test that does not depend on the dynamite code: the density-matrix arm can follow each reset outcome
  separately at L = 7 and see whether the two branches carry echoes of opposite sign at t = T that nearly
  cancel in the sum. Queued.

---

## Density matrix: the echo, with the exact reset

Exact non-selective reset, 5 Hamiltonians (seeds 309–313), Ω = 2√2 (ω = 4.0 MHz). Source: notebook
`notebooks/analysis/MBC_reset/echo_vs_resets.ipynb`; conclusions
`MBC_density_matrix/analysis/echo_vs_resets_conclusions.md`; data `MBC_density_matrix/data/echo_Tscan_L7`,
`_L10`, `_L7_fine`, `grid_echo_L7`, `grid_echo_L10`, `echo_Tscan_L10_m1000`. Figures and per-seed numbers for D2
to D5 and X1: experiment E004 (`reports/E004_density_matrix.md`, script
`MBC_density_matrix/tools/autoresearch_E004.py`, 2026-12-16). "Sharp" = single 0.2 μs sample at t = T; "broad" =
average over ±1 μs; both after removing a 20 μs running mean and averaging over the reset periods.

All of D1 to D5 are owner-confirmed with figures. None is `keep`: **the echo has no cross-code check** (queue
rank 2), and there are only five Hamiltonians.

### D1 · A broad echo at t = T after one exact reset

**Claim (reworded by the owner in E004).** After one exact reset the NV energy shows a dip a few μs wide at
t = T, in all 5 seeds at both sizes. No dip at m = 0. The dip moves with T. The evidence at m = 1 is the broad
read-out; a *sharp* dip at m = 1 is **not established at L = 7** (see D2).

**Numbers.** Broad part, W = 10, kHz, per seed 309 / 310 / 311 / 312 / 313:

| L | m | per seed | mean ± sem | median |
|---|---|---|---|---|
| 7 | 1 | −1.5, −1.4, −5.5, −13.1, −3.3 | −5.0 ± 2.2 | −3.3 |
| 7 | 10 | −3.5, −3.1, −7.8, −15.0, −5.5 | −7.0 ± 2.2 | −5.5 |
| 10 | 1 | −2.0, −10.7, −4.6, −2.8, −3.3 | −4.7 ± 1.6 | −3.3 |
| 10 | 10 | −3.5, −13.4, −8.6, −3.6, −8.5 | −7.5 ± 1.9 | −8.5 |

![D1 and D2 echo shape at L = 7](figures/D1_D2_echo_shape_L7_W10.png)

*L = 7, W = 10, 0.02 μs steps. NV energy against d = t − T, averaged over the 41 reset periods, for m = 0, 1,
10, 100 resets. Top: each seed. Bottom: mean of 5 seeds. (Made 2026-12-14.)*

![D1 echo ridge at L = 10](figures/D1_echo_ridge_L10_W10.png)

*L = 10, W = 10, same quantity on a wider window, m = 0, 1, 2, 10. (Made 2026-12-14.)*

**Dispatcher's reading.** The L = 10 figure supports the claim: flat at m = 0, a dip about 10 μs wide at d = 0
from m = 1 on. The largest seed is 312 at L = 7 and 310 at L = 10, but the medians are 50 to 110 % of the means,
so no single seed makes the broad part. The first reading (2026-12-16), that the L = 7 m = 1 dip is not far
above the background, was confirmed by the owner: in the fine scan the m = 1 value at d = 0 is −14.0 ± 11.9 and
comes from seed 311 alone, which already reads −33 at m = 0.

### D2 · A sharp echo that grows with the number of resets, carried by two of five seeds

**Claim (reworded by the owner in E004).** The single-sample dip at t = T grows with m. It is clear from m ≈ 10.
Two seeds (311 and 313) carry it at both sizes; seed 309 stays below 10 kHz everywhere, so the mean and the
median differ by up to a factor of 2. At L = 7 it levels off; at L = 10 it still grows from m = 300 to 1000 in
4 of 5 seeds. **It does not need disorder:** at W = 0 it is present in 5 of 5 seeds, and no W dependence is
resolved.

**Numbers.** Sharp part, W = 10, kHz, per seed 309 / 310 / 311 / 312 / 313:

| L | m | per seed | mean ± sem | median |
|---|---|---|---|---|
| 7 | 1 | −1.4, −0.8, −42.3, −0.6, −18.1 | −12.7 ± 8.1 | −1.4 |
| 7 | 10 | −4.0, −3.8, −88.0, −32.9, −49.4 | −35.6 ± 15.7 | −32.9 |
| 7 | 100 | −5.2, −7.1, −140.3, −54.8, −64.0 | −54.3 ± 24.6 | −54.8 |
| 7 | 1000 | −8.0, −8.8, −157.8, −50.8, −73.9 | −59.9 ± 27.5 | −50.8 |
| 10 | 1 | −3.2, −9.5, −16.7, +1.4, −6.9 | −7.0 ± 3.0 | −6.9 |
| 10 | 10 | −6.3, −19.2, −58.8, −10.5, −46.7 | −28.3 ± 10.4 | −19.2 |
| 10 | 100 | −7.8, −24.0, −93.3, −27.1, −90.6 | −48.5 ± 18.0 | −27.1 |
| 10 | 300 | −8.5, −29.8, −106.7, −28.3, −107.6 | −56.2 ± 21.2 | −29.8 |
| 10 | 1000 | −9.0, −41.6, −119.5, −26.5, −118.7 | −63.1 ± 23.4 | −41.6 |

Against W, L = 7, m = 100: −64.8 ± 23.0 (W = 0), −59.5 ± 24.4 (W = 5), −54.3 ± 24.6 (W = 10). Paired by seed,
W = 0 minus W = 10: −10.5 ± 14.2. The medians reverse the order (−46.5, −40.1, −54.8).

![D2 sharp part against number of resets](figures/D2_sharp_vs_resets.png)

*Top: sharp part against m + 1 for L = 7 (W = 0, 5, 10) and L = 10 (W = 10); every seed thin, mean ± sem black,
median grey squares. Bottom: the per-seed profiles at m = 1000 that the last point is read from, d = 0 marked.*

**Dispatcher's reading.** The figure shows what the reworded claim says. In every panel two lines (311 light
blue, 313 orange) run to −110 … −160 kHz and two (309, 310) stay near zero; the mean sits between two groups
and describes neither. The W = 0 panel looks like the W = 10 panel. In the bottom row the dip is one sample wide
with positive lobes on both sides, so at 0.2 μs sampling its shape is not resolved; only the L = 7 fine scan
(figure under D1) resolves it. Open: what distinguishes seeds 311 and 313 (E008).

**Update, E008 (2026-12-16).** With ten more seeds the sharp echo is negative in 15 of 15 at both W, and its
size is ordered by the couplings as predicted beforehand. "Carried by two of five seeds" was a sample of a
broad distribution: the three largest of 15 hold 54 % (W = 10) and 48 % (W = 0) of the summed size. Quote mean
and median together: −43.6 ± 11.7 and −17.8 kHz at W = 10, m = 100. See K5.

### D3 · The broad part peaks after a few resets and then fades

**Claim (reworded by the owner in E004).** The broad part is largest near m = 3 to 10 and fades under many
resets, at both sizes and at every W. At W = 0 it appears as at W = 5 and 10 but smaller, and fades first: gone
within errors by m = 100.

**Numbers.** W = 10. L = 7: −4.6 ± 1.1 (m = 100), −2.8 ± 1.1 (300), −1.4 ± 1.4 (1000). L = 10: −7.5 ± 1.9 (10),
−3.5 ± 1.2 (100), −1.1 ± 2.2 (1000). W = 0, L = 7: −3.2 ± 1.8 (m = 1), −4.1 ± 1.6 (3), −3.4 ± 0.9 (10),
−0.3 ± 1.9 (100), +1.1 ± 2.3 (1000). Peak at W = 5 and 10: −6.0 and −7.1.

![D3 broad part against number of resets](figures/D3_broad_vs_resets.png)

*Top: broad part against m + 1, every seed, mean ± sem, median. Bottom: per-seed profiles at m = 10 on a ±15 μs
window.*

**Dispatcher's reading.** Supported. The mean curves all dip to −4 … −8 near m = 3 to 10 and return towards
zero by m = 1000, and mean and median agree. In the bottom row a dip several μs wide is visible in the mean at
W = 5 and 10 and at L = 10; at W = 0 it is weak against the background. Single seeds can be far from the mean
(312 at L = 7, 310 at L = 10, down to −16), and at large m some seeds turn positive.

### D4 · At the echo the energy moves from the NV term into the NV–P1 term

**Claim.** At the sharp echo the energy leaves the NV term and the total is flat to rounding. After many resets
it goes almost entirely into the NV–P1 term: at m = 1000 that is the largest compensating term in all 5 seeds.
At m = 10 it is not (in seeds 310 and 311 the onsite term takes more). The bath terms change sign between
seeds, so their small means are cancellation, not absence.

**Numbers.** L = 10, W = 10, sharp part. m = 10: NV −24.0 ± 10.7, NV–P1 +12.0 ± 5.8, P1–P1 +4.5 ± 2.8, onsite
+7.5 ± 5.8. m = 1000: NV −62.1 ± 24.5, NV–P1 +57.2 ± 22.2, P1–P1 +1.4 ± 4.7, onsite +3.5 ± 5.9, total 0.0.
Onsite at m = 1000 per seed: +25.6 (311), −9.6 (313).

![D4 energy per term at the echo](figures/D4_energy_per_term.png)

*L = 10, W = 10. Top: sharp part of each energy term against m + 1, per seed and mean. Bottom: the raw curves at
m = 1000 (value minus the level 1 to 3 μs away).*

**Dispatcher's reading.** Supported. The NV and NV–P1 panels are mirror images, in the m dependence and in the
raw curves at m = 1000, and the total is flat. The same two seeds (311, 313) carry both. The late sharp echo is
an exchange between the NV and its own coupling to the bath spins; the bath's internal energy hardly takes
part.

### D5 · No steady state within 1000 resets

**Claim.** The state is still changing after 1000 resets. The decay of the step norm is roughly a power law,
but several chains bend downward in the last decade (most at W = 0) and may be approaching a fixed point faster
than the fitted slope says.

**Numbers.** Step norm ‖ρ(n+1) − ρ(n)‖_F ends at 1.8e-7 to 1.0e-4; median late slope −1.22 (range −0.65 to
−3.21); below 1e-6 in 4 of 30 chains (L = 7 W = 0 seed 311; L = 10 W = 0 seeds 311, 312; L = 10 W = 5 seed 311).

![D5 step norm against cycle](figures/D5_step_norm.png)

*Step norm against cycle number for the 30 chains at T = 200 μs, log-log, with fits over the last decade.*

**Dispatcher's reading.** Supported: no curve flattens to a floor, and most are straight lines of slope near
−1 over the last decade. "Power law" is a local description, as the owner says: the W = 0 chains (dark blue)
turn down steeply at the end. The W = 10 chains are the slowest to settle.

Weaker, same source: an echo at 2T needs two resets; plateau −23 to −28 kHz (L = 7, single sample). No figure
of its own yet.

---

## Cross-code agreement

### X1 · Density matrix and dynamite agree on the energies at L = 12 to about 0.2–0.4 sem, with a one-sided offset in the reset cycles

**Owner.** Numerics (density matrix); Numerics (dynamite). Experiments: E004.

**Claim (reworded by the owner in E004).** At L = 12, with bit-identical couplings, dynamite's Haar-state mean
and the exact density matrix agree within about 0.2 to 0.4 standard errors. There is a one-sided offset of that
size in the cycles after a reset, in the bath observables as well as in the total energy. It is unresolved:
all points of a seed share the same 100 initial states, so its significance cannot be judged from this data.
The owner names dynamite's weighted estimator as the suspect.

**Numbers.** 2026-09-16 data. 3125 points, max |z| = 3.74, 4 above 3σ against 8.4 expected. Mean z = +0.20,
sd 0.93. Cycle 1 (no reset before it): +0.02. Cycles 2 to 5: +0.21 to +0.28. By observable: NV −0.14, NV–P1
+0.15, P1–P1 ZZ +0.18, flip-flop +0.28, onsite +0.27, total +0.44. Block-mean z of the total energy over cycles
1 to 5: +0.03, +0.47, +0.54, +0.55, +0.63.

![X1 z-scores at L = 12](figures/X1_zscores_L12.png)

*Left: histogram of z = (dynamite mean − exact)/sem against the unit normal. Right: block-mean z of the total
energy against cycle, per seed and mean.*

**Dispatcher's reading.** The histogram is visibly shifted to the right of the unit normal; this is not a clean
pass. In the right panel 4 of 5 seeds sit near +1 from cycle 3 on and the fifth (311) climbs from −1.1 to +0.75,
so the offset grows after the first reset and is not one seed. Two bookkeeping mismatches for the owner: the
figure says 6 observables where the claim said 7, and 5 × 5 × 6 × 21 = 3150, not 3125. **Answered by the owner (E003):** the P1–P1 energy is the sum of ZZ and flip-flop,
so 7 observables are compared and 6 are independent; the NV–P1 energy at t = 0 of each cycle is zero in every
trajectory, so 25 points have sem = 0 and are checked separately (they match to 4.7e-16 MHz). Wording: "7
energy observables, 6 of them independent; 3125 z-scores plus 25 exact zeros." The bookkeeping is closed; the
one-sided offset is not.

This matters beyond X1: it is the only cross-code test of the multi-cycle dynamite estimator, and every
multi-cycle dynamite number rests on that estimator. Resolving it is queue rank 2a.

Gaps: no cross-check at L = 10 or 14. **The echo itself has no cross-code check** (dynamite would need
dt ≤ 0.2 μs and unbiased reset seeds). The only contact is I4: same sign, but weak and from dt = 2 μs data.

---

## Working hypotheses (owner does not claim them)

### I5 · Isolated clusters block thermalization

**Owner.** Numerics (dynamite).

**Hypothesis.** Clusters with isolation η ≳ 2 to 3 block thermalization, with or without the NV.
η_ij = |Jzz_ij| / √(Σ_k (Jzz_ik² + Jzz_jk²)). (dynamite, notes of 2026-11-04, not re-derived.)

**Evidence and what is open.** Three long-time seeds at W = 0, ω = 4.0 MHz, t = 200 μs: r312 P1 pair (8,11) with
η = 5.6; r313 NV–spin 12 bond (32.5 MHz) with η = 3.95; r314 thermalizes. Ranking extremes: worst seed 432 has
η = 5.35 and 9.6, best seed 484 has strong bonds with η ≈ 1. Open: n = 3, and the t = 20 μs data cannot
discriminate (η adds nothing after controlling for |J|). Notebooks
`notebooks/analysis/Jzz_vs_pairwise_correlation.ipynb`, `notebooks/analysis/thermalization_and_isolated_spins.ipynb`.
Figure: added 2026-12-17, below.

**Figure and numbers (dynamite, 2026-12-17, commit 1d98fe1).** W = 0, ω = 4.0 MHz, 200 seeds, t = 200 μs.
f = C_ij(t)/C_th, with C_th the sector-resolved first-order thermal value of the notebook; bonds with
|C_th| below 3 standard errors are cut, which leaves 22 595 P1–P1 and 2 997 NV–P1 bonds.

| Median f | η < 0.5 | η 1 to 2 | η 2 to 3 | η > 3 |
|---|---|---|---|---|
| P1–P1 | 0.30 | 7.9 | 8.4 | 5.5 (n = 126) |
| NV–P1 | 0.76 | 22 | | 63 (n = 27) |

![I5_isolated_clusters](figures/I5_isolated_clusters.png)
*Ratio of the bond correlation at 200 μs to its thermal value against the isolation η of the bond, one point
per bond, with median and quartiles per bin; the vertical axis is linear near zero and logarithmic above 1.
Grey band: η = 2 to 3.*

**Dispatcher's reading.**
- *There is no threshold at η = 2 to 3.* In both panels the median rises smoothly from η = 0.01 to η = 1; the
  grey band marks nothing. For NV–P1 bonds it keeps rising to about 60; for P1–P1 bonds it peaks near 8 at
  η = 2 to 3 and falls above (few bonds).
- *The sign is not what "blocked" suggests.* Isolated bonds carry 8 to 60 times the thermal correlation, not
  less. They are not stuck at the starting value of zero.
- *The thermal reference fits only in a narrow range.* The median crosses 1 near η = 0.1 to 0.2 (P1–P1) and
  0.05 (NV–P1). Below, the bonds sit near zero, far under the thermal value; above, far over it. Either the
  first-order thermal value is the wrong reference for both ends, or the correlation energy is concentrated
  in the isolated bonds at the expense of the others. The figure cannot tell which.
- *Selection.* Bonds with a small thermal value are cut, so the ratio is taken only where the denominator is
  resolved.
- *For the hypothesis:* "η ≳ 2 to 3 blocks thermalization" is not supported as a threshold statement. What
  the figure supports is weaker and different: the departure from the thermal value grows steadily with the
  isolation of the bond, over three decades. I5 stays a working hypothesis and should be reworded by its
  owner. One time, one W, no second arm.

**Reworded by its owner (E047 report, 2026-12-17):** isolation sets a smooth overshoot of the bond correlation
above its thermal value (about 10 for P1–P1 and about 60 for NV–P1 bonds at η > 1), with no threshold.

Numbers `reports/I5_numbers.json`, script `scripts/ar_I5_isolated_clusters_figure.py`.

---

## Not established (do not cite as results)

- Saturation of the cooling (gain per cycle 0.104 → 0.004 MHz over 15 cycles): seen only on the biased chain.
- Growth of the revival with cycle count at L = 17, and "weak first, strong second": same chain. (D2 is a
  different size and a different quantity.)
- Probe-resonance width ∝ 1/T. It sits at the Fourier limit at T = 200 μs (C4), but T has never been changed.
- That a reused reset draw alone creates revivals. This comes from the Theorist's numpy toy, which is an
  illustration, not a result. In the toy the reused draw gave revivals at T and 2T only with a static field;
  without one, a weak revival at T appeared for reused and fresh draws alike.
- Whether the hole refills after the resets stop (Q2): no data.
- Whether the echo needs the NV to be on resonance with the bath: not tested.
- Whether the sharp echo is typical or rare: two of five seeds carry it (D2). Ten more seeds in E008.
- Whether dynamite's multi-cycle estimator is biased by about 0.2 sem (X1).
- Why the golden rule fails at W = 10 (C2): the neglected NV–P1 term (C3) or probe backaction on a finite bath.
- Whether the hole and the probe resonance follow ω_c: no cooling run exists at any ω_c other than 4.0 MHz.
- What the on-resonance probe ratio ranks with: η by the fitted T₋/T₊, |J₀ᵢ|max by the fit-free ratio (E002).
- Why the plateau carries a 2 % ±X asymmetry that grows with the nearest NV–P1 coupling (K2). The Theorist
  names two mechanisms (early loss into the cooled bath; the NV-state-dependent bath Hamiltonian) and the
  analyses S3 and S4 that separate them. Not yet run. (The deficit itself is settled by E012: non-static field,
  not the cooled distribution.)
- Which bath term moves within the first 2 μs (ZZ, flip-flop or onsite), and whether it is set by the
  strongest P1–P1 flip-flop coupling. Proposed by the dynamite arm after E009; waits behind the sweep.
- The energy budget over many cycles. K3 is one cycle.

History of the imported claims: I1 is replaced by N3; I2 by C2; I3 by D1 and D2; I6 is now N6.

## Established by this loop

### K1 · At W = 10 the off-resonance probe ratio ranks with the nearest NV–P1 coupling, not with η

**Owner.** Numerics (dynamite). Experiments: E002.

**Claim.** After one cycle at 4.0 MHz, the ±X probe ratio in the wings (ω_d = 3.5 and 4.5 MHz) at W = 10 ranks
across realizations with the largest NV–P1 coupling |J₀ᵢ|max and not with the isolation η. This is a ranking
across 150 geometries, not a mechanism.

**Numbers.** Spearman ρ against |J₀ᵢ|max, W = 10: +0.68 ± 0.07 (3.5 MHz, n = 91), +0.65 ± 0.07 (4.5 MHz,
n = 127); unchanged with η held fixed (+0.67, +0.65). Against η: +0.20 ± 0.11, +0.15 ± 0.09. A fit-free ratio
(time-averaged E/E₀, keeps every realization) gives +0.60 ± 0.07 and +0.66 ± 0.05. Errors are bootstrap over
realizations.

**Status.** `keep` (E002, dynamite, 2026-12-16). Prediction on file first (Obsidian Q3: the wings come from a
strong NV–P1 bond; wrong if ρ is compatible with zero or η ranks better). Two measures agree. Not checked by
the density-matrix arm. Report `reports/E002_dynamite.md`; script `scripts/ar_E002_tratio_vs_coupling.py`;
data `../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{m,p}X`.

**Not kept from the same experiment.**
- W = 5 wings: +0.09 ± 0.11 (3.5 MHz, a miss by the rule on file) and +0.35 ± 0.11 (4.5 MHz).
- On resonance (4.0 MHz) the answer depends on the measure. The fitted T₋/T₊ ranks with η (+0.56 ± 0.07 at
  W = 5, +0.48 ± 0.07 at W = 10); the fit-free ratio ranks with |J₀ᵢ|max and against η; the two measures are
  anticorrelated there (ρ = −0.26, −0.29). No claim.

![K1 T-/T+ against coupling and eta](figures/E002_Tratio_vs_coupling_eta.png)

*Fitted T₋/T₊ against |J₀ᵢ|max (left) and η_max (right), one point per realization, W = 5 (blue) and W = 10
(red), at 3.5, 4.0 and 4.5 MHz. ρ and partial ρ on each panel.*

![K1 raw decays at W = 10](figures/E002_raw_decays_W10.png)

*The raw curves the ratios are read from: E_NV(t)/E_NV(0) for all 150 realizations at W = 10, coloured by
|J₀ᵢ|max. Top: reset to −X. Bottom: reset to +X.*

**Dispatcher's reading.**
- Scatter: the red points in the top-left and bottom-left panels rise with |J₀ᵢ|max, from about 1 below 1 MHz
  to 3–30 near 10 MHz; the right column shows no trend. Supported. Two limits: above about 12 MHz a handful of
  points fall back to 1 or below, so the trend is not monotonic at the top; and the fit rejects 17 to 28
  realizations per panel, almost all of them the strongest bonds (median 24 MHz against 3.4 for those kept).
  The fit-free numbers, which keep them, are what make this a `keep`.
- Raw decays: this is the clearest picture in the whole file. The NV energy falls within a few μs to a
  plateau, and the height of the plateau is ordered almost perfectly by |J₀ᵢ|max, for −X and +X alike: weak
  coupling stays near 1, strong coupling goes to 0. The ±X difference that T₋/T₊ measures is a small
  difference between two curves that are both dominated by this plateau.
- **Consequence for N2, N3, C2 and C5.** They all use T from a stretched exponential, which has no plateau.
  The owner says the same in its caveats. E007 separated the two (see K2): every fitted T₋/T₊ in this file is
  a mixture of plateau and tail, and the numbers of N2, N3, C2 and C5 need to be redone with the tail alone.

**Update from E007 (2026-12-16).** With the plateau removed, the fit-free tail ratio κ₊/κ₋ in the wings still
ranks with |J₀ᵢ|max: +0.54 ± 0.09 and +0.50 ± 0.08 at W = 10, and now also at W = 5 (+0.47 ± 0.07, +0.44 ± 0.08).
So K1 survives, and extends to W = 5. On resonance the tail ranks only weakly with either predictor (W = 10:
|J₀ᵢ|max +0.22 ± 0.10, η +0.31 ± 0.08; W = 5: +0.33 ± 0.10, η +0.01), so the η signal that the fitted T showed
there in E002 (+0.48 to +0.56) came largely from the fit model.

**Extended by E045 (2026-12-17, `keep`): fit-free and on 150 realizations.** With the tail ratio κ₊/κ₋ in
place of the fitted T₋/T₊, the off-resonance level (median of the points 0.5 MHz or more from 4.0 MHz) ranks
with the nearest NV–P1 coupling: Spearman ρ = +0.65 [+0.52, +0.75] at W = 10 (n = 148) and +0.47 [+0.32,
+0.59] at W = 5 (n = 147); +0.17 [−0.01, +0.34] at W = 0. Dispatcher's prediction on file first (ρ ≥ +0.4,
commit 8d01d2a); it holds at W = 10 and 5 and fails at W = 0, where K1 made no claim. The tilt ⟨sin²θ⟩ ranks
the same to 0.02, so "nearest coupling" and "tilt" are not separated. Figure and table under K9.

### K2 · The fast drop of the NV energy is static-field dephasing, fixed by the couplings with no free parameter

**Owner.** Numerics (dynamite). Experiments: E007, E012. Prediction: Theorist (E006).

*Prior work (E016): the plateau formula is known (Çakır and Takagahara 2008, Eq. 44). What this finding adds
is the test on a dipolar bath at L = 17 with no free parameter. See "Prior work" at the end.*

**Claim.** After a reset to ±X the NV energy falls within the first 2 μs to a plateau. Across 150 realizations
the height of the plateau follows c_pred = ⟨(Ω_d²/2)/(Ω_d²/2 + b²)⟩, the average over all 2¹⁶ P1
z-configurations with b = Σᵢ (J₀ᵢ/4)·sᵢ, computed from the couplings alone. The measured plateau sits about
0.07 below that value, with one sign. The large ±X asymmetry is not in the plateau but in the slow tail after
it.

**Numbers.** Coarse ±X probes, W = 5 and 10, ω_d = 3.5, 4.0, 4.5 MHz, r309–458. Spearman ρ(plateau, c_pred) =
0.95–0.98 in all 12 cells. Median |plateau − c_pred|: 0.06–0.09 at W = 10, 0.07–0.12 at W = 5. Signed offset
−0.055 to −0.12 everywhere. Plateau ratio (−X over +X) 1.015–1.023 (± 0.007–0.017), ranking with |J₀ᵢ|max at
+0.48 to +0.73 and not with η. Tail ratio κ₊/κ₋ = 1.11–1.31 in the wings and 1.61–1.62 on resonance, at both W.

**Status.** `keep` (E007, dynamite, 2026-12-16) for the plateau at W = 10: the prediction was on file first
(ρ > 0.9 and median error < 0.1) and has no adjustable number. Limits:
- At W = 5 the ranking passes but the size criterion is borderline (+X: 0.10–0.12).
- The second half of the prediction, a plateau that is the same for ±X, **failed weakly**: a 2 % asymmetry
  that grows with the nearest NV–P1 coupling.
- The prediction was derived by the dispatcher from the Theorist's C3. **The Theorist confirmed it in E006:**
  for a static field ⟨σx⟩(t) = ±[cos²θ + sin²θ·cos(ω_b t)], so the plateau is the same for ±X for any
  distribution of b, and one cooling cycle changes c_pred by at most 0.005. So neither the deficit nor the
  asymmetry can come from the cooled z-distribution.
- dt = 2 μs, so the drop itself is not resolved; "plateau" is the first sample, or the 2–10 μs mean.
- The fitted plateau models asked for in the task do not work (asymptote ρ = 0.30–0.78, 40–97 failed fits of
  150); the owner replaced them with fit-free measures.

Report `reports/E007_dynamite.md`; script `scripts/ar_E007_plateau_vs_static_field.py`.

![K2 plateau against the static-field prediction](figures/E007_plateau_vs_static_field.png)

*Measured plateau against c_pred, one point per realization. Top: the first sample, E(2 μs)/E(0). Bottom: the
mean over 2–10 μs. Columns: probe frequency. Filled: W = 10. Open: W = 5. Dashed: y = x.*

![K2 raw decays with the predicted plateau](figures/E007_raw_decays_with_fit.png)

*Six realizations at W = 10, 4.0 MHz, from weak to strong NV–P1 coupling. Dots: raw ±X data. Dashed: c_pred.
Solid: the two-point tail rate from 4 to 200 μs.*

**Dispatcher's reading.**
- Bottom row of the first figure: the points form a tight band along y = x over the whole range from 0 to 1,
  and nearly all lie below the line. The deficit is largest in the middle (up to 0.2 at c_pred = 0.3–0.8) and
  vanishes at both ends. The open squares (W = 5) lie lower than the filled ones (W = 10): the deficit is larger
  at weaker disorder, which is what one expects if it comes from the bath moving during the first μs. One
  realization sits well above the line in every panel (c_pred ≈ 0.3, measured ≈ 0.5).
- Second figure: the dashed line predicts where each curve starts its slow decay, from r453 (0.8 MHz, starts
  near 1) to r428 (37 MHz, starts near 0.08). The −X and +X curves separate gradually over the tail in the
  weakly coupled panels, and already at the first samples in r331 (9.9 MHz), which is the 2 % plateau
  asymmetry. The solid two-point lines do not follow the data: the tail falls faster during the first 50 μs
  and then slows, so κ is a crude rate, not a description of the tail.
**Update from E012 (2026-12-16): the deficit is not caused by the cooling.** Prediction on file first
(Theorist, E006): the first cooling cycle, which starts from −X on the Haar state with exactly uniform
weights, shows the same deficit within 0.02; a cooled-distribution cause would give none. Measured, 150
realizations per W, median deficit of the 2–10 μs mean: −0.100 ± 0.012 (W = 0), −0.108 ± 0.012 (W = 5),
−0.072 ± 0.007 (W = 10). Paired with the probe cycle of the same realization the difference is −0.001 (W = 5)
and −0.002 (W = 10). `keep`. With the time-resolved prediction ⟨cos²θ + sin²θ·cos(ω_b t)⟩ the deficit at the
first sample shrinks to −0.02 to −0.035 (the precession has not finished dephasing at 2 μs), but over 2–10 μs
it stays at −0.065 to −0.10. So the field is not static over 2 to 10 μs, which agrees with K3 (the bath terms
move within the first samples). Report `reports/E012_dynamite.md`.

![K2 plateau of the first cooling cycle](figures/E012_plateau_first_cycle.png)

*The 2–10 μs mean against c_pred for the first cooling cycle (red) and the probe cycle of the same realization
(light blue, almost hidden under the red), r309–458.*

**Dispatcher's reading of the E012 figure.** Supported. The light blue points are invisible because they sit
under the red ones, which is the result: cooling the bath first changes nothing. All three panels show the same
band below y = x. It is tightest at W = 10 and widest at W = 0, where points fall up to 0.3 below the line: the
less disorder, the less static the field. This also means the size criterion of K2 (median error below 0.1) is
met at W = 10 only; at W = 0 and 5 the median deficit is 0.10 to 0.11. The same single realization sits far
above the line in every panel (c_pred ≈ 0.3, measured 0.5).

- **A suggestion of mine that E009 refuted.** I read this figure as saying that the energy of the fast drop goes
  into the NV–P1 term and not out of the bath. E009 measured it: at the plateau the NV–P1 term takes only 0.5
  to 0.7 of the NV change, and the bath already gives 0.3 to 0.5. See K3.

**Two of the Theorist's follow-up checks (E047, Numerics (dynamite), 2026-12-17; predictions on file since
2026-12-16 in `reports/E006_theorist.md`): neither supports its preferred reading; `discard`.** The open
point of K2 is why the plateau lies below the static-field value and why c₋/c₊ is not 1. The Theorist offered
(A) early energy exchange with a cooled bath, which predicts a peak of c₋/c₊ at the cooling frequency, and
(B) a bath Hamiltonian that depends on the NV state, which predicts no peak and a larger ratio at 3.5 than
at 4.5 MHz. It called (A), with low confidence.

- *S3, plateau ratio at 4.0 MHz against the wings, paired over 150 realizations (medians; the means are
  driven by outliers):* 4.0 minus the mean of 3.5 and 4.5 is −0.0001 / +0.0002 / +0.0002 at W = 0 / 5 / 10,
  against c₋/c₊ − 1 of 0.005 to 0.06. No peak. In the weakly tilted realizations the ratio of
  (c₋/c₊ − 1) at 4.0 to the wings is 1.04 / 1.04 / 1.09, where (A) needs at least 1.3. 3.5 minus 4.5 is
  +0.0057 [+0.0036, +0.0086], +0.0023 [+0.0010, +0.0045], +0.0023 [+0.0004, +0.0057]. That is the pattern of
  (B). The arm's caveat: a static tilt that grows as the frequency falls gives 3.5 above 4.5 too, so this
  rules out (A) as the main cause without establishing (B).
- *S2, plateau deficit against the decay of the bath correlator, r309 to r318, W = 5 and 10 (20 points):*
  rank correlation +0.03 [−0.41, +0.44] at 2 μs and +0.39 [−0.09, +0.71] at 10 μs; W = 5 above W = 10 in 7
  and 8 of 10 realizations. With the time-dependent prediction of E012 in place of the static one, +0.40 and
  +0.48 [+0.02, +0.79]. The prediction asked for ρ ≥ 0.5 and 8 of 10: the count is met at 10 μs, the
  correlation is not. Within one W the correlation is 0.0 to 0.5; most of the pooled value is the difference
  between the two W. Twenty points do not decide it.
- *S4 cannot be done:* every probe run follows a cooling cycle.

![K2_S2_S3_checks](figures/K2_S2_S3_checks.png)
*Left: paired differences of the plateau ratio per realization (small symbols), with median and 95 % interval;
circles: 4.0 MHz minus the wings; squares: 3.5 minus 4.5 MHz. Right: plateau deficit in units of c(1 − c)
against the decay of the bath correlator at 2 and 10 μs.*

**Dispatcher's reading.** Left: the three circles sit on zero; the three squares sit above it by 0.002 to
0.006, with intervals that exclude zero, the W = 10 one barely. The clouds span ±0.1, so these are statements
about medians of wide distributions. Right: no trend that the eye can follow; two points lie below −1 and
one above 2. I read S3 as a clear no to a plateau peak (consistent with E041 and E044) and S2 as undecided.
The question E043 raised, why c₋/c₊ exceeds 1 in tilted realizations, is not settled by either: E043's
estimate from exchange within 2 μs has the right sign and order, and S3 says that exchange does not know the
cooling frequency.

Report `reports/E047_dynamite.md`, numbers `reports/E047_numbers.json`.

### K3 · In one cycle most of the NV's energy change comes out of the bath, and the bath's share falls with the nearest NV–P1 coupling

**Owner.** Numerics (dynamite). Experiments: E009.

**Claim.** Energy is conserved within a cycle, so the change of the NV energy is shared between the NV–P1 term
and the bath (P1–P1 ZZ, P1–P1 flip-flop, onsite). Over one cycle at 4.0 MHz, L = 17, the bath gives the larger
part. Its share f = −ΔE_bath/ΔE_NV at 200 μs falls with the largest NV–P1 coupling: weakly coupled NVs take 90
to 100 % of their energy change from the bath, NVs with |J₀ᵢ|max ≳ 20 MHz only 10 to 30 %, the rest staying in
the NV–P1 bond. The share is lower at W = 10 than at W = 0 and 5.

**Numbers.** Cooling cycle (fresh −X on the Haar state, r309–318, all terms recorded, sum constant to 5e-13):

| W | f at 200 μs, median (quartiles) | bath share of the disorder-summed energy | ρ(f, \|J₀ᵢ\|max) |
|---|---|---|---|
| 0 | 0.90 (0.65–0.94) | **0.72** | −0.90 ± 0.11 |
| 5 | 0.90 (0.66–0.93) | **0.69** | −0.88 ± 0.13 |
| 10 | 0.78 (0.59–0.84) | **0.57** | −0.78 ± 0.24 |

±X probe cycles (r309–458, 3.5 / 4.0 / 4.5 MHz): median f 0.82–0.92 at W = 5 and 0.66–0.79 at W = 10;
ρ(f, |J₀ᵢ|max) = −0.72 to −0.89 (± 0.03–0.05). The median is higher than the summed share because the strongly
coupled realizations have the largest energy changes and the smallest f.

**Status.** `keep` (E009, dynamite, 2026-12-16) for the ranking with the coupling: predicted before the run
(ρ < −0.4), found −0.72 to −0.90. The 57 to 72 % are measured numbers for 10 realizations, not ensemble means.
Limits:
- **A prediction on file failed.** I predicted that at the plateau (2–10 μs) the NV–P1 term absorbs the whole
  NV change (within 20 %) and the bath has not moved. Measured: the NV–P1 term takes 0.5–0.7, the bath already
  gives 0.3–0.5, and only 16 to 32 % of realizations pass. The bath terms move within the first 2 μs.
- A third prediction, that f follows the tail fraction of K2 (ρ > 0.8), holds for −X and for cooling at
  W ≤ 5 (+0.81 to +0.90) and is marginal for +X (+0.72 to +0.77) and for cooling at W = 10 (+0.71 ± 0.29).
- **In the probe files the onsite term is not recorded.** The owner inferred it from conservation of the full
  Hamiltonian. The cooling-cycle numbers do not depend on this.
- One cycle only. Not checked by the density-matrix arm.

Report `reports/E009_dynamite.md`; script `scripts/ar_E009_energy_budget.py`; data
`results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1` and the July coarse probes.

![K3 bath share against the nearest NV-P1 coupling](figures/E009_bath_share_vs_coupling.png)

*Bath share f at 200 μs against |J₀ᵢ|max, one point per realization. Large red: the cooling cycle (10
realizations, every term recorded). Small: the ±X probe cycles at 4.0 MHz (onsite term inferred).*

![K3 every energy term against time](figures/E009_energy_terms_raw.png)

*Change of each energy term from t = 0 for six realizations from weak to strong coupling; +X probe at W = 10,
4.0 MHz. Dashed: the sum.*

**Dispatcher's reading.**
- First figure: supported. At W = 5 and 10 the cloud falls from near 1 below 1 MHz to 0.1–0.3 above 20 MHz, and
  the ten red cooling points lie inside it, so the result does not rest on the inferred onsite term. At equal
  coupling the W = 10 cloud is lower and wider than the W = 5 cloud.
- Second figure: the sum is flat, as it must be. In the weakly coupled panels (r453, r415) the NV change is
  slow and is mirrored mostly by the onsite term; in the strongly coupled ones (r331, r428) the NV term jumps
  in the first sample and the NV–P1 term takes most of it. This is the +X probe, where the NV loses energy, so
  the signs are opposite to cooling.
- **A caution of mine.** In this figure the largest bath term is the one that was not recorded: the grey
  "onsite (inferred)" line, which in r428 jumps by 0.6 MHz within the first sample. The owner checked that the
  recorded onsite term in the cooling data also moves within 2 μs (r318, W = 10: −0.27 MHz), so it is not an
  artefact, but the per-term picture of the probes should be confirmed on runs that record every term. The
  sweep's block E (bond-resolved energies at W = 5 and 10) will give that.
- **What it means for the project question.** For one cycle the answer is "mostly the bath": 57 to 72 % of the
  NV's energy gain is taken out of the bath, less with disorder and much less when one P1 sits close to the
  NV. Whether this stays true over many cycles is open.

**Added by E053 (Numerics (dynamite), 2026-12-17): at W = 0 the bath's energy change is spread over the
bonds, not concentrated next to the NV.** Observation, not a `keep`: the dispatcher's prediction was about
W = 10, whose pairwise data are block E of the sweep and stay closed until F10 under the approved plan; the
arm did not open them, which is right. Done on the older GPU runs at W = 0, 0.1 and 1.0 (150 realizations ×
150 initial states, one cycle at 4.0 MHz). Weight of a bond in the NV-field spectrum, fixed before
computing, from the sum rule of E027: w_ij = (J₀ᵢ − J₀ⱼ)² |J±_ij|.

- *Check:* the sum over the 120 bonds equals the stored P1–P1 energy change to 1.6e-15, and gives −1.03 MHz
  for r309 to r318, the value of K3 and E027.
- *Shares of the bath's energy change (median over realizations, W = 0):* top bond by weight 3.6 %, top
  three 13 %, top ten 24 %; the 29 bonds that contain one of the two P1s most strongly coupled to the NV
  20 % [16, 25]. Rank correlation between a bond's energy loss and its weight: +0.32 [+0.28, +0.34].
  W = 0.1 and 1.0 agree within 0.01.
- *Read as a local temperature at 4 MHz:* the near bonds give an asymmetry of 1.18 (quartiles 1.08 to 1.28),
  the top three 1.17, the whole bath 1.08 per realization (1.03 pooled, which is E027's number). Measured in
  the probe away from resonance at W = 0: 1.3 to 1.5 (K9).

![K3_bond_energy_vs_weight](figures/K3_bond_energy_vs_weight.png)
*Energy given up by each P1–P1 bond in one cycle against its weight in the NV-field spectrum, one point per
bond, with median and quartiles per bin; W = 0, 0.1 and 1. The vertical axis is linear near zero and
logarithmic beyond.*

**Dispatcher's reading.**
- *The medians rise from zero to about 0.001 MHz over five decades of weight and then stay flat;* the cloud
  is far wider than the trend, and the bonds of largest weight give no more than those of moderate weight.
  Three panels that cannot be told apart: W up to 1 does nothing here.
- *So at weak disorder the energy does not come from the NV's neighbourhood.* Four fifths of it sit in bonds
  that the NV-field spectrum hardly weights. That agrees with K9's broad, flat change at W = 0.
- *The fourth contradiction of E051 stays open.* Even the bonds next to the NV, read as a local temperature,
  give 1.18 where the probe reads 1.3 to 1.5. The broad change at W = 0 is not paid for by energy, globally
  or locally, on this estimate. The estimate uses the infinite-temperature variance of the bond terms and
  ignores the S_z sectors.
- *The test that matters is W = 10 at F10:* does disorder move the energy change onto the near bonds, as the
  probe's confinement to ω_c suggests? Prediction on file (queue.md at commit 50bb151): the bonds of the two
  nearest P1s carry at least half, rank correlation at least +0.5. At W = 0 that would have failed (met in
  10 % and 1 % of realizations).

Report `reports/E053_dynamite.md`, numbers `reports/E053_numbers.json`, script
`scripts/ar_E053_bond_energy_vs_weight.py`.

**E053b on sweep block E (2026-12-18, `discard` of the dispatcher's prediction).** The same bond analysis at
W = 5 and 10 (one cycle at 4.0 MHz, r309 to 318 × 50 initial states; script 729d60f, a copy of E053's with
only the data source changed; own table committed as 5027b1f before the prediction in `queue.md` at
50bb151 was opened).

| W | n | bath energy change (MHz) | share on bonds of the 2 strongest P1 | ρ(−ΔE, weight) |
|---|---|---|---|---|
| 0 (E053) | 150 | −1.03 | 0.20 [0.16, 0.25] | +0.32 [0.28, 0.34] |
| 5 | 10 | −0.54 | 0.12 [0.06, 0.39] | +0.23 [0.16, 0.42] |
| 10 | 10 | −0.20 | 0.13 [−0.06, 0.43] | +0.10 [−0.01, 0.33] |

- *Prediction (dispatcher, on file 2026-12-17 23:21): at W = 10 the share is at least 0.5 and ρ at least
  +0.5.* Both fail; the upper ends of both intervals are below 0.5. With disorder the change is less
  concentrated on the bonds next to the NV, not more, and the bath gives up five times less energy.
- *Seen, not asked:* per seed at W = 10 the share is about zero in 309, 310, 312, 317 (four of the five
  seeds of K12 that carry the narrow spectral change) and large in 311 (0.27), 313 (0.22), 314 (0.54),
  316 (0.78), the strongly tilted ones; 315 has 0.32, 318 −0.09. After the fact, ten seeds.

![K3_bond_energy_vs_weight_blockE](figures/K3_bond_energy_vs_weight_blockE.png)
*Energy given up by each P1–P1 bond in one cycle against the bond's weight in the NV-field spectrum, W = 5
and W = 10, all bonds of 10 realizations; line: median and quartiles per bin.*

**Dispatcher's reading.** The median line lies on zero across six decades of weight and lifts only a little
above weight 1 MHz³, by about 0.0005 MHz per bond; the scatter of single bonds (±0.01 to 0.1) is far
larger and has both signs. There is no cloud rising to the right. At W = 10 the energy the bath loses in
one cycle is not taken from the bonds that the NV field couples to most; where it is taken from is open.
Ten realizations: the intervals are five times wider than at W = 0.

Report `reports/E053b_dynamite.md`, numbers `reports/E053b_numbers.json`.

**F10 step h (2026-12-18, `baseline`; corrects the block above).** The "bath energy change" of E053b
(−1.03 / −0.54 / −0.20 MHz) counted only the P1–P1 bonds. With the onsite term of the P1s included, the
seed median of the bath's energy change in one cycle at 4.0 MHz is **−1.04, −1.04, −0.48 MHz at W = 0, 5,
10**. So the bath gives up as much at W = 5 as at W = 0 and about half at W = 10; the dispatcher's "five
times less" above is wrong.

- *Which term carries it:* the P1–P1 Ising term at W = 0 (share 0.61 to 1.09 by seed), the onsite term at
  W = 10 (median share 0.70), both at W = 5 (onsite 0.39). The flip-flop part is small at every W.
- *Which bonds:* the top 3 bonds carry 0.66 to 0.68 of the summed |change| and the top 10 carry 0.88 to
  0.91, at every W; mostly the same bonds at W = 0, 5, 10. Geometry picks the bonds, W the amount.
- *Where:* in the five weak seeds the P1–P1 change sits on bonds 4 to 6 nm from the NV; in the other five
  more than half within 3 nm. Per-site onsite energies are not stored, so "where" is the bond part only.
- *The drop from W = 5 to 10 is the weak five* (−1.09 → −0.47); the other five go −0.99 → −0.84. In 313
  and 316 most of what the NV gains comes from the NV–P1 term, not from the bath.
- *Against the Theorist's E011 item 4 (not blind: the arm had opened E011 for step f before writing this
  script):* holds: onsite share above 0.5 at W = 10 (0.70); more bath energy leaves at W = 5 than at
  W = 10 in 9 of 10 seeds, ratio 1.41 (predicted about 1.5). Fails: sizes are about twice the predicted
  ones; 316 and 318 are not Ising-dominated (onsite 0.33, 0.59 against below 0.3); the largest flip-flop
  drop holds one of the three nearest P1 in 4 of 10 seeds (predicted 7); correlation of site with
  closeness +0.06 (predicted +0.46).

![F10_task3_bath_vs_W](figures/F10_task3_bath_vs_W.png)
*Left: bath energy change per seed against W (red: weak five). Middle: energy change by term, seed median.
Right: cumulative share of the bond changes, largest first.*

**Dispatcher's reading.** Left panel: the red lines stay level from W = 0 to 5 and then rise together to
−0.5 at W = 10; the blue lines barely move. Middle panel: the red points (Ising) go from −0.8 to −0.1
while the dark blue (onsite) go from 0 to −0.45: disorder moves the energy change from the bonds to the
sites. Right panel: the three curves coincide; three bonds carry two thirds at every W. This removes the
puzzle the dispatcher's failed prediction had left ("where is the energy taken from at W = 10"): from the
onsite term, which E053 did not look at. Not blind, ten seeds.

Reports `reports/F10_task3_compare.md`, `reports/F10_task3_table.md`; further figures
`figures/F10_task3_bond_vs_distance.png`, `figures/F10_task3_bond_maps.png`.

### K4 · At L = 7 the cooled state does not refill over 50 periods, and the echo train dies in about one period

**Owner.** Numerics (density matrix). Experiments: E003. Prediction: Theorist (E001).

**Claim (E003, density matrix, 2026-12-16; exact reset, 5 seeds 309–313, drive left on, 0.2 μs sampling).**
After m resets the resetting stops and the system evolves freely for 50 T.

- **No refill.** The NV energy stays below the m = 0 control by the same amount for 50 periods, in every seed,
  at every W and m.
- **The sharp echo repeats at 2T and is lost by 3T to 4T.** Ratio per period r ≈ 0.2 to 0.4.
- **No dependence of r on W is resolved**, and the point estimates go against the prediction.

**Numbers.**

| W | m | NV energy minus control, late window [40T, 50T], kHz (mean; median) | late minus early [2T, 5T] |
|---|---|---|---|
| 10 | 10 | −103.5; −83.3 | +0.26 ± 0.17 |
| 10 | 100 | −159.9; −104.0 | +0.19 ± 0.19 |
| 10 | 1000 | −172.2; −108.0 | −0.16 ± 0.24 |
| 5 | 1000 | −218.4; −199.7 | +0.29 ± 0.48 |
| 0 | 1000 | −150.8; −162.3 | −0.24 ± 0.45 |

Sharp echo at t = kT, W = 10, m = 1000, mean over 21 periods (kHz): k = 1: −64.1 ± 30.6 (per seed −8.2, −11.0,
−175.1, −48.3, −77.7; median −48.3). k = 2: −21.5 ± 15.5 (median −5.2). k = 3: −9.8 ± 5.1, inside the
background of 11. With the m = 0 control subtracted chain by chain: −59.1 ± 24.6, −18.2 ± 7.2, −5.9 ± 6.0.
Ratio r at m = 100, control subtracted, 68 % bootstrap over seeds: 0.43 [0.30, 0.50] (W = 0), 0.23 [0.19, 0.27]
(W = 5), 0.30 [0.23, 0.49] (W = 10).

**Against the prediction on file first (E001 a, Theorist).**

| Item | Predicted | Outcome |
|---|---|---|
| Echo train | same sign, r = 0.45 ± 0.10 at m ≥ 100, about −11 kHz at 3T | sign yes at k = 1, 2; r = 0.30 to 0.33, low side, intervals overlap; 3T agrees in size but is not resolved |
| Nothing above 3 kHz from 6T | | not testable, background 4 to 15 kHz |
| r smaller at W = 0 | r(0) ≤ 0.7 r(10) | **not supported**: r(0) − r(10) = +0.13 [−0.06, +0.19]; the inequality holds in 7 to 9 % of bootstrap samples |
| No refill | difference to control stays negative, keeps ≥ 0.8 of its maximum | **holds**: negative in every window of all 45 chains; late/max median 0.96 to 0.99, lowest seed 0.80 |
| Energy terms after the stop | no common sign, change below 2 sem | size holds (largest 1.7 sem) |

**Status.** `keep`: exact numerics, prediction on file before the run, figures below. Limits, from the owner:
the control subtraction was added after seeing the data (raw values are given next to it); r is carried by
seeds 311 and 313 (without 311, r at W = 10 moves from 0.30 to 0.47–0.49); the run went over the tier A
budget (42 min); the Theorist's extra reset at 50T was not done (needs a source change, tier B). **A closed
bath of six spins cannot refill, as the Theorist wrote beforehand, so this says nothing about L = 17.**

**A warning for every window mean in this project** (owner): at 1 μs sampling the NV oscillation aliases and
single window means are off by up to 22 kHz; a slow drift of 3 to 5 kHz in seed 311 vanished at 0.2 μs. The
same can affect window means of dynamite runs with dt ≥ 1 μs.

Report `reports/E003_density_matrix.md`; script `MBC_density_matrix/tools/autoresearch_E003.py` (that repo,
commit 0d268cf); data `MBC_density_matrix/data/echo_Tscan_L7_tail10` and `echo_Tscan_L7_tail50_dt02`.

![K4 refill](figures/E003_refill.png)

*NV energy minus the m = 0 control, mean over each period with ± 5 μs around kT left out, against time after
the last reset. Every seed and the mean.*

![K4 echo train](figures/E003_echo_train.png)

*Sharp echo S_k against k: every seed, mean ± sem, median, mean with the control subtracted, the predicted
envelope (pink) and the background (grey). Bottom row: the profile around kT for k = 1, 2, 3 at W = 10,
m = 1000.*

![K4 raw tail](figures/E003_tail_raw.png)

*Raw NV energy over the 50 T tail at 0.2 μs, every seed and the mean.*

**Dispatcher's reading.**
- Refill figure: supported without reservation. Every line is flat from the first period to the fiftieth; the
  mean does not move on the scale of the plot. Seeds 309 and 312 beat by up to ± 20 kHz with no trend. The
  level differs between seeds by a factor of ten (−30 to −430 kHz), so the mean level is a property of five
  seeds, but its constancy is seen in each one.
- Echo-train figure: the k = 1 point is clearly outside the grey band in every panel (−50 to −70 kHz); k = 2
  is outside it only in the mean, at −15 to −25; from k = 3 on the points are inside the band. So "repeats
  once, then gone" is what is shown, and r is a two-point statement. The steepest lines are one seed per row:
  313 at W = 0 and 5, 311 at W = 10.
- Bottom row: in seed 311 the fast part swings by ± 60 to ± 100 kHz at every sample around kT. Its −175 at
  k = 1 stands out of that; its −82 at k = 2 does not stand out by much, and at k = 3 the swings are larger
  than the point. The train beyond k = 1 therefore rests on the average over 21 periods and five seeds.
- Raw figure: the per-seed oscillation (several hundred kHz in 311 and 313) is 10 to 100 times the echo; no
  drift of any band over 50 T is visible. The figure shows the stationarity, not the echo.
- **What it means for the project question.** At this size the cold stays where it is once the resets stop,
  and the only memory of the reset period lasts one more period. The hole-lifetime question (Q2) cannot be
  answered at L = 7; it needs a bath that can refill (L = 13 to 17, tier B, no plan yet).

### K5 · At L = 7 the echo at t = T has the same sign in every seed, and its size is fixed by the NV–P1 couplings

**Owner.** Numerics (density matrix). Experiments: E008, E019, E021. Prediction: Theorist (E006, E018).

**Claim (E008, density matrix, 2026-12-16; exact reset, m = 100, 41 periods T = 120 to 280 μs, 0.2 μs).** Ten
new seeds (314–323), with the order and size of their sharp echo predicted from the couplings alone and
committed before the run (E006 part 1, commit 71e08b6 at 17:08; chains started 18:01).

**Numbers.**

| | W = 10 | W = 0 |
|---|---|---|
| Sign, new 10 seeds | negative in 10 of 10 | 10 of 10 |
| Sign, all 15 (m = 0 control for comparison) | 15 of 15 (control 8 of 15) | 15 of 15 (control 6 of 15) |
| Mean ± sem; median, all 15, kHz | −43.6 ± 11.7; −17.8 | −57.7 ± 13.4; −30.9 |
| Range of sizes, kHz | 3.8 to 140 | 6.0 to 149 |
| Spearman, measured size against predicted order, new 10 | +0.98 | +0.92 |
| Same against \|J₀ᵢ\|max | +0.95 | +0.90 |
| Echo above twice the seed's own background | 14 of 15 | 14 of 15 |

**Against the prediction on file first (E006 part 1, Theorist).**

| Item | W = 10 | W = 0 |
|---|---|---|
| Rank correlation ≥ 0.8, wrong below 0.6 | 0.98, holds | 0.92, holds |
| Seed 320 largest, wrong if not in the top two | first (−127) | second (−142; 321 is −149) |
| Strongly tilted seeds above weakly tilted, at most 2 of 25 pairs reversed | 0 | 1 |
| Negative in at least 9 of 10 | 10 | 10 |
| Size within the stated range for at least 5 of 7 seeds | 7 of 7 | **2 of 7, fails** |
| 314, 322, 323 below 10 kHz | **323 fails** (−12.5, mostly the broad part) | holds |
| Fast frequency within 10 % | 7 of 9 | 7 of 9 |

The dispatcher's weaker prediction (negative in at least 8 of 10, median between −5 and −65 kHz) holds at
both W (medians −16.3 and −28.1).

**Status.** `keep`: exact numerics, prediction on file before the run, figures below. This also lifts D2 from
"two seeds" to a property of the ensemble at L = 7. Limits, from the owner:
- The predicted tilt amplitude and |J₀ᵢ|max correlate at +0.99 across these seeds, so the run does not
  separate the Theorist's tilt picture from "the nearest P1 sets the size".
- The background also grows with the coupling (ρ = +0.92, +0.99), and the m = 0 control alone gives +0.50 and
  +0.71, so the rank correlation of the size is weak evidence by itself. The strong part is the common sign.
  Relative to its own background the echo does not grow with the coupling (ρ = −0.27, −0.43).
- The size factor of the prediction at W = 0 failed; by the Theorist's own rule the factor goes and the
  picture stays.
- Seen afterwards, not a planned test: the echo is larger at W = 0 than at W = 10 by 14.1 ± 6.2 kHz (paired,
  15 seeds, larger in 11 of 15).
- L = 7, one disorder draw per seed. No cross-code check with dynamite yet (queue rank 2).

Report `reports/E008_density_matrix.md`; script `MBC_density_matrix/tools/autoresearch_E008.py` (that repo,
commit b32ee3a); data `MBC_density_matrix/data/echo_Tscan_L7_newseeds`.

![K5 measured against predicted](figures/E008_measured_vs_predicted.png)

*Measured against predicted size of the sharp echo, one point per seed, bars = the seed's background. Red: new
seeds, predicted before the run. Blue: seeds 309–313, used for calibration.*

![K5 profiles](figures/E008_profiles_new_seeds.png)

*NV energy within ± 3 μs of t = T for the ten new seeds, mean over 41 periods, 20 μs running mean removed.
Blue: after 100 resets. Grey: m = 0 control. Band: background.*

**Dispatcher's reading.**
- First figure: supported. The red points follow the diagonal over two decades at both W. Two things the
  rank correlation hides: at W = 10 every seed predicted below 10 kHz lies above the line, by a factor of 2
  to 18 (323: predicted 0.7, measured 12.5), so the prediction is too small for weakly coupled seeds; and the
  background bars of 318 (W = 10) and 319 (W = 0) reach half the value.
- Second figure: this changes how "sharp echo" should be read. In most seeds the point at t = T is not an
  isolated dip. It is the central trough of an oscillation that fills the whole ± 3 μs window and is several
  times larger than the control (315 at W = 0: ± 20 kHz against ± 2). In 315 (W = 10), 317 and 318 the
  neighbouring troughs are as deep as the one at T, or deeper (318, W = 10: −85 next to −69). Because the
  curves are means over 41 different periods in the coordinate t − T, anything that survives is locked to the
  reset period. So what is established is a wave packet locked in phase to t = T with a trough at T, at least
  6 μs wide, and not a single-sample feature. Only 321 (W = 10), 314 and 316 show one dominant dip.
- 322 and 323 show no oscillation, only a smooth dip several μs wide: for weakly coupled seeds "sharp" and
  "broad" are the same thing, as the owner says.
- 320: the curve alternates sign from sample to sample, so 0.2 μs does not resolve it; only the point at T
  is meaningful.
- **For the owner, next time this is plotted:** the width of the locked packet (how far from T the
  oscillation stays above the control), which the ± 3 μs window does not show.

**Update, E019 (density matrix, 2026-12-16; analysis of the same scans, `discard`: not decisive at its own
resolution). Does the echo fall as the reset period grows?** Prediction on file first (E018, Theorist): no,
pooled change x̄ = (14 longest − 14 shortest periods)/mean within ± 0.25; a diffusing continuum would give
−0.55 or lower.

| Statistic | W = 10 | W = 0 | Planned? |
|---|---|---|---|
| Recorded echo, pooled over 13 seeds | −0.14 ± 0.19 | −0.06 ± 0.25 | yes, primary |
| Seeds with x < 0 | 7 of 13 | 7 of 13 | yes |
| Control subtracted | **−0.28 ± 0.12, 13 of 13 negative** | +0.02 ± 0.20 | yes, secondary |
| Difference between the two outcomes, ΔE₊ − ΔE₋ (m = 100) | **−0.00 ± 0.03** | −0.06 ± 0.04 | no, added after seeing the data |

The prediction is not contradicted, but the rival value is only 2.2 and 2.0 errors away for the recorded
echo, and the secondary statistic at W = 10 points the other way (flat to 240 μs, then 0.78 of the mean in
the last block). The outcome difference excludes a fall by half, but it was not the planned statistic. A fall
of 20 to 30 % at W = 10 is not excluded. Periods beyond 280 μs are being run (E021) with the statistic fixed
beforehand.

![K5 echo against period, per seed](figures/E019_trend_per_seed.png)

*x per seed with the predicted band (grey) and the continuum value (dotted); right: pooled values.*

![K5 echo against period, raw](figures/E019_echo_vs_period.png)

*Raw single-period echo s(T) against the reset period, every seed, both W; thick bars: means of the 14
shortest and 14 longest periods.*

**Dispatcher's reading.**
- First figure: no seed shows a trend on its own, as the Theorist said beforehand; every per-seed bar crosses
  zero or nearly. The pooled echo points are inside the band. The control-subtracted W = 10 point sits at the
  lower edge of the band with the smallest error of the planned ones. The outcome-difference points are on
  zero with bars smaller than the symbol. I read this as: no fall by half; a small fall at W = 10 open.
- Second figure, which matters beyond this test: at a single period the "echo" is not even fixed in sign. In
  seed 311 single periods run from −500 to +200 kHz around a mean of −140; in 319 from −250 to +190 around
  −33. The scatter from period to period is 2 to 5 times the mean. So "negative in 15 of 15 seeds" (K5) is a
  statement about the average over periods. At one fixed period and one seed the sample at t = T can have
  either sign. An experiment at one period would need the average over many NV centres to do what the
  average over periods does here; whether those two averages agree has not been tested.

**Update, E021 (density matrix, 2026-12-16, `keep`): at L = 7 the echo does not decay with the reset period
from 120 to 440 μs.** 1200 new chains at periods 284 to 440 μs; statistics and the prediction (the
dispatcher's: flat; E018 says the same) were fixed in the task before the run. R = mean over 284–440 divided
by mean over 120–240, pooled over 13 seeds.

| Statistic | W = 10 | W = 0 | Predicted | A decay fitted to E019's low block would give |
|---|---|---|---|---|
| (a) control-subtracted echo | 0.901 ± 0.067 | 1.026 ± 0.116 | ≥ 0.9, wrong if ≤ 0.8 | 0.51 |
| (b) difference between the two outcomes | **1.003 ± 0.025** | **1.000 ± 0.034** | 0.9 to 1.1 | 0.51 |
| (c) echo as recorded (no verdict) | 0.919 ± 0.107 | 1.088 ± 0.141 | — | 0.51 |

- (b) holds clearly. (a) at W = 10 passes its mark by 0.001; pooled the other way (also fixed beforehand) it
  is 0.884 ± 0.065, in the undecided zone. Neither is near "wrong". **An echo lower by 10 to 20 % at long
  periods at W = 10 is not excluded; a decay with a time of a few hundred μs is.**
- The trend in E019 (13 of 13 seeds) came from one low block, 244 to 280 μs (0.73), at the end of the old
  range. The blocks after it are 0.95, 0.85, 0.93, 0.87. Why that block is low is not known; the outcome
  difference shows nothing there.
- One seed (315, W = 10, 2 % of the weight) has an outcome difference that grows by 47 ± 10 % at long periods.
- The owner confirms the reading under E019: a single period is negative in 78 % (W = 10) and 83 % (W = 0) of
  cases; "15 of 15" is about the average over periods.
- Sum check on all 1200 new cases: 4 × 10⁻¹⁰ MHz. L = 7 only: a bath of six spins has no continuum, so this
  says nothing about a decay at L = 17, as E018 states.

![K5 echo against long periods](figures/E021_echo_vs_long_period.png)

*Echo in blocks of the reset period, divided by its mean over 120–240 μs. Faint: each seed. Bold: pooled.
Grey: predicted. Dotted: exp(−T/265 μs). Columns: control subtracted, outcome difference, as recorded.*

**Dispatcher's reading.** Supported. In the middle column the pooled points lie on 1 from 120 to 440 μs at
both W, with errors smaller than the symbols, while the decay curve has fallen to 0.4. In the left column at
W = 10 one point (260 μs) dips to 0.73 and the next four come back to 0.85–0.95: a dip, not a slope, though
all four sit slightly below 1. In the right column the single seeds scatter between −0.5 and 2.5, which is
why only the pooled value means anything there. The one rising faint line in the top middle panel is
seed 315.

### K6 · At L = 7 the two outcomes of a reset carry echoes of opposite sign at t = T; the recorded echo is what is left after they cancel

**Owner.** Numerics (density matrix). Experiments: E017. Prediction: Theorist (E014).

**Claim (E017, density matrix, 2026-12-16; exact, last reset resolved by outcome, earlier resets
non-selective, 41 periods, 0.2 μs).** After the NV is found in +X the NV energy has a maximum at t = T; after
−X it has a minimum. The non-selective echo of D1, D2 and K5 is their weighted sum.

**Numbers (W = 10, m = 1, kHz; prediction E014 on file first, commit 2eede14).**

| Seed | Weight of +X | ΔE₊ measured (predicted) | ΔE₋ measured (predicted) | Weighted sum = recorded echo |
|---|---|---|---|---|
| 309 | 0.059 | +68.6 (+41) | −5.7 (−3.0) | −1.4 |
| 310 | 0.061 | +98.5 (+50) | −7.3 (−3.4) | −0.8 |
| 311 | 0.421 | +303.6 (+242) | −293.4 (−233) | −42.3 |
| 312 | 0.169 | +119.1 (+121) | −24.5 (−16) | −0.6 |
| 313 | 0.304 | +390.6 (+215) | −196.1 (−127) | −18.1 |

- Check done before any branch number was looked at: P₊E₊(t) + P₋E₋(t) equals the recorded curve at all times
  and for all observables, largest deviation 1 × 10⁻¹⁰ MHz over 2460 cases.
- Seeds 314–323 (W = 10, m = 1): ΔE₊ > 0 in 9 of 10 (323, almost no tilt: −0.8 ± 3.4), ΔE₋ < 0 in 10 of 10.
  At m = 100 and at W = 0: ΔE₊ > 0 in 14 of 15, ΔE₋ < 0 in 15 of 15, in every case.

**Against the prediction.** All four "wrong if" conditions of E014 are not met: no seed with ΔE₊ ≤ 0, none
with ΔE₋ > 0, the difference above the stated floor in 5 of 5, rank order identical (ρ = 1.0). ΔE₊ inside
its range in 5 of 5; ΔE₋ in 3 of 5. Off: the survival factor (0.37 to 0.69 against 0.35) and the branch
weight (inside the range only for 311). The rival reading, both branches negative and equal to the recorded
echo, fails in 5 of 5.

**Seen after the fact (owner): why the recorded echo grows with the number of resets.** Means over 15 seeds:

| W | m | +X part P₊ΔE₊ | −X part P₋ΔE₋ | Sum | Share of the −X part cancelled (median) |
|---|---|---|---|---|---|
| 10 | 1 | +44 | −52 | −8 | 0.75 |
| 10 | 100 | +38 | −82 | −44 | 0.26 |
| 0 | 1 | +24 | −40 | −16 | 0.37 |
| 0 | 100 | +26 | −84 | −58 | 0.12 |

The −X part grows with m in 14 of 15 seeds (W = 10) and 15 of 15 (W = 0); the +X part does not. The model of
E014 cancels exactly and takes the remainder from data, so this growth has no explanation yet.

**Status.** `keep`: exact numerics, prediction on file before the run, identity check, figures below.
- **Prior work.** The opposite combs in the two outcomes and the conditional revival are known for a
  non-interacting bath (Çakır and Takagahara 2008). What this adds: the same in an interacting dipolar bath,
  and that the unconditional echo is the uncancelled remainder, which grows with m through the −X branch.
- ΔE₊ and ΔE₋ are tied by the sum rule; with the recorded echo small there is one free number per seed.
- L = 7, one disorder draw per seed, only the last reset resolved.
- Correction to K5 from the owner: the 4 to 9 μs "background" contains locked signal, so "318 below twice
  its background at W = 10" was too strict; against the level expected from averaging 41 unrelated periods
  its echo is 5.7 times. 319 at W = 0 stays unresolved (1.8 times).

Report `reports/E017_density_matrix.md`; scripts `MBC_density_matrix/tools/autoresearch_E017*.py` (that repo,
commit 163c21a); data `MBC_density_matrix/data/echo_branches_L7`, `echo_Tscan_L7_newseeds_m1`.

![K6 branch profiles W = 10](figures/E017_branch_profiles_W10.png)

*Raw NV energy around t = T, mean over 41 periods, seeds 309–313 at W = 10. Red: after outcome +X. Blue: after
−X. Grey: both, as recorded. Top m = 1, bottom m = 100.*

![K6 measured against predicted](figures/E017_measured_vs_predicted.png)

*Measured against predicted ΔE₊ and −ΔE₋ at W = 10, m = 1. Horizontal bars: range of E014. Vertical: background.*

![K6 branch profiles W = 0](figures/E017_branch_profiles_W0.png)

*The same as the first figure at W = 0.*

![K6 branch profiles, new seeds](figures/E017_branch_profiles_W10_new_seeds.png)

*The same at W = 10 for seeds 314–323.*

**Dispatcher's reading.**
- The claim is visible in the raw curves without any processing: in every panel of seeds 309–313 the red
  curve has a maximum at the dashed line and the blue one a minimum, at both m and both W. The grey curve
  lies on the blue one where the +X weight is small (309, 310) and between the two where it is large (311).
- Second figure: all ten points lie on or above the diagonal, within the bars for +X; the two weakest seeds
  are above the predicted range for −X. The prediction is on the low side throughout, by up to a factor 2.
- What kind of feature it is depends on the coupling. In the weakly coupled seeds (309, 310, 314, 315, 316,
  319) the +X branch is an oscillation of constant amplitude across the whole ± 4 μs window; the peak at T is
  no higher than its neighbours. There "ΔE₊" is the amplitude of a persistent oscillation whose phase is
  locked to the reset period, not a revival localized at T. In the strongly coupled seeds (311, 313, 320)
  there is a spike at T that stands out of the neighbouring samples. Both pass the test; they are not the same
  picture, and "echo" fits only the second.
- In several panels the +X branch also sits at a different mean level over the whole window (312, 313, 317,
  321: higher by 0.1 to 0.3 MHz; 309 at W = 0, m = 1 and 323: lower). The outcome changes the NV energy for
  the whole following period, not only at t = T. Not part of the test; nobody has looked at it.
- Bottom rows: at m = 100 the blue and grey curves show a clearer dip at T than at m = 1 (309, 310, 312), while
  the red ones look the same. This is the owner's "the −X part grows" seen directly.
- Seed 320: sample-to-sample sign changes, 0.2 μs does not resolve it; only the point at T counts.

### K7 · At L = 7 the bath stores the period of the earlier resets: the echo appears at that period, not at the last one

**Owner.** Numerics (density matrix). Experiments: E023. Prediction: Theorist (E020).

**Claim (E023, density matrix, 2026-12-16; exact, numpy chain checked against the C++ code to 4 × 10⁻¹¹ MHz,
15 seeds, 41 periods, both W).** The growth of the echo with the number of resets (D2, K6) is a pattern
locked to the period of the earlier resets and kept in the bath. A colder bath alone does not give it.

**The test that separates the readings (prediction E020 on file first, commit bd1a4ff).** Resets 1 to 99 at
period T′ = T ± 40 μs, the last period equal to T.

| Recorded echo, mean over 15 seeds, kHz | W = 10 | W = 0 |
|---|---|---|
| all 100 resets at T, read at t = T | −43.6 | −57.7 |
| one reset, read at T | −7.8 | −16.0 |
| earlier resets at T′, **read at t = T** | **−2.2** | **−12.7** |
| earlier resets at T′, **read at t = T′** | **−35.2** (negative in 15 of 15) | **−38.9** (15 of 15) |
| 100 resets at T, then 10 periods of waiting, one more reset | −36.5 (0.84 ± 0.03 of m = 100) | −35.4 (0.61 ± 0.08) |

- The −X part at t = T falls to 0.86 ± 0.09 (W = 10) and 0.88 ± 0.11 (W = 0) of its one-reset value: predicted,
  holds. "Cold bath only" required it to stay at its m = 100 value; it is at 0.55 ± 0.07 and 0.42 ± 0.06 of
  that: excluded. The bath is equally cold in both protocols.
- Where it is stored. Keeping only the populations of the eigenstates of the P1-only Hamiltonian keeps 79 %
  and 72 % of the −X part (predicted ≥ 70 %, holds) but only 44 % and 47 % of the grown part (predicted
  ≥ 60 %, **missed**; "wrong" was below 30 %). At W = 10 the −X part is then 1.250 times its one-reset value,
  exactly on the "wrong" mark. In the z basis the growth is lost at W = 0 (gap to the eigenbasis test
  0.41 ± 0.07 against a predicted < 0.2: **fails**).
- After the fact (owner): the populations of the eigenstates of the full Hamiltonian, NV included, which are
  exactly conserved, give −36.0 (0.83 ± 0.04 of m = 100) at W = 10 and −35.9 (0.62 ± 0.07) at W = 0, against
  +0.6 and +3.4 at m = 1. At W = 10 that plus the one-reset echo is −43.8 against −43.6 recorded.
- Dependence on m at W = 10: all of E020's items hold (branch weight inside its range in 8 of 8 seeds, +X part
  not growing, m = 1000 within 15 % of m = 100). At W = 0 the +X part grows by more than 10 % in 6 of 8
  seeds, which the prediction does not give.

**Status.** `keep` for the cross-period result: exact numerics, prediction on file before the run, identity
checks, figures below. The Theorist's mechanism (a comb in conserved populations) is supported in kind; its
statements on the basis are partly wrong, as listed.
- Prior work: a revival conditioned on post-selected outcomes is known for a non-interacting bath (Çakır and
  Takagahara 2008). An unconditional echo that follows the period of earlier resets was not found in the
  literature pass; that pass was four papers and seventeen searches.
- **L = 7.** Exact conservation and the absence of refill are properties of a six-spin bath. Nothing here
  says how long the stored pattern lives at L = 17. Only T′ − T = ± 40 μs was tried. The means are dominated
  by a few strongly coupled seeds; 320 and 321 at W = 0 keep 45 % and 32 % of the echo at T. The direction of
  the pumping (why −X grows) is not derived.

Report `reports/E023_density_matrix.md`; scripts `MBC_density_matrix/tools/autoresearch_E023*.py`; data
`MBC_density_matrix/data/echo_restart_L7`.

![K7 echo follows the earlier period](figures/E023_echo_follows_earlier_period.png)

*Recorded echo per seed divided by its value after 100 resets at T. Grey: one reset. Green: earlier resets at
T′ = T ± 40 μs, read at T. Red: the same chains read at T′.*

![K7 parts per seed](figures/E023_parts_per_seed.png)

*−X part and +X part of the echo per seed for every case; right: means over seeds with the predicted bands.*

![K7 branch profiles W = 10](figures/E023_branch_profiles_W10.png)

*Raw NV energy around t = T by outcome, seeds 309–313, W = 10. Rows: one reset, 100 resets, restart without
coherences in the bath eigenbasis, in the z basis, and earlier resets at T ± 40 μs.*

![K7 branch profiles W = 0](figures/E023_branch_profiles_W0.png)

*The same at W = 0.*

**Dispatcher's reading.**
- First figure: the claim is there seed by seed. At W = 10 the green points sit on the grey ones near 0 to
  0.2 in all 15 seeds, and the red ones at 0.8 to 1.0 in 13 of 15 (321 at 0.5, 311 at 0.7). At W = 0 it is
  less clean: the green points of 316, 317, 320, 321 are at 0.3 to 0.55, no lower than their one-reset
  points, so in those seeds one reset already gives a third to a half of the echo, and for 320 the red point
  (0.35) is below the green one. The statement "the echo follows the earlier period" holds for the ensemble
  and for most seeds, not for every seed at W = 0.
- Second figure, right panels: the mean for the cross-period case lies inside its predicted band at both W;
  the eigenbasis restart lies just above its band, the z-basis restart misses it at both W and by a factor
  of three at W = 0. The bars are the spread over seeds, so the bands and the misses are about means carried
  by three or four seeds. In the left panels the cross-period points (green) fall on the one-reset points
  (grey) across two decades of size.
- Raw profiles, W = 10: in the bottom row (earlier resets at T ± 40 μs) the grey and blue curves of 309, 310
  and 312 are flat through t = T, where the m = 100 row shows a dip; the red +X curve is unchanged in every
  row. So what the earlier resets add sits in the −X branch and is gone when their period differs, which is
  K6's "the −X part grows" taken away again. In 311 the sharp feature at T remains in every row, as expected
  for a seed where one reset alone gives a large echo.
- Raw profiles, W = 0: the z-basis row is visibly flatter in blue and grey than the eigenbasis row (309, 310,
  312), in line with the failed z-basis prediction: at W = 0 the store is not in z-configurations.
- **What it means.** The reset train writes its own period into the bath, and the bath gives it back after
  the last reset at that period, even ten periods later. At this size it is a property of conserved
  populations of the whole system, so it cannot decay. Whether a bath that can relax (L = 17) keeps it, and
  for how long, is the same open question as the lifetime of the hole (Q2), seen in the time domain.

**E024 scan (2026-12-18, `keep`; extends this finding from two mismatches to 151).** Resets 1 to 99 at
period T′ = T + δ, cycle 100 at period T, δ from 0 to ±3 μs in steps of 0.05 μs and on to ±40 μs; W = 10,
15 seeds, 41 periods; exact, checks to 2.6e-11 MHz (δ = 0 equals E017, δ = ±40 equals E023). W = 0 was not
run (it would have passed 30 min).

| read-out | at δ = 0 | mean over 15 seeds, as a fraction of the δ = 0 echo, at \|δ\| = 4, 10, 20, 40 μs |
|---|---|---|
| at t = T (the period of the last cycle) | 1 | +0.07 ± 0.05, 0.00 ± 0.04, −0.07 ± 0.05, +0.05 ± 0.04 |
| at t = T′ (the period of the 99 earlier resets) | 1 | 0.87 ± 0.03, 0.88 ± 0.06, 0.88 ± 0.03, 0.89 ± 0.04 |

- *Read at T the echo is lost within a fraction of a μs of mismatch,* not gradually: it oscillates with δ
  and first changes sign at 0.10 to 0.25 μs in the strongly tilted seeds (320, 311, 313), at 0.24 to 0.87 μs
  in eight more, later only in 316, 322, 323; never in 318.
- *The loss curve is the time profile of the ordinary echo:* correlation 0.85 ± 0.05 over |δ| ≤ 3 μs, at
  least 0.8 in 13 of 15 seeds. Mirrored or not cannot be told (the profile is symmetric).
- *Read at T′ nothing is lost* out to 40 μs: −35.6 kHz at 5 μs, −35.2 at 40 μs in the mean.

**Against the Theorist's E024** (on file 2026-12-16; table committed as 743e52e before the file was opened;
the arm had read the one-line summary in `queue.md`). Holds: the stored echo sits at T′; flat when read at
T′ (drop 1 %, allowed 30 %; level inside −29 to −43 kHz); the loss curve equals the profile of the
cross-period chain (11 of 13 seeds) and of the chain after 100 resets minus after 1 (10 of 13; needed 10).
No wrong-if line is met. Three targets are missed (`discard`, E024-scan b): the swing at half a tilt
period is shallow (−0.06 to −0.79, predicted −0.83 to −1.0; deep enough in 5 of 13, needed 9); the
frequency is the tilt frequency within 10 % in 8 of 13 (needed 9; the misses are all low, 314 and 316 at
half); the width is within a factor 2 in 7 of 13 with rank correlation 0.53 (needed 0.7): weakly tilted
seeds lose the echo 2 to 14 times faster than their tilt spread says (314: 1.2 μs against 17). The
dispatcher's own guess of 2026-12-16, a width of at least 6 μs, fails in most seeds (0.2 to 4 μs).

![E024scan_three_curves_3us](figures/E024scan_three_curves_3us.png)
*Echo against the mismatch δ = T′ − T, |δ| ≤ 3 μs, every seed. Blue: read at T. Red: read at T′. Grey: time
profile of the ordinary echo, mirrored.*

![E024scan_three_curves_40us](figures/E024scan_three_curves_40us.png)
*The same out to 40 μs.*

**Dispatcher's reading.**
- *First figure: blue lies on grey.* In 312, 314, 315, 316, 322, 323 the blue points follow the grey line
  within their bars over the whole ±3 μs. Shifting the period of the earlier resets by δ does to the echo
  what reading the ordinary echo δ later does. The blue curve crosses zero within 0.2 to 0.9 μs in most
  panels and keeps oscillating about zero.
- *Red stays down.* In every panel but 318 the red points sit at the δ = 0 level across the whole range,
  with ripples smaller than the blue swing.
- *Second figure: two flat bands.* Beyond a few μs blue is on zero and red on the stored level out to
  40 μs, in all 15 seeds. This is the clean statement: the bath remembers the period of the train, and the
  last cycle's own period does not matter.
- *318 is different.* Blue never changes sign and does not follow grey (correlation 0.20); red swings
  between about 0 and −110 kHz with a period near 1 μs. In this seed what is stored is read at T′ with a
  phase that depends on δ. Not understood.
- *321* keeps only half when read at T′ (0.49 to 0.63).
- *What the misses say:* the echo's shape in time is not the Fourier transform of a static distribution of
  tilt frequencies in the weakly tilted seeds; it is narrower. The arm names the flip-flops of E054 as a
  candidate. Open.
- L = 7, W = 10 only.

Report `reports/E024scan_density_matrix.md`, printed output `reports/E024scan_density_matrix_output.txt`,
scoring `reports/E024scan_vs_E024_score.py` and `reports/E024scan_vs_E024_output.txt`.

---

### K8 · At L = 17 a trajectory shows the echo at t = T with the sign of its preceding reset outcome; the mean over outcomes is zero within 1 kHz

**Owner.** Numerics (dynamite). Experiments: E029, E028, E030. Prediction: Theorist (E013b, E014).

**Claim (E029, dynamite, 2026-12-17; sampled trajectories, L = 17, W = 10, 4.0 MHz, chained cycles of the
traj_conv run, two blocks of 500 initial states, dt = 2 μs).** In every cycle that follows a reset, the NV
energy at the last point t = T is displaced upwards in the trajectories whose reset gave +X and downwards in
those whose reset gave −X. Cycle 1, which follows no reset, shows nothing. Weighted with the Born
probabilities of the two outcomes, the displacement cancels to the level of cycle 1.

**Numbers.** s(T) = E(T) − 2E(T − 2 μs) + E(T − 4 μs), NV energy, kHz, mean ± sem over trajectories.

| Seed, block | Cycle | fraction +X | after +X | after −X | difference |
|---|---|---|---|---|---|
| r312, 1 | 2 | 0.126 | +40.9 ± 0.6 | −9.6 ± 0.2 | +50.5 ± 0.7 |
| r312, 2 | 2 | 0.150 | +39.2 ± 0.6 | −9.6 ± 0.2 | +48.7 ± 0.6 |
| r312, 1 | 3, fresh draw | 0.094 | +49.0 ± 1.5 | −10.9 ± 0.7 | +59.9 ± 1.6 |
| r312, 2 | 3, fresh draw | 0.114 | +48.6 ± 1.4 | −9.4 ± 0.7 | +58.0 ± 1.6 |
| r313, 1 | 2 | 0.422 | +291.1 ± 0.9 | −259.8 ± 0.9 | +550.9 ± 1.2 |
| r313, 2 | 2 | 0.500 | +291.9 ± 0.9 | −261.1 ± 0.9 | +553.0 ± 1.2 |
| r313, 1 | 3, fresh draw | 0.456 | +280.0 ± 14.3 | −293.5 ± 13.3 | +573.6 ± 19.5 |
| r313, 2 | 3, fresh draw | 0.478 | +306.9 ± 13.8 | −253.8 ± 14.2 | +560.6 ± 19.8 |

- **Controls.** Cycle 1: mean s(T) = −2.2 ± 0.2 and −2.5 ± 0.2 (r312), +1.5 ± 0.6 and +1.0 ± 0.6 (r313). The
  same split at 160, 170, 180, 190 μs of cycles 2 and 3: at most 12 kHz, against 50 and 550 at T. At 198 μs it
  has the opposite sign, as a second difference must for a single displaced point at T.
- **Mean over outcomes, cycle 2, Born weights (the dispatcher's arithmetic on the owner's numbers).** r312:
  −2.03 and −2.23 against the cycle 1 level −2.18 and −2.46, so a net of +0.15 ± 0.25 and +0.23 ± 0.25 kHz.
  r313: +1.2 against +1.5 ± 0.6. The echo of the non-selective reset after one reset is zero within 0.3 kHz
  in r312 and within 1 kHz in r313, while the echo per outcome is 10 to 50 kHz and 260 to 290 kHz.
- **Outcomes were rebuilt, not read.** The August files do not store them. The owner recomputed each draw
  from the sampler of that code version (`default_rng(init_state_seed + offset).random() < prob_X`, with
  prob_X from the NV energy at the end of the previous cycle). Checks: no draw within 1e-9 of its threshold,
  the +X fraction agrees with the mean prob_X within binomial error, and the unsorted means reproduce the
  Theorist's I4 numbers exactly.

**Status.** `keep`. The prediction was on file before the run (`queue.md`, commit 4f78ca5, four minutes
before the analysis commit 4334b87): positive after +X, negative after −X, in both seeds and both cycles,
wrong if the signs agree or the difference is within errors. It holds at 29 to 750 errors, in two
independent blocks that agree within errors. Independent check: the exact density-matrix code found the same
sign rule at L = 7 (K6), and the code path of the t = T point was read (E028). Limits:
- dt = 2 μs: the value in kHz is a second difference on a coarse grid, not the depth of the echo. Width and
  shape are unknown at L = 17.
- Two seeds, one W, one cooling frequency.
- This is not the same-system cross-code check (the same L = 7 chain in both codes, queue rank 2). It is the
  same rule seen in two codes at two sizes.
- Prior work (E016): the conditional revival is known for a non-interacting bath (Çakır and Takagahara 2008).

**What it settles elsewhere.** I4: the "mean revival" that did not replicate is the echo of ±290 kHz weighted
by the sampled outcome fraction; a fraction of 0.42 in one block and 0.50 in the other gives the −27 and
+15 kHz that looked like a sign flip. The jump of the spread is the echo itself.

**Post hoc, not part of the claim.** In cycle 3 with a fresh draw, s(T) also depends on the outcome of the
reset before the last one, with similar weight:

| Seed, blocks 1 / 2 | (+, +) | (+, −) | (−, +) | (−, −) |
|---|---|---|---|---|
| r312 | +68 / +69 | +27 / +27 | +45 / +44 | −16 / −16 |
| r313 | +488 / +489 | +9 / +9 | +57 / +58 | −451 / −451 |

(first sign: reset at the start of cycle 2; second: at the start of cycle 3.) The two blocks agree to 1 kHz.
A reset two periods back still shows at the echo, which is the L = 17 counterpart of K7 in kind, and it
explains why cycle 3 with reused draws (N6) is larger: there the two outcomes are forced to be equal. Found
after looking, so it needs its own prediction before it counts.

![I4_echo_by_reset_outcome](figures/I4_echo_by_reset_outcome.png)
*s(t) over the last 50 μs of the cycle, mean ± sem, sorted by the outcome of the reset that started the cycle
(+X red, −X blue). Rows: r312, r313. Columns: cycle 1, cycle 2, cycle 3 with a fresh draw, cycle 3 with the
reused draw. Blocks pooled.*

**Dispatcher's reading.** Supported, and it needs no statistics to see. Cycle 1: a flat grey line with a
±3 kHz ripple (r312). Cycles 2 and 3: the red and blue lines run together for 45 μs and part at the last
point only, red up and blue down; in r313 by ±270 on a line that is otherwise flat at zero. The two groups
do not overlap, so the outcome alone fixes the sign for each trajectory. In r312 the red line (63 to 138
trajectories) starts to swing from 190 μs on, by ±10 to ±25 kHz with alternating sign: that is the second
difference ringing around one displaced point, plus possibly a width of a few μs that this grid cannot show.
The reused-draw column is visibly larger than the fresh one in both seeds, as the post hoc table says. What
the figure cannot show is the size of the mean over outcomes: that rests on the arithmetic above, with an
error of 0.25 kHz, and it is the number that matters for whether a reset without read-out shows an echo at
this size.

**E030 (dynamite, 2026-12-17, `keep` for the cancellation; the growth with the number of resets is seen in
one seed only): what is left when the outcome is not read.** Net s(T) = mean over outcome histories with
their Born probabilities, minus the cycle 1 level. Cycle 2: two groups. Cycle 3 with fresh draws: four
groups. Errors from the group means, the weights and the cycle 1 level; the weights add at most 0.05 kHz.
Report `reports/E030_dynamite.md`, numbers `reports/E030_numbers.json`, script `scripts/ar_E030_unread_echo.py`.

| Seed (blocks pooled) | after one reset | share of the outcome split | after two resets | change | nets at the control times, 160–190 μs |
|---|---|---|---|---|---|
| r312 | +0.18 ± 0.17 | 0.4 % | −0.10 ± 0.17 | −0.28 ± 0.24 | −0.28 to +0.65 |
| r313 | −0.10 ± 0.60 | 0.02 % | −2.11 ± 0.60 | −2.0 ± 0.85 | −0.51 to +0.82 |

kHz. r313 per block after two resets: −2.55 ± 0.85 and −1.71 ± 0.86.

Against the prediction on file first (`queue.md`, commit 7027667, from K6 at L = 7: net ≤ 0; after one
reset below 2 % of the split; more negative after two resets than after one, in both seeds):
- **Net ≤ 0: holds.** Nothing is positive beyond 2 errors.
- **Below 2 % after one reset: holds, with room.** 0.4 % and 0.02 %; at two errors above, 1.0 % and 0.2 %.
- **Growth from one reset to two: not met as written.** r313 moves by −2.0 ± 0.85 (2.4 errors) and ends
  3.5 errors below zero, in both blocks, outside its control band. r312 moves by −0.28 ± 0.24, inside its
  band. The rule said "in either seed", so by the letter this clause fails; what the data say is one seed
  yes at modest significance, one seed not resolved.

![I4_unread_echo_net](figures/I4_unread_echo_net.png)
*Net s(T), Born-weighted over outcome histories, minus the cycle 1 level, against the number of resets
before the cycle. Red: blocks pooled. Open: block 1 and block 2. Grey: range of the same quantity at 160,
170, 180, 190 μs.*

**Dispatcher's reading.** Supported as stated, and no more. After one reset every point of both seeds lies
inside its grey band and within one error of zero: an echo of ±40 and ±290 kHz per outcome leaves nothing
when the outcome is not read. After two resets the three r313 points sit at −1.7 to −2.6 with the band at
−0.5 to +0.8; the r312 blocks straddle zero (−0.38 and +0.19). So "the remainder grows with the number of
resets" at L = 17 rests on one seed, 0.4 % of its split, with a null band made of four control times. It
agrees in sign with K6 and D2 and is not yet a result. Two limits on what "nothing" means: s is a second
difference on a 2 μs grid, so it sees a displacement confined to the last sample and is blind to an echo
wider than a few μs (the broad echo of D1 would not show here); and the bound is for one W, one cooling
frequency, two seeds. What would settle the growth: chains with more cycles, where K6 expects the remainder
to keep growing. The cool_cycle chains exist, and the Theorist's prediction per outcome history is
on file (E032, `reports/E032_theorist.md`, not repeated here so that the arm sorts blind). One clause of it
can be checked already, since its author wrote it without reading E030: the unread echo after two resets
below 1.5 kHz in r312 and below 4 kHz in r313. Measured −0.10 ± 0.17 and −2.11 ± 0.60: it holds.

---

### K9 · After one cycle the ±X probe asymmetry is broad in probe frequency at W = 0 and confined to the cooling frequency at W = 10

**Owner.** Numerics (dynamite). Experiments: E044, E041, E045, E048, E052. Prediction: dispatcher (queue.md at commits 9e4d7be, 8d01d2a, 50bb151), Theorist (E043 section 6; queue.md at 29827da).

**Claim.** One cooling cycle at 4.0 MHz, then a +X or −X probe at frequency ω_d, L = 17, 150 realizations.
The ratio of the two tail rates, κ₊/κ₋ (fit-free, E007's definitions), is 1.55 to 2.26 at every probe
frequency from 1 to 8 MHz at W = 0. At W = 10 it is 1.80 ± 0.06 at 4.0 MHz and 1.12 to 1.19 at every point
0.5 MHz or more away. W = 5 lies between (1.70 on resonance, 1.32 to 1.43 away).

**Numbers.** Mean over realizations ± error over realizations; in brackets the share with an undefined tail
rate.

| ω_d (MHz) | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 1.0 | 2.07 ± 0.16 (37 %) | | |
| 2.0 | 2.26 ± 0.14 (12 %) | 1.61 ± 0.14 | 1.18 ± 0.03 |
| 3.0 | 2.01 ± 0.07 | 1.40 ± 0.03 | 1.14 ± 0.02 |
| 3.5 | 1.89 ± 0.06 | 1.90 ± 0.48 (median 1.31) | 1.19 ± 0.04 |
| 3.75 | | 1.40 ± 0.03 | 1.30 ± 0.10 |
| 4.0 | 2.15 ± 0.08 | 1.70 ± 0.02 | 1.80 ± 0.06 |
| 4.25 | | 1.39 ± 0.02 | 1.19 ± 0.02 |
| 4.5 | 1.75 ± 0.05 | 1.37 ± 0.02 | 1.15 ± 0.01 |
| 5.0 | 1.71 ± 0.04 | 1.37 ± 0.02 | 1.12 ± 0.01 |
| 6.0 | 1.63 ± 0.03 | 1.32 ± 0.02 | 1.12 ± 0.01 |
| 8.0 | 1.55 ± 0.04 | | |

Medians are 0.1 to 0.4 lower and have the same shape. The plateau ratio has no peak at 4.0 MHz.

**Prediction on file first** (dispatcher, commit 9e4d7be at 22:53:05; analysis commit 0a5d162 at 22:56:31):
at W = 0 the mean tail ratio stays above 1.5 over at least ±1 MHz around ω_c; at W = 10 it is below 1.2
everywhere more than 0.25 MHz from ω_c. Both hold. At W = 10 the points at 2.0 and 3.5 MHz are within one
error of the 1.2 line. A third clause (ratio 1 without a cooling cycle) was dropped before the run: for a
maximally mixed bath the two probe curves are equal by linearity, so it tests nothing, and no such run
exists.

**How blind the prediction was.** It was written after E041, which gave the tail ratio on the ±0.5 MHz fine
scan of 10 seeds (2.0 flat at W = 0; 1.1 with a peak of 1.6 at W = 10). The prediction extends that to a
range and a sample (150 realizations, 1 to 8 MHz) that had only ever been analysed with fitted times. It is
an extrapolation that could have failed, not a guess from nothing.

![N2_tail_ratio_width](figures/N2_tail_ratio_width.png)
*Tail ratio κ₊/κ₋ against probe frequency, log scale: single realizations (thin), median (dashed), mean with
error over realizations (red). Realizations with an undefined tail rate are left out.*

**Dispatcher's reading.**
- *The three panels differ in the level away from 4.0 MHz, not in the peak.* Left: the red curve lies near 2
  from 1 to 4 MHz and falls slowly to 1.55 at 8 MHz. Right: it lies at 1.15 and rises only at 4.0 MHz, with
  3.75 MHz half-way (1.30). The single realizations show the same: at W = 10 the bundle is tight around 1.1
  to 1.2 and nearly every line has the peak; at W = 0 the bundle is a wide band from 1 to 4.
- *The value on resonance is about the same at every W* (2.15, 1.70, 1.80). What disorder removes is the
  asymmetry everywhere else. N2 and N3 said "the resonance grows with W"; in fit-free form it is the
  background that shrinks.
- *What it does not show.* That the bath as a whole is colder at W = 0. A ratio of 2 at every frequency is
  far more than the energy removed in one cycle allows for uniform cooling (C6: β from the energy is 0.006
  per MHz, which gives a ratio of 1.02 at 4 MHz), and it falls with frequency where a thermal ratio would
  rise. The probe sees the NV's neighbourhood. The claim is about the width of what the NV sees.
- *Limits.* One cooling frequency. Files averaged over the initial states, so the errors are spreads over
  realizations, with heavy tails. Up to 38 of 150 realizations missing per point at W = 10 (unfinished July
  tasks); the mean over the realizations present at all points agrees within errors. The W = 0 point at
  4.0 MHz comes from a different job than its neighbours, so the small W = 0 peak here is not evidence by
  itself (E041 shows it in three seeds). At W = 0 and 1.0 MHz, 37 % of the realizations have no decaying
  tail; that mean is a selected sample. The W = 10 background is 1.12 to 1.19, not 1.
- *Same arm, same code.* The independent check is the prediction on file, not a second code.

Report `reports/E044_dynamite.md`, numbers `reports/E044_numbers.json`, script
`scripts/ar_E044_tail_ratio_width.py`.

**A second prediction, the Theorist's (E043 section 6), written without E044.** Its blindness rests on its
author's word: the task was sent at 22:55, E044's report was in the repository from 22:56, and the
Theorist's files are dated 23:00 to 23:02. Asked afterwards, the Theorist states that it opened no E044 file
before, while or after writing the section; its only contact was a listing of `reports/` at the start of the
task, which showed no E044 file. It predicts the median tail ratio of the weakly tilted seeds
r309, r310, r315, r317 outside 4.0 ± 0.25 MHz. Checked by the dispatcher from `reports/E044_numbers.json`
(medians only; redone by the arm in E048, see below):

| Median of the four seeds | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 1 to 2.5 MHz: predicted / measured | 1.05 to 1.35 / 1.16, 1.27 | 1.00 to 1.10 / 1.11 | 0.97 to 1.10 / 1.03 |
| 3 to 3.5 MHz | 1.15 to 1.6 / 1.25, 1.29 | 1.05 to 1.25 / 1.13, 1.18 | 1.00 to 1.10 / 1.03, 1.05 |
| 4.5 to 6 MHz | 1.15 to 1.6 / 1.26, 1.32, 1.29 | 1.05 to 1.3 / 1.18, 1.19, 1.12 | 0.95 to 1.10 / 1.04, 1.03, 1.02 |
| 8 MHz | 1.1 to 1.6 / 1.32 | | |

Every measured value lies in its predicted range except W = 5 at 2.0 MHz (1.11 against an upper end of
1.10). Neither wrong-if line is met: at W = 0 the median is 1.27 at 2 MHz and 1.32 at 8 MHz, not below 1.10
with a maximum at 4; at W = 10 no weak-tilt seed is above 1.2 away from the peak (largest 1.10). One
sub-clause fails: the W = 0 level was predicted to fall to half by 1.5 to 3.5 MHz on the low side; it is
still 1.16 at 1.0 MHz. The same check on all 32 realizations with a tilt below 0.1: median 1.30 to 1.50 at
W = 0 (17 to 27 of them above 1.2 at each frequency), 1.12 to 1.20 at W = 5, 1.03 to 1.10 at W = 10 with
none above 1.2 (largest 1.14) and 1.56 on resonance.

**Confirmed by the arm (E048, 2026-12-17, own script).** The medians above are reproduced; the Theorist's table
holds in 9 of 10 cells. Median tail ratio of the 32 realizations with a tilt below 0.1, with 95 % intervals
where given:

| ω_d (MHz) | 1 | 2 | 3 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W = 0 | 1.31 [1.16, 1.52] | 1.50 | 1.39 | 1.42 | | **1.65** [1.54, 1.74] | | 1.39 | 1.41 | 1.32 | 1.30 [1.24, 1.41] |
| W = 5 | | 1.12 [1.09, 1.15] | 1.14 | 1.17 | 1.20 | **1.45** [1.42, 1.52] | 1.19 | 1.18 | 1.19 | 1.16 | |
| W = 10 | | 1.03 [1.02, 1.04] | 1.04 | 1.06 | 1.10 | **1.56** [1.51, 1.62] | 1.07 | 1.05 | 1.06 | 1.04 | |

The background rises with the tilt at every W (W = 10: 1.03 to 1.10, 1.09 to 1.15, 1.16 to 1.43 for tilt
below 0.1, 0.1 to 0.5, above 0.5), and the peak at 4.0 MHz stands in every bin. At W = 0 the weak-tilt bin
has a peak too, 1.65 on a background of 1.30 to 1.50 that is flat from 1 to 8 MHz: a broad change with a
resonance on top, not a broad change only.

![K9_C2_reproduction](figures/K9_C2_reproduction.png)
*(a) Median tail ratio against probe frequency for realizations with tilt below 0.1 (filled, solid) and above
0.5 (open, dashed), three W. (b) Tail ratio against the spectral ratio S₁(+ω_d)/S₁(−ω_d) of the same seed,
r309 to r318; filled: on resonance; triangles: 3.5 and 4.5 MHz; dashed: equality.*

**Dispatcher's reading of the figure.**
- *(a), filled symbols:* three nearly flat lines at 1.03 to 1.06 (W = 10), 1.12 to 1.20 (W = 5) and 1.3 to
  1.5 (W = 0), each with a peak at 4.0 MHz of about the same height above 1. This is K9 in its cleanest
  form: the order of the three backgrounds is unambiguous and the intervals do not overlap.
- *(a), open symbols:* the tilted realizations sit higher at every W and fall with frequency at W = 0 (2.1
  at 1 MHz, 1.4 at 8 MHz). They carry the seed mean of 2. The W = 10 tilted line is at 1.2 to 1.3 with the
  peak at 1.9, so the confinement to ω_c is there too, on a larger background.
- *(b):* the filled red and light-blue points (on resonance, W = 10 and 5) lie along the dashed line between
  1.3 and 2. The filled dark points (W = 0) lie above it, up to 3.4 against 1.4. The red triangles lie to
  the right of the line: off resonance at W = 10 the spectrum shows more asymmetry than the tail.

*Why this subset matters (the Theorist's point):* in tilted realizations the tail ratio is not a clean
thermometer; the seed mean of 2 at W = 0 is carried by them. The weakly tilted ones give the cleaner
statement: at W = 0 the NV finds the bath changed at every frequency from 1 to 8 MHz (ratio 1.3 to 1.5); at
W = 10 only at the cooling frequency (1.56 against 1.03 to 1.07).

**Extended by E052 (2026-12-17, `keep`): the asymmetry is there when the probe starts; at W = 0 it also grows
during the probe.** Same files. Tail rates in two windows fixed by the dispatcher beforehand, 4 to 60 μs and
60 to 200 μs; median over the weakly tilted realizations (n = 24 to 32 per point).

| Window | W = 0, away from 4.0 MHz | W = 0 at 4.0 | W = 5, away | W = 5 at 4.0 | W = 10, 0.5 MHz or more away | W = 10 at 4.0 |
|---|---|---|---|---|---|---|
| early (4 to 60 μs) | 1.26 to 1.37 | 1.46 | 1.10 to 1.19 | 1.35 | 1.03 to 1.05 | 1.43 |
| late (60 to 200 μs) | 1.35 to 1.78 | 1.84 | 1.13 to 1.20 | 1.58 | 1.03 to 1.05 | 1.75 |
| early excess over full excess | 0.66 to 0.90 | 0.72 | 0.81 to 0.94 | 0.78 | 0.91 to 1.10 | 0.75 |

Two predictions were on file before the analysis commit (2b13eea, 23:23:52).
- *The dispatcher's (commit 50bb151, 23:21:44):* the early-window excess is at least half of the full-window
  excess at every W, on and off resonance. Holds at every frequency and W; the lowest value is 0.66 (W = 0,
  2 MHz).
- *The Theorist's (commit 29827da, 23:22:23, received before any E052 file existed):* (a) at W = 0 the early
  median away from resonance is at least 1.15: holds, 1.26 to 1.37. (b) At W = 0 the late window exceeds the
  early one, ratio minus 1 larger by a factor 1 to 2: holds in direction at all 8 frequencies; the factor is
  1.1 to 1.9 at 3 to 8 MHz and 2.4 at 1 and 2 MHz, where 13 to 34 % of the late-window ratios are
  undefined. (c) At W = 10 no difference between the windows: holds 0.5 MHz or more from resonance (1.03 to
  1.05 in both), **fails on resonance** (1.43 early, 1.75 late) and next to it (3.5 to 4.25 MHz: 1.09 to
  1.14 early, 1.04 to 1.05 late).

![K9_tail_ratio_windows](figures/K9_tail_ratio_windows.png)
*(a) Median tail ratio of the weakly tilted realizations in the early (filled) and late (open) window against
probe frequency, three W. (b) Median probe curves x₊(t) (solid) and x₋(t) (dashed) of the same realizations
at 2, 4 and 6 MHz; the dashed vertical line is the boundary between the windows.*

**Dispatcher's reading.**
- *(a): at W = 0 the filled line is already at 1.3 across the whole range and the open line lies above it;*
  at W = 5 and 10 filled and open coincide away from 4.0 MHz. So the order of the three backgrounds, which
  is K9, is in the state the probe meets, not something the probe builds.
- *(a), on resonance: the open symbol is above the filled one at every W.* Panel (b), middle, shows why at
  W = 10: after about 60 μs the −X curve (dashed red) stops falling near 0.75 while the +X curve keeps
  falling to 0.66. The NV that probes from the cooling side runs out of what it can take. At W = 0 (dark
  curves) both keep falling and separate steadily.
- *(b), right, 6 MHz:* at W = 10 the two red curves lie on top of each other for 200 μs; at W = 0 the dark
  pair separates gradually over the whole probe. That is the growth the Theorist predicted, seen directly.
- *(b), left, 2 MHz:* a drop to 0.6 to 0.7 within 5 μs at every W (the plateau, K2), then at W = 0 the −X
  curve flattens near 0.2. Ratios taken there rest on a small remainder.
- *Next to resonance at W = 10 the peak is wider early than late* (3.75 MHz: 1.14 against 1.04). A probe
  0.25 MHz away still feels the slice in the first 60 μs and not after. Neither prediction covered this.
- *What it means for a lifetime run:* at W = 0 the bath keeps changing during the 200 μs of the probe, so a
  probe of this length does not read a frozen state there. The Theorist's fourth change to the E036 spec
  (read the tail in windows) is needed.

Report `reports/E052_dynamite.md`, numbers `reports/E052_numbers.json`, script
`scripts/ar_E052_tail_ratio_windows.py`.

**Added by E045 (2026-12-17): per realization, the background follows the couplings and the peak does not.**
Same 150 realizations and tail ratios; couplings rebuilt from the point seeds (the tilt ⟨sin²θ⟩ of r309 to
r318 reproduces E027's values). Background B = median tail ratio of the points 0.5 MHz or more from 4.0 MHz;
peak contrast K = tail ratio at 4.0 MHz over B. Dispatcher's prediction on file first (commit 8d01d2a).

| Spearman ρ [95 % interval] | W = 10 | W = 5 | W = 0 |
|---|---|---|---|
| B against the nearest coupling | +0.65 [+0.52, +0.75] | +0.47 [+0.32, +0.59] | +0.17 [−0.01, +0.34] |
| K against the tilt | +0.15 [−0.03, +0.33] | −0.07 [−0.25, +0.12] | +0.08 [−0.11, +0.26] |
| plateau ratio c₋/c₊ against the tilt | +0.73 [+0.62, +0.81] | +0.53 [+0.37, +0.67] | +0.37 [+0.20, +0.52] |
| median K (quartiles) | 1.47 (1.36 to 1.62) | 1.22 (1.15 to 1.34) | 1.15 (1.09 to 1.23) |
| median B | 1.10 | 1.28 | 1.64 |

- *Clause (i), B ranks with the nearest coupling, ρ ≥ +0.4:* holds at W = 10 and W = 5, fails at W = 0.
  This is K1 in fit-free form on 15 times the sample; logged as `keep` under K1.
- *Clause (ii), the peak falls with the tilt, ρ ≤ −0.3:* **fails at every W**; every interval excludes −0.3.
  At W = 10 the median K is 1.48 for the 32 realizations with tilt below 0.1 and 1.60 for the 25 with tilt
  above 0.5. Logged as `discard`.
- *Clause (iii), the realizations with no decaying tail on resonance are the strongly tilted ones:* holds,
  median tilt 0.92 against 0.24 for the rest (12, 11, 9 realizations).
- Tilt and nearest coupling give the same ρ to 0.02 in every row; this sample cannot tell them apart.

![K9_peak_vs_couplings](figures/K9_peak_vs_couplings.png)
*Per realization, three W: peak contrast K (top), background tail ratio (middle) and plateau ratio at
4.0 MHz (bottom), against the tilt (left) and the nearest NV–P1 coupling (right).*

**Dispatcher's reading.**
- *Top row: a flat band.* The red points (W = 10) lie between 1.2 and 2 at every tilt from 0 to 0.9, above
  the blue ones (W = 0, 5) which lie between 1.0 and 1.4. No slope in either panel. A handful of values of 3
  to 9 sit at large coupling where the background is near 1.
- *Middle row: this is where the couplings act.* At W = 10 the background hugs 1.0 to 1.2 for couplings
  below 3 MHz and reaches 1.3 to 1.8 above 10 MHz. At W = 0 it is a wide cloud from 1 to 3.5 with little
  order.
- *Bottom row:* the plateau ratio is 1.00 within the symbol size for tilt below 0.1 and for couplings below
  2 MHz, and fans out above. E041's exception to "c₋/c₊ = 1" is general.
- *So the peak at the cooling frequency is nearly universal at W = 10:* contrast 1.47, quartiles 1.36 to
  1.62, in 138 of 150 realizations, whatever the NV's neighbourhood. I predicted the opposite, from C6.
- *This is in tension with C6 and E031.* There the spectrum S₁/S₀ shows a slice at ω_c in the five weakly
  tilted seeds and none in the tilted ones. Here the probe shows a peak at ω_c in both kinds. Either the
  spectral statistic loses the slice under the broad tilt, or the probe peak is not the same thing as the
  spectral slice. Put to the Theorist (E046).

**F10 step g (2026-12-18, `baseline`): the same statement on ten seeds at nine cooling frequencies.**
"Diagonal" = cooled and probed at the same ω (sweep blocks B, C, D2 probes); "off-diagonal" = cooled at
4.0 MHz and probed at ω (the July sets). Seed medians of the tail ratio:

| W | diagonal, 1 to 8 MHz | off-diagonal, 2 to 6 MHz | diagonal over off-diagonal |
|---|---|---|---|
| 0 | 1.6 to 2.3 | 1.4 to 1.9, falling with ω | 1.07 at 1 MHz, rising to 1.49 at 8 |
| 5 | 1.4 to 1.7 | 1.17 to 1.27 | 1.21 to 1.42 |
| 10 | 1.4 to 1.9 | 1.03 to 1.14 | 1.43 to 1.67 |

- Cooling and probing at the same frequency gives a tail ratio of 1.4 to 2.3 at every frequency from 1 to
  8 MHz and every W: the effect at 4.0 MHz is not special to 4.0.
- Off the cooled frequency it depends on W: almost nothing at W = 10, about as much as on it at W = 0.
  The frequency selectivity of one cycle grows with disorder, as K9 states.
- The plateau ratio is 1.00 to 1.05 in both; the fraction of NV energy gone after the probe differs by at
  most 2 %.
- Over seeds and frequencies the diagonal tail ratio does not rank with S₁(+ω_c)/S₁(−ω_c) (rank
  correlation −0.06, +0.08, +0.16 at W = 0, 5, 10; +0.23 to +0.58 in the weak five), although the medians
  agree at W = 5 and 10 (K13).
- *Against the Theorist's E011 item 3 (not blind):* the diagonal over off-diagonal ratio of 1.15 to 1.6
  holds at W = 5 and is slightly above at W = 10. Its background fails: the off-diagonal ratio does not
  rise as exp(0.047 ω); it is flat at W = 5 and 10 and falls at W = 0 (1.94 → 1.38), which triggers that
  wrong-if line.

![F10_task2_diag_offdiag](figures/F10_task2_diag_offdiag.png)
*Top: tail ratio, seed median with quartiles; red: cooled and probed at ω; blue: cooled at 4.0, probed at
ω; thin lines single seeds. Bottom: their ratio, all ten seeds and the weak five.*

**Dispatcher's reading.** Top right (W = 10): the red line sits at 1.5 to 1.9 across the whole range and
the blue squares lie on 1.03 to 1.14; top left (W = 0): red and blue overlap within their bars up to
4 MHz. Bottom row: the ratio is on 1.1 to 1.2 at W = 0, 1.2 to 1.3 at W = 5, 1.5 to 1.7 at W = 10 (2.1 at
2 MHz in the weak five). The two arms use different initial states and the off-diagonal arm stops at
6 MHz. The thin lines of single seeds reach 3 to 4 at W = 0 and 5: the medians are steady, single seeds
are not.

Reports `reports/F10_task2_compare.md`, `reports/F10_task2_table.md`; second figure
`figures/F10_task2_TR_vs_spectral.png`.

---

### K10 · At L = 7 the echo at t = T does not need the drive at 4.0 MHz, and its change with the drive follows the NV tilt, not the nearest P1 alone

**Owner.** Numerics (density matrix). Experiments: E025. Prediction: Theorist (E001 b, E018).

**Claim.** Exact density matrix, L = 7, 100 resets, 41 reset periods, seeds 309 to 323, drives ω = 3, 4, 5 and
8 MHz, W = 10 and W = 0. The recorded echo at t = T is negative in 15 of 15 seeds at every drive and both W,
and sits within 0.1 μs of T in 12 to 13 of 15. From 4 to 8 MHz it grows in the strongly coupled seeds and
halves in the weakly coupled ones.

**Numbers (W = 10).**

| ω (MHz) | echo, mean of 15 seeds (kHz) | mean of 309 to 313 | ratio to 4 MHz (309 to 313) | tilt model |
|---|---|---|---|---|
| 3 | −40.1 | −56.9 | 1.05 ± 0.13 | 0.91 |
| 4 | −43.6 | −54.3 | 1 | 1 |
| 5 | −42.7 | −50.7 | 0.93 ± 0.17 | 1.05 |
| 8 | −53.7 | −75.3 | 1.39 ± 0.21 | 1.07 |

Change from 4 to 8 MHz: strong seeds (311, 320) × 1.53 ± 0.27, weak seeds (309, 310, 314, 315, 316) × 0.47 ±
0.10; their ratio Q = 3.26 (95 % interval 1.94 to 5.69). At W = 0: Q = 4.99 (3.25 to 8.13). The outcome
difference (+X branch minus −X branch), whose errors are 5 to 10 times smaller, gives Q = 2.28 (2.11 to 2.46)
against a tilt-model value of 2.12. Checks: outcome-weighted sum equals the non-selective curve to 1e-14;
the 4 MHz column equals E017 to 2.6e-11; the C++ code agrees at 3, 5 and 8 MHz to 2.6e-11.

**Predictions on file first** (Theorist, 2026-12-16; the arm's table was committed as 2f21cc9 before the two
prediction files were opened, with thresholds fixed in its repository on 2026-12-16, commit f60eafc).
- *E001 b, the echo survives off resonance at 3 and 5 MHz:* holds. Wrong-if was "below 25 % of the 4 MHz
  value, moved from T, or oscillating at the drive frequency"; measured 105 % and 93 %, at T, and the fast
  frequency on the +X branch is within 10 % of the tilt frequency in 15 and 14 of 15 seeds, in none nearer
  to ω/2π.
- *E001 b per seed (changes of 20 %):* not decided; the per-seed errors are 0.2 to 1.2.
- *E018, the 8 MHz drive separates "tilt amplitude" (Q = 2.3 to 2.9) from "nearest P1 alone" (Q = 1), with
  the line drawn beforehand at 1.6:* tilt, at both W; 1 lies outside the 95 % interval.

![E025_echo_vs_drive](figures/E025_echo_vs_drive.png)
*Echo at t = T against the drive, one panel per seed, W = 10: recorded (filled) and with the m = 0 control
subtracted (open). Red: tilt amplitude scaled from the 4 MHz point. Dotted: nearest P1 alone (no change).*

![E025_change_at_8MHz](figures/E025_change_at_8MHz.png)
*Value at 8 MHz over value at 4 MHz against the largest NV–P1 coupling, every seed, both W. Left: recorded
echo. Right: outcome difference. Red bars: tilt model.*

**Dispatcher's reading.**
- *First figure: every point in every panel is below zero.* The echo is not a resonance effect of the
  4.0 MHz drive. In the two strongest seeds (311, 320) it deepens towards 8 MHz along the red line; in 309,
  314, 316 it shrinks along it. The dotted line is wrong in most panels.
- *The red line fails seed by seed at 8 MHz:* 313 goes to −180 where the line says −65; 317 to −48 against
  −13; 312, 315 and 318 shrink more than the line. The arm's χ² is 52 for 12 degrees of freedom. The tilt
  picture gives the order of the seeds, not the size of each.
- *Second figure, right panel: this is the clean evidence.* The outcome difference follows the red bars
  from 0.5 at couplings of 1 MHz to 1.5 at 24 MHz with errors smaller than the symbols, crossing 1 near
  5 to 10 MHz. The left panel (recorded echo) scatters widely around the same trend.
- *Not in the picture:* the −X part stays at −81 to −85 kHz from 3 to 8 MHz while the probability of + falls
  3 to 5 times; and at W = 0 the strong seeds grow more than the tilt allows (Q = 4.99 against 2.3 to 2.9).
- *For the paper's two threads:* cooling at L = 17 is tied to the drive frequency (K9: the probe peak sits
  at ω_c). The echo is not: at L = 7 it is there at every drive, set by the tilt. They are different
  effects of the same reset. L = 7 only; no drive scan of the echo exists at L = 17.

Report `reports/E025_density_matrix.md`, printed output `reports/E025_density_matrix_output.txt`; further
figures `figures/E025_frequency.png`, `figures/E025_profiles_recorded.png`,
`figures/E025_profiles_outcomes.png`.

---

### K11 · At L = 7 the echo at t = T is set by the whole outcome history of the resets: it grows with the number of + outcomes, and a later outcome counts more than an earlier one

**Owner.** Numerics (density matrix). Experiments: E042. Prediction: Theorist (E040).

**Claim.** Exact density matrix, L = 7, ω = 4 MHz, reset to −X, 41 periods, every reset resolved into its
two outcomes, all 30 histories of one to four resets, seeds 309 to 313 at W = 10 (also W = 0 and seeds 314 to
323). The echo at t = T after a history is positive and large when the history holds many + outcomes,
negative when it holds none; the recorded echo of K5 and K6 is exactly the Born-weighted mean of these. For
equal numbers of +, the history with the later + has the larger echo. The probability of + at the next reset
moves the same way.

**Numbers (W = 10, kHz; error = scatter over the 41 periods / √41).**

| seed | `----` | `++++` | recorded after 4 resets (Born mean) | `+-` | `-+` | weight of the oldest outcome over the newest |
|---|---|---|---|---|---|---|
| 309 | −18.9 ± 1.9 | +230.8 ± 5.2 | −3.2 | +60.1 | +72.2 | 0.79 |
| 310 | −25.7 ± 3.1 | +266.3 ± 9.7 | −2.4 | +85.8 | +93.9 | 0.87 |
| 311 | −780.1 ± 16.7 | +788.7 ± 18.6 | −66.3 | +15.2 | +146.2 | 0.51 |
| 312 | −84.1 ± 7.1 | +332.0 ± 16.0 | −17.8 | +47.6 | +107.5 | 0.37 |
| 313 | −461.0 ± 12.9 | +1008.0 ± 16.8 | −35.0 | +162.1 | +203.1 | 0.81 |

- *Order.* Of the 170 pairs of histories with the same length and the same number of +, 121 differ by more
  than 3 errors (median 5.6 errors); the later + gives the higher echo in 161 of 165 pairs. The test and its
  threshold were fixed in the runner before the run (density-matrix repository, commit 5e30dda, 14:36:09;
  data 14:36; table 94758a9, 14:38:57). The last column is from an additive fit made after the fact
  (b₄/b₁ over four resets); its residual is 1.4 to 3.6 errors, so the outcomes are not exactly additive.
- *Probability of + at the next reset*, from four − to four +: 0.039 → 0.139, 0.047 → 0.161, 0.212 → 0.611,
  0.103 → 0.278, 0.137 → 0.625.
- *Checks.* Born weights sum to 1 to 3e-15; the weighted sum of the history curves equals the non-selective
  curve to 4e-15 MHz; the one-reset branches equal E017 to 1e-11; the C++ code agrees on the non-selective
  chain to 4e-12 (it cannot follow a selected outcome, so the histories are checked only through these).

**Prediction on file first** (Theorist, E040, committed f729b87 on 12-17; the arm committed its table as
94758a9 before opening it).
- *Holds, seven of eight wrong-if lines:* signs (40 of 40); growth for equal outcomes, `++`/`+` = 2.17,
  1.78, 1.63, 1.71, 1.73 against 1.7 to 2.05, and `++++`/`+` = 2.5 to 3.4 against 2.4 to 3.3; mixed
  histories, class values in the predicted ranges, the variant with the reset's own kick beats the one
  without; the step of the probability of + has the right sign and is within a factor 2 in 4 of 5 seeds;
  P(+,+) > P(+)² in 5 of 5; the recorded echo after 2 to 4 resets within 4 kHz.
- *Fails:* "the order of the outcomes does not matter" (the one statement E040 called new and testable only
  here). Its wrong-if (spread inside a class above 25 % of the one-reset split in at least 3 seeds) is met
  after three resets in 311, 312 and, by 0.2 errors, 309. E040's stated fallback, "if it fails, the later
  outcome counts more", holds. The assumption that breaks is that nothing is forgotten between cycles at
  L = 7.
- *Smaller than predicted in every seed:* the probability step (0.48 to 0.88 of it) and P(+,+) (6 to 26 %
  low); the all-− history saturates less in 311 and 313 (2.82, 2.37 against 1.8 to 1.95).

![E042_echo_by_history](figures/E042_echo_by_history.png)
*W = 10. Top: echo at t = T after each of the 30 histories against its number of + outcomes; colour =
number of resets. Bottom: probability of + at the next reset. Dotted: level with no reset.*

![E042_echo_by_history_W0](figures/E042_echo_by_history_W0.png)
*The same at W = 0.*

**Dispatcher's reading.**
- *Top row: a ladder.* Each extra + raises the echo by a step of similar size (about 70 kHz in 309, 300 to
  400 kHz in 311 and 313). The recorded echo of a few to 66 kHz is what is left of ±800 kHz after the
  outcomes are averaged: in 311 the histories `----` and `++++` are −780 and +789.
- *The vertical spread at 1, 2 and 3 + is the order.* In 309 and 310 the points of one class sit almost on
  top of each other (spread about 20 kHz on steps of 70); in 311 and 312 the spread is as large as a step
  (311 at two +: −63 to +259). So "count the + outcomes" is a good rule for weakly coupled seeds and a poor
  one for strongly coupled ones.
- *Bottom row: the outcomes attract.* After + the next + is more likely, after − less: the outcomes of
  successive resets are positively correlated, and a run of − lowers the chance of + further at every step
  (311: 0.34, 0.29, 0.24, 0.21). At W = 0 seed 309 is the exception in the first step (0.063 after −,
  0.061 after +; second figure, bottom left), then joins the others.
- *W = 0 looks the same* (second figure): same ladder, same spread, echoes 10 to 40 % smaller except 313.
- *For L = 17:* N6 found that reused reset draws leave only the histories of all + and all − in the
  existing chains, and K8 found the sign rule after one reset. This is the full table those chains could
  not give, at L = 7. That the newest outcome counts most, with 0.58 to 0.97 kept per reset, is the same
  range as the 0.65 to 0.90 the Theorist quoted for L = 17, so L = 7 is not the lossless limit E040 took it
  for. L = 7 only; the fit behind the last column was chosen after seeing the data.

Report `reports/E042_density_matrix.md`, printed output `reports/E042_density_matrix_output.txt`, line-by-line
scoring `reports/E042_vs_E040_output.txt`.

**Added by E054 (Theorist; numbers from the E042 printed output, recomputed by the dispatcher).** The same
after-the-fact fit for all 13 seeds with an echo, weight of the oldest of four outcomes over the newest:

| seed | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 | 319 | 320 | 321 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W = 10 | 0.79 | 0.87 | 0.51 | 0.37 | 0.81 | 0.74 | 0.74 | 0.71 | 0.86 | 0.48 | 0.82 | 0.59 | 0.59 |
| W = 0 | 0.50 | 0.69 | 0.42 | 0.42 | 0.68 | 0.66 | 0.39 | 0.65 | 0.71 | 0.42 | 0.68 | 0.39 | 0.55 |

- *W = 0 forgets more than W = 10 in 12 of 13 seeds* (medians 0.55 and 0.74; 312 is the exception, equal
  within error). The Theorist predicted this direction before opening the output for 314 to 321 (8 of 8;
  wrong-if was 3 or fewer of 8). For 309 to 313 it had seen the raw W = 0 table, so those five are not blind.
  Blindness for 314 to 321 rests on the Theorist's word: it states it opened only lines 2676 to 2711 of the
  output, after writing sections 1 to 4.
- *The Theorist's mechanism (hypothesis, not established):* the reset writes over the label. After a reset
  the NV sits on both of its dressed branches, the bath evolves under a different Hamiltonian on each, and
  the X read-out at T recombines the two; weight moves to other labels. Loss per reset, not per unit of
  time. Its rule from the couplings (overlap of the bath eigenstates on the two branches, one offset fitted
  on 309 to 313) passes its four wrong-if lines for 314 to 321 at W = 10 but has no skill seed by seed:
  rank correlation +0.31 on 8 seeds, rms error 0.13 against 0.12 for one number for all seeds. At W = 0 the
  rank correlation is +0.71 but the values are 0.12 too low. The Theorist says so itself and lists what
  failed (317, 319, 318; the constant factor per step; 312).
- *What decides it:* idle periods between two resolved resets. Prediction on file (`reports/E054_theorist.md`
  section 1): the weight of the older outcome does not drop further. Sent to the density-matrix arm as E055.
- *Consequence the Theorist draws for L = 17:* the 0.65 to 0.90 per cycle quoted there need not be a
  lifetime of the cooled slice; six P1 with nothing to refill them lose as much per reset. Loss per reset
  and loss per time have to be measured separately.

Report `reports/E054_theorist.md`, scripts `reports/E054_theorist_predict.py`, `reports/E054_theorist_score.py`,
numbers `reports/E054_theorist_numbers.json`.

**E055 (2026-12-18, `discard` as a test; the answer it points to is after the fact).** Two resolved resets
with n idle periods between them (n = 0, 1, 2, 3, 5, 9), seeds 309 to 321, W = 10 and 0, exact; n = 0
equals E042. The rule fixed beforehand compared the ratio of the older to the newer weight, idle against
with resets. It was the dispatcher's rule and it was ill-posed: with idle periods the second reset closes
a cycle of (n + 1)T, its echo sits at (n + 1)T (E024 scan, K7), and read at t = T the newer weight falls
from a median of 93 kHz to 2 to 3 kHz. The ratio runs to ±10 to ±1000 with errors as large, and the rule
returns "per reset" in 10 of 13 seeds at W = 10 only because nothing can differ from anything within such
errors (undecided at W = 0, 2 of 13). The arm reported this itself. The task message had named the longer
cycle as a subtlety and still set the rule on the ratio.

After the fact, the older weight alone, which is read at t = T in both protocols, as a fraction of its
value at n = 0:

| W | idle, median at n = 1, 2, 9 | a reset each period, median at n = 1, 2 | idle above resets by more than 3 errors at n = 2 | below |
|---|---|---|---|---|
| 10 | 0.96, 1.18, 1.20 | 0.96, 0.94 | 11 of 13 | 0 |
| 0 | 0.97, 1.03, 1.02 | 0.90, 0.93 | 7 of 13 | 0 |

![E055_old_weight](figures/E055_old_weight.png)
*After the fact. Weight of the older outcome in the echo read at t = T, relative to n = 0, against the
number n of periods between the two resets. Blue: idle periods. Red: a reset in each period. W = 10.*

**Dispatcher's reading.**
- *Blue does not fall.* In 11 of 13 panels the blue curve is at or above 1 from n = 2 to n = 9 and flat
  there; nine idle periods cost the older outcome nothing. Red falls in 311, 312, 313, 318, 320, 321 (to
  0.81 to 0.94 at n = 2) and stays near 1 in 310, 314, 316. So time alone does not erase the label; resets
  do, where anything is erased. This is the direction of the Theorist's E054.
- *Blue rises above 1, by 15 to 25 %, in 10 of 13 seeds at W = 10* and not at W = 0 (second figure of the
  report). "The reset overwrites" does not predict a rise. The arm's reading: a second reset that closes a
  cycle of (n + 1)T writes no comb of its own at T, so it overwrites less there than one closing a cycle
  of T. Not derived.
- *The dip at n = 1* (309, 314, 315: 0.73 to 0.86, back at n = 2) is unexplained.
- *Status:* the statistic was chosen after the pre-set one had failed, on the same data. Not a result yet.
  A repeat on seeds never run, with the rule fixed on the older weight alone, is sent as E057.

![E055_idle_vs_resets](figures/E055_idle_vs_resets.png)
*The pre-set ratio, older over newer weight, W = 10. The blue points leave the scale because the newer
weight read at t = T goes to zero with idle periods.*

Report `reports/E055_density_matrix.md`, printed output `reports/E055_density_matrix_output.txt` and
`reports/E055_density_matrix_after_output.txt`.

**E057 (2026-12-18, `keep` at W = 10, not at W = 0): the same on 13 seeds never run, rule fixed first.**
Seeds 324 to 336, E055's protocol, statistic r(n) = older weight after n periods between the two resets,
relative to n = 0, read at t = T; runner and scoring frozen (885b35b) before the run; the dispatcher's
prediction on file before the task was sent (94d27fe). All 13 seeds usable at both W.

| line of the prediction | W = 10 | W = 0 |
|---|---|---|
| idle above resets at n = 2 by more than 3 errors: at least 8 / at least 6 seeds | 8 of 13, holds exactly at the bar | 5 of 13, **fails** |
| idle below resets by more than 3 errors: at most 1 | 0, holds | 2 (325, 328), **fails** |
| median idle r(2) in 1.08 to 1.30 / 0.95 to 1.12 | 1.12, holds | 0.99, holds |
| median idle r(9) not below 0.95 | 1.04, holds | 1.09, holds |
| wrong if median idle r(2) below 0.9, or idle not above resets in a majority at W = 10 | not met (above in 10 of 13) | — |

Not in the rule: with a reset in each period the median r falls 0.97, 0.92, 0.85 at n = 1, 2, 9 (W = 10)
and 0.95, 0.91, 0.77 (W = 0), down to 0.49 in single seeds; with idle periods no seed falls from n = 2 to
n = 9 by more than 3 errors. The newer weight read at its own cycle length (n + 1)T is kept: 1.02, 1.02,
1.04 of its n = 0 value at W = 10 (0.81, 0.77, 0.79 at W = 0), so E055's collapse was the read-out time.

![E057_old_weight_new_seeds](figures/E057_old_weight_new_seeds.png)
*New seeds 324 to 336, W = 10. Weight of the older outcome relative to n = 0 against the number of periods
between the two resets. Blue: idle. Red: a reset in each period.*

**Dispatcher's reading.**
- *Red falls, blue is flat.* In 324, 327, 329, 334, 335, 336 the red curve drops steadily with every added
  reset (to 0.5 to 0.85 at nine) while blue sits on a plateau of 1.1 to 1.25 from n = 2 on. In 326, 331,
  333 the same with a smaller gap. Waiting does not erase the older outcome; resetting does. At W = 10 this
  is now seen on data the statistic was not chosen on.
- *The margin of the count is thin:* 8 seeds against a bar of 8. The separation at n = 9, which the rule
  did not use, is much wider than at n = 2.
- *Three seeds do not follow:* 325 and 330 show no difference (both curves near 1), and in 328 blue lies
  below red at every n (0.75 against 0.9). "Per reset" is the rule for most seeds, not for all.
- *The dip at one idle period is real and unexplained:* 325, 326, 328, 330, 331, 333, 336 drop to 0.6 to
  0.9 at n = 1 and come back at n = 2. Seven of 13 new seeds, as in three of the old ones. A count of
  resets cannot produce it; something periodic in the number of periods can.
- *W = 0 is not settled:* the medians hold, the counts do not (5 of 13 above, 2 below). The dispatcher's
  expectation that W = 0 would behave like W = 10 with a smaller margin is not borne out.
- L = 7.

Report `reports/E057_density_matrix.md`, printed output `reports/E057_density_matrix_output.txt`; second
figure `figures/E057_old_weight_new_seeds_W0.png`.

---

### K12 · At W = 10 five of ten seeds carry a narrow spectral change that follows the cooling frequency from 1 to 8 MHz, and the other five carry none; the NV tilt at the cooling frequency does not sort them

**Owner.** Numerics (dynamite). Experiments: E038 (on sweep block D2), after E031 and E027. Prediction: the
arm's own pre-registration (commit b3b8182, 2026-12-17 22:35, when no D2 result existed locally: the
dispatcher counted 0 files in the 18 folders).

**Claim.** L = 17, one cooling cycle, 10 seeds × 50 initial states, bare-bath spectra after cooling at
√2Ω_c = 1.0, 2.0, 3.5, 4.5, 6.0 and 8.0 MHz (block D2). The statistic is the on − off difference D of
β = ln[R(+w)/R(−w)]/w in a ±0.10 MHz window at the cooling frequency, against the two neighbouring cooled
runs; cut D/√(err² + σ_W²) > 3 with σ_W fixed from E031; a seed "follows" if at least half of its
measurable windows pass. Rule, windows and null windows were fixed before the data came down, the script
was committed (a6ac63a) before its first run.

**Numbers.**

| W | follows ω_c | predicted | passes of the other seeds | false passes on 240 null values (+ / −) |
|---|---|---|---|---|
| 10 | 309, 310, 312, 315, 317 | the same five, none of the others | 0 of 28 measurable windows, largest z 2.7 | 3 / 6 |
| 5 | 309, 310, 312, 315 | the same four, not 317 | 317: 2 of 6 (needs 3); the rest 0 | 1 / 2 |
| 0 | 309 | 309, at most one of 310 and 315 | 310 and 317: 1 each | 0 / 4 |

At W = 10 the five pass in 26 of their 28 measurable windows (misses: 315 at 4.5 MHz, z 2.5; 309 at 8.0 MHz,
z 2.1). D for the five at 1.0 / 2.0 / 3.5 / 4.5 / 6.0 MHz: 309 0.35, 0.30, 0.17, 0.10, 0.09; 310 0.18, 0.18,
0.11, 0.13, 0.13; 312 0.17, 0.16, 0.11, 0.09, 0.10; 315 0.18, 0.13, 0.08, 0.04, 0.11; 317 0.21, 0.16, 0.09,
0.09, 0.05 MHz⁻¹. No wrong-if line of the pre-registration for the two groups is triggered. With E031 (3, 4
and 5 MHz, the same five post hoc) the list now stands at nine cooling frequencies.

**What failed in the same pre-registration (`discard`, E038b).** It predicted that at 1.0 MHz, where the NV
is strongly tilted in every seed (single-field estimate sin²θ ≥ 0.40), at most one of the five would pass,
and at 2.0 MHz at most two. All five pass at both (z 8 to 12 and 7 to 18). By its own line ("if 3 or more
pass at 1.0 MHz the tilt explanation of the two groups is wrong") the explanation of E027 falls: the
feature is there where the NV is most tilted, and absent in the other five where it is least tilted
(8.0 MHz, 311: z 2.5). Whatever sorts the seeds does not change with ω_c between 1 and 8 MHz.

![C6_D2_on_off](figures/C6_D2_on_off.png)
*On − off difference D per seed at the six D2 cooling frequencies (dark to light: 1 to 8 MHz), W = 0, 5, 10
from top to bottom. Filled: passes the cut. Open: below. Cross: no spectral weight there. Grey box: range
of that seed's own null windows. Dashed: largest null of that W.*

**Dispatcher's reading.**
- *Bottom panel: two kinds of seed, no in-between.* 309, 310, 312, 315, 317 have every point well above
  zero; 311, 313, 314, 316, 318 have every point on zero inside their grey boxes. The counts above were
  recomputed by the dispatcher from `reports/E038_numbers.json` and agree.
- *The grey boxes matter for 309.* Its own null windows reach −0.14 and +0.10, wider than σ_W. Against each
  seed's own largest null instead of the fixed cut (dispatcher's check, after the fact): 309 3 of 6, 310 5
  of 5, 312 5 of 5, 315 4 of 6, 317 6 of 6 windows above; the other five 0 or 1. The W = 10 list survives
  this. The W = 5 list does not survive it cleanly: 315 drops to 1 of 6 and 317 rises to 5 of 6. So at
  W = 5 "four seeds" is right as a count and soft as a list.
- *Is the 1.0 MHz feature narrow, or the broad tilt that the off runs do not cancel there?* At 1.0 MHz both
  off runs lie on one side (2.0 and 3.0), so a broad change ordered with ω_c would not cancel. The null
  window at 1.5 MHz of the same run answers it: 310 +0.02, 312 +0.02, 317 0.00 against 0.17 to 0.21 on the
  window; 309 −0.14 and 315 −0.07, opposite in sign to the on value. So the change at 1.0 MHz is confined
  to less than 0.5 MHz in all five. In 309 and 315 the neighbouring window moves the other way (and by
  +0.10 and +0.06 when the run at 2.0 is the on run), so in these two the feature has wings of about
  0.5 MHz at low frequency.
- *Size against frequency.* D falls with ω_c in 309, 315, 317 and stays near 0.10 to 0.18 in 310 and 312.
  The arm notes that D·ω is roughly flat for 309 (0.35 to 0.60); it is not for 310 and 312 (0.18 at 1.0 MHz
  to 0.58 to 0.75 at 6.0 MHz). No single scaling yet.
- *Top panel:* at W = 0 only 309 follows, and its D falls smoothly from 0.11 to 0.04 with ω_c.
- *What this settles and what it does not.* It settles the count of N1's question ("2 seeds or 5?"): 5 of
  10 at W = 10, 4 at W = 5, 1 at W = 0, by a rule fixed beforehand. It does not say why these five. The
  sin²θ values of the failed prediction are a single-field estimate from E027's 4.0 MHz numbers, not the
  full mean over configurations; a seed-sorting quantity that is independent of ω_c is now needed (sent to
  the Theorist as E056). Ten seeds only.

Report `reports/E038_dynamite.md` (pre-registration and results in one file), numbers
`reports/E038_numbers.json`, script `scripts/ar_E038_d2_on_off.py`.

**Added by E056 (Theorist, 2026-12-18; after the fact on these ten seeds, not a result).**
- *The mean tilt cannot sort the seeds in any form.* Full configuration average ⟨sin²θ⟩ at 1.0 / 2.0 / 4.0 /
  8.0 MHz: 309 0.30, 0.12, 0.04, 0.01; 310, 312, 315, 317 0.40 to 0.45, 0.19 to 0.23, 0.07 to 0.08, 0.02; 311
  and 314 0.85, 0.66, 0.38, 0.15; 318 0.95 to 0.36; 316 and 313 0.99 to 0.68 and above. At 1.0 MHz the five
  are as tilted as 311 and 314 are at 4.0 MHz, and still carry the feature. The arm's single-field estimate
  was fair.
- *A quantity from the couplings alone that does sort them:* F, the fraction of the 65 536 bath
  configurations that leave almost no field on the NV (|2b| < 0.5 MHz): 0.42, 0.25, 0.29, 0.32, 0.30 in the
  five against 0.024, 0.002, 0, 0, 0 in 311, 314, 318, 316, 313. In the last three one P1 outweighs all
  others together, so the field cannot cancel. With one more factor (the frozen fraction of the bare
  field) and one threshold it reproduces 29 of the 30 cells of the K12 table; the Theorist calls this a
  fit with three choices.
- *Its own check failed.* Prediction written first: the null windows of E038 should show the wing of a
  slice at the tilted splitting. In 311 and 314: r = +0.11, inconclusive. In the five: r = −0.36, the
  predicted upper wing is absent. "F gets the list and the wrong line shape" (the Theorist's words).
- *Why the probe sees a peak in every seed and the spectrum does not (K13 against K12), as proposed:* the
  NV cools and probes at √(ω² + 4b²) in the same configuration, so the tilt drops out of the probe; the
  bare spectrum is read at a fixed frequency, where in 311 and 314 the slice sits 0.4 to 1 MHz above ω_c
  and is spread over 1 to 2 MHz. K14 below finds such a shifted feature in 314 and 318.
- *Predictions on file:* (A) summed over the predicted band instead of ±0.10 MHz, the on − off difference
  in 311 and 314 at W = 10 is positive in at least 6 of 8 cases, and zero in 313 and 316; wrong if half or
  fewer. Existing D2 spectra; sent to the dynamite arm as E058. (B) seeds where F and the largest coupling
  disagree (376, 320 against 332, 398): new runs, tier B, the human's decision. (C) over seeds 309 to 458,
  43 of 150 have F between 0.05 and 0.20, none of our ten: "no in-between" is these ten, and a continuum
  is predicted.

Report `reports/E056_theorist.md`, scripts and numbers `reports/E056_theorist_*.py`, `reports/E056_theorist_*.json`.

**The hole statistic on the sweep (F10 step f, 2026-12-18, `keep` for the lines that hold): a second
statistic, with the Theorist's predictions E013 and E011 on file since 2026-12-16.** The arm's hole table
and figures were committed first (f084a5e); E013 and E011 were opened after it and scored with E013's own
statistic (the E010 code, unchanged). Cooling at 3.0 and 5.0 MHz, blocks D1, B and C.

| line (E013) | predicted | cooled at 3.0 MHz | cooled at 5.0 MHz | verdict |
|---|---|---|---|---|
| A1: the five weak seeds at ω_c, W = 5 and 10 (10 cases) | at least 4 dips, at most 3 absent, at least 8 positive; wrong if 2 dips or fewer | 6 dips, 1 absent, 10 positive | 5 dips, 3 absent, 9 positive | holds |
| A2: a hole only where cooled (the other frequency's window) | at most 1 dip of 10; wrong if 3 | 0 | 1 | holds |
| A3: depth at W = 0 over W = 10 | 0.3 to 0.7 | 0.38 | 0.32 | holds |
| A3: depth at W = 5 within 30 % of W = 10 | 0.7 to 1.3 | 0.42 | 0.45 | **fails**: W = 5 sits with W = 0 |
| A4: r314 at W = 10, hole at the shifted position, not at ω_c | "Drive" (the Theorist's choice): none; if both dip, "Shift" holds | dip at 3.71 (+0.142 ± 0.023), minimum at 3.86 | dip at 5.47 (+0.286 ± 0.037), minimum at 5.64 | **the Theorist's choice is wrong, by its own rule; the shifted hole is there** |
| A5: 311, 313, 316, 318 at ω_c | wrong if 2 or more dips of 24 | 1 | | holds |

From E011 (probe): the tail-ratio peak sits at zero offset from ω_c in 5 of 5 weak seeds at every W and
frequency (holds). Three lines fail and are logged `discard`: the peak is not Fourier-limited (share left
at ±0.0375 MHz 0.29 at 3.0 MHz against 0.02 predicted); the plateau table misses by more than 0.1 in 3 or
4 of 10 seeds in four of six cells; the contrast does not rise with ω_c seed by seed (flat to 3 % at
W = 5).

![F10_hole_seeds](figures/F10_hole_seeds.png)
*⟨S₁⟩/⟨S₀⟩ for the five weak seeds, W = 0, 5, 10 from top to bottom, cooled at 3.0 (dark blue), 4.0 (red),
5.0 MHz (light blue); dotted verticals at ±ω_c.*

![F10_hole_summary](figures/F10_hole_summary.png)
*Number of seeds of ten with a hole at −ω_c against the cooling frequency, all nine frequencies; red: with
the error scaled by the null calibration.*

**Dispatcher's reading.**
- *First figure, r309 at W = 10 (bottom left):* three separate dips to 0.6 at −3, −4, −5 MHz, each in the
  colour of its own cooling frequency, and three bumps to 1.3 to 1.4 at +3, +4. The hole is where the NV
  was driven and nowhere else. r310 the same, weaker; 312, 315, 317 are at the level of the noise by eye
  and are carried by the statistic.
- *At W = 0 (top row)* the same seeds show a broad slope through zero and no narrow dip except in 309.
- *Second figure:* with the calibrated error the count at W = 10 is 3 to 5 seeds from 1 to 3.5 MHz, 2 at
  4.0 to 5.0, 4 at 6.0 and 1 at 8.0. The "2 seeds" of E005 was the 4.0 MHz point of this curve. The
  on − off count above gives 5 at every frequency because it compares each seed with itself at other
  cooling frequencies; the hole statistic compares the dip with its flanks and loses the weaker seeds.
  Neither statistic finds anything at ω_c in the other five seeds.
- *r314:* a hole at 3.7 to 3.9 MHz when cooled at 3.0 and at 5.5 to 5.6 when cooled at 5.0, only at
  W = 10. With K14 (step at 4.30 and 5.95 in the same seed) this is the shifted slice the on − off
  statistic cannot see at ω_c. The band-summed test E058 addresses it directly.
- *W = 5 is not like W = 10:* depth 0.42 to 0.45 of it, the same as W = 0. The earlier grouping of W = 5
  with W = 10 does not hold for the depth of the hole.

Reports `reports/F10_hole_table.md`, `reports/F10_E011_E013_compare.md`, numbers `reports/F10_hole_numbers.json`.

**E058 (2026-12-18, `baseline`: the Theorist's test A of E056 holds by its own rule, weakly).** The on − off
difference summed over the band where the shifted slice of a tilted seed is predicted, in place of
±0.10 MHz at ω_c; D2 spectra; bands, null bands, measurability and pass rule fixed in a script committed
(e667044) before its first run.

| seed, W = 10 | cooled 2.0: 2.4 to 3.9 MHz | 4.5: 4.9 to 5.9 | 6.0: 6.3 to 7.2 | 8.0: 8.3 to 9.0 |
|---|---|---|---|---|
| r311 | +0.003 (z 0.4) | +0.002 (0.3) | +0.017 (2.2) | **+0.042 (5.1)** |
| r314 | +0.017 (1.4) | +0.019 (1.5) | **+0.045 (3.6)** | +0.030 (1.9) |
| r313 | +0.001 (0.2) | −0.001 (−0.1) | −0.003 (−0.5) | +0.012 (1.9) |
| r316 | 0.000 (0.0) | −0.001 (−0.2) | +0.011 (1.6) | +0.005 (0.8) |

Positive in 8 of 8 for 311 and 314 (predicted at least 6; wrong at 4 or fewer); 313 and 316 within 3
errors of zero in 8 of 8, as predicted. Null bands: beyond 3 errors in 1 of 110 at W = 10; 8 of the 22
null values of 311 and 314 are positive.

![E058_band_on_off](figures/E058_band_on_off.png)
*Band-summed on − off difference per seed and cooling frequency (dark to light: 2.0 to 8.0 MHz), W = 0, 5,
10 from top to bottom; left of the vertical line the four tilted seeds, right the five weak ones. Filled:
above 3 errors. Grey dots: null bands.*

**Dispatcher's reading.**
- *Bottom panel, r311 and r314:* all eight points are above zero, but only the two light ones stand above
  the grey dots (r311 at 8.0, r314 at 6.0). The 2.0 and 4.5 points are inside the null scatter. Eight
  positive signs of eight against 36 % positive among the nulls is unlikely by chance (below 1 %), and
  that is all the test shows. Not a `keep`.
- *The same in the upper panels:* 311 and 314 are positive in 6 of 8 at W = 0 and 7 of 8 at W = 5, with 2
  and 3 passes. So whatever this is does not need disorder, while the shifted hole (above) and the
  moving step (K14) were seen at W = 10 only. The three pieces of evidence for a shifted slice do not yet
  agree on W.
- *A flaw of the statistic at 2.0 and 4.5, found by the arm:* the off runs at 3.0 and 5.0 put their own
  hole inside these bands, which pushes D down. The five weak seeds show it as z of −3 to −6 at 2.0 (right
  half, black points below zero). With that off run dropped, a variant the arm fixed beforehand as
  secondary, r314 passes in 3 of 4 bands (z 3.9, 5.4, 3.6) and r311 in 1 (2.9, 1.5 at the low bands).
- Two seeds.

Report `reports/E058_dynamite.md`, numbers `reports/E058_numbers.json`, script `scripts/ar_E058_band_on_off.py`.

---

### K13 · The sharp ±X probe peak sits at the cooling frequency for cooling at 3.0, 4.0 and 5.0 MHz with the same width, and at W = 5 and 10 its size on resonance is the ratio of the bare spectra at ±ω_c

**Owner.** Numerics (dynamite). Experiments: sweep blocks B and C, F10 step d (after E044, E048 at 4.0 MHz).
Prediction: Theorist (E049, committed fa17060 on 2026-12-17, closed to the dynamite arm until its own table
e57e802 was committed).

**Claim.** L = 17, one cooling cycle at √2Ω_c = 3.0, 4.0 or 5.0 MHz, then a ±X probe at ω_c + δ,
r309 to 318 × 50 initial states, W = 0, 5, 10. Fit-free statistics as in K9: tail ratio TR = κ₊/κ₋,
contrast K = TR on resonance over the median off resonance, plateau ratio c₋/c₊. GR0 = S₁(+ω)/S₁(−ω) from
the bare-bath spectra after cooling (block D1).

**Numbers.**

| | cooled at 3.0 MHz | cooled at 5.0 MHz | predicted | wrong if |
|---|---|---|---|---|
| TR on resonance / GR0, median, W = 10 | 1.05 (7 seeds) | 1.07 (8) | 1.04 | outside 0.85 to 1.25 |
| the same, W = 5 | 1.16 (8) | 0.99 (8) | 1.06 | outside 0.85 to 1.30 |
| the same, W = 0 | 1.49 (8) | 1.19 (8) | 1.34 | below 1.10 at both, or above 1.8 |
| contrast K, weakly tilted five, W = 10 | 1.46 | 1.67 | 1.3 to 1.6 | below 1.2 or above 1.8 |
| TR off resonance, the same five, W = 10 | 1.08 | 1.06 | 1.00 to 1.15 | above 1.25 |
| contrast K in the tilted seeds 311, 314 | 1.39, 1.37 | 1.31, 1.36 | 1.2 to 1.5 | below 1.10 in 2 of 3 |
| share of peak height left at ±0.0375 MHz, weak five | 0.29 | 0.24 | 0.24 to 0.26 | outside 0.12 to 0.45, or differing by more than 0.12 |

Seed median of TR on resonance at W = 10: 1.60 (3.0), 1.70 (5.0); 1.80 ± 0.06 at 4.0 on 150 realizations
(K9). At W = 0, 309 and 310 have a peak (K 1.25 to 1.27), 312 and 317 almost none (1.05 to 1.08), as
predicted. The plateau ratio c₋/c₊ stays within 0.2 % of 1 in four of the weak five and is 1.07 to 1.28 in
311, as predicted.

**What failed (`discard`, E049b).** The predicted plateau height of the weak five at 3.0 MHz: measured 0.91
to 0.96 against 0.78 to 0.82 in 310, 312, 315, 317 (wrong-if: more than one seed off by 0.10). The
Theorist's dephasing factor, calibrated at 4.0 MHz, does not carry over to 3.0; at 5.0 all five are within
0.10. Also not as predicted, no wrong-if line: 313 has a decaying tail at 5.0 MHz at every W; at W = 0 the
off-resonance ratios of the weak five spread more than predicted (1.14 to 2.43 at 3.0).

![F10_E049_tail_ratio](figures/F10_E049_tail_ratio.png)
*Tail ratio (filled) and plateau ratio (open) against the probe detuning from the cooling frequency, one
column per seed, W = 0, 5, 10 from top to bottom. Dark blue, red, light blue: cooled at 3.0, 4.0, 5.0 MHz.*

**Dispatcher's reading.**
- *Bottom row, 309, 310, 312, 315, 317:* the three colours lie on each other: flat near 1.05 to 1.1, one
  sharp peak to 1.5 to 1.8 at zero detuning, same width. Plotted against the detuning from ω_c, cooling at
  3, 4 or 5 MHz gives one curve. The peak moves with the cooling frequency.
- *311 and 314 show the same peak,* on a raised background (W = 0: background 2 to 4). These seeds carry
  no narrow change in the bare spectrum by the K12 rule, yet the probe peak is there. So the probe and the
  spectral on − off statistic disagree in the tilted seeds; the probe peak does not separate the two
  groups of K12.
- *313, 316, 318 are not readable:* the lines jump over a decade and change sign of slope. These are the
  seeds with no decaying tail (κ₋ near zero), where a ratio of rates means nothing. The medians above
  exclude them by a rule the arm set after opening the prediction (listed in its script); the count of
  seeds per cell is 7 or 8, not 10.
- *Open symbols:* on 1 in the weak five at every W, above 1 in 311, 313, 314, 318. The fast part is not
  where the cooling shows in weakly tilted seeds (K9), now at three cooling frequencies.
- *The golden-rule line is the strong one:* a ratio of two measured spectra, with nothing fitted, gives
  the probe peak within 5 to 7 % at W = 10 at two cooling frequencies where it had not been looked at. At
  W = 0 the probe exceeds it by 19 to 49 %, as at 4.0 MHz; that excess is not explained.
- Ten seeds, 7 to 8 usable per cell. Three choices were made after the prediction was opened (seed set,
  definition of the peak share, plateau as the mean of c₊ and c₋).

Reports `reports/F10_E049_table.md` (own table), `reports/F10_E049_compare.md`, numbers
`reports/F10_E049_numbers.json`; prediction `reports/E049_theorist.md`.

---

### K14 · At W = 10, in two strongly tilted seeds the bare spectrum has a step that moves with the cooling frequency as the NV's dressed splitting √(ω_c² + J²/4); in a third it does not

**Owner.** Numerics (dynamite). Experiments: sweep block D1, F10 step e (after E028 at 4.0 MHz, one seed
picked by eye). Prediction: Theorist (E033, `reports/C3_band_theorist.md`, closed to the dynamite arm until
its blind scan was committed as dc288b3).

**Claim.** L = 17, one cooling cycle at 3.0, 4.0 or 5.0 MHz, 50 initial states. The edge statistic of E028
(step in ⟨S₁⟩/⟨S₀⟩ across a centre c, with its z) scanned blind over −10 to −1.5 MHz. Predicted position:
−√(ω_c² + J²/4) with J the largest NV–P1 coupling of the seed, tolerance ±0.15 MHz.

**Numbers (W = 10).**

| seed | cooled at 3.0 MHz: predicted / found (z) | 4.0 MHz | 5.0 MHz | step height, found / predicted |
|---|---|---|---|---|
| r314 | −4.41 / −4.30 (8.4) | −5.14 / −5.10 (8.4) | −5.95 / −5.95 (9.6) | 0.26 to 0.36 / 0.12 to 0.16 |
| r318 | −6.92 / −7.00 (5.2) | −7.41 / −7.30 (7.1) | −8.00 / −8.10 (8.4) | 0.22 to 0.26 / 0.28 to 0.36 |
| r311 | −4.43 / −4.30 (2.0) | −5.16 / −5.25 (6.2) | −5.97 / −6.10 (1.5) | 0.02 to 0.04 / 0.10 |

- r314 and r318 hold at every cooling frequency. In r318 the alternative "a feature of the bath at 7.35
  MHz that does not move" gives z 1.1 with cooling at 5.0 MHz, against 8.4 at the moving position.
- r311: wrong-if triggered (an edge in 1 of 3, errors below 0.015). Its strongest feature, at −3.95 MHz,
  is the same for all three cooling frequencies. `discard` for this seed (E033b).
- W = 5, r318: with cooling at 3.0 MHz the step is at 7.35 (z 4.5), not at 6.92 (z 2.4); at 5.0 MHz
  undecided. W = 0: a step at −7.40 that does not move (3.0 and 4.0), nothing in r311 and r314. So the
  moving edge is established at W = 10 only.
- Controls reported by the arm: at fixed centres the z of control seeds scatters with a standard deviation
  of 1.5 to 1.9; the largest z anywhere in a scan of a non-test seed reaches 4 to 21. A single z of 8 in
  a scan therefore proves nothing; the evidence is the position, predicted beforehand to ±0.15 MHz at
  three cooling frequencies.

![F10_E033_edge_scan](figures/F10_E033_edge_scan.png)
*Per seed (r318, r311, r314 from top to bottom) and W (columns): ⟨S₁⟩/⟨S₀⟩ and below it the edge z against
the centre. Dark blue, red, light blue: cooled at 3.0, 4.0, 5.0 MHz. Dashed: the position predicted for
4.0 MHz.*

**Dispatcher's reading.**
- *Bottom right panel (r314, W = 10) is the result:* three separate peaks of z near 8 to 10, dark blue at
  −4.3, red at −5.1, light blue at −5.95, in the order and at the spacing of the cooling frequencies. The
  same seed at W = 0 and 5 (left, middle) shows nothing that moves.
- *r318, W = 10 (second row, right):* the light blue peak stands clear at −8.1; red at −7.3 and dark blue
  near −7.0 to −7.2 overlap. Moves, less cleanly.
- *r311, W = 10 (fourth row, right):* one large S-shaped feature of z ±10 at −3.95 with all three colours
  on top of each other, a feature of the seed and not of the cooling; at the predicted positions only the
  red curve reaches 6.
- *What it means for K12 and K13:* in a strongly tilted seed the cooling does leave a mark in the bare
  spectrum, but at the NV's dressed splitting, 0.4 to 3 MHz away from ω_c. The on − off statistic of K12
  looks only at ω_c and so finds nothing there, while the probe, whose NV is tilted by the same field,
  finds its peak at ω_c (K13). The step height is not predicted (twice too large in r314, half at W = 5
  in r318).
- Two seeds of three, W = 10, ten realizations in the set.

Reports `reports/F10_E033_table.md` (blind scan), `reports/F10_E033_compare.md`, numbers
`reports/F10_E033_numbers.json`; prediction `reports/C3_band_theorist.md`.

---

### K15 · At L = 7 to 14 the slice burned by one cycle is not population of the bath: below one level per burn window it is almost all coherence, at L = 11 to 14 about half, the same at W = 0 and 10, and with the NV decoupled the coherence part is gone within 20 μs

**Owner.** Numerics (density matrix), E037, 2026-12-18. Report `reports/E037_density_matrix.md`, printed
output `reports/E037_density_matrix_output.txt` and `_after_output.txt`. Prediction on file first: the
Theorist's lifetime spec `reports/E036_theorist.md` ("What the exact density matrix can answer first", points
1 to 3, and section (a)). Runner with the definitions and the decision lines frozen before the run
(`MBC_density_matrix` 4e2c58a, 15:32; data written 16:07 and 16:24; table 38599be before the comparison
58656a5).

**Claim.** After one exact cooling cycle at 4.0 MHz, split the bath state into its part diagonal in the
eigenbasis of the P1 Hamiltonian (population, which cannot change while the NV is decoupled) and the rest
(coherence). The narrow on-resonance statistic X is linear in the state, so X(0) = X_pop + X_coh and
F∞ = X_pop/X(0) is the share that survives an infinite wait with the NV decoupled.

- Below one level per burn window (N < 1; L = 7 to 9 at every burn length), F∞ is near zero at W = 0 and small
  at W = 10. The Theorist's statement "below about one level per window the hole is population and cannot
  refill whatever the physics" fails.
- At L = 11 to 14 about a third to a half of X(0) is population, at both W. The split does not tell W = 0 from
  W = 10.
- The coherence part is carried by coherences between bath levels more than ten burn windows apart, not by
  coherences inside the window.
- With the NV decoupled (protocol A, L = 13, burn 50 μs), X has dropped to F∞ · X(0) by the first waiting time,
  20 μs, and stays there to 2000 μs. With the drive left on and no reset (protocol C), X keeps growing.

**Numbers.** Seeds 309 to 318, W = 0 and 10, L = 7 to 14, burn T = 20, 50, 200 μs: 480 points, 354 usable
(X(0) > 0). Checks: bath state against a dense matrix exponential 4e-15; X_pop + X_coh = X(0) to 7e-13; bath
energy constant under protocol A to 1e-15 MHz; no degenerate bath levels at any point.

| W | N < 1 | 1 to 2 | 2 to 8 | > 8 |
|---|---|---|---|---|
| 0 | 0.064 (86 points) | 0.128 (29) | 0.259 (40) | 0.528 (19) |
| 10 | 0.162 (125) | 0.459 (20) | 0.430 (29) | 0.332 (6) |

Median F∞ by levels per burn window N. Pooled share ΣX_pop/ΣX(0) per size (three burn lengths): W = 0,
L = 7 to 9: −0.03 to 0.10; L = 11: 0.33 to 0.56; L = 12: 0.40 to 0.57; L = 13: 0.20 to 0.39; L = 14: 0.27 to
0.74. W = 10, L = 7: 0.00; L = 8 to 10: 0.05 to 0.27; L = 11: 0.43 to 0.57; L = 12: 0.35 to 0.47; L = 13: 0.28
to 0.50; L = 14: 0.28 to 0.48. Where the coherence part sits (after the fact, median share of X(0), L = 7, 10,
12): inside the window at most 0.08; more than ten windows apart 0.55 to 1.00. Wait run, L = 13, T = 50 μs:
the late mean of protocol A (1000 to 2000 μs) is within 0.1 of F∞ in 8 of 10 seeds at each W (the misses,
314 and 318 at W = 0, 311 and 313 at W = 10, have |X(0)| ≤ 0.04). In the seeds with a clear X(0), F∞ runs from
0.18 to 0.56 at W = 0 and from 0.19 to 0.94 at W = 10 (seed 315: 0.94, seed 312: 0.19).

![E037 population share against levels per window](figures/E037_Finf_vs_levels.png)

*F∞ = X_pop/X(0) against the number of bath levels per burn window, W = 0 (left) and W = 10 (right). Colour:
size L = 7 (dark) to 14 (light). Marker: burn length. Red line: 2/N. 25 points outside the frame are drawn at
its edge; all of them have small X(0).*

**Dispatcher's reading.** Supported for the two negative statements: the dark points (L = 7 to 9) sit on zero
at W = 0, and the two panels look alike. Three limits. (1) The scatter is as wide as the frame and a quarter of
the points had to be dropped for X(0) ≤ 0; only medians and pooled sums carry the claim. (2) The decision line
"follows 2/N" was met as fixed (median F∞ · N/2 = 0.905 over N ≥ 2), but the figure shows a cloud that crosses
the red line near N = 3 to 5 and rises where the line falls. The line was a poor test; I log it as failed in
substance. (3) "F∞ grows with size" holds between L ≤ 9 and L ≥ 11. From L = 11 to 14 I see no growth in the
pooled values, and at fixed size the share is larger for the shorter burn (L = 14, W = 0: 0.74, 0.51, 0.27 at
20, 50, 200 μs). So the rise with N in the table is partly a dependence on the burn length. I do not adopt
the arm's extrapolation to "0.5 to 0.7 at L = 17"; this data does not fix the share at L = 17.

![E037 waiting protocols](figures/E037_wait_protocols.png)

*L = 13, burn 50 μs. X(t_w)/X(0) against the waiting time for protocol A (NV decoupled, dark blue), B (drive
off, light blue) and C (drive on, no reset, red), one panel per seed, W = 0 in the top two rows and W = 10 in
the bottom two. Dashed: F∞. Thin line: protocol A every 10 μs from 1000 to 2000 μs.*

**Dispatcher's reading.** Supported in the six seeds with a clear X(0) (309, 310, 312, 315, 316 at W = 10,
317): the dark blue curve is on the dashed line from the first point on and the red curve stays above it.
The panels of 311, 313, 314, 318 are ratios of noise (X(0) between −0.07 and 0.04) and show nothing. Times
below 20 μs were not sampled, so "within 20 μs" is an upper bound on the dephasing time, and the statement of
E036 that nothing moves below T/2π ≈ 8 μs is not tested.

**What it means for the lifetime run (run (b) of E060).** Neither outcome that E036 named for this
calculation occurred, so neither of E060's rules for run (b) applies as written. One consequence is firm: a
wait with the NV decoupled would show a fast drop at both W that is dephasing of the coherence part, not
refill, and E036's lines "F(20 μs) = 1" and "wrong if F < 0.8" would fire for that reason. The spec has to be
rewritten before any such run (the arm suggests normalising to X(20 μs)). Sent to the Theorist as E062.

**Does not fit, not explained.** Why coherences between far-apart bath levels carry most of X. The arm names
two candidates and has separated neither: the coupling of the NV to its nearest P1 is not small against the
drive (largest |J₀ᵢ| at or above 4 MHz in about half of the realizations), or non-secular terms of a finite
burn. Also open: X(0) at L = 13 is clear in the same seeds that carry the narrow mark at L = 17 (309, 310,
312, 315, 317; K12), here at W = 0 as well; whether the smaller realizations are sub-sets of the L = 17 ones
has been asked.
  Answered by the arm with E061: the n-spin realization of a seed is the first n draws of the L = 17 one,
  with the box scaled to the same density (couplings times 16/n) and the same stream of onsite fields; only a
  rejection for a minimum distance could break this, and that is not checked. So the agreement of the seed
  lists is between related realizations, not a coincidence of labels.

**Added by E062 (Theorist, 2026-12-18 16:39; `reports/E062_theorist.md`; theory, not a result).**

- *Why a waiting run cannot show refill.* With the NV decoupled the bath evolves under its own Hamiltonian,
  so its populations in that eigenbasis are constant, exactly, at every size and W. X(t_w) = X_pop + X_coh(t_w):
  everything that moves is dephasing. The Theorist says it did not use this in E036 and that all three
  readings of E036 fail as written (reading 1: fast drop then flat, not F = 1; reading 2: fails in its first
  line; reading 3: protocol A drops and protocol C rises).
- *The lifetime run is withdrawn as a waiting run.* After normalising to X(20 μs) only the in-window coherence
  can still move: at most 0.08 of X(0), a fall of about 17 % at W = 0 and 4 % at W = 10, against an error of
  0.13 for five seeds pooled at L = 17 with 50 states (the Theorist's estimate, extrapolated from L ≤ 12).
  In its place, a snapshot (tier B, for the human): bare spectra at 20 and 60 μs after the cycle with the NV
  decoupled, seeds 309, 310, 312, 315, 317, W = 0, 5, 10, existing states, about 1 500 core-hours by its
  estimate. On file: P = ΣX(t_w)/ΣX(0) expected 0.3 to 0.5 at every W (a guess). Wrong if P(20) ≥ 0.8 at
  W = 10; if P(60) is below P(20) by 3 errors; if W = 0 and W = 10 differ by 0.2 and 3 errors; if P(60) < 0.2
  at W = 10. Worthless if the error of P at W = 0 exceeds 0.2.
- *The far coherences.* Derived by the Theorist to second order in the NV–P1 coupling (not checked by either
  arm): ρ_B = (1/D)[1 + B̃B̃† − B̃†B̃], B̃_nm = B_nm F(ω + E_n − E_m), F(x) = (e^{ixT} − 1)/(ix). Second order
  already holds coherences between the two ends of a burned transition, and in second order the shares do
  not depend on the coupling strength. So the arm's two candidates differ in one thing: a finite-burn,
  second-order share stays when the coupling is scaled down, a strong-coupling share goes. Test on file
  (E063, density matrix, tier A, queued after E061): scale all J₀ᵢ by λ = 1 … 1/32 in the cycle, L = 12,
  T = 20 and 200 μs, r = c(1/32)/c(1) with c the pooled share more than ten windows apart. "Strong coupling"
  wrong if r ≥ 0.8; "finite burn" wrong if r ≤ 0.5. Void unless X(0) scales as λ² within 5 %. The Theorist's
  guess: r < 0.5 at 200 μs (two to one), r > 0.5 at 20 μs and W = 10 (even odds).
- *The pooled W = 10 row* (0.43, 0.35, 0.28, 0.28 at L = 11 to 14, T = 200 μs) does not count as "the share
  falls with size": the other two burn lengths show no trend and the share rises from L ≤ 10 to 11. The
  dispatcher agrees.

**Added by E063 (density matrix, 2026-12-18 16:55; `reports/E063_density_matrix.md`; the Theorist's test of E062, its
wrong-if lines on file in a4dd63e before the runner 1ed8995 and the table aefc372): the far coherences need
the strong NV–P1 coupling.** All J₀ᵢ multiplied by λ in the cycle only; L = 12, seeds 309 to 318, 240 points.

| cell | far share at λ = 1 | 1/2 | 1/4 | 1/8 | 1/16 | 1/32 | r = c(1/32)/c(1) | X(0) ratio 1/32 to 1/16 (must be 0.25) | status |
|---|---|---|---|---|---|---|---|---|---|
| W = 0, T = 20 μs | 0.519 | 0.286 | 0.161 | 0.054 | 0.010 | 0.001 | 0.002 | 0.441 | void |
| W = 0, T = 200 μs | 0.545 | 0.476 | 0.351 | 0.052 | −0.013 | −0.040 | −0.073 | 0.510 | void |
| W = 10, T = 20 μs | 0.577 | 0.498 | 0.270 | 0.055 | −0.028 | −0.046 | −0.079 | 0.251 | valid |
| W = 10, T = 200 μs | 0.625 | 0.563 | 0.349 | 0.108 | 0.031 | −0.030 | −0.048 | 0.499 | void |

In the one cell that passes the validity checks fixed in advance, r = −0.08: "a second-order effect of a
finite burn" is wrong there (line: wrong if r ≤ 0.5), and "strong coupling" stands. The other three cells are
void by the rule, because X(0) falls as λ and not as λ² down to 1/32. They show the same fall. The population
share rises in step, from 0.35 to 0.57 at λ = 1 to 0.94 to 1.03 at λ = 1/32; the in-window share stays at
0.01 to 0.17. The Theorist's guess "r above 0.5 at T = 20 μs, W = 10" is wrong (`discard`); its guess for
T = 200 μs has the right trend and is not scored.

![E063 far share against the coupling scale](figures/E063_far_share_vs_lambda.png)

*Share of X(0) against the factor λ on the NV–P1 couplings, one panel per W (rows) and burn length
(columns). Red: coherences more than ten windows apart. Blue: population. Green: coherences inside the window.
Thick: pooled over seeds with X(0) > 0. Thin: far share per seed.*

**Dispatcher's reading.** Supported as a trend in all four panels: red falls to zero and blue rises to one
between λ = 1 and 1/8, the same way at both W and both burn lengths. As a decision by the rule it rests on one
cell of four, and I record it that way. Two limits. The thin lines scatter between −0.5 and 1.3 and the list
of usable seeds changes with λ by up to three per cell; on the seeds usable at every λ the pooled far share
falls alike (0.36 to −0.01, 0.55 to −0.03, 0.54 to −0.18, 0.62 to −0.04), with a negative end in the valid
cell that is not explained. And X(0) ∝ λ in three cells is itself not explained: it says the burn is not
perturbative even at a coupling 32 times weaker. What follows: at the real coupling the state the cycle
leaves is not near-diagonal in the bare bath's eigenbasis, and the weak-coupling picture of E036 (a hole in
populations) holds only for λ ≤ 1/8 at this size.

**Cost and scope.** 53 minutes (36 for the split, 17 for the wait run), over the 30 minute limit of tier A.
The task as sent named L = 7 to 12; the arm ran to L = 14, and L = 14 alone took 7343 cpu-seconds. Reported
to the human.

---

### K16 · In the exact chain at L = 12 the bath energy given up per cycle falls slowly with the cycle number and ten cycles do not tell W = 0 from W = 10; by a hundred cycles three W = 0 seeds have stopped giving energy while their NV still depolarises

**Owner.** Numerics (density matrix), E061, 2026-12-18. Report `reports/E061_density_matrix.md`, printed
output `reports/E061_density_matrix_output.txt`. Prediction on file first: the dispatcher's, `results.tsv` row
E061p (commit 8620e01, 16:30:52). Runner and statistics frozen before the run (`MBC_density_matrix` 953e4e3,
16:34:20); table 335c4e7 before the comparison 5811dd5. Proposed by the Theorist as a free preparation for
the chain of ten cycles at L = 17 (`reports/E060_theorist.md`, section 4 d).

**Claim.** Chain without read-out, exact: 100 cycles at 4.0 MHz, the NV traced out and put back in −X after
each. dE(m) is the change of the P1 energy (P1–P1 plus onsite) over cycle m.

- Over ten cycles the fall of dE(m) is the same at W = 0 and W = 10. The dispatcher's prediction (W = 0 keeps
  giving energy longer) fails.
- The control at T = 200 μs behaves like the short cycles of 20 and 50 μs.
- After the fact, not a fixed statistic: at m = 100 the order is the reverse of the prediction. W = 0 gives
  less than W = 10 in 9 of 10 seeds, and three W = 0 seeds (311, 314, 316) have stopped.
- The energy given up in 100 cycles is the same at both W.

**Numbers.** L = 12, seeds 309 to 318, all 60 chains usable (dE(1) < 0). Checks: trace 6e-14; the state after
cycle 1 equals the E037 code exactly.

| T (μs) | W | median dE(1) (MHz) | median r10 | median r100 | pooled, m = 10 | pooled, m = 100 | median energy after 100 cycles (MHz) | seeds with r10(W = 0) > r10(W = 10) |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | −0.348 | 0.399 | 0.100 | 0.248 | 0.038 | −5.70 | 4 of 10 |
| 20 | 10 | −0.281 | 0.364 | 0.131 | 0.377 | 0.101 | −5.81 | |
| 50 | 0 | −0.479 | 0.327 | 0.046 | 0.214 | 0.029 | −6.13 | 5 of 10 |
| 50 | 10 | −0.325 | 0.351 | 0.121 | 0.355 | 0.091 | −6.42 | |
| 200 | 0 | −0.538 | 0.266 | 0.034 | 0.198 | 0.025 | −6.55 | 3 of 10 |
| 200 | 10 | −0.350 | 0.313 | 0.109 | 0.349 | 0.089 | −6.82 | |

r10 = dE(10)/dE(1), r100 = dE(100)/dE(1). Predicted: at least 7 of 10 and a ratio of medians of at least 1.5
at T = 20 μs; found 4 of 10 and 1.10. Seeds 311, 314, 316 at W = 0: r100 between 7e-6 and 2e-3 at every T,
while the NV still ends each cycle with p₊ = 0.28 to 0.30 (311, 314) and 0.10 (316). At W = 10 the onsite
term carries most of dE(1) in 7 of 10 seeds, and the P1–P1 term is positive in 309, 315, 316.

![E061 energy per cycle](figures/E061_energy_per_cycle.png)

*|dE(m)|/|dE(1)| against the cycle number, log-log, one panel per cycle length. Navy: W = 0. Crimson:
W = 10. Thin lines: seeds. Thick lines: medians.*

**Dispatcher's reading.** Supported, and my prediction is wrong. The two thick lines lie on each other up to
about m = 30 in all three panels; the crimson bundle is tight, and three thin navy curves fall away from
m ≈ 5 on. I recounted the paired counts from the printed table (4, 5, 3 of 10; and 9 of 10 at m = 100 for
T = 20 μs). Three remarks.

1. From r10 ≈ 0.35 and r100 ≈ 0.12 at W = 10 the fall is close to m^−0.45 (two points, my arithmetic, not a
   fit). A sum of such terms keeps growing: after 100 cycles the bath is not exhausted at W = 10.
2. The NV's lost polarisation is not a measure of cooling. In 311 and 314 at W = 0 the NV ends every late
   cycle 30 % depolarised and the bath energy does not move. These are the two strongly tilted seeds of K14.
   The arm's guess of a trapped state of the bath at W = 0 is not tested.
3. What it means for the chain of ten cycles at L = 17 (E060, first choice). Its energy lines read "at
   W = 10 the energy given up in cycle 10 is below half of cycle 1; at W = 0 above a third". At L = 12 both
   W sit at 0.27 to 0.40, inside both lines at once. If L = 17 behaves like L = 12, ten cycles will not
   separate W by the energy; the difference shows near m = 30 to 100 and with the opposite sign. This is
   L = 12 and says nothing firm about L = 17. Sent to the Theorist as E064.

**Added by E064 (Theorist, 2026-12-18 16:56; `reports/E064_theorist.md`, script `reports/E064_theorist_law.py`; theory,
all of it after seeing the numbers).**

- *A law with no parameter.* Independent two-level lines of the bath, each driven to saturation within a
  cycle (coupling times T above 1), detunings spread evenly: each cycle takes the fraction
  ε = g²/[2(g² + δ²)] of what a line still holds, and r_m = dE(m)/dE(1) = 0.750, 0.423, 0.272, 0.149, 0.080
  at m = 2, 5, 10, 30, 100, with the tail √(2/(πm)). Pooled W = 10 at L = 12: 0.70 to 0.73, 0.47 to 0.50,
  0.35 to 0.38, 0.20 to 0.22, 0.09 to 0.10. W = 0 follows it to m = 10 and then falls below. The dispatcher
  ran the script and gets the same numbers. The law is right at m = 2 and 100 and 20 to 30 % low in between.
  Its reading: over ten cycles the energy record at L = 12 measures the tail of a Lorentzian, at both W, and
  says nothing about the bath. The dispatcher's m^−0.45 is this law.
- *The contrast.* A bath that refills and cools as a whole would give r₂ = 0.98 and r₁₀ = 0.78 to 0.88 with
  the L = 17 numbers at W = 0.
- *Withdrawn by the Theorist:* the energy lines of E060 for the ten-cycle chain ("W = 10 below a half, W = 0
  above a third": a third is the independent-line value itself), and "the probability of + at a reset" as a
  second measure of the energy per cycle.
- *New lines for L = 17:* W = 10, weak five, r₁₀ between 0.25 and 0.42, wrong if above 0.5. W = 0: r₁₀ ≥ 0.5
  means the clean bath refills at L = 17; below 0.45 means it behaves as L = 12 and the energy record of ten
  cycles decides nothing. The Theorist holds this at even odds.
- *A check on existing data first (E066, dynamite, tier A):* r₂ at L = 17 from chains that are valid up to
  cycle 2 (N6). r₂(W = 0) above 0.85 with r₂(W = 10) below 0.8: run the ten-cycle chain as specified. Both
  near 0.7: do not run it for the energy record. Both above 0.85: it rests on its probes.
- *The click record alone does not carry the ten-cycle chain.* In the weak five only 0.1 to 0.55 of the
  clicks at L = 12 are quanta taken from the bath; the rest is tilt. Expected difference of the conditional
  probabilities about 0.02 against an error of 0.02 per seed with 200 trajectories. Being computed exactly
  at L = 12 as E065.
- *Where the NV's energy goes in the stopped seeds (derived).* Right after a reset the NV–P1 term is zero
  for any bath state. If the bath gives nothing, the NV's gain ω·p₊ (1.1 to 1.2 MHz per cycle in 311, 314)
  is the NV–P1 term's loss, and the reset puts it back: no net energy leaves.
- *The arm's guess of a state trapped by spin-flip symmetry is ruled out by the Theorist for L = 12
  (derived):* with 11 P1 there is no sector with S_z = 0, and the flip only maps sector m onto −m.
- *Hypothesis for the stopped state:* no transition of the bath at the NV's splitting, raised by the tilt,
  has anything left; at W = 0 the bath's transitions end at a few MHz, at W = 10 they spread to 20 MHz. Not
  explained by it: 313 at W = 0 is as tilted and does not stop. Test on file (E067, density matrix, after
  E065): continue the stopped chains for ten cycles at 2, 3, 6, 8 MHz and at 4 MHz as the null;
  g = dE(first cycle)/dE(1). Used-up slice: g ≥ 0.05 at one frequency or more in each seed and null below
  0.003. Wrong if g < 0.01 at all four frequencies in two or more of the three seeds.
- *Why the cycle length does not matter (derived for two levels):* for g·T above 1 the transfer averaged
  over T does not contain T, and the width of a line is its coupling g, not 2π/T. dE(1) at 20 μs is already
  65 % (W = 0) and 80 % (W = 10) of that at 200 μs. Consequence drawn by the Theorist: "levels per burn
  window", the count E037 was organised by, is the wrong count, and T = 200 μs was never a control.

**Added by E067 (density matrix, 2026-12-18 18:03; `reports/E067_density_matrix.md`): the three stopped chains do not
have one explanation.** The Theorist's test (E064 section 3, on file in 377a41c; runner eba72c4; table
72c6916 before the comparison 60ffe38): take the bath after 100 cycles at 4.0 MHz and continue with the
drive at another frequency; g = energy given in the first continued cycle over dE(1).

| chain | 2 MHz | 3 MHz | 4 MHz (null) | 6 MHz | 8 MHz |
|---|---|---|---|---|---|
| 311, W = 0 (stopped) | −0.249 | −0.114 | 2e-4 | 0.094 | 0.097 |
| 314, W = 0 (stopped) | −0.137 | −0.045 | 6e-5 | 0.040 | 0.044 |
| 316, W = 0 (stopped) | −0.023 | 0.015 | 8e-4 | −0.014 | −0.010 |
| 313, W = 0 (control) | −0.124 | 0.034 | 0.083 | 0.372 | 0.590 |
| 311, 314, 316 at W = 10 (controls) | −0.107, −0.040, 0.237 | −0.009, 0.082, 0.367 | 0.044, 0.072, 0.111 | 0.333, 0.336, 0.644 | 0.473, 0.429, 0.637 |

The null holds (below 0.003 in all three). The Theorist's line "the slice at the NV's splitting is used up:
g of 0.05 or more at some other frequency in each of the three" holds in 311 only (`discard`). Its wrong-if
line "dark at every drive in two or more" is not met either: 316 is dark except for 0.015 at 3 MHz, and 314
gives 0.04 in the first cycle at 6 to 8 MHz but takes energy over ten cycles. The controls give 3.5 to 7
times more than 311 at 6 to 8 MHz. Moved down to 2 MHz, six of the seven chains heat the bath. At cycle
100 the read-out splits every chain into a branch in which the bath gave and one in which it took (314:
−0.404 MHz with weight 0.30 against +0.174 with weight 0.70, summing to −5e-5); in the stopped chains the
two cancel, in the controls they do not.

![E067 stopped chains at other drives](figures/E067_stopped_chains.png)

*g against the drive of the continuation, symmetric log axis. Crimson: the three stopped W = 0 chains. Grey
dashed: 313 at W = 0. Grey: the same three seeds at W = 10.*

**Dispatcher's reading.** Supported as a negative: the three crimson lines go three ways above 4 MHz (311
and 314 up to 0.1 and 0.04, 316 below zero), and all of them stay an order of magnitude under the grey
ones. So "nothing left at the NV's splitting, plenty elsewhere" is not what a stopped chain is; after 100
cycles at 4 MHz these baths have little to give at any drive tried. Whether that is a cold bath or a state
the NV cannot reach is not separated. The heating at 2 MHz in controls as well was not predicted by anyone.
The Theorist has withdrawn the hypothesis of E064, section 3, for 314 and 316 (2026-12-18 18:18; `reports/E074_theorist.md`,
section 5); it stands for 311 only.

**Does not fit, not explained.** Why three W = 0 seeds stop; why the cycle length does not matter (T = 200 μs
was meant as the control where nothing refills); why the total after 100 cycles is the same at both W.

---

### K17 · In the exact reset chain at L = 12 a + outcome is followed by more + outcomes, in every seed and at both W; the correlation is larger and lasts longer at W = 10

**Owner.** Numerics (density matrix), E065, 2026-12-18. Report `reports/E065_density_matrix.md`, printed
output `reports/E065_density_matrix_output.txt`. Predictions on file first: the dispatcher's (`results.tsv`
row E065p, commit 7148252, 16:55:17) and the Theorist's click-record lines for the ten-cycle chain
(`reports/E060_theorist.md`, rank 1). Runner frozen 984788b (16:56:55), table b996c19 (17:02:56) before the
comparison e38755e.

**Claim.** Read the NV in the X basis at the end of cycle m, then follow each branch without read-out and read
again l cycles later. C(l; m) = P(+ at m + l | + at m) − P(+ at m + l | − at m).

- C(1; m) is positive in every seed at m = 10 and 30, at W = 0 and 10, at cycles of 200 and 20 μs. The five
  seeds that carry the narrow mark at L = 17 are not near zero. The Theorist's line "in the weak five a + is
  followed by fewer +" and the dispatcher's line "below 0.02 in the weak five" both fail.
- In 311 and 314 the correlation falls by 0.84 and 0.93 per lag at W = 10 and faster at W = 0, inside the
  Theorist's range of 0.65 to 0.95.
- Noticed after the run on seeds 309 to 318, then confirmed on new seeds 324 to 336 with the lines fixed
  first (E068, below): the correlation is larger at W = 10 than at W = 0 (21 of 23 seeds), and it lasts
  longer at W = 10 (23 of 23 seeds).

**Numbers.** L = 12, seeds 309 to 318, m = 10, T = 200 μs. Checks: the two branches recombine to the chain
without read-out to 1e-16.

| seed | W = 0: p₊ | C(1) | C(4) | W = 10: p₊ | C(1) | C(4) |
|---|---|---|---|---|---|---|
| 309 | 0.061 | 0.035 | 0.018 | 0.044 | 0.047 | 0.033 |
| 310 | 0.116 | 0.074 | 0.023 | 0.101 | 0.075 | 0.045 |
| 311 | 0.315 | 0.028 | 0.013 | 0.323 | 0.090 | 0.052 |
| 312 | 0.090 | 0.041 | 0.014 | 0.076 | 0.089 | 0.071 |
| 313 | 0.270 | 0.138 | 0.097 | 0.256 | 0.206 | 0.162 |
| 314 | 0.304 | 0.035 | 0.026 | 0.288 | 0.121 | 0.096 |
| 315 | 0.065 | 0.043 | 0.018 | 0.059 | 0.066 | 0.044 |
| 316 | 0.119 | 0.020 | 0.007 | 0.117 | 0.080 | 0.060 |
| 317 | 0.085 | 0.060 | 0.024 | 0.074 | 0.085 | 0.071 |
| 318 | 0.205 | 0.081 | 0.045 | 0.208 | 0.134 | 0.115 |
| median | | 0.042 | | | 0.087 | |

Median C(1; m) at m = 1, 10, 30: W = 0: 0.016, 0.042, 0.041; W = 10: 0.064, 0.087, 0.092 (T = 200 μs; the
same within 0.01 at 20 μs). Median C(4)/C(1): 0.45 at W = 0, 0.76 at W = 10. Click pairs needed to see
C(1; 10) at three binomial errors: median 2 020 per seed at W = 10 (247 to 7 710), 7 240 at W = 0 (522 to
25 000). After a + outcome the bath gives more energy in the next cycle than after a − outcome, in 9 of 10
seeds at every W and T; the exception is 314.

![E065 click correlation](figures/E065_click_correlation.png)

*C(l; m = 10) against the lag l, cycles of 200 μs, W = 0 (left) and W = 10 (right). Navy: 309, 310, 312,
315, 317. Crimson: 311, 314. Grey: 313, 316, 318.*

**Dispatcher's reading.** Supported, and my prediction for the weak five is wrong. Every line is above zero
in both panels. The right panel sits higher and its lines are flatter: at W = 0 they fall by half over four
lags, at W = 10 by a quarter. The colours do not sort: the largest values are the grey 313 and 318, and at
W = 0 the two crimson seeds lie among the navy ones. Three remarks.

1. This is the first statistic at a small size that separates W = 0 from W = 10 in every seed (K15 and K16
   did not). It was noticed after the run, so it is not yet a finding; E068 puts it to new seeds.
2. A positive sign says the outcome carries news about a slow property of the bath that sets p₊, not that a
   quantum was taken from a finite supply. That the bath gives more after a + outcome points the same way.
   My reading, not tested.
3. For a trajectory run at L = 17: the Theorist estimated (E064) a difference of about 0.02 in the weak
   five against an error of 0.02 per seed. At L = 12 the difference is 0.05 to 0.09 at W = 10. With 200
   trajectories and ten resets a seed has 1 800 pairs of successive outcomes, close to the 2 020 needed at
   W = 10 and a quarter of what W = 0 needs per seed. So the click record may carry more than the Theorist
   allowed. This assumes L = 17 is like L = 12.

**Added by E068 (density matrix, 2026-12-18 17:14; `reports/E068_density_matrix.md`): the difference between W = 0 and
W = 10 holds on new seeds.** Seeds 324 to 336, never used before, E065 code unchanged. The dispatcher's
prediction was on file first (`results.tsv` row E068p, commit 9da331f, 17:04:50; runner 9bd29e1, 17:06:28;
table b52136e before the comparison c67e0cb). All three lines hold.

| statistic, m = 10 | predicted | found on 324 to 336 | with 309 to 318 |
|---|---|---|---|
| C(1; 10) larger at W = 10 than at W = 0 | at least 10 of 13 | 11 of 13 (not 331, 333) | 21 of 23 |
| C(4)/C(1) larger at W = 10 than at W = 0 | at least 10 of 13 | 13 of 13 | 23 of 23 |
| C(1; 10) > 0 at both W | 13 of 13 | 13 of 13 | 23 of 23 |

Medians on the new seeds: C(1; 10) = 0.057, 0.073, 0.083 and C(4)/C(1) = 0.36, 0.45, 0.72 at W = 0, 5, 10.
W = 5 was added because time was left and is not part of the prediction: it lies between W = 0 and W = 10
in 12 of 13 seeds for C(1) and in 13 of 13 for C(4)/C(1). The same counts hold at m = 30. Pairs of outcomes
needed at three errors: median 1 826 at W = 10 (82 to 10 408), 3 218 at W = 0 (864 to 21 477).

![E068 click correlation on new seeds](figures/E068_click_new_seeds.png)

*Left: C(1; 10) at W = 10 against W = 0, one point per seed. Right: the persistence C(4)/C(1), W = 10 against
W = 0. Grey: seeds 309 to 318. Crimson: new seeds 324 to 336. Dashed: the diagonal.*

**Dispatcher's reading.** Supported. I recounted both counts from the per-seed table. In the right panel
every point, grey and crimson, lies above the diagonal with room to spare; in the left panel two crimson
points lie just below it, both seeds with a small probability of + (0.04 and 0.05). So the persistence over
four resets is the clean separator, and the size at lag 1 the weaker one. What this is: how long the reset
record remembers itself is longer with disorder, in every one of 23 realizations, at a size where neither
the split of the burned slice (K15) nor the energy per cycle (K16) told W = 0 from W = 10. What it is not
yet: a statement about L = 17, or about how it changes with size (E071).

**Cross-check at L = 17, already on file and overlooked (dispatcher, 2026-12-18 17:09).** The block "Added by E034"
under N6 holds the same statistic for resets 2 and 3 at L = 17, W = 10, 4.0 MHz, 500 trajectories with a
fresh draw: the probability of + is 0.152 after a + and 0.119 after a − in seed 312 (difference +0.033), and
0.544 against 0.406 in seed 313 (+0.138). So the sign of K17 holds at L = 17 in both seeds for which it can
be read, one of them a seed of the weak five, and the Theorist's sign line of E060 was contradicted by data
on file when it was written; neither the Theorist nor the dispatcher noticed. Two consequences. The values
at L = 17 are smaller than at L = 12 (0.089 and 0.206 at cycle 10). And the dynamite code knows the
probability of + for every trajectory, with a spread between trajectories of about 0.001: if a chain
stores that probability at each reset, the correlation is known from a few tens of trajectories, not from
the thousands of outcome pairs counted above. The same statistic for all ten sweep seeds and three W is
asked for as E070.

**Added by E070 (dynamite, 2026-12-18 17:15; `reports/E070_dynamite.md`, table `reports/E070_table.md`): at L = 17 the
first reset already shows it, at W = 10 in every seed and hardly at W = 0.** Data on disk: the sweep (cycle 1
and a second cycle at the same drive after the reset; seeds 309 to 318, W = 0, 5, 10, eight cooling
frequencies, 50 trajectories per cell) and traj_conv (W = 10, 4.0 MHz, seeds 312 and 313, 1000 trajectories,
three clean cycles). C = mean probability of + at the end of cycle 2 over the trajectories whose first reset
gave +, minus that over those that gave −. The dispatcher's prediction was on file first (row E070p, commit
5f014d9; script 6562242; table 41909b4 eleven seconds before the comparison 65c0bd9, so that the prediction
was not opened before the table rests on the arm's word).

| seed | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 309 | +0.020 | +0.033 | +0.034 |
| 310 | +0.005 | +0.009 | +0.037 |
| 311 | +0.003 | +0.012 | +0.034 |
| 312 | −0.025 | +0.014 | +0.031 |
| 313 | +0.026 | +0.079 | +0.135 |
| 314 | −0.016 | +0.000 | +0.026 |
| 315 | +0.003 | +0.031 | +0.035 |
| 316 | +0.034 | +0.153 | +0.168 |
| 317 | −0.008 | +0.018 | +0.044 |
| 318 | +0.014 | +0.033 | +0.076 |
| median | +0.004 | +0.025 | +0.036 |

Compared at the same cooling frequency and then averaged over the eight (errors 1e-4 or less, from the 50
states). Positive in 10 of 10 seeds at W = 10 and W = 5, in 7 of 10 at W = 0. Larger at W = 10 than at W = 0
in 10 of 10 seeds, and in 8 of 8 to 10 of 10 at every single frequency. Against the cooling frequency the
median at W = 10 falls from +0.086 at 1 MHz to +0.022 at 8 MHz; at W = 0 it is +0.02 below 3 MHz, zero
near 4.5 MHz and −0.021 at 8 MHz. traj_conv, W = 10, 4.0 MHz: C = +0.033 (312) and +0.138 (313) at the first
reset, +0.043 and +0.142 at the second; at lag 2 it keeps 0.57 ± 0.03 (312) and 0.95 ± 0.03 (313) of its
lag 1 value. Third cycle of the bath energy: r₃ = 0.648 (312) and 0.493 (313), r₃/r₂ = 0.854 and 0.807 (the
law of E064 gives r₃ = 0.594 and r₃/r₂ = 0.79; the dispatcher's arithmetic).

![E070 click correlation at L = 17](figures/E070_click_L17.png)

*Left: C per seed at W = 0 (black), 5 (dark blue), 10 (light blue). Filled: compared at the same cooling
frequency, then averaged. Open: the two class means pooled over frequencies first, as the dispatcher asked.
Right: median over seeds against the cooling frequency.*

**Dispatcher's reading.** Supported for W = 10 and for the order of the three W; and the statistic I asked
for was wrong. Pooling the class means over frequencies before taking the difference mixes runs with
different levels of P₂ and different numbers of + outcomes: the open symbols sit at +0.05 to +0.13 where
the filled ones are near zero (seed 310 at W = 0: +0.130 against values between −0.03 and +0.03 at every
frequency). The arm saw this and reported both. By the pooled statistic lines (a) and (b) of my prediction
hold with 10 of 10 and 7 of 10; by the sound one with 10 of 10 and 10 of 10. Line (c) fails: in seed 312
the correlation keeps 0.57 of its value at lag 2, not 0.7 or more (`discard`). What the figure shows: the
light blue filled points are above zero in every seed, the black ones scatter around zero, and in the right
panel the three curves keep their order at every frequency. So at L = 17 the first reset already tells
W = 10 from W = 0, in every seed, at a size 32 times larger than L = 12 in Hilbert space. Limits: one reset
only in the sweep, no sweep run at 4.0 MHz, lag 2 for two seeds only; all cells of a seed share the same 50
reset draws, so counts across frequencies are not independent tests. The values in the five weak seeds
(+0.03 to +0.04) are about half of those at L = 12, cycle 1 or 10. Practical point, confirmed: with the
probability stored per trajectory the errors are 1e-4 from 50 states, so a chain does not need thousands of
outcome pairs.

**Added by E069 (Theorist, 2026-12-18 17:22; `reports/E069_theorist.md` with `E069_theorist_tilt.py`,
`E069_theorist_score.py` and their outputs): where the sign comes from, and a number from the couplings
alone that orders the seeds.**

- *Derived (exact identity, its section 1.1; not checked by an arm):* C(1) is a variance term minus a
  depletion term. Independent lines of the bath give a negative C (the Theorist's failed line of E060). A
  click caused by the tilt of the NV in the field of a P1 configuration gives a positive C, the spread of p₊
  over configurations. The slow property of the bath is the configuration of the P1.
- *The number.* From the couplings J₀ᵢ and the drive alone, over all 2¹¹ configurations: Q10, the spread of
  the tilt probability with a share 0.2 of definite precession phase (the 0.2 read off seeds 313 and 314
  after the fact). Line filed: the rank correlation of Q10 with C(1; 10) at W = 10 over the new seeds 324 to
  336 is at least 0.5. **Found +0.87.** The dispatcher reran the script and recomputed the rank correlation
  from the E068 table: +0.87 on the new seeds; +0.99 on the old seeds 309 to 318, which the form of Q10 had
  seen. The sizes agree as well: C(1; 10) is 1.2 times Q10 in the median on both sets. The mean tilt alone
  gives +0.80, so the gain from the spread is small. That the lines were written before E068 was opened
  rests on the Theorist's word (the E068 report was on disk two minutes before the script).
- *Two of its lines fail, the same statement twice (`discard`):* "at W = 0 the precession phase averages, so
  only the size of the tilt counts". Seed 330, where one P1 tilts the NV fully in both of its states, has
  C = 0.102 at W = 0 (filed: at most 0.04), and the W = 0 number Q0 orders the new seeds with −0.12 (filed:
  at least 0.3; recomputed −0.13).
- *At L = 17 (E070), its lines filed before the addendum by its word:* the weak five at W = 10 have a median
  of 0.0335 (filed 0.005 to 0.035); C at 2 MHz over C at 6 MHz is above 2 in 5 of 5; "311, 314, 318 above the
  weak five" is not met. Its reading of 313 and 316: one P1 tilts the NV fully there, so the size of the
  tilt carries no news, and the correlation found (0.03 at W = 0, 0.14 and 0.17 at W = 10) can only come from
  a field that holds still for a whole cycle of 200 μs. In the weak five the correlation exceeds what tilt
  can give by 0.9 to 3.2 times: there the news is in which quanta are on offer. 311 and 314 sit low; not
  explained.
- *The persistence is counted in cycles, not in time* (0.78 over four cycles of 20 μs against 0.76 for
  200 μs at W = 10). Derived: every cycle conserves the total S_z of the P1, so part of the correlation can
  never decay. The split was made as E072 (below): that part is at most 4 % of the correlation, so the
  conservation law is not the memory.
- *Why the bath gives more after a +:* selection over configurations (those that make + likely also give
  more), a reading. For 314 the stopped chain is two flows that cancel (+0.117 MHz after +, −0.053 after −),
  which contradicts the Theorist's own "nothing left to give" of E064.

**Added by E071 (density matrix, 2026-12-18 17:33; `reports/E071_density_matrix.md`): the persistence falls with size at
both W and the difference between them stays near 0.25.** E065 code, seeds 309 to 318 at L = 8, 10, 12 and
seeds 309 to 314 at L = 13 (cut before the run to fit the time). P = C(4; 10)/C(1; 10). The dispatcher's
prediction was on file first (row E071p, commit 713d684; runner 5dac6d6; table 97b04cf before the comparison
a2b5b6c). All three lines hold by the letter, the second by 0.006.

| L | seeds | median P, W = 0 | median P, W = 10 | gap | seeds with P larger at W = 10 | median C(1; 10), W = 0 / 10 |
|---|---|---|---|---|---|---|
| 8 | 10 | 0.640 | 0.859 | 0.219 | 10 of 10 | 0.072 / 0.116 |
| 10 | 10 | 0.575 | 0.841 | 0.266 | 10 of 10 | 0.058 / 0.105 |
| 12 | 10 | 0.447 | 0.765 | 0.318 | 10 of 10 | 0.042 / 0.087 |
| 13 | 6 | 0.445 | 0.690 | 0.246 | 5 of 6 (not 314) | 0.043 / 0.076 |

On the six seeds present at every size: W = 0: 0.633, 0.586, 0.494, 0.445; W = 10: 0.839, 0.843, 0.749, 0.690;
gap 0.21, 0.26, 0.26, 0.25. Predicted, L = 8 against L = 12 on ten seeds: (a) a fall of at least 0.05 at
W = 0, found 0.193; (b) a change below 0.10 at W = 10, found 0.094; (c) the gap larger by at least 0.05,
found +0.099.

![E071 persistence against size](figures/E071_persistence_vs_L.png)

*Left: P against L, thin lines per seed, thick lines the median; navy W = 0, crimson W = 10; the L = 13
medians are over six seeds. Right: median C(1; 10) against L.*

**Dispatcher's reading.** The lines hold, but what I meant by the second one does not. I expected the
persistence at W = 10 to stay put while the one at W = 0 falls. The left panel shows both thick lines
falling, the crimson one from L = 10 on, and L = 13 continues it (0.69). On the six seeds present throughout,
the gap is flat at 0.25 from L = 10. The right panel shows the correlation itself falling with size at both
W, with W = 10 above W = 0 by a factor of about two throughout. So up to L = 13: the two W stay apart by a
constant amount, and neither is size-independent. Nothing here says whether the difference survives to
L = 17; the first reset at L = 17 (E070) says the correlation itself still separates W there. One point of
care: part of any persistence is the conservation of the P1's total S_z (E069), and that part shrinks in
relative terms as the number of sectors grows; E072 separates it.

**Added by E072 (density matrix, 2026-12-18 17:56; `reports/E072_density_matrix.md`): the conservation of the P1's total
S_z is not the memory.** C(l) split exactly into the part that comes from the spread of p₊ between S_z
sectors, which no cycle can erase, and the part within sectors (formula in the report; the two add up to
the C of E065 to 2e-16). L = 12, seeds 309 to 318, m = 10. The Theorist's lines were on file first
(`reports/E069_theorist.md` sections 2 and 8, commit 0367f29; runner 4b51400, with one bug in the lag fixed in
9d1c7c2 after the built-in check against E065 failed and before any result was read; table 7aa6523 before
the comparison 0ebf6c7).

| statistic | Theorist's line | found |
|---|---|---|
| W = 10: within-sector part more than half of C(4) | at least 7 of 10 | 10 of 10 (share 0.95 to 1.00) |
| W = 0: within-sector part falls by more than half from lag 1 to 4 | at least 7 of 10 | 6 of 10 (`discard`, by one) |
| persistence of the within-sector part larger at W = 10 than at W = 0 | (dispatcher's count, no line) | 10 of 10; medians 0.763 against 0.440 |
| S(10)/S(2) larger at W = 10 | at least 8 of 10, wrong if fewer than 6 | 2 of 10 (`discard`) |

The between-sector part is 0.0002 to 0.0024, at most 4 % of C(1), and flat over four lags. S(m), the spread
over the 512 outcome records of nine resets of the probability of + at reset m, grows with m in every seed
and is larger at W = 10 in absolute terms in 10 of 10 seeds at m = 10, but it grows by a smaller factor there
(median 2.06 against 2.58 at W = 0) because it starts three times higher. The dispatcher asked for the
standard deviation where the Theorist had defined a normalised variance; the arm computed both and the
count is 2 of 10 under both.

![E072 S_z split](figures/E072_sz_split.png)

*Left: median over seeds of the between-sector part (dashed, squares) and the within-sector part (solid) of
C(l; 10) against the lag; navy W = 0, crimson W = 10. Right: persistence of the within-sector part, W = 10
against W = 0, one point per seed; dashed: the diagonal. (The legend covers part of the W = 10 curve at lags
3 and 4.)*

**Dispatcher's reading.** Supported. The two dashed lines lie on zero; everything is in the solid ones, and
the crimson solid line flattens after lag 2 while the navy one keeps falling. In the right panel all ten
points are above the diagonal. So the longer memory of the reset record at W = 10 is a property of the
dynamics inside the sectors, not of the conserved S_z. By the Theorist's own rule (E069 section 8: "if that
fails, S is not the statistic") the growth of S(m) is dropped as a statistic for the chain; the persistence
C(4)/C(1) stays.

**Added by E076 (density matrix, 2026-12-18 18:16; `reports/E076_density_matrix.md`): with all ten seeds at L = 13 the gap
between W = 10 and W = 0 grows with size; this corrects the reading under E071.** The four seeds missing at
L = 13 (315 to 318) were run with the E071 code. The dispatcher's prediction was on file first (row E076p,
commit b6ecaf9; runner bf9e848; table d6513df before the comparison 9b401fc). All three lines hold: median P
at W = 10 is 0.679 (predicted 0.62 to 0.74), the gap is 0.340 (predicted at least 0.18), P is larger at W = 10
in 9 of 10 seeds (predicted at least 8; the exception is 314).

| L | median P, W = 0 | median P, W = 10 | gap | seeds with P larger at W = 10 | median C(1; 10), W = 0 / 10 |
|---|---|---|---|---|---|
| 8 | 0.640 | 0.859 | 0.219 | 10 of 10 | 0.072 / 0.116 |
| 10 | 0.575 | 0.841 | 0.266 | 10 of 10 | 0.058 / 0.105 |
| 12 | 0.447 | 0.765 | 0.318 | 10 of 10 | 0.042 / 0.087 |
| 13 | 0.339 | 0.679 | 0.340 | 9 of 10 | 0.046 / 0.076 |

Ten seeds at every size. The six seeds of E071 alone give a gap of 0.21, 0.26, 0.26, 0.25; the four new
ones 0.23, 0.36, 0.38, 0.36. At L = 13 the spread over seeds is wide: P from 0.49 to 0.81 at W = 10 and from
0.18 to 0.76 at W = 0. L = 14 was timed (about 25 minutes per job with four at once) and not run, because
it did not fit the limit.

![E076 persistence against size, ten seeds](figures/E076_persistence_L13_L14.png)

*P against L, thin lines per seed, thick lines the median of ten; navy W = 0, crimson W = 10. No L = 14
points.*

**Dispatcher's reading.** Supported. Both thick lines fall, and from L = 12 to 13 they fall faster than
before: by 0.09 at W = 10 and by 0.11 at W = 0. The two stay apart and move apart, 0.22 to 0.34. So "the gap
is flat near 0.25", which I wrote under E071, was a property of the six seeds that happened to be run; with
ten it grows. What separates the two W up to L = 13 is that the clean bath loses the record faster; neither
has a plateau. Carried on at the last pace, the persistence at W = 10 would be 0.3 to 0.5 at L = 17 and the
one at W = 0 near zero; that is my arithmetic on four sizes and not a prediction anyone has filed.

**Added by E077 (density matrix, 2026-12-18 18:32; `reports/E077_density_matrix.md`): at L = 14, on two seeds, the
persistence is still larger at W = 10, and it is still falling at both W.** Cycle 10 only, seeds 312 and 313.
The dispatcher's prediction was on file first (row E077p, commit 9c0a9ba 18:16:55; runner 70d0b2a 18:17:54;
table 6c3bec5 18:30:41; comparison 58434fd 18:31:01, twenty seconds after the table, so the order rests on
the arm's word). All lines hold, two of them narrowly: P at W = 10 in 312 is 0.622 (window 0.60 to 0.75), and
the gap in 313 is 0.175 (bound 0.15). The m = 10-only path gives the stored L = 12 values exactly.

| seed | W | C(1; 10) | C(4; 10) | P at L = 14 | P at L = 13 | change |
|---|---|---|---|---|---|---|
| 312 | 0 | 0.031 | 0.006 | 0.192 | 0.263 | −0.071 |
| 313 | 0 | 0.093 | 0.053 | 0.569 | 0.610 | −0.042 |
| 312 | 10 | 0.065 | 0.040 | 0.622 | 0.719 | −0.097 |
| 313 | 10 | 0.207 | 0.154 | 0.743 | 0.795 | −0.052 |

Gap per seed at L = 10, 12, 13, 14: 312 0.48, 0.46, 0.46, 0.43; 313 0.20, 0.09, 0.19, 0.18.

![E077 persistence at L = 14, seeds 312 and 313](figures/E077_persistence_L14.png)

*P against L for 312 (circles) and 313 (squares); navy W = 0, crimson W = 10; grey: the ten-seed medians to
L = 13 (dashed W = 0).*

**Dispatcher's reading.** Supported for what it is, two seeds. All four lines go down from 13 to 14, and the
crimson ones go down by more than the navy ones (0.10 and 0.05 against 0.07 and 0.04), the opposite of the
ten-seed step from 12 to 13. So the gap in these two seeds shrinks by 0.03 and 0.01; it does not grow. There
is no plateau at W = 10: 313 held near 0.79 from L = 10 to 13 and then fell. The two seeds are not a sample of
the ten (313 is the strongly coupled one, 312 has the second lowest W = 0 value), so nothing here says what
the median gap does at L = 14. The other four seeds of E071 at L = 14 are asked for in E078.

**Added by E078 (density matrix, 2026-12-18 18:56; `reports/E078_density_matrix.md`): six seeds at L = 14. The persistence
at W = 10 falls again in every seed; the gap to W = 0 neither closes nor grows; one W = 0 seed loses its click
correlation altogether.** Seeds 309, 310, 311, 314, cycle 10 only, with 312 and 313 from E077. The dispatcher's
prediction was on file first (row E078p, commit ed0db53 18:32:05; runner 0772cc8 18:32:47; table 316b1c3
18:55:07; the arm states it opened the prediction at 18:55:14; comparison 0ed5be7). All three lines hold:
six-seed median P at W = 10 is 0.628 (predicted 0.55 to 0.66); the gap of the medians is 0.245 or 0.312
(predicted at least 0.15); 3 of the 4 new seeds have P larger at W = 10 (predicted at least 3).

| seed | P at W = 0, L = 13 | L = 14 | P at W = 10, L = 13 | L = 14 |
|---|---|---|---|---|
| 309 | 0.341 | 0.255 | 0.662 | 0.651 |
| 310 | 0.301 | 0.316 | 0.492 | 0.427 |
| 311 | 0.549 | 0.451 | 0.577 | 0.562 |
| 312 | 0.263 | 0.192 | 0.719 | 0.622 |
| 313 | 0.610 | 0.569 | 0.795 | 0.743 |
| 314 | 0.759 | unusable: C(1; 10) = 0.002 | 0.733 | 0.635 |

Six-seed median at W = 10 over L = 8, 10, 12, 13, 14: 0.839, 0.843, 0.749, 0.690, 0.628.

![E078 persistence to L = 14, six seeds](figures/E078_persistence_L14_six.png)

*P against L, thin lines per seed, thick lines the medians of the usable jobs; navy W = 0, crimson W = 10.
The W = 0 point of 314 at L = 14 is not drawn.*

**Dispatcher's reading.** Supported for W = 10: every thin crimson line goes down from 13 to 14 and the thick
one loses 0.06 per spin over the last two steps, with no plateau. At that pace the six-seed median at L = 17
would be near 0.44; my arithmetic, not a filed line. **The last step of the thick navy line overstates the
fall at W = 0**: at L = 13 it is the median of six seeds and at L = 14 of five, and the seed that dropped out
(314) had the highest value. On the same five seeds the W = 0 median goes 0.341 to 0.316 and the W = 10 median
0.662 to 0.622, so the gap is 0.32 at L = 13 and 0.31 at L = 14; the median of the per-seed gaps goes 0.19 to
0.18. I recomputed these from the table. So the arm's "grows to 0.312" compares five seeds with six; on equal
seeds the gap is flat from 13 to 14, and it has not closed at any size. What was not foreseen: in 314 at
W = 0 the correlation between neighbouring clicks falls from 0.0135 to 0.0020 while the click probability
stays at 0.29. This is one of the three seeds whose W = 0 chain stops (K16). A W = 0 seed can become
unusable for this statistic at a larger size, which is the weak point the Theorist named for the L = 17 run;
314 is not among its six seeds.

**Added by E079 (density matrix, 2026-12-18 19:09; `reports/E079_density_matrix.md`): the exact sizes against the L = 17
value on disk. The ratio of the lag-2 to the lag-1 click correlation at the first reset agrees with dynamite's
L = 17 value in seed 313 and heads towards it in seed 312; the correlations themselves are 20 to 50 % larger
at L = 14 than at L = 17.** R = C(2; 1)/C(1; 1), W = 10, T = 200 μs, 4.0 MHz. The L = 17 values are E070's
(traj_conv, 1000 trajectories per seed). The dispatcher's prediction was on file first (row E079p, commit
b893f80 18:57:15; runner 584f034; table a5ab334 19:08:08; the arm states it opened the prediction at
19:08:25; comparison 798392a). All three lines hold; the window of line (c) was wide (0.42 to 0.72).

| seed, W = 10 | L = 8 | 10 | 12 | 13 | 14 | line through 10 to 14, at 17 | L = 17, dynamite |
|---|---|---|---|---|---|---|---|
| 312 | 0.764 | 0.811 | 0.826 | 0.775 | 0.683 | 0.635 | 0.57 ± 0.03 |
| 313 | 0.914 | 0.867 | 0.920 | 0.999 | 0.957 | 1.067 | 0.95 ± 0.03 |

C(1; 1) at L = 14 against L = 17: 0.039 against 0.033 in 312, 0.203 against 0.138 in 313. Same cycle length,
drive, reset state and read-out in both codes; the arm lists the differences (pure random states against the
mixed state, sampled against exact outcomes, and the small systems being the first n spins of the same draw
in a rescaled box) and finds none that makes the comparison unsound.

![E079 lag-2 ratio against size, with the L = 17 values](figures/E079_lag2_ratio_vs_L.png)

*R against L for 312 (circles) and 313 (squares); crimson W = 10, navy W = 0; dashed: straight lines through
L = 10 to 14; grey stars: dynamite at L = 17.*

**Dispatcher's reading.** Supported, with limits. Crimson squares (313) sit between 0.87 and 1.00 at every
size and the star lies among them; the dashed line that rises above 1 is not a description of those points,
and the arm says so. Crimson circles (312) turn down from L = 12, by 0.05 and then 0.09 per spin, and the star
lies below the dashed line by 0.065, two of its errors: the fall steepens, and a straight line from the small
sizes ends too high. I refitted both lines from the table and get the same 0.635 and 1.067. This is the one
place where a small-size trend of the click statistic can be set against an L = 17 number, and it says two
things for the L = 17 run: the direction read off the exact sizes is right, and a straight-line extrapolation
errs on the high side. So my "about 0.44 at L = 17" for the W = 10 persistence under E078 is more likely too
high than too low. The navy circles (312 at W = 0) fall through zero at L = 13: at W = 0 this seed has almost
no correlation at the first reset by L = 14 (0.0035), although at cycle 10 it still has 0.031 (E077). Two
seeds; the L = 17 values are for the first reset, not for cycle 10. Not checked: the arm's guess that 313
changes at L = 13 (click probability 0.3 to 0.48) because a strongly coupled spin enters; asked of the
Theorist as E080.

**Added by E080 (Theorist, 2026-12-18 19:13; `reports/E080_theorist.md`, script `E080_theorist_sizes.py`): the small exact
systems are not the L = 17 seeds with spins removed, and for three of the six seeds proposed for the L = 17 run
the spin that dominates the NV at L = 17 is missing from every exact size.** No figure, arithmetic on the
couplings only, so this is logged as `baseline` and not as a keep. The n-spin system is the first n P1 of the
L = 17 draw with every coupling multiplied by 16/n; the Theorist checked this against the density-matrix
realization files to 3e-14 MHz. The hypothesis was the density-matrix arm's (E079); the Theorist wrote what
would count before computing (its section 0).

| seed | largest NV–P1 field at L = 17, MHz (which P1) | enters at | mean tilt click probability, before → after | exact sizes with the L = 17 surroundings |
|---|---|---|---|---|
| 313 | 8.1 (12th) | L = 13 | 0.235 → 0.480 | L = 13, 14 |
| 316 | 5.9 (15th) | L = 16 | 0.101 → 0.451 | none |
| 318 | 3.1 (16th) | L = 17 | 0.139 → 0.322 | none |
| 311 | 1.6 (1st) | from the start | smooth | all |
| 312 | 0.39 (9th) | L = 10 | smooth | all from L = 10 |
| 309 | 0.31 (8th) | L = 9 | smooth | all from L = 9 |

For 313 the tilt from the couplings alone gives the exact click probability of E079 to 0.01 from L = 13 on
(0.480 against 0.480, 0.477 against 0.483) and falls 0.04 to 0.07 short below.

**Dispatcher's reading.** I reran the script: the output is identical to the stored one, and the rows above
are in it. The arm's guess holds by both of the Theorist's marks. Three consequences. (1) The per-seed curves
under E071 and E076 to E079 are not one system growing: every coupling of a seed shrinks by n/(n+1) per added
spin, and a spin that dominates can enter late. The medians over seeds are still a fair size trend, because
the n-spin systems are draws at the same density; but with six to ten seeds, which seed changes kind at
which size matters. (2) 316 and 318 are in the "new four" of E076, the group with the larger gap; their
exact curves describe seeds without their dominant spin. (3) For 313, 316 and 318, the three seeds with the
largest click correlation at L = 17, the exact arm cannot stand in for L = 17; what is known about them at
L = 17 is the first reset (E070) and, for 313, lag 2. **What fails:** the Theorist's Q10 falls at this step
(0.173 to 0.093) while the exact C(1; 1) at W = 10 rises (0.166 to 0.217); logged as `discard` for Q10 across
a change of dominant spin. **Changed line:** the Theorist lowered its line for 313 at L = 17 from "P at least
0.75, wrong below 0.6" to "at least 0.65, wrong below 0.5", because lag 4 loses more than lag 2 squared
(E079: 0.957 at lag 2, 0.744 at lag 4 at L = 14). The change was made with the exact L = 13 and 14 values
(0.79, 0.74) in hand and before any L = 17 chain exists; both versions are on record.

**The Theorist's proposal after E076 (2026-12-18 18:18; `reports/E074_theorist.md`, section 5).** No line it filed for
the L = 17 chain is changed; the grounds are. Its extrapolation of the W = 10 persistence to L = 17 is now
0.33 to 0.52, where it wrote 0.45 to 0.57 from six seeds. Its line for the four weaker seeds (median at least
0.3, wrong below 0.2) therefore sits at the lower edge of what the exact sizes suggest and can fail. Its
sentence "the gap stays at 0.25" is replaced by the ten-seed numbers above. These corrections were written
with E076 in hand, so they are a reading and not a test.

**Does not fit, not explained.** Why the sign is positive in the seeds without a strongly coupled neighbour;
why the bath gives more after a + outcome; why 313 and 318 are largest; why 314 is the exception.

---

### K18 · At L = 17 the second cooling cycle takes 0.78 of the bath energy the first one took, the same at W = 0 and W = 10

**Owner.** Numerics (dynamite), E066, 2026-12-18, analysis of data on disk. Report
`reports/E066_dynamite.md`, full table `reports/E066_table.md`, numbers `reports/E066_numbers.json`.
Predictions on file first (commit 377a41c, 16:56:40): the dispatcher's (`results.tsv` row E066p) and the
Theorist's three branches (`reports/E064_theorist.md` section 2). Table ae6173b (17:07:01) before the
comparison 04adb4c.

**Claim.** r₂ = dE(2)/dE(1), the change of the full P1 energy over the second cycle divided by that over the
first, where cycle 2 starts from the state of cycle 1 after a reset of the NV to −X and uses the same drive.
It is 0.78 at W = 0 and at W = 10, a little above the 0.75 of independent saturated lines (E064) and far
below the 0.95 or more of a bath that refills. The dispatcher's prediction (W = 0 at 0.85 or more and 0.10
above W = 10) fails. Of the Theorist's branches the result is nearest to "both near 0.7: L = 17 looks like
L = 12" (K16).

**Numbers.** Sweep, seeds 309 to 318, 50 initial states, dE summed over eight cooling frequencies (1 to 8 MHz,
4.0 MHz not among them); all 30 cells usable.

| W | median over 10 seeds | pooled | July batch, 4.0 MHz, 150 seeds, P1–P1 only | traj_conv, 4.0 MHz, full bath |
|---|---|---|---|---|
| 0 | 0.781 ± 0.031 | 0.782 ± 0.024 | 0.805 ± 0.006 (the full bath at W = 0) | – |
| 5 | 0.809 ± 0.029 | 0.817 ± 0.020 | 0.850 ± 0.006 | – |
| 10 | 0.754 ± 0.019 | 0.780 ± 0.025 | 0.769 ± 0.009 | 0.758 (312), 0.612 (313) |

Paired over the ten seeds, r₂(W = 10) − r₂(W = 0) = −0.010 ± 0.016. Across seeds r₂ runs from 0.57 to 0.88 at
fixed W, with 313 and 316 lowest and 311 highest at every W. By cooling frequency: at W = 0 the pooled r₂
falls from 0.90 at 1 MHz to 0.68 at 8 MHz; at W = 10 it is flat, 0.80 to 0.76. The NV's lost polarisation
falls more slowly: ratio 0.90 to 0.93 at every W.

![E066 second cycle over first at L = 17](figures/E066_r2_L17.png)

*r₂ per seed, one panel per W. Red: 309, 310, 312, 315, 317. Light blue: 311, 314. Dark blue: 313, 316, 318.
Grey band: pooled over the sweep. Dashed: July batch at 4.0 MHz, P1–P1 terms. Diamonds: traj_conv at 4.0 MHz.*

**Dispatcher's reading.** Supported, and my prediction is wrong. The three panels look alike: the same two
seeds (313, 316) sit low and 311 high in each, and the band is at the same height. The spread across seeds
is about ten times any difference between W. Four limits.

1. The value depends on the estimator by 0.05 to 0.09. All sweep and July runs use the same 50 reset draws
   for every seed (mean draw 0.524, not 0.5), which lifts the mean bath energy at the reset by 5 to 9 % of
   dE(1). The arm corrects for it; measured from the end of cycle 1 instead, r₂ would be 0.73, 0.75, 0.69.
   The quoted errors do not contain this. It does not change the comparison between W.
2. The sweep value is pooled over eight cooling frequencies and none is 4.0 MHz. At 4.0 MHz the full bath
   is on disk only at W = 0 (July, 0.805) and for two seeds at W = 10 (0.758, 0.612).
3. After the fact, not a fixed statistic: at 1 and 2 MHz the two W do differ (median r₂ 0.925 against 0.783,
   and 0.876 against 0.762), and at 8 MHz the order is reversed. A slow drive may be where a clean bath
   refills. Not tested.
4. One ratio only. Cycles 3 and later on disk carry the bias of N6, except one clean third cycle for two
   seeds (asked for as E070).

**New caveat for every run that averages over the 50 initial states.** The reset draw is tied to the label
of the initial state, so all seeds and all runs share the same 50 draws. An average over seeds does not
average this away. It is separate from N6. A chain started from these states with the same labels would
carry it.

**What it means for the next cluster run.** By the Theorist's own rule (E064) the chain of ten cycles should
not be run for its energy record: at L = 17 that record would show about 0.3 of the first cycle at cycle
ten, at both W. Whether its click record can carry it is open (K17, E069, E070).

---

### K19 · At L = 17 the narrow cooling mark loses about half its size within 100 μs with the NV detached and then stays; the broad cooling asymmetry does not move

**Owner.** Numerics (dynamite), E088, 2026-12-24, cluster run asked for and approved by the human
(`plan.md`, steps H1 to H8). Report `reports/E088_dynamite.md`; notebook
`notebooks/analysis/master_data_analysis/04_hole_relaxation.ipynb`. The Theorist's prediction was on file
two days before any data (`reports/E089_theorist.md`, commit a6a8f2f, 2026-12-22 10:58). Results table
211e1da (12-24 17:52:55) before the comparison c0e1c13 (17:55:35).

**Claim.** One cooling cycle of 200 μs at 3.0, 4.0 or 5.0 MHz; then the NV–P1 interaction is off for
t_w = 100 or 200 μs with no reset; then the ±X probe (NV reset, interaction on) and the P1 spectrum. Seeds
309 to 318 × 50 states, W = 0, 5, 10; 408 configs, none failed; the bath energy is constant to 2e-12 during
the wait. The fit-free tail ratio κ₊/κ₋ against probe frequency is a narrow peak at the cooling frequency
(about ±0.04 MHz) on a broad background. The peak keeps the share below of its zero-wait height; the
background changes by 2 % at most.

| W (MHz) | narrow excess at t_w = 0 (3.0 / 4.0 / 5.0 MHz) | share kept at 100 μs | share kept at 200 μs | background at 0 → 200 μs (4.0 MHz) |
|---|---|---|---|---|
| 0 | 0.217 / 0.204 / 0.208 | 0.40 / 0.44 / 0.48 | 0.38 / 0.42 / 0.47 | 1.512 → 1.492 |
| 5 | 0.269 / 0.265 / 0.284 | 0.48 / 0.49 / 0.51 | 0.45 / 0.45 / 0.48 | 1.237 → 1.214 |
| 10 | 0.488 / 0.441 / 0.542 | 0.59 / 0.61 / 0.60 | 0.57 / 0.59 / 0.57 | 1.102 → 1.089 |

The paired change of κ₊/κ₋ on resonance at 100 μs is 4 to 14 errors in all nine cases (for example
W = 10 at 4.0 MHz: −0.183 ± 0.013). In the spectrum at W = 5 and 10 the dip at −ω_c and the peak at +ω_c
shrink within 100 μs as well (dip at W = 10, 4.0 MHz: 0.128 → 0.080 → 0.051), and with the Theorist's
statistic the narrow spectral mark keeps 0.39 to 0.51 at W = 10 and 0.19 to 0.40 at W = 5.

![E088 tail ratio against probe frequency for the three waits](figures/E088_tail_ratio_vs_probe.png)

*κ₊/κ₋ against probe frequency; rows W = 0, 5, 10, columns cooling at 3.0, 4.0, 5.0 MHz; navy zero wait,
crimson 100 μs, pink 200 μs. Output of cell 14 of the arm's notebook 04, copied by the dispatcher.*

**Dispatcher's reading.** Supported. In every panel the navy peak stands above the crimson and pink ones,
which lie on each other; away from the peak the three colours coincide. The peak is tallest and sharpest
in the bottom row (W = 10) and sits on a level of 1.1 there against 1.5 in the top row.

![E088 narrow part and background against the wait](figures/E088_narrow_and_background_vs_tw.png)

*Top: narrow excess of κ₊/κ₋ against t_w; bottom: the background at ω_c ± 0.25 MHz. Cell 20 of notebook 04.*

**Dispatcher's reading.** Supported. Top row: a drop from 0 to 100 μs and then a flat line, in all nine
curves. Bottom row: flat. I recomputed the shares in the table from the arm's numbers; they agree.

![E088 hole depth and peak height in the spectrum against the wait](figures/E088_band_depth_vs_tw.png)

*Band of ±0.1 MHz at −ω_c (top, depth) and +ω_c (bottom, height) of S(t_w)/S₀. Cell 12 of notebook 04.*

**Dispatcher's reading.** Supported at W = 5 and 10, with large error bars: both marks fall between 0 and
100 μs; the peak at +ω_c at W = 10 falls to zero within its error, the dip does not. At W = 0 the dip at
4.0 and 5.0 MHz hardly moves, and its error bar at 4.0 MHz is as large as the dip. It sits on the notch near
−4.2 MHz that every W = 0 curve with ω_c of 3 MHz or more has (E087), so it is not a cooling hole at the
cooling frequency.

![E088 spectral hole for the three waits](figures/E088_spectral_hole.png)

*S(t_w)/S₀ against ω, same layout and colours as the first figure. Cell 10 of notebook 04.*

**Dispatcher's reading.** Supported for the broad part at W = 5 and 10: the navy curve is tilted (below 1
at negative ω, above at positive ω) and the crimson and pink ones are flatter. A narrow mark at ±ω_c cannot
be picked out by eye in these panels; it exists only in the band statistic above. At W = 0 the notch near
−4.2 MHz is the same in all three colours.

**Against the prediction (E089, sixteen lines).** Held: the size of what survives in the spectrum (0.4
predicted, 0.39 to 0.51 found at W = 10), dip and peak falling alike, the mark staying in place, no
difference between W = 5 and W = 10 beyond 0.25 in the spectrum, the probe peak surviving with its position
and width, the off-resonance level not moving. **Wrong:** the broad tilt of the spectrum was predicted to
stay at 0.85 to 1.1 of its zero-wait size because the bath energy is conserved; it falls to 0.13 to 0.66.
"No change between 100 and 200 μs" fails by its own criterion in the probe (ln K falls by 0.008 to 0.014,
5 to 9 paired errors), though the change is 2 to 4 % of the mark. "No probe peak at W = 0" was wrong before
any wait: W = 0 has a narrow excess of 0.20 to 0.22 ± 0.04. Outside its range but not refuted: the probe
peak at W = 10 keeps 0.68 to 0.76 of its logarithm where 0.25 to 0.6 was predicted, 1.4 to 1.9 times what
the spectrum keeps.

**What is and is not shown.**
- Shown: the loss happens before 100 μs and nearly nothing follows up to 200 μs. With the interaction off,
  the bath populations in its own eigenbasis cannot change (E062), so what is left at 100 to 200 μs is close
  to what stays for good in this closed system of 17 spins. The run measures a share; the time of the loss
  is below 100 μs and not resolved. The exact sizes put it below 20 μs (K15).
- The share that stays in the spectrum, 0.4 to 0.5, is what K15 found for the population share at
  L = 11 to 14 (0.3 to 0.5). K15 also has the share falling with size. So this result does not say that a
  large bath would keep half the mark.
- **Not shown: that disorder protects the mark.** The share kept by the probe peak rises with W (0.42, 0.49,
  0.60), the same at the three cooling frequencies; but the three frequencies use the same ten seeds, and
  the report gives no error for the share or for its difference between W. Asked of the arm as E090. In the
  spectrum the Theorist's line "W = 10 minus W = 5 is zero within 0.25" held.
- The probe and the spectrum disagree on how much is kept (0.6 to 0.75 against 0.4 to 0.5 at W = 10). Not
  explained; the probe reattaches the NV, the spectrum does not.
- The fitted T₋/T₊ falls with the wait too (W = 10, 4.0 MHz: 8.2 → 3.8) but rests on flagged fits (E083).

**Does not fit, not explained.** Why the broad tilt of the spectrum relaxes while the broad background of
the probe ratio does not; why the probe keeps more than the spectrum; the small further fall from 100 to
200 μs.

**Cost and scope.** About 77 000 core-hours planned, 4 to 6 days planned, 2 days elapsed. L = 17, ten
seeds, one cooling cycle, two waits. The zero-wait partner at W = 10, 4.0 MHz is the July scan; the arm did
not compare those states with the December ones state by state.

**Added by E090 (dynamite, 2026-12-24 18:03; `reports/E090_dynamite.md`): the share kept is larger at W = 10 than at
W = 5 and W = 0 at 2 to 3 errors; W = 0 and W = 5 are not told apart.** Paired jackknife over the ten
realizations, the same realization deleted at both waits and at both W; pooled over the three cooling
frequencies with a seed deleted at all three at once. The dispatcher's prediction was on file first (row
E090p, commit 481b978; table 1196106 18:02:37; the arm states it opened the prediction at 18:02:40;
comparison 734c08d). It held: the difference W = 10 minus W = 0 is 3.0, 2.4 and 1.4 errors at 3.0, 4.0 and
5.0 MHz (predicted: at least 2 at two of the three), and the W = 10 share is the larger in 14 of 15 defined
seed and frequency cases (predicted: at least two thirds).

| share of the narrow probe excess kept | W = 0 | W = 5 | W = 10 | W 10 − W 0 | W 10 − W 5 | W 5 − W 0 |
|---|---|---|---|---|---|---|
| at 100 μs, pooled | 0.44 ± 0.09 | 0.49 ± 0.06 | 0.60 ± 0.05 | +0.16 ± 0.07 | +0.11 ± 0.04 | +0.06 ± 0.04 |
| at 200 μs, pooled | 0.42 ± 0.08 | 0.46 ± 0.05 | 0.58 ± 0.05 | +0.15 ± 0.07 | +0.12 ± 0.04 | +0.04 ± 0.03 |

Spectral share (the Theorist's statistic, five weakly coupled seeds): W = 10 minus W = 5 is +0.14 ± 0.05 at
100 μs and +0.11 ± 0.04 at 200 μs; W = 0 is not readable (only 9 of 15 zero-wait values above 2 errors).
With the background taken at ±0.5 MHz in place of ±0.25 the differences change by 0.007 at most.

![E090 share kept against W, and per seed](figures/E090_share_kept_vs_W.png)

*Left: share of the narrow excess kept at 100 μs against W for the three cooling frequencies, paired
errors. Right: per seed, the share at W = 10 against the share at W = 0; filled where the zero-wait excess
is above 2 errors at both W; the diagonal is equality.*

**Dispatcher's reading.** Supported as far as it goes. Left: the three lines rise together from W = 0 to
W = 10, and the error bars at W = 0 reach up to the W = 5 points; the three lines are the same ten seeds and
count as one measurement, which the pooled error shows (0.07, no smaller than a single frequency). Right:
all filled points but one lie above the diagonal, most of them by 0.2 to 0.4; the exception is seed 314 at
3.0 MHz. So the sign is the same seed by seed, and the size is 0.16 ± 0.07. That is 2.3 errors for W = 10
against W = 0 and 2.7 to 2.9 for W = 10 against W = 5: an indication, below three errors, from ten seeds.
It replaces "not shown" above by "indicated at 2 to 3 errors". It does not show that disorder protects the
mark at larger sizes: K15 has the share itself falling with size at both W.

**Added by E091 (Theorist, 2026-12-24 18:07; `reports/E091_theorist.md`): what the run means, by its own account. A
reading, not a result.** Derived, by the Theorist: the probe starts with a reset, so its curves are linear
in the bath state, as the spectrum is; what any number keeps after the detached wait is the share that the
bath populations carry. At L = 17 that share is 0.98 to 1.00 for the broad background of the probe ratio,
0.42 to 0.76 for the narrow probe peak, 0.19 to 0.51 for the narrow spectral mark and 0.13 to 0.66 for the
broad tilt of the spectrum. Why its line for the tilt failed: energy conservation fixes the total bath
energy only; the tilt measures the flip-flop energy of the bonds next to the NV, which is not conserved.
Its bet, post hoc: that energy is converted into onsite and Ising energy of the same spins, not carried
away (the zero-wait tilt is the same at the three W, 0.073, 0.070, 0.068 at 4.0 MHz, the waited tilt is
smallest at W = 10). Withdrawn by it: line S6 and the grounds of T3 and T4 of E089, and the sentence of
E062 that the slow part is below the error. On W: it wrote +0.18 (0.10 to 0.26) for the share at W = 10
minus W = 0, and E090 found +0.16 ± 0.07; its file is dated three minutes after the E090 report, so that
this was written blind rests on its word. It reads a real difference as "populations carry more of the mark
with disorder at this size" and says it is "not a lifetime, not a slower refill, not localization". Lines
filed for what is not yet measured are in row E091p of `results.tsv`.

**Dispatcher's reading.** I looked up the one number the Theorist named as a refuter of its account of why
the probe keeps more than the spectrum, with the nearest statistic on disk (the share of the narrow excess,
`reports/E090_numbers.json`, W = 10, 4.0 MHz, 100 μs): seeds 310 and 317 keep 0.68 and 0.66, and the five
weakly coupled seeds 0.64 to 0.80, where their spectral shares run from 0.25 to 0.64. So the probe share
is nearly the same from seed to seed and the spectral share is not, as it said; its own statistic (ln K)
is asked of the arm in E093. Per seed the share rises with W in each of the five (309: 0.64, 0.72, 0.80;
310: 0.44, 0.51, 0.68; 312: 0.29, 0.44, 0.64; 315: 0.40, 0.49, 0.66; 317: 0.32, 0.45, 0.66 at W = 0, 5, 10).

**Added by E093 (dynamite, 2026-12-24 18:26; `reports/E093_dynamite.md`): three checks on the run's data. The probe share
is the same from seed to seed at W = 10 and the spectral share is not; nearer control windows do not close
the gap between the two; the bath's energy terms hardly move during the wait.** The Theorist's lines were on
file first (row E091p, commit 2c3bc87 18:07; table ec32589 18:24:37; the arm states it opened them at
18:24:40; comparison 9a59ff8).

1. *Per seed, W = 10, five weakly coupled seeds, 100 μs.* Probe share ln K(t_w)/ln K(0): 0.67 to 0.88,
   standard deviation 0.06 at each cooling frequency (310 and 317 at 4.0 MHz: 0.73 and 0.70). Spectral share
   of the same seeds: 0.14 to 0.76, standard deviation 0.19 to 0.27. Correlation between the two +0.27 to
   +0.53. The Theorist's line (at least 0.6 in both 310 and 317) holds. The sameness is a W = 10 property:
   the probe share runs from 0.06 to 0.72 at W = 0 and from −0.24 to 0.79 at W = 5.
2. *Control windows nearer the mark.* At W = 10 and 100 μs the spectral share is 0.45 to 0.51 with controls
   at ±1 MHz, 0.38 to 0.42 at ±0.5 and 0.35 to 0.40 at ±0.3. It falls as the controls move in; it does not
   rise to the probe's 0.6 to 0.75. The Theorist's second candidate (the tilt leaking into the statistic)
   is refuted.
3. *Energies across the wait* (the wait recorded one step of 100 μs, so values at 0, 100, 200 μs only, and
   no bond-resolved energies). Change from 0 to 200 μs at 4.0 MHz, next to what the cycle removed:

| W | flip-flop: cycle, then wait | Ising: cycle, then wait | onsite: cycle, then wait |
|---|---|---|---|
| 0 | −0.222, +0.0066 ± 0.0031 | −0.806, −0.0066 ± 0.0031 | none |
| 5 | −0.156, +0.0141 ± 0.0066 | −0.380, −0.0170 ± 0.0082 | −0.431, +0.0029 ± 0.0055 |
| 10 | −0.068, +0.0023 ± 0.0041 | −0.136, +0.0023 ± 0.0049 | −0.440, −0.0046 ± 0.0030 |

   (MHz, mean over ten seeds.) At W = 0 and 5 the flip-flop term gets back 2 to 8 % of what the cycle took,
   within the first 100 μs, out of the Ising term. At W = 10 no term moves beyond its error.

![E093 three checks](figures/E093_checks.png)

*(a) Probe share against spectral share per seed, W = 10, 100 μs, three cooling frequencies; the diagonal
is equality. (b) Spectral share against the distance of the control windows, 4.0 MHz; grey band: the probe
share at W = 10. (c) Change of the three bath energy terms over the 200 μs wait, 4.0 MHz.*

**Dispatcher's reading.** Supported, each panel for one statement. (a) The points form a flat band at 0.7
to 0.9 across spectral shares from 0.15 to 0.75; all but two lie above the diagonal. Five seeds, three
frequencies that share them. (b) The crimson line stays below the grey band at every control distance and
slopes down to the left; at W = 0 and 5 the error bars at ±0.3 MHz are as long as the values. (c) Bars of
0.005 to 0.017 MHz where the cycle removed 0.07 to 0.8 MHz: over 200 μs with the NV detached the bath does
not move its energy back between its terms by more than a few percent. **What this does to the Theorist's
account:** its bet that the fall of the spectral tilt is flip-flop energy being paid back from the onsite
or Ising terms fails where the tilt falls most, at W = 10 (tilt down to 0.13 to 0.56 of its size, total
flip-flop energy unmoved); logged as `discard`. Whether the flip-flop energy moves away from the bonds next
to the NV at fixed total cannot be said from this run: no bond-resolved energies were recorded in the wait.
The gap between what the probe keeps and what the spectrum keeps stands and is not a matter of where the
control windows sit.

**Added by E092 (density matrix, 2026-12-24 18:33; `reports/E092_density_matrix.md`): the exact time course at L = 13.
With the NV detached the probe's narrow peak falls smoothly with a half-time of 5 to 7 μs at both W and is
at its final level by about 40 μs; the time does not depend on W, the level does.** One cycle of 200 μs at
4.0 MHz, ten seeds, W = 0 and 10, the bath evolved alone and sampled every 1 μs to 30 μs and at 40, 50, 75,
100, 200 μs and infinite time; at every wait the exact ±X probe at 3.75, 4.0, 4.25 MHz with E088's
definitions. The Theorist's lines were on file first (row E091p, commit 2c3bc87 18:07; table 41c96a4
18:31:34; the arm states it opened them at 18:31:49; comparison 46711fd).

| pooled over ten seeds | half-time of the fall | fall done at 3 / 10 / 30 μs | kept at 100 μs | kept at infinite time | L = 17, 100 μs (E090) |
|---|---|---|---|---|---|
| probe narrow excess, W = 0 | 5.6 μs | 0.29 / 0.71 / 0.95 | 0.50 | 0.51 | 0.44 ± 0.09 |
| probe narrow excess, W = 10 | 4.8 μs | 0.29 / 0.76 / 0.91 | 0.74 | 0.73 | 0.60 ± 0.05 |
| spectral mark X, W = 0 | below 1 μs | not smooth | 0.18 | 0.19 | not readable |
| spectral mark X, W = 10 | below 1 μs | not smooth | 0.30 | 0.28 | 0.39 to 0.51 (five seeds) |

Over the five weakly coupled seeds the probe's half-time is 6.7 μs at both W and it keeps 0.53 and 0.77.

![E092 the mark against the wait, exact, L = 13](figures/E092_mark_vs_wait.png)

*Left: spectral mark X(t_w)/X(0); right: narrow excess of the probe ratio over its zero-wait value. Navy
W = 0, crimson W = 10; thick with dots: ten seeds pooled; thick without: five weakly coupled seeds; thin:
single seeds; dashed: infinite time. Time axis logarithmic from 1 μs, zero drawn at the left edge.*

**Dispatcher's reading.** Supported. Right panel: both thick curves leave 1 together, bend at 3 to 10 μs
and are flat on their dashed lines from about 40 μs; the crimson one ends at 0.73 and the navy one at 0.51.
The shapes are the same and only the end level differs, which is what "the time does not depend on W, the
level does" says. Left panel: the pooled curves drop to 0 to 0.2 at the first sampled point and then jump
between 0 and 0.6 around their dashed lines; the thin single-seed lines swing far outside the frame. So the
spectral mark is gone within the first microsecond, unresolved by the 1 μs grid, and what follows is
beating, not decay. **This is the independent check of K19 by the second code:** the same protocol, exact,
at a smaller size gives the same order in W (0.51 against 0.73, where L = 17 has 0.44 against 0.60), the
same "nothing after 100 μs", and a probe that keeps more than the spectrum. It adds what the cluster run
could not: the loss takes 5 to 7 μs in the probe, and the same at W = 0 and W = 10. Two of the Theorist's
lines fail (logged `discard`): "half of the fall by 3 μs" (0.21 to 0.29 found) and "at 30 μs still 0.08 to
0.17 above the 100 μs value" (0.015 to 0.024 found: no slow tail at L = 13). Its line "the same time at
both W" holds. **Limits:** one size; L = 14 does not fit 30 minutes and W = 5 has no exported realization.
The level is lower at L = 17 than at L = 13 at both W (0.44 against 0.51, 0.60 against 0.74), in line with
K15's fall with size; how the level and its W difference move with size is asked in E094.

**Added by E094 (density matrix, 2026-12-24 18:39; `reports/E094_density_matrix.md`): the level the probe keeps falls
with size at both W, and W = 0 keeps 0.7 of what W = 10 keeps at every size from L = 9 to L = 17.** Exact,
the E092 run with waits 0, 100 μs and infinity, L = 9 to 13, ten seeds, errors by jackknife over the seeds
(paired for the difference). My prediction was on file first (row E094p, commit d12f570 18:33:23; table
7984195 18:36:48; the arm states it opened the prediction at 18:37:02; comparison f1d5487).

| L | share kept at infinite wait, W = 0 | W = 10 | W = 10 minus W = 0 (paired) | W = 0 over W = 10 |
|---|---|---|---|---|
| 9 | 0.740 ± 0.076 | 1.059 ± 0.140 | 0.319 ± 0.138 | 0.70 |
| 10 | 0.617 ± 0.058 | 0.924 ± 0.041 | 0.307 ± 0.085 | 0.67 |
| 11 | 0.612 ± 0.075 | 0.837 ± 0.030 | 0.225 ± 0.060 | 0.73 |
| 12 | 0.531 ± 0.046 | 0.797 ± 0.036 | 0.266 ± 0.043 | 0.67 |
| 13 | 0.508 ± 0.056 | 0.727 ± 0.032 | 0.218 ± 0.056 | 0.70 |
| 17 (E090, dynamite, 100 μs) | 0.44 ± 0.09 | 0.60 ± 0.05 | 0.16 ± 0.07 | 0.73 |

![E094 share kept against size](figures/E094_level_vs_L.png)

*Share of the probe's narrow excess kept at infinite wait against L. Navy W = 0, crimson W = 10; thick with
dots: ten seeds pooled, jackknife error bars; thin: the five weakly coupled seeds; open diamonds: the
L = 17 cluster run at 100 μs (E090).*

**Dispatcher's reading.** Supported, with one line of my prediction holding only by 0.007. Both thick
curves go down at every step but one (navy, 10 to 11, flat), the crimson curve stays above the navy one by
more than the error bars from L = 10 on, and the diamonds at L = 17 lie below the L = 13 points at both W.
The thin lines follow the thick ones, so the fall is not carried by the strongly coupled seeds.
What I computed from the table (not in the report):
- **The ratio of the two shares does not move:** 0.70, 0.67, 0.73, 0.67, 0.70 at L = 9 to 13 and 0.73 at
  L = 17. So the difference shrinks (0.32 to 0.22 to 0.16) only because both shares shrink; disorder
  multiplies the kept level by a fixed factor of about 1.4. My line (c), "the difference does not shrink
  with size", holds by its letter (L = 13 is the smallest difference by 0.007, allowed 0.05) and is wrong
  in spirit; the statement that survives is the constant ratio.
- **The fall slows.** A straight line in L through L = 9 to 13 gives 0.28 ± 0.12 and 0.47 ± 0.08 at L = 17;
  found 0.44 ± 0.09 and 0.60 ± 0.05, above the line at both W. A straight line in 1/L gives 0.38 ± 0.08
  and 0.58 ± 0.06, in agreement. Its value at infinite size is 0.01 ± 0.21 (W = 0) and 0.08 ± 0.17
  (W = 10): **these sizes cannot tell a level that goes to zero from one that stops at 0.2.** (The fit
  errors treat the sizes as independent, and they share seeds.)
- 100 μs equals infinite wait from L = 10 on (within 0.03), so the L = 17 value at 100 μs can be set beside
  the infinite-wait values.

**Limits.** The L = 17 points come from the other code with 50 random initial states and a wait of 100 μs,
not infinity. Nine of 100 per-seed shares are undefined (zero-wait excess below 0.02); leaving those seeds
out moves the pooled share by at most 0.03 from L = 10. The share at W = 10, L = 9 is above 1 within its
error. The spectral mark's share is noisy and shows no trend with size. Whether the kept level is what
energy conservation alone would leave, or memory beyond it, is asked in E095.

**The Theorist's proposal after E094 (E096, 2026-12-24 18:44; `reports/E096_theorist.md`; a guess with tests, not a
finding).** Written without any E095 output (file stamp 18:44:18, no E095 file on disk then).
- *What holds the kept level:* the cycle moves population on local two-level transitions at the cooling
  frequency; the probe keeps the part of those populations that the bath alone conserves: single-spin σz
  populations at W = 10; at W = 0 either σz populations in the frozen fields of neighbours or the internal
  states of tight pairs.
- *The time:* 5 to 7 μs is the inverse of the probe peak's own width (0.03 to 0.04 MHz, set by the NV–P1
  coupling), so it belongs to the read-out and not to the bath; that is why it does not depend on W.
- *Size:* not the 16/n rescaling of the couplings (K19 and K15 go the other way), so the number of spins.
  A fit, not derived: share = c_W (n/12)^(−γ), γ = 0.90 ± 0.32 and 0.82 ± 0.19; at L = 19 and 21 it gives
  0.35, 0.31 (W = 0) and 0.52, 0.48 (W = 10). Infinite size: zero at W = 0 if the bath thermalizes; zero
  at W = 10 "two to one", a floor up to 0.3 not excluded. **From L = 17 to 21 the share would move by about
  one error bar, so a larger cluster size will not decide it.**
- *The constant ratio 0.7:* the Theorist states that its mechanism does not give it (it predicts a ratio
  falling with size) and reads the constancy as the size loss sitting on the NV side, the same at both W.
- *Lines that can fail, on file before data (row E096p):* **Test A**, zero the off-diagonal elements of the
  bath state in the σz configuration basis in place of the wait, share Z of the narrow excess: at W = 10
  between K and K + 0.15 at each size (refuted below 2K/3); at W = 0 below K, guess 0.1 to 0.35 at L = 13
  (refuted if Z ≥ K at L = 11 to 13). **Test B**, half-time of the probe's fall 3.5 μs at L = 9 and 4.3 μs
  at L = 11 (refuted if L = 9 is within 15 % of L = 13 or longer). **For E095:** the thermal state carries
  at most 0.05 of the narrow excess at both W and every size.
- *Withdrawn by the Theorist:* E091's slow 1/t tail, "half by 3 μs", the conversion bet, the second
  candidate for the uniform probe share; E089's "same share at W = 5 and 10" for the probe.

**Added by E095 (density matrix, 2026-12-24 18:57; `reports/E095_density_matrix.md`): a thermal bath with the same
energy and the same S_z weights carries none of the probe's narrow peak. All of the kept level is memory
beyond the conserved quantities, at W = 0 as much as at W = 10.** Exact, L = 9 to 13, ten seeds. The bath
state after the cycle is replaced by (i) exp(−βH_B)/Z at the same energy, (ii) the same sector by sector in
the P1's total S_z with the sector weights kept, and probed as before. Two predictions were on file first:
mine (row E095p, commit e94f845 18:39:36) and the Theorist's (row E096p, commit 274f33b 18:45:11); table
acca808 18:55:33; the arm opened mine at 18:55:51 and did not read the Theorist's.

| L | share of the narrow excess, infinite wait, W = 0 / W = 10 | thermal (ii), W = 0 | thermal (ii), W = 10 | background B: zero wait / infinite wait / thermal (ii), W = 0 | same, W = 10 |
|---|---|---|---|---|---|
| 9 | 0.740 / 1.059 | 0.002 ± 0.018 | 0.002 ± 0.002 | 0.367 / 0.366 / 0.268 | 0.061 / 0.083 / 0.019 |
| 10 | 0.617 / 0.924 | −0.025 ± 0.021 | −0.001 ± 0.001 | 0.458 / 0.448 / 0.241 | 0.146 / 0.140 / 0.014 |
| 11 | 0.612 / 0.837 | 0.006 ± 0.009 | −0.001 ± 0.000 | 0.375 / 0.396 / 0.261 | 0.131 / 0.145 / 0.019 |
| 12 | 0.531 / 0.797 | −0.011 ± 0.011 | −0.002 ± 0.001 | 0.435 / 0.431 / 0.248 | 0.083 / 0.095 / 0.019 |
| 13 | 0.508 / 0.727 | −0.009 ± 0.008 | −0.002 ± 0.001 | 0.497 / 0.490 / 0.321 | 0.126 / 0.127 / 0.022 |

B = [K(3.75) + K(4.25)]/2 − 1, the probe ratio away from the cooling frequency. Thermal (i) agrees with
(ii) within 0.01. β after one cycle: 0.01 to 0.03 per MHz at W = 0, 0.002 per MHz at W = 10.

![E095 thermal reference](figures/E095_thermal_reference.png)

*Left: share of the zero-wait narrow excess against L for the infinite-wait state (filled) and the thermal
state (ii) (open). Right: background B for zero wait (dotted), infinite wait (filled) and thermal (ii)
(open). Navy W = 0, crimson W = 10; ten seeds pooled, jackknife error bars.*

**Dispatcher's reading.** Supported for the narrow peak; the background needs care.
- Left panel: the open points sit on the zero line at every size and both W, with error bars smaller than
  the markers, while the filled curves are at 0.5 to 1.06. The gap is more than nine errors at every size.
  So the kept level is not "the bath is a little colder": a bath that only has the right energy and S_z
  shows no peak at the cooling frequency at all. This is the same at W = 0, where one might have expected
  thermal behaviour. **Both predictions hold on this line** (mine: at most 0.15; the Theorist's: at most
  0.05; found at most 0.028 ± 0.020).
- Right panel: dotted and filled lines lie on each other (within 0.022): **the wait does not touch the
  background**, as at L = 17 (K19). The open points lie below: the thermal state carries 0.73, 0.54, 0.66,
  0.58, 0.66 of the background at W = 0 (L = 9 to 13) and 0.23, 0.10, 0.13, 0.20, 0.17 at W = 10. **Both
  predictions fail here, on opposite sides:** I said within 25 % of the infinite-wait value at W = 0
  (found 34 to 42 % below; logged `discard`), the Theorist said 0.1 to 0.3 of it (found 0.54 to 0.73). The
  jackknife error of the thermal background at W = 0 is 0.09 to 0.16 on 0.24 to 0.32, because β varies a
  hundredfold between seeds, so "about two thirds is thermal at W = 0" is good to one digit only; "almost
  none is thermal at W = 10" (0.02 against 0.13, error 0.006) is firm.
- So after one cycle the probe sees three parts: a narrow peak that is not thermal and loses a quarter to
  a half in 5 to 7 μs; a broad part that is not thermal either and does not relax at all in a closed bath
  of this size (a third of the background at W = 0, more than four fifths at W = 10); and a thermal part,
  sizeable only at W = 0. By the Frobenius norm 82 to 95 % (W = 0) and 98.5 to 98.9 % (W = 10) of what the
  cycle leaves after dephasing is not thermal.

**Limits.** L ≤ 13, one cycle, one cooling frequency. The five sizes share their seeds, so the agreement
across sizes is not five independent confirmations. At W = 0 the global spin flip is one more conserved
quantity (a parity in the S_z = 0 sector at L = 11, 13) that reference (ii) does not resolve. What holds the
non-thermal part (σz populations or not) is E097.

**Added by E097 (density matrix, 2026-12-24 19:15; `reports/E097_density_matrix.md`): the σz populations of the P1 do
not hold the kept level. They carry a tenth of it at W = 0 and a third to two fifths at W = 10; the rest
sits in coherences between spin configurations that the bath's own eigenstates conserve.** Exact, L = 9 to
13, ten seeds. Test A of the Theorist: in place of the wait, every element of the bath state that is
off-diagonal in the σz configuration basis is set to zero (share Z), and that state is then also left for an
infinite wait (share Z∞). K is the infinite-wait share of the full state (E094). The Theorist's lines were on
file first (row E096p, commit 274f33b 18:45:11; table facedec 19:13:06; opened 19:13:20; comparison bd589d1).

| L | K, W = 0 | Z∞, W = 0 | K − Z∞, W = 0 | K, W = 10 | Z∞, W = 10 | K − Z∞, W = 10 |
|---|---|---|---|---|---|---|
| 9 | 0.740 ± 0.076 | 0.104 ± 0.021 | 0.636 ± 0.072 | 1.059 ± 0.140 | 0.413 ± 0.085 | 0.646 ± 0.127 |
| 10 | 0.617 ± 0.058 | 0.076 ± 0.016 | 0.541 ± 0.046 | 0.924 ± 0.041 | 0.402 ± 0.042 | 0.522 ± 0.034 |
| 11 | 0.612 ± 0.075 | 0.073 ± 0.011 | 0.538 ± 0.067 | 0.837 ± 0.030 | 0.303 ± 0.027 | 0.534 ± 0.046 |
| 12 | 0.531 ± 0.046 | 0.066 ± 0.016 | 0.466 ± 0.034 | 0.797 ± 0.036 | 0.306 ± 0.032 | 0.491 ± 0.032 |
| 13 | 0.508 ± 0.056 | 0.043 ± 0.014 | 0.466 ± 0.044 | 0.727 ± 0.032 | 0.235 ± 0.031 | 0.491 ± 0.039 |

Z before the wait is 0.19 to 0.07 (W = 0) and 0.54 to 0.29 (W = 10), above Z∞ at every point.

![E097 tests A and B](figures/E097_tests.png)

*Left: K (filled), Z (open) and Z∞ (crosses) against L. Right: the probe's narrow excess over its zero-wait
value against the wait at L = 9 (dotted), 11 (dashed), 13 (solid), dots at the half-times. Navy W = 0,
crimson W = 10; ten seeds pooled, jackknife error bars.*

**Dispatcher's reading.** Test A supported and decisive; test B only suggestive.
- Left panel: at each W the crosses and open points lie far below the filled curve of the same colour, by
  0.43 to 0.65, which is 5 to 15 paired errors. At W = 0 the crosses are close to the zero line. **The
  Theorist's line for W = 10, "single-spin σz populations hold the mark, Z at least 2K/3", is refuted at
  every size** (Z/K = 0.40 to 0.51; logged `discard`). Its W = 0 line (Z below K) holds, with Z even
  below its guessed range at L = 13 (0.068 against 0.1 to 0.35).
- **What I computed from the table (not in the report): the part not held by σz populations, K − Z∞, is
  the same at W = 0 and W = 10 at every size:** 0.64, 0.54, 0.54, 0.47, 0.47 against 0.65, 0.52, 0.53,
  0.49, 0.49 (differences at most 0.03, each number ± 0.03 to 0.13). The whole difference between the two
  W sits in the σz part: K(W = 10) − K(W = 0) = 0.32, 0.31, 0.23, 0.27, 0.22 and Z∞(W = 10) − Z∞(W = 0) =
  0.31, 0.33, 0.23, 0.24, 0.19. So the table reads as **kept level = a part held in coherences between
  configurations, which does not know the disorder, plus a part held in σz populations, which is small
  without disorder and 0.24 to 0.41 with it.** This competes with the E094 reading "W = 0 keeps 0.7 of
  W = 10 at every size"; over L = 9 to 13 the numbers allow both. It assumes the narrow excess adds over
  the two parts of the state, which is not exact (it is a ratio of rates). Both points are put to the test
  in E098, with my prediction on file.
- Right panel (test B): only the two solid curves (L = 13) are smooth. The dashed and dotted ones jump by
  0.1 to 0.3 from point to point, and the dotted crimson one (L = 9, W = 10) never falls. The half-times at
  W = 0 are 2.9 ± 1.3, 3.5 ± 0.9, 5.6 ± 0.7 μs at L = 9, 11, 13: longer at the larger size by 1.8 errors
  between the ends. The Theorist's 3.5 and 4.3 μs are met within one error, but so would a constant 4 μs
  be within two. **Logged `baseline`: in line with a time that grows with size, not shown.**

**Limits.** L ≤ 13; the sizes share their seeds. Setting elements to zero is a cut in one chosen basis; it
says the kept level needs the coherences between configurations, not yet which ones (pairs of spins
exchanging a flip, or many-spin ones): E098.

**The Theorist's revised proposal after E097 (E099, 2026-12-24 19:20; `reports/E099_theorist.md`; a guess with tests,
not a finding).** On file before any E098 output: file stamp 19:19:47, commit 85ac403 19:20:10, no E098 file
on disk at either time. (The clock times the Theorist states in the note, "19:19 to 19:24", run past the
file's own stamp and are not from `date`; the stamps above are what counts.)
- *Read from the code and checked by me:* the NV couples to the P1 by Ising terms only
  (`dynamite_simulation.py`, `Jzz[0, i] σz₀σzᵢ/4`); the P1 couple by Ising plus exchange, and in
  `MakeInteractionMatrices` Jpm = −Jzz/4 for every pair. So the NV can change the bath only on transitions
  that the P1–P1 exchange opens.
- *Derived by the Theorist for one pair in a frozen neighbourhood:* a pair with detuning Δ and exchange Jpm
  has two states split by √(Δ² + 4Jpm²); the NV's matrix element on it is (bᵢ − bⱼ) sin φ, and at resonance
  sin φ = 2|Jpm|/ω_c whatever supplied the detuning; a pair with 2|Jpm| above ω_c cannot be burned.
- *Proposal (guess):* the kept level is mostly the population difference between the two exchange
  eigenstates of a few pairs whose 2|Jpm| is a good fraction of ω_c but below it; this is a coherence
  between two configurations differing by one up-down exchange, conserved because it is a population of
  the bath's own pair states. The same pairs with the same weight at both W. Disorder adds many weakly
  coupled pairs brought to resonance by onsite detuning, whose marks are nearly pure σz: that is Z∞.
- *Stated as not explained:* why the pair part is the same share at both W (to 0.03); why the loss takes
  5 μs.
- *Lines that can fail (row E099p):* **E098 (c)** populations plus one-pair exchange coherences keep at
  least 0.8 K at both W, L = 11 to 13 (refuted below 0.65 K at two of three sizes). **E098 (d)** the three
  pairs with the largest |Jpm| give at most half of the pair part (one 0.2, two 0.35), because their
  2|Jpm| is 8 to 24 MHz, above ω_c (refuted at 0.7 or more). **L = 17, states on disk:** bonds with
  3 < 2|Jpm| < 5 MHz carry at least twice the (bᵢ − bⱼ)²-weighted exchange correlation after cooling at
  5.0 MHz as at 3.0; bonds with 2|Jpm| above 5 MHz carry less than a quarter of the total at 4.0 (E100).
- *Additive form against constant ratio:* expects the additive form; fits give the σz part falling faster
  with size (n^−1.4) than the pair part (n^−0.76); at L = 17: 0.40 and 0.54 (found 0.44, 0.60). Size
  cannot separate the two forms.
- *Withdrawn:* E096's "σz holds the mark at W = 10"; its background line for E095; with it "this is not a
  colder bath" (E060, E091) is too strong at W = 0 for the background, where over half is thermal.

**Added by E098 (density matrix, 2026-12-24 19:42; `reports/E098_density_matrix.md`): single pairs do not hold the kept
level at W = 0. Populations plus one-pair exchange coherences keep 0.73 to 0.87 of it at W = 10 but only
0.35 to 0.55 at W = 0, less at each larger size; three tight pairs add almost nothing. Removing all
coherences between configurations lowers the kept share by the same amount at both W.** Exact, L = 9 to 13,
ten seeds. Two predictions on file first: mine (row E098p, commit 33beeb6 19:15:33) and the Theorist's (row
E099p, commit 85ac403 19:20:10); table fb8027f 19:39:30; mine opened 19:39:46, the Theorist's not opened by
the arm (I compare it below).

| L | K, W = 0 | Z∞ (σz only) | Z2∞ (σz + one-pair) | Z2∞/K | K, W = 10 | Z∞ | Z2∞ | Z2∞/K | (K − Z∞), W = 10 minus W = 0, paired |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 0.740 | 0.104 | 0.360 ± 0.049 | 0.49 | 1.059 | 0.413 | 0.921 ± 0.128 | 0.87 | +0.010 ± 0.133 |
| 10 | 0.617 | 0.076 | 0.337 ± 0.042 | 0.55 | 0.924 | 0.402 | 0.789 ± 0.059 | 0.85 | −0.019 ± 0.063 |
| 11 | 0.612 | 0.073 | 0.258 ± 0.035 | 0.42 | 0.837 | 0.303 | 0.688 ± 0.026 | 0.82 | −0.004 ± 0.037 |
| 12 | 0.531 | 0.066 | 0.241 ± 0.034 | 0.45 | 0.797 | 0.306 | 0.644 ± 0.039 | 0.81 | +0.025 ± 0.030 |
| 13 | 0.508 | 0.043 | 0.180 ± 0.035 | 0.35 | 0.727 | 0.235 | 0.530 ± 0.035 | 0.73 | +0.026 ± 0.043 |

Only the three pairs of largest |Jpm| kept, L = 13: 0.085 (W = 0) and 0.336 (W = 10), against Z∞ of 0.043
and 0.235. The off-diagonal part probed on its own (identity/2ⁿ + O∞): 0.34 to 0.44, which is 0.12 to
0.29 below K − Z∞ at 4 to 12 paired errors.

![E098 which coherences](figures/E098_coherences.png)

*Left: K (filled), Z∞ (crosses), Z2∞ (open squares) against L. Right: K − Z∞ (filled) and the off-diagonal
part probed on its own (open diamonds). Navy W = 0, crimson W = 10; ten seeds pooled, jackknife error bars.*

**Dispatcher's reading.** Supported; two of my three lines and the Theorist's main line fail.
- Left panel: the crimson squares run 0.14 to 0.20 under the crimson filled curve. The navy squares lie far under the navy filled curve, less than half way up from
  the crosses, and the gap does not close with size (K − Z2∞ = 0.29 to 0.38, 6 to 14 paired errors). **At
  W = 0 more than half of the kept level sits in coherences between configurations that differ on four or
  more spins**, and that share grows with size (Z2∞/K 0.49, 0.55, 0.42, 0.45, 0.35). **My line (c), "at
  least 0.75 K at both W", fails** (all of W = 0; W = 10 at L = 13 by 0.02). **The Theorist's line (c),
  "at least 0.8 K, refuted below 0.65 K at two of three sizes", is refuted at W = 0** at all three sizes.
  Logged `discard`.
- Few tight pairs: in the Theorist's statistic the three pairs of largest |Jpm| give 0.09 (W = 0) and
  0.21 (W = 10) of K − Z∞ at L = 13 (0.1 and 0.27 at L = 11). Its line (d), "at most half",
  holds, but for a reason it did not give: all pairs together give only 0.29 (W = 0) and 0.6
  (W = 10) of it at L = 13.
- Right panel: the two filled curves lie on each other at every size (paired difference within one error,
  at most 0.026): **my line (a) holds**. The diamonds lie below them by 0.12 to 0.29: **my line (b),
  additivity, fails at every point.** So "kept level = a W-blind part + a σz part" is not a decomposition
  of the probe signal; the narrow excess is a ratio of rates and the two parts of the state interact in
  it. What stands is the operational statement: cutting the coherences between configurations lowers the
  kept share by the same amount with and without disorder, and the disorder's extra kept share is all in
  the σz populations. The diamonds themselves agree between the two W from L = 12 (0.34, 0.35; 0.34, 0.37).

**Where this leaves the mechanism.** Not thermal (E095), not σz populations (E097), not single pairs at
W = 0 and not a few tight pairs at either W (E098). At W = 10, σz populations plus one-pair coherences
carry three quarters or more. At W = 0 the holder is many-spin and gets more so with size. **Limits:**
L ≤ 13; shares of cut states do not add; the sizes share their seeds.

**Added by E100 (dynamite, 2026-12-24 19:42; `reports/E100_dynamite.md`; notebook
`notebooks/analysis/master_data_analysis/05_bond_exchange_after_cycle.ipynb`): at L = 17 one cooling cycle
marks the same P1 bonds whether it runs at 3.0, 4.0 or 5.0 MHz; there is no switch-on where a bond's
exchange splitting crosses the cooling frequency.** Exchange correlation c_ij = ⟨σxσx + σyσy⟩/2 of all 120
P1 bonds on saved states after one cycle, ten seeds × 20 states, W = 0, 5, 10; weight (bᵢ − bⱼ)² from the
Theorist's matrix element. The Theorist's lines were on file first (commit 85ac403 19:20:10; table e667a7e
19:35:27; opened 19:39:01; comparison ce54b5f). Noise floor per bond and seed 5.5 × 10⁻⁴; marked bonds
reach 0.01 to 0.15.

| group by 2\|J±\| | weighted sum at 5.0 MHz over 3.0 MHz, W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| below 2.5 MHz | 1.33 ± 0.12 | 1.46 ± 0.23 | 1.35 ± 0.02 |
| 3 to 5 MHz (predicted: at least 2) | 1.19 ± 0.31 | 1.41 ± 0.47 | 1.26 ± 0.17 |
| above 5 MHz | 3.1 ± 2.1 | 2.39 ± 0.66 | 2.82 ± 0.89 |

![E100 bond exchange correlation against exchange splitting](figures/E100_bond_exchange.png)

*Every P1 bond of every seed: weighted exchange correlation (bᵢ − bⱼ)²|c_ij| against the bond's exchange
splitting 2|J±|. Large navy: cooled at 3.0 MHz; crimson: 4.0; small blue: 5.0. Dashed lines at 3, 4,
5 MHz; grey band: the same quantity on the initial states (10th to 90th percentile).*

**Dispatcher's reading.** Supported for what it denies; it does not say what holds the kept level.
- In both panels the three colours sit inside one another, bond by bond: a bond high for one cooling
  frequency is high for the others. Nothing changes at the dashed lines: bonds to their right are not
  lower for the navy points (3.0 MHz) than for the blue ones. The largest values sit at splittings of 0.3
  to 1 MHz, far below the cooling frequency. Most of the cloud is inside the grey band, so only the upper
  few tens of bonds carry information.
- Numbers: the 3 to 5 MHz group rises by 1.2 to 1.4 from 3.0 to 5.0 MHz, no more than the weak bonds; a
  factor 2 is excluded at 2.6 errors (W = 0) and 4.4 (W = 10). Two bonds at 3.8 and 4.0 MHz hold 60 to
  70 % of their 5.0 MHz value already at 3.0 MHz, where the Theorist's rule says they cannot be burned.
  **The Theorist's two lines are refuted** (logged `discard`); its line "bonds above 5 MHz carry less than
  a quarter at 4.0 MHz" holds (0.07 to 0.25 %), because close pairs have a small weight, not a small c.
- Added by the arm after it opened the prediction, so not blind: the same bond is the largest at 3.0 and
  5.0 MHz in 7 to 9 of 10 seeds, rank correlation 0.85 to 0.92. One bond behaves as the pair rule says:
  seed 315, 5.07 MHz, c = 0.014, 0.049, 0.151 at 3, 4, 5 MHz.
- **Limits:** the weighted sums are carried by two seeds with a P1 next to the NV (313, 316: 74 to 85 % of
  the weak-bond sum); 20 of 50 states per seed; the state is taken at the end of the cycle with the NV
  still attached, and c_ij is not the quantity the probe reads. It refutes "a cycle writes pair states
  selected by resonance with the cooling frequency", which E098 refutes from the other side at L ≤ 13.

**The Theorist after E098 and E100 (E102, 2026-12-24 19:48; `reports/E102_theorist.md`; guesses and lines, not a
finding).** Committed acdce99 19:48:14, file stamp 19:47:49. No E101 output existed then, so its E101 lines
are blind by the stamps. **E103's numbers file was on disk from 19:45:06 and its figure from 19:46:45,
before the note; the Theorist states it did not open them, so its E103 lines are blind on its word only**
(they also repeat mine).
- *Withdrawn by the Theorist:* the pair mechanism of E099 at W = 0; "a pair above the cooling frequency
  cannot be burned"; the (bᵢ − bⱼ)² weighting of its L = 17 check, which handed the sum to seeds 313 and 316;
  the split of the kept level into two parts with their own size laws.
- *The assumption it names as broken:* it took the NV's energy quantum to be ω_c. The NV's splitting is
  √(ω_c² + 4b²) in the field b of the P1 configuration and moves by megahertz when a near P1 flips (2b =
  16 and 12 MHz in 313 and 316), so low-splitting bonds next to the NV are on resonance with no NV flip.
- *Heisenberg time of the bath (its script, exact S_z = 0 sector at 12 P1; "illustration grade"):* L = 13:
  300 μs (100 to 640) at W = 0, 157 μs (104 to 203) at W = 10; L = 17, estimated: 2 800 μs and 2 000 μs.
  At L = 17 the 200 μs probe has 10 to 14 levels of a sector inside its resolution; at L = 13, 0.3 to 2.
- *Its reading (guess, "three to one"):* the kept level is local in origin, not the probe resolving single
  levels: the fall ends at 0.06 to 0.4 of the Heisenberg time at L = 13, and the level falls smoothly from
  L = 9 to 17 with no step where the probe stops resolving levels. Fixed small clusters do not fit E098, so
  it proposes a local population tied to the configuration of all n spins through the NV's splitting.
  It notes this is its third mechanism for this number and has no test on file.
- **Its caution for L = 17 (derived):** a wait of 100 to 200 μs is 10 to 25 times shorter than the
  Heisenberg time there, so coherence among 10 to 30 neighbouring levels is still intact. **The L = 17
  shares 0.44 and 0.60 are then upper bounds on the infinite-wait level**, unlike at L = 13 where 100 μs is
  already infinite time; its guess for infinite wait is 0.35 to 0.40 and 0.50 to 0.56.
- *Lines on file (row E102p):* E101: K flat within 0.10 for windows ending at 50 to 400 μs; K falls by
  0.08 to 0.25 (W = 0) and 0.05 to 0.20 (W = 10) from a 100 to a 400 μs cycle; the 90 % wait is 12 to 30 μs
  and grows by less than 2 from L = 11 to 13. E104 (nearest-n series): K falls by 0.02 to 0.06 from n = 10
  to 12, "even odds".
- *Its answer on a large bath:* nothing short of a cluster run can tell, and a larger size would not
  either. The exact run that says most: K for the n P1 nearest the NV with the L = 17 couplings unscaled
  (E104). The cluster run it names, for the human only: longer waits at L = 17 (see the queue).

**Added by E103 (dynamite, 2026-12-24 19:51; `reports/E103_dynamite.md`; notebook 04 section 11): at L = 17 the share
kept does not depend on the tail window of the probe's rates beyond 0.03 to 0.07, and its order and
differences in W do not depend on it at all.** Hole-relaxation data on disk, cooling and probe as in E090,
κ taken over 4 to 50, 100, 150, 200 μs and over 20 to 200 μs. My prediction was on file first (row E103p,
commit f7f7e72 19:43:13; table 0d1e7d7 19:49:54; opened 19:49:57; comparison 6bf32b8). The 4 to 200 μs row
reproduces E090 to every digit.

| window (μs), wait 100 μs, 4.0 MHz | W = 0 | W = 5 | W = 10 | W = 10 minus W = 0 | W = 10 minus W = 5 |
|---|---|---|---|---|---|
| 4 to 50 | 0.413 ± 0.119 | 0.426 ± 0.071 | 0.539 ± 0.078 | +0.126 ± 0.099 | +0.113 ± 0.040 |
| 4 to 100 | 0.394 ± 0.113 | 0.443 ± 0.060 | 0.541 ± 0.071 | +0.147 ± 0.097 | +0.098 ± 0.046 |
| 4 to 150 | 0.428 ± 0.092 | 0.454 ± 0.063 | 0.551 ± 0.067 | +0.123 ± 0.082 | +0.097 ± 0.049 |
| 4 to 200 | 0.441 ± 0.081 | 0.492 ± 0.057 | 0.607 ± 0.052 | +0.166 ± 0.068 | +0.115 ± 0.039 |
| 20 to 200 | 0.450 ± 0.070 | 0.497 ± 0.056 | 0.619 ± 0.044 | +0.169 ± 0.056 | +0.123 ± 0.036 |

![E103 share kept against the tail window](figures/E103_share_vs_window.png)

*Share of the narrow excess kept against the end of the tail window, for cooling at 3.0, 4.0, 5.0 MHz.
Navy W = 0, green W = 5, crimson W = 10; filled: wait of 100 μs; open: 200 μs; squares: window 20 to
200 μs. Jackknife error bars over the ten seeds.*

**Dispatcher's reading.** Supported; K19's shares are not an artefact of the window.
- In the middle and right panels every curve is flat from 50 to 150 μs and steps up a little at 200 μs;
  the crimson curve stays above the green and navy ones at every window; open points sit just under filled
  ones. In the left panel (3.0 MHz) the navy curve climbs steadily from 0.26 to 0.40, the one case with a
  trend, and the one with the largest error bars.
- Numbers at 4.0 MHz: paired change from the 50 μs to the 200 μs window +0.03 ± 0.05, +0.07 ± 0.03,
  +0.07 ± 0.03 (W = 0, 5, 10). **My three lines hold** (window to 100 μs within 0.05 to 0.07 of window to
  200 μs; order kept in the central values, W = 5 above W = 0 not resolved; W = 10 minus W = 0 = 0.12 to
  0.17). The zero-wait excess itself grows by 1.65 to 2.2 from the short to the long window and the waited
  excess grows with it, which is why the share holds still.
- **A correction to E093 that this run brings:** "the probe share is uniform across seeds at W = 10" is
  true of the five weakly coupled seeds only (0.62 to 0.80, moved by at most 0.02 by the window). The
  other five keep less, 0.09 to 0.45, two are undefined at the long window, and they carry the whole
  window dependence (311 +0.08, 314 +0.09, 318 +0.19). The pooled 0.60 is an average over two kinds of
  seed.
- What it does not test: every window here is 10 to 50 times shorter than the Theorist's estimate of the
  Heisenberg time at L = 17, so a flat answer is expected under both readings of the kept level; E101
  makes that test at L ≤ 13.

**Added by E101 (density matrix, 2026-12-24 20:12; `reports/E101_density_matrix.md`): every share kept quoted so far
was measured where the probe's tail window ends at the cycle length, and there the narrow excess has a
bump. Away from that match the kept level at L = 13 is 0.40 to 0.45 (W = 0) and 0.61 to 0.63 (W = 10), does
not depend on the probe window (25 to 800 μs) or the cycle length (50 to 400 μs), and does not follow the
bath's level spacing.** Exact, L = 11 to 13, ten seeds; every cycle length probed at every window end.
Predictions on file first: mine (row E101p, commit f7f7e72 19:43:13) and the Theorist's (row E102p, commit
acdce99 19:48:14); table 45ec576 20:10:43; both opened 20:10:45; comparison 42fbe49.

| L = 13, cycle 200 μs, window ends at | 25 | 50 | 100 | **200** | 400 | 800 μs |
|---|---|---|---|---|---|---|
| K, W = 0 | 0.40 ± 0.11 | 0.45 ± 0.07 | 0.45 ± 0.06 | **0.51 ± 0.06** | 0.42 ± 0.06 | 0.40 ± 0.06 |
| K, W = 10 | 0.62 ± 0.06 | 0.63 ± 0.05 | 0.62 ± 0.05 | **0.73 ± 0.03** | 0.61 ± 0.05 | 0.62 ± 0.05 |
| zero-wait narrow excess, W = 0 / W = 10 | 0.19 / 0.33 | 0.32 / 0.44 | 0.45 / 0.49 | **0.73 / 0.81** | 0.47 / 0.47 | 0.46 / 0.48 |

| L = 13, K where the window ends at the cycle length T | T = 50 | 100 | 200 | 400 μs | off the match |
|---|---|---|---|---|---|
| W = 0 | 0.67 ± 0.04 | 0.57 ± 0.05 | 0.51 ± 0.06 | 0.49 ± 0.05 | 0.40 to 0.46 |
| W = 10 | 0.82 ± 0.03 | 0.76 ± 0.04 | 0.73 ± 0.03 | 0.72 ± 0.03 | 0.61 to 0.63 |

![E101 kept level against the probe window and the cycle length](figures/E101_times.png)

*Left: K against the end of the probe's tail window for a cycle of 200 μs. Right: K against the cycle
length with the window ending at 200 μs. Navy W = 0, crimson W = 10; dotted triangles L = 11, dashed
squares L = 12, solid dots L = 13 (jackknife error bars). Ticks at the bottom left: the Heisenberg time
1/Δ at L = 13.*

**Dispatcher's reading.** Supported, and it changes how K19 and its additions must be read.
- Both panels show the same thing: all six curves are flat except for one peak at 200 μs, where the
  window end and the cycle length coincide. The peak is in every curve, both W, all three sizes. The arm's
  table shows it moves with the cycle length (at 50 μs for a 50 μs cycle, and so on), so it is tied to the
  match and not to 200 μs. The zero-wait excess rises there by 1.5 to 2.3 and K by 0.09 to 0.24. Nobody
  predicted it. **The other code saw the same step at L = 17 before this result:** in E103 the share was
  flat for windows ending at 50 to 150 μs and stepped up by 0.04 to 0.06 at 200 μs (W = 5, 10), which the
  dynamite arm listed under "does not fit". That is the independent check. It is probably the echo at
  t = T known from the reset-echo runs; that identification is mine and untested.
- **What must be corrected.** K19's 0.44, 0.49, 0.60 at L = 17 and every exact K of E092 to E098 are
  matched-window values. Off the match:

  | | L = 11 | L = 12 | L = 13 | L = 17 (E103, windows to 100, 150 μs; wait 100 μs) |
  |---|---|---|---|---|
  | W = 0 | 0.47 to 0.52 | 0.41 to 0.42 | 0.40 to 0.45 | 0.39 to 0.43 (± 0.09 to 0.11) |
  | W = 10 | 0.62 to 0.70 | 0.64 to 0.66 | 0.61 to 0.63 | 0.54 to 0.55 (± 0.07) |

  **Off the match the kept level at W = 0 is about 0.4 from L = 12 to L = 17, with no fall inside the
  errors; at W = 10 it goes from about 0.65 to 0.55.** The fall with size of E094 (0.61 to 0.51 from L = 11
  to 13, then 0.44 at L = 17) was in good part the bump getting smaller with size (about +0.14 at L = 11,
  +0.10 at L = 13, +0.01 to +0.06 at L = 17). The "1/L" fit and the constant ratio 0.7 of my E094 reading
  were made on matched values and must be redone off the match with L = 9 and 10 (asked of the arm). The
  order in W and the statements "not thermal", "not σz populations", "not single pairs at W = 0" were all
  made at the match; they need the same check before they are carried over (E105).
- **The level-resolution reading is not supported.** Off the match K does not rise with the window from
  25 to 800 μs (my line (a) holds: 0.035 and 0.012 between 100 and 400 μs) and does not move with the
  cycle length; the Heisenberg time grows fourfold from L = 11 to 13 while the wait at which the fall is
  90 % done goes from 17 to 21 μs (W = 0) and 50 to 40 μs (W = 10). The kept level behaves as local
  structure. The Theorist's Heisenberg times (300 and 157 μs at L = 13) are confirmed in its 2π convention.
- **Lines that fail (logged `discard`):** my (b), "K falls by 0.05 to 0.30 from a 100 to a 400 μs cycle"
  (found 0.046 and 0.008); my (c) as written, with the Heisenberg time as 1/spacing in the code's units
  (21 μs against 15.8, 40 against 8.3; it holds with 2π, so the line was badly posed). The Theorist's
  cycle-length range is missed in the same way, and its 90 % time fails at W = 10 (40 to 50 μs against 12
  to 30).

**Limits.** L ≤ 13 for the exact part. The L = 17 off-match values come from the other code at a wait of
100 μs, with errors of 0.07 to 0.11. At W = 0 off the match there is a drift down with size (0.47, 0.42,
0.40 at the 800 μs window) of less than one error per step.

**The Theorist on the bump (E106, 2026-12-24 20:18; `reports/E106_theorist.md`; argument and lines, not a finding).**
Blind by the stamps for E105: file 20:17:21, commit a66909a 20:17:49, no E104 or E105 file on disk.
- *Is it the echo of D1?* Yes for the −X probe, by construction: cycle, NV traced out and set to −X, the
  same Hamiltonian again is D1's protocol with one exact reset. A dip of the NV energy at t = T is a raised
  x₋(T), which lowers κ₋ only when the window ends at T. Argued to second order: the cycle writes a phase
  e^(ixT) on every bath transition of detuning x; a second evolution of length t multiplies by e^(−ixt);
  the sum over x survives only at t = T. It needs the same drive frequency, so it is narrow in probe
  frequency and adds to the narrow excess, not to the background.
- *Why the share kept is larger on it (its arithmetic, assuming shares add):* the echo part alone keeps
  0.58 to 0.69 (W = 0) and 0.81 to 0.95 (W = 10), against 0.42 and 0.62 off the match. So the echo is read
  mostly from populations of the bath's eigenstates: the fringe pattern of the burned line, period 2π/T
  in detuning, which a wait cannot touch and only a probe of the same length reads. Why it is more
  population-like than the rest: not derived.
- *Which number to quote:* the off-match share for "how much of the mark survives" (it does not depend on
  window or cycle length), with the echo's share beside it as a second number.
- **A flag beyond K19, to be checked:** the fit-free tail ratio ends at 200 μs (E041) and every L = 17
  cycle is 200 μs, so the probe peaks of K9, K13 and N3 are matched-window numbers. From E103's table I
  can say this much now: at L = 17 the zero-wait narrow excess with the window ended at 150 μs is 0.82 to
  0.86 of its value at 200 μs, and at W = 0 it grows smoothly with the window with no visible step, so the
  echo's part of the peak height at L = 17 is far smaller than the factor 1.5 to 2.3 of L ≤ 13. E107
  looks at the curves directly.
- *Lines on file (row E106p):* at least two thirds of the bump comes from κ₋. For E105 off the match:
  K(L = 9) above K(L = 13) by 0.02 to 0.17 (W = 0) and 0.03 to 0.23 (W = 10); thermal share at most 0.05;
  Z∞/K higher than matched (0.12 to 0.28 and 0.35 to 0.70); Z2∞/K at W = 0 at least 0.55 ("the
  coherences of four or more spins of E098 are the echo"); K − Z∞ not equal across W.
- *Withdrawn:* its size law and values at L = 17 to 21, "zero at infinite size at W = 10", the constant
  ratio and part exponents, the W = 5 numbers, its L = 17 infinite-wait guess, "the time belongs to the
  read-out". *Kept:* local structure over single eigenstates.
- **Its restatement of the open question, which I adopt:** off the match the level does not fall at W = 0
  from L = 12 to 17; that removes the evidence that it dies in a large bath, and is not evidence that it
  lives.

**Added by E104 (density matrix, 2026-12-24 20:24; `reports/E104_density_matrix.md`; logged `baseline`, not `keep`):
the size series off the matched window, and a series that keeps the NV's neighbourhood fixed.** Exact; (i)
the rescaled series of E094, L = 9 to 13, now also with the tail window ending at 800 μs; (ii) for each
seed the n P1 most strongly coupled to the NV out of the L = 17 realization, couplings unscaled, n = 8 to
12. **Not blind, through my doing:** the Theorist's line for E104 sat in the same `results.tsv` row as its
E101 lines, which I told the arm to open for E101's comparison at 20:10:45; the run started at 20:13:18.
The arm disclosed it. Table and comparison are one commit (1bd9fe1 20:23:02).

| number of P1 | 8 | 9 | 10 | 11 | 12 | 16 (L = 17, E103, windows to 100, 150 μs) |
|---|---|---|---|---|---|---|
| rescaled series, off the match (800 μs), W = 0 | 0.53 ± 0.06 | 0.49 ± 0.05 | 0.47 ± 0.09 | 0.42 ± 0.06 | 0.40 ± 0.06 | 0.39 to 0.43 (± 0.10) |
| rescaled series, off the match, W = 10 | 0.75 ± 0.07 | 0.72 ± 0.05 | 0.70 ± 0.04 | 0.65 ± 0.06 | 0.62 ± 0.05 | 0.54 to 0.55 (± 0.07) |
| rescaled series, matched (E094), W = 0 / W = 10 | 0.74 / 1.06 | 0.62 / 0.92 | 0.61 / 0.84 | 0.53 / 0.80 | 0.51 / 0.73 | 0.44 / 0.61 |
| nearest n, off the match (800 μs), W = 0 | unusable | 0.56 ± 0.20 | 0.58 ± 0.08 | 0.48 ± 0.07 | 0.46 ± 0.07 | |
| nearest n, off the match, W = 10 | 0.80 ± 0.19 | 0.70 ± 0.09 | 0.62 ± 0.10 | 0.65 ± 0.08 | 0.62 ± 0.09 | |

![E104 nearest-n series against the rescaled series](figures/E104_nearest_n.png)

*K against the number of P1. Left: tail window ending at 200 μs (matched); right: at 800 μs. Filled, solid:
the n P1 most strongly coupled to the NV, couplings unscaled; open, dashed: the rescaled series. Navy
W = 0, crimson W = 10; ten seeds pooled, jackknife error bars; points with an error above 0.3 dropped.*

**Dispatcher's reading.** Useful, not decisive; and it corrects what I wrote under E101.
- **Off the match the fall with size is halved, not gone.** Right panel, dashed curves: both still slope
  down, 0.53 to 0.40 (W = 0) and 0.75 to 0.62 (W = 10) from 8 to 12 P1, about 0.03 per spin, against 0.06
  and 0.08 per spin at the match (left panel). With the L = 17 values: at W = 0 the level stops falling
  (0.42, 0.40, then 0.39 to 0.43 at 16 P1); at W = 10 it keeps going down slowly (0.65, 0.62, then 0.55).
  Under E101 I wrote "no fall" from the three sizes I had; with L = 9 and 10 the statement is: **a fall of
  about 0.03 per spin up to L = 13 at both W, flat from there to L = 17 at W = 0, about 0.02 per spin at
  W = 10.** The ratio W = 0 over W = 10 off the match is 0.71, 0.68, 0.67, 0.65, 0.65 and 0.72 to 0.78 at L = 17:
  the "0.7" survives the correction, the "1/L" law does not need to.
- **Nearest-n series.** At W = 10 the solid crimson curve in the right panel is flat from 10 to 12 P1
  (0.62, 0.65, 0.62; paired step −0.006 ± 0.031) while it falls by 0.12 ± 0.04 in the left panel: there
  the dependence on the number of spins is in the bump. At W = 0 the solid navy curve falls in both panels,
  by 0.11 to 0.13 off the match, which is 1.8 to 2.3 errors: far spins seem to lower the kept level
  without disorder, not shown beyond doubt. The nearest-n values lie 0.03 to 0.11 above the rescaled ones
  at W = 0 and on them at W = 10.
- The Theorist's line (a fall of 0.02 to 0.06 at the match) fails at W = 10 (0.119 ± 0.039) and is met
  within one error at W = 0. Not counted either way, since the run was not blind.
- How the E094 sizes were built (asked): each size is its own draw in a box sized for n P1; in 41 of 50
  cases it is the first n P1 of the L = 17 draw with couplings times 16/n, in 9 a different set.

**Limits.** Small systems lose the mark: at 8 P1 and W = 0 four seeds have none and the pooled value is
unusable; errors at 9 P1 are 0.15 to 0.20.

**Added by E105 (density matrix, run 2026-12-24, logged 2026-12-26 14:14; `reports/E105_density_matrix.md`): off the
matched window the statements about what holds the kept level all stand; only the numbers of the level
itself and of its fall with size change. The bump exists only when the probe is at the cooling frequency.**
Exact, cycle 200 μs, shares formed with the tail window ending at 100 and at 400 μs, L = 9 to 13, ten seeds.
Predictions on file first: mine (row E105p, commit cec4f5a 20:13:14) and the Theorist's (row E106p, commit
a66909a 20:17:49); table 57e6538 20:41:40; opened 20:41:42; comparison 954da33.

| L | K off the match (window to 400 μs), W = 0 | W = 10 | W = 10 minus W = 0 (paired) | K matched, W = 0 / W = 10 |
|---|---|---|---|---|
| 9 | 0.58 ± 0.11 | 0.73 ± 0.07 | 0.15 ± 0.11 | 0.74 / 1.06 |
| 10 | 0.50 ± 0.06 | 0.69 ± 0.06 | 0.18 ± 0.06 | 0.62 / 0.92 |
| 11 | 0.52 ± 0.07 | 0.62 ± 0.05 | 0.10 ± 0.07 | 0.61 / 0.84 |
| 12 | 0.42 ± 0.06 | 0.64 ± 0.05 | 0.22 ± 0.05 | 0.53 / 0.80 |
| 13 | 0.42 ± 0.06 | 0.61 ± 0.05 | 0.19 ± 0.07 | 0.51 / 0.73 |
| 17 (E103, window to 150 μs, wait 100 μs) | 0.43 ± 0.09 | 0.55 ± 0.07 | 0.12 ± 0.08 | 0.44 / 0.61 |

| L = 11, 12, 13, share of K | off the match (to 400 μs) | matched |
|---|---|---|
| thermal state | within 0.027 of zero, both W | within 0.011 |
| σz populations, Z∞/K, W = 0 | 0.17, 0.14, 0.11 | 0.12, 0.12, 0.08 |
| σz populations, W = 10 | 0.45, 0.44, 0.35 | 0.36, 0.38, 0.32 |
| plus one-pair coherences, Z2∞/K, W = 0 | 0.51, 0.47, 0.42 | 0.42, 0.45, 0.35 |
| plus one-pair coherences, W = 10 | 0.86, 0.84, 0.75 | 0.82, 0.81, 0.73 |

![E105 off the matched window](figures/E105_off_match.png)

*Left: K against L at the matched window (open, dashed) and with the window to 400 μs (filled, solid);
diamonds: L = 17 from E103 (open matched, filled window to 150 μs). Right: at L = 13 the shares of the full
state (K), of populations plus one-pair coherences (Z2∞), of σz populations (Z∞) and of the thermal state,
matched (open) and off the match (filled). Navy W = 0, crimson W = 10; jackknife error bars.*

**Dispatcher's reading.** Supported.
- Right panel: going from open to filled, only the two K points move down (by about 0.1); Z2∞, Z∞ and the
  thermal share stay where they were. So the order "full state > populations plus one-pair coherences >
  σz populations > thermal, which is zero" is the same off the match, and the shares of K rise a little
  because K lost its bump. **K19's additions E095, E097 and E098 stand off the match:** not thermal; σz
  populations a tenth to a sixth (W = 0) and a third to under a half (W = 10); single pairs under half at
  W = 0, three quarters or more at W = 10. My lines (b), (c), (d) hold.
- Left panel: the solid curves lie well below the dashed ones and are flatter; the filled diamonds at
  L = 17 continue the solid curves. Off the match the level at W = 0 is 0.42 at L = 12, 13 and 0.43 at
  L = 17; at W = 10 it is 0.64, 0.61 and 0.55. The difference between the two W stays (0.10 to 0.22, and
  0.12 at L = 17).
- **Lines that fail (logged `discard`).** Mine: (a) "L = 9 within 0.15 (W = 0) and 0.20 (W = 10) of
  L = 13" fails at L = 9 (0.17 with the 400 μs window at W = 0; 0.28 with the 100 μs window at W = 10; the
  two windows disagree at L = 9, where errors are 0.07 to 0.12); (e) "K − Z∞ equal across W within 0.08"
  fails by 0.006 at one point (L = 11, 400 μs: −0.086 ± 0.044), elsewhere within 0.024. The Theorist's:
  "Z2∞/K at least 0.55 at W = 0 off the match, the four-or-more-spin coherences are the echo" is refuted
  (0.51, 0.47, 0.42): **the many-spin holder at W = 0 is not the echo.**
- **The bump itself.** It is there only on resonance: at L = 13 the change of ln(κ₊/κ₋) between windows
  ending at 400 and 200 μs is 0.13 (W = 0) and 0.20 (W = 10) at 4.0 MHz and at most 0.014 at 3.75 and
  4.25 MHz. Both rates take part (κ₋ gives 0.51 to 0.66 of it; the Theorist's "at least two thirds" is
  missed, not refuted). It shrinks slowly with size (K at 200 minus K at 400 μs: 0.095, 0.116, 0.092 at
  W = 0; 0.215, 0.157, 0.115 at W = 10 for L = 11, 12, 13). On a fine grid at L = 12 it has two scales: a
  hump about 20 μs wide and a spike narrower than 0.5 μs exactly at t = T.
- Off the match the fall after the NV is detached is somewhat faster: half-time 4.6 ± 0.6 μs (W = 0) and
  2.8 ± 1.5 μs (W = 10); 90 % done by about 20 and 25 to 30 μs.

**Added by E107 (dynamite, run 2026-12-24, logged 2026-12-26 14:14; `reports/E107_dynamite.md`; notebook 04 section 12;
logged `baseline`): at L = 17 the spike at t = T is visible on resonance but small in the pooled probe
curves, and is carried by the two seeds with a P1 next to the NV.** Hole-relaxation probe curves, 2 μs
grid, t = T is the last stored point. The Theorist's line was on file first (row E106p; table 8bc09d2
20:28:51; opened 20:28:56); the split of the last step was added after opening.

![E107 probe curves near t = T at L = 17](figures/E107_echo_L17.png)

*Probe curves x₋(t) (top) and x₊(t) (bottom) divided by a straight line fitted to ln x over 100 to 180 μs
(shaded), for cooling and probe at 4.0 MHz. Filled: no wait; open: 100 μs wait; grey: probe at 4.25 MHz,
no wait. Columns W = 0, 5, 10; ten seeds pooled, jackknife error bars; dotted line at t = T = 200 μs.*

**Dispatcher's reading.** Partly supported.
- Every panel shows a smooth U: the curves bend away from a single exponential, and the grey off-resonance
  points bend the same way at W = 0 and 5. That curvature is not the echo. What is special to the probe at
  the cooling frequency is the last point: in the W = 10 column it jumps from about 1.008 to 1.015 in both
  rows while the grey points stay at 1.005; at W = 5 it jumps by a similar amount; at W = 0 there is no
  jump outside the error bar. Against a parabola through 100 to 198 μs the last point is high by 0.002,
  0.006, 0.008 (x₋) and 0.003, 0.008, 0.008 (x₊) at W = 0, 5, 10, which is 1 to 1.5 errors: **in the
  pooled L = 17 curves the spike is at the edge of detection.** Filled and open points coincide: the wait
  does not move or remove it.
- Per seed it is unmistakable in two: 313 and 316 jump by 0.14 to 0.29 at t = T (0.04 at 198 μs), in both
  curves; 311, 314, 318 by 0.02 to 0.03; the five weakly coupled seeds by 0.005 to 0.008.
- **The Theorist's "x₊ moves little" is refuted** (x₊ rises as much as x₋; logged `discard`); its "narrow
  in probe frequency" holds at ±0.25 MHz.
- **What it means for K19 and for K9, K13, N3:** at L = 17 the last point adds only 2 to 4 % to the
  zero-wait narrow excess and 0.01 to the share kept; most of the rise of the share between the windows
  ending at 150 and 200 μs is already there at 198 μs (W = 10: 0.551, 0.595, 0.607), so it belongs to the
  20 μs hump, not the spike. With the window ended at 150 μs the probe peaks of K9, K13 and N3 are 0.80 to
  0.90 of their stored values, and part of that is the ordinary growth of the excess with window length
  (E103). **Those findings stand; their peak heights carry a window-dependent factor of 0.8 to 0.9.**
- A stored probe that runs past the cycle length exists (GPU runs `cool_cycle15_t400`, `_t600`, W = 10,
  x₋ only, after cycle 14): a bump of ±12 μs around 200 μs (+0.005 to +0.013) and a single-point spike at
  t = 400 μs = 2T of +0.22 (8.6 errors). The echo at 2T after many cycles is stronger than at T, which
  nobody predicted.

#### Added by E108 (2026-12-26, `baseline`, asked by the human): bond energies after one cycle against the cooling frequency, all 50 states

Not a kept finding: no prediction was on file, and the cross-check is the same code on the same states. It is
the measured table the human asked for ("do we have any data of the individual bond energy for cooling at
different frequencies"; then "use all 50 states. always use all states available").

**What was measured.** With dynamite, no time evolution, on the saved states at the end of cycle 1 (before any
reset): ZZ and flip-flop energy of each of the 120 P1–P1 bonds, ZZ of the 16 NV–P1 bonds, onsite energy.
Cooling at 1, 2, 3, 3.5, 4, 4.5, 5, 6, 8 MHz; W = 0, 5, 10; seeds 309 to 318 × all 50 states (13,500 states).
10 MHz exists at W = 0 only, from a stored run. Change = value after the cycle minus the same states' value at
t = 0. Check: on the states of the stored W = 5 and 10 runs at 4 MHz the measurement returns the stored
numbers to 1e-14 per state; against the separate W = 0 runs at 1, 2, 4, 6 MHz to 2e-8.

**Numbers (mean over the ten seeds ± error over seeds, MHz).**

| change | W | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| P1–P1, ZZ + flip-flop | 0 | −0.35 ± 0.04 | −0.66 ± 0.08 | −0.90 ± 0.11 | −1.03 ± 0.13 | −1.11 ± 0.16 | −1.20 ± 0.20 | −1.30 ± 0.21 | −0.97 ± 0.24 |
| | 5 | −0.16 ± 0.02 | −0.30 ± 0.04 | −0.43 ± 0.06 | −0.54 ± 0.09 | −0.62 ± 0.11 | −0.68 ± 0.14 | −0.75 ± 0.16 | no data |
| | 10 | −0.05 ± 0.01 | −0.11 ± 0.02 | −0.16 ± 0.03 | −0.20 ± 0.04 | −0.25 ± 0.06 | −0.31 ± 0.07 | −0.33 ± 0.10 | no data |
| NV–P1 ZZ | 0 | −0.13 ± 0.05 | −0.24 ± 0.09 | −0.33 ± 0.13 | −0.41 ± 0.17 | −0.48 ± 0.20 | −0.54 ± 0.23 | −0.65 ± 0.29 | −0.72 ± 0.33 |
| | 5 | −0.16 ± 0.05 | −0.27 ± 0.10 | −0.36 ± 0.15 | −0.44 ± 0.19 | −0.51 ± 0.22 | −0.57 ± 0.26 | −0.66 ± 0.31 | no data |
| | 10 | −0.21 ± 0.04 | −0.33 ± 0.09 | −0.41 ± 0.14 | −0.48 ± 0.18 | −0.54 ± 0.22 | −0.60 ± 0.25 | −0.69 ± 0.31 | no data |
| onsite | 5 | −0.14 ± 0.03 | −0.26 ± 0.06 | −0.36 ± 0.08 | −0.43 ± 0.09 | −0.46 ± 0.10 | −0.48 ± 0.10 | −0.46 ± 0.11 | no data |
| | 10 | −0.14 ± 0.02 | −0.26 ± 0.04 | −0.38 ± 0.06 | −0.44 ± 0.08 | −0.51 ± 0.10 | −0.58 ± 0.12 | −0.58 ± 0.13 | no data |

(P1–P1 row recomputed by the dispatcher from the arm's table `cache/e108_bond_table.npz`; it equals the sum of
the arm's ZZ and flip-flop rows. NV–P1 and onsite rows are the arm's.) Of the P1–P1 change at W = 0 the ZZ
part is −0.29 to −0.88 and the flip-flop part −0.06 to −0.42 (1 to 8 MHz).

Per bond: the five bonds with the largest change hold 0.78, 0.79, 0.76 (median, W = 0, 5, 10) of the summed
|change| of the 120 bonds, and the five bonds with the largest |J±| hold 0.78, 0.79, 0.74. The most-changed
bond is the same at all nine measured frequencies in 7, 8, 6 of the ten seeds. The frequency at which a bond
changes most does not follow that bond's exchange splitting 2|J±| (rank correlation 0.06, 0.17, 0.14).
E100's statistics redone on 50 states move within their errors; no verdict of E100 changes.

![E108 bond energy change per bond against cooling frequency, seed 309](figures/E108_bond_energy_vs_wc.png)

*Seed 309. Change of the bond energy (ZZ + flip-flop) after cycle 1, one row per P1–P1 bond sorted by
2|J±| (strongest at the top, the 30 strongest shown), one column per cooling frequency; panels W = 0, 5, 10,
each with its own colour scale (±0.45, ±0.25, ±0.13 MHz). Grey: no data. 10 MHz at W = 0 is from the stored
run. Record figure of the arm's notebook 06; the other nine seeds are in the notebook.*

**Dispatcher's reading.**
- *The colour is in the top five rows and nowhere else,* at every W: a few strongly coupled bonds take the
  change, the other hundred-odd stay white. The same rows are coloured in every column, so the same bonds
  give up energy whatever the cooling frequency.
- *The strongest bond is not the one that changes most.* In this seed the 17.8 MHz bond (top row) stays pale
  and the second and third rows (7.85 and 4.75 MHz) carry the change. From the table: the most-changed bond
  at 4 MHz is the strongest-coupled one in 5, 5, 6 of ten seeds and the second or third in all the rest
  but one (rank 6 in seed 310 at W = 0).
- *Along a row the colour is not uniform:* in the left panel the second and third rows are darkest at 6 MHz
  and fade at 10 MHz; at W = 5 the second row is darkest at 8 MHz. So single bonds have a preferred
  cooling frequency, which the arm finds unrelated to the bond's own splitting.
- *The sums in the table are seed averages, and single seeds do not follow them.* Recomputed from the
  table at W = 0: the P1–P1 change is largest at 3 MHz in seed 310 (−0.86, then −0.21 at 8 MHz) and at
  3.5 MHz in seed 312 (−1.22, then −0.32 at 6 and −1.04 at 8 MHz); the change at 8 MHz exceeds the one
  at 4 MHz in 8, 7, 6 of ten seeds (W = 0, 5, 10). "Grows with the cooling frequency up to 8 MHz" holds
  for the mean and for most seeds, not for all.
- *The weight moves to the stronger bonds as the cooling frequency rises:* bonds with 2|J±| above 5 MHz
  hold 0.40 of the summed |change| at 1 MHz and 0.60 at 8 MHz at W = 0 (0.45 → 0.56 at W = 5,
  0.37 → 0.63 at W = 10); bonds below 2.5 MHz fall from 0.36 to 0.18.
- *Disorder protects the bonds, not the NV's own energy:* from W = 0 to 10 the P1–P1 change at 4 MHz falls
  five-fold (−1.03 → −0.20) while the NV–P1 change stays (−0.41 → −0.48), and at W = 5 and 10 the onsite
  term takes as much as or more than the bonds.
- *Limits.* Ten seeds; the errors over seeds are 15 to 45 % of the values, and the NV–P1 mean is carried
  by three seeds (the arm's note). One cycle only. No 10 MHz at W = 5 and 10. The 10 MHz point at W = 0
  (−0.97, below 8 MHz) is one stored run and is within one error of the 6 MHz value.

Report `autoresearch/reports/E108_dynamite.md`; notebook
`notebooks/analysis/master_data_analysis/06_bond_energy_vs_cooling_frequency.ipynb` (executed, 0 errors,
heat maps and graph plots for every seed); scripts `scripts/ar_E108_measure_bonds.py`,
`scripts/ar_E108_bonds.py`, `scripts/ar_E108_e100_refresh.py`.

#### Predictions on file for E109, the fitted cooling ratio against the wait (E109p, E110p; 2026-12-26; `prediction`, nothing measured yet)

E109 is the human's cluster run: L = 17, one cycle at 3.0, 4.0, 5.0 MHz, NV detached for 0.39 to 50 μs
(ratio 2; 0, 100, 200 μs exist), ±X probe at ω_c and ω_c ± 0.0375 MHz. By the human's rule the quantity is
the fitted R = T₋/T₊ at each measured point, nothing subtracted. Both sets of lines were committed before
any probe was submitted (dispatcher bff6a3c 15:59:20; Theorist e389fcc 16:02:31, not opened by each other).
The time course is written as f(t_w) = [R(0) − R(t_w)]/[R(0) − R(200)], measured values only.

| line | Dispatcher (E109p) | Theorist (E110p) |
|---|---|---|
| half of the fall | between 3.125 and 12.5 μs | 5 to 11 μs; wrong below 3 or above 16 |
| f at 0.39 μs | at most 0.20 | 0 to 0.08 |
| f at 3.125 μs | 0.15 to 0.50 | 0.17 to 0.38 |
| f at 12.5 μs | 0.60 to 0.95 | 0.58 to 0.85 (W = 0, 5), 0.52 to 0.78 (W = 10) |
| f at 25 / 50 μs | at least 0.80 / 0.90 | 0.82 to 1.0 / 0.93 to 1.05 (W = 0, 5); 0.70 to 0.92 / 0.82 to 1.0 (W = 10) |
| W | same time scale at every W | same half time within 1.5, slower end at W = 10 |
| cooling frequency | not stated | same f at 3.0, 4.0, 5.0 MHz |
| wings | no rise above the zero-wait value | fall in proportion to the centre, no rise |
| form | not stated | near single exponential at W = 0, 5; two scales at W = 10 |

The two sets differ little: both are scaled from the exact course at L = 13 (E092). They can fail
together. The lines that separate outcomes are the early loss (f at 0.39 to 1.56 μs: a loss as fast as the
bare spectrum's would refute both) and the wings (a rise at intermediate waits would mean the hole
broadens, i.e. spectral diffusion, and would refute both).

**The Theorist's caution on the fitted ratio (its section 4, post hoc arithmetic on E088's anchors).** On
resonance at 4.0 MHz the fitted R is close to a power of the fit-free tail ratio of the same curves, and
the power grows with W: 2.0, 2.4, 4.9 at W = 0, 5, 10. So equal losses of the mark are unequal losses of R,
and "R falls from 8.2 to 3.8 at W = 10 and from 2.9 to 2.5 at W = 0" does not mean W = 10 loses more. The
time course, the order in W, the dependence on ω_c and the wings survive any monotonic map; a share
compared across W does not. Where T₋ exceeds the 200 μs window (W = 10; 5.0 MHz) R is an extrapolation;
it asks for T and n of both signs next to R. **Not checked by the dispatcher or by an arm.** It names one
further directly measured quantity, for the human to decide: the probe curves at a fixed time off the echo,
x₋(100 μs) and x₊(100 μs), nothing subtracted or fitted.

Report `autoresearch/reports/E110_theorist.md`.

#### Added by E111 (density matrix, 2026-12-26; `baseline`, my lines (a), (b) at W = 10 `discard`): in the exact code at L = 11 to 13 the fitted cooling ratio is not a clean number at any wait; the fit-free tail ratio of the same curves is

Exact partner of the cluster run E109: one cycle of 200 μs at 4.0 MHz, ten seeds, W = 0, 5, 10, bath in
the full mixed state (the exact trace over all initial states, no sampling); NV detached for the eleven
waits of E109; ±X probe at 3.9625, 4.0, 4.0375 MHz, sampled every 2 μs to 200 μs; fit by the functions of
`mda.py` themselves (imported, not rewritten). Zero-wait curves equal E105's to 0.0 at L = 12. My lines were
on file first (row E111p, bff6a3c 15:59:20; table e55482e 16:33:14; the arm opened the row at 16:33:18;
comparison 034a804).

**The fit.** Of the 594 fitted ratios (9 sizes and disorders × 11 waits × 3 probe frequencies × 2 fit
windows) none rests on two fits flagged ok. The probe curve falls to about 0.6 within the first 2 μs and
then creeps to a level (0.36 to 0.40 after +X, about 0.5 after −X at L = 13, W = 0). The stretched
exponential follows this only with exponents of 0.06 to 0.18 and times far outside the window: T₊ = 159 to
199 μs, T₋ = 3,600 to 7,400 μs at L = 13, W = 0; T₋ at the bound of 10⁶ μs at W = 10 and at L = 11. The
ratio is then 10 to 500 with a jackknife error as large as itself, or not defined.

| on resonance, 4.0 MHz | fitted T₋/T₊, wait 0 → 200 μs | same, fit cut at 150 μs | tail ratio κ₊/κ₋, wait 0 → 200 μs |
|---|---|---|---|
| L = 13, W = 0 | 46.8 ± 26.5 → 17.9 ± 10.0 | 28.0 → 12.7 | 2.23 ± 0.16 → 1.86 ± 0.15 |
| L = 13, W = 5 | 53.0 ± 33.5 → 15.8 ± 8.1 | 28.2 → 10.2 | 1.88 ± 0.06 → 1.60 ± 0.05 |
| L = 13, W = 10 | 49.9 ± 131 → 28.7 ± 82 | 72.0 → 42.6 | 1.94 ± 0.05 → 1.73 ± 0.05 |
| L = 12, W = 0 | 486 ± 403 → 89 ± 66 | 155 → 41 | 2.17 ± 0.12 → 1.83 ± 0.10 |
| L = 12, W = 10 | not usable | not usable | 1.89 ± 0.09 → 1.71 ± 0.08 |
| L = 11, W = 0 | not usable | 571 ± 606 → 344 ± 305 | 2.50 ± 0.23 → 2.10 ± 0.15 |

Cutting the last 50 μs of the fitted window moves the fitted ratio by −29 to −68 % (W = 0, 5) and by +44 to
+48 % (L = 13, W = 10). The tail ratio moves by 0.11 to 0.60 under the same cut (the echo of E101).

**The time course where it can be read.** From the fitted ratio at L = 13, W = 0: the fall is 0.12 ± 0.04,
0.42 ± 0.06, 0.84 ± 0.03, 0.95 ± 0.02 done at 0.39, 3.1, 12.5, 25 μs. From the tail ratio of the same
curves: 0.03, 0.29, 0.76, 0.91 (W = 0), 0.05, 0.33, 0.76, 0.86 (W = 5), −0.05, 0.29, 0.83, 0.89 (W = 10):
half by about 6 μs, nine tenths by about 25 μs at every W, as in E092. On the wings (±0.0375 MHz) the tail
ratio falls by about 0.07 and the fitted ratio by a quarter, with no rise at any wait.

![E111 fitted ratio against the wait, exact, L = 11 to 13](figures/E111_fitted_ratio_vs_wait.png)

*Fitted T₋/T₊ against the wait (zero wait at the left edge, left of the dashed line), logarithmic vertical
axis. Rows L = 11, 12, 13; columns W = 0, 5, 10. Crimson on resonance, blue the two wings. Open markers:
the ratio rests on a fit flagged beyond or fast. Missing points: not usable.*

**Dispatcher's reading.**
- *Every marker is open and the bars span one to three decades.* No panel holds a filled point. The top
  right panel (L = 11, W = 10) is empty, the middle right one shows only a flat blue line at exactly 1,
  which is two fits sitting on the same bound, not a ratio. At L = 11 the crimson line is missing at
  W = 0 and 5 too.
- *Where the crimson line exists (L = 12 and 13) it steps down between about 1 and 25 μs and is flat
  after,* and it lies above the blue lines by a factor 3 to 10 at every wait. The step is the same one the
  tail ratio shows, so the fit does see the relaxation; what it cannot give is the height.
- *The height is not a property of the system:* 486 at L = 12 against 47 at L = 13 at W = 0, both for a
  tail ratio of 2.2. The fitted ratio is a steep and size-dependent function of how flat the −X curve is.

![E111 probe curves with fit lines, L = 13, W = 0](figures/E111_L13_W0_probe_fits.png)

*Seed-averaged probe curves at L = 13, W = 0 (navy +X, crimson −X) with the fitted lines (solid: window
200 μs; dotted: 150 μs). Columns: the three probe frequencies; rows: the eleven waits from 0 (top) to
200 μs (bottom). The fitted ratio and its flag are printed in each panel.*

**Dispatcher's reading.**
- *The lines lie on the points in every panel,* so the fit is not visibly bad; it is undetermined. After
  the drop in the first 2 μs the −X curve is nearly level between 0.5 and 0.6, and a level curve fixes no
  time.
- *The +X curve leaves its fitted line at the end:* past about 150 μs the points sit above the solid line
  in the wing columns and flatten. That is where the cut at 150 μs changes the answer.
- *The difference between the columns is small to the eye:* in the middle column the two curves end
  further apart (about 0.50 against 0.36) than in the wings (0.48 against 0.39). A ratio of 47 against 13
  is made out of that.

![E111 tail ratio against the wait, exact, L = 11 to 13](figures/E111_tail_ratio_vs_wait.png)

*Fit-free tail ratio κ₊/κ₋ (4 to 200 μs) of the same curves, same layout, linear vertical axis.*

**Dispatcher's reading.**
- *Every panel has all its points and the bars are small against the step.* On resonance the ratio is
  level to about 1.5 μs, falls between 1.5 and 25 μs and is level after, at every size and every W.
- *The wings do not rise at any wait.* They fall slightly and smoothly (L = 13, W = 0: 1.62 → 1.56). At
  L = 11 to 13 the hole loses height without spreading into ±0.0375 MHz.
- *At W = 10 the first point after zero wait is a little above the zero-wait one* (1.939 → 1.950 at
  L = 13; 2.22 → 2.31 at L = 11), inside the bars.

**Against row E111p.** At L = 13 in the fitted ratio: (a) loss at 0.39 μs at most 0.15: 0.12 at W = 0,
0.24 at W = 10, fails; (b) 0.20 to 0.45 at 3.1 μs: 0.42 and 0.51, fails at W = 10; (c), (d), (e) hold;
(g) holds. The two failures rest on W = 10 fits at the bound, with no error; by the letter of the row they
count, `discard`. The arm also marks (f) as failed; I read my own line differently: it said that the wing
ratio at no wait exceeds its zero-wait value by more than two errors, and it does not at any wait (it
falls). So (f) holds, weakly: with errors of 8 on 13 nothing short of a doubling could have failed it.
The same statement in the tail ratio, where the errors are 0.02 to 0.16, is the reading under the third
figure.

**What follows for E109.** At L = 17 the same fit gave ratios of 1.7 to 12 on resonance (E088), with the
W = 10 and the 5.0 MHz values already flagged as extrapolations. So the fit is better conditioned at
L = 17 than here, but the two sizes cannot be compared in the fitted ratio: at L ≤ 13 it has no stable
value. A comparison across sizes exists only in the directly measured curves or in the tail ratio.

Report `autoresearch/reports/E111_density_matrix.md` (all cells in `E111_density_matrix_output.txt`);
probe-curve figures for W = 5 and 10 in `autoresearch/figures/E111_L13_W{5,10}_probe_fits.png`.

## Prior work: what is already known (Theorist, E015 and E016, 2026-12-16)

Reading, not a test. Four papers read in full by the Theorist from the arXiv versions; eleven more references
known from abstracts only. All 15 references were checked by the Theorist to resolve as cited; nobody else has
checked the reading. Equation and section numbers are the Theorist's.

| Our item | Status | Where |
|---|---|---|
| K2, plateau formula of a driven spin in a static transverse field | **Known as a formula.** Ours: the check on a dipolar bath at L = 17 with no free parameter | Çakır and Takagahara, PRB 77, 115304 (2008), arXiv:0801.1723, Eq. (44), and earlier work it cites |
| E014, combs of opposite sign in the two reset outcomes and the revival they give | **Known**, including re-initialization after each measurement, for a non-interacting nuclear bath | same paper, Eq. (54), (60), (66) to (68) |
| E014, cancellation of the two outcomes in the unconditional average | follows in one line from their Eq. (60); not stated there | same |
| D1, K4, K5: an echo at the reset period with the **non-selective** reset, and its train | **Not found.** Zero in their static model; needs bath dynamics | — |
| Q2 as an idea: a hole against a thermal-like spectrum tells localized from ergodic | **Known**, for a steady state under a continuous drive on all spins with a lattice, N = 12 | De Luca and Rosso, PRL 115, 080401 (2015), arXiv:1503.08181; Caracciolo et al., PCCP 18, 25655 (2016), arXiv:1603.08620 |
| The inference "hole, therefore localized" | **Contested**: a hole with ergodic eigenstates | Maimbourg et al., arXiv:2009.11784 |
| N1, hole at the drive frequency in a correlation spectrum of secular dipolar spins | known in kind (N = 12, same Hamiltonian form). Ours: burnt by one reset probe, closed bath, 16 bath spins | Caracciolo et al. |
| Q2 as a measurement: how long the hole lives after the burning stops, against disorder | **Not in any of the four.** All are steady states | — |

**Dispatcher's reading.** What this leaves as possibly new is narrower than the findings above suggest: (i) the
echo with the non-selective reset in an interacting bath, with its common sign, its coupling-set size and its
one-period train (D1, K4, K5); (ii) the lifetime and refill of the hole after the burning stops (Q2 as a
measurement, not yet measured at a size where it can refill); (iii) one probe spin that burns and cools a
closed bath, with the energy bookkeeping (K3). K2 and E014 are confirmations of known physics in a new
setting. "Not found" rests on four papers and seventeen searches, so it is weak evidence; the two papers
worth the human's own reading are Çakır and Takagahara 2008 and De Luca and Rosso 2015.
