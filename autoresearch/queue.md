# Queue

Ranked experiments. The dispatcher re-ranks after every result; the human may reorder or delete anything.
Status of this file: **draft, 2026-12-16.** Seeded from the Obsidian `Todo.md` and `Questions.md` (both dated
2026-12-07, so partly stale) and from `MBC_dynamite/plan.md`. Revised from the density-matrix baseline; the
Theorist and dynamite baselines have not arrived.

Target question (Obsidian, proposed 2026-12-07, not confirmed): does resetting one resonant spin cool the bath,
or only the narrow slice of it that is resonant with that spin?

## In flight

| id | Agent | Sent | Task | State |
|---|---|---|---|---|
| E000 | Theorist | 2026-12-16 | handshake and baseline | no reply yet |
| E000 | Numerics (dynamite) | 2026-12-16 | handshake and baseline | no reply yet |
| E000 | Numerics (density matrix) | 2026-12-16 | handshake and baseline | **done** |

Outside the loop, already approved by the human: the density-matrix agent downloads the finished L = 10
reset-period scan to 1000 resets (105 chains, `data/echo_Tscan_L10_m1000/` on the cluster) and rebuilds the
notebook.

## Tier A: can run without the human once the program is confirmed

"Timed" means the owner gave the time in its baseline. Untimed entries are the dispatcher's guess.

| Rank | Q | Experiment | Agent | Time | Prediction on file |
|---|---|---|---|---|---|
| 1 | Q2 | **Relaxation after the resets stop.** After m = 10 / 100 / 1000 resets, stop resetting and record a free tail of 50 T, all 7 energy observables, at W = 0, 5, 10. Does the cooled bath relax back, and how fast relative to T? L = 7. Note: this measures energies, not S(ω); it is the refill question in the time domain. | density matrix | 10 min, timed | none yet → Theorist |
| 2 | Q4, D1, D2 | **Cross-code check of the echo.** The same L = 7 chain with sampled resets, dt ≤ 0.2 μs, unbiased reset seeds, same couplings. Does the dip at t = T agree with D1 and D2 within errors? This is the check that would turn D1 and D2 into `keep`. | dynamite | untimed | D1, D2 numbers |
| 3 | Q4, Q5 | **Is the echo tied to resonance?** Reset-period scan with Ω off 2√2 (ω = 3.0 and 5.0 MHz), W = 10, 100 resets, 41 T × 5 seeds per Ω. L = 7. | density matrix | 10 min per Ω, timed | none yet → Theorist |
| 4 | Q5 | **Where the cold sits.** From the 30 saved final states: bath energy per site and per term against distance to the NV, against W. Analysis only. | density matrix | 25 min, timed | none yet → Theorist |
| 5 | Q3 | Sort the existing L = 17 realizations by nearest-P1 coupling and by η; compare the T₋/T₊ wings. No new run. | dynamite | untimed | Obsidian: pedestal comes from a strong NV–P1 bond or from a thermalizing bath |
| 6 | Q1 | Predict each realization's hole from its pair list {δ_k, g_k} with no fit, then compare with the existing S₀, S₁. | Theorist, then dynamite | untimed | written by the Theorist as the experiment itself |
| 7 | I2 | Why is T₋/T₊ ≫ S₁(+)/S₁(−) at large W? A second-order rate argument, stating what the probe measures that S₁ does not. | Theorist | untimed | none |
| 8 | Q5 | Detuning test of the cooling at L = 7: after the cooling stalls, shift Ω. Does the energy absorbed per cycle recover? | density matrix, check by dynamite | untimed | Obsidian: yes, the blockade is spectral |
| 9 | Q5 | Energy bookkeeping on existing L = 17 data: energy removed per cycle against the spectral weight inside the hole window. Does the global temperature move? | dynamite | untimed | none |
| 10 | — | Second literature pass: prior work on hole burning and hole refill in MBL numerics. Only one search pass exists. | Theorist | untimed | — |

Local limits reported so far. Density matrix: L = 7 comfortable (about 10 s per 100-reset chain with 1000
recorded points, 8 at once, so about 1400 chains in 30 min); L = 8 and 9 not timed; L = 10 is tier B.

## Tier B: needs the human

Each needs a plan in the owning repo's `plan.md`, approved step by step.

| Item | Owner | State |
|---|---|---|
| Cooling-frequency sweep, steps F2 to F10 (about 28 000 core-h without D2) | dynamite | Plan approved 2026-12-16, F1 done. **F2 (local tests) waits for the human's go-ahead.** |
| Hole refill at L = 13, then L = 17 (Q2) | dynamite | no plan yet; depends on rank 1 |
| Refill against W and η (Q2) | dynamite | no plan yet |
| Bias-free chain, 10+ cycles, no-reset tail, fine steps near T and 2T (Q4, Q5) | dynamite | no plan yet |
| Size scaling of the hole, L = 13, 15, 17 | dynamite | no plan yet |
| Cycle-length sweep (Q1) | dynamite | no plan yet |
| Any density-matrix scan at L = 10 (cluster `test` partition) | density matrix | no plan open; its `plan.md` rev 6 is complete |
| Cross-code check of the energy observables at L = 10 and L = 14 (X1 covers only L = 12) | both arms | no plan yet |

## Needs the human now

1. Confirm or edit `program.md`, above all the **tier A standing approval** (local runs and analysis without
   asking each time). It overrides the "wait for approval before each step" rule of `CLAUDE.md` for tier A only.
   The density-matrix agent has said it will not act on tier A until it hears this from the human directly.
2. Confirm the headline (Obsidian `Todo.md` §0): the cooling limit (Q5) is the question, the hole lifetime (Q2)
   is the mechanism.
3. From the density-matrix agent: commit the 29 MB notebook `echo_vs_resets.ipynb` or not; and Obsidian Q4 has
   not been updated with the echo results (D1 to D5).
