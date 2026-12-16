# Findings

The claims we currently hold, each with the figure that is supposed to show it. This file changes only when an
experiment is logged as `keep` in `results.tsv`, or when an owner corrects its own claim.

How to read an entry:

- **Status** says who stands behind the claim and whether a second arm has checked it. Only the entries under
  "Established by this loop" at the end are `keep` (so far: K1).
- **Figure** is made by the owning arm from its data. A claim with "Figure: missing" has no visible evidence
  yet and cannot become `keep`.
- **Dispatcher's reading** is what the dispatcher sees when it looks at the figure with the claim next to it.
  Where the two do not match, it says so. It is a reading of a picture, not a new result.

Energies are NV energies in kHz unless a unit is given. Errors are the spread over Hamiltonians (sem over
seeds), not over initial states. m = number of resets. ω = √2·Ω in MHz.

Figures still missing: N5, N6, C3, C5, D4, D5, X1, I4, I5. Stale (made before the L = 10, m = 1000 data): D2, D3.

---

## Numerics (dynamite): one cooling cycle at L = 17

L = 17, r309–318 × i14–63, one cycle at ω_c = 4.0 MHz. Source for all:
`notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb` and its `_report.md`, sections 3.3 to 3.7;
figures from `report_figs/` there (made 2026-12-08 and 12-09). Owner's caveats: 10 realizations whose spread is
physical, so the means are not ensemble means; fits fail for r313 and r316; r318 shows an inverted dip.

### N1 = C1 · One cycle lowers the bare-bath spectrum near −4 MHz at every W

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

### N4 · The spectrum at the probe frequency does not explain the resonance

**Claim.** The spectral ratio S₁(+)/S₁(−) at 4.0 MHz does not change with W, while the probe ratio does.

**Numbers.** S₁(+)/S₁(−) at 4.0 MHz, disorder average: 1.30, 1.30, 1.31 for W = 0, 5, 10 (no error bar in the
report).

**Status.** Owner-confirmed (dynamite). No second-arm check. No error bar.

**Figure.** Bottom row of the figure under N2 (lines flat near 1.3; dots peak at 4.0 for W = 10), and rows 2
and 4 of the first figure under N3.

**Dispatcher's reading.** Supported for the disorder average. Per realization it is less clean: in r309 and
r310 the spectral ratio does have a bump of 2 to 3.5 near 4.0–4.1 MHz, at every W.

### N5 · Method checks

**Claim.** Two separate checks. (i) The autocorrelation computed from a saved state equals the in-run snapshot;
checked at L = 9 only, the L = 17 check is plan step F5 and is not done. (ii) CPU reproduces the July GPU probe
run.

**Numbers.** (i) max |ΔC| = 0 at L = 9 (`tests/freq_sweep_local_check.py`, 2026-12-16). (ii) Init-averaged NV
energy of the probe run, W = 10, r309, L = 17: relative agreement 1e-8.

**Status.** Owner-confirmed (dynamite). **Figure: missing.**

### N6 · A reused reset draw biases chained cycles from cycle 3 on

**Claim.** With the reset draw reused in every cycle, chained cycles are biased from cycle 3 on; the 1 → 2
boundary is clean. Runs with a single reset are unaffected, which covers N1 to N5 and every run of the
frequency-sweep plan.

**Numbers.** Reused draw, `traj_conv_cycle3`: P1-sector jumps across the reset of up to 127 σ (r313 flip-flop);
corr(per-trajectory jump, reused draw) ≈ 0.6. Distinct draw per cycle (`reset_seed_offset` 30000): every P1
observable continuous within 2.5 σ.

**Status.** Owner-confirmed (dynamite), from its notes of 2026-08-19, not re-run. Notebook
`notebooks/analysis/MBC_reset/traj_conv_cycles.ipynb`. **Figure: missing.**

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

### C3 · The NV splitting depends on the P1 configuration

**Claim.** With the NV–P1 Ising term kept, ω_NV(b) = 2√(Ω²/2 + b²), b = Σᵢ (J₀ᵢ/4)·sᵢ per P1 z-configuration.
The bare S(ω) neglects this. The formula is exact for static b. That it causes the gap in C2 is a
**hypothesis**.

**Numbers.** Median ω_NV: 4.05 (r309), 4.12 (r310), 5.1 to 16.7 MHz for r311, r314, r318, r316, r313. Support: in
r309 and r310 the deepest 0.06 MHz bin of S₁/S₀ is at 4.03 or 4.09 in 6 of 6 cases, never below 4.0 (at the
resolution limit). Not supported in r313, r316 (no hole at 12–17 MHz).

**Status.** Owner-confirmed (Theorist) as formula; hypothesis as explanation. **Figure: missing.**

**Dispatcher's reading.** It fits one thing seen under N1: the two realizations with a clear localized dip (r309,
r310) are the two whose median ω_NV is close to 4.0.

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

### I4 · Weak: a small revival at the end of cycles 2 and 3 at L = 17

