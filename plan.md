# Plan: Add `--batch-init-states` Mode to Pipeline

## Problem
Currently each SLURM job runs **one realization × one init state**. With `n_realizations=10, n_init_states=10`, that's 100 SLURM jobs — excessive scheduling overhead for large runs.

## Goal
Add an **opt-in** `--batch-init-states` flag. When enabled, each SLURM job runs **one position realization × all init states** in a loop. The existing per-job mode remains the default.

| Mode | Jobs submitted | Job maps to |
|------|---------------|-------------|
| Default (current) | `n_realizations × n_init_states` | `(realization_seed, init_state_seed)` |
| `--batch-init-states` | `n_realizations` | `realization_seed` (loops init states internally) |

## Key Design Decisions
- **Flag-based**: `--batch-init-states` on `submit_jobs.py` → passes flag to `run_single_job.py` via SLURM script.
- **Reuse Hamiltonian**: In batch mode, H is built once per job and reused for all init states.
- **Output format**: Batch mode saves `r{seed}.h5` (init-state-averaged). Default mode keeps `r{seed}_i{seed}.h5`.
- **Post-processing**: `process_results.py` auto-detects file naming to handle both formats.

## Files to Modify

### Step 1: `dynamite_simulation.py` — Add new methods to `BatchSimulation`
- [x] Add `build_realization()`: builds points, interaction matrices, Hamiltonian — no init state.
- [x] Add `simulate_over_init_states()`: loops over init states, evolves each, averages results, stores averaged results.
- [x] Add `save_realization()`: saves averaged results to `r{seed}.h5`.
- [x] Existing `build_single()` / `simulate_single()` / `save_single()` remain unchanged.

### Step 2: `run_single_job.py` — Add batch-init-states path
- [x] Add `--batch-init-states` CLI flag.
- [x] Add `job_index_to_realization_seed()`: maps job_index → realization_seed only.
- [x] Add `get_output_path_batched()`: returns `r{realization_seed}.h5`.
- [x] In `main()`, branch on the flag: if set, use new build/simulate/save methods; else use existing flow.

### Step 3: `submit_jobs.py` — Add `--batch-init-states` flag
- [x] Add `--batch-init-states` CLI flag.
- [x] Add `generate_realization_list()`: returns list of realization seeds only.
- [x] In `create_slurm_jobfile()`: if flag set, array size = `n_realizations`, pass `--batch-init-states` to `run_single_job.py`.
- [x] In `run_local()`: if flag set, use realization-only job indices.
- [x] Update `print_job_summary()` to show mode.

### Step 4: `process_results.py` — Auto-detect format
- [x] Add `detect_result_format()` to auto-detect file naming pattern.
- [x] Add `load_batched_results_from_directory()` for `r{seed}.h5` files.
- [x] `process_batch_results()` detects format and adjusts pipeline accordingly.

## Resource Impact
- Batch mode: each job runs `n_init_states` simulations → time ≈ `n_init_states ×` single-job time.
- Memory unchanged (one state at a time).
- HPC `time_minutes` should be scaled accordingly when using batch mode.
