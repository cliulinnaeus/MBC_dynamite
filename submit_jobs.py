"""
Submit NV-P1 Simulation Jobs to SLURM
======================================
Script for generating and submitting SLURM job arrays. Each array task runs
one (realization_seed, init_state_seed) job using the BatchSimulation class.

Supports three modes:
  - Default: One job per (realization, init_state) pair.
  - --batch-init-states: One job per realization (loops init states internally).
  - --chunk-size N: One job per N consecutive pairs, run serially, one result
    file per pair. Keeps a large sweep under SLURM's MaxArraySize and gives each
    core several seeds of work; the array is split across several sbatch
    submissions when the chunk count still exceeds hpc.max_array_size.

Usage:
    python submit_jobs.py config.yaml [--dry-run] [--local N]
    python submit_jobs.py config.yaml --batch-init-states [--dry-run] [--local N]
    python submit_jobs.py config.yaml --chunk-size 4 [--dry-run] [--local N]
    python submit_jobs.py config.yaml --auto-chunk [--dry-run]

Options:
    --dry-run              Generate job file but don't submit
    --local N              Run N jobs locally for testing
    --batch-init-states    Loop init states within each job
    --chunk-size N         Run N pairs serially per job (0 = off)
    --auto-chunk           Derive the chunk size from hpc.time_minutes and the
                           BENCHMARKS-derived hpc.est_s_per_step / est_setup_s
                           (+ hpc.est_s_per_tprime_call when autocorr is on)
"""

import argparse
import math
import os
import subprocess
import sys

import yaml

from time_grid import describe_time_grid, n_time_steps, resolve_time_grid

# Fallbacks for the per-pair wall estimate, from the CPU noshell + prune_zeros
# row in BENCHMARKS.md (2026-08-18 -> 19, traj_conv_cycle{1,2}, L=17, 7
# collective observables): 9.54 s/step mean over 299 tasks with an 8.09-11.06
# spread, ~2.5 s one-time setup. The default takes the slow tail, not the mean,
# because serial_requeue node scatter is what times jobs out.
DEFAULT_EST_S_PER_STEP = 11.0
DEFAULT_EST_SETUP_S = 3.0

# SLURM MaxArraySize on FASRC is 10001 (largest index 10000), so a single array
# can hold at most 10000 tasks with room to spare. Override per config with
# hpc.max_array_size.
DEFAULT_MAX_ARRAY_SIZE = 10000


def parse_args() -> argparse.Namespace:
    """
    Parse command-line arguments.

    Returns
    -------
    argparse.Namespace
        Parsed arguments with 'config', 'dry_run', 'local', and 'batch_init_states' attributes.
    """
    parser = argparse.ArgumentParser(
        description="Submit NV-P1 simulation jobs to SLURM"
    )
    parser.add_argument(
        "config",
        type=str,
        help="Path to YAML configuration file",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Generate job file without submitting",
    )
    parser.add_argument(
        "--local",
        type=int,
        default=0,
        help="Run N jobs locally for testing",
    )
    parser.add_argument(
        "--batch-init-states",
        action="store_true",
        help="Loop init states within each job (one job per realization)",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=None,
        help=(
            "Run this many consecutive (realization, init_state) pairs serially "
            "per job. Overrides sampling.pairs_per_task. 0 disables chunking."
        ),
    )
    parser.add_argument(
        "--auto-chunk",
        action="store_true",
        help=(
            "Derive the chunk size from hpc.time_minutes and the estimated "
            "per-pair wall (hpc.est_s_per_step / hpc.est_setup_s, plus "
            "hpc.est_s_per_tprime_call when autocorr is on)"
        ),
    )
    args = parser.parse_args()
    if args.chunk_size is not None and args.chunk_size < 0:
        parser.error(f"--chunk-size must be >= 0, got {args.chunk_size}")
    if args.auto_chunk and args.chunk_size:
        parser.error("--auto-chunk and an explicit --chunk-size are mutually exclusive")
    if (args.auto_chunk or args.chunk_size) and args.batch_init_states:
        parser.error(
            "chunking and --batch-init-states are mutually exclusive: batch mode "
            "already loops init states and writes one averaged file per realization"
        )
    return args


