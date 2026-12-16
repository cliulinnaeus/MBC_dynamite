# Findings

The claims we currently hold. This file changes only when an experiment is logged as `keep` in `results.tsv`
(see `program.md`, "Keep rule"). Each claim cites the experiment that put it here.

## Imported, not yet re-checked

Copied by the dispatcher on 2026-12-16 from the Obsidian hub and from earlier session notes. They are the
starting point, not results of this loop. Each one is confirmed, corrected or dropped by its owner in the
baseline (E000); until then nothing may be built on them as if they were `keep`.

| id | Claim | Owner | Source |
|---|---|---|---|
| I1 | After one cooling cycle at ω_c = 4.0 MHz the ±X probe ratio T₋/T₊ has a sharp resonance at 4.0 MHz that grows with disorder: absent at W = 0, weak at W = 5, sharp at W = 10. | dynamite | fine probe scan, 2026-12-09 |
| I2 | The spectral ratio S₁(+)/S₁(−) is flat in W, so T₋/T₊ ≫ S₁(+)/S₁(−) at large W is unexplained. | dynamite | same |
| I3 | With the exact non-selective reset there is an echo at t = T. One reset is enough to produce it; its sharp part grows with the number of resets. | density matrix | reset echo study, 2026-12-14 |
| I4 | In bias-free trajectory data the ensemble revival at the end of cycles 2 and 3 is small: −0.0032 and −0.0053 MHz for r312, noise floor 0.0017. Per trajectory it is several times larger, with both signs. | dynamite | traj_conv data, 2026-12-07 |
| I5 | Clusters with isolation η ≳ 2 to 3 block thermalization, with or without the NV. | dynamite | thermalization analysis |
| I6 | Chained cycles with a reused reset draw are biased from cycle 3 on. A toy model shows the reused draw alone can create revivals at T and 2T. | dynamite | seed-bias study |

## Not established (do not cite as results)

- Saturation of the cooling (gain per cycle 0.104 → 0.004 MHz over 15 cycles): seen only on the biased chain.
- Growth of the revival with cycle count, and "weak first, strong second": same chain.
- Hole width = Fourier limit (0.886·2π/T = 0.028 MHz at T = 200 μs): an inference, never tested by changing T.
- Whether the hole refills after the resets stop (Q2): no data.

## Established by this loop

None yet.
