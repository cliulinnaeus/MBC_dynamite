# Plan: seed 313 with NV–spin-12 coupling switched off, L=17, all 5 Omegas, t = 200 μs

(Previous plan — t=200 μs pairwise production run — is complete; see git history of this file,
last at 3cd4094.)

## Goal

Re-run Hamiltonian seed **313** of `prod_L17_pairwise_t200_Omega<X>` with the NV–P1 coupling
between spin 0 (NV) and spin 12 set to **zero** (both `Jzz[0,12]` and `Jpm[0,12]`, symmetric),
everything else identical (same geometry, same 50 Haar init states, same t grid). Compare with the
existing r313 baseline (`results/prod_L17_pairwise_t200_Omega<X>/r313_i*.h5`, 50 files each, local).

Spin 12 = matrix index 12 (NV = 0), same labelling as the bond-graph plots in
`notebooks/analysis/thermalization_and_isolated_spins.ipynb`.

## Design

- **New config key** `hamiltonian.zero_couplings: [[0, 12]]` — (i, j) spin pairs whose `Jzz`/`Jpm`
  are zeroed (both orders) by `apply_zero_couplings` right after `MakeInteractionMatrices`, at all 4
  J construction sites. **H and all observables use the new coupling** (user, 2026-11-03, reversing
  the earlier original-J choice): `NV-P1 pair (0,12)` ≡ 0 (row kept via `_ZeroObservable`, since
  dynamite cannot build an all-zero operator), `NV-P1 energy`/`total energy` exclude the bond.
  Absent key → no-op. List written to the result-file attr `zero_couplings`.
- **Configs:** `sim_configs/zeroJ_L17_r313_NV12/zeroJ_r313_NV12_t200_Omega<X>.yaml`,
  X ∈ {0.707, 1.414, 2.828, 4.243, 7.071}, copied from the t200 prod configs with
  `n_realizations: 1`, `point_seed: 313`, all 50 init states (seed 14+), **chunk mode**
  `pairs_per_task: 3` → 17 tasks per Omega (user, 2026-11-03: chunk mode).
  Job names `zeroJ_r313_NV12_t200_Omega<X>`.

## Resource estimate

- Pilot r309: 226 s per 100 μs step (BENCHMARKS.md 2026-11-02); `est_s_per_step: 430`
  (p90 seed width × contention, as prod). Chunk est 3 × (2 × 430 + 10) s = **43.5 min**
  = 72% of `time_minutes: 60`. `mem_mb: 4096` (pilot MaxRSS 2.58 GB). `serial_requeue`.
- Total: 5 × 17 = **85 tasks, ~50 core-hours**; wall ~45–60 min once running.
  Preempted/guard-stopped chunks: rerun via `scripts/chunk_sweep_controller.sbatch` (as prod).

## Steps

### Step 1: Code + configs (local) — done
- [x] `zero_couplings` arg in `build_H` + `_resolve_zero_couplings`; 4 call sites; result attr
- [x] `tests/zero_couplings_check.py` (L=4, docker): PASS
- [x] 5 configs; commits

### Step 2: Local test — skipped (user, 2026-11-03: test on cluster `test` partition instead)
- [-] `python submit_jobs.py sim_configs/zeroJ_L17_r313_NV12/zeroJ_r313_NV12_t200_Omega2.828.yaml --local 1`
      (L=17, one chunk = 3 pairs × 2 × 100 μs steps — expect ~30–60 min in docker). Check: every t=0 observable
      (global + pairwise) matches baseline `r313_i{14,15,16}.h5` exactly (same state, original-J ops);
      t=100, 200 differ; `zero_couplings` attr = [[0, 12]]; log shows no `.err` noise.

### Step 3: Dry run
- [x] `--dry-run` all 5 (+ test config); inspect SLURM script (17 chunks, 60 min, 4096 MB, serial_requeue)

### Step 4: Push + pull on cluster
- [x] `git push`; `ssh harvard`, `cd $SCRATCH/MBC_dynamite && git pull`

### Step 5: Submit
- [x] Cluster test `test_zeroJ_r313_NV12_t200_Omega2.828` (job 57482591): 6.5 min/pair, 191 s/step,
      MaxRSS 2.56 GB; t=0 obs bit-identical to baseline r313_i14, t>0 differ, H_new energy ptp 1.9e-13;
      NV-P1 (0,12) bond energy at t=200: -0.044 (zeroJ) vs -1.331 (baseline)
- [x] `squeue -u cheliu`; per Omega: `sbatch -D $SCRATCH/MBC_dynamite --export=ALL,CFG=<cfg> scripts/chunk_sweep_controller.sbatch` → first submission (controllers 57488207/09/10/12/13, arrays 57488562–67) **cancelled** after
      ~1 min, no results: switched observables to the new coupling. Resubmit after re-test.
- [x] Re-test (job 57491422, new-coupling observables): pair (0,12) ≡ 0; t=0 = baseline minus that bond
      (≤2.5e-14); trajectory = previous test (same H) to 2.5e-14; H_new energy ptp 1.4e-13; 6.8 min/pair
- [x] Production resubmitted 2026-11-03: controllers 57495610/12/13/15/70

### Step 6: Monitor
- [x] All 5 sweeps 17/17 chunks, 50/50 pairs, 0 rerun rounds (done 14:26–14:50, 2026-11-03); `.err` only X11 noise

### Step 7: Download (promptly — netscratch purge)
- [x] `rsync` `results/zeroJ_r313_NV12_t200_Omega<X>/` + `log/` → local (md5 match); controller logs → `log/chain_zeroJ/`
      Check all 250: pair (0,12) ≡ 0, attr, times [0,100,200], H_new energy ptp ≤ 1.3e-12

### Step 8: Process (local)
- [ ] Stack 50 inits per Omega (same loader as notebook); compare bond energies vs baseline r313