def autocorr_tprime_calls(config: dict) -> int:
    """
    Number of t' ``evolve`` calls one pair spends on the autocorrelation.

    Mirrors the selection logic of ``run_single_job._build_autocorr_inputs`` and
    the trajectory counts of ``auto_corr.compute_autocorr`` /
    ``compute_pairwise_autocorr``, per snapshot:

      * default observable (e.g. ``B_loc``): 2 trajectories
        (``e^{-iHt'}|psi>`` and ``e^{-iHt'} A|psi>``);
      * pairwise: 1 + (number of distinct static ops (j, b)) trajectories;

    each advanced ``n_tprime - 1`` times (the grid starts at t' = 0).

    Stdlib-only (runs on the login node). Snapshots are counted as distinct
    ``autocorr.snapshot_times`` values -- an upper bound, since the runner snaps
    them to the nearest grid step and may merge some. Pairwise site sets use
    ``L = N_p1 + 1``, also an upper bound (cluster pruning can only shrink L).

    Returns
    -------
    int
        Total t' evolve calls per pair; 0 when autocorr is off or selects nothing.
    """
    ac = config.get("autocorr", {}) or {}
    if not ac.get("enabled", False):
        return 0

    # Observable selection -- same rules as _build_autocorr_inputs: no
    # `observable` section -> back-compat B_loc default, no pairwise.
    if "observable" in ac:
        obs_cfg = ac["observable"] or {}
        has_default = bool(obs_cfg.get("default", None))
        pw_cfg = obs_cfg.get("pairwise", {}) or {}
    else:
        has_default = True
        pw_cfg = {}

    n_traj = 2 if has_default else 0
    if pw_cfg.get("enabled", False):
        L = int(config["physical"]["N_p1"]) + 1
        sites = range(1, L)
        kind = pw_cfg.get("pairs", "all_ordered")
        if kind == "upper":
            j_sites = {j for i in sites for j in sites if i < j}
        elif kind == "offdiag":
            j_sites = {j for i in sites for j in sites if i != j}
        else:  # all_ordered, upper_incl_diag: every site appears as j
            j_sites = set(sites)
        b_letters = {str(c).upper()[1] for c in pw_cfg["components"]}
        n_traj += 1 + len(j_sites) * len(b_letters)
    if n_traj == 0:
        return 0

    snaps = ac.get("snapshot_times", None)
    n_snap = len({float(t) for t in snaps}) if snaps else 1  # default: final step only
    return n_snap * n_traj * (int(ac["n_tprime"]) - 1)


def estimate_pair_breakdown(config: dict) -> dict[str, float]:
    """
    Per-pair wall-time estimate, split into its terms (seconds).

    Uses the BENCHMARKS.md-derived knobs ``hpc.est_s_per_step`` and
    ``hpc.est_setup_s``, defaulting to the CPU noshell + prune_zeros slow-tail
    numbers, plus ``hpc.est_s_per_tprime_call`` for the autocorrelation's t'
    evolves. This is what sizes the chunk, so it deliberately estimates the slow
    node rather than the median.

    Returns
    -------
    dict
        ``setup``, ``evolve`` (main-loop steps), ``autocorr`` (t' evolves),
        ``n_tprime_calls``, ``total``.

    Raises
    ------
    ValueError
        If autocorr is on but ``hpc.est_s_per_tprime_call`` is unset. The t'
        evolves usually dominate the pair, and the step-only estimate would
        silently under-size the chunk by several x; there is no safe default.
    """
    hpc = config.get("hpc", {})
    s_per_step = float(hpc.get("est_s_per_step", DEFAULT_EST_S_PER_STEP))
    setup_s = float(hpc.get("est_setup_s", DEFAULT_EST_SETUP_S))
    evolve_s = n_time_steps(config) * s_per_step

    n_calls = autocorr_tprime_calls(config)
    autocorr_s = 0.0
    if n_calls:
        if "est_s_per_tprime_call" not in hpc:
            raise ValueError(
                f"autocorr is enabled ({n_calls} t' evolve calls per pair) but "
                "hpc.est_s_per_tprime_call is not set. Set it from the "
                "'autocorr' STEP TIMING lines of a benchmark pair (see "
                "BENCHMARKS.md); the step-only estimate would under-size chunks."
            )
        autocorr_s = n_calls * float(hpc["est_s_per_tprime_call"])

    return {
        "setup": setup_s,
        "evolve": evolve_s,
        "autocorr": autocorr_s,
        "n_tprime_calls": float(n_calls),
        "total": setup_s + evolve_s + autocorr_s,
    }


