# Plan: NV-field autocorrelation ⟨b_z(t′) b_z(0)⟩ after 0 or 1 cooling cycle — CPU, chunk mode

(Previous plan — r326 P1-bond zeroJ run — all steps complete; see git history of this file, last at 4fc487e.)

## ACTIVE (approved 2026-12-08, CPU chunk mode): fine Ω_d probe scan at W = 0 and W = 5

**Goal.** Resolve the line shape of the ±X probe resonance at √2Ω_d ≈ 4.0 MHz for W = 0 and W = 5, on the same bath
states as the autocorr production (r309–318 × i14–63), so they can be compared with the W = 10 fine scan
(`detect_cycle1_W10_*`, July) and with S₁(±ω) per realization. Today W = 0 / 5 have only a coarse grid (one point on
resonance); there the on-resonance T₋/T₊ is 0.9–3.5 versus 2.6–12.7 at W = 10 (notebook finding 8). Open question:
is the W = 0 / 5 resonance weaker, or narrower than the coarse grid can see?

**Platform (user, 2026-12-08): CPU, chunk mode** — large CPU throughput available.

**Protocol** (identical to the W = 10 fine scan):
- **Cycle 1:** fresh |−X⟩_NV ⊗ |Haar⟩_P1, Ω = 2√2, 200 μs. Save the state.
- **Probe:** load the state and reset the NV to +X or −X by an X-basis measurement. Use the `main` defaults,
  `reset_seed_policy: legacy`, offset 0, ε = 0. This is July's reset (`_nv_reset_on_loaded`, since 2026-05-04;
  seed = init seed).
- **Evolve** 200 μs at Ω_d, dt = 2, and record the 7 collective observables.
- **Fit:** $T_\pm$ from the NV energy, as in the notebook.
- **Runtime settings:** noshell + `prune_zeros`, default-mode pairs, chunked.

**Ω_d grid:** the 13 W = 10 values, √2Ω_d = 3.5, 3.75, 3.875, 3.9375, 3.9625, 3.9875, **4.0**, 4.0125, 4.0375, 4.0625,
4.125, 4.25, 4.5 MHz. Copy the exact floats from `MBC_dynamite_gpu/sim_configs/prod_disorder_sweep/detect_cycle1_W10_*`.
−X at 2√2 is run as an ordinary probe; in July it was the cycle-2 file.

**Sizes.**
- States: 2 W × 500 pairs, plus 50 W = 10 validation pairs.
- Probe: 2 W × 13 Ω_d × 2 resets × 500 pairs = **26 000 pairs** in 52 configs, plus 100 validation pairs.

### Choices (recommendation first; user decided D1 = CPU)
- **D2 Grid: all 13 Ω_d for both W (recommended)**, one 50-init ensemble throughout. Alternative: only the 8 new
  near-resonance points, reusing July's coarse runs for 3.5 / 4.0 / 4.5 (+ 3.75 / 4.25 at W = 5). That saves ~40 %
  (~10 400 pairs), but July's W = 0 used 150 inits from GPU-made states.
- **D3 Partition: `serial_requeue,sapphire,shared` (recommended)**, with `sbatch --test-only` per partition first.
  - Unlike the autocorr runs, these pairs are short (~20–50 min) and checkpoint every 50 steps (`.ckpt` dir per pair).
  - Chunks skip finished pairs (atomic h5) on requeue, so a preemption costs at most half a pair.
  - Controller stays on `shared`.
- **D4 Inits: 50 (recommended)** vs 25.

### Sizing (BENCHMARKS L = 17, noshell + prune, 7 collective obs, dt = 2)
- **Probe pair = 100 steps.**
  - Uncontended: ~9.4 s/step (16 min).
  - Packed: 13–17 s/step median (22–28 min), up to 31–34 s/step (52–57 min). Sources: autocorr 2026-12-07,
    traj_conv 2026-08-19 (16.7–33.5 packed).
  - Estimate ~25 min median → 26 000 pairs ≈ **11 000 core-h** (range 7 000–25 000).
    With ~1 000 cores in parallel that is ~11–25 h of wall time.
- **Chunks:**
  - `pairs_per_task: 6`, `est_s_per_step: 33` (slow tail), `est_setup_s: 3`, `time_minutes: 360`
    (6 × 55 min = 92 % of 360 worst case; the deadline guard + sweeper absorb overruns).
  - → 84 tasks per config, 4 368 tasks total.
  - `mem_mb: 2048` (plateau 1.23–1.31 GB, no autocorr).
- **States:** one 200 μs step with `slepc_args: ['-mfn_max_it','10000']` (as cycle1_state W10: 13–28 min/pair,
  1.20 GB). `pairs_per_task: 6`, `time_minutes: 240`, `est_s_per_step: 1700`.
  1 050 pairs ≈ 350 core-h. States: 2 MB each, 2.1 GB total.

