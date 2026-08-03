# Extend the W=10 cooling chain from cycle 10 to cycle 15

Ω = 2√2 MHz, W = 10 MHz, L = 17, 150 realizations × 50 Haar init states, 200 μs per cycle with an
NV → −X reset between cycles. Cycles 1–10 are done (0–2000 μs); the cooling curve has not flattened,
so five more cycles take the trace to 3000 μs.

## State at kickoff (verified 2026-08-01)

- Cycle 10 complete on the cluster: 150 `r{309..458}.h5`, zero `.ckpt.h5`,
  `final_state/cool_cycle10_W10_Omega2.828/` = 15000 files (7500 `.vec` + 7500 `.metadata`).
- Queue empty. `final_state/` = 295 GB, +15 GB per new cycle. Netscratch: 611 TB free, no quota.
- Cluster on `branch-b` at `3628504`, three commits behind local; `scripts/gpu_arch_probe.sh` dirty there.

## `total energy` definition change

`784621b` folded the P1 onsite disorder term into `total energy` and added a `P1 onsite energy`
dataset. Cycles 1–10 predate it. Cycles 11–15 run on the new code:

- legacy-comparable curve = `total energy − P1 onsite energy`
- the corrected `total energy` must be **flat within each cycle** (H is time-independent) — a free
  end-to-end correctness check that has not yet run at production scale on GPU.

Dynamics are unaffected: `hamiltonian.type` defaults to `full_H`, autocorr is off without an
`autocorr:` block. The other five observables are unchanged.

## Steps

- [x] 1. Clone `cool_cycle10_W10_Omega2.828.yaml` → `cool_cycle{11..15}_W10_Omega2.828.yaml`
      (header comment, `hpc.job_name`, `input.state_input_dir` — nothing else)
- [x] 2. `scripts/cool_chain.sh` `CYCLES` default → `"11 12 13 14 15"`; controller comment refreshed
- [x] 3. Local dry run: jobfile for cycle 11 diffs against cycle 10 only in job name, log paths, config path
- [x] 4. Commit and push to `branch-b` (`b8d24f3`, `c4b1b38`)
- [x] 5. Cluster pulled to `c4b1b38`; the only dirty file was a chmod on `scripts/gpu_arch_probe.sh`,
      which the incoming commits do not touch, so the fast-forward was clean
- [x] 6. Chain dry-run passed; controller launched as SLURM job **36693361** on `shared`
- [x] 7. Downloaded. All 5 cycles: 150 h5, 0 ckpt, 7500 `.vec`. ⟨H⟩ peak-to-peak within a cycle
      ≤ 2.9e-12 MHz (tol 1e-6) on all 750 realizations; `sum(parts) − total energy` = 3.1e-15;
      `NV energy[t=0] = −2.0000` exactly on every cycle
- [x] 8. Notebook renamed to `cool_cycles_15_W10.ipynb`: `N_CYCLES = 15`, NaN-padded `P1 onsite energy`,
      derived `total energy (pre-fix def.)`, 2×4 panel grid, and a per-realization ⟨H⟩-conservation
      cell. Verified against the existing 10 cycles — reports 11–15 MISSING until they download.
- [x] 9. BENCHMARKS.md row appended: 50/45/50/40/40 min per cycle, 0 rerun rounds, MaxRSS 294 MB
      median / 398 MB max (n=750), median task 878 s

## Result

The chain ran 21:55 → 01:41 (3h46m) with zero rerun rounds — 4–7× faster per cycle than 6–10, because
the widened `gpu_constraint` landed most tasks on H100/H200 rather than A100.

NV relaxation per cycle keeps shrinking and is close to flat by cycle 15:

```
cycle    end NV     Δ vs prev
   10   -1.1576      -0.01357
   11   -1.1678      -0.01016
   12   -1.1751      -0.00738
   13   -1.1804      -0.00530
   14   -1.1847      -0.00421
   15   -1.1885      -0.00381
```

The new `P1 onsite energy` observable shows something the old runs could not: **the bath's onsite
energy falls within each cycle but rises across cycles.** Within cycle 11 it drops −0.165 MHz; the
NV reset at the cycle boundary puts back more than that, so the cycle-start value climbs
−2.090 → −1.880 from cycle 11 to 15, and ⟨H⟩ climbs −4.747 → −4.267. Per-cycle cooling is shrinking
(−0.165 → −0.117) while the per-reset heating is not, so on this observable the chain is not at a
steady state at 3000 μs. Worth a look before deciding whether more cycles are the right next move.

## Follow-up: 400 μs re-run of cycle 15

Decided against cycles 16–20. The open question is whether relaxation *finishes* inside a 200 μs
cycle, and one double-length cycle answers that directly for ~1/5 the GPU time.

`sim_configs/prod_disorder_sweep/cool_cycle15_t400_W10_Omega2.828.yaml` — cycle 15's config with
`total_time: 400.0` (dt unchanged ⇒ 200 steps / 201 points), its own `job_name`, and
`time_minutes: 90 → 180`. `input.state_input_dir` deliberately still points at cycle 14, so the run
starts exactly where cycle 15 did and its **first 101 points must reproduce cycle 15 to ~1e-12** —
the evolution is deterministic from the loaded states, so this is a free regression check.
Separate `job_name` keeps the 200 μs results and t=200 final states intact.

- [x] Config authored, dry-run clean (jobfile differs from cycle 11's only in name, log paths,
      config path, and `--time`), committed and pushed as `4af5f3b`
- [ ] Cluster `git pull`, verify `final_state/cool_cycle14_W10_Omega2.828/` still has 7500 `.vec`,
      submit `python submit_jobs.py <cfg> --batch-init-states` (single 150-task array, no chain)
- [ ] On-disk completeness: 150 `r*.h5`, 0 `.ckpt.h5`, 7500 `.vec` — never from `sacct`
- [ ] Download; prefix check vs cycle 15, ⟨H⟩ conservation over 200 steps, `NV energy[t=0] = −2.0`,
      201 points, `times[-1] == 400.0`
- [ ] New notebook `cool_cycle15_t400_W10.ipynb`: prefix agreement, 0–400 μs traces, and whether
      the relaxation flattens in 200–400 μs (reuse `stretched_exp` / `fit_stretched` from
      `cool_cycles_W10.ipynb`)
- [ ] BENCHMARKS.md row — first 200-step L=17 entry in the table

## Sizing

Unchanged from cycles 6–10 (BENCHMARKS.md rows 2026-07-31, 2026-08-01): `time_minutes: 90`,
`mem_mb: 2048`. 4.25 step/s on A100, 6.53 on H200; ~30 s setup; MaxRSS 170–382 MB. The extra
`P1 onsite energy` operator is one diagonal expectation per step. Per-cycle wall for 6–10 was
285 / 330 / 270 / 110 / 75 min with zero rerun rounds, so expect roughly 10–20 h for all five.

## Risks

- `gpu_requeue` preemption — jobs carry `--requeue` and checkpoint every init state, so tasks resume.
- `sacct` reports COMPLETED for CUDA aborts. Completion is decided on disk only: `r{s}.h5` present,
  `r{s}.ckpt.h5` absent, exactly 50 `.vec` files.
- The chain halts after 5 rerun rounds on any cycle and writes `chain_report_cycle{k}.txt`; later
  cycles never start on a broken predecessor.
