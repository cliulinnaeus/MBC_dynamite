# Migration Plan: Notebook to `dynamite` Python Module

## Phase 1: Bootstrap from `scratchBoard.ipynb`
- [x] Read `scratchBoard.ipynb` to understand the existing `dynamite` implementations (specifically `build_H`, `build_energy_ops`, `build_rand_states`, and the evolution loops).
- [x] Create the new main simulation file: `dynamite_simulation.py`.
- [x] Extract the core `dynamite` functions from the notebook into `dynamite_simulation.py`.
- [x] Ensure all configurations (e.g., `set_config_N`) and imports are properly structured at the top of the `.py` file. Add strict type hints and NumPy-style docstrings to the extracted functions.


## Phase 2: Configuration Template
- [x] Read `scratchBoard2.ipynb` to identify all necessary simulation parameters (e.g., $N$, P1 density, physical constants, simulation time, $dt$, seeds, cutoffs, and $\Omega$).
- [x] Create a detailed YAML-based configuration template at `./sim_configs/config_template.yaml`.
- [x] **STOP AND WAIT FOR USER REVIEW:** Do not proceed further until the user has reviewed, edited, and approved the `config_template.yaml` file.

## Phase 3: Wrapper Architecture API & Skeleton
- [x] Define the `Simulation` class that will act as the unified stateful wrapper for the entire pipeline.
- [x] Define `load_sim_config(self, yaml_path: str) -> dict` to parse the YAML file and store config parameters.
- [x] Define `build_simulation(self, sim_config: dict, store_var: bool)`.
    - Coordinates legacy integration (`place_points`, `PickOutEnsemble`) and native `dynamite` Hamiltonian generation.
    - Conditionally stores generated variables in memory based on `store_var` to optimize RAM usage.
- [x] Define lazy-evaluation getter methods: `get_points_lst(self)`, `get_interaction_matrices_lst(self)`, `get_H_lst(self)`, and `get_init_states_lst(self)`.
- [x] Define `print_config(self)` to print all stored simulation variables clearly to the console.
- [x] Define `simulate(self, total_time: float, dt: float, observables_batch: list[list[tuple[Operator, str]]])`.
    - Runs the `dynamite` time evolution. It will utilize the getter methods to load or generate matrices/Hamiltonians safely.
    - **Note:** `observables_batch` is a list of lists, where each sub-list corresponds to a specific realization. 

## Phase 4: HPC Output & Cluster Integration

### Overview
This phase implements cluster job submission infrastructure for running simulations on HPC systems (SLURM).
The key design principle is that each cluster job handles **one realization seed + one init state seed** combination,
allowing embarrassingly parallel execution across the cluster.

### 4.1 New Class: `BatchSimulation` (in `dynamite_simulation.py`)

A lightweight class designed for single-job cluster execution. Unlike `Simulation` which handles multiple
realizations/init states, `BatchSimulation` processes exactly one (realization_seed, init_state_seed) pair.

#### Function Headers

```python
class BatchSimulation:
    """Single-job simulation wrapper for HPC cluster execution."""

    def __init__(self) -> None:
        """Initialize an empty BatchSimulation object."""

    def load_config(self, yaml_path: str) -> dict:
        """Load and parse a YAML configuration file."""

    def build_single(
        self,
        sim_config: dict,
        realization_seed: int,
        init_state_seed: int,
        use_shell: bool = False,
    ) -> None:
        """
        Build simulation for a single (realization_seed, init_state_seed) pair.

        - Generates points using realization_seed
        - Computes interaction matrices (Jpm, Jzz)
        - Builds Hamiltonian H
        - Generates a single initial state using init_state_seed
        """

    def simulate_single(
        self,
        total_time: float,
        dt: float,
        observables: list[tuple[Operator, str]],
    ) -> dict[str, np.ndarray]:
        """
        Run time evolution for the single realization/init_state.

        Returns a dictionary with 'times' and observable arrays.
        """

    def save_single(self, output_path: str) -> None:
        """
        Save simulation results to an HDF5 file.

        File structure: flat datasets (times, observable_1, observable_2, ...)
        Metadata: realization_seed, init_state_seed stored as attributes.
        """

    def get_points(self) -> np.ndarray:
        """Return the spin position array for this realization."""

    def get_interaction_matrices(self) -> tuple[np.ndarray, np.ndarray]:
        """Return (Jpm, Jzz) matrices for this realization."""

    def get_H(self) -> Operator:
        """Return the Hamiltonian for this realization."""

    def get_init_state(self) -> State:
        """Return the single initial state."""
```

