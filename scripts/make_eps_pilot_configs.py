#!/usr/bin/env python3
"""Generate the epsilon-pilot configs: sim_configs/eps_pilot/eps_pilot_e{TAG}_c{K}_*.yaml.

Pilot sweep for the NV-reset importance-sampling epsilon (see plan.md):
4 arms (eps = 0.02, 0.05, 0.1, 0.2) x 4 chained cycles (K = 2..5), 10 steps at
dt = 20.0. Every arm's cycle 2 loads the existing production cycle-1 final
states, which predate weight sidecars -> reset_sampling_chain_start: true there.
Cycles K > 2 chain within the same arm.

Sample size varies by cycle (SAMPLING_BY_CYCLE):

  cycles 2, 3   1 H seed  (r312) x 400 Haar states, init seeds 14..413
  cycles 4, 5   2 H seeds (r312, r313) x 100 Haar states, init seeds 14..113

The pilot originally ran 2 x 100 everywhere and recommended eps = 0.2 on that
sample, but r312's worst-seed variance ratio was only 0.968 -- close enough to 1
that it could be sampling noise. Cycles 2-3 were therefore extended by 300 init
states (114..413) on r312 alone; r313 converged well (0.931) and is left at 100.
The extension is IN PLACE, same job_name: the unnormalized IS estimator
(1/N) sum W_a*O_a needs all 400 trajectories in one directory, and two dirs of
N = 100 and N = 300 cannot be combined by averaging their averages. The existing
200 files per arm are skipped by run_single_job's existing-output guard.

Cycle-1 states cover init seeds 14..513 on both H seeds already, so the new 300
trajectories need no new cycle-1 run. Those states are on a dt = 2 grid rather
than this sweep's dt = 20, which is immaterial: H is time-independent, so
exp(-iH*200) = [exp(-iH*2)]^100 = [exp(-iH*20)]^10 exactly, and the two differ
only by Krylov solver tolerance (measured at L=11: 1 - |overlap| = 1.4e-14).

Common random numbers across arms: reset_seed_policy per_trajectory keys the
draw on [realization_seed, init_state_seed, cycle_index] only, so all arms share
the same uniform per (trajectory, cycle); epsilon moves only the threshold.

Run locally (no third-party deps), commit the output:
    python3 scripts/make_eps_pilot_configs.py
"""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, "sim_configs", "eps_pilot")

EPSILONS = {"002": 0.02, "005": 0.05, "010": 0.1, "020": 0.2}
CYCLES = (2, 3, 4, 5)
CYCLE1_STATES = "./final_state/traj_conv_cycle1_W10_Omega2.828"

# Per-cycle sample size and chunking. pairs_per_task is sized against the slow
# end of the measured contention range (76 s/step -> 13.2 min/pair, see the hpc
# comments below): 10 pairs = 132 min under time_minutes 180.
SAMPLING_BY_CYCLE = {
    2: {"n_realizations": 1, "n_init_states": 400, "pairs_per_task": 10},
    3: {"n_realizations": 1, "n_init_states": 400, "pairs_per_task": 10},
    4: {"n_realizations": 2, "n_init_states": 100, "pairs_per_task": 20},
    5: {"n_realizations": 2, "n_init_states": 100, "pairs_per_task": 20},
}

# Walltime budget per cycle, matched to pairs_per_task above.
TIME_MINUTES_BY_CYCLE = {2: 180, 3: 180, 4: 360, 5: 360}

# Partition per cycle. Cycles 4-5 keep the value they actually ran on, so
# regenerating them is a no-op diff; the extended cycles move to `shared`
# because `yao` is now fully allocated.
PARTITION_BY_CYCLE = {2: "shared", 3: "shared", 4: "yao", 5: "yao"}

# Per-cycle comment/knob blocks. Cycles 4-5 reproduce the text they actually ran
# with, so regenerating them is a no-op diff -- the only files that change are
# the extended cycles 2-3.
LEGACY_BLOCKS = {
    "sample_desc": "Chunk mode: 200 pairs -> 10 tasks.",
    "n_real_comment": "# H seeds 312, 313",
    "n_init_comment": "# init seeds 14..113 (subset of the saved cycle-1 block)",
    "ppt_comment": "# chunk mode: 200 pairs -> 10 tasks, ~20 x 2.4 min per task",
    "partition_comment": (
        '    # least queued (2026-08-21: 1128 idle CPUs vs 6.5k pending on\n'
        "                      # serial_requeue); controllers stay on shared"
    ),
    "time_comment": (
        "   # yao contention scales with how many pilot arms run at once:\n"
        "                      # ~41 s/step with one arm (job 40792356, 7.3 min/pair)"
        " but ~76 s/step\n"
        "                      # with all four (job 40943209, 13.1 min/pair). At the"
        " slow end a\n"
        "                      # 20-pair chunk needs 263 min, so 240 tripped the 0.92"
        " deadline guard\n"
        "                      # (160 early stops per cycle -> 2 resume rounds); 360"
        " one-shots it."
    ),
}