def estimate_pair_seconds(config: dict) -> float:
    """
    Estimate the wall time of one (realization, init_state) pair, in seconds.

    ``setup + n_steps * est_s_per_step + n_tprime_calls * est_s_per_tprime_call``;
    see :func:`estimate_pair_breakdown` for the terms and the knobs.
    """
    return estimate_pair_breakdown(config)["total"]


def budget_minutes(config: dict) -> int:
    """Return the per-task walltime budget in minutes (time_minutes or hours*60)."""
    hpc = config.get("hpc", {})
    if "time_minutes" in hpc:
        return int(hpc["time_minutes"])
    return int(hpc.get("hours", 4)) * 60


def auto_chunk_size(config: dict) -> int:
    """
    Chunk size that fills ~75% of the walltime budget with whole pairs.

    Leaves headroom for node-to-node scatter on top of the already-pessimistic
    per-pair estimate; the runner's deadline guard covers whatever is left.
    """
    pair_s = estimate_pair_seconds(config)
    budget_s = budget_minutes(config) * 60.0
    return max(1, int(0.75 * budget_s / pair_s))


def resolve_chunk_size(config: dict, args: argparse.Namespace) -> int:
    """
    Resolve the effective chunk size. Precedence: --auto-chunk > --chunk-size >
    sampling.pairs_per_task > 0 (off).
    """
    if args.auto_chunk:
        return auto_chunk_size(config)
    if args.chunk_size is not None:
        return args.chunk_size
    return int(config.get("sampling", {}).get("pairs_per_task", 0) or 0)


def count_chunks(config: dict, chunk_size: int) -> int:
    """Number of chunk tasks needed to cover every pair."""
    sampling = config["sampling"]
    n_pairs = sampling["n_realizations"] * sampling["n_init_states"]
    return math.ceil(n_pairs / chunk_size)


def array_slices(total_jobs: int, max_array_size: int) -> list[tuple[int, int]]:
    """
    Split ``0..total_jobs-1`` into inclusive (lo, hi) ranges of at most
    ``max_array_size`` indices each, so each range is one sbatch --array.
    """
    slices = []
    lo = 0
    while lo < total_jobs:
        hi = min(lo + max_array_size, total_jobs) - 1
        slices.append((lo, hi))
        lo = hi + 1
    return slices


def check_chunk_sizing(config: dict, chunk_size: int) -> None:
    """
    Report the estimated chunk wall against the walltime budget.

    Hard-errors when the estimate exceeds the budget outright — a chunk sized
    past the wall wastes a whole SLURM cycle before the sweeper picks it up.
    Warns above 80%, where only the deadline guard stands between the chunk and
    a TIMEOUT.
    """
    est = estimate_pair_breakdown(config)
    pair_s = est["total"]
    chunk_s = pair_s * chunk_size
    budget_m = budget_minutes(config)
    frac = chunk_s / (budget_m * 60.0)

    hpc = config.get("hpc", {})
    spec = resolve_time_grid(config)
    print("Chunk sizing (estimates from hpc.est_s_per_step / est_setup_s"
          + (" / est_s_per_tprime_call):" if est["n_tprime_calls"] else "):"))
    print(f"  n_steps:         {spec['n_steps']}")
    print(f"  est_s_per_step:  {hpc.get('est_s_per_step', DEFAULT_EST_S_PER_STEP)} s")
    print(f"  est_setup_s:     {hpc.get('est_setup_s', DEFAULT_EST_SETUP_S)} s")
    if est["n_tprime_calls"]:
        print(f"  t' evolve calls: {int(est['n_tprime_calls'])} per pair "
              f"x {hpc['est_s_per_tprime_call']} s")
        print(f"  est per pair:    {pair_s / 60:.1f} min "
              f"(setup {est['setup'] / 60:.1f} + evolve {est['evolve'] / 60:.1f} "
              f"+ autocorr {est['autocorr'] / 60:.1f})")
    else:
        print(f"  est per pair:    {pair_s / 60:.1f} min")
    print(f"  est per chunk:   {chunk_s / 60:.1f} min ({chunk_size} pairs)")
    print(f"  time_minutes:    {budget_m} min  -> {frac * 100:.0f}% used")
    if not spec["uniform"]:
        print(
            "  WARNING: non-uniform grid, but the estimate charges every step "
            f"the same {hpc.get('est_s_per_step', DEFAULT_EST_S_PER_STEP)} s. "
            "Krylov cost grows with step size, so a log grid's late steps cost "
            "more than an est_s_per_step calibrated at a small dt. Benchmark "
            "one pair on this grid and set hpc.est_s_per_step from the "
            "measurement (then add a BENCHMARKS.md row)."
        )

    if frac > 1.0:
        raise SystemExit(
            f"ERROR: estimated chunk wall {chunk_s / 60:.1f} min exceeds "
            f"hpc.time_minutes {budget_m} min. Lower the chunk size (--auto-chunk "
            f"suggests {auto_chunk_size(config)}) or raise time_minutes."
        )
    if frac > 0.8:
        print(
            f"  WARNING: estimate uses {frac * 100:.0f}% of the budget; only the "
            f"deadline guard prevents a TIMEOUT on a slow node."
        )


