# E073 (dynamite): can the click-record chain of E069 §8 run on the code as it stands, and what does it cost?

Information for the human's choice of the next tier B run, not a plan. Sources: reading `dynamite_simulation.py`, `run_single_job.py`, `submit_jobs.py`, `scripts/chunk_sweep.sh`, `scripts/cycle_chain.sh`; `BENCHMARKS.md`; one local Docker test at L = 9. Nothing touched on the cluster or in the four core files.

The chain as specified: L = 17, seeds 313, 316, 311, 318, 312, 315; W = 0 and 10; 4.0 MHz (Ω = 2.828); 10 cycles of 200 μs, each ending with an X measurement and a reset to −X; 100 Haar trajectories per seed and W. That is 6 × 2 × 100 = 1 200 trajectories, × 10 cycles = **12 000 pairs, 1.2 M steps** at dt = 2.

## 1. Records: yes, already in the output of default/chunk mode

One h5 per (seed, init) per cycle, `results/<job>/r{rs}_i{is}.h5`, with 101 time points per dataset:
- `NV energy`: ⟨σx⟩ = E_NV/(Ω/√2), so P(+) = (1 + E_NV(T)/(Ω/√2))/2.
- The three bath terms: `P1 onsite energy` (absent at W = 0, where `onsite_enabled: false`), `P1-P1 ZZ`, `P1-P1 flip-flop`. Also `P1-P1 energy`, `NV-P1 energy`, `total energy`, `times`.

**The reset outcome is stored, so no rebuild is needed.** File attributes on every reloaded cycle:
- `reset_outcome` ('+X'/'−X')
- `reset_prob_X` (the Born p, read from the loaded state)
- `reset_seed_entropy`, `reset_seed_policy`, `cycle_index`
- `reset_weight`, `reset_weight_factor`, `reset_epsilon`

Code: `_write_reset_weight_attrs` and `_write_reset_seed_attrs` in `dynamite_simulation.py`.

Check on existing data: in all 12 000 sweep files of E066/E070 (block B, Od = Oc), the outcome rebuilt as in E039/E070 equals the stored `reset_outcome` in 12 000 of 12 000. The rebuilt p equals `reset_prob_X` to 2.5e-13. The E070 labels are exact.

**Mode matters.** Batch-init-states mode (`--batch-init-states`, used by every July GPU production run) writes only the average over initial states. That is the "worthless" case of E069 §8. The chain must run in default or chunk mode (`sampling.pairs_per_task`), as the sweep and traj_conv did.

## 2. Independent draws: yes, from the config alone

The existing keys, production-proven (the eps_pilot chains of 2026-08 used them: 4 arms × 4 chained cycles, 3 200 pairs):
- `simulation.reset_seed_policy: per_trajectory` gives the draw entropy `[realization_seed, init_state_seed, cycle_index]`, passed to `default_rng` as a SeedSequence (`resolve_reset_seed`, `dynamite_simulation.py:562`). This makes the draws independent between trajectories (init seed) and between seeds (realization seed).
- `simulation.cycle_index: k`, distinct per cycle (k = 2 … 10 for the nine resets). This makes them independent between cycles. It replaces the legacy `reset_seed_offset`, and the reused draw of N6 cannot occur.
- **Between W:** the same (rs, is, k) at W = 0 and W = 10 would get the same uniform. Two config-only fixes:
  - (a) a different init range per W, e.g. `init_state_seed: 14` at W = 0 and `init_state_seed: 1014` at W = 10. The Haar states then differ too.
  - (b) a different cycle_index set per W, e.g. k at W = 0 and 100 + k at W = 10. `cycle_index` only has to be a non-negative int.
- **Importance sampling must be off:** leave the key `simulation.reset_sampling_epsilon` out entirely.
  - With ε > 0 the outcomes are drawn from the mixed proposal, not the Born rule, and C would need the weights.
  - With the key present, even at 0.0, the chain becomes "IS-aware" and requires a weight sidecar for every loaded state. Those are written anyway, but there is no reason to opt in.
