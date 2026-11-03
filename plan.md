# Plan: Long-time (100, 200 μs) pairwise re-run, L=17, 5 Omegas × 200 Hamiltonians

## Goal

Existing `prod_L17_pairwise_Omega{0.707,1.414,2.828,4.243,7.071}` runs stop at t=20 μs — not long
enough to see all bonds thermalize. Re-run the **same Hamiltonians and same init states** to
t=200 μs, saving pairwise energy for every bond. (History: 400 μs → 300 μs → 200 μs, user,
2026-11-02, for cost.) Grid also gives t=100 μs for free.

## Findings (2026-11-02)

- Cluster `MBC_dynamite/` was purged by netscratch's 90-day policy → rebuilt (clone + sif +
  python_libs copied byte-identical from `MBC_dynamite_gpu/`).
- main fast-forwarded to branch-b: noshell + `prune_zeros` CPU speedup, `hpc.slepc_args`, chunk mode.
- **Pilot** (`pilot_L17_pairwise_t300_Omega0.707`, job 57191248, test partition, r309 × 2 inits):
  226 s per 100 μs step (11.3 min/init for 300 μs), MaxRSS 2.58 GB, ⟨H⟩ ptp 5.9e-14,
  `times=[0,100,200,300]`, all 136 bonds saved, `NV energy[0]` identical to old t=20 run.
- **Spectral width** (scipy, first 46 seeds): Krylov cost ∝ width·t. Omega 0.707→7.071 adds only
  7–13%; seed-to-seed spread dominates: median 0.8×, p90 1.3×, max 1.9× of pilot seed r309.
- Queues: serial_requeue ~40.6k idle CPUs; shared ~1.25k; yao 32; gpu_requeue 2.5k pending.

## Design

- Grid `total_time: 200.0`, `dt: 100.0` → `times = [0, 100, 200]`.
- Same seeds (`point_seed: 309` ×200, `init_state_seed: 14` ×50, Haar), `pairwise: true`.
- **CPU chunk mode on `serial_requeue`**: 10,000 pairs per Omega, `pairs_per_task: 6`
  → 1,667 tasks per Omega, 8,335 total. `time_minutes: 120`, `mem_mb: 4096`,
  `est_s_per_step: 430` (p90 width × 1.4 contention) → est chunk 87 min (72% of budget).
- Deadline guard stops a slow chunk cleanly; `scripts/chunk_sweep_controller.sbatch` (on `shared`)
  drives `scripts/chunk_sweep.sh`, which resubmits incomplete chunks from on-disk state.
- Output: one `r<rs>_i<is>.h5` per pair → average over init states locally.
- Job names `prod_L17_pairwise_t200_Omega<X>`.

## Estimate

- Per pair: ~6 min median seed, ~10 min p90, ~14 min widest (uncontended), ×~1.4 on busy nodes.
- Per chunk job (6 pairs): typically ~45–60 min, widest seeds ~1.5 h (guard at 110 min).
- Total ≈ 50,000 pairs × ~8 min ≈ **~6.5k core-hours**. With 1–2k concurrent cores → **~3–6 h wall**.

## Steps

### Step A: Code + configs (local) — done
- [x] Fast-forward main to branch-b; t400 → t300 → t200 configs; pilot config
- [x] Pilot run + validation; BENCHMARKS.md row
- [x] Configs → chunk mode on serial_requeue (`prod_L17_pairwise_t200_Omega<X>.yaml`)
- [x] `chunk_sweep.sh`: `ROOT` defaults to its own checkout (was hard-coded GPU dir);
      controller self-resubmit passes `-D "$ROOT"`
- [x] Dry run all 5 (1,667 chunks each, 87 min est)
- [x] Commit (6a4d015 fix sweeper; 233bcea configs; cfa7750 BENCHMARKS), push

### Step B: Cluster prep
- [x] `git pull`; `mkdir -p log/chain`
- [x] `bash scripts/chunk_sweep.sh <cfg> --dry-run` for one config (state report only)

### Step C: Submit (needs approval)
- [x] `squeue -u cheliu`
- [x] For each Omega: `sbatch -D $SCRATCH/MBC_dynamite --export=ALL,CFG=sim_configs/prod_L17_pairwise_t200_Omega<X>.yaml scripts/chunk_sweep_controller.sbatch`

### Step D: Monitor
- [x] Controller logs `log/chain/chunkctl_*.out`, `squeue`, `.err` files, first chunks' per-pair wall
      (2026-11-03: all 5 sweeps 10000/10000; Omega0.707 tasks 153/154 were held with
      `user_env_retrieval_failed_requeued_held` on holy7c24306 → `scontrol release`)

### Step E: Download promptly (purge risk)
- [x] `rsync` `results/prod_L17_pairwise_t200_Omega<X>/` + `log/` → local; controller logs → `log/chain_t200/`

### Step F: Process (local)
- [x] Load cell in `notebooks/analysis/thermalization_and_isolated_spins.ipynb`: stacks raw files into
      `processed_results/prod_L17_pairwise_t200_Omega<X>_stacked.h5` (seed, init, bond, t), plus per-bond couplings