### 4.2 New File: `submit_jobs.py`

Script for generating and submitting SLURM job arrays. Each array task runs one (realization_seed, init_state_seed) job.

#### Function Headers

```python
def parse_args() -> argparse.Namespace:
    """
    Parse command-line arguments.

    Arguments:
        config: Path to YAML config file
        --dry-run: Generate job file without submitting
        --local N: Run N jobs locally for testing
    """

def load_config(config_path: str) -> dict:
    """Load YAML configuration file."""

def generate_job_list(config: dict) -> list[tuple[int, int]]:
    """
    Generate list of all (realization_seed, init_state_seed) job pairs.

    Returns list of tuples based on:
        - n_realizations and point_seed_base
        - n_init_states and init_state_seed_base
    """

def create_slurm_jobfile(
    config: dict,
    config_path: str,
    output_dir: str,
) -> tuple[str, int]:
    """
    Create SLURM job array submission script.

    Returns (jobfile_path, total_jobs).
    """

def print_job_summary(config: dict, njobs: int) -> None:
    """Print summary of jobs to be submitted."""

def run_local(config: dict, config_path: str, num_jobs: int) -> None:
    """Run jobs locally for testing (calls run_single_job.py)."""

def main() -> None:
    """Main entry point for job submission."""
```

### 4.3 New File: `run_single_job.py`

Script executed by each SLURM array task. Takes job index and maps it to (realization_seed, init_state_seed).

#### Function Headers

```python
def parse_args() -> argparse.Namespace:
    """
    Parse command-line arguments.

    Arguments:
        config: Path to YAML config file
        job_index: SLURM array task ID (integer)
    """

def job_index_to_seeds(config: dict, job_index: int) -> tuple[int, int]:
    """
    Convert linear job index to (realization_seed, init_state_seed).

    Mapping: job_index = r_idx * n_init_states + s_idx
    Returns (realization_seed, init_state_seed).
    """

def get_output_path(config: dict, realization_seed: int, init_state_seed: int) -> str:
    """
    Generate output file path for this job.

    Format: {output_dir}/{job_name}/r{realization_seed}_i{init_state_seed}.h5
    """

def main() -> None:
    """
    Main entry point for single job execution.

    Steps:
        1. Parse args (config, job_index)
        2. Convert job_index to seeds
        3. Create BatchSimulation instance
        4. Load config, build, simulate, save
    """
```

### 4.4 New File: `initiate_env.sh`

One-time setup script to initialize the Singularity environment on the cluster.

```bash
# Run once when starting work on the cluster:
bash initiate_env.sh
```

This script:
1. Pulls `docker://gdmeyer/dynamite` and saves as `dynamite.sif`
2. Installs Python dependencies (pyyaml, h5py, tqdm) to `python_libs/`

The batch jobs then use these pre-cached files instead of pulling/installing per task.

### 4.5 Configuration Template Updates

Add HPC-specific fields to `config_template.yaml`:

```yaml
# HPC / Cluster Settings
hpc:
  job_name: "nv_p1_sim"
  partition: "shared"
  time_minutes: 240    # Time in minutes (or use 'hours: 4')
  mem_mb: 8192         # Memory in MB (or use 'mem_gb: 8')
  email: null          # optional email for notifications
```

### Implementation Order
- [x] Add HPC fields to `config_template.yaml`
- [x] Implement `BatchSimulation` class in `dynamite_simulation.py`
- [x] Create `run_single_job.py`
- [x] Create `submit_jobs.py`
- [x] Create `initiate_env.sh`
- [x] Test locally with `--local` flag
- [x] Test on cluster with `--dry-run` flag

## Phase 5: Data Processing Pipeline

### Overview
This phase implements post-processing utilities for aggregating simulation results from batch runs.
The processing pipeline supports two levels of averaging:
1. **Initial state averaging**: For each realization, average observables over all initial state seeds
2. **Realization averaging**: Average the initial-state-averaged results over all realizations

