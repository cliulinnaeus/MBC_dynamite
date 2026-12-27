# Plan: cooling-frequency sweep — hole burning at other frequencies, diagonal cooling ratio, pairwise at W = 5 / 10

Status: **approved 2026-12-16 (user approved F4–F10 at once).** F1–F10 done (2026-12-18): every block ran, downloaded, processed and analysed; notebook `notebooks/analysis/MBC_reset/freq_sweep.ipynb`.

(Previous plans — NV-field autocorrelation production and the fine Ω_d probe scan P1–P9 — are complete; see the
git history of this file, last at 720ef1f.)

Notation: Ω_c = Rabi frequency of the cooling cycle, Ω_d = of the detection cycle, ω = √2Ω in MHz (repo
convention). All existing cooled data have ω_c = 4.0 MHz (Ω_c = 2√2).

## What the three tasks answer

| Task | Run | Question it answers |
|---|---|---|
| 1 | Burn at ω_c = 3.0 and 5.0 MHz; fine ±X probe scan around ω_c; S₁(ω) | Do the hole and the sharp probe resonance follow ω_c? Is "T₋/T₊ ≫ S₁(+)/S₁(−), growing with W" specific to 4.0 MHz? (memory: fine-probe-scan open question; Obsidian Q1) |
| 2 | Cool at Ω, detect at the same Ω, sweep Ω | On-resonance cooling ratio versus frequency. Against the July runs (cooled at 4.0, detected at Ω) it is the detuning test of Obsidian Q5: is the second cycle blocked only at the frequency that was cooled? |
| 3 | Bond-resolved energies during cycle 1 with disorder | Where the removed energy sits, bond by bond, at W = 5 and 10 (Obsidian Q3) |

The echo question (Q4) is handled by the density-matrix repo's own plan and is not part of this one.

## What already exists (not rerun)

| Data | W | Ensemble | Where |
|---|---|---|---|
| S₀ and S₁ at ω_c = 4.0 (τ′ ≤ 200 μs) | 0, 5, 10 | r309–318 × i14–63 | `results/nv_field_autocorr_L17_W*_Omega2.828_n1` |
| Fine ±X probe scan, ω_c = 4.0, 13 ω_d in 3.5–4.5 | 0, 5 | r309–318 × i14–63 | `results/detect_cycle1_W{0,5}_*` |
| Same | 10 | r309–458 × i14–63 | `MBC_dynamite_gpu/results/detect_cycle1_W10_*` |
| Coarse ±X probe, ω_c = 4.0, ω_d = 2, 3, 3.5, 3.75, 4, 4.25, 4.5, 5, 6 | 5, 10 | r309–458 × i14–63 | `MBC_dynamite_gpu/results/prod_reset_L17_Omega*_W{5,10}_*` |
| Coarse ±X probe, ω_c = 4.0, ω_d = 1, 2, 3, 3.5, 4.5, 5, 6, 8 | 0 | r309–458 × i14–163 | `MBC_dynamite_gpu/results/prod_reset_L17_Omega*_reset*` |
| Cycle-1 states at ω_c = 4.0 | 0, 5 (500 each), 10 (r309–313) | i14–63 | `final_state/cycle1_state_L17_W*_Omega2.828` |
| Bond-resolved (pairwise) energies, cycle 1 at ω_c = 4.0, 101 time points | 0, 0.1, 1.0 | r309–458, 150-init mean | `MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W0.1,_W1.0}` |
| Same, per pair | 0 | r312–314 × i14–163 | `results/prod_L17_pairwise_longt_Omega2.828` |

Two findings from the inventory:

- **No cooling run exists at any ω_c other than 4.0 MHz.** Tasks 1 and 2 are all new, except the ω = 4.0 point.
- **Bond-resolved energies do not exist at W = 10.** I found them only at W = 0 (no disorder), 0.1 and 1.0. Every
  W = 5 and W = 10 run was made with `pairwise: false`. So for task 3 the missing ones are W = 5 and W = 10, not
  W = 0 and 5 (decision D5).

## Design: one cooling run per (W, ω_c), everything else reads its saved state

```
COOL (W, Ω_c): fresh |−X⟩⊗Haar, 200 μs, dt = 2, save the state at t = 200
   ├── probe ±X at Ω_d = Ω_c          (task 2; also the centre of the task 1 fine scan)
   ├── probe ±X at Ω_d = Ω_c + δ      (task 1 fine scan, ω_c = 3.0 and 5.0 only)
   └── autocorrelation of the saved state → S₁(ω)   (NV untouched, no re-evolution)
```

How repeated work is avoided:

1. **S₀ is never recomputed.** S₀ is the spectrum of the Haar state under H_pp, which does not contain Ω. The
   existing S₀ (same realizations and inits) pairs with every new S₁. New autocorrelation runs take one snapshot
   instead of two, which halves their cost.
2. **Each 200 μs cooling evolution is done once.** The probes and the autocorrelation both start from the saved
   state. The autocorrelation uses `NV_state: same` with a snapshot at t = 0 of the loaded state. This is exact:
   C after the reset equals C before it on average (test T1 of the autocorr plan).
3. **Task 1 is a subset of task 2.** The two task 1 frequencies are sweep points, so their cooling runs and
   on-resonance probes are shared.
4. **The ω = 4.0 sweep point is not rerun** at any W (centre of the existing fine scans).
5. **The off-resonance reference for task 2 is not rerun.** July already has "cooled at 4.0, detected at ω_d" on
   the same ω_d grid, with the same seeds at W = 5 and 10.
6. **Cooling runs use dt = 2 (100 steps), not one 200 μs step.** Same cost (15 min versus 10–25 min per pair,
   BENCHMARKS 2026-12-08), and it adds the cycle-1 NV energy trace at every Ω_c, checkpoints, and no
   `-mfn_max_it`.
7. **W = 0 pairwise is not rerun** (exists).
8. **States are downloaded and kept** (25 GB), so any later probe or spectrum at these frequencies needs no new
   cooling run.

## Run matrix

Ensemble everywhere: r309–318 × i14–63 (500 pairs), L = 17, T = 200 μs, CPU noshell + `prune_zeros`, chunk mode,
legacy reset seed (as the December scan). W = 0 uses `onsite_enabled: false`.

Sweep grid: ω_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz (8 new points; 4.0 exists). Ω_c = 0.7071, 1.4142, 2.1213,
2.4749, 3.1820, 3.5355, 4.2426, 5.6569.

| Block | Task | What | Configs | Pairs | Core-h (median est.) |
|---|---|---|---|---|---|
| A | 1, 2 | COOL at 8 ω_c × 3 W | 24 | 12 000 | 3 000 |
| B | 2 (and 1) | ±X probe at ω_d = ω_c, 8 ω_c × 3 W | 48 | 24 000 | 6 000 |
| C | 1 | ±X fine scan at ω_c = 3.0 and 5.0: δ = ±0.0125, ±0.0375, ±0.25, ±0.5 MHz, 3 W | 96 | 48 000 | 12 000 |
| D1 | 1 | S₁ from the saved states, ω_c = 3.0 and 5.0, 3 W | 6 | 3 000 | 7 000 |
| D2 | 2 | S₁ from the saved states, the other 6 ω_c, 3 W | 18 | 9 000 | 21 000 |
| E | 3 | Cycle 1 at ω_c = 4.0 with `pairwise: true`, W = 5 and 10, states saved | 2 | 1 000 | 300 |
| | | **Total without D2 / with D2** | 176 / 194 | 88 000 / 97 000 | **28 000 / 49 000** |

For scale: the December campaign (autocorr production + fine scan) was about 16 000 core-h.

Sizing basis (BENCHMARKS.md, packed nodes):

- **A, B, C** (100 steps, 7 observables, checkpoint every 25 steps): median 15 min per pair, worst 37. As the
  December probes: `pairs_per_task: 5`, `time_minutes: 360`, `est_s_per_step: 33`, `mem_mb: 2048`, partition
  `serial_requeue,sapphire,shared`.
- **D** (4000 t′ calls, one snapshot, not checkpointed): median per pair 3.3 h at W = 10, 2.1 h at W = 0, 1.7 h at
  W = 5; worst case 4.5 h (half of the 539 min seen for two snapshots). One pair per task, `time_minutes: 480`,
  `mem_mb: 3072`, partition `sapphire,shared`.