def load_config(config_path: str) -> dict:
    """
    Load YAML configuration file.

    Parameters
    ----------
    config_path : str
        Path to the YAML configuration file.

    Returns
    -------
    dict
        Parsed configuration dictionary.
    """
    with open(config_path, "r") as f:
        return yaml.safe_load(f)


def generate_job_list(config: dict) -> list[tuple[int, int]]:
    """
    Generate list of all (realization_seed, init_state_seed) job pairs.

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'sampling' section containing
        'n_realizations', 'n_init_states', 'point_seed', 'init_state_seed'.

    Returns
    -------
    list[tuple[int, int]]
        List of (realization_seed, init_state_seed) tuples for all jobs.
    """
    sampling = config["sampling"]
    n_realizations = sampling["n_realizations"]
    n_init_states = sampling["n_init_states"]
    point_seed_base = sampling["point_seed"]
    init_state_seed_base = sampling["init_state_seed"]

    jobs = []
    for r_idx in range(n_realizations):
        for s_idx in range(n_init_states):
            realization_seed = point_seed_base + r_idx
            init_state_seed = init_state_seed_base + s_idx
            jobs.append((realization_seed, init_state_seed))

    return jobs


def generate_realization_list(config: dict) -> list[int]:
    """
    Generate list of realization seeds (batch-init-states mode).

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'sampling' section.

    Returns
    -------
    list[int]
        List of realization seeds, one per job.
    """
    sampling = config["sampling"]
    n_realizations = sampling["n_realizations"]
    point_seed_base = sampling["point_seed"]

    return [point_seed_base + r_idx for r_idx in range(n_realizations)]


