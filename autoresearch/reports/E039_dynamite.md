# E039 (Numerics, dynamite): the + counts against Born, the N6 figure, and the cost of a small-L chain

2026-12-17. Tier A, one process. Files:

- Script `scripts/ar_E039_plus_count_check.py`
- Numbers `E039_numbers.json`
- Figure `autoresearch/figures/N6_reused_draw_histories.png`
- Timing and proposed configs in `sim_configs/local_e039/`

## 1. + counts against the sum of prob_X

n+ is the number of + outcomes among 500 trajectories. The expected count is Σ prob_X, with binomial error
√Σp(1 − p).

| Block | Reset | r312: n+ / expected (z) | r313: n+ / expected (z) |
|---|---|---|---|
| 1 (inits 14–513) | 2 (offset 0) | 63 / 75.0 ± 8.0 (−1.51) | 211 / 236.9 ± 11.2 (−2.32) |
| 1 | 3 fresh (30 000) | 47 / 61.6 ± 7.3 (−1.99) | 228 / 232.1 ± 11.0 (−0.37) |
| 1 | 3 reused (0) | 63 / 61.6 ± 7.3 (+0.19) | 211 / 232.1 ± 11.0 (−1.91) |
| 2 (inits 514–1013) | 2 (offset 0) | 75 / 75.0 ± 8.0 (−0.01) | 250 / 236.9 ± 11.2 (+1.17) |
| 2 | 3 fresh (30 000) | 57 / 62.0 ± 7.4 (−0.68) | 239 / 237.4 ± 11.1 (+0.14) |

**Pooled z.**

- All 10 entries, naive: n+ = 1444 against 1510.7 ± 30.1, so **z = −2.22**.
- Resets 2 and 3 fresh only: 1170 against 1217.0 ± 27.0, so **z = −1.74**.

Both treat the entries as independent, and they are not. The uniform u depends only on the init seed and the
offset, so the two seeds of one block and offset use the **same 500 numbers**, and the reused reset 3 uses the
u of reset 2 again. This leaves 4 independent sets of u.

**The sets of u themselves.** This check needs no prob_X at all.

| Block, offset | KS p (uniform) | u < 0.15 (expected 75 ± 8) | u < 0.47 (expected 235 ± 11) | mean u |
|---|---|---|---|---|
| 1, 0 | **0.016** | 63 | 209 | 0.533 |
| 1, 30 000 | 0.27 | 66 | 235 | 0.504 |
| 2, 0 | 0.09 | 75 | 246 | 0.482 |
| 2, 30 000 | 0.51 | 65 | 235 | 0.507 |

The deficit at reset 2 in block 1 is entirely a property of that set of u. It has 63 values below 0.15 whatever
prob_X is, and n+ for r312 equals that count. Block 2 at the same offset gives 75 against 75.0. The smallest KS p
of the 4 independent sets is 0.016, which is 0.064 after a factor of 4 for looking at four sets. That is a
chance fluctuation of `default_rng(14…513).random()`, not of the rebuild.

**Per-trajectory check of the labels.** If any trajectory carried the wrong outcome label, it would sit in the
wrong s(T) group.

- **Reset 2,** with s(T) of cycle 2: **0 misfits** in all 4 seed-block combinations. The groups do not overlap:
  - r312: gap 27.3 and 25.5 kHz (blocks 1 and 2), group sd 3.5 to 5.1;
  - r313: gap 469 and 468 kHz, group sd 12 to 15.
- **Reset 3 fresh,** with s(T) of cycle 3, which carries both outcomes (E029), so checked in the joint groups
  (σ₂, σ₃):
  - 3, 7, 4 and 6 misfits per 500.
  - All of them lie between the two middle groups (+, −) and (−, +). These are 18 kHz apart at sd 4 to 5 (r312)
    and 48 kHz apart at sd 13 (r313).
  - Gaussian tails predict about 7 for r313 and 1 to 4 for r312, so the misfits are overlap, not wrong labels.
  - The single-outcome check gives 53, 82, 60 and 10 misfits only because it ignores σ₂.

**The rebuild matches the code (92dbfbf).**

| Step | Code |
|---|---|
| prob_X = ⟨(σx(0) + 1)/2⟩ on the loaded state | `dynamite_simulation.py:498, 501` |
| Draw: `np.random.default_rng(seed=reset_seed)`, `is_X = rng.random() < prob_X` | `:509–510` |
| reset_seed = init_state_seed + reset_seed_offset (per pair) | `:1932` (batched path: `:2649`, init_state_seed = base + index, `:2631`) |
| NV energy operator (Ω/√2) σx(0) | `:703` |