- **E** (262 observables): same step cost (measurement 0.45 s per step), MaxRSS 2.58 GB → `mem_mb: 4096`,
  `pairs_per_task: 4`, `time_minutes: 360`.
- **Wall time**, from December's throughput: A about 6 h, B + C about 1.5 days, D1 about 1 day, D2 about 3 days.
- **Storage**: 12 000 states × 2 MB = 25 GB (204 GB free locally); results about 2 GB.

By-product of E: the W = 10 cycle-1 states at ω_c = 4.0 for r314–318, which are missing locally.

## Decisions (recommendation first)

- **D1 Task 1 frequencies: ω_c = 3.0 and 5.0 MHz.** S₀ there is 0.75–1.0 of its value at 4.0 for every W (computed
  from the existing data), so the hole should be as visible. Both are 30 hole widths from 4.0 and both are July
  probe frequencies. Alternative: 2.0 and 6.0 MHz.
- **D2 Sweep grid: the 9 July frequencies** (1, 2, 3, 3.5, 4, 4.5, 5, 6, 8 MHz), so every new point has an
  existing off-resonance partner. Alternative: add points.
- **D3 Fine grid at 3.0 / 5.0: 9 points** (centre plus the 8 offsets in block C). This is a subset of December's
  13: it keeps the four baseline points of the contrast and the five inner points that resolve a 0.025–0.045 MHz
  peak. Alternative: all 13 (+24 000 pairs, +6 000 core-h).
- **D4 S(ω) for the sweep: staged.** I read "simulate S(ω) directly this way" as the autocorrelation spectrum of
  the bath cooled at each sweep frequency, to compare T₋/T₊(Ω) with S₁(+√2Ω)/S₁(−√2Ω). D1 gives that at 3.0, 4.0
  and 5.0. D2 (the other six) is the largest block, so it is the last step with its own go-ahead; the saved
  states make it a pure add-on. If you meant something else, say so. Note that blocks A and B already give the NV
  relaxation rates at every Ω at no extra cost.
- **D5 Task 3: W = 5 and W = 10** (see the inventory). Protocol: cycle 1 at ω_c = 4.0, dt = 2, all 120 P1–P1
  bonds (ZZ and flip-flop) and 16 NV–P1 bonds, as `prod_L17_pairwise_longt`. All 10 realizations, because the
  cost is small. Tell me if you want bond energies in the detection cycle or at other ω_c as well.
- **D6 Platform: CPU chunk mode**, as December. The GPU cluster directory was purged.

## Steps (go-ahead for H1–H8 given 2026-12-22)

- [x] **F1 Configs.** New `scripts/make_freq_sweep_configs.py` → `sim_configs/freq_sweep/` with the lists
  `cool.txt`, `probes.txt`, `autocorr_d1.txt`, `autocorr_d2.txt`, `pairwise.txt`, plus L = 9 local configs.
  Job names carry both frequencies: `cool1_L17_W{W}_Oc{Ω_c}`, `detect_W{W}_Oc{Ω_c}_Od{Ω_d}_reset{p,m}X`,
  `nv_field_autocorr_L17_W{W}_Oc{Ω_c}_s1`, `cool1_pairwise_L17_W{W}_Oc2.828`. No code change is expected.
  - Done 2026-12-16: 194 production configs (A 24, B 48, C 96, D1 6, D2 18, E 2) + 11 local L = 9 configs.
    All parse; every loaded state directory is written by a config of the set; estimated use of the time
    limit: A/B/C 76 % of 360 min, D 56 % of 480 min, E 63 % of 360 min.
  - Extra lists: `cool_and_pairwise.txt` (A + E, for F6) and `local.txt` (F2, in run order).
  - The autocorrelation-from-state configs take one dt = 2 step after the snapshot (`total_time` must be
    positive); about 15 s per pair.
  - `--yao-every N` exists as in December but defaults to 0 (no config uses `yao`).
- [x] **F2 Local tests (L = 9, Docker).**
  - COOL → probe ±X chain at a new Ω_c; NV E(0) = ±Ω_d/√2.
  - Autocorrelation from a saved state equals the in-run snapshot at t = 200 of a fresh run (expect ≤ 1e-8).
  - Pairwise with disorder on CPU noshell + prune (new combination): bond sums equal the collective energies.
  - Grep for `PAIR FAILED` / `Traceback`; check the files exist.
  - Done 2026-12-16: all 11 configs of `local.txt` ran (44 pairs, 0 failed, no traceback). Checks in
    `tests/freq_sweep_local_check.py`, all pass, at W = 10 and W = 0 (ω_c = 3.0 MHz, 2 r × 2 i):
    - E_NV(0) = −Ω/√2 (cooling run) and ±Ω/√2 (probes) to 4e-15; total energy conserved to 6e-13.
    - State loading with `NV_state: same`: all observables at t = 0 equal the end of the cooling run, bit for bit.
    - **Autocorrelation from the saved state = in-run snapshot at t = 200: max |ΔC| = 0 (bit-identical).** It
      differs from the Haar-state C₀ by 0.084, so the cooled state is what was loaded.
    - Pairwise + disorder on CPU noshell + prune: bond sums equal the collective energies to 1e-15; the saved
      state equals December's state of the same seeds (no pairwise) to 1e-13.
- [x] **F3 Dry runs** of every config: task counts, percent of the time limit, partitions.
  - Done 2026-12-16: all 194 production configs exit 0, no warning. Job files (local paths; the cluster
    regenerates its own):

    | Block | Arrays | Tasks per array | `--time` | `--mem` | Partition | Est. use of limit |
    |---|---|---|---|---|---|---|
    | A cool | 24 | 100 (5 pairs) | 6 h | 2048 MB | `serial_requeue,sapphire,shared` | 76 % |
    | B + C probes | 144 | 100 (5 pairs) | 6 h | 2048 MB | `serial_requeue,sapphire,shared` | 76 % |
    | D1 / D2 autocorr | 6 / 18 | 500 (1 pair) | 8 h | 3072 MB | `sapphire,shared` | 56 % |
    | E pairwise | 2 | 125 (4 pairs) | 6 h | 4096 MB | `serial_requeue,sapphire,shared` | 63 % |

    Totals: 2 650 tasks for F6 (A + E), 14 400 for F7 probes, 3 000 for D1, 9 000 for D2. Every job file
    ends with `exit $rc` and carries `--requeue`, `--account=yao_lab`, no per-array email.
- [x] **F4 Push, pull on the cluster.** Check `dynamite.sif`, `find python_libs -type f | wc -l`, `squeue`, no old
  directories with these names, `sbatch --test-only` per partition.
  - Done 2026-12-16: pushed 5537c85, pulled on the cluster. `dynamite.sif` present (Nov 30), `python_libs` 1689
    files, queue empty, no results/log/state directory with any of the new names. Cluster `final_state/` still
    holds the December cycle-1 states (W = 10: 250). `--test-only` start estimates: `serial_requeue` now,
    `shared` ~5 h, `sapphire` 2026-12-30 (packed; a `kuang` reservation takes 3 sapphire nodes 12-16 to 12-20).
- [x] **F5 Cluster validation of the new path.** (array 2979575, 5 pairs, `serial_requeue,shared`,
  config `val_nv_field_autocorr_L17_W10_Oc2.828_s1`, submitted 2026-12-16 17:18) Autocorrelation from the existing W = 10, ω_c = 4.0 states
  (r309 × 5 inits): C must match December's production C₁ to about 1e-8. It also gives the per-call time that
  sets `time_minutes` for D.
  - **Passed 2026-12-16.** Max |ΔC| = 7.4e-11 over the 5 pairs (2001 t′ points each), md5 equal after download.
    Runtime 2 h 21 to 2 h 47 per pair (about 4.2 to 5.0 s per t′ call), 1.5 GB. The D limits (480 min, 3072 MB)
    stay. Three pairs were preempted once on `serial_requeue` and finished on `shared`.