### 5.1 New File: `process_results.py`

Script for loading and processing HDF5 output files from batch simulations.

#### Function Headers

```python
def load_results_from_directory(results_dir: str) -> dict[int, dict[int, dict[str, np.ndarray]]]:
    """
    Load all HDF5 result files from a directory.

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files (e.g., "results/MBC_batch_check").
        Files are expected to follow naming convention: r{realization_seed}_i{init_state_seed}.h5

    Returns
    -------
    dict[int, dict[int, dict[str, np.ndarray]]]
        Nested dictionary structure:
        {realization_seed: {init_state_seed: {"times": array, "obs1": array, ...}}}
    """


def average_over_init_states(
    results: dict[int, dict[int, dict[str, np.ndarray]]],
) -> dict[int, dict[str, np.ndarray]]:
    """
    Average observables over initial state seeds for each realization.

    Parameters
    ----------
    results : dict[int, dict[int, dict[str, np.ndarray]]]
        Nested dictionary from load_results_from_directory().

    Returns
    -------
    dict[int, dict[str, np.ndarray]]
        Dictionary keyed by realization_seed, where each value contains:
        {"times": array, "obs1": array, "obs2": array, ...}
        All observable arrays are averaged over init_state_seeds.

    Notes
    -----
    - "times" array is not averaged (assumed identical across init states).
    - All other datasets are averaged element-wise.
    """


def average_over_realizations(
    init_averaged: dict[int, dict[str, np.ndarray]],
    save_path: str | None = None,
) -> dict[str, np.ndarray]:
    """
    Average observables over realization seeds.

    Parameters
    ----------
    init_averaged : dict[int, dict[str, np.ndarray]]
        Dictionary from average_over_init_states().
    save_path : str | None, optional
        If provided, save results to this HDF5 file path.
        Directory will be created if it doesn't exist.
        Default is None (no saving).

    Returns
    -------
    dict[str, np.ndarray]
        Dictionary containing:
        {"times": array, "obs1": array, "obs2": array, ...}
        All observable arrays are averaged over realization_seeds.

    Notes
    -----
    - "times" array is not averaged (assumed identical across realizations).
    - When save_path is provided, saves to HDF5 with flat structure:
      - Datasets: times, obs1, obs2, ...
      - Attributes: n_realizations, n_init_states (metadata)
    """


def process_batch_results(
    results_dir: str,
    save_dir: str | None = None,
) -> tuple[dict[int, dict[str, np.ndarray]], dict[str, np.ndarray]]:
    """
    Convenience function to run the full processing pipeline.

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files.
    save_dir : str | None, optional
        If provided, save final averaged results to {save_dir}/{batch_name}_averaged.h5
        where batch_name is derived from results_dir.
        Default is None (no saving).

    Returns
    -------
    init_averaged : dict[int, dict[str, np.ndarray]]
        Results averaged over initial states (per realization).
    fully_averaged : dict[str, np.ndarray]
        Results averaged over both initial states and realizations.
    """
```

### 5.2 Output File Structure

When saving processed results:
- Directory: `processed_results/` (or user-specified)
- Filename: `{batch_name}_averaged.h5`
- HDF5 structure (flat):
  ```
  ├── times          (1D array)
  ├── {obs_name}     (1D array per observable)
  └── attrs:
      ├── n_realizations
      ├── n_init_states
      └── source_dir
  ```

### Implementation Order
- [x] Create `process_results.py`
- [x] Implement `load_results_from_directory()`
- [x] Implement `average_over_init_states()`
- [x] Implement `average_over_realizations()`
- [x] Implement `process_batch_results()`
- [x] Test with `results/MBC_batch_check/` data

---

## Bug Fix: Initial State Seed Logic
- [x] Fix `build_simulation()`: Change `state_seed = init_state_seed + i * n_init_states` to `state_seed = init_state_seed`
- [x] Fix `get_init_states_lst()`: Change `self._init_state_seed + i * self._n_init_states` to `self._init_state_seed`
- [x] Fix `simulate()`: Change the `init_state_seed` key calculation from `self._init_state_seed + r_idx * self._n_init_states + s_idx` to `self._init_state_seed + s_idx`