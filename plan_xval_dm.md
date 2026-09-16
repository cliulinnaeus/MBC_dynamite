# Plan — cross-validation run vs `../MBC_density_matrix` (dense density matrix)

Status: **awaiting approval**. Nothing submitted, nothing written to `sim_configs/` yet.

## 0. Blockers / spec-vs-repo mismatches found (read first)

Everything in the spec is expressible **except one item**, which I am flagging rather than
substituting, per the instruction.

### 0.1 `reset_sampling_epsilon: 0.1` cannot go on the cycle-1 config

`run_single_job.py:826-840`:

```python
if reset_eps > 0.0:
    if not use_saved_state or NV_state == "same":
        raise ValueError("simulation.reset_sampling_epsilon > 0 requires a reset to "
                         "fire: input.use_saved_state: true and simulation.NV_state "
                         "in ('+X', '-X').")
```

Cycle 1 builds fresh Haar states (`use_saved_state: false`), so **no reset fires in cycle 1**
and the job refuses to start with the epsilon key > 0. In this repo the NV reset is applied
*on load*, at the start of cycles 2-5 — i.e. 4 weighted resets across the 5 cycles, with
cycle 1's NV simply *built* in `-X`.

Proposed mapping (needs your sign-off, it is the only judgement call in this plan):

| Cycle | `use_saved_state` | reset fires | `reset_sampling_epsilon` | `cycle_index` |
|---|---|---|---|---|
| 1 | false (fresh Haar, NV built in `-X`) | no | key **absent** | 1 |
| 2 | true (loads cycle 1) | yes | 0.1 | 2 |
| 3 | true | yes | 0.1 | 3 |
| 4 | true | yes | 0.1 | 4 |
| 5 | true | yes | 0.1 | 5 |

This is not a physics substitution: cycle 1 carries no measurement outcome to weight, so its
weight is 1 by construction, which is exactly what the estimator wants.

### 0.2 `reset_sampling_chain_start: true` on cycle 1 is a no-op, and cycle 2 does not need it

`dynamite_simulation.py:2709-2727` writes a weight sidecar **unconditionally** next to every
saved final state, `cumulative_weight = 1.0` for a fresh run. So cycle 1 emits
`r{rs}_i{is}.psi.weight.json` with W = 1.0, and cycle 2 finds it — the strict missing-sidecar
rule is satisfied without the flag. `chain_start` only ever matters when loading states saved
by a pre-sidecar build (what the eps-pilot had to do).

Proposal: **omit the flag everywhere**, and let cycle 2 read cycle 1's genuine W = 1.0
sidecar. Setting it on cycle 2 instead would be numerically identical (sidecar wins when
present) but would misdescribe the chain. Setting it on cycle 1 is inert (nothing is loaded).

If you would rather I set it literally on cycle 1 anyway (harmless, inert), say so.

### 0.3 numpy/Python version will NOT match the reference

Reference: numpy 2.2.6 / Python 3.10.9. This repo's CPU container (`dynamite.sif`,
`gdmeyer/dynamite`) is **Python 3.11** per CLAUDE.md, numpy version unverified. Per the
caveat, `MakeInteractionMatrices` uses BLAS `npl.norm`, so the NV-P1 `Jzz` row can differ at
~1e-16 relative. I will **not** work around it. Step 2 below measures the actual versions and
they go in the report prominently, alongside the full-precision coupling dump so the other
code can diff the Hamiltonian directly rather than trusting the seed.

### 0.4 Non-blockers, confirmed by reading the code

- **Truncation is already none.** `BatchSimulation.build_single` (the default/chunk path)
  never reads the `prunning:` block — no `PickOutEnsemble`, no dimer cutoff. Only the legacy
  `Simulation.build_simulation` class does (`dynamite_simulation.py:1527`). All 11 P1s are
  evolved. I will still write `prunning:` with explicit nulls and a comment saying it is
  unused on this path.
- **Seeding is exactly as specified, no new seed invented.** `build_single` passes
  `realization_seed` to both `place_points_M_samples` (legacy `np.random.seed`) and
  `_resolve_onsite_disorder` -> `generate_onsite_disorders(seed=realization_seed)`
  (`default_rng`). I am **not** proposing an independent disorder seed.