- [x] **F6 Blocks A + E** (controller 2979810 on `cool_and_pairwise.txt`, K = 13, submitted 2026-12-16
  17:20; started in parallel with F5 because A and E do not use the new autocorrelation path) (26 configs, one multi-sweep controller). Verify 12 000 + 1 000 states; start the
  state download at once (purge).
  - **Done 2026-12-17 00:05**, 26 of 26 configs, 0 failed pairs. Six tasks died at container start with
    `Input/output error` reading the image (node file system) and were rerun by `chunk_sweep.sh`. Checked: 13 000
    states (24 × 500 + 2 × 500), 3 files each, all `.vec` 2 097 160 B; 500 result files per config, sizes uniform
    per W; no `Traceback` or `PAIR FAILED` in any `.out`. 26 GB, downloaded to `final_state/<job>` (new folders) and checked by rsync checksum on 2026-12-17: 0 files
    differ in all 26 folders.
- [x] **F7 Blocks B + C** (144 probe configs, multi-sweep controller, K = 13) **and D1** (6 arrays), in parallel.
  - D1 submitted 2026-12-16 22:50, before the end of F6: it reads only the states at Ω_c = 2.121 and 3.536, whose
    six configs were done and checked (500 pairs, 3 files each, uniform sizes). Arrays 3056790, 3056792, 3056799
    (W = 0, 5, 10 at 2.121), 3056826, 3056834, 3056838 (W = 0, 5, 10 at 3.536).
  - D1 done 2026-12-17: 6 × 500 tasks COMPLETED, 500 result files per array.
  - Probes submitted 2026-12-17 00:15: controller 3073535 on `probes.txt`, K = 13. The empty `results/` and `log/`
    folders of `detect_W10_Oc2.121_Od2.121_resetpX` and `nv_field_autocorr_L17_W10_Oc2.121_s1` were made by the
    F4 `--test-only` run (2026-12-16 17:17:58); no collision.
  - Probes at 2026-12-17 19:51: 78 of 144 configs done. One pair failed (task 3293584_42, r313_i24) in
    dynamite's `check_version` (`could not convert string to float: ''`, an empty version-check cache file, likely
    two tasks touching it at once); `chunk_sweep.sh` reran the chunk and the config is complete, 500/500.
  - Second failed pair 2026-12-18 00:51 (task 3396983_44, `detect_W5_Oc3.536_Od3.359_resetmX`, r313_i34): import of
    `SLEPc.cpython-311-x86_64-linux-gnu.so` gave `Input/output error` (node file system), 0.0 min, transient. The
    other 4 pairs of the chunk ran. The config's array was still running; `chunk_sweep.sh` reruns missing pairs
    after it ends. Check at F9 that r313_i34 exists. Probes at 00:51: 103 of 144 done; queue 4 312 jobs.
  - Probes done 2026-12-18 09:55: controller 3073535 COMPLETED (30 h 04 min), "144 complete, 0 handed off,
    0 failed". r313_i34 was rerun; its folder has 500 files.
- [x] **F8 Block D2** (18 arrays), if still wanted after a first look at D1.
  - First look at D1 (`scripts/sweep_D1_first_look.py`, statistic as fixed under F10): significant holes at −ω_c in
    2/2/1 (W = 0), 5/4/3 (W = 5), 5/3/2 (W = 10) of 10 realizations at 3.0/4.0/5.0 MHz; controls 0–1 of 10; the
    same seeds carry the hole at all three frequencies (r309, r310, r312, r315). The hole follows ω_c.
  - **User chose 2026-12-17: submit D2 now**, in two halves because of the 10 100-job queue limit. First half
    (ω_c = 1.0, 2.0, 3.5 MHz × 3 W) submitted 20:04: arrays 3345977, 3345980, 3345982, 3345997, 3346015, 3346017,
    3346018, 3346019, 3346033. Second half (4.5, 6.0, 8.0 MHz) goes in when our queue is ≤ 4 200 jobs.
  - D2 finished by 2026-12-18 09:00: 8 998 / 9 000 tasks COMPLETED, 500 result files in 16 of 18 folders. Two tasks
    FAILED in 2–4 s on node faults: 3374985_271 (`nv_field_autocorr_L17_W10_Oc4.243_s1`, r314_i35, `libhwloc.so.15:
    cannot read file data: Input/output error`, holy7c12103) and 3374987_379 (`nv_field_autocorr_L17_W5_Oc5.657_s1`,
    r316_i43, OpenMPI `PML ob1 cannot be selected`, holy7c06507). Rerun: `sbatch --array=<idx>` on the generated
    jobfile (pattern of `chunk_sweep.sh`); the jobfile is not edited and existing outputs are skipped.
    User approved 2026-12-18; resubmitted 10:16 as 3480242_271 and 3480243_379 with `--exclude=holy7c12103,holy7c06507`.
    Both COMPLETED (exit 0, 1 h 07 and 2 h 12); all 18 D2 folders now 500/500, uniform file size. F8 done.
- [x] **F9 Download, verify (md5, never overwrite), process** with `process_results.py`. BENCHMARKS rows.
  - 2026-12-18: 188 folders (2.4 GB) downloaded with `rsync --ignore-existing` into empty local folders of the same
    name (made 12-16 17:15, no files); the 7 already-local folders (D1, F5 validation) were complete and skipped.
    `rsync -c -n` over all 195 folders: 0 file differences (11 lines, folder timestamps only); counts match.
  - `process_results.py` on the 194 sweep folders (not the F5 validation): 194 `processed_results/<job>_averaged.h5`,
    all 10 realizations × 50 init states, 0 errors. Output prints metadata only; no result was looked at.
  - BENCHMARKS: four rows (blocks A, E, probes B + C, autocorr D1 + D2). The 4 FAILED probe tasks were 1 empty
    version-check cache and 3 I/O errors loading shared libraries; two died before any pair, without a
    `PAIR FAILED` line, which the watcher does not see (it greps for that line). All were rerun by `chunk_sweep.sh`.
    Total ≈ 51 500 core-h.
