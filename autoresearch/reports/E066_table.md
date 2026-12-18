# E066: second cooling cycle against the first, L = 17 (dynamite)

r2 = dE(2)/dE(1); dE(m) = bath energy change over cycle m (MHz), bath = P1 onsite + P1–P1 ZZ + P1–P1 flip-flop. Only the 1 → 2 boundary (first reset; N6: the reused draw biases cycles ≥ 3). **Bold**: seeds 309, 310, 312, 315, 317; *italic*: 311, 314. Script `scripts/ar_E066_cycle2_ratio.py`.

## 0. The reset draw and three estimators of dE(2)

The reset outcome of each trajectory is one uniform from `default_rng(init seed)`. The sweep and July batches use the same 50 init seeds (14–63) for every H seed and every run, so the 50 draws are shared: their fluctuation is common to all runs (mean u = 0.524 for inits 14–63; 0.507 for traj_conv's 1000). Born sampling conserves the mean bath energy across the reset exactly (bath operators commute with the NV projectors), so the reset jump J = E2(0) − E1(200) has mean 0 in expectation, but the 50-draw sample does not:

| set | mean J (bath) / mean dE(1) | β (cv) |
|---|---|---|
| sweep W0 | -0.052 | 0.92 |
| sweep W5 | -0.066 | 0.98 |
| sweep W10 | -0.087 | 1.01 |
| July W0 (P1–P1) | -0.046 | – |
| July W5 (P1–P1) | -0.050 | – |
| July W10 (P1–P1) | -0.085 | – |
| traj_conv W10 | mean J = +0.0090 ± 0.0086 MHz | 1.06 |

Estimators: **a** = E2(200) − E2(0) (from the measured cycle-2 start); **b** = E2(200) − E1(200) (from the end of cycle 1); **cv** = b − β J with β = cov(b, J)/var(J) over all trajectories of that W (control variate; J has known mean 0). All three have the same expectation. In the sweep and traj_conv β ≈ 1: the cycle-2 end energy follows the measured cycle-2 start one for one, so cv ≈ a and b carries the whole jump J. With the shared 50 draws, mean J is −5 to −9 % of dE(1) and b comes out 0.05–0.09 lower than a; with 1000 independent draws (traj_conv) mean J is consistent with 0. Primary: cv (sweep, traj_conv) and a (July, where no valid β exists).

## 1. Sweep, blocks A + B (paired per trajectory)

Cycle 1: `cool1_L17_W{W}_Oc{o}` (NV −X, drive ω_c, 200 μs, Haar bath); cycle 2: `detect_W{W}_Oc{o}_Od{o}_resetmX` (loads the cycle-1 final state per trajectory, NV X-measured and reset to −X, same drive ω_c, 200 μs) — a proper second cooling cycle, first reset only. ω_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; W = 0, 5, 10; seeds 309–318; 50 Haar inits (14–63); 24 000 trajectory pairs. Per seed, dE summed over the 8 ω_c runs (per-seed r2 is the ω_c-pooled ratio); error from the paired spread over the 50 inits (cv).

| seed | W=0: dE(1) | dE(2) | r2 | W=5: dE(1) | dE(2) | r2 | W=10: dE(1) | dE(2) | r2 |
|---|---|---|---|---|---|---|---|---|---|
| **309** | -6.389 | -5.300 | 0.829 ± 0.014 | -4.045 | -3.226 | 0.797 ± 0.011 | -2.440 | -1.836 | 0.753 ± 0.008 |
| **310** | -4.710 | -3.852 | 0.818 ± 0.009 | -4.789 | -3.869 | 0.808 ± 0.008 | -3.159 | -2.334 | 0.739 ± 0.007 |
| *311* | -12.862 | -11.178 | 0.869 ± 0.001 | -12.602 | -11.110 | 0.882 ± 0.003 | -10.937 | -9.479 | 0.867 ± 0.006 |
| **312** | -6.736 | -5.195 | 0.771 ± 0.003 | -6.571 | -5.613 | 0.854 ± 0.005 | -3.319 | -2.511 | 0.756 ± 0.007 |
| 313 | -4.487 | -2.572 | 0.573 ± 0.003 | -3.732 | -2.225 | 0.596 ± 0.004 | -3.008 | -1.866 | 0.620 ± 0.005 |
| *314* | -10.448 | -7.697 | 0.737 ± 0.004 | -11.346 | -9.198 | 0.811 ± 0.001 | -8.010 | -6.630 | 0.828 ± 0.004 |
| **315** | -9.397 | -7.811 | 0.831 ± 0.002 | -8.997 | -7.601 | 0.845 ± 0.006 | -5.189 | -4.072 | 0.785 ± 0.006 |
| 316 | -3.680 | -2.360 | 0.641 ± 0.004 | -2.008 | -1.291 | 0.643 ± 0.003 | -2.825 | -1.823 | 0.645 ± 0.004 |
| **317** | -9.653 | -7.637 | 0.791 ± 0.001 | -8.392 | -7.297 | 0.870 ± 0.005 | -3.534 | -2.741 | 0.776 ± 0.007 |
| 318 | -7.482 | -5.678 | 0.759 ± 0.002 | -7.631 | -5.877 | 0.770 ± 0.003 | -6.887 | -5.159 | 0.749 ± 0.005 |

dE in MHz, summed over the 8 runs (per run: divide by 8). n.u. = dE(1) not negative by 3 errors.

| W | median r2 cv (usable) | pooled cv | pooled a | pooled b | n usable / n |
|---|---|---|---|---|---|
| 0 | 0.781 ± 0.031 | 0.782 ± 0.024 | 0.786 ± 0.024 | 0.733 ± 0.024 | 10/10 |
| 5 | 0.809 ± 0.029 | 0.817 ± 0.020 | 0.819 ± 0.021 | 0.753 ± 0.026 | 10/10 |
| 10 | 0.754 ± 0.019 | 0.780 ± 0.025 | 0.779 ± 0.026 | 0.693 ± 0.037 | 10/10 |

Pooled errors: bootstrap over the 10 seeds; they do not include the shared-draw fluctuation (spread a ↔ b shows it).

### Per term (cv; pooled ΣdE(2)/ΣdE(1) over seeds, ΣdE summed over seeds and 8 runs, MHz)

| W | term | ΣdE(1) | ΣdE(2) | pooled cv | pooled a | pooled b |
|---|---|---|---|---|---|---|
| 0 | bath | -75.84 | -59.28 | 0.782 ± 0.024 | 0.786 ± 0.024 | 0.733 ± 0.024 |
| 0 | P1-P1 | -75.84 | -59.28 | 0.782 ± 0.023 | 0.786 ± 0.023 | 0.733 ± 0.023 |
| 0 | P1-P1 ZZ | -57.61 | -45.37 | 0.788 ± 0.028 | 0.790 ± 0.029 | 0.740 ± 0.026 |
| 0 | P1-P1 flip-flop | -18.23 | -13.79 | 0.756 ± 0.067 | 0.771 ± 0.061 | 0.712 ± 0.072 |
| 0 | NV energy | +107.66 | +97.17 | 0.903 ± 0.021 | 0.903 ± 0.020 | 0.903 ± 0.021 |
| 0 | NV-P1 energy | -31.82 | -37.58 | 1.181 ± 0.055 | 1.181 ± 0.057 | 1.181 ± 0.055 |
| 5 | bath | -70.11 | -57.31 | 0.817 ± 0.020 | 0.819 ± 0.021 | 0.753 ± 0.026 |
| 5 | P1-P1 | -39.95 | -32.48 | 0.813 ± 0.027 | 0.813 ± 0.027 | 0.751 ± 0.031 |
| 5 | P1 onsite energy | -30.16 | -24.74 | 0.820 ± 0.020 | 0.827 ± 0.020 | 0.756 ± 0.022 |
| 5 | P1-P1 ZZ | -28.15 | -23.20 | 0.824 ± 0.044 | 0.825 ± 0.044 | 0.764 ± 0.043 |
| 5 | P1-P1 flip-flop | -11.80 | -9.07 | 0.768 ± 0.091 | 0.783 ± 0.087 | 0.720 ± 0.109 |
| 5 | NV energy | +104.18 | +95.64 | 0.918 ± 0.016 | 0.918 ± 0.015 | 0.918 ± 0.016 |
| 5 | NV-P1 energy | -34.06 | -38.25 | 1.123 ± 0.051 | 1.123 ± 0.051 | 1.123 ± 0.049 |
| 10 | bath | -49.31 | -38.45 | 0.780 ± 0.025 | 0.779 ± 0.026 | 0.693 ± 0.037 |
| 10 | P1-P1 | -16.10 | -12.18 | 0.756 ± 0.037 | 0.761 ± 0.036 | 0.684 ± 0.039 |
| 10 | P1 onsite energy | -33.21 | -26.20 | 0.789 ± 0.028 | 0.788 ± 0.028 | 0.697 ± 0.039 |
| 10 | P1-P1 ZZ | -10.07 | -7.76 | 0.771 ± 0.053 | 0.781 ± 0.056 | 0.695 ± 0.057 |
| 10 | P1-P1 flip-flop | -6.03 | -4.34 | 0.720 ± 0.066 | 0.728 ± 0.065 | 0.664 ± 0.096 |
| 10 | NV energy | +86.64 | +79.28 | 0.915 ± 0.020 | 0.915 ± 0.020 | 0.915 ± 0.019 |
| 10 | NV-P1 energy | -37.33 | -40.86 | 1.095 ± 0.024 | 1.095 ± 0.023 | 1.095 ± 0.024 |

NV energy: dE = E_NV(200) − E_NV(0) > 0 is the NV polarisation lost in the cycle. NV and NV–P1 terms are changed by the reset by design, so only estimator a is valid for them (a = b = cv shown).

### By ω_c (bath, pooled over seeds; cv, with a and b; NV pooled ratio for comparison)

| ω_c (MHz) | W=0: cv | a / b | NV | W=5: cv | a / b | NV | W=10: cv | a / b | NV |
|---|---|---|---|---|---|---|---|---|---|
| 1.0 | 0.90 ± 0.03 | 0.90 / 0.88 | 0.98 | 0.89 ± 0.02 | 0.89 / 0.86 | 0.98 | 0.80 ± 0.03 | 0.80 / 0.73 | 0.95 |
| 2.0 | 0.86 ± 0.02 | 0.87 / 0.85 | 0.96 | 0.87 ± 0.02 | 0.87 / 0.84 | 0.96 | 0.79 ± 0.03 | 0.79 / 0.75 | 0.94 |
| 3.0 | 0.83 ± 0.03 | 0.83 / 0.81 | 0.93 | 0.85 ± 0.02 | 0.85 / 0.80 | 0.94 | 0.79 ± 0.03 | 0.79 / 0.75 | 0.93 |
| 3.5 | 0.81 ± 0.03 | 0.81 / 0.78 | 0.92 | 0.84 ± 0.02 | 0.84 / 0.78 | 0.93 | 0.79 ± 0.03 | 0.79 / 0.72 | 0.92 |
| 4.5 | 0.79 ± 0.03 | 0.79 / 0.73 | 0.91 | 0.82 ± 0.02 | 0.82 / 0.75 | 0.92 | 0.79 ± 0.03 | 0.79 / 0.68 | 0.92 |
| 5.0 | 0.78 ± 0.03 | 0.79 / 0.71 | 0.91 | 0.81 ± 0.02 | 0.82 / 0.73 | 0.91 | 0.78 ± 0.03 | 0.78 / 0.68 | 0.91 |
| 6.0 | 0.75 ± 0.03 | 0.76 / 0.68 | 0.89 | 0.80 ± 0.02 | 0.80 / 0.72 | 0.90 | 0.77 ± 0.02 | 0.77 / 0.66 | 0.90 |
| 8.0 | 0.68 ± 0.03 | 0.68 / 0.62 | 0.83 | 0.75 ± 0.02 | 0.76 / 0.69 | 0.88 | 0.76 ± 0.02 | 0.76 / 0.66 | 0.89 |

## 2. July, 4.0 MHz (init-averaged files, 150 seeds × 50 inits; P1–P1 only)

Cycle 1: `prod_cooling_L17_Omega2.828{,_W5,_W10}` (NV −X, Haar bath); cycle 2: `prod_cooling_L17_Omega2.828_resetmX` (W = 0), `prod_reset_L17_Omega2.828_W{5,10}_resetmX` (load the cycle-1 state, reset to −X, same drive, first reset). **No onsite term**: July files have no onsite dataset and their total energy excludes it, so the full bath is not available at W = 5, 10; P1–P1 = ZZ + flip-flop is shown (at W = 0 it is the full bath). Init-averaged files: no per-seed error; median over seeds with dE(1) < 0. No cv: the 50 draws are shared by all 150 seeds, so a fit of b on J across seeds would measure seed differences, not draw noise; a and b only. Cross-check: `cool_cycle2_W10_Omega2.828` equals `prod_reset_..._W10_resetmX` to 9.3e-14 MHz.

| W | term | median r2 a (n) | pooled a | pooled b | ΣdE(1) | ΣdE(2) a |
|---|---|---|---|---|---|---|
| 0 | P1-P1 | 0.799 (149) | 0.805 ± 0.006 | 0.759 ± 0.007 | -164.38 | -132.31 |
| 0 | P1-P1 ZZ | 0.806 (149) | 0.810 ± 0.007 | 0.764 ± 0.008 | -123.32 | -99.94 |
| 0 | P1-P1 flip-flop | 0.773 (137) | 0.788 ± 0.017 | 0.743 ± 0.018 | -41.06 | -32.36 |
| 0 | NV energy | – | 0.908 ± 0.004 | – | +225.75 | +204.88 |
| 0 | NV-P1 energy | 1.261 (150) | 1.183 ± 0.019 | – | -61.36 | -72.57 |
| 5 | P1-P1 | 0.849 (150) | 0.850 ± 0.006 | 0.800 ± 0.009 | -87.79 | -74.58 |
| 5 | P1-P1 ZZ | 0.881 (149) | 0.872 ± 0.008 | 0.820 ± 0.010 | -61.60 | -53.70 |
| 5 | P1-P1 flip-flop | 0.809 (139) | 0.797 ± 0.015 | 0.751 ± 0.017 | -26.18 | -20.88 |
| 5 | NV energy | – | 0.927 ± 0.003 | – | +221.40 | +205.20 |
| 5 | NV-P1 energy | 1.210 (150) | 1.157 ± 0.016 | – | -58.20 | -67.36 |
| 10 | P1-P1 | 0.785 (147) | 0.769 ± 0.009 | 0.685 ± 0.020 | -35.56 | -27.36 |
| 10 | P1-P1 ZZ | 0.811 (145) | 0.806 ± 0.012 | 0.730 ± 0.025 | -21.29 | -17.16 |
| 10 | P1-P1 flip-flop | 0.731 (141) | 0.715 ± 0.016 | 0.617 ± 0.021 | -14.27 | -10.20 |
| 10 | NV energy | – | 0.914 ± 0.004 | – | +181.06 | +165.47 |
| 10 | NV-P1 energy | 1.106 (150) | 1.116 ± 0.009 | – | -66.98 | -74.76 |

July seeds 309–318 (P1–P1, a; no per-seed error):

| seed | W=0 r2 | W=5 r2 | W=10 r2 |
|---|---|---|---|
| **309** | 0.839 | 0.776 | 0.710 |
| **310** | 0.794 | 0.865 | 0.993 |
| *311* | 0.899 | 0.910 | 0.883 |
| **312** | 0.753 | 0.964 | 0.694 |
| 313 | 0.577 | 0.603 | 0.623 |
| *314* | 0.765 | 0.847 | 0.713 |
| **315** | 0.903 | 0.875 | 0.825 |
| 316 | 0.647 | 0.601 | 0.609 |
| **317** | 0.845 | 0.844 | 0.616 |
| 318 | 0.758 | 0.798 | 0.856 |

## 3. traj_conv, 4.0 MHz, W = 10 (paired per trajectory, 1000 independent draws per seed)

`traj_conv_cycle{1,2}_W10_Omega2.828` + `_initseed514`: seeds 312, 313, inits 14–1013; cycle 2 loads the cycle-1 state, reset to −X with reset_seed = init seed (first reset, clean).

| seed | term | dE(1) | dE(2) cv | r2 cv | r2 a | r2 b |
|---|---|---|---|---|---|---|
| **312** | bath | -0.4684 ± 0.0001 | -0.3550 ± 0.0001 | 0.7580 ± 0.0003 | 0.7555 | 0.7134 |
| **312** | P1-P1 | -0.0604 ± 0.0006 | -0.0512 ± 0.0007 | 0.8475 ± 0.0163 | 0.8405 | 0.7676 |
| **312** | P1 onsite energy | -0.4080 ± 0.0006 | -0.3037 ± 0.0007 | 0.7444 ± 0.0023 | 0.7429 | 0.7054 |
| **312** | P1-P1 ZZ | -0.0492 ± 0.0005 | -0.0413 ± 0.0006 | 0.8383 ± 0.0162 | 0.8320 | 0.7992 |
| **312** | P1-P1 flip-flop | -0.0112 ± 0.0005 | -0.0096 ± 0.0005 | 0.8589 ± 0.0691 | 0.8779 | 0.6283 |
| **312** | NV energy | +0.6003 ± 0.0001 | +0.4944 ± 0.0014 | 0.8236 ± 0.0024 | 0.8236 | 0.8236 |
| **312** | NV-P1 energy | -0.1320 ± 0.0000 | -0.1406 ± 0.0003 | 1.0656 ± 0.0022 | 1.0656 | 1.0656 |
| 313 | bath | -0.3747 ± 0.0004 | -0.2291 ± 0.0006 | 0.6116 ± 0.0019 | 0.6118 | 0.6161 |
| 313 | P1-P1 | -0.1731 ± 0.0008 | -0.1069 ± 0.0010 | 0.6175 ± 0.0067 | 0.6182 | 0.6252 |
| 313 | P1 onsite energy | -0.2015 ± 0.0007 | -0.1222 ± 0.0008 | 0.6063 ± 0.0050 | 0.6064 | 0.6083 |
| 313 | P1-P1 ZZ | -0.1148 ± 0.0006 | -0.0711 ± 0.0008 | 0.6197 ± 0.0086 | 0.6216 | 0.6319 |
| 313 | P1-P1 flip-flop | -0.0583 ± 0.0006 | -0.0357 ± 0.0006 | 0.6114 ± 0.0146 | 0.6113 | 0.6122 |
| 313 | NV energy | +1.8952 ± 0.0002 | +1.8780 ± 0.0087 | 0.9909 ± 0.0046 | 0.9909 | 0.9909 |
| 313 | NV-P1 energy | -1.5206 ± 0.0004 | -1.6488 ± 0.0082 | 1.0843 ± 0.0054 | 1.0843 | 1.0843 |
