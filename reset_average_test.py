"""Deterministic Born-weighted +/-X reset average over saved init-state files.

Computes the exact ensemble mean that the production stochastic reset
(``dynamite_simulation._nv_reset_on_loaded`` -- one Monte-Carlo outcome per init state)
only *samples*: apply BOTH X-basis projectors to each loaded state, weight the two branch
trajectories by their Born probabilities, then equal-average over init states and over
Hamiltonian (realization) seeds. Same physics as production, no sampling variance.

Reference miniature (qutip, 2 spins):
notebooks/analytics_and_simulation/multi_cycle_cooling_with_2_spins.ipynb

The seed grid comes ENTIRELY from the config's ``sampling`` block -- the same yaml that
generated the saved states -- so there are no seed override arguments.
"""

import os
import re
import sys
import glob
import time

import yaml
from tqdm import tqdm

# dynamite is imported LAZILY (see _init_dynamite): on GPU, config.initialize(gpu=True)
# MUST run before dynamite is first imported, so we cannot import it at module top.
# _init_dynamite injects these names into module globals: BatchSimulation, build_energy_ops,
# sigmax, sigmaz, identity, State, config, np, h5py, _load_state, _save_results_to_hdf5.

_STATE_RE = re.compile(r"r(\d+)_i(\d+)\.psi\.vec$")


def _init_dynamite(config_path):
    """GPU-init (when config ``hpc.gpu`` is true) BEFORE importing dynamite, then inject
    the dynamite-dependent names into this module's globals.

    Mirrors run_single_job.py's import order: ``config.initialize(gpu=True)`` must run
    before dynamite is imported the first time, otherwise dynamite silently comes up in
    CPU mode on a GPU node. Reads the yaml with plain ``yaml.safe_load`` (no dynamite)
    just to see the ``hpc.gpu`` flag.

    Returns the parsed config dict.
    """
    with open(config_path) as f:
        cfg = yaml.safe_load(f)
    if cfg.get("hpc", {}).get("gpu", False):
        from dynamite import config as dnm_config
        # -bv_type vecs: SLEPc workaround for slow BV ops on GPU (affects evolve()).
        dnm_config.initialize(gpu=True, slepc_args=["-bv_type", "vecs"])
    import dynamite_simulation as _ds
    g = globals()
    for name in ("BatchSimulation", "build_energy_ops", "sigmax", "sigmaz",
                 "identity", "State", "config", "np", "h5py"):
        g[name] = getattr(_ds, name)
    g["_load_state"] = _ds._load_state                    # underscore: not re-exported
    g["_save_results_to_hdf5"] = _ds._save_results_to_hdf5
    g["_atomic_write_progress"] = _ds._atomic_write_progress
    g["_load_progress"] = _ds._load_progress
    g["_cleanup_batch_checkpoint"] = _ds._cleanup_batch_checkpoint
    return cfg


def list_init_states_for_seed(state_dir, realization_seed, init_state_seeds):
    """Scan ``state_dir`` for one Hamiltonian seed's saved states ``r{r}_i{i}.psi.vec``.

    Each saved State is a pair ``<base>.vec`` + ``<base>.metadata`` with base name
    ``r{realization_seed}_i{init_state_seed}.psi`` (see run_single_job.py).

    Keeps only ``i`` in the expected config set, and warns loudly about any expected-but-
    missing init state so a partial/crashed cycle is visible rather than silently averaged
    over fewer trajectories.

    Parameters
    ----------
    state_dir : str
        Directory holding the ``.psi.vec`` / ``.psi.metadata`` pairs.
    realization_seed : int
        The single Hamiltonian seed this job processes.
    init_state_seeds : Iterable[int]
        Expected init-state seeds from the config sampling block.

    Returns
    -------
    list[tuple[int, str]]
        ``[(init_state_seed, base_path), ...]`` sorted by init seed. ``base_path`` is the
        ``r{r}_i{i}.psi`` stem (NO ``.vec`` / ``.metadata`` suffix), ready for ``_load_state``.
    """
    r = int(realization_seed)
    i_want = set(int(i) for i in init_state_seeds)

    found = {}
    for vec_path in glob.glob(os.path.join(state_dir, f"r{r}_i*.psi.vec")):
        m = _STATE_RE.search(os.path.basename(vec_path))
        if not m or int(m.group(1)) != r:
            continue
        i = int(m.group(2))
        if i in i_want:
            found[i] = vec_path[: -len(".vec")]  # strip ".vec" -> ".psi" stem

    missing = sorted(i for i in i_want if i not in found)
    if missing:
        print(
            f"WARNING: r{r}: {len(missing)}/{len(i_want)} expected init states missing "
            f"from {state_dir}; averaging over what is present. First few: {missing[:10]}"
        )

    return sorted(found.items())