def create_slurm_jobfile(
    config: dict,
    config_path: str,
    output_dir: str,
    batch_init_states: bool = False,
    chunk_size: int = 0,
) -> tuple[str, int]:
    """
    Create SLURM job array submission script.

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'hpc' and 'sampling' sections.
    config_path : str
        Path to the YAML configuration file (will be used in job script).
    output_dir : str
        Directory where job files and logs will be stored.
    batch_init_states : bool, optional
        If True, create job script for batch-init-states mode.
        Default is False.

    Returns
    -------
    tuple[str, int]
        (jobfile_path, total_jobs) - path to generated job file and total number of jobs.
    """
    sampling = config["sampling"]
    hpc = config.get("hpc", {})

    n_realizations = sampling["n_realizations"]
    n_init_states = sampling["n_init_states"]

    if batch_init_states:
        total_jobs = n_realizations
    elif chunk_size:
        total_jobs = count_chunks(config, chunk_size)
    else:
        total_jobs = n_realizations * n_init_states

    # HPC settings with defaults
    job_name = hpc.get("job_name", "nv_p1_sim")
    partition = hpc.get("partition", "shared")
    email = hpc.get("email", None)

    # Time: support both time_minutes and hours (time_minutes takes precedence)
    if "time_minutes" in hpc:
        total_minutes = hpc["time_minutes"]
    else:
        total_minutes = hpc.get("hours", 4) * 60
    time_hours = total_minutes // 60
    time_mins = total_minutes % 60
    time_str = f"{time_hours:02d}:{time_mins:02d}:00"

    # Memory: support both mem_mb and mem_gb (mem_mb takes precedence)
    if "mem_mb" in hpc:
        mem_str = f"{hpc['mem_mb']}mb"
    else:
        mem_str = f"{hpc.get('mem_gb', 8)}gb"

    # Paths
    config_abspath = os.path.abspath(config_path)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    run_single_script = os.path.join(script_dir, "run_single_job.py")

    # GPU support
    use_gpu = hpc.get("gpu", False)

    # Singularity paths
    # GPU: use the shared lab sif (kept up to date by yao_lab); python deps
    # still live in our project-local python_libs_cuda/ since the shared sif
    # ships only numpy. CPU: fully project-local (created by initiate_env.sh).
    #
    # `hpc.cuda_sif` overrides the GPU image. The default image's PETSc carries no
    # device code for cc9.0, so it aborts on H100/H200 with "This program was not
    # compiled for SM 90" / cuda error 209. dynamite_latest-cuda-updated.sif
    # (CUDA 12.6) runs on A100, H100 and H200 alike — measured by
    # scripts/gpu_arch_probe.sh. It is a different dynamite/PETSc build though, so
    # validate numerics with scripts/compare_runs.py before moving production onto
    # it. Both images are Python 3.10.12 / numpy 1.26.4, so python_libs_cuda/ works
    # with either. (dynamite_latest-cuda-new.sif is unusable: numpy 2.0 breaks
    # dynamite's own validate.py on every GPU.)
    if use_gpu:
        sif_file = hpc.get(
            "cuda_sif",
            "/n/holystore01/LABS/yao_lab/Lab/dynamite/sifs/dynamite_latest-cuda.sif",
        )
        python_libs = os.path.join(script_dir, "python_libs_cuda")
    else:
        sif_file = os.path.join(script_dir, "dynamite.sif")
        python_libs = os.path.join(script_dir, "python_libs")

    # Create directories
    jobs_dir = os.path.join(output_dir, "jobs")
    log_dir = os.path.join(output_dir, "log", job_name)
    results_dir = os.path.join(output_dir, "results", job_name)

    os.makedirs(jobs_dir, exist_ok=True)
    os.makedirs(log_dir, exist_ok=True)
    os.makedirs(results_dir, exist_ok=True)

    # Email notification (optional)
    email_lines = ""
    if email:
        email_lines = f"""#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user={email}
"""

    # GPU SLURM directive
    gpu_sbatch_line = "#SBATCH --gres=gpu:1\n" if use_gpu else ""

    # Optional SLURM account (e.g. yao_lab for lab fairshare)
    account = hpc.get("account", None)
    account_line = f"#SBATCH --account={account}\n" if account else ""

    # Optional GPU model constraint (e.g. "a100|a40|v100" to skip
    # dynamite-incompatible GPUs on gpu_requeue, per Yao lab Odyssey wiki).
    gpu_constraint = hpc.get("gpu_constraint", None)
    constraint_line = (
        f"#SBATCH --constraint=\"{gpu_constraint}\"\n" if gpu_constraint else ""
    )

    # Optional node blacklist (comma-separated hostnames). Nodes that abort
    # dynamite with cudaErrorIllegalAddress / SEGV or preempt persistently;
    # see memory/project_gpu_bad_nodes.md for the evidence behind each entry.
    exclude = hpc.get("exclude", None)
    exclude_line = f"#SBATCH --exclude={exclude}\n" if exclude else ""

    # Build the run command with the mode flag (batch and chunk are exclusive)
    if batch_init_states:
        batch_flag = " --batch-init-states"
    elif chunk_size:
        batch_flag = f" --chunk-size {chunk_size}"
    else:
        batch_flag = ""
    nv_flag = " --nv" if use_gpu else ""

    # --cleanenv on the CPU image: without it the compute node's environment leaks in and the
    # container's Open MPI loads the HOST PMIx through its external (ext3x) component, dying at
    # startup with "OPAL ERROR: Unreachable in ext3x_client.c" / "An error occurred in
    # MPI_Init_thread" before a single line of Python output. It killed all 5 tasks of
    # bench_cpu_cycle1_W10 twice (jobs 37519264, 37519692) in ~16 s each, while the trailing echo
    # in this jobfile still made them report COMPLETED.
    #
    # Established by scripts/cpu_mpi_probe.sh (job 37519836): a bare dynamite import succeeds even
    # concurrently on the failing nodes, h5py is not MPI-built, and import order is irrelevant --
    # but the real runner fails plain, still fails with SLURM_JOB_ID/STEP_ID/STEPMGR unset, and
    # succeeds under --cleanenv. SINGULARITYENV_PYTHONPATH is injected by singularity itself and
    # survives --cleanenv, so python_libs/ still resolves.
    #
    # Deliberately CPU-only: the CUDA image has run all session without it, and --nv relies on host
    # driver paths that --cleanenv would be more likely to disturb.
    cleanenv_flag = "" if use_gpu else " --cleanenv"

    run_cmd = (
        f"singularity exec{nv_flag}{cleanenv_flag} {sif_file} python "
        f"{run_single_script} {config_abspath} $SLURM_ARRAY_TASK_ID{batch_flag}"
    )

    jobfile_content = f"""#!/bin/bash
#SBATCH --job-name={job_name}
#SBATCH --array=0-{total_jobs - 1}
#SBATCH --time={time_str}
#SBATCH --partition={partition}
#SBATCH -D {output_dir}
#SBATCH --output=log/{job_name}/%x_%A_%a.out
#SBATCH --error=log/{job_name}/%x_%A_%a.err
#SBATCH --cpus-per-task=1
#SBATCH --mem={mem_str}
#SBATCH --requeue
{account_line}{gpu_sbatch_line}{constraint_line}{exclude_line}{email_lines}
echo "=========================================="
echo "Job ID: $SLURM_JOB_ID"
echo "Array Task ID: $SLURM_ARRAY_TASK_ID"
echo "Node: $SLURM_NODELIST"
echo "Start time: $(date)"
echo "Mode: {'batch-init-states' if batch_init_states else (f'chunk (size {chunk_size})' if chunk_size else 'default')}"
echo "=========================================="

# Run simulation using local singularity image (created by initiate_env.sh)
export SINGULARITYENV_PYTHONPATH={python_libs}
{run_cmd}
rc=$?

echo "=========================================="
echo "End time: $(date)"
echo "Exit code: $rc"
echo "=========================================="
# Propagate python's exit code so SLURM records FAILED (and sends the FAIL mail) instead of
# COMPLETED -- the trailing echoes otherwise make every task exit 0 (e.g. pilot task
# 65268703_16 died at import with an I/O error and still reported COMPLETED).
exit $rc
"""

    jobfile_path = os.path.join(jobs_dir, f"jobfile_{job_name}.sh")
    with open(jobfile_path, "w") as f:
        f.write(jobfile_content)

    return jobfile_path, total_jobs