- So prob_X = (1 + E_NV/(Ω/√2))/2, exactly as rebuilt.
- The loaded state is the saved state at T on which E_NV(T) is measured (E028).

**Verdict: the rebuild is exact.**

- **E029:** the outcome labels and the split hold as reported.
- **E030:** the Born weights used prob_X, not sampled fractions, so they are unaffected.
- The sampled fraction in block 1 is low by 1.5 to 2.3 errors because of its u-set. That only matters where a
  sampled mean is used unweighted, as in the cycle means of E029. There the + group is under-represented by 63
  against 75 (r312) and 211 against 237 (r313).

## 2. N6 figure

`autoresearch/figures/N6_reused_draw_histories.png`, rendered and checked.

- **Top:** fractions of the four histories (σ₂, σ₃), reused draw against fresh draw against Born, for r312 and
  r313 (block 1). Reused gives (+, −) and (−, +) at 0, against Born 0.10 to 0.24.
- **Bottom:** prob_X at reset 3 per trajectory against its draw u, coloured by the reset 2 outcome.
  - The dotted line is the mean prob_X at reset 2.
  - The red points (u below prob_X₂) all sit above the diagonal prob_X₃ = u, so the outcome is + again.
  - The blue points all sit below it, so the outcome is − again.
  - The gap between the two bands (0.033 for r312, 0.14 for r313) is what the reused u cannot cross.

## 3. Cost of a small-L chain with fresh draws

**Config only, no code change.** The local code already reads:

- `simulation.reset_seed_offset` (`run_single_job.py:832`);
- per-pair output `r{seed}_i{init}.h5`;
- `input.use_saved_state` / `state_input_dir`, and `output.save_final_state`.

One extra key is needed at small L: `hpc.est_s_per_step`. The default of 11 s (L = 17) trips the chunk guard of
`submit_jobs.py`.

**Measured locally:** Docker `gdmeyer/dynamite`, one process, 4 pairs, 100 steps at dt = 2 μs, W = 10,
ω_c = 4.0 MHz.

| L | s per pair and cycle | 2 seeds × 500 × 5 cycles (5 000 pair-cycles) | trajectories per seed in 30 min |
|---|---|---|---|
| 9 | 1.2 | 1.7 h | about 150 |
| 11 | 5.4 | 7.5 h | about 33 |
| 13 | 36 | 50 h | about 5 |

**It does not fit tier A (30 min) at any L with 500 trajectories.**

- L = 9 needs 1.7 h, and L = 11 needs 7.5 h, in one process.
- With the 8 cores here, L = 11 would take about 1 h, but tier A says one process.
- So this is a local run that needs the human's go, or a cluster run (tier B).

The proposed configs are in `sim_configs/local_e039/chain_L11_cycle{1..5}.yaml`.

- **Size:** L = 11; seeds 312 and 313 at N_p1 = 10; 500 Haar inits (14–513); T = 200 μs, dt = 2 μs.
- **Chaining:** each cycle loads the final states of the one before.
- **Fresh draws:** reset_seed_offset is 10 000, 20 000, 30 000 and 40 000 for cycles 2 to 5.
- **Run shape:** one local task of 1 000 pairs per cycle.
- **Checked:** the `--dry-run` of cycle 3 parses (offset 20 000, 1 000 pairs).

**Caveats before anyone predicts for it.**

- **Different clusters.** At N_p1 = 10, point seeds 312 and 313 give different spatial clusters from the L = 17
  ones of the same seed. prob_X, the split and the echo will all differ, and nothing carries over seed by seed.
- **Thin histories.** At cycle 5 there are 16 histories. With P₊ around 0.15, the rare ones get fewer than one
  trajectory in 500.
- **Born mean only.** If only the Born-weighted mean is wanted, the density-matrix code gives it exactly, with no
  sampling (K6 was L = 7).

Timing runs left in `results/` and `final_state/`: `local_e039_time_cycle1_L{9,11,13}`, 4 pairs each. They are
new names and overwrite nothing.

## Verdict

1. **Pooled z of the + count:** −2.22 naive, −1.74 for resets 2 and 3 fresh. Neither is independent. The deficit
   is one unlucky set of 500 uniforms (block 1, offset 0, KS p = 0.016). **The rebuild is exact:** 0 label
   misfits at reset 2, and the code lines are cited above.
2. **N6 figure:** done.
3. **Small-L chain:** config-only. It costs 1.7 h at L = 9 and 7.5 h at L = 11 in one process, so it does not fit
   in 30 min. Configs for L = 11 are written and not run.