def project_nv_branches(state, NV_state="-X", eps=1e-12):
    """Split ``state`` into its two NV X-basis measurement branches, Born-weighted.

    NV is site 0. Uses the same projectors as production
    (``dynamite_simulation._nv_reset_on_loaded``):
    ``proj_X = (sigmax(0) + identity())/2``, ``proj_mX = (-sigmax(0) + identity())/2``.
    For each branch: weight = Born probability, project + normalize, then rotate to the
    ``NV_state`` target with ``sigmaz(0)`` when the branch is the opposite eigenstate
    (sigmaz(0) swaps |+x> <-> |-x>). This reproduces production reset-to-target semantics
    deterministically -- both outcomes are re-prepared to NV_state and kept, weighted.

    Parameters
    ----------
    state : State
        Loaded (normalized) init state.
    NV_state : str
        Reset target, ``"+X"`` or ``"-X"`` (default ``"-X"``).
    eps : float
        Drop branches with Born weight below this (avoid normalizing a ~0 vector).

    Returns
    -------
    list[tuple[State, float]]
        ``[(branch_state, weight), ...]`` with weights summing to 1.
    """
    if NV_state not in ("+X", "-X"):
        raise ValueError(f"NV_state must be '+X' or '-X'; got {NV_state!r}")

    proj_X = (sigmax(0) + identity()) / 2      # projector onto NV's |+x> eigenspace
    proj_mX = (-sigmax(0) + identity()) / 2    # projector onto NV's |-x> eigenspace

    prob_X = float(proj_X.expectation(state).real)
    prob_mX = float(proj_mX.expectation(state).real)
    assert abs(prob_X + prob_mX - 1.0) < 1e-10, (
        f"NV X-basis projector probabilities do not sum to 1 "
        f"(prob_X={prob_X:.6e}, prob_mX={prob_mX:.6e}); state may not be normalized."
    )

    branches = []
    for proj, prob, is_target in (
        (proj_X, prob_X, NV_state == "+X"),
        (proj_mX, prob_mX, NV_state == "-X"),
    ):
        if prob < eps:            # branch (near) impossible -> contributes nothing
            continue
        psi = proj * state
        psi.normalize()
        if not is_target:         # wrong eigenstate -> rotate onto the target with sigmaz(0)
            psi = sigmaz(0) * psi
        branches.append((psi, prob))
    return branches


def evolve_track(H, psi0, observables, total_time, dt):
    """Evolve ``psi0`` under ``H`` and measure ``observables`` at every step.

    Mirrors the buffer-swap loop in ``BatchSimulation.simulate_over_init_states``.

    Parameters
    ----------
    H : Operator
        The (built) Hamiltonian for this realization.
    psi0 : State
        Initial state for this trajectory (already projected/reset).
    observables : list[tuple[Operator, str]]
        ``(op, name)`` pairs, e.g. from ``build_energy_ops``.
    total_time, dt : float
        Total evolution time and step size; ``n_steps = int(total_time / dt)``.

    Returns
    -------
    (np.ndarray, dict[str, np.ndarray])
        ``times`` of shape ``(n_steps+1,)`` and ``{name: values(n_steps+1,)}``.
    """
    n_steps = int(total_time / dt)
    times = np.linspace(0, total_time, n_steps + 1)
    traj = {name: np.empty(n_steps + 1) for _, name in observables}

    psi = psi0.copy()
    result_state = psi0.copy()

    for op, name in observables:                     # t = 0
        traj[name][0] = op.expectation(psi).real
    for step in range(n_steps):
        H.evolve(psi, t=dt, result=result_state)
        for op, name in observables:
            traj[name][step + 1] = op.expectation(result_state).real
        psi, result_state = result_state, psi        # swap buffers
    return times, traj


def _accumulate(acc, traj, scale=1.0):
    """acc[name] += scale * traj[name]; initialize acc from traj on first call."""
    if acc is None:
        return {name: scale * arr for name, arr in traj.items()}
    for name, arr in traj.items():
        acc[name] += scale * arr
    return acc


def _divide(acc, denom):
    """acc[name] /= denom (in place); return acc."""
    for name in acc:
        acc[name] /= denom
    return acc