- **No change to any of the four files is needed.**
- **Trap:** the default policy is still `legacy` (offset 0). Every cycle config from cycle 2 on must carry the two keys, or the chain reproduces N6/K18. `submit_jobs.py` prints the policy and cycle_index at submit (line 707). `run_single_job.py` prints the entropy of the first trajectory ("Reset-seed policy: per_trajectory (entropy … [313, 14, 2])"), which is a cheap check in the first log.

## 3. Chaining: yes, with the existing driver; disk is small; dropping states is manual

- **Driver:** `scripts/cycle_chain.sh`, with one controller per independent chain (`cycle_chain_controller.sbatch`), runs `chunk_sweep.sh` per cycle. It checks completeness on disk (h5 present, no `.ckpt`, and the `.psi.vec` when `save_final_state`), reruns only missing chunks, and advances only on a clean cycle. It was used for the eps_pilot (3 200/3 200 pairs, zero failures).
- **Configs:** seeds are `point_seed + r_idx`, so they are contiguous. Six non-contiguous seeds mean one config per seed and W per cycle: 6 × 2 × 10 = **120 configs** (generated, as for the sweep), i.e. 12 chains of 10. The alternative is seeds 311–318 (8 seeds, 2 configs per cycle, 20 configs), which adds 314 (Shift) and 317 at +33 % cost.
- **Disk:** one state is 2.1 MB at L = 17 (a `.psi.vec` of 2¹⁷ complex128, plus `.metadata` and `.weight.json`; measured 1.0 GB per 500 states). Per cycle, 1 200 × 2.1 MB = 2.5 GB. Cycles 1–9 save states (cycle 10 needs `save_final_state: false`), so **≈ 23 GB if nothing is dropped**. The h5 records take ≈ 20 KB each, 0.24 GB in all.
- **Dropping intermediate states:** no tool does it. Deleting cycle k's states once cycle k + 1 is complete is safe for the physics, but `chunk_sweep.sh` would then see cycle k as incomplete. A controller relaunched with the full config list (the walltime handoff does exactly that) would rerun cycle k. The rerun would reproduce the same states deterministically, but at ≈ 360 core-h per cycle. So either keep all 23 GB, which is easier and well inside netscratch for a run of one to two days, or delete by hand and relaunch with the remaining configs only. Netscratch purges after 90 days, so download promptly.

## 4. Cost (BENCHMARKS.md, packed-node numbers)

| basis | s/step effective | core-h for 1.2 M steps |
|---|---|---|
| Freq sweep block A (cycle 1, 12 000 pairs, 3 500 core-h) | ≈ 10.5 | **≈ 3 500** |
| Freq sweep blocks B + C (reloaded + reset, 72 000 pairs, 21 500 core-h) | ≈ 10.7 | **≈ 3 600** |
| Packed traj_conv rule (16.7–33.5 s/step, budget 25) | 25 | ≈ 8 300 |
| Theorist (13–25 s/step) | 13–25 | 4 000–8 000 |

