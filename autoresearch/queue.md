# Queue

Ranked experiments. The dispatcher re-ranks after every result; the human may reorder or delete anything.
Status of this file: **draft, 2026-12-16.** Seeded from the Obsidian `Todo.md` and `Questions.md` (both dated
2026-12-07, so partly stale) and from `MBC_dynamite/plan.md`. It will be revised from the agents' baseline
replies before the human is asked to say go.

Target question (Obsidian, proposed 2026-12-07, not confirmed): does resetting one resonant spin cool the bath,
or only the narrow slice of it that is resonant with that spin?

## In flight

| id | Agent | Sent | Task |
|---|---|---|---|
| E000 | Theorist | 2026-12-16 | handshake and baseline |
| E000 | Numerics (dynamite) | 2026-12-16 | handshake and baseline |
| E000 | Numerics (density matrix) | 2026-12-16 | handshake and baseline |

## Tier A: can run without the human once the program is confirmed

Sizes and times are the dispatcher's guesses until the agents confirm them.

| Rank | Q | Experiment | Agent | Prediction on file |
|---|---|---|---|---|
| 1 | Q2 | **Hole refill, exact pilot.** Burn N cycles at small L, stop the resets, wait t_w, detect. Does the cooled slice refill, and on what time scale relative to T = 200 μs? | density matrix | none yet → Theorist |
| 2 | Q2 | Same pilot with sampled resets at the same L, as the independent check of rank 1. | dynamite | same as rank 1 |
| 3 | Q3 | Sort the existing realizations by nearest-P1 coupling and by η; compare the T₋/T₊ wings. No new run. | dynamite | Obsidian: pedestal comes from a strong NV–P1 bond or from a thermalizing bath |
| 4 | Q1 | Predict each realization's hole from its pair list {δ_k, g_k} with no fit, then compare with the existing S₀, S₁. | Theorist, then dynamite | to be written by the Theorist as the experiment itself |
| 5 | I2 | Why is T₋/T₊ ≫ S₁(+)/S₁(−) at large W? A second-order rate argument, stating what the probe measures that S₁ does not. | Theorist | none |
| 6 | Q4 | Reset-period scan of the echo at ≤ 0.2 μs sampling: does the revival sit at the reset period T when T changes? Separates mode locking from a fixed bath time scale. | density matrix | none yet → Theorist |
| 7 | Q5 | Detuning test at small L: after the cooling stalls, shift Ω. Does the energy absorbed per cycle recover? | density matrix, check by dynamite | Obsidian: yes, the blockade is spectral |
| 8 | Q5 | Energy bookkeeping on existing data: energy removed per cycle against the spectral weight inside the hole window. Does the global temperature move? | dynamite | none |
| 9 | — | Second literature pass: prior work on hole burning and hole refill in MBL numerics. Only one search pass exists. | Theorist | — |

## Tier B: needs the human

Each needs a plan in the owning repo's `plan.md`, approved step by step.

| Item | Owner | State |
|---|---|---|
| Cooling-frequency sweep, steps F2 to F10 (about 28 000 core-h without D2) | dynamite | Plan approved 2026-12-16, F1 done. **F2 (local tests) waits for the human's go-ahead.** |
| Hole refill at L = 13, then L = 17 (Q2) | dynamite | no plan yet; depends on the tier A pilot |
| Refill against W and η (Q2) | dynamite | no plan yet |
| Bias-free chain, 10+ cycles, no-reset tail, fine steps near T and 2T (Q4, Q5) | dynamite | no plan yet |
| Size scaling of the hole, L = 13, 15, 17 | dynamite | no plan yet |
| Cycle-length sweep (Q1) | dynamite | no plan yet |
| Density matrix at L = 10 and above (cluster `test` partition) | density matrix | to be reported in E000 |

## Needs the human now

1. Confirm or edit `program.md`, above all the tier A standing approval (local runs and analysis without asking
   each time).
2. Confirm the headline (Obsidian `Todo.md` §0): the cooling limit (Q5) is the question, the hole lifetime (Q2)
   is the mechanism.
