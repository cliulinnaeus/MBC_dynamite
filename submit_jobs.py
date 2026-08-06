"""
Submit NV-P1 Simulation Jobs to SLURM
======================================
Script for generating and submitting SLURM job arrays. Each array task runs
one (realization_seed, init_state_seed) job using the BatchSimulation class.

Supports two modes:
  - Default: One job per (realization, init_state) pair.
  - --batch-init-states: One job per realization (loops init states internally).

Usage:
    python submit_jobs.py config.yaml [--dry-run] [--local N]
    python submit_jobs.py config.yaml --batch-init-states [--dry-run] [--local N]

Options:
    --dry-run              Generate job file but don't submit
    --local N              Run N jobs locally for testing
    --batch-init-states    Loop init states within each job
"""

import argparse
import os
import subprocess
import sys

import yaml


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
    return parser.parse_args()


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

    # Build the run command with optional --batch-init-states flag
    batch_flag = " --batch-init-states" if batch_init_states else ""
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
echo "Mode: {'batch-init-states' if batch_init_states else 'default'}"
echo "=========================================="

# Run simulation using local singularity image (created by initiate_env.sh)
export SINGULARITYENV_PYTHONPATH={python_libs}
{run_cmd}

echo "=========================================="
echo "End time: $(date)"
echo "=========================================="
"""

    jobfile_path = os.path.join(jobs_dir, f"jobfile_{job_name}.sh")
    with open(jobfile_path, "w") as f:
        f.write(jobfile_content)

    return jobfile_path, total_jobs


def print_job_summary(config: dict, njobs: int, batch_init_states: bool = False) -> None:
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

    mode_str = "batch-init-states" if batch_init_states else "default"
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
    print(f"  point_seed_base:    {sampling['point_seed']}")
    print(f"  init_state_seed:    {sampling['init_state_seed']}")
    print()
    print("Physics parameters:")
    print(f"  N_p1:          {physical['N_p1']}")
    print(f"  Omega:         {physical['Omega']} MHz")
    print(f"  density:       {physical['number_density_ppm']} ppm")
    print()
    print("Simulation parameters:")
    print(f"  total_time:    {sim_config.get('total_time', 20.0)} μs")
    print(f"  dt:            {sim_config.get('dt', 0.02)} μs")
    print("=" * 60 + "\n")


def run_local(
    config: dict,
    config_path: str,
    num_jobs: int,
    batch_init_states: bool = False,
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
        Number of jobs to run locally.
    batch_init_states : bool, optional
        If True, run in batch-init-states mode.
    """
    if batch_init_states:
        realizations = generate_realization_list(config)
        num_jobs = min(num_jobs, len(realizations))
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

    mode_str = "batch-init-states" if batch_init_states else "default"
    gpu_str = " [GPU]" if use_gpu else ""
    print(f"Running {num_jobs} jobs locally using Docker{gpu_str} (mode: {mode_str})...")
    print(f"Project directory: {project_dir}")
    print(f"Config path in container: {config_container_path}")
    print(f"Docker image: {docker_image}")

    for i in range(num_jobs):
        if batch_init_states:
            print(f"\n--- Running job {i} (realization_seed={realizations[i]}) ---")
        else:
            realization_seed, init_state_seed = jobs[i]
            print(f"\n--- Running job {i} (r={realization_seed}, i={init_state_seed}) ---")

        # Build run command with optional flag
        batch_flag = " --batch-init-states" if batch_init_states else ""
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

    if args.batch_init_states:
        realizations = generate_realization_list(config)
        njobs = len(realizations)
    else:
        jobs = generate_job_list(config)
        njobs = len(jobs)

    print_job_summary(config, njobs, batch_init_states=args.batch_init_states)

    if args.local > 0:
        run_local(config, args.config, args.local, batch_init_states=args.batch_init_states)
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
        config, args.config, output_dir, batch_init_states=args.batch_init_states
    )
    print(f"Created job file: {jobfile_path}")

    if args.dry_run:
        print("\n[DRY RUN] Job file created but not submitted.")
        print(f"To submit manually: sbatch {jobfile_path}")
        return

    # Submit job
    print(f"\nSubmitting {total_jobs} jobs...")
    exit_code = os.system(f"sbatch {jobfile_path}")

    if exit_code == 0:
        print("Jobs submitted successfully!")
    else:
        print(f"Submission failed with exit code {exit_code}")
        sys.exit(1)


if __name__ == "__main__":
    main()