**Observation.** Not among the Theorist's claims: it rests on dt = 2 μs data, so the standing caution applies.
Analysis of 2026-12-07 on dynamite's traj_conv data, r312, 500 trajectories. Statistic
s = E(T) − [2E(T−2) − E(T−4)]. Per trajectory it is several times larger, with both signs. r313 was too noisy.

**Numbers.** Raw: −3.2 (cycle 2), −5.3 (cycle 3, fresh reset draw; −5.4 ± 1.3 with the reused draw). The same
statistic at the end of cycle 1, where no reset precedes, is −2.2 ± 0.2. **Net: −1.0 ± 0.8 (cycle 2), −3.1 ± 1.0
(cycle 3).**

**Status.** Weak. **Figure: missing.**

---

## Density matrix: the echo, with the exact reset

Exact non-selective reset, 5 Hamiltonians (seeds 309–313), Ω = 2√2 (ω = 4.0 MHz). Source: notebook
`notebooks/analysis/MBC_reset/echo_vs_resets.ipynb`; conclusions
`MBC_density_matrix/analysis/echo_vs_resets_conclusions.md`; data `MBC_density_matrix/data/echo_Tscan_L7`,
`_L10`, `_L7_fine`, `grid_echo_L7`, `grid_echo_L10`, `echo_Tscan_L10_m1000`. Figures from
`MBC_density_matrix/analysis/figures/`, made 2026-12-14, before the L = 10 scan to 1000 resets.

### D1 · An echo at t = T after one exact reset

**Claim.** The NV energy dips at t = T after **one** exact reset. No dip at m = 0. The dip moves with T (41
periods scanned).

**Numbers.** Broad part (±1 μs mean), W = 10. L = 7: −5.0 ± 2.2 (m = 1), −7.0 ± 2.2 (m = 10). L = 10: −4.7 ± 1.6,
−7.5 ± 1.9.

**Status.** Owner-confirmed (density matrix). **No cross-code check** (queue rank 2).

![D1 and D2 echo shape at L = 7](figures/D1_D2_echo_shape_L7_W10.png)

*L = 7, W = 10, 0.02 μs steps. NV energy against d = t − T, averaged over the 41 reset periods, for m = 0, 1,
10, 100 resets. Top: each seed. Bottom: mean of 5 seeds.*

![D1 echo ridge at L = 10](figures/D1_echo_ridge_L10_W10.png)

*L = 10, W = 10, same quantity on a wider window, m = 0, 1, 2, 10.*

**Dispatcher's reading.** Supported: nothing at d = 0 for m = 0, a dip at d = 0 from m = 1 on, at both sizes.
Two things the numbers do not say. At L = 7 the traces are dominated by one seed (311, swings of ±100 kHz), and
at L = 10 the mean dip is dominated by seed 310 (−10 to −14 kHz against −2 to −5 for the others). And at L = 7
the m = 0 mean already fluctuates by ±10 kHz, so the m = 1 dip of −13 is not far above the background of this
5-seed mean.

### D2 · The sharp part grows with the number of resets

**Claim.** The sharp part (single sample at t = T, lobe ≈ ±0.2 μs) grows with m. At L = 7 it saturates; at L = 10
it is still growing at m = 1000 (+12 % from m = 300, by the owner's reading; the seed spread is larger than that
step). Sign is the same in 5 of 5 seeds.

**Numbers.** W = 10. L = 7: −12.7 ± 8.1 (m = 1), −35.6 ± 15.7 (10), −54.3 ± 24.6 (100), −59.9 ± 27.5 (1000).
L = 10: −7.0 ± 3.0 (m = 1), −48.5 ± 18.0 (100), −56.2 ± 21.2 (300), −63.1 ± 23.4 (1000).

**Status.** Owner-confirmed (density matrix). No cross-code check.

![D2 sharp part against number of resets](figures/D2_sharp_vs_resets.png)

*Single 0.2 μs sample at t = T (filled) and t = 2T (open) against m + 1, for W = 0, 5, 10.* **Stale:** it stops
at m = 100 for L = 7 and at m = 10 for L = 10, so the m = 300 and 1000 numbers above are not in it.

**Dispatcher's reading.** Growth with m is supported up to m = 100 at L = 7. Saturation at L = 7 and continued
growth at L = 10 cannot be seen in this figure. One thing the claim leaves out: at L = 7 the sharp echo is at
least as large at **W = 0** (about −65 at m = 100) as at W = 10 (−54). The sharp part does not need disorder.

### D3 · The broad part fades under many resets

**Claim.** The broad part fades under many resets, at both sizes, and is already gone at W = 0.

**Numbers.** W = 10. L = 7: −4.6 ± 1.1 (m = 100), −2.8 ± 1.1 (300), −1.4 ± 1.4 (1000). L = 10: −7.5 ± 1.9 (10),
−3.5 ± 1.2 (100), −1.1 ± 2.2 (1000). W = 0, L = 7: −0.3 ± 1.9 at m = 100.

