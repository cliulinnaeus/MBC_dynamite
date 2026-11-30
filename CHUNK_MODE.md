# `--chunk-size` — run several seeds per core, serially

Default mode gives each `(realization_seed, init_state_seed)` pair its own SLURM array task.
Chunk mode gives each task **N consecutive pairs, run one after another**, writing the same
`r{rs}_i{is}.h5` file per pair.

```bash
python submit_jobs.py <config>.yaml --chunk-size 4 --dry-run   # inspect first
python submit_jobs.py <config>.yaml --chunk-size 4
python submit_jobs.py <config>.yaml --auto-chunk               # derive N from time_minutes
bash scripts/chunk_sweep.sh <config>.yaml                      # submit + resubmit until clean
sbatch --export=ALL,CFG=<config>.yaml scripts/chunk_sweep_controller.sbatch   # unattended
```

Equivalent yaml key: `sampling.pairs_per_task: 4` (the CLI flag wins). Mutually exclusive with
`--batch-init-states`, which already loops init states but *averages* them into one file.

## Why it exists

At the production scale of 150 Hamiltonian seeds × 500 init-state seeds = **75,000 pairs**,
default mode has two problems:

1. **It exceeds SLURM's `MaxArraySize`** (~10,001 on FASRC). The submission is simply rejected.
2. **One 16-minute pair is a poor scheduling unit.** A core should chew through several.

`--chunk-size 4` turns those 75,000 tasks into 18,750 tasks of ~64 min, submitted as two arrays.

## What chunking does *not* change

Chunk `k` covers pair indices `[kN, (k+1)N)` of the same row-major ordering that
`job_index_to_seeds` already used, so **chunking is a pure regrouping of the existing task list**:

- concatenating all chunks reproduces the unchunked pair sequence exactly, in order;
- filenames, file contents and HDF5 attributes are unchanged, so `process_results.py` needs no
  changes and old and new data are directly comparable;
- a chunk may straddle a realization boundary — the Hamiltonian is simply rebuilt from the next
  `realization_seed`.

**H and the observables are rebuilt from the seeds for every pair, and never carried across
pairs.** That is deliberate: setup is ~2.5 s against a ~16 min pair (0.26%), so caching H would
buy nothing measurable while risking a stale H, or an observable list built against a previous
realization's `omegas` — which would make `P1 onsite energy` disagree with H and `total energy`
drift. Measured MaxRSS is flat in chunk size (see below), confirming the rebuild is genuinely cheap.

Safe because every RNG entry point re-seeds on entry, so nothing depends on leftover interpreter
state: positions (`place_points_M_samples`, keyed on `realization_seed`), onsite disorder
(`generate_onsite_disorders`, `realization_seed`), init states (`build_rand_states`,
`init_state_seed`), and the NV-reset draw (`resolve_reset_seed`).

## Sizing

Two yaml knobs, defaulting to the CPU noshell + `prune_zeros` slow-tail numbers from
[BENCHMARKS.md](BENCHMARKS.md):

```yaml
hpc:
  est_s_per_step: 11.0   # slow tail of serial_requeue (mean is 9.54)
  est_setup_s: 3
```

**Autocorrelation runs need a third knob.** Each autocorr snapshot adds
`n_traj × (n_tprime − 1)` small t′ evolves (`n_traj` = 2 for the default `B_loc` observable,
1 + distinct (j, b) static ops for pairwise), which usually dominate the pair:

```yaml
hpc:
  est_s_per_tprime_call: 8.0   # s per t' evolve call; from the "autocorr" STEP TIMING lines
```

    pair = est_setup_s + n_steps × est_s_per_step + n_tprime_calls × est_s_per_tprime_call

There is no default: with autocorr on and the knob unset, sizing raises instead of silently
falling back to the step-only estimate. Snapshots are counted as distinct `snapshot_times`
values (an upper bound).

`submit_jobs.py` prints an estimate at submit time, **hard-errors** if the estimated chunk wall
exceeds `time_minutes`, and warns above 80%. `--auto-chunk` picks the largest N filling ~75% of
the budget: at `time_minutes: 120` with the defaults, that is **N = 4**.

Sizing is deliberately pessimistic — `serial_requeue` node scatter, not the median, is what times
jobs out.

## Walltime guard and the sweeper

Before each pair (after the first), the runner stops if
`elapsed + 1.2 × mean observed pair wall` would pass `time_minutes × hpc.chunk_deadline_frac`
(default 0.92). It prints the remaining seeds and **exits 0**.

That exit code makes the sweeper mandatory rather than optional: **SLURM requeues neither a clean
exit nor a TIMEOUT**, so nothing else would ever run those leftover pairs.
`scripts/chunk_sweep.sh` submits the array, waits for it to drain, decides completeness **from the
filesystem** (a pair is done iff its `.h5` exists, its `.ckpt/` does not, and — when
`save_final_state` — its `.psi.vec` exists), and resubmits only the incomplete chunk indices, up
to `MAX_ROUNDS` (default 5) before halting with a report.

Never `sacct`: the generated jobfile ends in an `echo`, so a container that dies mid-run still
reports `COMPLETED`.

