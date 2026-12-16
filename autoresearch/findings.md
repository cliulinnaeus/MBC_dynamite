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

### Cross-code agreement

| id | Claim | Numbers |
|---|---|---|
| X1 | Density matrix and dynamite (Haar-state mean) agree on all 7 energy observables at L = 12, with bit-identical couplings. | 2026-09-16: 5 seeds × 5 cycles × 7 observables × 21 points, max \|z\| = 3.74 over 3125 points, 4 above 3σ against 8.4 expected. Flagged, not failed: the block-mean z of the total energy drifts from +0.03 to +0.63 by cycle 5. |

Gaps: no cross-check at L = 10 or 14. **The echo itself has no cross-code check** (dynamite would need dt ≤ 0.2 μs
and unbiased reset seeds). The only contact is qualitative, with I4 below.

## Imported, owner has not replied yet

Copied by the dispatcher on 2026-12-16 from the Obsidian hub and from earlier session notes. Each is confirmed,
corrected or dropped when its owner's baseline arrives.

| id | Claim | Owner | Source |
|---|---|---|---|
| I1 | After one cooling cycle at ω_c = 4.0 MHz the ±X probe ratio T₋/T₊ has a sharp resonance at 4.0 MHz that grows with disorder: absent at W = 0, weak at W = 5, sharp at W = 10. | dynamite | fine probe scan, 2026-12-09 |
| I2 | The spectral ratio S₁(+)/S₁(−) is flat in W, so T₋/T₊ ≫ S₁(+)/S₁(−) at large W is unexplained. | dynamite | same |
| I4 | In bias-free trajectory data at L = 17 the ensemble revival at the end of cycles 2 and 3 is small: −3.2 and −5.3 kHz for r312, noise floor 1.7. Per trajectory it is several times larger, with both signs. (Same sign and size as the broad part of D1.) | dynamite | traj_conv data, 2026-12-07 |
| I5 | Clusters with isolation η ≳ 2 to 3 block thermalization, with or without the NV. | dynamite | thermalization analysis |
| I6 | Chained cycles with a reused reset draw are biased from cycle 3 on. A toy model shows the reused draw alone can create revivals at T and 2T. | dynamite | seed-bias study |

(I3, the imported echo claim, is replaced by D1 and D2.)

## Not established (do not cite as results)

- Saturation of the cooling (gain per cycle 0.104 → 0.004 MHz over 15 cycles): seen only on the biased chain.
- Growth of the revival with cycle count at L = 17, and "weak first, strong second": same chain. (D2 shows
  growth then saturation at L = 7 with the exact reset; that is a different size and a different quantity.)
- Hole width = Fourier limit (0.886·2π/T = 0.028 MHz at T = 200 μs): an inference, never tested by changing T.
- Whether the hole refills after the resets stop (Q2): no data.
- Whether the echo needs the NV to be on resonance with the bath: not tested.

## Established by this loop

None yet.
