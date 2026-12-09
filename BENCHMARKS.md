# Job Benchmarks — time + memory estimates per configuration

Reference table of measured per-step rates, setup overhead, RAM, and VRAM for
typical (L, mode, observables) combinations. **Consult this before sizing
`time_minutes` / `mem_mb` for a new job.** **Append new measurements after each
representative run** (especially when L changes, when observable count changes,
or when the dynamite/SLEPc stack is updated).

All numbers below are GPU `gpu_test` partition (A100 MIG 3g.20GB) unless noted.
"Per-step rate" = tqdm `step/s` at steady state mid-evolve. "Setup overhead" =
job-end timestamp − evolve-loop start, includes container startup, dynamite
init, Hamiltonian build, observable construction, HDF5 save.

## How to read this

For a new sweep:
1. Find the row matching your `L`, observables (collective only vs +pairwise),
   and shell mode.
2. Compute expected per-task evolve time = `n_steps / step_rate`.
3. **Default mode** total per-task wall = setup_overhead + evolve_time. Each
   task gets one GPU.
4. **Batch mode** total per-task wall = setup_overhead + n_init_states ×
   evolve_time. Setup amortized across init states.
5. Set `time_minutes` ≥ 1.5× expected (margin for variance + checkpoint writes).
6. Set `mem_mb` ≥ 5× measured `MaxRSS` (margin for OS overhead and dynamite
   internal allocs).

## Measured runs

| Date | L | Hilbert dim | Observables | Shell | Step rate (step/s) | Setup overhead | Per-task RAM (MaxRSS) | Per-task VRAM | Source |
|------|---|-------------|-------------|-------|--------------------|----------------|-----------------------|---------------|--------|
| 2026-04-29 | 18 | 2¹⁸ | 6 collective | true  | **9.84**  | ~17 s | n/a | <1 GB | `test_gpu_L18` (job 9307170) |
| 2026-04-29 | 18 | 2¹⁸ | 6 collective | false | 3.36      | ~18 s | n/a | <1 GB | `test_gpu_L18_noshell` (job 9308615) |
| 2026-05-01 | 17 | 2¹⁷ | 262 (6 collective + 256 pairwise) | true  | **4.0**   | **~225 s** | **170 MB** (1 init, 10 steps — UNDERESTIMATE for batch) | <1 GB | `test_pairwise_L17_haar_calib` (job 9587115) |
| 2026-05-02 | 17 | 2¹⁷ | 262 (6 collective + 256 pairwise) | true  | n/a (OOM-killed) | n/a | **~2 GB** (batch, ~10 init states in, 100 steps each) | <1 GB | `test_pairwise_L17_haar_Omega2.828` (job 9587513, batch mode, OOM at `mem=2G`) — host RSS grows with init-state iterations; 10-step / 1-init calibration severely underestimated batch-mode footprint. |
| 2026-04-29 | 18 | 2¹⁸ | 6 collective | n/a (CPU) | 0.083 (≈12 s/step) | ~30 s | n/a | n/a | `test_cpu_L18` shared partition (job 9586011) |
| 2026-05-02 | 17 | 2¹⁷ | 262 (collective + pairwise), shell-on-OBSERVABLES (commit ba7c9a1) | true  | **4.0** | ~225 s | **201 MB** | <1 GB | `test_pairwise_L17_haar_memprobe` (job 9721319, batch 5 inits). Confirms `Operator.shell = True` on every observable kills the ~2 GB matrix cache → host plateau drops to <250 MB. |
| 2026-05-02 | 17 | 2¹⁷ | 262 (collective + pairwise), shell-on-OBSERVABLES, vectorized Haar gen (commit ed84cde) | true  | **4.0** | ~225 s | **196 MB** | <1 GB | `test_pairwise_L17_haar_memprobe` (job 9725221, batch 5 inits). Per-init wall: 25 s (was 211 s). Haar block dropped from 187 s/iter to 0.08–0.20 s/iter (~1500× on GPU due to eliminated PETSc-Vec sync overhead). 5-init job in 2:12 (was 17:42). 150-init batch now ~66 min/realization. |
| 2026-05-04 → 06 | 17 | 2¹⁷ | 262 (collective + pairwise), shell-on-obs, vec-Haar | true | **4.0** | ~225 s | **200–225 MB** | <1 GB | `prod_cooling_L17_Omega2.828` full sweep (jobs 10048485 + 10150428): 150 realizations × 150 inits × 100 steps. Median wall = **~1h 8m**; range 45 min ↔ 120 min depending on per-realization Krylov-iteration variance (e.g. r313 spans the upper end of the distribution). 5/150 hit 120-min TIMEOUT, all completed on retry from checkpoint. MaxRSS plateau confirmed at scale (200–225 MB across tasks); 3 GB ask was **15× margin**. |
| 2026-05-04 → 06 | 17 | 2¹⁷ | same; load + NV-reset on saved state | true | 4.0 | ~225 s | 200–225 MB | <1 GB | `prod_cooling_L17_Omega2.828_reset{m,p}X` full sweeps (10181399 + 10680271, 10181405 + 10680273): same shape as above. Median wall ~1h 4m (B), ~1h 6m (C). Loader replaces Haar gen at iter start, otherwise identical cost; reset routine adds <0.1 s/iter. 14/150 (B) and 18/150 (C) hit TIMEOUT in original 120-min window; all completed on retry. |

