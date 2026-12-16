# Queue

Ranked experiments. The dispatcher re-ranks after every result; the human may reorder or delete anything.
Status of this file: **draft, 2026-12-16.** Revised from the density-matrix and Theorist baselines. The dynamite
baseline has not arrived, so its entries are still the dispatcher's guesses.

Target question (Obsidian, proposed 2026-12-07, not confirmed): does resetting one resonant spin cool the bath,
or only the narrow slice of it that is resonant with that spin?

## In flight

| id | Agent | Sent | Task | State |
|---|---|---|---|---|
| E000 | Theorist | 2026-12-16 | handshake and baseline | **done** |
| E000 | Numerics (dynamite) | 2026-12-16 | handshake and baseline | no reply yet |
| E000 | Numerics (density matrix) | 2026-12-16 | handshake and baseline | **done** |

Outside the loop, already approved by the human: the density-matrix agent downloads the finished L = 10
reset-period scan to 1000 resets (105 chains, `data/echo_Tscan_L10_m1000/` on the cluster) and rebuilds the
notebook.

## First wave, sent when the human says go

The Theorist is the bottleneck: every numerical experiment needs its prediction first. So its first task is a
batch of short predictions, and the arms start as each one lands.

| id | Agent | Task | Starts |
|---|---|---|---|
| E001 | Theorist | Predictions, a few lines each, for E003, E004 and E005: sign, size, time scale, and what would count as wrong. For E003 also say which wait Hamiltonian is the right one (O3: no-reset tail, drive off, detuned drive). 30 min. | at once |
| E002 | dynamite | Cross-code check of the echo at L = 7 (rank 2). Its prediction is already on file: D1 and D2. | at once, if the dynamite baseline confirms it fits tier A |
| E003 | density matrix | Relaxation after the resets stop (rank 1). | when E001 lands |

## Tier A: can run without the human once the program is confirmed

"Timed" means the owner gave the time in its baseline.

| Rank | Q | Experiment | Agent | Time | Prediction on file |
|---|---|---|---|---|---|
| 1 | Q2, O3 | **Relaxation after the resets stop.** After m = 10 / 100 / 1000 resets, stop resetting and record a free tail of 50 T, all 7 energy observables, at W = 0, 5, 10, L = 7. Does the cooled bath relax back, and how fast relative to T? One clock or two? This measures energies, not S(ω): it is the refill question in the time domain. | density matrix | 10 min, timed | E001 |
| 2 | Q4, D1, D2 | **Cross-code check of the echo.** The same L = 7 chain with sampled resets, dt ≤ 0.2 μs, unbiased reset seeds, same couplings. Does the dip at t = T agree with D1 and D2 within errors? This turns D1 and D2 into `keep`, or removes them. | dynamite | untimed | D1, D2 |
| 3 | O2, plan F | **Prediction file for the frequency sweep, before any of it runs.** Per seed, the predicted position and shape of the bare-S hole at ω_c = 3.0, 4.0, 5.0 from the couplings (2¹⁶ configurations): at 2√(ω_c²/4 + b²), above ω_c by about 2b²/ω_c, so a larger offset at 3.0 than at 5.0 (r310: +0.16, +0.12, +0.10 MHz), while the probe resonance stays at Ω_d = Ω_c. Needs 0.05 MHz resolution to test. | Theorist (A1) | untimed | is the prediction |
| 4 | O1, C2, C3 | **Golden rule with the NV–P1 term kept.** Derive the two-branch correlator (bath Hamiltonians H_pp ∓ √(Ω²/2 + b_z²)), its validity range and small-b limit; give a formula both arms can implement and a predicted ratio for one small-L case. Then the density-matrix arm checks it exactly. Separates "neglected term" from "probe backaction". | Theorist (A2), then density matrix | untimed | is the prediction |
| 5 | Q4, Q5 | **Is the echo tied to resonance?** Reset-period scan with Ω off 2√2 (ω = 3.0 and 5.0 MHz), W = 10, 100 resets, 41 T × 5 seeds per Ω, L = 7. | density matrix | 10 min per Ω, timed | E001 |
| 6 | Q5 | **Where the cold sits.** From the 30 saved final states: bath energy per site and per term against distance to the NV, against W. Analysis only. | density matrix | 25 min, timed | E001 |
| 7 | C3 | Redo the lost check of C3 with error bars (rectangular window, bootstrap over inits) on the existing S₀, S₁ at W = 0, 5, 10. Table, one figure, verdict. | Theorist (A3) | untimed | C3 |
| 8 | C2 | Recompute C2 at W = 0 and 5 from the fine probe scan (the Theorist used the coarse grid; the fine scan finished on 2026-12-09). | dynamite | untimed | C2 medians 1.37, 1.46 |
| 9 | Q3, C5 | Sort the existing L = 17 realizations by nearest-P1 coupling and by η; compare the T₋/T₊ wings. Also the way to break the confound in C5 (frozen field against W against nearest-P1 coupling). No new run. | dynamite | untimed | Obsidian: pedestal comes from a strong NV–P1 bond or from a thermalizing bath |
| 10 | Q1 | Predict each realization's hole from its pair list {δ_k, g_k} with no fit, then compare with the existing S₀, S₁. | Theorist, then dynamite | untimed | is the prediction |
| 11 | Q5 | Detuning test of the cooling at L = 7: after the cooling stalls, shift Ω. Does the energy absorbed per cycle recover? | density matrix, check by dynamite | untimed | Obsidian: yes, the blockade is spectral |
| 12 | Q5 | Energy bookkeeping on existing L = 17 data: energy removed per cycle against the spectral weight inside the hole window. Does the global temperature move? | dynamite | untimed | none |
| 13 | — | Second literature pass: prior work on hole burning and hole refill in MBL numerics. Only one search pass exists. | Theorist (has web search) | untimed | — |

