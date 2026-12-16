# Findings

The claims we currently hold. This file changes only when an experiment is logged as `keep` in `results.tsv`
(see `program.md`, "Keep rule"), or when a baseline reply (E000) arrives. Each claim cites where it came from.

Energies in this file are NV energies in kHz unless a unit is given. Errors are the spread over Hamiltonians
(sem over seeds), not over initial states.

## Owner-confirmed in the baseline, not yet checked by a second arm

These are stood behind by the agent that produced them. They are not `keep`: no independent check exists yet.

### Density matrix (E000, 2026-12-16)

Exact non-selective reset, 5 Hamiltonians (seeds 309–313), Ω = 2√2 (ω = 4.0 MHz). Notebook
`notebooks/analysis/MBC_reset/echo_vs_resets.ipynb`; data `MBC_density_matrix/data/echo_Tscan_L7`, `_L10`,
`_L7_fine`, `grid_echo_L7`, `grid_echo_L10`. m = number of resets.

| id | Claim | Numbers |
|---|---|---|
| D1 | The NV energy dips at t = T after **one** exact reset. No dip at m = 0. The dip moves with T (41 periods scanned). | Broad part (±1 μs mean), W = 10. L = 7: −5.0 ± 2.2 (m = 1), −7.0 ± 2.2 (m = 10). L = 10: −4.7 ± 1.6, −7.5 ± 1.9. |
| D2 | The sharp part (single sample at t = T, lobe ≈ ±0.2 μs) grows with m, then saturates. Sign is the same in 5 of 5 seeds. | L = 7, W = 10: −12.7 ± 8.1 (m = 1), −35.6 ± 15.7 (10), −54.3 ± 24.6 (100), −59.9 ± 27.5 (1000). |
| D3 | The broad part fades under many resets, and is already gone at W = 0. | L = 7, W = 10: −4.6 ± 1.1 (m = 100), −2.8 ± 1.1 (300), −1.4 ± 1.4 (1000). W = 0: −0.3 ± 1.9 at m = 100. |
| D4 | At the echo the energy goes back into the bath; the total is flat to rounding. | L = 10, W = 10, m = 10, sharp part: NV −24.0 ± 10.7, NV–P1 +12.0 ± 5.8, P1–P1 +4.5 ± 2.8, onsite +7.5 ± 5.8. |
| D5 | No steady state within 1000 resets. | Step norm ‖ρ(n+1) − ρ(n)‖_F ends at 2e-7 to 1e-4, power law with median slope −1.2; below 1e-6 in 4 of 30 chains. |

Weaker, same source: an echo at 2T needs two resets; plateau −23 to −28 kHz (L = 7, single sample).

### Numerics (dynamite) (E000, 2026-12-16)

L = 17, r309–318 × i14–63, one cooling cycle at ω_c = 4.0 MHz. Evidence:
`notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb` and its `_report.md`, sections 3.3 to 3.7.
Caveats from the owner: 10 realizations whose spread is physical, so the means are not ensemble means; fits
fail for r313 and r316; r318 shows an inverted dip.

| id | Claim | Numbers |
|---|---|---|
| N1 | One cycle burns a hole in the bare-bath spectrum at every W, with no systematic W dependence. (Same data and same numbers as C1 below: one result, not two.) | S₁/S₀ over [−4.1, −3.9] MHz = 0.68–0.97 in 30 of 30 cases. Mirror band 1.03–1.35 in 29 of 30 (exception r314, W = 0: 0.985 ± 0.004). Disorder average about 0.8 at −4.0 MHz for every W. |
| N2 | The ±X probe ratio on resonance is large only at W = 10. | T₋/T₊ at ω_d = 4.0 MHz, mean over realizations: 2.94 ± 0.57 (W = 0), 2.62 ± 0.46 (W = 5), 8.18 ± 4.7 (W = 10). Wings at 3.5 / 4.5 MHz: 2.05 / 2.78, 1.64 / 1.93, 1.59 / 1.67. |
| N3 | The sharp probe resonance grows with W. (Replaces the imported I1.) | Contrast ≤ 1.7 at W = 0 (no peak). 2.5–2.6 with FWHM 0.04 MHz in 2 of 8 fittable realizations at W = 5. 4.5–10 with FWHM 0.025–0.036 MHz (upper bounds, grid-limited) in 5 of 8 at W = 10. |
| N4 | The spectrum at the probe frequency does not explain the probe resonance. | S₁(+)/S₁(−) at 4.0 MHz, disorder average: 1.30, 1.30, 1.31 for W = 0, 5, 10 (no error bar in the report). |
| N5 | Method: the autocorrelation computed from a saved state equals the in-run snapshot; CPU reproduces the July GPU run. | max \|ΔC\| = 0 at L = 9 (`tests/freq_sweep_local_check.py`, 2026-12-16); 1e-8 at L = 17 (W = 10, r309). |

### Theorist (E000, 2026-12-16)

L = 17, r309–318 × 50 inits, one cooling cycle at ω_c = 4.0 MHz. Evidence:
`notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb`; C2, C3 and C5 add the Theorist's own
arithmetic of 2026-12-08 on its printed tables (the scripts were lost, the numbers can be recomputed). The
Theorist's view of the data ends 2026-12-08: it has not read the fine probe scan at W = 0 and 5, nor the echo
study.