def print_job_summary(
    config: dict,
    njobs: int,
    batch_init_states: bool = False,
    chunk_size: int = 0,
) -> None:
    """
    Print summary of jobs to be submitted.

    Parameters
    ----------
    config : dict
        Configuration dictionary.
    njobs : int
        Total number of jobs.
    batch_init_states : bool, optional
        Whether batch-init-states mode is enabled,
    """
    sampling = config["sampling"]
    physical = config["physical"]
    hpc = config.get("hpc", {})
    sim_config = config.get("simulation", {})

    # Format time display
    if "time_minutes" in hpc:
        total_minutes = hpc["time_minutes"]
        if total_minutes >= 60:
            time_display = f"{total_minutes // 60}h {total_minutes % 60}m"
        else:
            time_display = f"{total_minutes} minutes"
    else:
        time_display = f"{hpc.get('hours', 4)} hours"

    # Format memory display
    if "mem_mb" in hpc:
        mem_display = f"{hpc['mem_mb']} MB"
    else:
        mem_display = f"{hpc.get('mem_gb', 8)} GB"

    if batch_init_states:
        mode_str = "batch-init-states"
    elif chunk_size:
        mode_str = f"chunk ({chunk_size} pairs/task, serial)"
    else:
        mode_str = "default"
    use_gpu = hpc.get("gpu", False)

    print("\n" + "=" * 60)
    print("NV-P1 Simulation Job Summary")
    print("=" * 60)
    print(f"Mode:            {mode_str}")
    print(f"GPU:             {'enabled' if use_gpu else 'disabled'}")
    account = hpc.get("account", None)
    if account:
        print(f"Account:         {account}")
    gpu_constraint = hpc.get("gpu_constraint", None)
    if gpu_constraint:
        print(f"GPU constraint:  {gpu_constraint}")
    exclude = hpc.get("exclude", None)
    if exclude:
        print(f"Excluded nodes:  {exclude}")
    cuda_sif = hpc.get("cuda_sif", None)
    if cuda_sif:
        print(f"CUDA image:      {cuda_sif}")
    print(f"Job name:        {hpc.get('job_name', 'nv_p1_sim')}")
    print(f"Total jobs:      {njobs}")
    print(f"Partition:       {hpc.get('partition', 'shared')}")
    print(f"Time per job:    {time_display}")
    print(f"Memory per job:  {mem_display}")
    print()
    print("Sampling parameters:")
    print(f"  n_realizations:     {sampling['n_realizations']}")
    print(f"  n_init_states:      {sampling['n_init_states']}")
    if batch_init_states:
        print(f"  (init states looped within each job)")
    if chunk_size:
        n_pairs = sampling["n_realizations"] * sampling["n_init_states"]
        print(f"  total pairs:        {n_pairs} -> {njobs} chunks of {chunk_size}")
        tail = n_pairs % chunk_size
        if tail:
            print(f"  (last chunk is short: {tail} pairs)")
    print(f"  point_seed_base:    {sampling['point_seed']}")
    print(f"  init_state_seed:    {sampling['init_state_seed']}")
    print()
    print("Physics parameters:")
    print(f"  N_p1:          {physical['N_p1']}")
    print(f"  Omega:         {physical['Omega']} MHz")
    print(f"  density:       {physical['number_density_ppm']} ppm")
    print()
    print("Simulation parameters:")
    print(f"  time grid:     {describe_time_grid(resolve_time_grid(config))}")
    reset_policy = sim_config.get("reset_seed_policy", "legacy")
    print(f"  reset policy:  {reset_policy}", end="")
    if reset_policy == "legacy":
        print(f" (offset {sim_config.get('reset_seed_offset', 0)})")
    else:
        print(f" (cycle_index {sim_config.get('cycle_index', 'MISSING')})")
    reset_eps = sim_config.get("reset_sampling_epsilon", 0.0)
    print(f"  reset IS eps:  {reset_eps}"
          + ("" if reset_eps else " (exact Born sampling)"))
    print()
    if chunk_size:
        check_chunk_sizing(config, chunk_size)
    print("=" * 60 + "\n")