**Status.** Owner-confirmed (density matrix). No cross-code check.

![D3 broad part against number of resets](figures/D3_broad_vs_resets.png)

*±1 μs average at t = T (filled) and t = 2T (open) against m + 1.* **Stale** in the same way as the D2 figure.

**Dispatcher's reading.** At L = 7 the figure shows a maximum near m = 3 to 10 and a decline to m = 100, for
every W. "Already gone at W = 0" holds at m = 100 only: at m = 3 to 5 the W = 0 broad part is about −4 kHz. The
fade at L = 10 is not in the figure (it ends at m = 10, still growing).

### D4 · Where the energy of the echo goes

**Claim.** At the echo the energy leaves the NV term and the total is flat to rounding. After few resets it is
shared between the NV–P1 term and the bath; after many resets it goes almost entirely into the NV–P1 term, not
the bath.

**Numbers.** L = 10, W = 10, sharp part. m = 10: NV −24.0 ± 10.7, NV–P1 +12.0 ± 5.8, P1–P1 +4.5 ± 2.8, onsite
+7.5 ± 5.8. m = 1000: NV −62.1 ± 24.5, NV–P1 +57.2 ± 22.2, P1–P1 +1.4 ± 4.7, onsite +3.5 ± 5.9.

**Status.** Owner-confirmed (density matrix). **Figure: missing.**

### D5 · No steady state within 1000 resets

**Numbers.** Step norm ‖ρ(n+1) − ρ(n)‖_F ends at 2e-7 to 1e-4, power law with median slope −1.2; below 1e-6 in
4 of 30 chains.

**Status.** Owner-confirmed (density matrix). **Figure: missing.**

Weaker, same source: an echo at 2T needs two resets; plateau −23 to −28 kHz (L = 7, single sample). The open
symbols in the D2 figure show it.

---

## Cross-code agreement

### X1 · Density matrix and dynamite agree on the energies at L = 12

**Claim.** Density matrix and dynamite (Haar-state mean) agree on all 7 energy observables at L = 12, with
bit-identical couplings.

**Numbers.** 2026-09-16: 5 seeds × 5 cycles × 7 observables × 21 points, max |z| = 3.74 over 3125 points, 4 above
3σ against 8.4 expected. Flagged, not failed: the block-mean z of the total energy drifts from +0.03 to +0.63 by
cycle 5.

**Status.** Owner-confirmed (density matrix). **Figure: missing.**

Gaps: no cross-check at L = 10 or 14. **The echo itself has no cross-code check** (dynamite would need
dt ≤ 0.2 μs and unbiased reset seeds). The only contact is I4: same sign, but weak and from dt = 2 μs data.

---

## Working hypotheses (owner does not claim them)

### I5 · Isolated clusters block thermalization

**Hypothesis.** Clusters with isolation η ≳ 2 to 3 block thermalization, with or without the NV.
η_ij = |Jzz_ij| / √(Σ_k (Jzz_ik² + Jzz_jk²)). (dynamite, notes of 2026-11-04, not re-derived.)

**Evidence and what is open.** Three long-time seeds at W = 0, ω = 4.0 MHz, t = 200 μs: r312 P1 pair (8,11) with
η = 5.6; r313 NV–spin 12 bond (32.5 MHz) with η = 3.95; r314 thermalizes. Ranking extremes: worst seed 432 has
η = 5.35 and 9.6, best seed 484 has strong bonds with η ≈ 1. Open: n = 3, and the t = 20 μs data cannot
discriminate (η adds nothing after controlling for |J|). Notebooks
`notebooks/analysis/Jzz_vs_pairwise_correlation.ipynb`, `notebooks/analysis/thermalization_and_isolated_spins.ipynb`.
**Figure: missing.**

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
- Whether the echo needs disorder. The D2 figure suggests the sharp part does not (dispatcher's reading).
- Why the golden rule fails at W = 10 (C2): the neglected NV–P1 term (C3) or probe backaction on a finite bath.
- Whether the hole and the probe resonance follow ω_c: no cooling run exists at any ω_c other than 4.0 MHz.
- What the on-resonance probe ratio ranks with: η by the fitted T₋/T₊, |J₀ᵢ|max by the fit-free ratio (E002).
- Whether the fast drop to a plateau in E_NV(t) is the static-field effect of C3. For a static field b the
  time-averaged NV energy is (Ω²/2)/(Ω²/2 + b²) of its initial value, the same for ±X. Not tested (E007).

History of the imported claims: I1 is replaced by N3; I2 by C2; I3 by D1 and D2; I6 is now N6.

## Established by this loop

### K1 · At W = 10 the off-resonance probe ratio ranks with the nearest NV–P1 coupling, not with η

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
  The owner says the same in its caveats. Until the plateau and the slow tail are separated (E007), every
  fitted T₋/T₊ in this file is a mixture of the two.