| id | Claim | Numbers |
|---|---|---|
| C1 | One cycle burns a hole in the bare-bath spectrum at every W, with no systematic W dependence. So the existence of the hole is not evidence of localization. | Paired S₁/S₀ over [−4.1, −3.9] MHz is below 1 in 30 of 30 cases (0.68 to 0.97). r309: 0.78 / 0.74 / 0.74 at W = 0 / 5 / 10. |
| C2 | The lowest-order golden rule from the bare S works at W = 0 and 5 and fails at W = 10. | (T₋/T₊) / (S₁(+)/S₁(−)) at 4.0 MHz: median 1.37 / 1.46 / 3.74, range 0.7–2.5 / 0.9–2.4 / 1.8–8.5 (8 realizations; W = 0 and 5 from the coarse probe grid). |
| C3 | With the NV–P1 Ising term kept, the NV splitting depends on the P1 z-configuration: ω_NV(b) = 2√(Ω²/2 + b²), b = Σᵢ (J₀ᵢ/4)·sᵢ. The bare S(ω) neglects this. The formula is exact for static b; that it causes the gap in C2 is a **hypothesis**. | Median ω_NV: 4.05 (r309), 4.12 (r310), 5.1 to 16.7 MHz for r311, r314, r318, r316, r313. Support: in r309 and r310 the deepest 0.06 MHz bin of S₁/S₀ is at 4.03 or 4.09 in 6 of 6 cases, never below 4.0 (at the resolution limit). Not supported in r313, r316 (no hole at 12–17 MHz). |
| C4 | There are two widths. The hole in S₁/S₀ is about 0.2 MHz wide. The probe resonance is Fourier-limited. | Probe FWHM 0.025–0.036 MHz against 0.886·2π/T = 0.028 MHz at T = 200 μs. "Width ∝ 1/T" is untested. |
| C5 | The sharp probe resonance appears only where the bath field is frozen. Confounded with W and with the nearest-P1 coupling. | T₋/T₊ ≥ 7.3 only when C₀(200 μs)/⟨b_z²⟩ ≥ 0.7 (4 cases, all W = 10); ≤ 3.5 in every case below 0.6. Spearman 0.79 within W = 10 (n = 8). |

Weak, not among the Theorist's claims (it rests on dt = 2 μs data, so the standing caution applies):

| id | Observation | Numbers |
|---|---|---|
| I4 | A small ensemble revival of the NV energy at the end of cycles 2 and 3 at L = 17. Theorist's analysis of 2026-12-07 on dynamite's traj_conv data, r312, 500 trajectories. Statistic: s = E(T) − [2E(T−2) − E(T−4)]. Per trajectory it is several times larger, with both signs. r313 was too noisy to use. | Raw: −3.2 (cycle 2), −5.3 (cycle 3, fresh reset draw; −5.4 ± 1.3 with the reused draw). The same statistic at the end of cycle 1, where no reset precedes, is −2.2 ± 0.2. **Net: −1.0 ± 0.8 (cycle 2), −3.1 ± 1.0 (cycle 3).** |

C1 and N3 do not conflict: C1 is the 0.2 MHz hole in the bare spectrum (no W dependence), N3 is the 0.03 MHz
probe resonance (grows with W). Explaining why they differ is the Theorist's open question O1.

### Cross-code agreement

| id | Claim | Numbers |
|---|---|---|
| X1 | Density matrix and dynamite (Haar-state mean) agree on all 7 energy observables at L = 12, with bit-identical couplings. | 2026-09-16: 5 seeds × 5 cycles × 7 observables × 21 points, max \|z\| = 3.74 over 3125 points, 4 above 3σ against 8.4 expected. Flagged, not failed: the block-mean z of the total energy drifts from +0.03 to +0.63 by cycle 5. |

Gaps: no cross-check at L = 10 or 14. **The echo itself has no cross-code check** (dynamite would need dt ≤ 0.2 μs
and unbiased reset seeds). The only contact is I4 above: same sign, but weak (net −1.0 ± 0.8 and −3.1 ± 1.0 kHz)
and from dt = 2 μs data.

## Imported, not addressed in the owner's baseline

Copied by the dispatcher on 2026-12-16 from the Obsidian hub and from earlier session notes. The dynamite
baseline did not mention them, so they stay unconfirmed.

| id | Claim | Owner | Source |
|---|---|---|---|
| I5 | Clusters with isolation η ≳ 2 to 3 block thermalization, with or without the NV. | dynamite | thermalization analysis |
| I6 | Chained cycles with a reused reset draw are biased from cycle 3 on. | dynamite | seed-bias study |

(I1 is replaced by N3. I3, the imported echo claim, is replaced by D1 and D2. I2, "T₋/T₊ ≫ S₁(+)/S₁(−) at large W", is replaced by
C2, which puts numbers on it.)

## Not established (do not cite as results)

- Saturation of the cooling (gain per cycle 0.104 → 0.004 MHz over 15 cycles): seen only on the biased chain.
- Growth of the revival with cycle count at L = 17, and "weak first, strong second": same chain. (D2 shows
  growth then saturation at L = 7 with the exact reset; that is a different size and a different quantity.)
- Probe-resonance width ∝ 1/T. It sits at the Fourier limit at T = 200 μs (C4), but T has never been changed.
  (The hole in S₁/S₀ is about 0.2 MHz wide and is not Fourier-limited.)
- That a reused reset draw alone creates revivals. This comes from the Theorist's numpy toy, which is an
  illustration, not a result. In the toy the reused draw gave revivals at T and 2T only with a static field;
  without one, a weak revival at T appeared for reused and fresh draws alike.
- Whether the hole refills after the resets stop (Q2): no data.
- Whether the echo needs the NV to be on resonance with the bath: not tested.
- Why the golden rule fails at W = 10 (C2): the neglected NV–P1 term (C3) or probe backaction on a finite bath.
  Not tested.
- Whether the hole and the probe resonance follow ω_c: no cooling run exists at any ω_c other than 4.0 MHz.

## Established by this loop

None yet.