- `n_time_points: 21` + `time_scale: log` + `time_scale_tau: 1.0` are supported
  (`time_grid.py`), mutually exclusive with `dt`; evolution is incremental over
  `np.diff(times)`, so 20 evolves per cycle.
- `hamiltonian.type` defaults to `full_H`; I will state it explicitly.
- Observables are the 7 collective energy ops (`NV energy`, `NV-P1 energy`, `P1-P1 ZZ`,
  `P1-P1 flip-flop`, `P1-P1 energy`, `P1 onsite energy`, `total energy`). `pairwise: false`.
  `P1 onsite energy` is present, so `total energy` is the post-2026-08-01 definition = <H>.

## 1. Steps

- [ ] **1. Approval of section 0** (blocking).
- [ ] **2. Environment + Hamiltonian dump (deliverables 2 and 4).**
      New `scripts/dump_hamiltonian_inputs.py`: for `realization_seed = 309` (and, free of
      charge, 310-313), call the repo's own `place_points_M_samples`,
      `MakeInteractionMatrices`, `generate_onsite_disorders` and dump
      `points`, `Jzz`, `Jpm` **after** the `* 1e-6` SI->MHz scaling, `omegas`, `box_size`,
      plus `numpy.__version__` / `sys.version`. Output: `.npy` **and** `%.17g` text.
      Runs inside the container as a short SLURM job (not on the login node).
- [ ] **3. Sizing probe.** L=12 (dim 4096) has no BENCHMARKS.md row. One `--chunk-size 5`
      task of the cycle-1 config on `test`/`shared` to measure s/step, setup, MaxRSS.
      Set `est_s_per_step` / `est_setup_s` / `time_minutes` / `mem_mb` from it; append a
      BENCHMARKS.md row afterwards.
- [ ] **4. Configs.** `sim_configs/xval_dm/xval_dm_c{1..5}_L12_W10.yaml`, authored locally,
      committed, pushed, `git pull` on cluster. CPU, `use_shell: false`, `prune_zeros: true`,
      chunk mode. 500 pairs/cycle (5 realizations x 100 init states).
- [ ] **5. Local smoke test.** `submit_jobs.py --local 1` needs Docker Desktop, which is
      **not running** (`docker info` fails). Either start it, or I substitute a 1-task
      cluster probe (step 3 already is one). Your call; I default to step 3 serving as the
      test if Docker stays down.
- [ ] **6. Submit the chain.** `scripts/cycle_chain.sh` via `cycle_chain_controller.sbatch`
      with the 5 configs in order — it enforces cycle K+1 only starts after cycle K is
      complete **on disk** (h5 present, no `.ckpt`, `.vec` + `.weight.json` parity), never
      from `sacct`.
- [ ] **7. Download** `results/xval_dm_c{1..5}_*` and the `.weight.json` sidecars.
- [ ] **8. Aggregate (deliverable 3).** New `scripts/xval_aggregate.py`, local only.
      Per realization, per cycle, per observable, per grid point:
      mean = (1/N) * sum_a W_a O_a  (unnormalized IS estimator, N = 100),
      SEM  = sqrt(Var[W O] / N)  with ddof=1.
      Realizations stay **separate** — `average_over_realizations` is deliberately not called.
      Also emits N_eff = (sum W)^2 / sum W^2, mean W, and per-cycle weight diagnostics.
      Output: one `processed_results/xval_dm/r{seed}_c{k}.h5` per (realization, cycle) plus a
      CSV/text summary.
- [ ] **9. <H> conservation check (deliverable 5).** Worst within-cycle ptp of
      `total energy` over the 21 points, per realization, per cycle, on the weighted mean and
      on the worst single trajectory. Report the between-cycle steps separately (expected,
      reset is non-unitary).
- [ ] **10. Report.** Paths, versions, drift, weight diagnostics. No comparison numbers are
      available to me by design — I report the estimate and its error bars only.

## 2. What I will not do

- Not tune anything. Configs come from the table in the task, sizing from measurement.
- Not average the 5 realizations together.
- Not normalize the IS estimator by sum(W).
- Not touch anything outside `$SCRATCH/MBC_dynamite_gpu` on the cluster.
