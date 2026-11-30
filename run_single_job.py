"""
Run Single NV-P1 Simulation Job
================================
Script executed by each SLURM array task. Takes job index and maps it
to (realization_seed, init_state_seed) for a single simulation run.

Supports three modes:
  - Default: Each job runs one (realization_seed, init_state_seed) pair.
  - --batch-init-states: Each job runs one realization_seed and loops
    over all init states internally, saving averaged results.
  - --chunk-size N: Each job runs N consecutive (realization_seed,
    init_state_seed) pairs serially, saving one result file per pair
    (identical filenames and contents to default mode). Lets one core chew
    through several seeds and keeps the array under SLURM's MaxArraySize.

Usage:
    python run_single_job.py config.yaml <job_index>
    python run_single_job.py config.yaml <job_index> --batch-init-states
    python run_single_job.py config.yaml <job_index> --chunk-size 4

Arguments:
    config      Path to YAML configuration file
    job_index   SLURM array task ID (integer)
"""

import argparse
import os
import sys
import time
import traceback

import yaml

from time_grid import (
    build_evolve_times,
    build_time_grid,
    describe_time_grid,
    resolve_time_grid,
)


def parse_args() -> argparse.Namespace:
    """
    Parse command-line arguments.

    Returns
    -------
    argparse.Namespace
        Parsed arguments with 'config', 'job_index', and 'batch_init_states' attributes.
    """
    parser = argparse.ArgumentParser(
        description="Run a single NV-P1 simulation job"
    )
    parser.add_argument(
        "config",
        type=str,
        help="Path to YAML configuration file",
    )
    parser.add_argument(
        "job_index",
        type=int,
        help="SLURM array task ID (linear job index)",
    )
    parser.add_argument(
        "--batch-init-states",
        action="store_true",
        help="Loop over all init states within this job (one job per realization)",
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=0,
        help=(
            "Run this many consecutive (realization, init_state) pairs serially "
            "in one task, one result file per pair. 0 (default) = off."
        ),
    )
    args = parser.parse_args()
    if args.chunk_size < 0:
        parser.error(f"--chunk-size must be >= 0, got {args.chunk_size}")
    if args.chunk_size and args.batch_init_states:
        parser.error(
            "--chunk-size and --batch-init-states are mutually exclusive: batch "
            "mode already loops init states and writes one averaged file per "
            "realization."
        )
    return args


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


def job_index_to_seeds(config: dict, job_index: int) -> tuple[int, int]:
    """
    Convert linear job index to (realization_seed, init_state_seed).

    The mapping uses row-major ordering:
        job_index = r_idx * n_init_states + s_idx

    Where:
        - r_idx indexes realizations (0 to n_realizations-1)
        - s_idx indexes initial states (0 to n_init_states-1)

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'sampling' section containing
        'n_realizations', 'n_init_states', 'point_seed', 'init_state_seed'.
    job_index : int
        Linear job index (SLURM_ARRAY_TASK_ID).

    Returns
    -------
    tuple[int, int]
        (realization_seed, init_state_seed) for this job.
    """
    sampling = config["sampling"]
    n_init_states = sampling["n_init_states"]
    point_seed_base = sampling["point_seed"]
    init_state_seed_base = sampling["init_state_seed"]

    # Decompose job_index into (r_idx, s_idx)
    r_idx = job_index // n_init_states
    s_idx = job_index % n_init_states

    # Compute actual seeds
    realization_seed = point_seed_base + r_idx
    init_state_seed = init_state_seed_base + s_idx

    return realization_seed, init_state_seed