- **Best estimate: ≈ 3 600 core-h**, with 8 300 as the bad-packing ceiling. That is at or below the low end of the Theorist's 4–8 thousand. W = 0 runs about 0.8× W = 10 per step (lower ‖H‖), which is not counted here.
- **Partition and sizing** as the sweep: `serial_requeue,sapphire,shared`, chunk 5 pairs/task, `time_minutes: 360`, `est_s_per_step: 33`, `mem_mb: 2048` (MaxRSS 1.28 GB). Blocks A/B ran with a median of 85 min per task of 5 pairs, p90 135, max 190–211 (59 % of 360). About 12 % of tasks on `serial_requeue` are preempted and resume from 25-step checkpoints.
- **Wall time:** the chain is serial in the cycles. Per cycle, 12 configs × 100 pairs = 240 tasks of 5 pairs, which start almost at once at this size. The slowest task is 3–3.5 h, plus a rerun round now and then, so **≈ 3–4 h per cycle, 30–40 h for ten**. With 2 pairs per task (600 tasks per cycle) the tail drops to about 1.5 h per cycle, **15–25 h in all**, for the same core-hours. The 120 configs run as 12 parallel controllers.
- **GPU: not usable today as specified.**
  - The only GPU mode benchmarked at L = 17 is batch mode, which averages over trajectories and voids the run.
  - Default or chunk mode on GPU has never run at L = 17. Each pair would pay ≈ 30 s of GPU setup against ≈ 18 s of stepping (5.5–6.5 step/s on H100/H200), so ≈ 1 min per pair, ≈ 200 GPU-h for 12 000 pairs.
  - The GPU working directory (`MBC_dynamite_gpu/` on netscratch, including its `python_libs`) was purged. It would need re-setup and a validation run, which is tier B and not checkable from here.

## 5. Can existing cycle-1 states at 4.0 MHz serve as the start?

- **The draws do not stop it:** cycle 1 has no reset (fresh Haar), and the first draw is set by the cycle-2 config.
- **What is on local disk:**
  - W = 10: `final_state/cool1_pairwise_L17_W10_Oc2.828` (seeds 309–318, inits 14–63), with the per-trajectory cycle-1 records in `results/` (full time series).
  - W = 0: `final_state/cycle1_state_L17_W0_Omega2.828` (309–318, inits 14–63). Its per-trajectory cycle-1 records (σx and bath terms at T) are not on local disk and may be on the cluster.
  - July `prod_cooling` (GPU batch: no per-trajectory states kept; GPU directory purged) and the traj_conv states (August, CPU directory purged 2026-11-02) are gone.
- **The trajectory count stops it:** 50 inits are on disk and 100 are asked for, so cycle 1 must run for inits 64–113 anyway. Reuse would save 600 of 12 000 pairs (5 %, ≈ 180 core-h). The cost would be uploading 1.2 GB of states, a cycle 1 of mixed provenance, and finding the W = 0 records. Option (a) of item 2 (a new init range at W = 10) rules reuse out at W = 10. **Recommendation: rerun cycle 1 whole.**

## 6. Local test, L = 9 (done)

Configs: `sim_configs/e073/local_e073_chain_L9_W10_c{1,2,3}.yaml`. Seed 313, W = 10, 4.0 MHz, 4 trajectories (inits 14–17), chunk mode. Cycle 1 is fresh Haar; cycles 2 and 3 load the previous states with `reset_seed_policy: per_trajectory` and `cycle_index: 2, 3`. All three ran in Docker with 0 failures; 12 h5 files, 8 states.
- In all 8 resets, the outcome rebuilt from `default_rng(reset_seed_entropy).random() < p`, with p from the previous cycle's E_NV(T), equals `reset_outcome`.
- p equals `reset_prob_X` to float precision, and `reset_seed_entropy` = [313, i, k] with k = 2, 3. The draws differ between cycles: for init 14, u = 0.954 at reset 2 and 0.977 at reset 3.
- ⟨σx⟩ per trajectory comes straight from `NV energy`, and E_NV(0) = −Ω/√2 in every cycle.

Local outputs (`results/local_e073_*`, `final_state/local_e073_*`) are not committed.

## What would make the run worthless as specified

1. Batch-init-states mode, or any GPU production path as it stands: averages only.
2. A cycle config without `reset_seed_policy: per_trajectory` and a distinct `cycle_index`: the default is legacy, which brings back N6/K18.
3. W = 0 and W = 10 with the same init range and the same cycle_index set: identical draws in the two arms. This is not a bias, but the arms are then not independent.
4. `reset_sampling_epsilon` set above 0 without weighting C.
5. Not fatal, but expensive: deleting intermediate states and then relaunching a controller with the full config list reruns those cycles.