### Steps (each needs your go-ahead)
- [x] **P1 Configs + driver** (2026-12-08). 56 configs (2 state, 52 probe, 2 validation) + `states.txt` / `probes.txt` /
  `validation.txt` lists. Partition `yao,serial_requeue,sapphire,shared` (user asked to include `yao`; at 12:16 it was
  1341/1344 cores busy, mostly one user's 6 h jobs ending 15–18 h today, only 5 jobs pending behind them).
  `multi_chunk_sweep.sh` tested with stub sweeps under bash 5.2 and 4.4 (cluster bash = 4.4, no `wait -n -p`).
  The W = 10 states from job 66888096 are still on the cluster (750 files), so P5 needs no state run. Plan as drafted:
  - New `scripts/make_probe_scan_configs.py` generates `sim_configs/probe_scan/`:
    - `cycle1_state_L17_W{0,5}_Omega2.828.yaml` (W = 0: `onsite_enabled: false`) and
      `cycle1_state_L17_W10_Omega2.828_val.yaml` (r309 only).
    - 52 × `detect_cycle1_W{0,5}_Omega{Ω_d}_reset{p,m}X.yaml`: `input.use_saved_state` from the matching state dir.
    - 2 × `detect_cycle1_W10_Omega2.828_reset{p,m}X_val.yaml`.
  - New `scripts/multi_chunk_sweep.sh` + controller sbatch: runs `chunk_sweep.sh` over a list of configs with at most K
    sweeps at once (K = 13, ≤ 1 100 tasks in flight; lower K if packing slows pairs). Reuses its rerun logic; one
    controller instead of 52.
  - Known wrinkle: when a sweep nears the controller's 3-day limit, `chunk_sweep.sh` hands its config off to a
    single-config controller. That is fine, just noted.
- [x] **P2 Local test** (2026-12-08): `sim_configs/probe_scan/local_*` (L = 9, r309 × i14–15, Ω_d = 2.837, W = 0 and 5):
  12/12 pairs done, no PAIR FAILED/Traceback; NV E(0) = ±Ω_d/√2 exactly; the probe starts from the saved state
  (P1–P1 E(0) ≠ fresh Haar, and +X/−X share one measurement outcome); W = 0 output has no onsite dataset.
  Partition revised (user: "don't put everything on yao"): `serial_requeue,sapphire,shared`, with `yao` added to
  every 4th probe config only (13 of 52; ≲ 3 arrays ≈ 300 tasks on yao at K = 13). Originally planned:
  - state config (2 pairs) → probe config ±X with `--local 1`, for W = 0 and W = 5.
  - Check the h5 and state files exist, there is no `PAIR FAILED`/`Traceback`, and NV energy(t=0) = ±Ω_d/√2.
  - Run `multi_chunk_sweep.sh --dry-run`.
- [x] **P3 Dry runs** (2026-12-08): all 56 exit 0, no warnings. States 125 tasks, 4 h (67 %); probes 100 tasks, 6 h
  (76 %); validation 10 tasks; 2048 MB; `--requeue`. Originally: dry runs of all 57 configs: chunk counts, % of time limit, partition string, slepc args on state configs.
- [x] **P4 Push, then on the cluster:** (2026-12-08) cluster at acd3931; sif + python_libs present; no old dirs.
  - `git pull`; check `dynamite.sif` and `find python_libs -type f | wc -l` (purge).
  - Check `squeue` and that no old dirs share these job names.
  - Run `sbatch --test-only` on serial_requeue / sapphire / shared.
- [x] **P5 Validation (CPU):** (2026-12-08, arrays 210264/210268, `serial_requeue`) **PASS**: 50 + 50 pairs; all 6
  observables match July to ≤ 1.1e-8 rel (NV energy 4e-11). `total energy` now includes the `P1 onsite energy`
  term (July's did not): total − onsite matches July to 4.8e-10. 105–124 min per 5 pairs = 12.6–14.9 s/step.
  Original plan: W = 10 r309 states (50 pairs) → probe ±X at Ω_d = 2√2.
  - The init-averaged NV energy must match July `detect_cycle1_W10_Omega2.828_resetpX/r309.h5` and
    `cool_cycle2_W10_Omega2.828/r309.h5` (GPU, 50 inits) to ≲ 1e-6 relative.
  - Precedent: the CPU-regenerated W = 10 states matched July to 4.4e-9.
  - Also gives the packed step rate for sizing.
- [x] **P6 States** for W = 0 / 5 (2 sweeps); check 500 + 500 states; **download right away** (purge) to
  `final_state/cycle1_state_L17_W{0,5}_Omega2.828/`. (2026-12-08: controller 210466, arrays 210708/210784,
  250/250 COMPLETED, 0 reruns; 500 + 500 states downloaded, md5 match.)
- [x] **P7 Probe scan:** one multi-sweep controller over the 52 configs; watcher for failures and completion;
  BENCHMARKS row. — controller **252362** (`yao,shared`, K = 13), 2026-12-08 14:36 → 12-09 02:57 (12.3 h), exit 0.
  52/52 configs × 500 pairs. 49 configs clean; 3 (W5 2.828 −X, 2.873 −X, 3.005 +X) needed 1 rerun round after
  transient node errors (container `.so` Input/output error on holy7c20204/20504/20511; MPI PML on holy7c20204).
  623 serial_requeue preemptions, all resumed from checkpoints.
- [x] **P8 Download** `results/detect_cycle1_W{0,5}_*` (26 000 small per-pair h5, rsync + md5; never overwrite local).
  `process_results.py` per config → 52 `processed_results/*_averaged.h5` (init means per realization).
  Done 2026-12-09: 52 result + 52 log dirs rsynced into empty local dirs (dry-run leftovers), 457 MB; per-dir md5
  digests match the cluster (52/52); all 26 000 files checked locally (101 points, finite, E_NV(0) sign, onsite
  dataset iff W = 5); 52 `processed_results/*_averaged.h5` (10 realizations × 50 inits, reset weights all 1),
  spot-check vs raw mean 3e-15. Processed files hold the disorder average only; P9 builds per-realization
  init means from `results/`.
- [x] **P9 Analysis.** Extend `nv_field_autocorr_L17_W0_W5_W10.ipynb`:
  - Fine-scan T₋/T₊ for W = 0 / 5 next to W = 10 per realization: peak height, FWHM, and position vs 4.0 MHz.
  - Compare with S₁(+)/S₁(−) on the same grid.
  - Update finding 8.
  Done 2026-12-09: new notebook section "Fine probe scan at W = 0, 5" (cells 26–28) + disorder-average cell
  extended to the fine grid at all W; findings 8 (rewritten) and 9 (new); report §3.6–3.7. Result: contrast
  ≤ 1.7 at W = 0, 2.5–2.6 in 2/8 realizations at W = 5 (FWHM 0.04), 4.5–10 in 5/8 at W = 10 (FWHM 0.025–0.036);
  S₁(+)/S₁(−) at 4.0 MHz has no W trend. Fine W = 5 on-resonance values equal July's coarse W = 5 exactly.

**Resource estimate:** ~11 000 core-h median (7 000–25 000) + ~350 core-h of states; ~2 GB of states and
~0.5 GB of results; ~1–2 days with queueing.

## Side task (2026-12-07): regenerate cycle-1 final states, r309–313 — DONE 2026-12-07

The July cycle-1 states (`MBC_dynamite_gpu/final_state/prod_cooling_L17_Omega2.828_W10`, GPU) were deleted
by the netscratch purge (0 files, checked 2026-12-07); no copy anywhere under `$SCRATCH` or locally.
Regenerate only r309–313 with **one evolve step**: `total_time: 200, dt: 200` → state at t = 200 μs (end
of cycle 1, before the reset; saved after the last evolve, same point as July). Physics as July's
`cooling_W10.yaml`: L = 17, NV → −X, Ω = 2√2, W = 10, Haar P1, `save_final_state: true`.
CPU noshell + `prune_zeros` on `shared` (as the pilot), 1 pair per task.

- **Inits: 50 (chosen)** (i14–63, = July detection runs; pilot's i14–23 ⊂) → 250 tasks, ~0.5 GB;
  or 10 (i14–23, = autocorr pilot) → 50 tasks, ~0.1 GB.
- **Cost:** Krylov work ∝ t·‖H‖, so one 200 μs evolve ≈ 100 × dt = 2 steps minus per-step
  measurement overhead → est ≤ 100 × 17 s = 28 min/pair (pilot slow node). `time_minutes: 90`,
  `mem_mb: 3072`. 250 tasks ≈ 120 core-h worst case (50 tasks ≈ 25).
- **Not bit-identical to July** (CPU image vs GPU); agreement expected at Krylov tolerance.

Steps (each needs approval):
- [x] S1 configs (50 inits, user 2026-12-07): `sim_configs/nv_field_autocorr/cycle1_state_L17_W10_Omega2.828.yaml`
      (5 r × 50 i = 250 tasks, 1 step, est 28.4 min / 90) + local `local_cycle1_state_L9.yaml` (1 step) and
      `local_cycle1_state_L9_ref100.yaml` (100 × dt = 2), 2 r × 2 i each
- [x] S2 local test (Docker, L=9, 2026-12-07). First try: one 200 μs evolve → `MaxIterationsError` on all
      4 pairs (default MFN cap) → added `hpc.slepc_args: ['-mfn_max_it', '10000']` (validated at dt = 100,
      L=17, BENCHMARKS 2026-11-02). Then 4/4 ran: vs 100 × dt = 2, 1 − |⟨ψ₁₀₀|ψ₁⟩| ≤ 9e-14, phase ≤ 2e-12,
      max |Δψ| ≤ 9e-9; observables at t = 200 agree to 7e-9; ⟨H⟩ ptp 1e-13. Layout OK
      (`.psi.vec` / `.psi.metadata` / `.psi.weight.json`, cumulative_weight 1.0).
      Side finding: `submit_jobs.py --local` returns 0 even when the container's runner exits 1.
- [x] S3 dry run (2026-12-07): 250 tasks, array 0-249, `shared`, 01:30:00, 3072 MB, `--requeue`, chunk size 1,
      est 28.4 min/pair (32%), jobfile propagates exit code
- [x] S4 pushed eec8a0c..8d7d339; cluster `git pull` → 8d7d339, clean tree. `dynamite.sif` present (Nov 30
      rebuild, 201 MB), `python_libs/` 1689 files (numpy 1.26.4, h5py 3.16.0, pyyaml 6.0.3, tqdm 4.70.0).
      Queue empty; no old `log/` / `results/` / `final_state/` dirs for this job name
- [x] S5 submitted 2026-12-07 10:28: array **66888096** [0-249] on `shared`. Pending `PartitionDown`: at submit
      every partition (shared, sapphire, serial_requeue, test) was State=DOWN (cluster-wide; nodes still
      running existing jobs) — starts automatically when partitions come back
- [x] S6 all 250 COMPLETED (started 12:48 after maintenance, done 13:29): 250 × (.vec 2097160 B + .metadata + .weight.json),
      exit 0 everywhere, 0 PAIR FAILED, pair 13.4–28.4 min (median 19.8), MaxRSS 1.20 GB; `.err` = Apptainer INFO only
- [x] S7 rsync → local `final_state/`, `results/`, `log/cycle1_state_L17_W10_Omega2.828/`; md5 match on all 1000
      state + h5 files. Check: t = 200 observables vs the 100-step pilot (50 shared pairs) max |Δ| 4.4e-9. **Done.**

## Goal

Noise seen by the NV from the P1 bath, before and after one cooling cycle:

    C(t′) = ⟨ψ| e^{iH_pp t′} b_z e^{−iH_pp t′} b_z |ψ⟩,        b_z = Σ_i (Jzz[0,i]/4) σ_z^i

- `|ψ_0⟩ = |−x⟩_NV ⊗ |Haar⟩_P1`. **0 cycles:** ψ = ψ_0 (≈ infinite-temperature bath). **1 cycle:** evolve
  full H for T, then NV reset → ψ_1 (see the shortcut below).
- `H_pp` = P1 sector of H: P1–P1 Ising + flip-flop + onsite ω_i σ_z/2 (D2).
- C is complex (Re = symmetrized noise, Im = response). Spectrum S(ω) = FFT of C, done downstream.
- Average: Haar init states (typicality) → realizations.
- **CPU noshell + `prune_zeros`, chunk mode.** No chained jobs, no multi-cycle code (decided
  2026-11-30; can be added later if n ≥ 2 is ever needed).

## Key physics shortcut — why 1 cycle needs no reset code

b_z and H_pp act trivially on the NV, so C depends only on ρ_P1. A non-selective NV measurement leaves
ρ_P1 unchanged, so averaged over Born-sampled outcomes, **C after the reset = C at the end of cycle 1
before the reset**, exactly. So "after 1 cycle" is simply the existing autocorr snapshot at t = T of a
fresh run. It has the same mean and strictly lower variance than sampling the reset. Test T1 checks the
identity deterministically: Σ_m p_m C(ψ_m) = C(ψ) to 1e-12.

## Reuse audit — the existing pipeline already does the physics

| Piece | Where | Status |
|---|---|---|
| b_z | `auto_corr.build_Bloc` — `Σ Jzz[0,i]/4 σ_z(i)`; the physical minus sign is baked into `Jzz` (`build_H` docstring), so this **is** `−Σ J^i/4 τ_z^i`. C is sign-invariant anyway. | as-is (`observable.default: B_loc`) |
| C(t′) kernel | `auto_corr.compute_autocorr` — incremental dt′ stepping | as-is |
| H_pp | `BatchSimulation.get_H_P1()` — cached P1 sector from `build_H(return_p1=True)` | needs prune (gap 1) |
| Snapshot at t | `simulate_single` autocorr hooks (step 0 and in-loop), `autocorr.snapshot_times` | as-is |
| h5 output | `/autocorr/{tprime, snapshot_times, default/C (n_snap, n_t′)}` | as-is |
| Chunk mode | `run_pair_chunk` → `run_one_pair`; deadline guard; sweeper | as-is |

Gaps (all small):
1. **`H_P1` is not pruned** under `hpc.prune_zeros` (only `H` is). On CPU noshell its matrix is built
   lazily on first evolve, unpruned → ~1.7× slower t′ evolution.
2. **Chunk sizing ignores the t′ evolves.** `submit_jobs.estimate_pair_seconds` =
   `est_setup_s + n_steps × est_s_per_step`. Here the t′ evolves are most of the cost, so the sizing
   check and `--auto-chunk` would under-estimate by 2–5× and the deadline guard would trip every chunk.
3. **No STEP TIMING entry for autocorr** → per-t′-call cost c can't be read from the per-pair report.
4. **`process_results.py` skips the `/autocorr` group.**
5. Autocorr has never run at L=17, in chunk mode, or in production → no benchmark, no chunk-mode test.
6. No analysis notebook.

### Chunk-mode track record in this repo (memory + BENCHMARKS.md + git)

| Run | Setup | Lesson used here |
|---|---|---|
| `bench_chunk_cpu_W10` (job 40442067, `test`) | 2 tasks × 4 pairs, L=17 W=10, 100 steps | 11.2–14.4 min/pair uncontended (6.7–8.2 s/step); **MaxRSS flat 1.27 GB** in chunk size; bit-identical to unchunked |
| `traj_conv_cycle{1,2,3seedfix}_initseed514` | 250 tasks × 4 pairs on `yao` | **packing**: ~100 noshell tasks/node saturate memory bandwidth → 16.7–33.5 s/step vs 6.8 alone. **Budget ~25 s/step, or de-pack via fat `mem_mb`.** 120 min cap tripped the deadline guard; 240 min fixed it |
| ε-pilot (`eps_pilot_e*_c{2..5}`) | 3200 pairs, 20 pairs/task, `yao` | per-step cost **doubles from 1 → 4 of our own arrays running**; 240 min tripped the guard every chunk, 360 min ran one-shot |
| `traj_conv_cycle{1,2}` (default mode, `serial_requeue`) | 1000 tasks | slow tail ≈ 1.6× the `test` probe; final h5 write not atomic → validate files open, don't just count |
| r313 / r326 zeroJ, `prod_L17_pairwise_t200` | chunk mode, `serial_requeue` | launch: `sbatch -D $SCRATCH/MBC_dynamite --export=ALL,CFG=<cfg> scripts/chunk_sweep_controller.sbatch` |

Fixes already in: per-pair STEP TIMING reset (`5c9e280`, read the `mean s` column), sweeper `squeue -u`
guard (`30c5600`), sweeper runs from any checkout (`6a4d015`).

## Changes (no new modules)

1. **H_P1 prune** — in `run_single_job._build_autocorr_inputs` (runs only when autocorr is on, so
   non-autocorr runs pay no memory): `H_P1.build_mat()` + `maybe_prune_hamiltonian(H_P1, config, use_shell)`.
   Bit-identical C (T5).
2. **Autocorr-aware sizing** — `submit_jobs.estimate_pair_seconds`:

       pair_s = est_setup_s + n_steps × est_s_per_step
              + n_snap × 2 × (n_tprime − 1) × est_s_per_tprime_call     # n_snap = len(snapshot_times)

   New knob `hpc.est_s_per_tprime_call`. **Hard error** if autocorr is on and the knob is missing.
   `check_chunk_sizing` prints the evolve and t′ terms separately.
3. **STEP TIMING** — `_add("autocorr:snapshot", …)` around each snapshot in the `simulate_single` hooks,
   plus a derived per-call line (snapshot / (2·(n_tprime−1))) → c straight from the report.
4. **`process_results.py`** — unpack `/autocorr` → `autocorr B_loc` (n_snap, n_t′) complex, averaged
   by the generic per-key mean; `autocorr tprime` / `autocorr snapshot_times` treated as axes (copied
   and grid-checked, not averaged); keep the per-realization init-averaged C for realization-resolved spectra.
5. **Docstring/config notes** — b_z ≡ B_loc; the snapshot at T = "after 1 reset" (shortcut above).

## Configs — `sim_configs/nv_field_autocorr/`

**1 cycle (production):**
```yaml
sampling: {n_realizations: 150, point_seed: 309, n_init_states: 50, init_state_seed: 14, use_Haar: true,
           pairs_per_task: <Step 6>}
simulation: {NV_state: "-X", total_time: 200.0, dt: 2.0}
disorder: {onsite_enabled: true, W: 10.0}
autocorr:
  enabled: true
  observable: {default: B_loc}        # = b_z
  tprime_max: 100.0
  n_tprime: 1001                      # dt' = 0.1 us (D5, revised)
  snapshot_times: [200.0]             # end of cycle 1 = after 1 reset (in mean)
output: {save_final_state: false}
hpc: {partition: serial_requeue, gpu: false, use_shell: false, prune_zeros: true, time_minutes: 360, mem_mb: 3072,
      est_s_per_step: 25, est_s_per_tprime_call: 8, est_setup_s: 3}   # placeholders until Step 6
```
**0 cycles (reference):** the same, except `n_init_states: 2`, `total_time: 2.0`, `dt: 2.0`,
`snapshot_times: [0.0]`. The time grid needs ≥1 step, so one throwaway 2 μs step (~25 s) is evolved.
No code change.

## Decisions (user, 2026-11-30)

- **D1 ✔** "after 1 cycle" = snapshot at t = T just before the reset (exact in mean, lower variance).
- **D2 ✔** H_pp includes onsite disorder ω_i (= `get_H_P1()`).
- **D3 ✔** L=17, W=10, Ω=2√2, T=200 μs, dt=2, NV→−X. W / Ω scans deferred to a later plan.
- **D4 ✔ → revised 2026-12-01: 150 r × 10 Haar inits = 1500 pairs** (paired design, D8).
  **→ revised 2026-12-07 (user): 10 r (309–318) × 50 Haar inits (14–63) = 500 pairs.** Each realization is
  analysed individually (no disorder average). Pilot hole band [−4.5, −3.5] MHz: σ_init ≈ 17 % per pair,
  σ_real ≈ 0 → per-realization hole-depth SEM ≈ 2.4 % at 50 inits. Cost: 362 min/pair est, ≤ 3.0k core-h.
- **D5 ✔ → revised by the Step 3 measurement (2026-11-30): `n_tprime = 1001` (dt′ = 0.1 μs)**,
  `tprime_max = 100 μs`. The approved dt′ = 0.2 (Nyquist 15.7) aliases: onsite ω_i is uniform in
  [−W, W], so flip-flop detunings reach 2W = 20 rad/μs, not W. L=9 vs a dt′ = 0.05 reference: dt′ = 0.2
  → 12% in-band L2 error in S_c(ω) (4% near √2Ω); dt′ = 0.1 → 0.2% (<0.1% near √2Ω). This doubles the
  t′ cost. If the pilot shows C flat by ~50 μs, `tprime_max: 50` at dt′ = 0.1 restores the original cost.
  **→ revised 2026-12-07 (user): `tprime_max = 200 μs`, `n_tprime = 2001`** (dt′ = 0.1 kept). The July
  detection scan (`MBC_dynamite_gpu/results/detect_cycle1_W10_*`, same seeds 309–458) has a T₋/T₊ peak
  0.025–0.028 MHz wide (FWHM in √2Ω_d) per realization; a 100 μs rectangular window resolves 0.038 MHz,
  200 μs → 0.019. Cost: 4000 t′ calls per snapshot, pair est 362 min (17 s/step, 2.5 s/call, pilot max
  on shared), `time_minutes: 540` (67%); ≈ 1500 × 6 h ≈ 9k core-h.
- **D6 ✔** CPU noshell + `prune_zeros`, chunk mode.
- **D7 ✔ dropped** (no chained / multi-cycle runs).
- **D8 ✔ → revised 2026-12-01: paired**, `snapshot_times: [0.0, 200.0]` in every pair, no separate
  reference run. The L=17 test showed ΔC (1 − 0 cycles) ≈ 5e-4 but an init-to-init offset ≈ 2e-3 in
  ⟨b_z²⟩ = C(0); only same-init differences cancel it. (Old plan (a): separate 150 r × 2 i reference.)
- **D9 ✔** size from the packed budget, `mem_mb: 3072`.

## How the t′ evolution works (no Heisenberg operators)

Never form b_z(t′). Move both time-evolution operators onto states:

    C(t′) = ⟨ψ| e^{iHt′} b_z e^{−iHt′} b_z |ψ⟩ = ⟨φ(t′)| b_z |χ(t′)⟩,
    φ(t′) = e^{−iH_pp t′} |ψ⟩,     χ(t′) = e^{−iH_pp t′} b_z|ψ⟩

Two state trajectories, each advanced by dt′ per grid point with `H_pp.evolve(…, t=dt′)` (incremental, so
the Krylov cost doesn't grow with t′), then one `b_z.dot(χ)` and one inner product per point. That is
`auto_corr.compute_autocorr` as it stands. Cost per snapshot = 2·(n_tprime − 1) evolve calls.

## Resource estimate (pre-pilot; replaced by the Step 6 measurement)

Measured chunk-mode inputs (L=17, W=10, noshell + prune, 7 collective obs, dt=2): **6.7–8.2 s/step
uncontended** (`test`), 9.5 mean / 11 slow tail on `serial_requeue`, **~25 s/step budget when packed on
`yao`**; ~2.5 s setup per pair; MaxRSS 1.27 GB, flat in chunk size.

**Only unknown: per-t′-call cost c.** A dt′=0.2 call still pays a minimum Krylov basis. My guess is
c ≈ 0.7–2.2 s uncontended (~1/10–1/3 of a dt=2 step), ×3.7 packed → 2.6–8.2 s.

**Measured (Step 6a, `test` node):** 10.7 s/step, **c = 1.96 s/call**, 65 min/snapshot, 149 min/pair with
2 snapshots, MaxRSS 1.43 GB.

**Partition (2026-12-01, D10, revised same day):** `shared`. First choice was `serial_requeue`
(37.7k idle, started 85 tasks in <1 min on 2026-11-06), but pilot 65263935 sat 25 min behind ~3.7k
higher-priority jobs (our fairshare ~0.09; none of 370 recent starts had priority as low as ours);
`sbatch --test-only` projected serial_requeue Dec 4, shared same day 17:01, sapphire Dec 3, yao 12:46
(user keeps yao free). User chose shared: non-preemptible, so no lost pairs. Sizing kept at
node-speed tail ≈ 1.6× test node → 17 s/step, 3.2 s/call.

| Run | per pair (`test`, measured) | per pair (1.6× tail, est) | pairs | core-h |
|---|---|---|---|---|
| Paired 0+1 cycle, 2 snapshots × 2000 calls | **149 min** | **242 min** | 1500 | **3.7k–6.1k** |

- `time_minutes: 360`, **1 pair/task**, est 242 min = 67% → 1500 tasks (pilot 50).
- Memory: 1.27 GB plateau + H_P1 noshell matrix (~160 MB pruned) + 2 extra state vectors → ~1.5 GB;
  ask **`mem_mb: 3072`**. Never lower it for retries (plateau is set at build time).
- Autocorr runs aren't checkpointed: a node failure or deadline stop loses only the in-flight pair;
  requeue plus the sweeper rerun it, and finished pairs are skipped.
- Partition: `shared` (D10).

## Steps

### Step 1: Code (local) — one commit each
- [x] 1a H_P1 prune in `_build_autocorr_inputs` — verified L=7 (Docker): H_P1 2048 → 1088 entries, C bit-identical (max diff 0.0)
- [x] 1b autocorr-aware `estimate_pair_seconds` + `est_s_per_tprime_call` knob + hard error + split print;
      CHUNK_MODE.md sizing section — `estimate_pair_breakdown` / `autocorr_tprime_calls`; with placeholders
      (25 s/step, 8 s/call) 1-cycle pair = 175 min → `--auto-chunk` 1; reference 134 min → 2
- [x] 1c STEP TIMING `autocorr:snapshot` + per-call line — `autocorr (t' loop)` section: snaps, calls, s/call;
      checked default/batch/chunk at L=7 (200/400/200 calls; s/call ≈ ¼ of a dt=2 step)
- [x] 1d `process_results.py` `/autocorr` loader + axes — keys `autocorr default C` (n_snap, n_t′),
      `autocorr default C by realization` (n_real, n_snap, n_t′) + `autocorr realization_seeds`; axes
      `autocorr tprime` / `snapshot_times` copied + equality-checked. Chunk-averaged == batch-averaged C
      (diff 0.0, L=7); MBC_batch_check / test_batch_init_L4 reprocess bit-identical to stored outputs
- [x] 1e docstring/config notes (b_z ≡ B_loc, snapshot at T = after 1 reset)
- [x] 1f tests — all pass (Docker / host):
      `tests/nv_field_autocorr_check.py` T1 reset identity Σ p_m C_m = C_pre to 3e-15 (single branch
      differs by 0.14); `_nv_reset_on_loaded` outcomes == manual branches. T2 (H − H_noNV) = σ_z(0)·b_z to
      5e-15, C(0) = ⟨b_z²⟩, Im C(0) ~1e-17. T4 reference config via runner == compute_autocorr(Haar) exactly.
      T5 prune 704 → 384 entries, C identical. `chunk_runtime_behaviour_check.py` D (T3): per-pair C,
      80 calls/pair, H_P1 pruned per pair, resume bit-identical, chunked == unchunked (checker now recurses
      into groups). `chunk_index_check.py` §7 (T6): estimator arithmetic + missing-knob error.
      Also fixed two pre-existing A2 bugs (first-pair warm-up false alarm; missing `fresh()`)

### Step 2: Configs — `sim_configs/nv_field_autocorr/`
- [x] `local_nv_field_autocorr_L9.yaml` (L=9, 2 r × 2 i, `pairs_per_task: 2`, `snapshot_times: [0, 200]`;
      aliasing check: n_tprime 501 vs 2001)
- [x] `test_nv_field_autocorr_L17.yaml` (`test` partition, 2 tasks × 1 pair r309 i14–15,
      `snapshot_times: [0, 200]` → c on both the Haar and the cooled state in one job)
- [x] `pilot_nv_field_autocorr_L17_W10_Omega2.828_n1.yaml` (5 r × 10 i = 50 pairs)
- [x] `nv_field_autocorr_L17_W10_Omega2.828_n1.yaml` (paired, 150 r × 10 i; was 1 cycle 150 r × 50 i)
- [x] ~~`nv_field_autocorr_L17_W10_Omega2.828_n0.yaml` (reference, 150 r × 2 i)~~ removed (paired design)

### Step 3: Local test
- [x] Tests 1f in Docker (all pass); `submit_jobs.py <local L9> --local 2`: 4 pairs, 2000 t′ calls each,
      H_P1 pruned per pair; processed → `processed_results/local_nv_field_autocorr_L9_averaged.h5`;
      C/S(ω) sanity plot OK (L=9: C barely decays, plateau ≈ 0.85·C(0)); **aliasing check failed for
      dt′ = 0.2 → D5 revised to 1001**

### Step 4: Dry run
- [x] test: 2 tasks, 160 min/pair est (67% of 240). pilot: 50 tasks, 308 min (86%, warns). production:
      7500 tasks, array 0-7499, 06:00:00, yao, 3072 MB, `--requeue`, 308 min (86%, warns).
      reference: 300 tasks, 267 min (74%)

### Step 5: Push + cluster pull
- [x] `git push` (30a8932..e2caad7); cluster `git pull` → e2caad7, clean tree, queue empty.
      **Purge had emptied the CPU env again**: `dynamite.sif` gone, `python_libs/` 0 files (dirs only).
      Rebuilt in `test` jobs: pinned image `gdmeyer/dynamite@sha256:a06bbcf6…` (= local Docker; Python
      3.11.8, scipy 1.12.0, PETSc 3.20.5; `latest` moved to Py 3.13/numpy 2.5/PETSc 3.25 — rejected) →
      sif sha256 f8a4da57…; python_libs via initiate_env.sh's pip line pinned numpy 1.26.4 / h5py 3.16.0 /
      pyyaml 6.0.3 / tqdm 4.70.0. `tests/nv_field_autocorr_check.py` passes on a compute node (job 65081854)

### Step 6: Cluster test → pilot
- [x] 6a Test job array 65083349 (`test`, r309 × i14/i15, 2 snapshots): **149 min/pair** (est 160), cycle
      10.7 s/step, **c = 1.96 s/call**, autocorr 88% of the pair (65 min/snapshot), MaxRSS 1.43 GB, `.err` clean,
      ⟨H⟩ ptp ≤ 7e-13; downloaded (md5 match) → `results/test_nv_field_autocorr_L17/`; BENCHMARKS row added.
      Physics: C drops ~7% in 1–2 μs, then decays slowly to τ = 100 μs (not flat at 50 → keep tprime_max 100);
      plateau-ish 82% of C(0). Same-init ΔC (1 − 0 cycles) ≈ +5e-4, smooth; **init-to-init offset ≈ 2e-3**
      (C(0) = ⟨b_z²⟩ differs ~1% between Haar states) → a separate-init reference (D8 a) is offset-noise
      limited → revisit D8/D4 before the pilot
- [x] 6b Pilot (50 pairs, `shared`) via `python submit_jobs.py <cfg>` (no controller needed for 50
      tasks; serial_requeue attempt 65263935 cancelled, see D10): packed c and s/step → set `est_s_per_step`,
      `est_s_per_tprime_call`, `pairs_per_task`; download; C flat by 100 μs? (D5)
      - 2026-12-01 partial: array 65268703 on `shared` (task 16 hit a container I/O error at import, exited 0
        → rerun 65298832_16; jobfile doesn't propagate python's exit code). 10 pairs (r309 × i14–23) done:
        **163–182 min/pair**, 11.7–12.7 s/step, **2.15 s/t′ call**, MaxRSS 1.44 GB. Tasks 30–49 projected
        to start ~midnight.
      - r309 result: ΔC(τ) = (+1 ± 2)e-4 for all τ, consistent with 0; per-init ΔC spread σ ≈ 5.6e-4. The
        6a "+5e-4" was 2-init noise (i14 +9e-4, i15 −3e-4). Pairing halves the SEM (1.7e-4 vs 3.5e-4
        unpaired) for r309; over all 5: ratio 0.5–0.6 except r311 ≈ 1 (pilot notebook). C(τ) NOT flat at 100 μs: 0.1357 → 0.1338 → 0.1324 over [40,60]/[60,80]/[80,100].
      - 2026-12-02 complete: 50/50 pairs, 0 failures, md5-verified download. Per pair 84–186 min (median 174),
        12.7 s/step, 2.28 s/t′ call (median), MaxRSS 1.44 GB. See BENCHMARKS.md.
      - **⟨b_z²⟩ is heavy-tailed across realizations**: 0.16, 0.37, 3.2, 0.41, 70 (r309–313; r313 has a P1
        close to the NV). Raw disorder average of C is dominated by r313 → report ΔC normalized by the
        realization's ⟨b_z²⟩ (or decide the weighting explicitly).
      - Normalized ΔC/⟨b_z²⟩ (τ-avg, mean ± SEM over 10 inits): r309 +0.06 ± 0.10 %, **r310 +1.42 ± 0.06 %**,
        **r311 −0.99 ± 0.07 %**, r312 +0.04 ± 0.07 %, r313 −0.10 ± 0.03 %. Significant per realization but
        sign varies; grand mean +0.09 ± 0.39 % (n_r = 5).
      - Variance split (normalized, τ-avg): σ_init = 0.22 %, σ_real = 0.86 % → realizations dominate.
        SEM at 1500 pairs: 150r×10i 0.070 %, 300r×5i 0.050 %, 500r×3i 0.039 %, 750r×2i 0.032 %.
      - C₀(τ)/⟨b_z²⟩ at τ = 100 μs: 0.81, 0.78, 0.44, 0.73, 0.84, still decaying ~2–4 % per 50 μs
        (r311 ~8 %) → not flat (D5 open).
      - Open decisions before Step 7: (i) ~~r × i allocation~~ → **10 r × 50 i** (D4), (ii) ~~normalization / averaging of C~~ → moot (per-realization analysis),
        (iii) ~~τ_max 100 vs 200 μs~~ → **200 μs** (2026-12-07, D5).
      - 2026-12-03: stored C = conj⟨b_z(τ)b_z(0)⟩ (dynamite `State.dot` conjugates its argument);
        docstrings fixed + `tests/autocorr_sign_convention_check.py`. Re C unaffected; analysis conjugates
        on load. Corrected spectra: hole at ω = −√2Ω (S₁/S₀ 0.86–0.90 in [−4.5, −3.5] MHz, all 5 r),
        enhancement at +√2Ω (1.02–1.22). Pilot notebook compares with the July ±X detection scan.

### Step 7: Submit production (paired, 500 pairs = 10 r × 50 i, τ_max 200)
- [x] W = 10 (2026-12-07): dry run 500 tasks / 09:00:00 / 361.7 min est (67%); pushed 6b4517a, cluster pulled;
      queue empty, no old dirs; **submitted array 66916081 [0-499]** (pending Priority)
- [x] W = 0 and W = 5 companions (user 2026-12-07): `nv_field_autocorr_L17_W{0,5}_Omega2.828_n1.yaml`, same seeds,
      sizing kept at W = 10 values (upper bound). W = 0 uses `onsite_enabled: false`: `true` + `W: 0` crashes
      (all-zero P1 onsite-energy operator → dynamite check_conserves IndexError; L=9 smoke test). L=9 W=0 smoke
      (`local_nv_field_autocorr_L9_W0.yaml`) passes. Dry runs clean (500 tasks each).
- [x] Partition (user 2026-12-07): `sapphire,shared` for all three (non-preemptible; sapphire = faster Sapphire
      Rapids). serial_requeue rejected: autocorr is not checkpointed (preempted 6 h pair restarts from 0), Nov
      serial_requeue arrays requeued 0.012–0.13×/task-h (7–57 % of 6 h tasks). Fix b3b3906^: `save_single` /
      `save_realization` now write .tmp + os.replace (a truncated h5 was skipped as done on requeue); outputs
      bit-identical (chunk L=9, batch L=4 vs HEAD code).
- [x] Submitted 2026-12-07 ~15:30: **W=0 66931209**, **W=5 66931221** (500 each, `sapphire,shared`). W=10 66916081:
      270 running on shared, pending 230 moved to `sapphire,shared` (`scontrol update`)

### Step 8: Monitor → Step 9: Download (promptly; netscratch purge)
- [x] All 1500 tasks COMPLETED (2026-12-07/08), 0 FAILED/TIMEOUT. Each array: 500 h5 (r309–318 × i14–63), no .tmp,
      every h5 opens with C (2, 2001) finite and snapshots [0, 200]. `.err`: Apptainer `INFO:` + 40 tasks with a
      harmless X11 `No protocol specified`. **Near-miss:** W10 max 538.9 of 540 min (16 tasks > 510 min, all on
      packed `sapphire` nodes, e.g. holy8a32605) — see BENCHMARKS 2026-12-07 autocorr row.
- [x] Downloaded 2026-12-08 to `results/nv_field_autocorr_L17_W{10,0,5}_Omega2.828_n1/` (48 MB each) + `log/…`;
      md5 matches cluster for all 1500 h5.

### Step 10: Process + analysis (local)
- [x] `process_results.py` → `processed_results/nv_field_autocorr_L17_W{10,0,5}_Omega2.828_n1_averaged.h5` (2026-12-08;
      init means agree with the raw h5 to 6e-14).
- [x] New notebook `notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb` (per realization, no disorder
      average; pilot notebook left as is). Spectra: Hann overview; rectangular + plateau removed for detection, plateau =
      mean over τ′ ∈ [199, 200] (C still drifts at 200 μs; a [160, 200] window leaves a 2π/τ_max ripple).
      Main results:
      - Narrow-band S₁/S₀ over [−4.1, −3.9] is < 1 in 30/30 (realization, W) cases (0.68–0.97), and over [+3.9, +4.1] it is > 1 in 29/30.
      - The hole shows no systematic W dependence (r309/r310 identical across W).
      - Detection T₋/T₊ resonance (5 realizations) coincides with a peak in S₁(+)/S₁(−), but is 3–9× larger on resonance.
      - r311/r314/r318 (single strong P1) show a broad or inverted detection response; r313/r316 fits fail.