EXTENDED_BLOCKS = {
    "sample_desc": "Chunk mode: 400 pairs -> 40 tasks (10 already complete).",
    "n_real_comment": "# H seed 312 only (r313 converged at N=100)",
    "n_init_comment": "# init seeds 14..413 (100 existing + 300 added)",
    "ppt_comment": "# chunk mode: 400 pairs -> 40 tasks, ~10 x 13.2 min per task",
    "partition_comment": (
        ' # yao is fully allocated (2026-09-04: 0 idle of 1344);\n'
        "                      # shared has 10.3k idle vs 190 pending and is not\n"
        "                      # preemptible, unlike serial_requeue (10.9k pending)"
    ),
    "time_comment": (
        "   # 10 pairs x 13.2 min = 132 min at the slow end of the\n"
        "                      # measured contention range (76 s/step), i.e. 73% of"
        " budget;\n"
        "                      # the 0.92 deadline guard covers a slower node."
    ),
}

BLOCKS_BY_CYCLE = {2: EXTENDED_BLOCKS, 3: EXTENDED_BLOCKS,
                   4: LEGACY_BLOCKS, 5: LEGACY_BLOCKS}

TEMPLATE = """\
# Epsilon-pilot arm eps = {eps}, cycle {K} (reset n = {n}). GENERATED by
# scripts/make_eps_pilot_configs.py -- edit the generator, not this file.
# Loads {load_desc}, resets NV -> -X sampling from Q = (1-eps)P + eps/2,
# evolves 200 us on the coarse 10-step grid. {sample_desc}

physical:
  N_p1: 16
  Omega: 2.8284271247461903   # 2 * sqrt(2)
  number_density_ppm: 100
  d_min: 1.0e-9

prunning:
  dimer_cutoff_ratio: 1.33
  include_single_cutoff: null
  truncate_ensemble: null

sampling:
  n_realizations: {n_realizations}       {n_real_comment}
  n_init_states: {n_init_states}      {n_init_comment}
  point_seed: 312
  init_state_seed: 14
  use_Haar: true
  pairs_per_task: {pairs_per_task}      {ppt_comment}

simulation:
  NV_state: "-X"
  reset_seed_policy: per_trajectory
  cycle_index: {K}
  reset_sampling_epsilon: {eps}
{chain_start}  total_time: 200.0   # 10 steps at dt = 20.0 (coarse pilot grid)
  dt: 20.0

input:
  state_input_dir: "{state_input_dir}"
  use_saved_state: true

observables:
  pairwise: false

disorder:
  onsite_enabled: true
  W: 10.0

output:
  output_dir: "./results"
  output_filename: "simulation_results.h5"
  state_output_dir: "./final_state"
  save_final_state: true

hpc:
  job_name: "{job_name}"
  partition: "{partition}"{partition_comment}
  account: "yao_lab"
  gpu: false
  use_shell: false
  prune_zeros: true
  time_minutes: {time_minutes}{time_comment}
  est_s_per_step: 76.0
  est_setup_s: 30
  mem_mb: 3072        # traj_conv probe MaxRSS 1.23 GB
  email: cheliu@g.harvard.edu
"""


def job_name(tag: str, K: int) -> str:
    return f"eps_pilot_e{tag}_c{K}_W10_Omega2.828"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    n_written = 0
    for tag, eps in EPSILONS.items():
        for K in CYCLES:
            if K == 2:
                state_input_dir = CYCLE1_STATES
                load_desc = "the production cycle-1 final states (pre-sidecar)"
                chain_start = (
                    "  reset_sampling_chain_start: true   "
                    "# cycle-1 states predate weight sidecars\n"
                )
            else:
                state_input_dir = f"./final_state/{job_name(tag, K - 1)}"
                load_desc = f"this arm's cycle-{K - 1} final states (sidecars present)"
                chain_start = ""
            body = TEMPLATE.format(
                eps=eps,
                K=K,
                n=K - 1,
                load_desc=load_desc,
                chain_start=chain_start,
                state_input_dir=state_input_dir,
                job_name=job_name(tag, K),
                partition=PARTITION_BY_CYCLE[K],
                time_minutes=TIME_MINUTES_BY_CYCLE[K],
                **SAMPLING_BY_CYCLE[K],
                **BLOCKS_BY_CYCLE[K],
            )
            path = os.path.join(OUT_DIR, f"{job_name(tag, K)}.yaml")
            with open(path, "w") as f:
                f.write(body)
            n_written += 1
            print(f"wrote {os.path.relpath(path, ROOT)}")
    print(f"{n_written} configs")


if __name__ == "__main__":
    main()