| 2026-07-31 | 17 | 2¹⁷ | 6 collective; load + NV-reset on saved state | true | **4.25** (A100), 4.18 (V100S), 3.71 (V100), **2.06 (A40)** | ~30 s | ~170 MB | <1 GB | `cool_cycle{6..10}_W10_Omega2.828` chain (jobs 36568927, 36590325, 36608752, 36631976, 36636672), 150 real × 50 inits each, driven unattended by `scripts/cool_chain.sh`. Per-cycle wall: **285 / 330 / 270 / 110 / 75 min**, **0 rerun rounds** in all five. Step rates are a census over 180 tasks of cycles 2/6/7 grouped by GPU model: A100 and V100S are indistinguishable, node-to-node scatter (2.0–6.0) dwarfs the model gap, and **A40 is the only real outlier at ~half throughput** — worth dropping from `gpu_constraint`. |
| 2026-08-01 | 17 | 2¹⁷ | 6 collective; load + NV-reset on saved state | true | **6.53 median** (min 3.19, max 7.95, n=30) | ~30 s | **382 MB** | <1 GB | `h200_cycle2_W10_Omega2.828` (job 36665443) — **H200 under `dynamite_latest-cuda-updated.sif`**. ~1.5× the A100 median on identical work. 150/150 tasks clean, zero errors. Per-task wall 11–18 min vs ~25 min on A100. MaxRSS ~382 MB vs ~200 MB under the older image — still ~5× margin inside `mem_mb: 2048`, but note the increase if you tighten memory. |
| 2026-08-01 → 02 | 17 | 2¹⁷ | **7 collective** (6 + `P1 onsite energy`); load + NV-reset on saved state | true | **6.17 median** (min 2.53, max 7.62, n=60 tasks), **~5.7 effective** end-to-end (5000 steps / 878 s median task, setup and per-init state I/O included) | ~30 s | **294 MB median, 398 MB max** (n=750) | <1 GB | `cool_cycle{11..15}_W10_Omega2.828` chain (jobs 36693588, 36694908, 36696654, 36698585, 36701910), 150 real × 50 inits each, controller 36693361. Per-cycle wall: **50 / 45 / 50 / 40 / 40 min**, **0 rerun rounds** in all five — 4–7× faster per cycle than 6–10, because the widened `gpu_constraint` put 46/65 sampled nodes on H100/H200 (28 h100, 18 h200, 16 a100, 3 v100). Per-task elapsed: median 878 s, p90 1331 s, max 2186 s — `time_minutes: 90` keeps ~2.5× margin on the tail. First production run of the post-`784621b` 7-observable build: the extra onsite operator costs nothing measurable, and MaxRSS matches the `-updated.sif` H200 row (294 MB vs 382 MB) rather than the older ~170 MB. **Reading the tqdm rate out of a log: grep for `step/s`, not `it/s`.** The bar is created with `unit="step"` (`dynamite_simulation.py:2534`) and writes to stdout, so it lands in the `.out` file, not the `.err`, and carriage returns need converting first: `tr '\r' '\n' < <log>.out \| grep -oE '[0-9.]+step/s' \| tail -1`. An earlier revision of this row wrongly claimed the rate was absent from these logs — it was there all along under the other unit string. |
| 2026-08-06 | 17 | 2¹⁷ | 7 collective; fresh Haar init | true | **0.051 (19.69 s/step)** on the one task allowed to finish; 0.040 median (24.75 s/step, min 19.59 max 34.10, n=5) | **~5 s** | **142 MB** | n/a (CPU) | `bench_cpu_cycle1_W10` (job 37520276, task 3 = r312) — **CPU reference for the cooling configuration**, `shared` partition, default mode, 1 realization × 1 init × 100 steps. Wall 32 m 54 s for 100 steps; four of the five tasks were cancelled at ~30 min once the rate had stabilised, so only r312 has a complete wall/MaxRSS. Verified: `NV energy[t=0]` = −Ω/√2 to 2.9e-14, ⟨H⟩ ptp 1.8e-13, parts sum to total at 9.1e-14. Note CPU setup is ~5 s against the GPU's ~30 s, so default mode costs the CPU almost nothing in overhead while it dominates a single-init GPU task. |
| 2026-08-06 | 17 | 2¹⁷ | 7 collective; fresh Haar init | true | **5.54 median** (min 3.14, max 7.13, n=25) | ~30 s | 294–398 MB | <1 GB | `prod_cooling_L17_Omega2.828_W10_initseed64` (job 37261640) — GPU counterpart to the row above, same physics and same `dt`. **CPU→GPU speedup ≈ 137×** on per-step time (24.75 s/step ÷ 0.181 s/step), or 109× against the single completed CPU task. Per-step is the honest comparator here: it is independent of batch-vs-default mode, since setup and init-state looping do not enter. Both sides scatter widely by node (GPU 3.1–7.1 step/s across A100/H100/H200, CPU 19.6–34.1 s/step), so treat the ratio as ±40%, not three digits. Not comparable to the 120× L=18 figure below, which was measured at `dt = 0.2`; a 10× shorter step needs far fewer Krylov iterations, which is why L=17 at `dt = 2.0` is *slower* per step than L=18 at `dt = 0.2` despite the smaller Hilbert space. |
| 2026-08-18 | 17 | 2¹⁷ | 7 collective; fresh Haar init | **false + `prune_zeros`** | **0.147 (6.78–7.12 s/step, n=3)** | **~2.5 s** (`H_build_mat` 1.70 + `prune_zeros` 0.31) | **1.23 GB** (1228–1259 MB) | n/a (CPU) | `bench_traj_cpu_W10` (job 40181444, `test` partition, default mode, 1 real × 3 inits × 100 steps, dt=2.0) — **first production-config datapoint for CPU noshell + `hpc.prune_zeros`**. Wall 11:44–12:11 per task. Split: evolve 6.65 s/step (98.0%), measure 0.132 s/step, checkpoint negligible. 3.5× faster than the unpruned-noshell probe (24.04 s/step) and ~2.9× vs the `bench_cpu_cycle1_W10` shell reference (19.7 s/step, same physics) — node-to-node scatter means treat multipliers as ±30%. Prune drops 49.2% of stored entries (122 → 62 per row). Sizing adopted for the `traj_conv_cycle{1,2}` 1000-task arrays: `time_minutes: 30` (2.5×), `mem_mb: 3072` (2.4× over MaxRSS). |
| 2026-08-19 → 20 | 17 | 2¹⁷ | 7 collective; chain incl. load + NV-reset | false + `prune_zeros` | **16.7–33.5 s/step packed** (11.9 mean on a half-loaded node, 16.0 on a full one) | ~2.5 s per pair (H rebuilt per pair) | 1.25 GB | n/a (CPU) | `traj_conv_cycle{1,2,3seedfix}_W10_Omega2.828_initseed514` (jobs 40463768+40496886, 40505758, 40530580) — **first at-scale chunk-mode run**: 250 tasks × 4 pairs on `yao`. **Task packing dominates noshell CPU cost**: SLURM put 250 single-core tasks on 3 × 112-core nodes; the pruned H (163 MB) × ~100 matvecs/step = 16 GB DRAM traffic/step/task saturates node bandwidth at ~100 tasks/node → 2.5–5× the uncontended 6.8 s/step. First run at `time_minutes: 120` hit the 0.92 deadline guard after 3/4 pairs in every chunk (835/1000, zero failures — guard + per-pair early-exit resumed cleanly). At 240 min: cycles 2, 3 one-shot 1000/1000, per-task wall 1:10–2:12, MaxRSS 1.25 GB (chunk mode adds nothing — pairs run serially). **Sizing rule for packed noshell CPU arrays: budget ~25 s/step, or de-pack via a fat `mem_mb` request / bigger partition; per-step cost is a per-node-bandwidth share, not a constant.** |
| 2026-08-18 → 19 | 17 | 2¹⁷ | 7 collective; cycle 1 fresh Haar, cycle 2 load + NV-reset | false + `prune_zeros` | **9.54 mean** s/step (8.09–11.06, n=299 sampled tasks) | ~2.5 s | ≤3 GB ask, plateau ~1.23 GB | n/a (CPU) | `traj_conv_cycle{1,2}_W10_Omega2.828` (jobs 40203988 + 40336314, 40341174) — **first at-scale CPU noshell+prune run**: 2 × 1000 default-mode tasks on `serial_requeue`. The test-partition probe (6.8 s/step) sat at the fast end of the requeue node mix; production mean is 9.5 s/step → 16–19 min/task. **`time_minutes: 30` TIMED OUT 50/1000 cycle-1 tasks on slow nodes** (checkpoint-resume rerun completed them); at 60 min, cycle 2 went 1000/1000 in one shot. One singularity `unknown userid` node failure observed (died pre-checkpoint, rerun clean). Sizing rule: pad `time_minutes` off the slow tail of `serial_requeue` (~1.6× the probe node), not the probe. |
| 2026-08-20 → 22 | 17 | 2¹⁷ | 7 collective; chain incl. load + **importance-sampled** NV-reset | false + `prune_zeros` | **41 s/step with one arm running** (7.3 min/pair), **76 s/step with four** (13.1 min/pair) — dt = 20, only 10 steps/pair | ~30 s per pair | **1.31 GB** (1308–1311 MB) | n/a (CPU) | `eps_pilot_e{002,005,010,020}_c{2..5}_W10_Omega2.828` (controllers 40792332/36/40 + 40944981) — the ε-pilot: 4 ε arms × 4 chained cycles × 200 pairs, `--chunk-size 20` on `yao`, driven by the new `scripts/cycle_chain.sh`. **3200/3200 pairs, zero failures, zero leftover checkpoints, h5/`.vec`/`.weight.json` parity exact in all 16 dirs.** The headline number is the *contention scaling*: per-step cost roughly doubles between one arm (10 tasks) and four arms (40 tasks) on the same partition, confirming the packing rule in the row above — budget from how many of **your own** arrays run concurrently, not from a probe. At `time_minutes: 240` a 20-pair chunk (263 min at the slow end) tripped the 0.92 deadline guard in every chunk of cycles 2 and 3 (160 early stops each → 2 resume rounds per cycle, ~7.5 h/cycle instead of ~3 h); at 360 min cycles 4–5 one-shot. IS itself costs nothing measurable — the weight sidecar is one small JSON per pair. **Gotcha found here:** `chunk_sweep.sh`'s drain poll used `squeue -j <jobid>` with no user filter, and a purged array's id was reused by another user's job that pended for days — the sweep waited on it. Fixed in `30c5600` (`-u $USER`). |
| 2026-08-19 | 17 | 2¹⁷ | 7 collective; fresh Haar init | false + `prune_zeros` | **6.66 s/step** (r312 chunk), **8.23 s/step** (r313 chunk) | ~2.5 s | **1272 MB / 1271 MB per task — FLAT across 4 pairs** | n/a (CPU) | `bench_chunk_cpu_W10` (job 40442067, `test` partition) — **first CHUNK-mode run**: 2 tasks × 4 pairs each (`--chunk-size 4`), 8 pairs total, 100 steps per pair. Per-pair wall **11.18–11.35 min (r312, mean 11.24)** and **13.80–15.50 min (r313, mean 14.44)**; chunk wall **44.96 / 57.75 min** against a 73.5 min estimate and a 120 min cap. 8/8 pairs ran, 0 skipped, 0 failed, no deadline stop, no leftover `.ckpt`. **The point of the probe: MaxRSS does not grow with pairs per task** — 1272 MB after 4 sequential noshell H builds is the same 1.23 GB single-pair plateau, so `mem_mb: 3072` (2.4×) holds at any chunk size, and rebuilding H per pair genuinely costs only the ~2.5 s setup. All 8 outputs are **bit-identical** to the corresponding `traj_conv_cycle1_W10_Omega2.828` files, which were produced unchunked by the pre-chunking code — chunking changed scheduling only. ⟨H⟩ ptp 1.4e-13 – 8.2e-13. Note the r312/r313 spread (11.2 vs 14.4 min/pair) is per-realization Krylov variance on the *same node*, not node scatter. |
| 2026-09-16 | 12 | 2^12 | 7 collective; fresh Haar init | false + `prune_zeros` | **~0.42 s/step effective** (11.3 s/pair over 20 steps; tqdm 3.6 step/s at the 0.30 us steps falling to 1.2 step/s at the 46.8 us ones) | ~2.5 s | **75 MB** | n/a (CPU) | `xval_dm_c1_L12_W10_Omega2.828` probe (job 46741343, `test` partition, chunk mode, 5 pairs of r309). **First L=12 row, and the first on a `time_scale: log` grid.** Density-matrix cross-validation run: 5 realizations x 100 Haar inits x 5 cycles, 21 log-spaced points over 200 us. **The log grid needs `hpc.slepc_args: ['-mfn_max_it', '10000']`** -- without it all 5 pairs die at step 17/20 with `MaxIterationsError`, because the final step is 46.8 us, 2.3x the largest step any prior production run used (eps-pilot `dt = 20.0`), and evolve()'s Krylov budget grows with |H|*dt. The raised cap converges properly rather than merely running longer: <H> ptp 1.8e-13 - 5.5e-13 MHz across the 5 pairs (same band as the L=17 rows), `NV energy[t=0]` = -Omega/sqrt(2) exact to 1e-12, parts sum to total at 2.2e-14. Prune drops 48.2% of stored entries (233,472 -> 120,832; 57.0 -> 29.5 per row). Note per-step cost is strongly non-uniform on a log grid -- a single `est_s_per_step` is a rough average by construction, which is what the submit-time warning is about. |
| 2026-11-02 | 17 | 2¹⁷ | 262 (6 collective + 256 pairwise), W=0; fresh Haar init | false + `prune_zeros` | **226 s/step at dt = 100 us** (225.3–226.4, n=6) = **2.26 s per us evolved**; evolve 99.8%, measure 0.45 s/step for all 262 observables | 0.4 s (`build_energy_ops`) + ~5 s H build/prune | **2.58 GB** (sacct MaxRSS) | n/a (CPU) | `pilot_L17_pairwise_t300_Omega0.707` (job 57191248, `test` partition, batch mode, 1 real (r309) × 2 inits, grid [0,100,200,300] us, `slepc_args: ['-mfn_max_it','10000']`). Wall 23:06; **11.3 min per init state**. 100 us steps converge cleanly with the raised cap: <H> ptp 5.9e-14, parts sum to total at 8.4e-15, `NV energy[t=0]` = -0.5 identical to the t=20 `prod_L17_pairwise_Omega0.707/r309`. **MaxRSS is 2× the 1.25 GB collective-only noshell plateau** — the 256 pairwise observables are built as noshell matrices too; size `mem_mb` ≥ 4096 for noshell pairwise. Per-us cost (2.26 s/us, W=0) vs the W=10 collective rows (3.4–4.75 s/us) is consistent with Krylov work ∝ ‖H‖·t. Only Omega = 0.707 measured; larger Omega raises ‖H‖ through the Omega/sqrt(2)·σx term. |
| 2026-11-03 | 17 | 2¹⁷ | 262 (6 collective + 256 pairwise), W=0; Haar init 14 | false + `prune_zeros` | **191 s/step at dt = 100 us** (190.3–190.7, n=2) = **1.91 s per us evolved**; evolve 99.6% | ~0.5 s prune + H build | **2.56 GB** (sacct MaxRSS) | n/a (CPU) | `test_zeroJ_r313_NV12_t200_Omega2.828` (job 57482591, `test` partition, chunk mode 1 pair, r313 × i14, grid [0,100,200] us, `hamiltonian.zero_couplings: [[0,12]]`). Wall 6:39 = **6.5 min per pair**. Seed r313 at Omega=2.828 is 0.85× the r309/Omega=0.707 pilot. Energy of the modified H conserved to 1.9e-13; t=0 observables bit-identical to `prod_L17_pairwise_t200_Omega2.828/r313_i14`. |
| 2026-11-30 | 17 | 2¹⁷ | 7 collective + **autocorr** (`B_loc`, 2 snapshots t=0/200, n_tprime 1001, dt′=0.1); fresh Haar init | false + `prune_zeros` (H **and H_P1**) | **10.6–10.8 s/step** (cycle, 2 tasks on one `test` node); **1.96 s per t′ evolve call** (4000 calls/pair) = 0.18 × a dt=2 step | 3.4 s (`H_build_mat` 2.19 + prune 0.69) | **1.43 GB** (1426–1427 MB) | n/a (CPU) | `test_nv_field_autocorr_L17` (array 65083349, `test`, chunk mode 1 pair/task, r309 × i14/i15). **Per pair 149.0 min**: cycle 18 min (12%), autocorr 131 min (88%, 65 min/snapshot, Haar and cooled state alike). H_P1 prune 15.86M → 8.00M entries (49.6%). Estimate was 160 min (8.2 s/step, 2.2 s/call). Sizing: `est_s_per_tprime_call` ≈ 2.0 uncontended; scale by the packing factor for `yao` (×~2.3 vs this node's 10.7 s/step → ~4.6 s/call). MaxRSS +0.2 GB over the collective-only plateau (H_P1 matrix + 2 state buffers). ⟨H⟩ ptp ≤ 6.9e-13. First run on the rebuilt env (pinned sif sha256 f8a4da57…, see plan Step 5). |
| 2026-12-01 | 17 | 2¹⁷ | 7 collective + **autocorr** (`B_loc`, 2 snapshots t=0/200, n_tprime 1001, dt′=0.1); fresh Haar init | false + `prune_zeros` (H and H_P1) | **8.3–16.7 s/step, median 12.7**; **1.05–2.40 s per t′ call, median 2.28** | ~3.3 s | **1.44 GB** | n/a (CPU) | `pilot_nv_field_autocorr_L17_W10_Omega2.828_n1` (array 65268703 + rerun 65298832_16, `shared`, 50 tasks × 1 pair, r309–313 × i14–23). **Per pair 84–186 min, median 174.** Node-group medians: holy7c24 (30 pairs) 179, holy7c18 175, holy7c22 126, holy7c16 125, holy7c12 95 min. Estimate was 242 min (17 s/step, 3.2 s/call): use ~13 s/step, 2.4 s/call for `shared`. Start latency (submit 12:18): first 10 started 12:28, 13:52 and 14:32 batches of 10, last 21 not until 02:14–02:31 next day (~14 h, fairshare ~0.09); last pair done 05:31. Task 16 died at import (container I/O error on holy7c24401) yet exited 0 → fixed in 0537403. |
| 2026-12-07 | 17 | 2¹⁷ | 7 collective; fresh Haar init; **one 200 μs evolve step** (dt = total_time = 200), `slepc_args: ['-mfn_max_it','10000']` | false + `prune_zeros` | **13.4–28.4 min per 200 μs step, median 19.8** (= 4.0–8.5 s per μs evolved; ≈ 100 × the pilot's 8.3–16.7 s per dt=2 step, so one long step saves nothing but the measurements) | ~3 s | **1.20 GB** | n/a (CPU) | `cycle1_state_L17_W10_Omega2.828` (array 66888096, `shared`, 250 tasks × 1 pair, r309–313 × i14–63, `save_final_state`). Est 28.4 min/pair (1700 s/step) = upper end of observed. Submitted 10:28 during cluster maintenance (all partitions DOWN until ~12:45); first start 12:48, last done 13:29 — all 250 ran in parallel. States 2 MB each, 501 MB total. Without the raised MFN cap the single 200 μs evolve fails (`MaxIterationsError`, seen at L=9). Observables at t=200 match the 100-step pilot to 4.4e-9 (50 shared pairs). `.err` now carries 3 Apptainer `INFO:` lines per task (post-maintenance runtime), harmless. |
| 2026-12-07 | 17 | 2¹⁷ | 7 collective + **autocorr** (`B_loc`, 2 snapshots t=0/200, **n_tprime 2001**, dt′=0.1, τ′ ≤ 200); fresh Haar init | false + `prune_zeros` (H and H_P1) | **9.0–10.0 s/step, median 9.4** (`shared`); **1.14–1.24 s per t′ call, median 1.20** (8000 calls/pair) | ~3 s | **1.43 GB** (1428–1441 MB) | n/a (CPU) | `nv_field_autocorr_L17_W10_Omega2.828_n1` (array 66916081, `sapphire,shared`, 500 tasks × 1 pair, r309–318 × i14–63). **First 25 pairs (all `shared`, holy7c10/16/18/24): 168–182 min/pair** = cycle 16 min + autocorr 163 min (81 min/snapshot). Estimate was 362 min (17 s/step, 2.5 s/call) — ~2× too pessimistic; `shared` now ~2× faster per call than the 2026-12-01 pilot (2.28 s/call) at the same node group. r312_i14 bit-identical (max|ΔC| = 0) to the pilot over τ′ ≤ 100. Submitted ~15:00, first done 18:08. **Full array (500/500 COMPLETED): `shared` (270, holy7c) 167–425 min, median 348 (13.3 s/step, 2.43 s/call); `sapphire` (230, holy8a) 176–539 min, median 432 (16.9 s/step, 3.02 s/call).** The first 25 ran uncontended; once nodes filled with single-core tasks, per-pair time rose ~2–3× (memory-bandwidth bound). **Packed sapphire is SLOWER than shared**, not faster. Max 538.9 min vs 540 limit (holy8a32605 tasks 369/372/375; 16 tasks > 510 min) — near-miss TIMEOUT. Companions (all on `sapphire`, same sizing): **W=0** (66931209) 124–502 min, median 248 (8.3 s/step, 1.72 s/call); **W=5** (66931221) 132–492, median 204 (9.2 s/step, 1.42 s/call). Sizing rule for this job on `sapphire,shared`: budget ~550 min worst case at W=10 → ask ≥ 12 h, not 9 h. |
| 2026-12-08 | 17 | 2¹⁷ | 7 collective; **loaded cycle-1 state** + X-basis NV reset, dt = 2, 100 steps, `checkpoint_every_steps` 25 | false + `prune_zeros` | **12.6–14.9 s/step** (5 pairs/task: 105–124 min, 20 tasks, `serial_requeue`) | ~3 s | **1.31 GB** | n/a (CPU) | `detect_cycle1_W10_Omega2.828_reset{p,m}X_val` (arrays 210264/210268, 2 × 10 tasks × 5 pairs, r309 × i14–63). Lightly packed (20 tasks). Matches July GPU to ≤ 1.1e-8. Probe-scan configs keep est 33 s/step (276 of 360 min) as packing margin. |
| 2026-12-08 | 17 | 2¹⁷ | 7 collective; fresh Haar init; **one 200 μs evolve step**, `-mfn_max_it 10000` | false + `prune_zeros` | **4 pairs/task: W=0 mean 42 min, max 86; W=5 mean 55, max 98.5** (≈ 10–25 min per pair) | ~3 s | **1.28 GB** | n/a (CPU) | `cycle1_state_L17_W{0,5}_Omega2.828` (arrays 210708/210784 via chunk_sweep, 2 × 125 tasks; 240 `serial_requeue`, 10 `sapphire`). Est 160 min/task (2400 s/step): worst task used 41 % of 240. 0 preemption reruns. Started ~1 min after submit. |
| 2026-12-08 | 17 | 2¹⁷ | 7 collective; **loaded cycle-1 state** + X-basis NV reset, dt = 2, 100 steps, `checkpoint_every_steps` 25 | false + `prune_zeros` | **COMPLETED attempts, 5 pairs/task: median 76 min (≈ 9 s/step), max 183 min** (51 % of 360); `serial_requeue` 4932, `sapphire` 224, `yao` 43, `shared` 1 | ~3 s | — | n/a (CPU) | Fine Ω_d probe scan `detect_cycle1_W{0,5}_Omega*_reset{p,m}X` (52 configs × 100 tasks, multi-sweep controller 252362, K = 13, 2026-12-08 14:36 → 12-09 02:57 = **12.3 h for 26 000 pairs**). **623 preemptions** on `serial_requeue` (~12 % of tasks), all resumed from 25-step checkpoints; elapsed of a resumed task counts only its last attempt, so the median is biased low. 4 FAILED tasks from transient node faults (container I/O error, MPI PML) → 3 configs needed 1 rerun round. est 33 s/step was ~2× generous. |

### Where the CPU time actually goes (2026-08-06)

Instrumented breakdown at L=17, dt = 2.0, 7 collective observables, 20 steps, from
`bench_cpu_timing_W10` / `bench_cpu_timing_noshell_W10` (from the `STEP TIMING` report
`dynamite_simulation.py` prints at the end of every run):

| | `use_shell: true` | `use_shell: false` |
|---|---|---|
| evolve | **26.82 s/step (99.2%)** | **23.86 s/step (99.3%)** |
| measure (7 observables) | 0.210 s/step (0.8%) | 0.179 s/step (0.7%) |
| step total | 27.03 s | 24.04 s |
| one-time setup | 1.25 s (`H.build_mat` 0.52) | 2.49 s (`H.build_mat` 1.75) |
| MaxRSS | **140 MB** | **1378 MB** |

**Measurement is not the bottleneck** — the Krylov exponentiation is ~99% of every step either way.
The natural suspicion that shell mode makes the 7 observables expensive is wrong: they cost 0.2 s
against 27 s. Within that 0.2 s the three observables carrying flip-flop terms cost ~65× the purely
diagonal ones (a σz-only operator needs no matvec), which is real but immaterial.

**Turning shell off buys ~11%** (27.03 → 24.04 s/step) for **10× the memory** (140 MB → 1378 MB).
Worth it only if memory is free and you are CPU-bound; it does not change the picture.

**There is no easy dt lever either.** The Krylov iteration count per step scales roughly with
‖H‖·dt, so evolving to a fixed total time costs about the same number of matvecs however dt is
chosen — a smaller dt just buys finer sampling at proportionally more steps. With W = 10 the onsite
terms alone put ‖H‖ near 80 MHz, so dt = 2.0 means order 10² matvecs per step. The CPU↔GPU gap is
therefore a straight matvec-throughput difference on a 2¹⁷ state vector, not something to tune away. |

## GPU architecture support (the `a100|a40|v100` constraint)

The wiki's `--constraint="a40|a100|v100"` is a property of the **default container**, not of dynamite.
`dynamite_latest-cuda.sif` has no device code for cc9.0, so Hopper aborts before the first step:

```
thrust:  This program was not compiled for SM 90   : cudaErrorInvalidDevice
PETSc:   cuda error 209 (cudaErrorNoKernelImageForDevice)
```

Its CUDA toolkit is 12.3 and *does* support `sm_90`; the limit is the gencode flags PETSc was built
with, so no runtime flag or SLURM option works around it. Measured with `scripts/gpu_arch_probe.sh`
(jobs 36621015/16/17), which runs `build_mat` → cuSPARSE, a matvec and an evolve:

| Image | CUDA | V100 7.0 | A100 8.0 | A40 8.6 | H100 9.0 | H200 9.0 |
|-------|------|----------|----------|---------|----------|----------|
| `dynamite_latest-cuda.sif` (default) | 12.3 | ok | ok | ok | **SM 90 fail** | **SM 90 fail** |
| `dynamite_latest-cuda-updated.sif` | 12.6 | — | ok | — | **ok** | **ok** |
| `dynamite_latest-cuda-new.sif` | 12.6 | — | **numpy 2.0 fail** | — | fail | fail |

Select an image per-config with `hpc.cuda_sif`. Both usable images are Python 3.10.12 / numpy 1.26.4,
so `python_libs_cuda/` works with either. `-new.sif` is unusable on every GPU — numpy 2.0 breaks
dynamite's own `validate.py`.

**Numerics validated**: cooling cycle 2 re-run on H200 under `-updated.sif` and diffed against the
A100/V100 baseline over all 150 realizations (`scripts/compare_runs.py`,
`notebooks/analysis/gpu_validation/h200_cycle2_validation.ipynb`). Worst relative deviation
**2.7e-11** against a 1e-6 threshold; disorder-averaged curves agree to ~1e-15..1e-14. Deviations sit
at the final timestep, consistent with accumulated floating-point reordering rather than different
dynamics.

## Recommendations derived from above

| Sweep | Mode | Tasks | Per-task wall | `time_minutes` | `mem_mb` | Notes |
|-------|------|-------|---------------|----------------|----------|-------|
| L=17 pairwise haar, 3 real × 150 inits, 100 steps, dt=2 | batch | 3 | ~66 min (3.8 min setup + 150 × 25 s per-init) | **120** | **2048** | shell=true on H *and* observables (commit ba7c9a1) + vectorized Haar gen (commit ed84cde). Memory plateau ~200 MB (10× margin in 2 GB). Per-init wall: 25 s (haar 0.1 s + obs0 0.1 s + evolve 25 s + ckpt 0.05 s). Earlier without these fixes: 211 s/init (88% in Haar gen) and 2 GB plateau (matrix-cached observables). |
| L=17 pairwise haar, **150 real × 150 inits**, 100 steps, dt=2 | batch | 150 | median ~1h 8m, **range 45–120+ min** (per-realization Krylov-iteration variance) | **180** (was 120: 5/150 timed out; bump to 180 to absorb the slow-realization tail without checkpoint retry) | **3072** (1 GB also OK in practice; 3 GB picked for safety; production used 3 GB) | Production cooling sweep + reset variants. 14–18 stragglers on B/C with 120 min cap; checkpoint resume covers them but adds a SLURM-requeue cycle. 180 min cap is recommended to one-shot all 150 realizations including the slow tail. |
| L=17 pairwise haar, **3 real × 150 inits**, with **save_convergence: true** | batch | 3 | same as above (per-iter overhead trivial) | 120 | 3072 | adds `r{rs}_convergence.h5` (~32 MB per realization, 150-row × 101-col 2D arrays per observable). Resume corrupts pre-resume rows of the convergence record (zeros) — known limitation. Avoid TIMEOUT by sizing time generously OR delete `r{rs}.ckpt.h5` before re-running to force fresh start. |
| L=17 pairwise haar, same | default | 450 | ~3.8 min each (94% setup) | 15 | 1024 | only useful if you want max parallelism and accept 12× compute waste from setup. |
| L=18 collective, 1 real × 1 init, 100 steps, dt=0.2 | default | 1 | ~30 s | 5 | 1024 | shell=true. CPU equivalent ≈ 20 min. |
| **L=17 collective CPU noshell+prune, 150 real × 500 inits** = 75,000 pairs, 100 steps, dt=2 | **chunk, C=4** | **18,750** (2 arrays: 0-9999, 10000-18749) | 45–58 min measured on `test`; budget 74 min for the `serial_requeue` slow tail | **120** | **3072** | Measured by `bench_chunk_cpu_W10` (job 40442067). C=4 comes from `--auto-chunk` at 120 min with `est_s_per_step: 11.0`. MaxRSS is flat in chunk size (1272 MB), so C can rise if `time_minutes` does. 75,000 single-pair tasks would exceed `MaxArraySize` (~10,001), which is why chunking exists. Drive it with `scripts/chunk_sweep.sh` — the deadline guard exits 0 and SLURM requeues neither clean exits nor TIMEOUTs, so the sweeper is what finishes leftover pairs. |

## CPU vs GPU speedup (L=18, 100 steps, collective only, dt=0.2)

| Configuration | s/step | Wall (100 steps) | Speedup vs CPU |
|---------------|--------|------------------|----------------|
| CPU (shared) | 12 | ~20 min | 1× |
| GPU shell=false | 0.30 | ~30 s | 40× |
| GPU shell=true | 0.10 | ~10 s | **120×** |

Note: prior CLAUDE.md table reported only ~36× for L=18. The improvement comes
from `slepc_args=['-bv_type','vecs']` (added 2026-04-29) and shell-mode adoption.

## Notes on overhead structure

- **Container startup**: ~5–10 s — fixed.
- **dynamite GPU init** (`config.initialize(gpu=True, slepc_args=['-bv_type','vecs'])`): ~10–20 s — fixed.
- **Hamiltonian build** (`build_realization`/`build_single`): scales with operator complexity. L=18 collective ≈ 1 s; L=17 pairwise (262 ops) ≈ ~150 s — dominated by op construction loop, not L.
- **HDF5 save**: <1 s for collective; few seconds for pairwise (262 datasets).
- **Pairwise observable construction is the dominant cost at L=17** (~150 s of the 225 s setup). If pairwise sweeps become routine, consider caching constructed operators across array tasks (Tier 3 work, not currently done).
- **Per-realization wall variance**: at fixed L+observable shape, per-iter evolve cost varies ~2× across realizations because Krylov iterations to converge `evolve()` to tolerance depend on the spectrum of `H_realization`. Plan walltime for the slow tail, not the median.
- **save_convergence resume gap**: when a job preempts mid-run with `save_convergence: true`, pre-resume rows of `r{rs}_convergence.h5` come back as zeros (running-mean history is RAM-only, not in checkpoint). Detect via `attrs['s_idx_start'] > 0`; rows `[0:s_idx_start]` are unreliable. Result `.h5` (cumulative-sum-based) is unaffected.

## How to update this file

After a representative job completes:
1. Pull `MaxRSS` from `sacct -j <jobid> --format=JobID,State,Elapsed,MaxRSS`.
2. Pull steady-state step rate from the tqdm tail in the `.out` log.
3. Compute setup overhead = `End - Start - evolve_wall_from_log`.
4. Append a row to **Measured runs** with the date, config name, and job ID.
5. If the sweep is a new shape (new L, new observable mix), also add a row in
   **Recommendations**.

Keep rows even when superseded — historical entries help spot regressions in
the dynamite/SLEPc stack across versions.
