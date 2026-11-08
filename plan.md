# Plan: seed 326 with P1–P1 bonds (3,13) and (5,6) switched off, L=17, all 5 Omegas, t = 200 μs

(Previous plan — r313 NV-12 zeroed-coupling run — Steps 1–7 complete, Step 8 (local comparison vs
baseline) still open; see git history of this file, last at 02a5e8c.)

## Goal

Re-run Hamiltonian seed **326** of `prod_L17_pairwise_t200_Omega<X>` with two P1–P1 couplings set to
**zero** — spins **13–3** and **5–6** (both `Jzz` and `Jpm`, symmetric) — everything else identical
(same geometry, same 50 Haar init states seed 14+, same t grid [0, 100, 200] μs). Record pairwise
bond energies (`observables.pairwise: true`: `pairwise/P1-P1/{ZZ,pm}` (120, 3),
`pairwise/NV-P1/ZZ` (16, 3)). Compare with existing local baseline
`results/prod_L17_pairwise_t200_Omega<X>/r326_i*.h5` (50 files each).

Spin labels = matrix indices (NV = 0), same as bond-graph plots in
`notebooks/analysis/thermalization_and_isolated_spins.ipynb`.

## Design

- **No code change.** Reuse `hamiltonian.zero_couplings` (commits 6f91fce, a60209a):
  `zero_couplings: [[3, 13], [5, 6]]`. H and all observables use the new couplings →
  `pairwise/P1-P1` rows (3,13) and (5,6) ≡ 0 (both ZZ and pm, via `_ZeroObservable`);
  `P1-P1 energy`/`ZZ`/`flip-flop`/`total energy` exclude the two bonds. File attr
  `zero_couplings = [[3,13],[5,6]]`.
- First production use of the **P1–P1** branch of the zeroed-observable path
  (`dynamite_simulation.py:1146-1152`; r313 only exercised NV–P1) and of a **multi-pair** list →
  covered by the cluster test in Step 5.
- **Configs:** `sim_configs/zeroJ_L17_r326_P1/zeroJ_r326_3-13_5-6_t200_Omega<X>.yaml`,
  X ∈ {0.707, 1.414, 2.828, 4.243, 7.071}, copied from the r313 zeroJ configs with
  `point_seed: 326` and new `zero_couplings`; chunk mode `pairs_per_task: 3` → 17 tasks per Omega.
  Plus `test_zeroJ_r326_3-13_5-6_t200_Omega2.828.yaml` (`test` partition, 1 init state, 1 pair).
  Job names `zeroJ_r326_3-13_5-6_t200_Omega<X>`.

## Resource estimate

- r313 zeroJ test: 6.5–6.8 min/pair (191 s/step), MaxRSS 2.56 GB. Keep r313 sizing:
  `est_s_per_step: 430`, chunk est 3 × (2 × 430 + 10) s = **43.5 min** = 72% of
  `time_minutes: 60`; `mem_mb: 4096`; `serial_requeue`.
- Total: 5 × 17 = **85 tasks, ~50 core-hours**; wall ~45–60 min once running. Preempted chunks
  rerun via `scripts/chunk_sweep_controller.sbatch` (as r313).

## Steps

### Step 1: Configs (local)
- [x] 5 production configs + 1 test config; commit

### Step 2: Local test — skipped (user, 2026-11-06: rely on Step 5 cluster test, as r313)

### Step 3: Dry run
- [x] `--dry-run` all 5 + test: 17 chunks (last 2 pairs), array 0-16, 60 min, 4096 MB, serial_requeue,
      est 43.5 min/chunk (72%); test: 1 chunk, `test` partition, est 14.5 min

### Step 4: Push + pull on cluster
- [x] `git push`; `ssh harvard`, `cd $SCRATCH/MBC_dynamite && git pull` (cluster at 30a8932, clean tree,
      no prior r326 zeroJ results/logs)

### Step 5: Cluster test + submit
- [x] Test job 58395735 (Omega 2.828, `test` partition, r326_i14): 3.6 min/pair, MaxRSS 2.53 GB.
      Rows (3,13), (5,6) ≡ 0 (ZZ and pm); other t=0 pair obs bit-identical to baseline; t=0
      P1-P1/total energy shift = removed bonds to 4e-14; t>0 pairs differ (max 0.31); total energy
      ptp 1.1e-13 (-2.0501 vs baseline -2.0814); attr `[[3,13],[5,6]]`. Downloaded locally.
- [x] `squeue -u cheliu` (empty); per Omega: `sbatch -D $SCRATCH/MBC_dynamite --export=ALL,CFG=<cfg> scripts/chunk_sweep_controller.sbatch`
      → controllers 58396562/80/85, 58396600/02 (Omega 0.707…7.071), 2026-11-06 ~16:10

### Step 6: Monitor
- [x] All 5 sweeps 50/50 pairs, controllers exit 0 (done 20:54–20:59, 2026-11-06); `.err` empty

### Step 7: Download (promptly — netscratch purge)
- [x] `rsync` `results/zeroJ_r326_3-13_5-6_t200_Omega<X>/` + `log/` → local (md5 match); controller logs →
      `log/chain_zeroJ_r326/`. All 250: zeroed rows ≡ 0, attr, times, t=0 = baseline minus bonds (≤1.5e-13),
      total energy ptp ≤ 5.7e-13

### Step 8: Process (local)
- [x] `notebooks/analysis/thermalization_and_isolated_spins.ipynb`: zeroJ plot functions take the seed
      (`ZJ_RUNS`); seed-326 section with the same plots as seed 313 (C vs J, bond graph, thermal lines,
      global vs t, single-Omega presentation plot)
