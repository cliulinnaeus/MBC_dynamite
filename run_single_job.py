"""
Run Single NV-P1 Simulation Job
================================
Script executed by each SLURM array task. Takes job index and maps it
to (realization_seed, init_state_seed) for a single simulation run.

Supports two modes:
  - Default: Each job runs one (realization_seed, init_state_seed) pair.
  - --batch-init-states: Each job runs one realization_seed and loops
    over all init states internally, saving averaged results.

Usage:
    python run_single_job.py config.yaml <job_index>
    python run_single_job.py config.yaml <job_index> --batch-init-states

Arguments:
    config      Path to YAML configuration file
    job_index   SLURM array task ID (integer)
"""

import argparse
import os

import yaml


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
def _build_autocorr_inputs(batch_sim, config, realization_seed, total_time, dt, use_shell):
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
    # Map requested measurement times (µs) -> nearest main-loop step index in [0, n_steps].
    n_steps = int(total_time / dt)
    snaps = ac_cfg.get("snapshot_times", [total_time])
    autocorr_snapshot_steps = {
        min(max(int(round(t / dt)), 0), n_steps) for t in snaps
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


def main() -> None:
    """
    Main entry point for single job execution.

    Supports two modes:
        - Default: build + simulate + save for one (realization, init_state) pair.
        - --batch-init-states: build realization once, loop over all init states,
          save averaged results.
    """
    args = parse_args()

    print("=" * 60)
    print("NV-P1 Single Job Execution")
    print("=" * 60)
    print(f"Config file: {args.config}")
    print(f"Job index:   {args.job_index}")
    print(f"Mode:        {'batch-init-states' if args.batch_init_states else 'default'}")

    # Load configuration
    config = load_config(args.config)

    # GPU initialization (must happen before importing dynamite_simulation)
    use_gpu = config.get("hpc", {}).get("gpu", False)
    use_shell = config.get("hpc", {}).get("use_shell", False)
    if use_gpu:
        from dynamite import config as dnm_config
        # -bv_type vecs: SLEPc workaround for slow BV ops on GPU
        # (https://gitlab.com/slepc/slepc/-/issues/72). Affects MFN-based
        # evolve() as well as eigsolve(), so applied unconditionally.
        dnm_config.initialize(gpu=True, slepc_args=["-bv_type", "vecs"])
        print("GPU mode: enabled")
    else:
        print("GPU mode: disabled")

    from dynamite_simulation import (
        BatchSimulation,
        build_energy_ops,
        set_config_L,
    )

    sim_config = config.get("simulation", {})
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
    # Per-cycle salt for the NV-reset measurement RNG. Without it every cycle
    # of a chain reuses the same uniform draw (seed = init_state_seed) to pick
    # the measurement outcome, which correlates outcome with state from the
    # second reset on and biases trajectory-averaged P1 observables. Give each
    # chained-cycle config a distinct value (e.g. 10000 * cycle_index).
    reset_seed_offset = sim_config.get("reset_seed_offset", 0)
    if not isinstance(reset_seed_offset, int) or reset_seed_offset < 0:
        raise ValueError(
            f"simulation.reset_seed_offset must be a non-negative int; "
            f"got {reset_seed_offset!r}"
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
            return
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

        # Get simulation time parameters
        total_time = sim_config.get("total_time", 20.0)
        dt = sim_config.get("dt", 0.02)

        # ==== AUTOCORR: gating (BATCH branch) ====
        (autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps,
         autocorr_pairwise) = _build_autocorr_inputs(
            batch_sim, config, realization_seed, total_time, dt, use_shell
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
            reset_seed_offset=reset_seed_offset,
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

    else:
        # --- Default mode (one job per realization+init_state) ---
        realization_seed, init_state_seed = job_index_to_seeds(config, args.job_index)

        # Early-exit guard: skip already-completed task on SLURM requeue
        output_path = get_output_path(config, realization_seed, init_state_seed)
        if os.path.exists(output_path):
            print(f"Output already exists, skipping: {output_path}")
            return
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
            reset_seed_offset=reset_seed_offset,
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

        total_time = sim_config.get("total_time", 20.0)
        dt = sim_config.get("dt", 0.02)

        # ==== AUTOCORR: gating (DEFAULT branch) ====
        (autocorr_A, autocorr_H, autocorr_tprime, autocorr_snapshot_steps,
         autocorr_pairwise) = _build_autocorr_inputs(
            batch_sim, config, realization_seed, total_time, dt, use_shell
        )

        final_state_path = (
            get_state_save_path(config, realization_seed, init_state_seed)
            if save_final_state else None
        )

        batch_sim.simulate_single(
            total_time=total_time,
            dt=dt,
            observables=observables,
            checkpoint_dir=checkpoint_dir,
            checkpoint_every=checkpoint_every,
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

    print("=" * 60)
    print("Job completed successfully")
    print("=" * 60)


if __name__ == "__main__":
    main()
