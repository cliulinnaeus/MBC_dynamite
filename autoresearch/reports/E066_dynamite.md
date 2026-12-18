# E066 (dynamite): second cooling cycle against the first, L = 17

Task: r2 = dE(2)/dE(1) for the bath energy (P1 onsite + P1–P1 ZZ + P1–P1 flip-flop), per seed and W, from chains valid up to cycle 2. Analysis of data on disk only.
Script `scripts/ar_E066_cycle2_ratio.py`, full table `E066_table.md`, numbers `E066_numbers.json`, figure `autoresearch/figures/E066_r2_L17.png`. Run time 30 s (one process).

## Batches used, and why they are valid for cycle 2

Every batch below has cycle 2 = load the cycle-1 final state per trajectory, X-measure the NV and reset it to −X (the cycle-1 NV state), drive at the same Ω as cycle 1 for 200 μs. That is a second cooling cycle at the same drive, and it is the first reset of the chain, so the reused-draw bias of N6 (cycles ≥ 3) does not enter.

| set | cycle 1 | cycle 2 | ω_c (MHz) | W | seeds | trajectories | onsite |
|---|---|---|---|---|---|---|---|
| sweep (primary) | `cool1_L17_W{W}_Oc{o}` (block A) | `detect_W{W}_Oc{o}_Od{o}_resetmX` (block B, Od = Oc) | 1, 2, 3, 3.5, 4.5, 5, 6, 8 | 0, 5, 10 | 309–318 | 50 per seed and run, paired | yes |
| July | `prod_cooling_L17_Omega2.828{,_W5,_W10}` | `prod_cooling_L17_Omega2.828_resetmX` (W0), `prod_reset_L17_Omega2.828_W{5,10}_resetmX` | 4.0 | 0, 5, 10 | 309–458 (150) | 50, init-averaged files | **no** (P1–P1 only) |
| traj_conv | `traj_conv_cycle1_W10_Omega2.828{,_initseed514}` | `traj_conv_cycle2_W10_Omega2.828{,_initseed514}` | 4.0 | 10 | 312, 313 | 1000 per seed, paired | yes |

Not used: `cool_cycle3`–`15` and anything that starts from them (N6 bias); the 4.0 MHz December probe runs `detect_cycle1_W{0,5}_Omega2.828_resetmX` (their cycle 1 `cycle1_state_*` has no local result files at W = 0, 5, and W = 10 has only the one-seed `_val` run). `cool_cycle2_W10_Omega2.828` equals `prod_reset_L17_Omega2.828_W10_resetmX` to 1e-13 (same run twice), so it adds nothing.

## Something to know first: the shared reset draw

The reset outcome of each trajectory is one uniform from `default_rng(init seed)`. The sweep and July use inits 14–63 for every H seed and every run, so all runs share the same 50 draws (mean u = 0.524). Born sampling keeps the mean bath energy across the reset exactly (bath operators commute with the NV projectors), but with these 50 draws the mean bath energy jumps up at the reset by 5 % (W0), 7 % (W5), 9 % (W10) of dE(1), the same sign in all 24 sweep runs and in July. In traj_conv (1000 independent draws) the jump is +0.009 ± 0.009 MHz, consistent with zero.

So I report three estimators of dE(2) (same expectation): a = E2(200) − E2(0) from the measured cycle-2 start; b = E2(200) − E1(200) from the end of cycle 1; cv = b − βJ, a control variate on the jump J (known mean 0), β fitted over trajectories. β = 0.92–1.06, so cv ≈ a: the cycle-2 end energy follows the measured start one for one, and the draw fluctuation sits in b. b is 0.05–0.09 lower than a. Primary: cv (sweep, traj_conv), a (July: no valid β, since the draws are shared across all 150 seeds).

## Results

Bath, per seed (sweep, cv, dE summed over the 8 ω_c runs, error from the paired spread over 50 inits). **Bold**: 309, 310, 312, 315, 317; *italic*: 311, 314. All 30 seed × W cells usable (dE(1) < 0 by ≫ 3 errors).