def reset_average_single_seed(config_path, state_dir, realization_seed, total_time, dt,
                              NV_state="-X", pairwise=False, use_shell=False,
                              checkpoint_path=None, checkpoint_every_init_states=5):
    """Deterministic Born-weighted reset average for ONE Hamiltonian seed.

    Processes a single realization seed (one job): rebuild H, build energy observables, and
    for each saved init state of that seed apply both NV X-projectors, Born-weight the two
    branch trajectories, then equal-average over the seed's init states. Averaging across
    Hamiltonian seeds is left to post-processing.

    The init-state seed set is taken from the config's ``sampling`` block -- the same yaml
    that generated the saved states.

    Checkpointing (for preemptible partitions): when ``checkpoint_path`` is set, the
    UNDIVIDED running sum + ``n_init_states_done`` are written every
    ``checkpoint_every_init_states`` init states via ``_atomic_write_progress``. A requeued
    task resumes by loading that sum and skipping the completed init states. Mirrors
    ``BatchSimulation.simulate_over_init_states``.

    Returns
    -------
    (np.ndarray, dict[str, np.ndarray], dict)
        ``times``, ``{observable_name: reset-averaged values vs time}``, and a ``meta``
        provenance dict ready to hand to :func:`save_reset_average`.
    """
    _init_dynamite(config_path)   # GPU-init (if hpc.gpu) + inject dynamite names to globals
    sim = BatchSimulation()
    cfg = sim.load_config(config_path)
    Omega = cfg["physical"]["Omega"]
    smp = cfg["sampling"]
    init_state_seeds = range(smp["init_state_seed"], smp["init_state_seed"] + smp["n_init_states"])

    init_list = list_init_states_for_seed(state_dir, realization_seed, init_state_seeds)
    if not init_list:
        raise RuntimeError(
            f"no saved states for r{realization_seed} matched the config grid in {state_dir}"
        )

    # Rebuild H for this seed; build_realization also calls set_config_L(L) so config.L
    # matches the metadata of the states we are about to load.
    sim.build_realization(cfg, realization_seed, use_shell=use_shell)
    H = sim.get_H()
    omegas = sim.get_onsite_disorders()          # same disorder that built H
    Jpm, Jzz = sim.get_interaction_matrices()
    ops, names = build_energy_ops(Omega, Jpm, Jzz, pairwise, use_shell, omegas)
    observables = list(zip(ops, names))
    L = config.L

    n_steps = int(total_time / dt)
    n_states = len(init_list)
    times = None
    init_accum = None                # {name: array}, UNDIVIDED sum over init states
    n_init = 0
    total_evolves = 0                # branch-trajectories x n_steps, for step-rate
    t_start = time.perf_counter()

    # Ensure the checkpoint's parent dir exists before the loop (the final .h5 dir is only
    # created later by save_reset_average, but checkpoints are written mid-loop).
    if checkpoint_path:
        parent = os.path.dirname(checkpoint_path)
        if parent:
            os.makedirs(parent, exist_ok=True)

    # Resume from checkpoint: restore the running SUM, the times axis, and the count of
    # completed init states. Guard against an empty/zero or fully-done checkpoint.
    if checkpoint_path and os.path.exists(checkpoint_path):
        attrs, datasets = _load_progress(checkpoint_path)
        nd = int(attrs.get("n_init_states_done", 0))
        if 0 < nd < n_states:
            init_accum = {name: np.asarray(datasets[name], dtype=float)
                          for _, name in observables}
            times = np.asarray(datasets["times"])   # times is None until first evolve
            n_init = nd
            print(f"Resumed at init-state {nd}/{n_states} ({checkpoint_path})")

    # Average over this seed's init states -- equal weight. Skip already-done ones on resume.
    for _iseed, base_path in tqdm(
        init_list[n_init:], desc=f"r{realization_seed} init states",
        unit="init", file=sys.stdout, initial=n_init, total=n_states
    ):
        psi0 = _load_state(base_path)            # config.L already set above
        branches = project_nv_branches(psi0, NV_state)   # [(state, born_weight), ...]

        # Born-weighted average of the two +/- branch trajectories.
        per_init = None
        for branch_state, w in branches:
            times, obs_traj = evolve_track(H, branch_state, observables, total_time, dt)
            per_init = _accumulate(per_init, obs_traj, scale=w)   # += w * traj
            total_evolves += n_steps

        init_accum = _accumulate(init_accum, per_init, scale=1.0)
        n_init += 1

        # Periodic checkpoint: write the UNDIVIDED sum. Skip the last init state (the final
        # .h5 is written right after anyway; a full-count ckpt would be ignored on resume).
        if (checkpoint_path and checkpoint_every_init_states > 0
                and n_init % checkpoint_every_init_states == 0 and n_init < n_states):
            _atomic_write_progress(
                checkpoint_path,
                attrs={
                    "n_init_states_done": n_init,
                    "n_init_states": n_states,
                    "realization_seed": int(realization_seed),
                    "L": L,
                    "dt": dt,
                    "total_time": total_time,
                },
                datasets={"times": times, **init_accum},
            )

    init_accum = _divide(init_accum, n_init)     # equal avg over init states
    elapsed = time.perf_counter() - t_start
    rate = total_evolves / elapsed if elapsed > 0 else float("nan")
    print(
        f"reset_average: r={realization_seed} done ({n_init} init states) "
        f"in {elapsed:.1f}s | {total_evolves} branch-steps | {rate:.2f} step/s"
    )

    meta = {
        "reset_method": "born_weighted_deterministic",
        "NV_state": NV_state,
        "realization_seed": int(realization_seed),
        "n_init_states": n_init,
        "L": L,
        "dt": dt,
        "total_time": total_time,
        "pairwise": pairwise,
    }
    return times, init_accum, meta