- [x] **F10 Analysis.** New notebook: hole and fine-scan line shape at 3.0 / 4.0 / 5.0 per W; diagonal versus
  off-diagonal T₋/T₊ against frequency; T₋/T₊ against S₁(+)/S₁(−); bond energies against W.
  - **Hole statistic, fixed 2026-12-16 17:35, before any block A or D1 result was opened.** Same as
    `scripts/ar_E005_dip_vs_local_baseline.py`, with the centre moved to the cooling frequency
    c = −√2 Ω_c (−3.0, −4.0, −5.0 MHz): dip c ± 0.10, flanks c ± [0.30, 0.60], depth = 1 − R(dip) /
    mean R(flanks), R = band sum of S₁ / band sum of S₀, paired bootstrap over the 50 initial states, a dip
    counts above 3 errors. Mirror at +c; each cooled spectrum is also evaluated at the two frequencies at
    which it was not cooled, as controls. No window is tuned per realization.
  - **Disclosure.** At 17:30 I read a one-line summary of the Theorist's blind predictions (E011) in
    `autoresearch/queue.md`: the r314 positions, the three seeds without a hole, and the diagonal to
    off-diagonal ratio. The windows above are those of E005, written before that. Any analysis choice made
    later than this note is not blind to those predictions.
  - **Added 2026-12-17 after the D1 first look** (dispatcher's review, fixed before F10 starts):
    1. Error bar: the bootstrap over initial states is too small for some seeds (5 of 180 control readings above
       3 errors, 0.2 expected; r311 and r314 have err < 0.01). Add the spread over flank choices (inner edge 0.25 /
       0.30 / 0.35, outer edge 0.50 / 0.60 / 0.70 MHz) in quadrature, and report the control false-positive rate.
    2. Cross-window control for the disorder average: each spectrum read in the ±ω windows of the other two cooling
       frequencies, so a moving hole is told apart from one broad tilt read at three places.
    3. Mirror test two-sided: report the antisymmetric part (dip at −ω_c together with a peak at +ω_c).
    4. One panel per hole seed (r309, r310, r312, r315, r317), three cooling frequencies overlaid.
    5. The r318 edge (E028): the edge statistic at the predicted splitting, read in the D1 spectra at 3.0 and
       5.0 MHz, with the same controls as E028 (c ± 1, ± 2 MHz; the same centre in the nine other seeds).
  - **Added 2026-12-17 23:30 (dispatcher, E053b):** run `scripts/ar_E053_bond_energy_vs_weight.py` unchanged on
    block E (`results/cool1_pairwise_L17_W{5,10}_Oc2.828`, only the job list changes) and report against the
    prediction in `autoresearch/queue.md` at 50bb151 (W = 10: bonds of the two strongest P1 carry ≥ ½ of the
    P1–P1 change; ρ(−ΔE, w) ≥ +0.5).
  - **User, 2026-12-18: the F10 analysis goes in a Jupyter notebook** (`notebooks/analysis/MBC_reset/freq_sweep.ipynb`,
    not committed). It opens with the raw curves of every recorded observable for each block, then the processed
    analysis, labelled as such. Scripts for the dispatcher comparisons can stay, but every sweep figure is in the
    notebook.
  - **Added 2026-12-18 (dispatcher, order of the F10 comparisons).** Six predictions are on file. For each: commit
    my own table and figure first, then open the prediction file, then report the comparison, citing the commit
    hash of the table and stating that the file was unopened before it.
    - E038, my own pre-registration (b3b8182): on/off count at the six D2 cooling frequencies, script exactly as
      the note; list any difference.
    - E053b (above).
    - E049 (`autoresearch/reports/E049_theorist.*`, closed): fit-free tail ratio for cooling at 3.0 and 5.0 MHz,
      blocks B and C. E041 definitions; per seed, W and probe frequency; plateau ratio; seeds without a decaying tail.
    - E033 (`autoresearch/reports/C3_band_theorist.*`, closed): blind edge scan of r318, r311, r314 in D1 with the
      E028 statistic (review item 5 above).
    - E011, E013 (closed): the sweep predictions, plus review items 1–4 above.
    - E032_*, E040_* stay closed and are not part of F10.
    - Null calibration: bootstrap over initial states alone is too small. Use never-cooled windows or
      pseudo-resonances, fixed before the cooled windows are looked at.
  - **F10 sub-steps (user said go 2026-12-18).** Scripts in `scripts/sweep_F10_*.py` write tables (json/md) and
    figures to `autoresearch/reports|figures/F10_*`; the notebook loads and shows them. Each comparison: commit my
    table and figure, then open the prediction file, then report.
    - [x] a. Notebook raw section: every recorded observable, blocks A (cooling traces), B + C (probe traces),
      D1 + D2 (S₁/S₀ per ω_c), E (collective energies and the bond sums).
    - [x] b. E038 on D2: `scripts/ar_E038_d2_on_off.py`, exactly the note at b3b8182, committed before its first run.
    - [x] c. E053b: `scripts/ar_E053b_bond_energy_blockE.py`, a copy of the E053 script in which only the data
      source and job list change (block E is per-init: inits are averaged first, which is linear, as July's
      batched files; 10 realizations, 50 inits). Diff against E053 committed with it. Then open queue.md at 50bb151.
      - b done (a6ac63a script, d7fa543 result): C6 groups hold at all six D2 frequencies (W10 the five, W5 four,
        W0 r309); the low-frequency (tilt) prediction fails, all five pass at 1.0 and 2.0 MHz.
      - c done (5027b1f own table, dd77c87 comparison): at W10 near-2 share 0.13, rho +0.10; prediction (≥ 0.5,
        ≥ +0.5) fails.
    - [x] d. E049: tail ratio at 3.0 and 5.0 (blocks B + C), E041 definitions. Block C has 4 off points
      (δ = ±0.25, ±0.5), not 8; K uses their median, null = each as pseudo-resonance. Then open E049_theorist.*.
      - Done: e57e802 own table, 10194f3 comparison. Resonance follows ω_c; K grows with W at 3/4/5 alike; E049
        holds except the weak-five plateau at 3.0 MHz.
    - [x] e. E033: E028 edge statistic in D1 (3.0, 5.0) at the E028 centres for r318, r311, r314 with E028's
      controls, plus a scan of the step over c ∈ [−10, −1] MHz for those seeds. Then open C3_band_theorist.*.
      - Done: dc288b3 own scan, 0106c33 comparison. W = 10 edge moves with √(ω_c² + J₀max²/4) in r318, r314;
        r311 fails; r318 at W = 5 keeps a step near 7.35 with 3.0 MHz cooling.
    - [x] f. E011/E013: hole statistic at 3/4/5 with review items 1–4. **Null, fixed now (2026-12-18, before any
      null value is computed):** the same depth statistic and error (bootstrap ⊕ flank spread, item 1) at the
      never-cooled centres ±1.5, ±2.5, ±5.5, ±7.0 MHz (E038's nulls) in each of the three cooled spectra; z at the
      nulls gives the false-positive rate and k_W = std of null z; a hole counts at z > 3 (as fixed) and is also
      reported at z/k_W > 3. Disclosure: the cooled windows at 3.0/5.0 were seen in the D1 first look (F8).
      Then open E011/E013.
      Done: own table f084a5e; comparison 1b486a6 (E013 A1, A2, A5, A6 hold; A4: r314 follows Shift by E013's
      own rule; W5/W10 depth line fails; E011 P2a holds, P2b and P2e fail). Dispatcher's E058 after it: script
      e667044 before the run, report 061f020 (holds by sign 8/8, 2/8 pass the cut).
    - [x] g. Task 2: on-resonance TR, PR (block B) against ω_c per W, beside July's off-diagonal (cooled at 4.0,
      probed at ω_d) at the same ω; and TR against S₁(+ω_c)/S₁(−ω_c) from D (all 9 ω_c).
    - [x] h. Task 3: bond energies at W = 0, 5, 10 (E and the existing W = 0): bath change by bond, against W.
    - [x] i. Report to the user and the dispatcher; Obsidian.
    Done 2026-12-18: g 14c7dd3 (diagonal blocking flat in ω_c 1–8 MHz; D/O 1.4–1.7 at W = 10, 1.2–1.4 at W = 5,
    1.1–1.5 at W = 0; E011 item 3 scored), h 49b7be4 + 93b224e (bath change by term and bond; E011 item 4 scored),
    a: `notebooks/analysis/MBC_reset/freq_sweep.ipynb` (not committed), raw blocks A–E, then all processed figures.

**Resource estimate:** about 28 000 core-h without D2 (range 20 000–45 000), 49 000 with it; 25 GB of states;
3–4 days of wall time without D2, about a week with it, queue permitting.



---

# Plan: hole relaxation at L = 17 (H1–H8) — drafted 2026-12-22, approved 2026-12-22

Status: **approved by you on 2026-12-22 with the full probe grid; go-ahead given for H1 to H8.** Asked by you via the dispatcher (E088), with your specifications of 2026-12-22:
cooling at 4.0, 3.0 and 5.0 MHz; a full probe scan; no NV reset before the wait, NV reset for the probe;
50 initial states per seed.

## What you asked, and the protocol this plan runs

Your words: "run the hole relax run on dynamite, for W = 0, W = 5, and W = 10 with the 10 disorder realizations
seeds we are currently using. use two time points, one at 200 us, one at 100 us after the first cooling cycle.
don't reset the NV, and then decouple NV and P1 bath (you can set NV-P1 interaction to 0). for probing, reinstate
the NV-P1 interaction and probe with NV to extract the cooling ratio. also directly compute the spectrum of the P1
as well".

Protocol (L = 17, r309–318 × i14–63, W = 0, 5, 10, ω_c = 3.0, 4.0, 5.0 MHz):

1. **Cycle 1** at ω_c: 200 μs from |−X⟩ ⊗ Haar. **Not rerun**: the saved end states are used (see a). No reset at
   its end.
2. **Wait** t_w = 100 μs and 200 μs, **no reset**, NV decoupled: `hamiltonian.type: P1_only` (H = H_P1: P1–P1
   Ising + flip-flop + onsite, unchanged; NV–P1 coupling and NV drive off), `NV_state: "same"`. Chained:
   0 → 100 μs, then 100 → 200 μs from the saved 100 μs state; both states saved.
3. **Measurements** on each waited state, each a separate run that loads it:
   - (i) **±X probe**: NV **reset** at the start (X measurement, then flipped to +X, or to −X, as in the detect
     runs), NV–P1 interaction and drive back on (`full_H`) at the probe frequency ω_d, 200 μs at dt = 2. Gives
     the cooling ratio (fitted T₋/T₊ as in notebook 01, and the fit-free tail ratio κ₊/κ₋).
   - (ii) **P1 spectrum** directly: C(τ) = ⟨B_loc(τ) B_loc(0)⟩ of the waited state, B_loc = Σ_i J_0i σᶻ_i/2 (the field
     the P1 make at the NV), τ ≤ 200 μs, 2001 points, evolved with the bath Hamiltonian H_P1 (the D1/D2 runs
     exactly). **No reset and nothing else is done to the NV** (`NV_state: "same"`): the NV stays as cycle 1 left
     it, and C(τ) contains only bath operators evolved by the bath, so the NV state does not enter. S(t_w)/S₀
     against the Haar spectrum S₀ on disk.
4. **Reference at t_w = 0**: on disk, not rerun (see b).

Where this reading may differ from what you meant:
- For (ii) the NV–P1 interaction is **not** switched back on. The spectrum code always evolves B_loc with H_P1, as
  in every spectrum so far; with the coupling on it would not be the spectrum of the P1 alone. A coupled version
  would be a code change (tier B, own approval).

## Points settled by you, and what they mean

**a. Cooling frequencies 3.0, 4.0, 5.0 MHz. Cycle-1 states: all on local disk, none to regenerate.**

| ω_c | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 3.0 | `cool1_L17_W0_Oc2.121` (sweep A, 12-16) | `cool1_L17_W5_Oc2.121` | `cool1_L17_W10_Oc2.121` |
| 4.0 | `cycle1_state_L17_W0_Omega2.828` (12-08) | `cool1_pairwise_L17_W5_Oc2.828` (block E, 12-16) | `cool1_pairwise_L17_W10_Oc2.828` |
| 5.0 | `cool1_L17_W0_Oc3.536` | `cool1_L17_W5_Oc3.536` | `cool1_L17_W10_Oc3.536` |

Each 500 pairs (r309–318 × i14–63), 1 GB. Block E states equal December's (no pairwise) to 1e-13 (F2). The
December `cycle1_state_L17_W10_Omega2.828` has only 250 pairs, hence block E for W = 10. On the cluster they
should still exist (written 12-08 / 12-16, purge at 90 days); checked in H4, uploaded by rsync if not.

**b. Full probe scan: the zero-wait grid of each cooling frequency, so every waited point has its t_w = 0 partner.**

| ω_c | Probe ω_d (MHz) | Points | t_w = 0 partner on disk |
|---|---|---|---|
| 3.0 | 2.5, 2.75, 2.9625, 2.9875, **3.0**, 3.0125, 3.0375, 3.25, 3.5 | 9 | sweep block C, all W, per initial state |
| 4.0 | 3.5, 3.75, 3.875, 3.9375, 3.9625, 3.9875, **4.0**, 4.0125, 4.0375, 4.0625, 4.125, 4.25, 4.5 | 13 | W = 0, 5: December scan (per initial state); W = 10: July scan (init-averaged files, same seeds and reset draws) |
| 5.0 | 4.5, 4.75, 4.9625, 4.9875, **5.0**, 5.0125, 5.0375, 5.25, 5.5 | 9 | sweep block C, all W |

31 points per W, two signs, two waits, three W: **372 probe configs, 186 000 pairs.**

Options:
- **Recommended: the grid above** (~55 800 core-h for the probes).
- Common 9-point grid for all three (ω_c + −0.5, −0.25, −0.0375, −0.0125, 0, +0.0125, +0.0375, +0.25, +0.5; at
  4.0 a subset of the December/July grid, so still paired): 27 points per W, **−7 200 core-h**.
- Add the July coarse points at ω_c = 4.0 (W = 0: 1, 2, 3, 5, 6, 8; W = 5 and 10: 2, 3, 5, 6 MHz): +14 points,
  **+8 400 core-h**. Their t_w = 0 files are init-averaged; at W = 0 they averaged 150 other initial states, so
  W = 0 there would not be paired.

**c. NV: no reset at the end of cycle 1 or during the wait; reset at the start of each probe.**
- The wait is 1_NV ⊗ U_P1 (`P1_only`). The probe's reset acts on the NV only: projector (1 ± σˣ)/2 and σᶻ. The two
  commute, the reset probability ⟨(1 + σˣ)/2⟩ is the same before and after the wait, and the random number is the
  same (legacy policy: seed = initial-state seed). So resetting at the probe after the wait (this plan) gives the
  same state, trajectory by trajectory, as resetting before it. The probe at t_w uses the same reset outcome as the
  t_w = 0 probe on disk: the comparison is paired. Checked at L = 9 (H2).
- Spectrum (ii): no reset at any point (see protocol).

**d. NV during the wait; code path.** `P1_only` drops the NV drive and the NV–P1 coupling together; the NV does
nothing. A "drive on, coupling 0" Hamiltonian would leave the bath state identical (the drive (Ω/√2)σˣ also commutes
with the bath evolution and with the X reset) and does not exist as an option. **No change to the four core
files.** `P1_only` + `NV_state: "same"` ran in E075; `P1_only` + `save_final_state` and chained loading are new and
tested in H2.

**e. 50 initial states per seed. Expected errors at 50** (10 realizations):
- Probe, t_w = 0, on resonance, error = jackknife over realizations:

  | ω_c | tail ratio κ₊/κ₋, W = 0 / 5 / 10 | fitted T₋/T₊, W = 0 / 5 / 10 |
  |---|---|---|
  | 3.0 | 1.73 ± 0.16 / 1.45 ± 0.05 / 1.59 ± 0.05 | 1.9 ± 0.4 / 1.8 ± 0.3 / 4.7 ± 2.4 |
  | 4.0 | 1.72 ± 0.14 / 1.50 ± 0.04 / 1.54 ± 0.05 | 2.9 ± 0.5 / 2.6 ± 0.4 / 8 ± 5 |
  | 5.0 | 1.69 ± 0.12 / 1.56 ± 0.05 / 1.65 ± 0.09 | 5.1 ± 1.1 / 3.8 ± 0.7 / 12 ± 9 |

  The waited values carry about the same error; the change from t_w = 0 is paired (same realizations, states and
  reset draws), so its error is smaller. The fitted ratio is a tail extrapolation in most realizations (notebook
  03); the tail ratio is the robust number.
- Spectrum (E075's projection, 4.0 MHz, ratio of the hole statistic after/before, the five weakly coupled
  realizations): **0.28–0.34 at W = 0** (above E075's 0.2 limit: W = 0 will not be readable at 50 states),
  0.06–0.08 at W = 5 and 10.

**f. Chained waits** (0 → 100 → 200 μs), both states saved (18 × 1 GB), so later probes need no new wait. The chained
200 μs state is checked against an in-run 0 → 200 μs evolution in H2.

## Resources (BENCHMARKS.md, packed-node numbers)

| Block | Configs | Tasks × pairs per config | Per pair | `--time` | `--mem` | Partition | Core-h |
|---|---|---|---|---|---|---|---|
| W wait (one dt = 100 μs step, `P1_only`, `-mfn_max_it 10000`) | 18 (3 ω_c × 3 W × 2 segments, chained) | 100 × 5 | 5–12 min (one 200 μs full-H step: 10–25 min) | 4 h | 2048 MB | `serial_requeue,sapphire,shared` | ~1 500 |
| S spectrum from state (D1/D2 pattern) | 18 (3 ω_c × 3 W × 2 t_w) | 500 × 1 | median 119 min, p90 195, max 298 (≈ 2.2 core-h) | 8 h | 3072 MB | `sapphire,shared` | ~19 800 |
| P probe ±X, full scan | 372 | 100 × 5 | median 17 min, max 42 (≈ 0.30 core-h) | 6 h | 2048 MB | `serial_requeue,sapphire,shared` | ~55 800 |
| **Total** | **408** | **~46 200 tasks** | | | | | **~77 000** (range 60 000–110 000) |

- **Wall time:** the waits take 2 × 3–6 h (chained). Then S and P run together, driven by the multi-config
  controller (K configs at a time, the 10 100-job queue limit). For scale, the sweep ran 72 000 probe pairs in 34 h
  with D1/D2 (12 000 spectra) alongside. Here there are 186 000 probe pairs and 9 000 spectra: **about 4–6 days**.
  The run is 2.7× the sweep's probe block, which itself took 21 500 core-h.
- **Disk on the cluster:** 18 GB of waited states, plus up to 9 GB of cycle-1 states if the purge took them;
  ~1 GB of results.
- **Purge and download:** netscratch purges files after 90 days. Download the states after each wait and the
  results after each block (rsync, new local names, never over existing data).
- Cheaper variants: common 9-point grid −7 200; on resonance only (18 points) −50 400 (total ~26 600).

## Steps (go-ahead for H1–H8 given 2026-12-22)

- [x] **H1 Configs.** Generator `scripts/make_hole_relax_configs.py` → `sim_configs/hole_relax/`: 18 wait,
  18 spectrum and 372 probe configs (408), plus lists wait100/wait200/spec/probes_t100/probes_t200.txt.
  Waits: 4 pairs/task, est 1800 s per 100 μs step, 240 min. 4.0 MHz probes use the December Ω_d values exactly. Names: `hr_wait{100,200}_L17_W{W}_Oc{Ω_c}`,
  `hr_spec_t{100,200}_L17_W{W}_Oc{Ω_c}`, `hr_detect_t{100,200}_W{W}_Oc{Ω_c}_Od{Ω_d}_reset{p,m}X`.
- [x] **H2 Local test (L = 9, Docker; tier A, done before approval).** Chain run at L = 9, W = 10, Ω_c = 2.828,
  r309–310 × i14–15, 15 configs in `sim_configs/hole_relax/local_hr_*` (`local_*` prefix, not for the cluster),
  0 failures. Checks in `scripts/ar_E088_local_check.py`, all pass:
  - Wait (`P1_only`): P1–P1 + onsite energy conserved to 1e-13 (the two terms trade up to 0.26 MHz with each
    other); ⟨σˣ₀⟩ constant to 6e-9 (Krylov error); wait starts exactly at the end of cycle 1.
  - Saved 100 → 200 μs chain = one in-run evolution: the C(τ) from the saved states equals the in-run
    snapshots at 100 and 200 μs exactly (difference 0).
  - t_w = 0 spectrum config (`P1_only`) = D1 pattern (`full_H`) exactly.
  - Probe reset: same outcome for every trajectory at t_w = 0, 100, 200; reset probability equal to within 3e-9.
    E_NV(0) = ±Ω/√2 = ±2.000 in every probe run.
  - Reset before or after the wait gives the same probe curve to 2e-8 (reset commutes with the bath-only wait).
  - The wait changes C(τ) by up to 0.076, so the measurement sees the relaxation.
- [x] **H3 Dry runs** of every config (task counts, use of the time limit, partitions). All 408 pass: waits 125 tasks at 50 % of 240 min, spectra 500 tasks at 56 % of 480, probes 100 tasks at 76 % of 360; `-mfn_max_it 10000` reaches the CPU path.
- [x] **H4 Push, pull on the cluster** (2edaa99, then 5e6d84d with per-t_w spectrum lists). All 9 cycle-1 state dirs
  complete on the cluster (500 vec + metadata + weight each, none empty); no old `hr_*` dirs; queue empty.
- [x] **H5 Submit the waits** (9 × 0 → 100, then 9 × 100 → 200 when each finishes); monitor; download the states.
  Submitted 2026-12-22 as dependent multi-sweep controllers (`shared`): w100 4418097 (K 9); after it w200 4418101
  (K 9), spec_t100 4418104 (K 5), probes_t100 4418106 (K 20); after w200 spec_t200 4418109 (K 5), probes_t200
  4418112 (K 20). `afterok`: a controller that ends with failures blocks its dependants.
  **0 → 100 μs done 2026-12-22 17:46** (2 h 53 min): 9 × 500 pairs, pair median 6.9 min (p90 11.8, max 18.6); 2 tasks
  failed at Python import with `OSError: [Errno 5]` (node I/O), rerun by the controller. States and results
  downloaded (`final_state/` and `results/hr_wait100_*`); bath energy conserved to 2e-12, NV energy to 3.5e-9, start =
  end of cycle 1 exactly. Dependants started.
  **100 → 200 μs done 2026-12-22 20:29** (2 h 43 min): 9 × 500, 0 failed; download started 12-23.
- [x] **H6 Submit spectra and probes** on each waited state as soon as it exists (controller); monitor; rerun
  failed tasks.
  Status 2026-12-23 13:37: spectra t100 7/9, t200 5/9 configs done (pair median 107 min, p90 189, max 315 of 480);
  probes t100 100/186, t200 73/186 (~2 000 tasks running). 36 tasks failed at start with node I/O errors reading
  the container (`cannot read file data: Input/output error`); all rerun by the controllers. ETA ~1 day.
  2026-12-23 22:40: **spectra done** (18 × 500, 0 failed; downloaded to `results/hr_spec_t*`, all C finite, 2001 lags).
  Probes t100 161/186, t200 128/186 (probe pair median 18 min, max 52).
  **H6 done 2026-12-24 08:26**: probes t100 186/186 (controller end 03:42), t200 186/186 (08:26), 0 failed, 0 handed
  off; every probe dir 500/500 on the cluster.
- [x] **H7 Download** the results (rsync, new local names); process. Done 2026-12-24/25: 18 waited states, 18 spectrum
  and 372 probe dirs, all 500/500 locally (one rsync cut by a dropped ssh master, resumed). Processing in notebook 04
  (cache `hr_probes.npz`, `hr_autocorr.npz`, `hr_raw.npz`).
- [x] **H8 Analysis** (tier A): S(t_w)/S₀ and the hole statistic against t_w; T₋/T₊ and κ₊/κ₋ against ω_d and t_w,
  paired with t_w = 0; notebooks; report to you and the dispatcher. The Theorist's E089 is opened only after my
  results table is committed.
  Done: notebook `04_hole_relaxation.ipynb` (457ff86), results table `autoresearch/reports/E088_dynamite.md` (211e1da),
  comparison with E089 (c0e1c13). Narrow tail-ratio resonance keeps 40–48 % (W = 0), 48–51 % (W = 5), 59–61 % (W = 10)
  after 100 μs, little more change by 200 μs; broad background unchanged; spectral marks at ±ω_c and the broad tilt
  shrink at W = 5, 10.


# Plan: hole relaxation on a fine grid of waits at L = 17 (R1–R8, AR E109) — drafted 2026-12-26, approved 2026-12-26

Status: **approved by you on 2026-12-26** (with your four choices: wait ratio 2; waits in parallel from the cycle-1
states; waited states kept on the cluster; probe length 200 μs). **Go-ahead given for R1 only**; each later step
waits for your approval. Asked by you via the dispatcher (E109), 2026-12-26; revised after your answers (3 probe
points; no baseline: fitted ratio at each measured point).

## What you asked

Your words: "i want to have more points in the wait time. do it on log scale for a total of 11 points, including the
currently available 0, 100, and 200 us. use 200 us as the largest point. run the simulation at the current set of
omega_d, and for all omega_c. also, don't run autocorr this time for time saving". Then (14:43): "only omega_c and
omega_c \pm something is good, we should do this. however, your suggestion of 0.25 MHz is too large, it needs to be
aroudn the center of the hole. maybe 0.05 MHz? you can decide and tell me. it should over lap with existing data."

Confirmed first (your question "is that for one single cooling frequency?"): **no, the first run (H1–H8) used three
cooling frequencies, 3.0, 4.0, 5.0 MHz**; W = 0, 5, 10; r309–318 × i14–63; waits 100 and 200 μs; probe grids of 9, 13,
9 points; spectra at both waits.

## The specification this plan runs (assumptions marked; correct any)

- **Protocol as H1–H8:** cycle-1 states (not rerun) → wait t_w with `P1_only` (NV decoupled, no reset,
  `NV_state: "same"`) → ±X probe: NV reset at the start (legacy seed = init seed, paired with the zero-wait probes),
  `full_H` at ω_d, 200 μs at dt = 2 μs, full curves stored. **No spectra / autocorrelation.**
- **Cooling frequencies** ω_c = 3.0, 4.0, 5.0 MHz; **W = 0, 5, 10**; **r309–318 × i14–63 (all 50 states)** —
  *assumed the same as the first run.*
- **Probe points: ω_c and ω_c ± δ with δ = 0.0375 MHz** (dispatcher's choice, reported to you; you may change it):
  0.05 MHz is on no existing grid; ±0.0375 is the nearest offset paired at every ω_c, every W and all three existing
  waits (on disk: ±0.0125, ±0.0375, ±0.25, ±0.5 MHz everywhere; ±0.0625, ±0.125 at 4.0 only). At zero wait 0.24–0.29
  of the peak height is left at ±0.0375 in the weakly coupled realizations, 0.36–0.52 in 311 and 314: the points sit
  on the wing of the hole. Ω_d exactly as the existing configs, so the new waits pair with the files on disk:

  | ω_c (MHz) | Ω_c | Ω_d for ω_c − 0.0375, ω_c, ω_c + 0.0375 |
  |---|---|---|
  | 3.0 | 2.121 | 2.094803839265147, 2.1213203435596424, 2.147836847854138 |
  | 4.0 | 2.828 | 2.80184389376925, 2.8284271247461903, 2.854943078622481 |
  | 5.0 | 3.536 | 3.5090174016382423, 3.5355339059327373, 3.562050410227233 |

- **Waits: 11 on a log scale, 0 and 200 μs the ends, 100 μs included** (point 1 below).

## Settled choices (yours, 2026-12-26)

**1. Wait grid: ratio 2** (your choice "keep ratio at 2"): 0, **0.390625, 0.78125, 1.5625, 3.125, 6.25, 12.5, 25,
50**, 100, 200 μs (8 new). It brackets what the exact code found at L = 13: the spectral mark gone below 1 μs, the
probe's fall with a half-time of 3–6 μs, 90 % done by 20–30 μs. (Not chosen: ratio √2, a grid denser in 1–30 μs.)

**2. Waits in parallel, each directly from the cycle-1 states** (your choice): one `P1_only` step of length t_w per
wait, all 8 at once. Evolution per pair Σ t_w = 98.4 μs; waits done in ~2–3 h wall, and a failed wait blocks only its
own probes. (Not chosen: chained 0 → 0.39 → … → 50 μs.) Direct and chained give the same states to Krylov tolerance
(H2: chained = in-run evolution exactly).
- The existing `hr_wait100_*`, `hr_wait200_*` states and every `hr_detect_t100_*`, `hr_detect_t200_*` result are
  reused untouched: all new runs get new job names (`hr_wait{tw}_…`, `hr_detect_t{tw}_…` with tw = 0.391, 0.781,
  1.562, 3.125, 6.25, 12.5, 25, 50; total_time in the yaml exact).
- **Disk: waited states kept on the cluster** (your choice): each set is 500 states = 1 GB → **72 GB on netscratch**
  (8 waits × 3 ω_c × 3 W), not downloaded (local disk has 93 GB free). Netscratch purges after 90 days; any set can
  be regenerated for ~100 core-h.

**3. Probe points: ω_c and ω_c ± 0.0375 MHz, nothing else** (settled by you). The analysis uses only what is
measured at each wait and each probe frequency: no baseline, no level taken or interpolated from other waits or runs.

**4. Probe length 200 μs** (your choice), as all existing probes. Its last point sits on the t = T echo
(E101/E103/E107); the fit can also be run on the same stored curve ending at 198 or 150 μs, at no cost, to show
whether the last point moves the fitted ratio.

## Cost (measured)

- **Per probe pair 0.30 core-h** — measured: sweep blocks B + C, 21 500 core-h for 72 000 probe pairs
  (BENCHMARKS.md 2026-12-17); the first hole-relaxation probes ran at a pair median of 18 min (max 52) on the same
  partitions (plan H6). The dispatcher's 0.30 is therefore the measured figure.
- **Throughput** — measured: the first hole-relaxation run finished **186 000 probe pairs in 38.7 h** (12-22 17:46 →
  12-24 08:26, two controllers at K = 20, spectra alongside) = 4 800 pairs/h. The sweep, with D1/D2 alongside, managed
  2 100 pairs/h; that rate is the slow case.
- **Waits** — measured: a 100 μs `P1_only` step took a pair median of 6.9 min (max 18.6). Direct waits: ~11 min per
  pair for all 8 waits including load/save → **~800 core-h**.

| Specification | Probe configs | Pairs | Core-h (probes) | + waits | Wall (at 4 800 / 2 100 pairs/h) |
|---|---|---|---|---|---|
| ω_c, ω_c ± 0.0375; 2 signs; 3 ω_c; 3 W; 8 new waits | 432 | 216 000 | ~65 000 (±25 %) | ~800 | ~45 h (2 days) / ~4.3 days |

Configs = 3 points × 3 ω_c × 2 signs × 3 W × 8 waits; pairs = configs × 500. For scale, the first hole-relaxation
run used ~77 000 core-h, the sweep's probe block 21 500.

## Resources per config (worst-case timing rule, BENCHMARKS.md)

| Block | Configs | Tasks × pairs | Worst measured per pair | `--time` | `--mem` | Partition |
|---|---|---|---|---|---|---|
| Wait (one `P1_only` step of t_w ≤ 50 μs, `-mfn_max_it 10000`) | 72 | 125 × 4 | ≤ 10 min (half the 100 μs max of 18.6) | 120 min (4 × 10 = 40 min, 3×) | 2048 MB | `serial_requeue,sapphire,shared` |
| Probe ±X, 200 μs, dt = 2, 25-step checkpoints | 432 | 100 × 5 | 52 min | 360 min (5 × 52 = 260, 72 %) | 2048 MB (max RSS 1.29 GB) | `serial_requeue,sapphire,shared` |

43 200 probe tasks plus 9 000 wait tasks, driven by the multi-sweep controller (`chunk_sweep.sh`, K configs at a
time) inside the 10 100-job queue limit; probes of a wait start as soon as its state set is complete.

## Steps (plan approved 2026-12-26; go-ahead given for R1)

- [x] **R1 Configs.** New generator `scripts/make_hole_relax_fine_configs.py` (imports the H1 helpers and
  `STATE_DIRS` from `make_hole_relax_configs.py`, which is left unchanged, so the H1 configs cannot move) →
  `sim_configs/hole_relax_fine/`: 72 wait configs (`hr_wait{tw}_L17_W{W}_Oc{Ω_c}`, cycle-1 state loaded directly,
  `P1_only`, `NV_state: "same"`, one step of t_w, `save_final_state: true`, 4 pairs/task, 120 min, est 60–900 s/step,
  2048 MB) and 432 probe configs (`hr_detect_t{tw}_W{W}_Oc{Ω_c}_Od{Ω_d}_reset{p,m}X`, 5 pairs/task, 360 min, 2048 MB),
  lists `wait.txt`, `probes_t{tw}.txt` (54 each), `probes.txt`. Generator checks, all pass: no job-name collision,
  no new name equal to an existing config / `results` / `final_state` / `log` name, every Ω_d equal to the existing
  t_w = 100 value of its cell to the last digit, every source state dir present. A new probe config differs from its
  t_w = 100 twin only in names and the loaded state.
- [x] **R2 Local test** (L = 9, Docker; tier A): the shortest and longest new waits (0.390625 and 50 μs) on the local
  L = 9 cycle-1 states, one probe each at ω_c; checks as H2 (bath energy conserved in the wait, ⟨σˣ₀⟩ constant, probe
  reset outcome equal to the t_w = 0 probe, E_NV(0) = ±2). Grep for `PAIR FAILED` / `Traceback` (the `--local` exit
  code is not propagated).
  **Done 2026-12-26 15:37.** Six local configs `sim_configs/hole_relax_fine/local_hrf_*_L9_W10*.yaml` (waits 0.391 and
  50 μs, probes ±X at Ω = 2.828), 2 seeds × 2 inits, 0 `PAIR FAILED` / `Traceback`. `scripts/ar_E109_local_check.py`
  (host) ALL PASS: P1-P1 + onsite and NV energy constant in the wait to 3.0e-9; wait starts exactly at the end of cycle 1
  (difference 0) and lasts exactly t_w; probe reset outcome equal across t_w = 0, 0.391, 50, 100, 200 (0 mismatches,
  P(+X) spread 3.0e-9); E_NV(0) = ±Ω/√2 to 3.8e-15. `scripts/ar_E109_local_reset_check.py` (Docker) checks the probe
  start: rebuilt couplings reproduce the wait's last bath energy to 1.3e-15, and the waited state projected on the
  recorded reset outcome reproduces the probe's t = 0 bath energy to 3.2e-15. (A first check that compared the probe
  start with the wait end directly was wrong: the X reset projects an NV entangled with the bath, so the bath energy
  jumps, here by up to 0.5.) For information: max |E_NV(t; t_w) − E_NV(t; 0)| is 0.13–0.16 for every t_w, already at
  0.391 μs (4-pair mean curves differ by 0.03–0.05).
- [x] **R3 Dry runs** of all 504 configs: task counts, use of the time limit, partitions, `-mfn_max_it` on the CPU path.
  Then remove the empty local `results/`/`log/` dirs the dry runs create.
  **Done 2026-12-26 15:44.** All 504 pass (exit 0, no error or warning). Waits: 72 × 125 tasks of 4 pairs, 120 min,
  2048 MB, one evolve step of t_w, estimate 4 % (t_w ≤ 3.125) to 50 % (t_w = 50) of the limit. Probes: 432 × 100 tasks
  of 5 pairs, 360 min, 2048 MB, 100 steps of 2 μs, 76 % of the limit. Partitions `serial_requeue,sapphire,shared`
  everywhere. `hpc.slepc_args` `-mfn_max_it 10000` is in every config and reaches the CPU path
  (`run_single_job.py:771`, `dnm_config.initialize(slepc_args=...)`). 1008 empty dirs made by the dry runs (504 each
  in `results/` and `log/`, 0 files) removed with `rmdir`; counts back to 804 / 773. Total 52 200 array tasks
  (9 000 wait + 43 200 probe): probes go in waves per wait (R6), not all at once.
- [x] **R4 Push, pull on the cluster.** Check the 9 cycle-1 state dirs are still complete (500 vec + metadata each;
  purge), no `hr_*` dir with a new name exists, queue state (`squeue -u cheliu`).
  **Done 2026-12-26 15:47.** Pushed 88 commits; cluster at 373928a (= local). All 9 state dirs complete: 500 `.vec` +
  500 `.metadata` + 500 `.weight.json`, 1001 MB each; oldest file 2026-12-08 (purge date about 2027-03-08). 0 of the
  504 new names exist in `results/`, `log/` or `final_state/`. Queue empty.
  Added by the human: check the `yao` partition. 12 sapphirerapids nodes × 112 cores, 1 TB each; 4 drained/down, 8 up
  (896 cores). AllowGroups yao_lab, MaxTime 60 d, PriorityTier 4, PreemptMode OFF (jobs there are not preempted).
  At 15:46 about 620 of the 896 cores were busy, almost all with other users' `serial_requeue` jobs, which a `yao` job
  preempts; 1 lab job pending (2 cores). The configs do not list `yao` yet (`serial_requeue,sapphire,shared`):
  adding it is a config change (R1 generator), for the human to decide.
- [x] **R5 Submit the 72 waits** (direct from cycle-1, in parallel); monitor; check bath energy conservation in the
  wait results.
  Before submitting, the human asked to add `yao`: generator default now `yao,serial_requeue,sapphire,shared` (as
  `sim_configs/probe_scan/`), 504 configs regenerated (one line each), 1f3a70f pushed and pulled. Limits: per-user
  MaxSubmit 10 100 tasks, MaxArraySize 10 000, so the 9 000 wait tasks go at once and the probes must go in waves.
  **Submitted 2026-12-26 15:52–15:53**: 72 arrays, job ids 5505496–5505679, 0 submit failures. 15:57: 1 922 of
  36 000 pairs done (t_w = 0.391 first), 0 failed logs; ~105 tasks running, all on `yao`.
  16:26: t_w = 0.391, 0.781, 1.562 complete (3.125 at 4 496/4 500, 6.25 started), ~350 tasks running, all on `yao`.
  Those three downloaded (results only, 13 500 h5, new local names) and checked with `scripts/ar_E109_wait_check.py`:
  all PASS (500 × 9 files each, length exact, bath and NV energy drift ≤ 4.2e-11, every term at t = 0 equal to the
  t_w = 100 wait's start and the cycle-1 end to 0).
  **Done 2026-12-26 18:05.** All 72 waits complete by 17:58 (36 000 pairs; 1 task failed at MPI init on a bad node,
  rerun 5519912 COMPLETED). All 36 000 result h5 downloaded (new local names) and `scripts/ar_E109_wait_check.py`
  ALL PASS for every wait: 4 500/4 500 files, length exact, bath and NV energy drift 4.5e-12 (0.391 μs) growing
  linearly to 1.7e-9 (50 μs), every term at t = 0 equal to the t_w = 100 start (all 4 500) and the cycle-1 end (4 000
  with a local cycle-1 h5) to 0. Waited states on the cluster: 72 dirs × (500 `.vec` + 500 `.metadata`), 1 GB each,
  not downloaded (as planned). Per-pair time: median 0.20 min (0.391 μs) to 5.67 min (50 μs), max 12.3 min; row added
  to BENCHMARKS.md.
- [ ] **R6 Submit the 432 probes** per wait as each wait's 9 sets complete (dependent controllers, as H5/H6); monitor;
  rerun failed tasks (node I/O faults expected at ~0.1 %).
  **Approved by the human 2026-12-26 16:30; submitted 16:34**: 8 multi-sweep controllers
  (`scripts/multi_chunk_sweep_controller.sbatch`, one per wait list `probes_t{lab}.txt`, K = 12 configs = 1 200 tasks
  in flight each; 8 × 1 200 = 9 600 < the 10 100 cap). Ids: t0.391 5520024, t0.781 5520025, t1.562 5520026 (no
  dependency: waits complete); t3.125 5520028 (`afterok` on the rerun 5519912, below); t6.25 5520029, t12.5 5520030,
  t25 5520032, t50 5520033 (`afterok` on their 9 wait arrays). Moved from `shared` to `yao,shared` while pending
  (`scontrol update Partition=`); they wait behind our own queued wait tasks (`scontrol top` refused: different
  partition lists).
  One wait task failed: hr_wait3.125_L17_W10_Oc3.536 task 16 (5505587_16), `MPI_Init_thread` failed after 3 s on node
  holy8a28612 (node fault). Rerun as `sbatch --array=16 --exclude=holy8a28612` on the generated job file → 5519912.
  Progress: 2026-12-26 18:07 1 144 of 216 000 probe pairs; 12-27 03:10 34 482 (8 491 tasks running: `yao` +
  `serial_requeue` + `sapphire`); 12-27 11:01 114 058, ~2 000 running, 154 of 432 configs complete (40 after one
  rerun round), 0 controllers failed. 27 probe tasks failed, all within 5-13 s on old holy7c `serial_requeue` nodes
  with `Input/output error` reading the image (node I/O fault); the controllers rerun them.
- [ ] **R7 Download results only** (rsync, ~3.4 GB: 432 dirs × ~7.8 MB, new local names, never over existing data).
  Waited states stay on the cluster (choice 2).
- [ ] **R8 Analysis** (tier A, notebook 04, all 50 states). For every wait (all 11: 0, the 8 new, 100, 200 μs), every
  ω_c, every W and each of the three probe frequencies: fit the +X and −X probe curves directly with the fit of
  notebooks 01 and 03 (`mda.fit_T`, `mda.fit_ratio`; the existing 0, 100, 200 μs points refitted the same way) and
  report the fitted cooling ratio T₋/T₊ with its error, per realization and averaged over realizations (jackknife).
  Raw curves first, with the fit lines drawn over them, so the fits can be judged by eye; fit-quality flags as in
  notebook 03. Then the fitted ratio against t_w, one line per probe frequency, per W and ω_c. No derived quantity
  that mixes in a number not measured at that wait and probe frequency (no baseline, no "narrow excess", no "share
  kept").