| seed | W = 0 r2 | W = 5 r2 | W = 10 r2 |
|---|---|---|---|
| **309** | 0.829 ± 0.014 | 0.797 ± 0.011 | 0.753 ± 0.008 |
| **310** | 0.818 ± 0.009 | 0.808 ± 0.008 | 0.739 ± 0.007 |
| *311* | 0.869 ± 0.001 | 0.882 ± 0.003 | 0.867 ± 0.006 |
| **312** | 0.771 ± 0.003 | 0.854 ± 0.005 | 0.756 ± 0.007 |
| 313 | 0.573 ± 0.003 | 0.596 ± 0.004 | 0.620 ± 0.005 |
| *314* | 0.737 ± 0.004 | 0.811 ± 0.001 | 0.828 ± 0.004 |
| **315** | 0.831 ± 0.002 | 0.845 ± 0.006 | 0.785 ± 0.006 |
| 316 | 0.641 ± 0.004 | 0.643 ± 0.003 | 0.645 ± 0.004 |
| **317** | 0.791 ± 0.001 | 0.870 ± 0.005 | 0.776 ± 0.007 |
| 318 | 0.759 ± 0.002 | 0.770 ± 0.003 | 0.749 ± 0.005 |

| W | sweep median (10 seeds) | sweep pooled ΣdE(2)/ΣdE(1) | sweep pooled, a / b | July 4.0 MHz P1–P1 pooled (a; 150 seeds) | traj_conv 4.0 MHz (312, 313) |
|---|---|---|---|---|---|
| 0 | 0.781 ± 0.031 | 0.782 ± 0.024 | 0.786 / 0.733 | 0.805 ± 0.006 (median 0.799) | – |
| 5 | 0.809 ± 0.029 | 0.817 ± 0.020 | 0.819 / 0.753 | 0.850 ± 0.006 (median 0.849) | – |
| 10 | 0.754 ± 0.019 | 0.780 ± 0.025 | 0.779 / 0.693 | 0.769 ± 0.009 (median 0.785) | 0.758 ± 0.000, 0.612 ± 0.002 |

Errors on median and pooled: bootstrap over seeds; they do not include the shared-draw fluctuation (the a ↔ b gap shows its size).

- **W dependence: none between W = 0 and 10.** Paired over the 10 seeds, r2(W10) − r2(W0) = −0.010 ± 0.016 (3 of 10 seeds up). W = 5 sits slightly higher: r2(W5) − r2(W0) = +0.026 ± 0.012, r2(W10) − r2(W5) = −0.036 ± 0.013. July (150 seeds, P1–P1, 4.0 MHz) shows the same order: 0.805, 0.850, 0.769.
- **Seed dependence is larger than W dependence.** r2 ranges 0.57–0.88 across seeds at fixed W, and the order is mostly kept across W. 313 and 316 are lowest at every W (0.57–0.65); 311 is highest (0.87–0.88). The five weak seeds go from 0.77–0.83 at W = 0 to 0.74–0.79 at W = 10. The paired W10 − W0 differences are small and of mixed sign.
- **By term (sweep, pooled, cv):** W0: ZZ 0.79, flip-flop 0.76. W5: onsite 0.82, ZZ 0.82, flip-flop 0.77. W10: onsite 0.79, ZZ 0.77, flip-flop 0.72. Flip-flop falls a little faster everywhere, within errors.
- **By ω_c (sweep, pooled, cv):** at W = 0, r2 falls with ω_c (0.90 at 1 MHz → 0.68 at 8 MHz). At W = 10 it is flat (0.80 → 0.76). W = 5 lies in between (0.89 → 0.75). Below about 4 MHz, r2 is higher at W = 0 than at W = 10; above about 5 MHz it is lower.
- **NV polarisation lost per cycle**: estimator a only, since the reset sets the NV by design. dE_NV(2)/dE_NV(1), pooled: sweep 0.903 ± 0.020 (W0), 0.918 ± 0.015 (W5), 0.915 ± 0.020 (W10); July 0.908, 0.927, 0.914. traj_conv: 0.824 (312), 0.991 (313). The NV signal falls about half as fast per cycle as the bath energy taken out (1 − r ≈ 0.09 against 0.22). The NV–P1 term grows in cycle 2 (ratio 1.10–1.18), which makes up the difference.