def job_index_to_pair_chunk(
    config: dict,
    job_index: int,
    chunk_size: int,
) -> list[tuple[int, int]]:
    """
    Convert a chunked job index to the list of pairs this task must run.

    Chunk ``k`` covers linear pair indices ``[k*chunk_size, (k+1)*chunk_size)``
    of the same row-major ordering ``job_index_to_seeds`` uses, clipped at the
    total pair count. So chunking is a pure regrouping of today's task list:
    the concatenation of all chunks reproduces the unchunked sequence exactly,
    and a chunk may straddle a realization boundary (the Hamiltonian is simply
    rebuilt from the next ``realization_seed``, which costs ~2.5 s against a
    ~16 min pair).

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'sampling' section.
    job_index : int
        SLURM array task ID, indexing chunks (not pairs).
    chunk_size : int
        Number of pairs per chunk. Must be >= 1.

    Returns
    -------
    list[tuple[int, int]]
        (realization_seed, init_state_seed) pairs, in run order. The final
        chunk is short when the pair count is not a multiple of chunk_size.

    Raises
    ------
    ValueError
        If chunk_size < 1, or job_index addresses no pairs at all. Unlike
        job_index_to_seeds, an out-of-range index is an error rather than a
        silently-invented seed.
    """
    if chunk_size < 1:
        raise ValueError(f"chunk_size must be >= 1, got {chunk_size}")
    if job_index < 0:
        raise ValueError(f"job_index must be >= 0, got {job_index}")

    sampling = config["sampling"]
    n_pairs = sampling["n_realizations"] * sampling["n_init_states"]

    lo = job_index * chunk_size
    if lo >= n_pairs:
        n_chunks = -(-n_pairs // chunk_size)  # ceil
        raise ValueError(
            f"job_index {job_index} is out of range: {n_pairs} pairs at "
            f"chunk_size {chunk_size} means {n_chunks} chunks "
            f"(valid indices 0..{n_chunks - 1})."
        )
    hi = min(lo + chunk_size, n_pairs)

    return [job_index_to_seeds(config, k) for k in range(lo, hi)]


def job_index_to_realization_seed(config: dict, job_index: int) -> int:
    """
    Convert job index to realization_seed (batch-init-states mode).

    In this mode, job_index maps directly to the realization index.

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'sampling' section.
    job_index : int
        Linear job index (SLURM_ARRAY_TASK_ID).

    Returns
    -------
    int
        Realization seed for this job.
    """
    point_seed_base = config["sampling"]["point_seed"]
    return point_seed_base + job_index


def get_output_path(
    config: dict,
    realization_seed: int,
    init_state_seed: int,
) -> str:
    """
    Generate output file path for this job (default mode).

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'output' and 'hpc' sections.
    realization_seed : int
        Realization seed for this job.
    init_state_seed : int
        Initial state seed for this job.

    Returns
    -------
    str
        Output file path in format:
        {output_dir}/{job_name}/r{realization_seed}_i{init_state_seed}.h5
    """
    output_config = config["output"]
    hpc_config = config.get("hpc", {})

    output_dir = output_config["output_dir"]
    job_name = hpc_config.get("job_name", "nv_p1_sim")

    # Create job-specific subdirectory
    job_dir = os.path.join(output_dir, job_name)

    filename = f"r{realization_seed}_i{init_state_seed}.h5"
    return os.path.join(job_dir, filename)


def get_output_path_batched(
    config: dict,
    realization_seed: int,
) -> str:
    """
    Generate output file path for batch-init-states mode.

    Parameters
    ----------
    config : dict
        Configuration dictionary with 'output' and 'hpc' sections.
    realization_seed : int
        Realization seed for this job.

    Returns
    -------
    str
        Output file path in format:
        {output_dir}/{job_name}/r{realization_seed}.h5
    """
    output_config = config["output"]
    hpc_config = config.get("hpc", {})

    output_dir = output_config["output_dir"]
    job_name = hpc_config.get("job_name", "nv_p1_sim")

    job_dir = os.path.join(output_dir, job_name)

    filename = f"r{realization_seed}.h5"
    return os.path.join(job_dir, filename)


def get_state_load_path(
    config: dict,
    realization_seed: int,
    init_state_seed: int,
) -> str:
    """Return the per-(realization, init-state) path used to load a
    previously-saved state via ``State.from_file(path)``.

    Layout: ``<input.state_input_dir>/r{rs}_i{is}.psi``. Note: no
    ``<job_name>`` segment — the user is expected to set
    ``input.state_input_dir`` to point at the source job's saved-state
    directory directly (e.g. ``./final_state/<source_job>``).
    """
    in_cfg = config.get("input", {})
    state_input_dir = in_cfg["state_input_dir"]
    filename = f"r{realization_seed}_i{init_state_seed}.psi"
    return os.path.join(state_input_dir, filename)


def get_convergence_path(
    config: dict,
    realization_seed: int,
) -> str:
    """Return the per-realization path for the convergence-vs-n_init record.

    Layout: ``<output.output_dir>/<hpc.job_name>/r{rs}_convergence.h5``.
    """
    output_config = config.get("output", {})
    hpc_config = config.get("hpc", {})
    output_dir = output_config["output_dir"]
    job_name = hpc_config.get("job_name", "nv_p1_sim")
    job_dir = os.path.join(output_dir, job_name)
    return os.path.join(job_dir, f"r{realization_seed}_convergence.h5")


def get_state_save_path(
    config: dict,
    realization_seed: int,
    init_state_seed: int,
) -> str:
    """Return the per-(realization, init-state) path used to persist the
    final state via dynamite's State.save(path).

    Layout: ``<output.state_output_dir>/<hpc.job_name>/r{rs}_i{is}.psi``.
    dynamite will write paired files at ``<path>.vec`` and
    ``<path>.metadata``.
    """
    output_config = config.get("output", {})
    hpc_config = config.get("hpc", {})

    state_output_dir = output_config["state_output_dir"]
    job_name = hpc_config.get("job_name", "nv_p1_sim")

    job_dir = os.path.join(state_output_dir, job_name)
    filename = f"r{realization_seed}_i{init_state_seed}.psi"
    return os.path.join(job_dir, filename)


# ==== AUTOCORR: gating helper (shared by DEFAULT + BATCH branches) ====
def _build_autocorr_inputs(batch_sim, config, realization_seed, times, use_shell):
    """Build the autocorrelation inputs from the ``autocorr`` config section.

    Returns ``(autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps, autocorr_pairwise)``
    or all-None when autocorr is off / nothing is selected. Reuses the realization's cached P1
    Hamiltonian (``batch_sim.get_H_P1()``) for the evolution — no rebuild.

    ``observable`` section (optional; absent -> back-compat single B_loc default):
      - ``default``: named observable (e.g. "B_loc") or null.
      - ``pairwise``: {enabled, components, pairs} -> P1-P1 cross-correlators.
    """
    import numpy as np
    from auto_corr import build_named_observable, expand_pairs, parse_components

    ac_cfg = config.get("autocorr", {})
    none5 = (None, None, None, None, None)
    if not ac_cfg.get("enabled", False):
        return none5

    _, Jzz = batch_sim.get_interaction_matrices()
    autocorr_H = batch_sim.get_H_P1()                 # cached P1 sector (built with H)
    L = len(batch_sim.get_points())

    # hpc.prune_zeros also applies to the t' evolution operator. build_single only prunes H; on
    # CPU noshell H_P1 would otherwise assemble its own unpruned matrix lazily on the first t'
    # evolve (~1.7x slower matvecs). Done here, not in build_single, so runs without autocorr never
    # assemble H_P1 at all. Bit-identical C (only exact 0.0 entries are dropped); idempotent, so
    # harmless when H_P1 is H (hamiltonian.type: P1_only). No-op in shell mode / prune_zeros off.
    if autocorr_H is not None:
        from dynamite_prune import maybe_prune_hamiltonian
        if (config.get("hpc", {}) or {}).get("prune_zeros", False) and not use_shell:
            print("H_P1 (autocorr t' evolution):")
        maybe_prune_hamiltonian(autocorr_H, config, use_shell)

    # Resolve observable selection. No `observable` section -> back-compat B_loc default, no pairwise.
    if "observable" in ac_cfg:
        obs_cfg = ac_cfg["observable"] or {}
        default_name = obs_cfg.get("default", None)
        pw_cfg = obs_cfg.get("pairwise", {}) or {}
    else:
        default_name = "B_loc"
        pw_cfg = {}

    autocorr_A = (
        build_named_observable(default_name, Jzz, use_shell=use_shell)
        if default_name else None
    )
    autocorr_pairwise = None
    if pw_cfg.get("enabled", False):
        autocorr_pairwise = {
            "pairs": expand_pairs(pw_cfg.get("pairs", "all_ordered"), L),
            "components": parse_components(pw_cfg["components"]),
        }

    # No-op: enabled but nothing selected (default null + pairwise off).
    if autocorr_A is None and autocorr_pairwise is None:
        print("Autocorrelation enabled but no default observable and no pairwise -> nothing to record.")
        print("-" * 60)
        return none5

    autocorr_tprime = np.linspace(0.0, ac_cfg["tprime_max"], int(ac_cfg["n_tprime"]))
    # Map requested measurement times (µs) -> nearest main-loop step index in
    # [0, n_steps]. Searches the actual grid rather than assuming t = i*dt, so a
    # non-uniform grid maps correctly; identical to the old round(t/dt) whenever
    # the requested time lands on a uniform grid point.
    snaps = ac_cfg.get("snapshot_times", [times[-1]])
    autocorr_snapshot_steps = {
        int(np.abs(times - float(t)).argmin()) for t in snaps
    }
    parts = []
    if autocorr_A is not None:
        parts.append(f"default={default_name}")
    if autocorr_pairwise is not None:
        parts.append(f"pairwise({len(autocorr_pairwise['components'])} comp x "
                     f"{len(autocorr_pairwise['pairs'])} pairs)")
    print(
        f"Autocorrelation enabled [{', '.join(parts)}]; snapshot steps "
        f"{sorted(autocorr_snapshot_steps)}, n_tprime={len(autocorr_tprime)}, "
        f"tprime_max={ac_cfg['tprime_max']} µs"
    )
    print("-" * 60)
    return autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps, autocorr_pairwise


def run_one_pair(
    config: dict,
    realization_seed: int,
    init_state_seed: int,
    ctx: dict,
) -> bool:
    """
    Build, simulate and save one (realization_seed, init_state_seed) pair.

    This is the body of default mode, factored out so chunk mode can call it in
    a loop. Everything the pair needs is rebuilt from its two seeds:

      * the Hamiltonian, via ``build_single`` -> points -> Jpm/Jzz -> omegas ->
        build_H -> build_mat -> prune. H is a pure function of
        ``realization_seed``, and it is **never** carried over from a previous
        pair (rebuild costs ~2.5 s against a ~16 min pair, so reuse would buy
        0.3% at the risk of a stale H).
      * the observables, from *this* pair's ``get_onsite_disorders()`` — reusing
        a previous pair's operator list would make ``P1 onsite energy`` disagree
        with H and ``total energy`` drift.

    Parameters
    ----------
    config : dict
        Full configuration dictionary.
    realization_seed, init_state_seed : int
        Seeds for this pair.
    ctx : dict
        Validated values shared across pairs, built once by ``main``:
        'use_shell', 'NV_state', 'use_saved_state', 'save_final_state',
        'checkpoint_every', 'total_time', 'dt', 'times', 'evolve_times'.

    Returns
    -------
    bool
        True if this call ran the simulation, False if it was skipped because
        the output already existed (SLURM requeue / chunk re-run).
    """
    from dynamite_simulation import (
        BatchSimulation,
        build_energy_ops,
        set_config_L,
    )

    use_shell = ctx["use_shell"]
    NV_state = ctx["NV_state"]
    use_saved_state = ctx["use_saved_state"]
    save_final_state = ctx["save_final_state"]

    # Early-exit guard: skip already-completed pair on SLURM requeue
    output_path = get_output_path(config, realization_seed, init_state_seed)
    if os.path.exists(output_path):
        print(f"Output already exists, skipping: {output_path}")
        return False
    checkpoint_dir = output_path[:-3] + ".ckpt" if output_path.endswith(".h5") else output_path + ".ckpt"

    print(f"Realization seed: {realization_seed}")
    print(f"Init state seed:  {init_state_seed}")
    print("-" * 60)

    batch_sim = BatchSimulation()

    state_load_path = (
        get_state_load_path(config, realization_seed, init_state_seed)
        if use_saved_state else None
    )

    batch_sim.build_single(
        sim_config=config,
        realization_seed=realization_seed,
        init_state_seed=init_state_seed,
        use_shell=use_shell,
        NV_state=NV_state,
        use_saved_state=use_saved_state,
        state_load_path=state_load_path,
    )

    L = len(batch_sim.get_points())
    set_config_L(L)

    Jpm, Jzz = batch_sim.get_interaction_matrices()
    Omega = config["physical"]["Omega"]
    pairwise = config.get("observables", {}).get("pairwise", False)

    ops, ops_names = build_energy_ops(
        Omega, Jpm, Jzz, pairwise=pairwise, use_shell=use_shell,
        omegas=batch_sim.get_onsite_disorders(),
    )
    observables = list(zip(ops, ops_names))

    print(f"System size L: {L}")
    print(f"Observables ({len(ops_names)}): {ops_names}")
    print("-" * 60)

    # Optional: energy spectral density P(E_i, t) onto the P1 eigenbasis.
    sd_cfg = config.get("spectral_density", {})
    spectral_enabled = sd_cfg.get("enabled", False)
    spectral_eigvecs = None
    spectral_eigvals = None
    if spectral_enabled:
        from spectral_projection import build_p1_eigsystem
        method = sd_cfg.get("method", "eigenvalue_projection")
        print(f"Spectral density enabled (method={method}); diagonalizing P1 Hamiltonian...")
        spectral_eigvals, spectral_eigvecs = build_p1_eigsystem(
            Jzz, Jpm, L, method=method, use_shell=use_shell
        )
        set_config_L(L)  # build_p1_eigsystem restores L, but be explicit
        print(f"P1 eigenbasis: {len(spectral_eigvals)} eigenstates")
        print("-" * 60)

    total_time = ctx["total_time"]
    dt = ctx["dt"]
    times = ctx["times"]

    # ==== AUTOCORR: gating (DEFAULT branch) ====
    (autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps,
     autocorr_pairwise) = _build_autocorr_inputs(
        batch_sim, config, realization_seed, times, use_shell
    )

    final_state_path = (
        get_state_save_path(config, realization_seed, init_state_seed)
        if save_final_state else None
    )

    batch_sim.simulate_single(
        total_time=total_time,
        dt=dt,
        times=ctx["evolve_times"],
        observables=observables,
        checkpoint_dir=checkpoint_dir,
        checkpoint_every=ctx["checkpoint_every"],
        save_final_state=save_final_state,
        final_state_path=final_state_path,
        spectral_eigvecs=spectral_eigvecs,
        spectral_eigvals=spectral_eigvals,
        # ==== AUTOCORR: call args ====
        autocorr_A=autocorr_A,
        autocorr_H=autocorr_H,
        autocorr_tprime=autocorr_tprime,
        autocorr_snapshot_steps=autocorr_snapshot_steps,
        autocorr_pairwise=autocorr_pairwise,
    )

    # Save (cleans up checkpoint dir on success)
    batch_sim.save_single(output_path, checkpoint_dir=checkpoint_dir)
    return True


def _chunk_manifest_path(config: dict, job_index: int) -> str:
    """Return the per-task seed-manifest path: log/<job_name>/manifest_<idx>.txt.

    Written next to the SLURM logs rather than into results/ so it never
    interferes with the r{rs}_i{is}.h5 globbing in process_results.py.
    """
    job_name = config.get("hpc", {}).get("job_name", "nv_p1_sim")
    return os.path.join("log", job_name, f"manifest_{job_index}.txt")


def run_pair_chunk(
    config: dict,
    job_index: int,
    chunk_size: int,
    ctx: dict,
) -> int:
    """
    Run one chunk of pairs serially, writing one result file per pair.

    Walltime guard: before each pair (after the first), stop if the elapsed
    time plus 1.2x the mean observed pair wall would overrun
    ``hpc.time_minutes * hpc.chunk_deadline_frac``. Remaining pairs are left
    for the sweeper (``scripts/chunk_sweep.sh``) to resubmit — SLURM requeues
    neither a clean exit nor a TIMEOUT, so stopping early and being resubmitted
    is what keeps a chunk from losing work at the wall.

    A pair that raises does not abort the chunk; it is reported and the loop
    continues, and the return code is non-zero so the sweeper sees it.

    Returns
    -------
    int
        Process exit code: 0 if every attempted pair succeeded, 1 otherwise.
    """
    t0 = time.perf_counter()
    pairs = job_index_to_pair_chunk(config, job_index, chunk_size)

    hpc = config.get("hpc", {})
    budget_min = hpc.get("time_minutes", hpc.get("hours", 4) * 60)
    deadline_frac = float(hpc.get("chunk_deadline_frac", 0.92))
    budget_s = float(budget_min) * 60.0 * deadline_frac

    print(f"Chunk size:  {chunk_size}")
    print(f"Pairs:       {len(pairs)} -> " + ", ".join(f"r{r}_i{i}" for r, i in pairs))
    print(f"Walltime budget: {budget_min} min x {deadline_frac} = {budget_s / 60:.1f} min")
    print("=" * 60)

    manifest_path = _chunk_manifest_path(config, job_index)
    os.makedirs(os.path.dirname(manifest_path), exist_ok=True)

    n_ran = 0
    n_skipped = 0
    failures: list[tuple[int, int]] = []
    ran_walls: list[float] = []

    with open(manifest_path, "a") as manifest:
        manifest.write(f"# chunk {job_index} size {chunk_size}\n")

        for k, (realization_seed, init_state_seed) in enumerate(pairs):
            elapsed = time.perf_counter() - t0

            # Deadline guard. The first pair always runs: a chunk that does
            # nothing would spin forever through the sweeper.
            if k > 0 and ran_walls:
                projected = elapsed + 1.2 * (sum(ran_walls) / len(ran_walls))
                if projected > budget_s:
                    remaining = ", ".join(f"r{r}_i{i}" for r, i in pairs[k:])
                    print("=" * 60)
                    print(
                        f"DEADLINE: stopping after {k}/{len(pairs)} pairs "
                        f"({elapsed / 60:.1f} min elapsed, projected "
                        f"{projected / 60:.1f} min > {budget_s / 60:.1f} min budget)"
                    )
                    print(f"DEADLINE: remaining pairs: {remaining}")
                    manifest.write(f"# deadline stop, remaining: {remaining}\n")
                    break

            print("=" * 60)
            print(f"PAIR {k + 1}/{len(pairs)}: r{realization_seed}_i{init_state_seed}")
            t_pair = time.perf_counter()
            try:
                ran = run_one_pair(config, realization_seed, init_state_seed, ctx)
            except Exception:
                wall = time.perf_counter() - t_pair
                failures.append((realization_seed, init_state_seed))
                print(f"PAIR FAILED r{realization_seed}_i{init_state_seed} "
                      f"after {wall / 60:.1f} min")
                traceback.print_exc()
                manifest.write(f"FAILED {realization_seed} {init_state_seed}\n")
                manifest.flush()
                continue

            wall = time.perf_counter() - t_pair
            if ran:
                n_ran += 1
                ran_walls.append(wall)
                manifest.write(f"ran {realization_seed} {init_state_seed} {wall:.1f}\n")
            else:
                n_skipped += 1
                manifest.write(f"skipped {realization_seed} {init_state_seed}\n")
            manifest.flush()
            print(f"PAIR DONE r{realization_seed}_i{init_state_seed}: "
                  f"{wall / 60:.2f} min (cumulative "
                  f"{(time.perf_counter() - t0) / 60:.2f} min)")

    total = time.perf_counter() - t0
    print("=" * 60)
    print(f"Chunk {job_index} summary: {n_ran} ran, {n_skipped} skipped, "
          f"{len(failures)} failed, {total / 60:.2f} min total")
    if ran_walls:
        print(f"Mean pair wall: {sum(ran_walls) / len(ran_walls) / 60:.2f} min")
    if failures:
        print("FAILED pairs: " + ", ".join(f"r{r}_i{i}" for r, i in failures))
        return 1
    return 0


def main() -> int:
    """
    Main entry point for single job execution.

    Supports three modes:
        - Default: build + simulate + save for one (realization, init_state) pair.
        - --batch-init-states: build realization once, loop over all init states,
          save averaged results.
        - --chunk-size N: run N consecutive pairs serially, one file per pair.

    Returns
    -------
    int
        Process exit code (non-zero only when a chunked pair failed).
    """
    args = parse_args()

    if args.batch_init_states:
        mode = "batch-init-states"
    elif args.chunk_size:
        mode = f"chunk (size {args.chunk_size})"
    else:
        mode = "default"

    print("=" * 60)
    print("NV-P1 Single Job Execution")
    print("=" * 60)
    print(f"Config file: {args.config}")
    print(f"Job index:   {args.job_index}")
    print(f"Mode:        {mode}")

    # Load configuration
    config = load_config(args.config)

    # GPU initialization (must happen before importing dynamite_simulation)
    use_gpu = config.get("hpc", {}).get("gpu", False)
    use_shell = config.get("hpc", {}).get("use_shell", False)

    # Extra SLEPc options from hpc.slepc_args, e.g. ["-mfn_max_it", "10000"].
    # The Krylov budget evolve() needs grows with ||H|| * dt, so a coarse or
    # log-spaced grid whose last step is much larger than the usual dt can
    # exhaust SLEPc's default cap and raise MaxIterationsError mid-evolution.
    # Absent key = no extra options and, on CPU, no config.initialize call at
    # all, exactly as before.
    extra_slepc = config.get("hpc", {}).get("slepc_args", None)
    if extra_slepc is not None:
        if not isinstance(extra_slepc, list) or not all(
            isinstance(a, str) for a in extra_slepc
        ):
            raise ValueError(
                f"hpc.slepc_args must be a list of strings; got {extra_slepc!r}"
            )

    if use_gpu:
        from dynamite import config as dnm_config
        # -bv_type vecs: SLEPc workaround for slow BV ops on GPU
        # (https://gitlab.com/slepc/slepc/-/issues/72). Affects MFN-based
        # evolve() as well as eigsolve(), so applied unconditionally.
        slepc_args = ["-bv_type", "vecs"] + list(extra_slepc or [])
        dnm_config.initialize(gpu=True, slepc_args=slepc_args)
        print(f"GPU mode: enabled (slepc_args={slepc_args})")
    else:
        print("GPU mode: disabled")
        if extra_slepc:
            from dynamite import config as dnm_config
            dnm_config.initialize(slepc_args=list(extra_slepc))
            print(f"SLEPc args: {list(extra_slepc)}")

    from dynamite_simulation import (
        BatchSimulation,
        build_energy_ops,
        set_config_L,
    )

    sim_config = config.get("simulation", {})

    # Time grid (early failure before any heavy build). Resolved once here and
    # carried in ctx, so no branch re-spells the total_time/dt defaults.
    time_spec = resolve_time_grid(config)
    print(f"Time grid: {describe_time_grid(time_spec)}")
    if time_spec["mode"] == "dt" and not time_spec["dt_divides_total_time"]:
        print(
            f"  WARNING: total_time ({time_spec['total_time']}) is not a "
            f"multiple of dt ({time_spec['dt']}): int(total_time/dt) truncates "
            f"to {time_spec['n_steps']} steps, so the run stops at "
            f"{time_spec['n_steps'] * time_spec['dt']} μs while the recorded "
            f"times axis is labelled up to total_time. Pre-existing behaviour, "
            "preserved; use n_time_points to state the grid exactly."
        )

    checkpoint_every = int(sim_config.get("checkpoint_every_steps", 50))
    checkpoint_every_init_states = int(
        sim_config.get("checkpoint_every_init_states", 1)
    )

    # NV initialization mode (Patch 1).
    # Validation here is hard: any value outside the allowed set raises.
    # "same" is only meaningful when use_saved_state=True (a future patch);
    # for now use_saved_state is not yet wired, so "same" is rejected.
    NV_state = sim_config.get("NV_state", "-X")
    if NV_state not in ("+X", "-X", "same"):
        raise ValueError(
            f"simulation.NV_state must be one of '+X', '-X', 'same'; got {NV_state!r}"
        )
    in_cfg = config.get("input", {})
    use_saved_state = bool(in_cfg.get("use_saved_state", False))
    if NV_state == "same" and not use_saved_state:
        raise ValueError(
            "simulation.NV_state == 'same' requires input.use_saved_state: true "
            "(no loaded state to inherit NV from)."
        )
    if use_saved_state and "state_input_dir" not in in_cfg:
        raise ValueError(
            "input.use_saved_state: true requires input.state_input_dir to be set."
        )
    # NV-reset measurement RNG policy. Validated here (before any SLURM warm-up)
    # by resolving a seed for a representative trajectory; the resolution itself
    # happens per pair inside build_single / simulate_over_init_states.
    #   legacy (default)  init_state_seed + simulation.reset_seed_offset.
    #                     Keyed on the init-state axis and the per-cycle salt
    #                     only, NOT on realization_seed, so all realizations
    #                     sharing an init-state seed draw the same uniform.
    #                     Kept so existing configs reproduce bit-identically.
    #   per_trajectory    [realization_seed, init_state_seed, cycle_index] as
    #                     SeedSequence entropy: independent on all three axes.
    #                     Requires simulation.cycle_index.
    reset_seed_offset = sim_config.get("reset_seed_offset", 0)
    if not isinstance(reset_seed_offset, int) or reset_seed_offset < 0:
        raise ValueError(
            f"simulation.reset_seed_offset must be a non-negative int; "
            f"got {reset_seed_offset!r}"
        )
    from dynamite_simulation import (
        resolve_reset_seed,
        resolve_reset_epsilon,
        resolve_reset_chain_start,
    )
    _probe_seed = resolve_reset_seed(
        config,
        config["sampling"]["point_seed"],
        config["sampling"]["init_state_seed"],
    )
    print(
        f"Reset-seed policy: {sim_config.get('reset_seed_policy', 'legacy')} "
        f"(entropy for the first trajectory: {_probe_seed})"
    )

    # Reset importance sampling (early failure before any SLURM warm-up).
    # Q(m) = (1-eps)P(m) + eps/2; eps = 0.0 reproduces the Born sampler
    # bit-identically. Per-trajectory weights only exist in default/chunk
    # mode; batch mode averages init states in-simulation and cannot apply
    # them. resolve_* raise on bad types/ranges.
    reset_eps, _eps_key_present = resolve_reset_epsilon(config)
    resolve_reset_chain_start(config)
    if reset_eps > 0.0:
        if args.batch_init_states:
            raise ValueError(
                "simulation.reset_sampling_epsilon > 0 is not supported in "
                "batch-init-states mode: per-trajectory importance weights "
                "cannot be applied to init-state-summed accumulators. Use "
                "default or chunk mode."
            )
        if not use_saved_state or NV_state == "same":
            raise ValueError(
                "simulation.reset_sampling_epsilon > 0 requires a reset to "
                "fire: input.use_saved_state: true and simulation.NV_state "
                "in ('+X', '-X')."
            )
    print(
        f"Reset importance sampling: eps = {reset_eps}"
        + (" (off: exact Born sampling)" if reset_eps == 0.0 else "")
    )

    # Final-state save (Patch 2).
    out_cfg = config.get("output", {})
    save_final_state = bool(out_cfg.get("save_final_state", False))
    if save_final_state and "state_output_dir" not in out_cfg:
        raise ValueError(
            "output.save_final_state: true requires output.state_output_dir to be set."
        )

    # Convergence-vs-n_init recording (batch mode only).
    save_convergence = bool(out_cfg.get("save_convergence", False))

    # Onsite-disorder validation (early failure before SLURM warm-up).
    disorder_cfg = config.get("disorder", {}) or {}
    if disorder_cfg.get("onsite_enabled", False):
        if "W" not in disorder_cfg:
            raise ValueError(
                "disorder.onsite_enabled: true requires disorder.W to be set."
            )
        W_val = float(disorder_cfg["W"])
        if W_val < 0:
            raise ValueError(f"disorder.W must be ≥ 0, got {W_val}")

    # Hamiltonian selection (early failure before SLURM warm-up).
    ham_cfg = config.get("hamiltonian", {}) or {}
    _ham_types = ("full_H", "P1_only", "P1+NV-P1_ising")
    if "type" in ham_cfg and ham_cfg["type"] not in _ham_types:
        raise ValueError(
            f"hamiltonian.type must be one of {_ham_types}, got {ham_cfg['type']!r}"
        )

    # Values shared by every pair this task runs (validated exactly once above).
    ctx = {
        "use_shell": use_shell,
        "NV_state": NV_state,
        "use_saved_state": use_saved_state,
        "save_final_state": save_final_state,
        "checkpoint_every": checkpoint_every,
        "total_time": time_spec["total_time"],
        # Only meaningful on a uniform grid; kept for the log lines and the
        # legacy simulate_* signatures.
        "dt": time_spec["dt"] if time_spec["mode"] == "dt" else None,
        # The resolved grid, used to map autocorr snapshot times to step indices.
        "times": build_time_grid(config, time_spec),
        # What actually drives evolve: None on a legacy dt config so the
        # historical literal-dt path runs. See build_evolve_times for why that
        # is not interchangeable with the grid above.
        "evolve_times": build_evolve_times(config, time_spec),
    }

    if args.batch_init_states:
        # --- Batch init-states mode ---
        realization_seed = job_index_to_realization_seed(config, args.job_index)
        sampling = config["sampling"]
        n_init_states = sampling["n_init_states"]
        init_state_seed_base = sampling["init_state_seed"]

        # Early-exit guard: skip already-completed task on SLURM requeue
        output_path = get_output_path_batched(config, realization_seed)
        if os.path.exists(output_path):
            print(f"Output already exists, skipping: {output_path}")
            return 0
        # r{rs}.h5 -> r{rs}.ckpt.h5
        checkpoint_path = (
            output_path[:-3] + ".ckpt.h5" if output_path.endswith(".h5")
            else output_path + ".ckpt.h5"
        )

        print(f"Realization seed: {realization_seed}")
        print(f"Init states:      {n_init_states} (seeds {init_state_seed_base}..{init_state_seed_base + n_init_states - 1})")
        print("-" * 60)

        batch_sim = BatchSimulation()

        # Build realization (Hamiltonian only, no init state)
        batch_sim.build_realization(
            sim_config=config,
            realization_seed=realization_seed,
            use_shell=use_shell,
        )

        # Build observables
        L = len(batch_sim.get_points())
        set_config_L(L)

        Jpm, Jzz = batch_sim.get_interaction_matrices()
        Omega = config["physical"]["Omega"]
        pairwise = config.get("observables", {}).get("pairwise", False)

        ops, ops_names = build_energy_ops(
            Omega, Jpm, Jzz, pairwise=pairwise, use_shell=use_shell,
            omegas=batch_sim.get_onsite_disorders(),
        )
        observables = list(zip(ops, ops_names))

        print(f"System size L: {L}")
        print(f"Observables ({len(ops_names)}): {ops_names}")
        print("-" * 60)

        # Time grid: resolved once in main() and carried in ctx, so the batch
        # and default branches cannot drift apart on defaults.
        total_time = ctx["total_time"]
        dt = ctx["dt"]
        times = ctx["times"]

        # ==== AUTOCORR: gating (BATCH branch) ====
        (autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps,
         autocorr_pairwise) = _build_autocorr_inputs(
            batch_sim, config, realization_seed, times, use_shell
        )

        # Final-state save path template (resolved per-iter inside the loop).
        # We replace the literal {is_seed} placeholder using the same
        # get_state_save_path layout, with the init-state seed substituted in.
        if save_final_state:
            template_probe = get_state_save_path(config, realization_seed, 0)
            final_state_path_template = template_probe.replace(
                "_i0.psi", "_i{is_seed}.psi"
            )
        else:
            final_state_path_template = None

        # State-load template (per-iter resolution mirrors save side).
        if use_saved_state:
            load_probe = get_state_load_path(config, realization_seed, 0)
            state_load_path_template = load_probe.replace(
                "_i0.psi", "_i{is_seed}.psi"
            )
        else:
            state_load_path_template = None

        # Run simulation over all init states
        use_Haar = config.get("sampling", {}).get("use_Haar", False)
        batch_sim.simulate_over_init_states(
            total_time=total_time,
            dt=dt,
            times=ctx["evolve_times"],
            observables=observables,
            n_init_states=n_init_states,
            init_state_seed_base=init_state_seed_base,
            use_Haar=use_Haar,
            checkpoint_path=checkpoint_path,
            checkpoint_every_init_states=checkpoint_every_init_states,
            NV_state=NV_state,
            save_final_state=save_final_state,
            final_state_path_template=final_state_path_template,
            use_saved_state=use_saved_state,
            state_load_path_template=state_load_path_template,
            save_convergence=save_convergence,
            convergence_path=(
                get_convergence_path(config, realization_seed)
                if save_convergence else None
            ),
            # ==== AUTOCORR: call args ====
            autocorr_A=autocorr_A,
            autocorr_H=autocorr_H,
            autocorr_tprime=autocorr_tprime,
            autocorr_snapshot_steps=autocorr_snapshot_steps,
            autocorr_pairwise=autocorr_pairwise,
        )

        # Save averaged results (cleans up checkpoint on success)
        batch_sim.save_realization(output_path, checkpoint_path=checkpoint_path)

    elif args.chunk_size:
        # --- Chunk mode (several pairs per task, serially) ---
        rc = run_pair_chunk(config, args.job_index, args.chunk_size, ctx)
        if rc != 0:
            print("=" * 60)
            print("Job completed WITH FAILURES (see PAIR FAILED lines above)")
            print("=" * 60)
            return rc

    else:
        # --- Default mode (one job per realization+init_state) ---
        realization_seed, init_state_seed = job_index_to_seeds(config, args.job_index)
        run_one_pair(config, realization_seed, init_state_seed, ctx)

    print("=" * 60)
    print("Job completed successfully")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    # Propagate the exit code: a chunk with a failed pair must not look
    # successful to the sweeper.
    sys.exit(main())
