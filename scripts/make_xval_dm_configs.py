"""Generate the 5 cycle configs for the density-matrix cross-validation run.

The exercise: 5 disorder realizations x 100 Haar bath states x 5 cooling
cycles at L = 12, cross-checked against an independently written dense
density-matrix code (``../MBC_density_matrix``, C++/DanceQ/Eigen) running the
same five realizations. That code averages exactly, with no sampling; this run
is the typicality estimate of the same quantity, so the two must agree to
within this run's sampling error.

Run from the repo root:  python scripts/make_xval_dm_configs.py

Two things in here are not obvious and are the reason this is a generator
rather than five hand-copied files:

1. **Cycle 1 carries no ``reset_sampling_epsilon`` key at all.** In this repo
   the NV reset is applied *on load*, so cycle 1 (fresh Haar states, NV built
   in ``-X``) has no reset to importance-sample, and
   ``run_single_job.py`` hard-raises on ``epsilon > 0`` without one::

       simulation.reset_sampling_epsilon > 0 requires a reset to fire:
       input.use_saved_state: true and simulation.NV_state in ('+X', '-X').

   So the 4 weighted resets sit at the *starts* of cycles 2-5. Cycle 1's
   trajectory weight is 1 by construction — there is no measurement outcome
   yet to weight — which is exactly what the estimator wants. Note also that
   the mere *presence* of the key marks a config IS-aware and tightens the
   missing-sidecar rule, which is a second reason cycle 1 must not carry it.

2. **``reset_sampling_chain_start`` is deliberately absent everywhere.**
   ``dynamite_simulation.py`` writes a weight sidecar next to *every* saved
   final state, ``cumulative_weight = 1.0`` for a fresh run, so cycle 1 emits
   genuine ``W = 1.0`` sidecars and cycle 2 reads them. The flag only exists to
   excuse a *missing* sidecar when loading states saved by a pre-sidecar build
   (what the eps-pilot had to do). Setting it here would be inert at best and
   would misdescribe the chain at worst.

Everything else is fixed by the cross-validation spec and must not be tuned.
"""

from __future__ import annotations

import os

# --- spec-fixed parameters. Do not tune these toward an expected answer. ---
N_P1 = 11                       # L = 12 including the NV
OMEGA = 2.8284271247461903      # 2 * sqrt(2)
NUMBER_DENSITY_PPM = 100
# Spelled as a string, not a float. YAML 1.1 only recognises a float when it has
# BOTH a decimal point and a signed exponent, so Python's repr of this value
# ("1e-09") round-trips as a *str* and blows up in place_points_M_samples with
# "unsupported operand type(s) for /: 'str' and 'float'". validate() below
# re-parses every generated file to make sure that cannot come back.
D_MIN = "1.0e-9"
W = 10.0
POINT_SEED = 309
N_REALIZATIONS = 5              # realization seeds 309..313
INIT_STATE_SEED = 14
N_INIT_STATES = 100             # init-state seeds 14..113, same set every realization
TOTAL_TIME = 200.0              # microseconds, per cycle
N_TIME_POINTS = 21              # including t = 0 -> 20 evolves
TIME_SCALE = "log"
TIME_SCALE_TAU = 1.0
N_CYCLES = 5
EPSILON = 0.1
NV_STATE = "-X"

# --- sizing. Measured by the L=12 probe (job 46741343); see BENCHMARKS.md. ---
# 5 pairs in 0.94 min = 11.3 s/pair, ~0.42 s/step effective, MaxRSS 75 MB.
# est_s_per_step is padded to 0.6 against `shared`-partition packing, which the
# BENCHMARKS.md noshell rows show can roughly double per-step cost.
PAIRS_PER_TASK = 50             # 500 pairs / cycle -> 10 tasks
TIME_MINUTES = 60               # vs ~13.5 min estimated per chunk: 4.4x margin
MEM_MB = 2048                   # 27x over the 75 MB measured plateau
EST_S_PER_STEP = 0.6
EST_SETUP_S = 3
# The log grid's last step is ~46.8 us, 2.3x the largest step any previous
# production run used. The Krylov budget evolve() needs grows with ||H|| * dt,
# and SLEPc's default cap is not enough: the L=12 sizing probe failed 5/5 pairs
# with MaxIterationsError at step 17/20. Raising the cap is what the error
# message itself prescribes; <H> conservation is the check that it converged.
SLEPC_ARGS = ['-mfn_max_it', '10000']

PREFIX = "xval_dm"
OUT_DIR = "sim_configs/xval_dm"
EMAIL = "cheliu@g.harvard.edu"