Other runner behaviour:

- A pair that raises does **not** abort the chunk. It prints `PAIR FAILED r{rs}_i{is}`, the loop
  continues, and the task exits non-zero so the sweeper sees it.
- Each task appends its seed list to `log/<job>/manifest_<idx>.txt`.
- Per-pair and cumulative walls are printed as `PAIR DONE` lines, ready for the next BENCHMARKS row.
- Arrays above `hpc.max_array_size` (default 10000) are submitted once per index slice, e.g.
  18,750 tasks → `--array=0-9999` plus `--array=10000-18749`.

## Measured results (job 40442067, `test` partition, L=17, W=10, 100 steps, C=4)

| | chunk 0 (r312) | chunk 1 (r313) |
|---|---|---|
| per-pair wall | 11.18 / 11.35 / 11.21 / 11.18 min | 14.31 / 15.50 / 14.13 / 13.80 min |
| chunk wall | 44.96 min | 57.75 min |
| step rate | 6.66 s/step | 8.23 s/step |
| MaxRSS | **1272 MB** | **1271 MB** |

8/8 pairs ran, 0 failed, no deadline stop, no leftover checkpoints. The r312/r313 spread is
per-realization Krylov variance **on the same node**, not node scatter.

**MaxRSS does not grow with pairs per task.** 1272 MB after four sequential noshell H builds in one
process is the same ~1.23 GB single-pair plateau, so `mem_mb: 3072` holds at any chunk size.

## Reading the STEP TIMING report

Each pair prints its own report. Use the **`mean s`** column for the per-step cost, and cross-check
against the `PAIR DONE` wall and the tqdm `s/step`; all three should agree.

**Logs written before commit `5c9e280` are misleading in chunk mode.** The timing accumulators are
module-level and were not reset between pairs, so `SETUP TOTAL` and the derived `per step` line
were running totals — job 40442067's chunk 0 printed 6.68 → 13.44 → 20.12 → 26.78 s/step across
four pairs whose true cost was flat at 6.55–6.59 s. The `mean s` column was correct throughout
(its denominator accumulated too), as were the wall clock and the progress bar.
`build_single` / `build_realization` now call `_timing_reset()`. Verified at L=17 by job 43923421:
`per step` 6.54 / 6.65 / 6.56 s with `SETUP TOTAL` flat.

The first pair of a chunk pays slightly more setup than the rest (first-touch warm-up:
`H_build_mat` 2.47 s vs 0.96 s in job 43923421), so later pairs are marginally cheaper, not dearer.

## Verification trail

| check | what it proves |
|---|---|
| `tests/chunk_index_check.py` | index math is a pure regrouping; short tails; out-of-range rejected; array slicing; reset-seed policies. Pure Python, 18 assertions |
| `tests/chunk_determinism_check.py` | building `(312,14) → (313,14) → (312,15) → (312,14)` in one process reproduces the first build bit-for-bit across `points`, `Jpm`, `Jzz`, `omegas`, `H`, `psi` |
| `tests/chunk_vs_unchunked_check.py` | chunked output bit-identical to unchunked; seed attrs match filenames; `⟨H⟩` conserved |
| `tests/chunk_runtime_behaviour_check.py` | resume skips finished pairs; deadline guard stops early and exits 0; reset-seed policies stamp the right entropy |
| cluster probe, job 40442067 | all 8 pairs **bit-identical** to `traj_conv_cycle1_W10_Omega2.828`, which was produced unchunked by the pre-chunking code, at full L=17 scale; MaxRSS flat at 1272 MB across 4 pairs |
| cluster probe, job 43923421 | per-pair STEP TIMING is self-contained after the `_timing_reset()` fix (`bench_chunk_timingfix_W10`) |

Run the local ones under Docker:

```bash
docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite \
    sh -c "pip install -q pyyaml h5py tqdm && python tests/chunk_index_check.py"
```

Also probed before building any of this: `config.L` can be re-assigned with live operators (it is
set once per pair), so the per-pair `set_config_L` call is safe.

## NV-reset seeding in chained sweeps

Chunk mode keeps full parity with default mode for chained cycles (`input.use_saved_state`,
`output.save_final_state`). The reset draw is selected by `simulation.reset_seed_policy`:

| policy | entropy | notes |
|---|---|---|
| `legacy` (default) | `init_state_seed + reset_seed_offset` | shared across realizations — all 150 realizations at one init-state seed draw the same uniform. Kept so existing configs reproduce bit-identically |
| `per_trajectory` | `[realization_seed, init_state_seed, cycle_index]` | `SeedSequence` entropy, independent on all three axes. Requires `simulation.cycle_index` |

New chained sweeps should use `per_trajectory`. Every result file records
`reset_seed_policy`, `reset_seed_offset`/`cycle_index`, and — when a reset actually fired —
`reset_seed_entropy`, so a file's convention is readable without its config.

A fresh (non-reload) sweep never triggers a reset, so the policy is inert there.

Storage note for chaining at scale: an L=17 state is ~2 MB, so `save_final_state` over 75,000 pairs
writes ~157 GB per cycle.