Local limits reported so far.
- Density matrix: L = 7 comfortable (about 10 s per 100-reset chain with 1000 recorded points, 8 at once, so
  about 1400 chains in 30 min); L = 8 and 9 not timed; L = 10 is tier B.
- Theorist: host conda python with numpy and h5py, no scipy. Anything it computes with numpy alone is an
  illustration, not a result.

## Tier B: needs the human

Each needs a plan in the owning repo's `plan.md`, approved step by step.

| Item | Owner | State |
|---|---|---|
| Cooling-frequency sweep, steps F2 to F10 (about 28 000 core-h without D2) | dynamite | Plan approved 2026-12-16, F1 done. **F2 (local tests) waits for the human's go-ahead.** Rank 3 should be on file before block A runs. |
| Hole refill at L = 13, then L = 17 (Q2) | dynamite | no plan yet; depends on rank 1 and on the Theorist's choice of wait Hamiltonian |
| Refill against W and η (Q2) | dynamite | no plan yet |
| Bias-free chain, 10+ cycles, no-reset tail, fine steps near T and 2T (Q4, Q5) | dynamite | no plan yet |
| Size scaling of the hole, L = 13, 15, 17 | dynamite | no plan yet |
| Cycle-length sweep (Q1, C4) | dynamite | no plan yet |
| Any density-matrix scan at L = 10 (cluster `test` partition) | density matrix | no plan open; its `plan.md` rev 6 is complete |
| Cross-code check of the energy observables at L = 10 and L = 14 (X1 covers only L = 12) | both arms | no plan yet |

## Needs the human now

1. Confirm or edit `program.md`, above all the **tier A standing approval** (local runs and analysis without
   asking each time). It overrides the "wait for approval before each step" rule of `CLAUDE.md` for tier A only.
   The density-matrix agent and the Theorist have both said they will not act on tier A until the human says
   so.
2. Confirm the headline (Obsidian `Todo.md` §0): the cooling limit (Q5) is the question, the hole lifetime (Q2)
   is the mechanism.
3. From the density-matrix agent: commit the 29 MB notebook `echo_vs_resets.ipynb` or not; and Obsidian Q4 has
   not been updated with the echo results (D1 to D5).
4. From the Theorist: whether to pursue the two-branch correlator test (rank 4); where the importance-sampled
   run with a no-reset tail is (it may already hold refill data); the Zotero collection is still nested under
   "T1 Problem".