## What does not fit / caveats

1. The shared 50 reset draws shift every sweep and July cycle-2 start by 5–9 % of dE(1). This is not N6, which concerns cycles ≥ 3; it is a finite-sample effect of reusing one draw per init label across all seeds and runs. The cv and a estimators remove it to first order (β ≈ 1). Estimator b, the "end of cycle 1 → end of cycle 2" difference, would give 0.73 / 0.75 / 0.69 instead of 0.78 / 0.82 / 0.78. A 10-cycle chain launched from these states with the same init labels would carry this as well.
2. July files have no onsite term (no dataset, and the total energy excludes it), so at W = 5 and 10 July gives P1–P1 only. Onsite carries 43 % (W5) and 67 % (W10) of the sweep's dE(1). For the full bath at 4.0 MHz, only traj_conv has it (W = 10, two seeds).
3. The sweep r2 per seed is pooled over 8 cooling frequencies, and none of them is 4.0 MHz. At W = 0, r2 depends on ω_c (0.68–0.90); at 4.0 MHz the W = 0 value from July is 0.805 (P1–P1 = full bath at W = 0).
4. Only one ratio (cycle 2/1) is available. Whether dE(m) keeps falling geometrically past cycle 2 cannot be tested without bias on disk (cycles ≥ 3 carry N6). The traj_conv `cycle3_seedfix` (W = 10, seeds 312/313) is the only clean third cycle and was not asked for here.

## Comparison with the predictions on file (377a41c), written after the table above was committed (ae6173b)

**Dispatcher (E066p, queue row E066):** r2(W = 0) ≥ 0.85 and r2(W = 0) − r2(W = 10) ≥ 0.10, median over seeds; wrong if r2(W = 0) < 0.85 or the difference < 0.10.
- Sweep, pooled over 8 ω_c: median r2(W0) = 0.781, median r2(W10) = 0.754, difference 0.027 (paired per seed: −0.010 ± 0.016). **Wrong on both counts.**
- At 4.0 MHz (the chain's drive), July, 150 seeds: median 0.799 at W = 0 (P1–P1 is the full bath at W = 0), below 0.85. The full bath at W = 10 is not in the July files. The P1–P1 median at W = 10 is 0.785, a difference of 0.014. **Wrong.**
- By ω_c, the prediction holds only at the lowest drives: 1 MHz (median 0.925 against 0.783, difference 0.14) and 2 MHz (0.876 against 0.762, difference 0.12). The difference is 0.06 at 3 MHz and 0.02–0.03 at 3.5–6 MHz. At 8 MHz it reverses (0.651 against 0.752, −0.10).

**Theorist (E064, "the check that costs nothing"):** independent lines give 0.70–0.75, a refilling bath ≥ 0.95. Branches: (i) r2(W0) > 0.85 and r2(W10) < 0.8 → L = 17 separates already, run (a); (ii) both near 0.7 → L = 17 looks like L = 12, do not run (a) for the energy record; (iii) both above 0.85 → neither is an independent-line bath, ten cycles show a slow fall at both.
- Result: both W sit at 0.78 (pooled 0.782 ± 0.024 at W0, 0.780 ± 0.025 at W10; 4.0 MHz July W0 0.805 ± 0.006; traj_conv W10 0.758 and 0.612). That is above the independent-line band by 0.03–0.05 and far below refilling. The two W do not differ.
- **Branch (i) is not met** at the pooled level or at 4.0 MHz. It is met only at ω_c = 1 and 2 MHz (W0 0.90 / 0.87 pooled, W10 0.80 / 0.79), drives the planned chain does not use. **Branch (iii) is not met.** The data are closest to **branch (ii)**: no separation of W by the energy given up at cycle 2, with r2 a little above the 0.750 of the independent-line law.
- Not in the Theorist's lines: (1) the spread across seeds (0.57–0.88) is about ten times the W effect. 313 and 316 fall faster than independent lines (0.57–0.65) at every W. (2) At W = 0, r2 depends on ω_c (0.90 → 0.68 from 1 to 8 MHz); at W = 10 it does not (0.80 → 0.76).

The choice of the next tier B run belongs to the human; this report only places the numbers.