def run_local(
    config: dict,
    config_path: str,
    num_jobs: int,
    batch_init_states: bool = False,
    chunk_size: int = 0,
) -> None:
    """
    Run jobs locally for testing using Docker container.

    Parameters
    ----------
    config : dict
        Configuration dictionary.
    config_path : str
        Path to the YAML configuration file.
    num_jobs : int
        Number of jobs (array tasks) to run locally.
    batch_init_states : bool, optional
        If True, run in batch-init-states mode.
    chunk_size : int, optional
        If non-zero, each local job is a chunk of this many pairs, so
        ``--local 1`` exercises a whole chunk.
    """
    jobs = None
    realizations = None
    if batch_init_states:
        realizations = generate_realization_list(config)
        num_jobs = min(num_jobs, len(realizations))
    elif chunk_size:
        num_jobs = min(num_jobs, count_chunks(config, chunk_size))
        jobs = generate_job_list(config)
    else:
        jobs = generate_job_list(config)
        num_jobs = min(num_jobs, len(jobs))

    # Get the project root directory (where docker will mount)
    project_dir = os.path.dirname(os.path.abspath(__file__))

    # Convert paths to be relative to project root for docker
    config_abspath = os.path.abspath(config_path)
    # Path inside container (mounted at /home/dnm)
    config_container_path = os.path.join(
        "/home/dnm", os.path.relpath(config_abspath, project_dir)
    )
    run_script_container_path = "/home/dnm/run_single_job.py"

    use_gpu = config.get("hpc", {}).get("gpu", False)
    docker_image = "gdmeyer/dynamite:latest-cuda" if use_gpu else "gdmeyer/dynamite"

    if batch_init_states:
        mode_str = "batch-init-states"
    elif chunk_size:
        mode_str = f"chunk (size {chunk_size})"
    else:
        mode_str = "default"
    gpu_str = " [GPU]" if use_gpu else ""
    print(f"Running {num_jobs} jobs locally using Docker{gpu_str} (mode: {mode_str})...")
    print(f"Project directory: {project_dir}")
    print(f"Config path in container: {config_container_path}")
    print(f"Docker image: {docker_image}")

    for i in range(num_jobs):
        if batch_init_states:
            print(f"\n--- Running job {i} (realization_seed={realizations[i]}) ---")
        elif chunk_size:
            lo = i * chunk_size
            hi = min(lo + chunk_size, len(jobs))
            pairs = ", ".join(f"r{r}_i{s}" for r, s in jobs[lo:hi])
            print(f"\n--- Running chunk {i} ({hi - lo} pairs: {pairs}) ---")
        else:
            realization_seed, init_state_seed = jobs[i]
            print(f"\n--- Running job {i} (r={realization_seed}, i={init_state_seed}) ---")

        # Build run command with the mode flag
        if batch_init_states:
            batch_flag = " --batch-init-states"
        elif chunk_size:
            batch_flag = f" --chunk-size {chunk_size}"
        else:
            batch_flag = ""
        container_cmd = (
            f"pip install -q pyyaml h5py tqdm && "
            f"python {run_script_container_path} {config_container_path} {i}{batch_flag}"
        )
        cmd = [
            "docker", "run", "--rm",
        ]
        if use_gpu:
            cmd += ["--gpus", "all"]
        cmd += [
            "-v", f"{project_dir}:/home/dnm",
            docker_image,
            "sh", "-c", container_cmd,
        ]
        subprocess.run(cmd)