def save_reset_average(output_path, times, avg, meta):
    """Persist the reset-averaged observables to a flat HDF5 file.

    Same on-disk layout as every other results file in this repo: a root ``times``
    dataset, one flat dataset per collective observable, and pairwise observables under
    ``/pairwise/NV-P1/`` and ``/pairwise/P1-P1/`` -- all handled by reusing
    ``_save_results_to_hdf5``. Because ``avg`` already has the ``{name: array}`` shape of
    ``BatchSimulation._results``, that helper needs no changes.

    ``meta`` is written as root attrs (run provenance); ``reset_method`` marks these files
    as the deterministic Born-weighted average, distinguishing them from stochastic-reset
    results.
    """
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with h5py.File(output_path, "w") as f:
        for k, v in meta.items():
            f.attrs[k] = v
        f.create_dataset("times", data=np.asarray(times))
        _save_results_to_hdf5(f, avg)   # collective (flat) + pairwise (grouped)
    print(f"saved reset average -> {output_path}")


if __name__ == "__main__":
    import argparse

    p = argparse.ArgumentParser(description="Born-weighted deterministic reset average.")
    p.add_argument("config_path", help="sim_configs/*.yaml that generated the states")
    p.add_argument("state_dir", help="dir of r{r}_i{i}.psi.{vec,metadata} pairs")
    p.add_argument("output_path", help="output .h5 path (e.g. .../r{seed}.h5)")
    p.add_argument("--realization-seed", type=int, required=True,
                   help="the single Hamiltonian seed this job processes")
    p.add_argument("--total-time", type=float, required=True)
    p.add_argument("--dt", type=float, required=True)
    p.add_argument("--NV-state", default="-X", choices=["+X", "-X"])
    p.add_argument("--pairwise", action="store_true")
    p.add_argument("--use-shell", action="store_true")
    p.add_argument("--checkpoint-every-init-states", type=int, default=5,
                   help="write a resume checkpoint every N init states (0 disables)")
    args = p.parse_args()

    # Idempotent requeue: a completed task's final result already exists -> skip immediately.
    if os.path.exists(args.output_path):
        print(f"Output already exists, skipping: {args.output_path}")
        sys.exit(0)

    # Checkpoint sits next to the result: r{seed}.h5 -> r{seed}.ckpt.h5
    checkpoint_path = (
        args.output_path[:-3] + ".ckpt.h5" if args.output_path.endswith(".h5")
        else args.output_path + ".ckpt.h5"
    )

    times, avg, meta = reset_average_single_seed(
        args.config_path, args.state_dir, args.realization_seed,
        args.total_time, args.dt,
        NV_state=args.NV_state, pairwise=args.pairwise, use_shell=args.use_shell,
        checkpoint_path=checkpoint_path,
        checkpoint_every_init_states=args.checkpoint_every_init_states,
    )
    save_reset_average(args.output_path, times, avg, meta)

    # Completeness contract: final .h5 is written above; delete the checkpoint AFTER, so a
    # lingering r{seed}.ckpt.h5 always marks an incomplete run.
    _cleanup_batch_checkpoint(checkpoint_path)

    # Correctness check: total energy is conserved (H time-independent).
    if "total energy" in avg:
        te = avg["total energy"]
        print(f"total energy drift (max-min): {float(te.max() - te.min()):.3e}")