def job_name(cycle: int) -> str:
    """Return the ``hpc.job_name`` for a cycle (also its results/ directory)."""
    return f"{PREFIX}_c{cycle}_L12_W10_Omega2.828"


def render(cycle: int) -> str:
    """Render one cycle's YAML.

    Parameters
    ----------
    cycle : int
        1-based cycle index. Cycle 1 builds fresh Haar states; cycles 2+ load
        the previous cycle's saved final states and reset the NV on load.

    Returns
    -------
    str
        The complete YAML document.
    """
    fresh = cycle == 1

    if fresh:
        origin = (
            "Builds fresh Haar bath states with the NV in -X. No reset fires in this\n"
            "# cycle (the reset is applied on *load*), so no importance-sampling key --\n"
            "# see the module docstring of scripts/make_xval_dm_configs.py."
        )
        input_block = "  use_saved_state: false"
        is_block = (
            "  # reset_sampling_epsilon deliberately ABSENT: no reset fires in cycle 1,\n"
            "  # and the key's presence alone would mark the config IS-aware."
        )
    else:
        origin = (
            f"Loads cycle {cycle - 1}'s saved final states, resets the NV -> {NV_STATE} sampling\n"
            f"# from Q = (1-eps)P + eps/2 with eps = {EPSILON}, then evolves {TOTAL_TIME:g} us."
        )
        input_block = (
            f'  state_input_dir: "./final_state/{job_name(cycle - 1)}"\n'
            "  use_saved_state: true"
        )
        is_block = f"  reset_sampling_epsilon: {EPSILON}"

    return f"""\
# Cross-validation vs ../MBC_density_matrix (dense density matrix, C++/DanceQ/Eigen).
# Cycle {cycle} of {N_CYCLES}. GENERATED by scripts/make_xval_dm_configs.py -- edit the
# generator, not this file.
#
# {origin}
#
# {N_REALIZATIONS} realizations x {N_INIT_STATES} Haar init states = {N_REALIZATIONS * N_INIT_STATES} pairs,
# chunked {PAIRS_PER_TASK}/task -> {N_REALIZATIONS * N_INIT_STATES // PAIRS_PER_TASK} tasks.
# Realizations are kept SEPARATE in post-processing: they are five independent
# Hamiltonians and the comparison is per realization.

physical:
  N_p1: {N_P1}
  Omega: {OMEGA}   # 2 * sqrt(2)
  number_density_ppm: {NUMBER_DENSITY_PPM}
  d_min: {D_MIN}

# NO TRUNCATION: all {N_P1} P1s are evolved exactly. This block is inert on the
# default/chunk path -- BatchSimulation.build_single never reads it (only the
# legacy Simulation.build_simulation does) -- and is spelled out with nulls so
# that "no dimer cutoff, no ensemble truncation" is on the record.
prunning:
  dimer_cutoff_ratio: null
  include_single_cutoff: null
  truncate_ensemble: null

hamiltonian:
  type: full_H   # NV drive + NV-P1 Ising + full P1 sector

sampling:
  n_realizations: {N_REALIZATIONS}       # realization seeds {POINT_SEED}..{POINT_SEED + N_REALIZATIONS - 1}
  n_init_states: {N_INIT_STATES}     # init-state seeds {INIT_STATE_SEED}..{INIT_STATE_SEED + N_INIT_STATES - 1}, same set for every realization
  point_seed: {POINT_SEED}
  init_state_seed: {INIT_STATE_SEED}
  use_Haar: true
  pairs_per_task: {PAIRS_PER_TASK}

simulation:
  NV_state: "{NV_STATE}"
  reset_seed_policy: per_trajectory   # entropy [realization_seed, init_state_seed, cycle_index]
  cycle_index: {cycle}
{is_block}
  total_time: {TOTAL_TIME}
  n_time_points: {N_TIME_POINTS}      # INCLUDING t=0 -> {N_TIME_POINTS - 1} evolves
  time_scale: {TIME_SCALE}
  time_scale_tau: {TIME_SCALE_TAU}

input:
{input_block}

observables:
  pairwise: false

disorder:
  onsite_enabled: true
  W: {W}      # drawn from default_rng(realization_seed), the SAME seed as the positions

output:
  output_dir: "./results"
  output_filename: "simulation_results.h5"
  state_output_dir: "./final_state"
  save_final_state: true

hpc:
  job_name: "{job_name(cycle)}"
  partition: "shared"   # non-preemptible, unlike serial_requeue
  account: "yao_lab"
  gpu: false
  use_shell: false
  prune_zeros: true
  time_minutes: {TIME_MINUTES}
  est_s_per_step: {EST_S_PER_STEP}
  est_setup_s: {EST_SETUP_S}
  mem_mb: {MEM_MB}
  slepc_args: {SLEPC_ARGS}   # log grid's 46.8 us final step needs a bigger Krylov budget
  email: {EMAIL}
"""


