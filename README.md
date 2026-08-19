# NV-P1 Spin System Simulation

Exact diagonalization simulation of NV center coupled to P1 bath spins in diamond using the [dynamite](https://dynamite.readthedocs.io/) library.

## Overview

This package provides:
- **`dynamite_simulation.py`**: Core simulation classes (`Simulation`, `BatchSimulation`) and functions
- **`submit_jobs.py`**: SLURM job submission for HPC clusters
- **`run_single_job.py`**: Single job executor for cluster array tasks
- **`process_results.py`**: Post-processing utilities for aggregating results

## Requirements

The simulation requires the `dynamite` library, which is available via Docker/Singularity:
- **Local**: Docker with `gdmeyer/dynamite` image
- **Cluster**: Singularity with `docker://gdmeyer/dynamite`

## Configuration

Create a YAML configuration file based on `sim_configs/config_template.yaml`:

```yaml
physical:
  N_p1: 16              # Number of P1 centers
  Omega: 0.1            # NV driving field (MHz)
  number_density_ppm: 100
  d_min: 1.0e-9         # Minimum spin separation (m)

prunning:
  dimer_cutoff_ratio: 1.33
  include_single_cutoff: null
  truncate_ensemble: null

sampling:
  n_realizations: 10    # Number of disorder realizations
  n_init_states: 10     # Number of initial states per realization
  point_seed: 309       # Base seed for point generation
  init_state_seed: 14   # Base seed for initial states
  # pairs_per_task: 4   # Chunk mode: pairs run serially per SLURM task
                        # (CLI --chunk-size overrides; see CHUNK_MODE.md)

simulation:
  total_time: 20.0      # Total time (μs)
  dt: 0.02              # Time step (μs)
  # NV-reset seeding, only used when input.use_saved_state is true:
  # reset_seed_policy: legacy   # legacy (default) | per_trajectory
  # reset_seed_offset: 0        # legacy only: per-cycle salt
  # cycle_index: 1              # per_trajectory only: required, distinct per cycle

observables:
  pairwise: false       # If true, save per-pair energy for every spin pair

output:
  output_dir: "./results"
  output_filename: "simulation_results.h5"

hpc:
  job_name: "nv_p1_sim"
  partition: "shared"
  # Time: use time_minutes OR hours
  time_minutes: 240     # Time in minutes (e.g., 30, 90, 240)
  # hours: 4            # Alternative: time in hours
  # Memory: use mem_mb OR mem_gb
  mem_mb: 8192          # Memory in MB (e.g., 500, 2048)
  # mem_gb: 8           # Alternative: memory in GB
  email: null           # Optional email for notifications
  # Chunk-mode knobs (see CHUNK_MODE.md):
  # est_s_per_step: 11.0      # per-pair wall estimate, drives the sizing report
  # est_setup_s: 3
  # chunk_deadline_frac: 0.92 # stop a chunk at this fraction of time_minutes
  # max_array_size: 10000     # split into several arrays above this
```

## Running Locally

### Test a single job

```bash
python submit_jobs.py sim_configs/config_template.yaml --local 1
```

### Run all jobs locally

```bash
python submit_jobs.py sim_configs/config_template.yaml --local 100
```

This uses Docker internally:
```bash
docker run --rm -v $PWD:/home/dnm gdmeyer/dynamite python run_single_job.py ...
```

### Dry run (generate job file without submitting)

```bash
python submit_jobs.py sim_configs/config_template.yaml --dry-run
```

## Running on HPC Cluster (SLURM)

### One-time setup

Run the initialization script once when you start working on the cluster:

```bash
bash initiate_env.sh
```

This will:
1. Pull the dynamite Docker image and save it as `dynamite.sif`
2. Install Python dependencies (pyyaml, h5py, tqdm) to `python_libs/`

### Submit jobs

Three submission modes are available:

**Default mode** — one SLURM job per (realization, init_state) pair:
```bash
python submit_jobs.py sim_configs/batch_config.yaml
# Total jobs = n_realizations × n_init_states
```

**Batch-init-states mode** — one SLURM job per realization, looping over init states internally:
```bash
python submit_jobs.py sim_configs/batch_config.yaml --batch-init-states
# Total jobs = n_realizations
```

The `--batch-init-states` mode reduces SLURM scheduling overhead by batching all init states into each job. The Hamiltonian is built once per realization and reused across init states. Each job takes longer but total compute is the same. Remember to scale `time_minutes` in the config by approximately `n_init_states` when using this mode.

**Chunk mode** — one SLURM job per *N consecutive pairs*, run serially, one result file per pair:
```bash
python submit_jobs.py sim_configs/batch_config.yaml --chunk-size 4
# Total jobs = ceil(n_realizations × n_init_states / 4)

python submit_jobs.py sim_configs/batch_config.yaml --auto-chunk
# N derived from hpc.time_minutes and the per-pair estimate
```

Use this when default mode would create too many tasks. At 150 realizations × 500 init states, default mode wants 75,000 array tasks — past SLURM's `MaxArraySize` (~10,001) — and each task is only ~16 minutes of work. `--chunk-size 4` gives 18,750 tasks of ~4 × 16 min, submitted as two arrays automatically.

Output filenames are identical to default mode, so `process_results.py` needs no changes and a re-run skips pairs whose `.h5` already exists. See [CHUNK_MODE.md](CHUNK_MODE.md) for sizing, the walltime guard, the sweeper, and the verification trail.

All modes support `--dry-run` and `--local N`:
```bash
python submit_jobs.py sim_configs/batch_config.yaml --batch-init-states --dry-run
python submit_jobs.py sim_configs/batch_config.yaml --batch-init-states --local 1
python submit_jobs.py sim_configs/batch_config.yaml --chunk-size 4 --local 1   # runs one whole chunk
```

`--chunk-size` and `--batch-init-states` are mutually exclusive: batch mode already loops init states, and it averages them into one file instead of keeping them separate.

### Output structure

Results are saved to `{output_dir}/{job_name}/`:

**Default mode and chunk mode** (identical layout — chunk mode only changes how pairs are grouped into SLURM tasks):
```
results/nv_p1_sim/
├── r309_i14.h5       # One file per (realization, init_state)
├── r309_i15.h5
├── r310_i14.h5
└── ...
```

**Batch-init-states mode:**
```
results/nv_p1_sim/
├── r309.h5           # One file per realization (averaged over init states)
├── r310.h5
└── ...
```

Each HDF5 file contains:
- `times`: Time array (1D)
- `NV energy`, `NV-P1 energy`, `P1-P1 ZZ`, `P1-P1 flip-flop`, `P1-P1 energy`, `total energy`: Observable arrays (1D)
- Attributes: `realization_seed`, `L`, `dt` (and `init_state_seed` in default mode, `n_init_states`/`batched_init_states` in batch mode)

When `observables.pairwise: true` is set in the config, the file also contains per-pair energy matrices under a `pairwise/` group:

```
pairwise/
├── NV-P1/
│   ├── ZZ          [n_nv_p1_pairs, n_time_points]   # e.g. [16, 101] for L=17
│   └── pairs attr  [[0,1], [0,2], ...]              # row index → spin pair (i,j)
└── P1-P1/
    ├── ZZ          [n_p1_p1_pairs, n_time_points]   # e.g. [120, 101] for L=17
    ├── pm          [n_p1_p1_pairs, n_time_points]
    ├── pairs_ZZ    [[1,2], [1,3], ...]
    └── pairs_pm    [[1,2], [1,3], ...]
```

Each row of a matrix is the energy time trace for one pair. The `pairs` attributes map row indices to spin indices `(i, j)`.

### Monitor jobs

```bash
squeue -u $USER
```

### Check logs

```bash
ls log/{job_name}/
tail -f log/{job_name}/*.out
```

## Post-Processing Results

### Process and average results

```bash
python process_results.py results/MBC_batch_check processed_results
```

The post-processor **auto-detects** the file format based on naming patterns:
- `r{seed}_i{seed}.h5` → default mode (averages over init states, then realizations)
- `r{seed}.h5` → batch-init-states mode (skips init-state averaging, averages over realizations only)

Both formats produce the same final output: `processed_results/{batch_name}_averaged.h5`.

### Using in Python

```python
from process_results import process_batch_results

# Run full pipeline (auto-detects format)
init_averaged, fully_averaged = process_batch_results(
    "results/MBC_batch_check",
    save_dir="processed_results"
)

# Access results
times = fully_averaged["times"]
total_energy = fully_averaged["total energy"]
```

### Individual functions

```python
from process_results import (
    load_results_from_directory,          # Default mode files
    load_batched_results_from_directory,  # Batch-init-states mode files
    average_over_init_states,
    average_over_realizations,
)

# Default mode
results = load_results_from_directory("results/MBC_batch_check")
init_avg = average_over_init_states(results)
full_avg = average_over_realizations(init_avg, save_path="output.h5")

# Batch-init-states mode (already averaged over init states)
init_avg = load_batched_results_from_directory("results/MBC_batch_check")
full_avg = average_over_realizations(init_avg, save_path="output.h5")
```

## File Structure

```
MBC_dynamite/
├── dynamite_simulation.py   # Core simulation module
├── submit_jobs.py           # SLURM job submission
├── run_single_job.py        # Single job executor (default / batch / chunk modes)
├── process_results.py       # Post-processing utilities
├── CHUNK_MODE.md            # Chunked submission: sizing, guard, sweeper
├── PRUNE_ZEROS.md           # hpc.prune_zeros background
├── BENCHMARKS.md            # Measured step rates, RAM, walltime per config
├── sim_configs/
│   ├── config_template.yaml
│   └── batch_config_template.yaml
├── scripts/
│   ├── chunk_sweep.sh                 # Chunked sweep: submit + resubmit until clean
│   ├── chunk_sweep_controller.sbatch  # Unattended host for the above
│   └── cool_chain.sh                  # Serial cooling-cycle chain driver
├── tests/                    # Correctness checks (see CHUNK_MODE.md)
├── results/                  # Raw simulation output
├── processed_results/        # Averaged results
├── jobs/                     # Generated SLURM scripts
└── log/                      # SLURM logs
```

## Typical Workflow

1. **Configure**: Edit `sim_configs/my_config.yaml`
2. **Test locally**: `python submit_jobs.py my_config.yaml --local 1` (add `--batch-init-states` or `--chunk-size N` to exercise that mode)
3. **Dry run**: `python submit_jobs.py my_config.yaml --dry-run` — for chunk mode this also prints the sizing report and the array slices
4. **Submit**: `python submit_jobs.py my_config.yaml` (or `--batch-init-states`, or `--chunk-size N`)
5. **Monitor**: `squeue -u $USER`
6. **Process**: `python process_results.py results/my_job processed_results` (auto-detects format)

For a large chunked sweep, replace steps 4–5 with the sweeper, which resubmits incomplete chunks until the sweep is clean:

```bash
sbatch --export=ALL,CFG=sim_configs/my_config.yaml scripts/chunk_sweep_controller.sbatch
```