def main() -> None:
    """Main entry point for job submission."""
    args = parse_args()

    print(f"Loading config: {args.config}")
    config = load_config(args.config)

    chunk_size = resolve_chunk_size(config, args)

    if args.batch_init_states:
        realizations = generate_realization_list(config)
        njobs = len(realizations)
    elif chunk_size:
        njobs = count_chunks(config, chunk_size)
    else:
        jobs = generate_job_list(config)
        njobs = len(jobs)

    print_job_summary(
        config, njobs,
        batch_init_states=args.batch_init_states,
        chunk_size=chunk_size,
    )

    if args.local > 0:
        run_local(
            config, args.config, args.local,
            batch_init_states=args.batch_init_states,
            chunk_size=chunk_size,
        )
        return

    # Determine output directory
    output_config = config.get("output", {})
    base_output_dir = output_config.get("output_dir", "./results")
    # Use parent directory of results as the cluster root
    output_dir = os.path.dirname(os.path.abspath(base_output_dir))
    if not output_dir:
        output_dir = "."

    # Create job file
    jobfile_path, total_jobs = create_slurm_jobfile(
        config, args.config, output_dir,
        batch_init_states=args.batch_init_states,
        chunk_size=chunk_size,
    )
    print(f"Created job file: {jobfile_path}")

    # A single array cannot exceed SLURM's MaxArraySize, so submit the same
    # jobfile once per index slice with an explicit --array override (the same
    # pattern scripts/cool_chain.sh uses to resubmit index subsets).
    max_array_size = int(
        config.get("hpc", {}).get("max_array_size", DEFAULT_MAX_ARRAY_SIZE)
    )
    slices = array_slices(total_jobs, max_array_size)

    if args.dry_run:
        print("\n[DRY RUN] Job file created but not submitted.")
        if len(slices) == 1:
            print(f"To submit manually: sbatch {jobfile_path}")
        else:
            print(
                f"{total_jobs} tasks exceed max_array_size {max_array_size}; "
                f"would submit {len(slices)} arrays:"
            )
            for lo, hi in slices:
                print(f"  sbatch --array={lo}-{hi} {jobfile_path}")
        return

    # Submit job(s)
    print(f"\nSubmitting {total_jobs} jobs in {len(slices)} array(s)...")
    failed = False
    for lo, hi in slices:
        cmd = (
            f"sbatch {jobfile_path}" if len(slices) == 1
            else f"sbatch --array={lo}-{hi} {jobfile_path}"
        )
        print(f"  {cmd}")
        if os.system(cmd) != 0:
            print(f"  Submission failed for array {lo}-{hi}")
            failed = True

    if failed:
        sys.exit(1)
    print("Jobs submitted successfully!")


if __name__ == "__main__":
    main()