def validate(path: str, cycle: int) -> None:
    """Re-parse a generated config and assert the values survived YAML.

    Numeric keys are the trap: YAML 1.1 only recognises a float when it carries
    both a decimal point and a signed exponent, so a value emitted as ``1e-09``
    silently becomes a ``str`` and only fails much later, inside the simulation.
    Every numeric key the physics depends on is type-checked here.

    Parameters
    ----------
    path : str
        The generated YAML file.
    cycle : int
        Expected ``simulation.cycle_index``, and the switch for whether the
        importance-sampling key should be present.

    Raises
    ------
    AssertionError
        If any value did not round-trip as the intended type or value.
    """
    import yaml

    with open(path) as fh:
        cfg = yaml.safe_load(fh)

    phys = cfg["physical"]
    for key, want in (
        ("N_p1", N_P1),
        ("Omega", OMEGA),
        ("number_density_ppm", NUMBER_DENSITY_PPM),
    ):
        assert phys[key] == want, f"{path}: physical.{key} = {phys[key]!r}"
    assert isinstance(phys["d_min"], float), (
        f"{path}: physical.d_min parsed as {type(phys['d_min']).__name__} "
        f"({phys['d_min']!r}), not float -- YAML 1.1 float syntax"
    )
    assert phys["d_min"] == float(D_MIN), f"{path}: d_min = {phys['d_min']!r}"

    sim = cfg["simulation"]
    assert isinstance(sim["total_time"], float) and sim["total_time"] == TOTAL_TIME
    assert isinstance(sim["n_time_points"], int) and sim["n_time_points"] == N_TIME_POINTS
    assert sim["time_scale"] == TIME_SCALE
    assert isinstance(sim["time_scale_tau"], float)
    assert sim["cycle_index"] == cycle
    assert sim["reset_seed_policy"] == "per_trajectory"
    assert "reset_sampling_chain_start" not in sim, "see the module docstring"

    # Cycle 1 must NOT carry the epsilon key at all; cycles 2+ must carry it
    # as a float. run_single_job raises on epsilon > 0 without a reset, and the
    # key's presence alone tightens the missing-sidecar rule.
    if cycle == 1:
        assert "reset_sampling_epsilon" not in sim, (
            f"{path}: cycle 1 must not be IS-aware (no reset fires in it)"
        )
        assert cfg["input"]["use_saved_state"] is False
    else:
        eps = sim["reset_sampling_epsilon"]
        assert isinstance(eps, float) and eps == EPSILON, f"{path}: eps = {eps!r}"
        assert cfg["input"]["use_saved_state"] is True
        assert cfg["input"]["state_input_dir"].endswith(job_name(cycle - 1))

    dis = cfg["disorder"]
    assert dis["onsite_enabled"] is True
    assert isinstance(dis["W"], float) and dis["W"] == W

    assert cfg["sampling"]["n_realizations"] == N_REALIZATIONS
    assert cfg["sampling"]["n_init_states"] == N_INIT_STATES
    assert cfg["sampling"]["point_seed"] == POINT_SEED
    assert cfg["sampling"]["init_state_seed"] == INIT_STATE_SEED
    assert cfg["sampling"]["use_Haar"] is True
    assert cfg["hamiltonian"]["type"] == "full_H"
    assert cfg["prunning"] == {
        "dimer_cutoff_ratio": None,
        "include_single_cutoff": None,
        "truncate_ensemble": None,
    }


def main() -> None:
    """Write all N_CYCLES configs into OUT_DIR, then re-parse each to validate."""
    os.makedirs(OUT_DIR, exist_ok=True)
    for cycle in range(1, N_CYCLES + 1):
        path = os.path.join(OUT_DIR, f"{job_name(cycle)}.yaml")
        with open(path, "w") as fh:
            fh.write(render(cycle))
        validate(path, cycle)
        print(f"wrote + validated {path}")

    chain = " ".join(
        os.path.join(OUT_DIR, f"{job_name(c)}.yaml") for c in range(1, N_CYCLES + 1)
    )
    print("\nchain:\n  sbatch --export=ALL,CONFIGS=\"" + chain + "\" \\\n"
          "    scripts/cycle_chain_controller.sbatch")


if __name__ == "__main__":
    main()
