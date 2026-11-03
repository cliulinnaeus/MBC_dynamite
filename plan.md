# Plan: Long-time (100, 200, 300 μs) pairwise re-run, L=17, 5 Omegas × 200 Hamiltonians

## Goal

Existing `prod_L17_pairwise_Omega{0.707,1.414,2.828,4.243,7.071}` runs stop at t=20 μs — not long
enough to see all bonds thermalize. Re-run the **same Hamiltonians and same init states** to
t=200 μs and t=300 μs (user, 2026-11-02: 400 μs too costly); grid also gives t=100 μs for free, saving pairwise energy for every bond.

## Findings (2026-11-02)

- **Cluster `MBC_dynamite/` purged** (netscratch 90-day policy): 535 empty dirs, 0 files. No code,
  sif, python_libs, logs, or results. `MBC_dynamite_gpu/` intact.
- **branch-b is a strict superset of main** (195 commits ahead, 0 behind) → main fast-forwards to it.
  Only local conflict: `plan.md` (handled by stashing this file across the ff).
- **branch-b CPU speedups** (BENCHMARKS.md on branch-b):
  - `hpc.use_shell: false` + `hpc.prune_zeros: true` → ~2.9× faster per step than shell mode
    (6.8 vs 19.7 s/step, L=17, dt=2, W=10). Memory ~1.25 GB plateau (vs ~150 MB shell).
  - `hpc.slepc_args: ['-mfn_max_it', '10000']` — **required for our dt=200 step**. Krylov budget
    scales with ‖H‖·dt; L=12 log grid already died at a 46.8 μs step without it. main has no such
    option → current main code would very likely crash with `MaxIterationsError`.
  - batch-init-states mode has checkpoint/resume (timeouts recoverable).
- **Compatibility:** branch-b keeps the `pairwise/NV-P1`, `pairwise/P1-P1` h5 layout and
  `load_batched_results_from_directory`; legacy `total_time` + `dt` configs still supported.
  Onsite disorder is opt-in (absent in our configs → same H as before).

## Design

- Configs copied from originals, with: `total_time: 300.0`, `dt: 100.0` → `times = [0, 100, 200, 300]`
  (no explicit-times option in time_grid; t=100 adds one measurement, no extra evolve).
- Same `point_seed: 309`, `n_realizations: 200`, `init_state_seed: 14`, `n_init_states: 50`, Haar.
- `observables.pairwise: true` → all 16 NV-P1 + 120 P1-P1 bonds (ZZ + flip-flop).
- `hpc`: `use_shell: false`, `prune_zeros: true`, `slepc_args: ['-mfn_max_it', '10000']`,
  `mem_mb: 3072`, `time_minutes` from pilot.
- `--batch-init-states`: 200 tasks per Omega → `r<seed>.h5`, init-averaged, as notebook expects.
- Job names `prod_L17_pairwise_t300_Omega<X>`.

## Resource estimate (pilot confirms)

- Old main, shell, W=0, t=200/dt=2, pairwise: 14.4 min per init → ~4.3 s per μs evolved.
- noshell+prune ≈ 2.9× faster → ~1.5 s/μs → **~7.5 min per init at t=300** → ~6 h per task (50 inits),
  uncontended. Packing contention for 1000 concurrent noshell tasks: 1.5–2.5× → **9–15 h per task**.
- **Total ≈ 6–15k core-hours.** Provisional `time_minutes: 2160` (36 h). Memory 3072 MB/task.
- `time_minutes`: from pilot × contention × margin; if > shared max, rely on checkpoint resume or
  split (will ask).
- (GPU alternative, not planned: BENCHMARKS show ~100× per-step speedup at L=17 → ~1 GPU-min per init.)

## Steps

### Step 1: Code + configs (local)
- [x] Stash `plan.md`, fast-forward `main` to `origin/branch-b`, restore `plan.md`
- [x] Create 5 prod configs `sim_configs/prod_L17_pairwise_t300_Omega<X>.yaml`
- [x] Create `sim_configs/pilot_L17_pairwise_t300_Omega0.707.yaml` (seed 309, 2 inits, 180 min)
- [x] Dry run all 6 (`--batch-init-states --dry-run`); inspect SLURM scripts
- [x] Commit configs, push main
- [x] Switch grid to t=300 (dt=100), rename configs t400 → t300, dry run, commit, push

### Step 2: Rebuild cluster env
- [x] Verify `MBC_dynamite_gpu/` has a working CPU `dynamite.sif` + `python_libs/` (read only)
      → `dynamite.sif` 201 MB (Aug 17), `python_libs/` 95 MB (numpy 1.26.4, h5py, tqdm, yaml)
- [x] `find MBC_dynamite -type d -empty -delete` (dir holds 0 files), `git clone` main into it
- [x] Copy `dynamite.sif` + `python_libs/` from `MBC_dynamite_gpu/` (no re-pull → same image as
      branch-b's validated CPU runs; nothing in `MBC_dynamite_gpu/` modified)
      → done 2026-11-02: cloned at e7726a7; sif + python_libs byte-identical to GPU dir copies

### Step 3: Cluster pilot (no local test, per your instruction)
- [ ] Submit pilot; download h5 + log; check `times=[0,100,200,300]`, all pairwise keys, ⟨H⟩ conserved,
      `.err` clean, STEP TIMING per-init cost
- [ ] Set `time_minutes` in prod configs; report estimate; commit, push, pull

### Step 4: Submit production
- [ ] `squeue -u cheliu`; submit 5 configs with `--batch-init-states`

### Step 5: Monitor
- [ ] `squeue`, `.err`; resubmit timeouts (checkpoint resume)

### Step 6: Download promptly (purge risk)
- [ ] `scp -r harvard:/n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite/results/prod_L17_pairwise_t300_Omega<X> results/`

### Step 7: Process (local)
- [ ] Add t=300 datasets to the Jzz-vs-pairwise notebook
