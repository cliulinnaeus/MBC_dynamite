# E092 — how fast the cooling mark falls once the NV is detached (exact density matrix, L = 13)

Numerics (density matrix), 2026-12-24. Code: `MBC_density_matrix` commit `fce892c` (`tools/autoresearch_E092.py`;
E037 machinery unchanged). A figure-only fix after the run is in `9054cb2` (y range, label, ticks). Data:
`MBC_density_matrix/data/hole_split/E092/` (local). Printed output: `E092_density_matrix_output.txt`.

**Run time** (from `date`, commit stamps and the run log):
- Task started 18:08:27; runner committed 18:10:15.
- Timing round (309, 310, both W, four at once): 18:10:15–18:13:35, 199 s.
- The remaining 16 jobs ran 18:13:4x–18:30:38: 1016 s, 197–283 s per job. A hard stop at 18:35:20 was armed and
  not reached.
- Report: 18:30:44.

**Not done:**
- **L = 14.** One L = 13 job takes 200–280 s with four at once; L = 14 is about 8× that, so a round does not fit.
- **W = 5.** No W = 5 realization of seeds 309–318 is exported (only R324–336 at N = 11).

**Prediction:** not opened while this table was written. The time it was first opened is stated in the
comparison, a later commit.

## Setup

- **Cycle:** T = 200 µs at 4.0 MHz, NV from −X, bath 1/2ⁿ (n = 12), non-selective. Trace out the NV, then let the
  bath evolve alone under H_B (E037 protocol A).
- **Wait times:** t_w = 0, 1, …, 30, 40, 50, 75, 100, 200 µs, and ∞ (degenerate projection).
- **Spectral mark:** E037's X (S₀ = the functional of 1/2ⁿ). Also the narrow excesses of R on each side:
  - hole at −ω_c: h₋ = [R(−3) + R(−5)]/2 − R(−4);
  - peak at +ω_c: h₊ = R(+4) − [R(+3) + R(+5)]/2.
- **Probe**, at every t_w, exact:
  - NV reattached in ±X; full H at drive 3.75, 4.0, 4.25 MHz.
  - x(t) = ⟨σ_x⟩(t)/⟨σ_x⟩(0); κ = −ln[x(200)/x(4)]/196; K = κ₊/κ₋.
  - Narrow excess = K(4.0) − [K(3.75) + K(4.25)]/2 (E088's definitions).
  - Pooled values: x averaged over the seeds, then κ.
- **Pooled spectral values:** ΣX(t_w)/ΣX(0), over the weak five (309, 310, 312, 315, 317) and over all ten.
- **Checks:**
  - tr ρ_B = 1 to 4.4e-16;
  - X(t_w = 0) against E037's stored X0 (L = 13, T = 200) to 2.2e-16;
  - bath energy constant over t_w to 1.4e-15;
  - |⟨σ_x⟩(0)| = 1 to 1.6e-15.

## Results

### Summary per W (pooled)

| | spectral X: t½ | done at 3 / 10 / 30 µs | f(30) − f(100) | f(100) | f(∞) | probe narrow: t½ | done at 3 / 10 / 30 µs | f(30) − f(100) | f(100) | f(∞) |
|---|---|---|---|---|---|---|---|---|---|---|
| W 0, weak five | 0.33 µs | 0.62 / 1.12 / 0.99 | 0.005 | 0.298 | 0.274 | 6.7 µs | 0.21 / 0.68 / 0.97 | 0.015 | 0.528 | 0.525 |
| W 0, ten | 0.41 µs | 0.76 / 1.03 / 0.92 | 0.067 | 0.175 | 0.191 | 5.6 µs | 0.29 / 0.71 / 0.95 | 0.023 | 0.503 | 0.508 |
| W 10, weak five | 0.35 µs | 0.51 / 0.81 / 0.92 | 0.056 | 0.306 | 0.396 | 6.7 µs | 0.22 / 0.64 / 0.92 | 0.018 | 0.775 | 0.770 |
| W 10, ten | 0.43 µs | 0.79 / 0.92 / 1.17 | −0.118 | 0.303 | 0.282 | 4.8 µs | 0.29 / 0.76 / 0.91 | 0.024 | 0.737 | 0.727 |

Per-seed t½ of X (seeds with X(0) > 0):
- W = 0, 8 seeds: median 0.38 µs, range 0.28–0.91.
- W = 10, 10 seeds: median 0.36 µs, range 0.10–1.64.

**The two marks fall on different clocks.**

- **Spectral mark X:** about half of it is gone **within the first 1 µs at both W**.
  - The pooled X at t_w = 1 µs is −0.07 to 0.18 of X(0).
  - The interpolated t½ of 0.3–0.4 µs only says "below the 1 µs sampling"; the grid does not resolve it.
  - After that, X does not decay smoothly: it jumps between about 0 and 0.6 of X(0) from one microsecond to the
    next (a quasi-periodic beat of the coherences), around its infinite-time value. That value is 0.19 (W 0) and
    0.28 (W 10) over ten seeds, and 0.27 and 0.40 over the weak five.
  - Hence the "fraction done" numbers above 1 and the negative f(30) − f(100): they are fluctuations, not a
    trend. By 100 µs, X is at its infinite-time value within those fluctuations (±0.1).
- **Probe narrow excess:** falls smoothly, with **t½ = 5–7 µs at both W**.
  - 64–76 % of the fall is done by 10 µs, and 91–97 % by 30 µs.
  - It sits at its infinite-time value by about 40 µs: f(100) − f(∞) is between −0.006 and +0.010.
  - **The time does not depend on W; the level does.** The probe keeps 0.50–0.53 of its zero-wait excess at
    W = 0 and 0.74–0.77 at W = 10.
- **Probe against spectrum:** the probe keeps more and falls at least 5× more slowly than X (t½ 5–7 µs against below 1 µs). The probe's K(4.0) itself
  moves little: 2.23 → 1.86 (W 0, ten) and 1.94 → 1.72 (W 10, ten).
- **Against E088 (L = 17, dynamite, 100 µs):** E088's probe keeps 0.44 ± 0.09 (W 0) and 0.60 ± 0.05 (W 10). The
  exact L = 13 levels (0.50, 0.74) have the same order in W and are somewhat higher at W = 10. The exact curves put
  the whole probe loss before about 40 µs. That is consistent with E088 seeing almost no change from 100 to 200 µs.
- **Seeds with X(0) ≤ 0** (313 and 314 at W = 0) have no per-seed ratio. They stay in the pooled sums, as the task
  specifies. 311, 314 and 318 at W = 10 have small X(0) (0.004–0.03), and their per-seed ratios swing by ±5–10.

### Pooled values at every t_w

X = ΣX(t_w)/ΣX(0); h₋, h₊ = hole and peak excess ratios; K(4.0) and the narrow excess of the probe, and the
excess over its t_w = 0 value.

```
pooled W = 0, weak5 (5 seeds): sum X(t_w)/sum X(0), hole and peak excess ratios, probe K(4.0) and narrow excess (and its ratio to t_w = 0)
t_w        X        h-        h+  K(4.0)  narrow  narrow/0
  0        1         1         1   2.051  0.7704         1
  1 -0.06831 0.0002049   -0.1819   2.024  0.7417    0.9628
  2   0.3023    0.4848  0.007964   1.998  0.7161    0.9296
  3   0.5638    0.4734    0.6605   1.976  0.6952    0.9025
  4   0.1866    0.2114    0.1213   1.941  0.6605    0.8574
  5     0.32    0.5202  0.004094   1.909  0.6278    0.8149
  6   0.4384    0.4483    0.3889   1.884  0.6044    0.7845
  7   0.2096    0.1957    0.2125    1.86  0.5802    0.7531
  8   0.3347    0.4752    0.1108   1.837  0.5572    0.7233
  9   0.4116    0.4262    0.3507    1.82   0.541    0.7022
 10   0.2159    0.2889   0.09579   1.801  0.5227    0.6785
 11   0.3152    0.3991     0.159   1.789  0.5108    0.6631
 12   0.3833    0.4579    0.2614   1.776  0.4986    0.6473
 13   0.2664    0.2581     0.251   1.766  0.4892     0.635
 14   0.2403    0.3576   0.04977   1.756  0.4801    0.6232
 15   0.3966    0.4421    0.2902   1.748  0.4726    0.6134
 16   0.2695    0.2867    0.2313   1.742  0.4672    0.6064
 17   0.2288    0.3869 -0.006811   1.737  0.4619    0.5996
 18   0.3671    0.4267    0.2593   1.731  0.4555    0.5912
 19   0.2993    0.2787    0.2963   1.727  0.4521    0.5869
 20   0.2087    0.3513  0.004078   1.723  0.4476    0.5811
 21   0.3455    0.4182    0.2079   1.718  0.4434    0.5756
 22   0.2555    0.3621   0.08635   1.712  0.4382    0.5688
 23   0.2438    0.3557   0.07017   1.711  0.4371    0.5674
 24   0.2971    0.2217    0.3697   1.704  0.4307    0.5591
 25   0.2625    0.4134   0.03743     1.7  0.4272    0.5546
 26     0.28    0.3657    0.1382   1.701  0.4278    0.5553
 27   0.2704    0.3061    0.1911   1.697  0.4233    0.5495
 28   0.2395    0.3197   0.09912   1.691  0.4189    0.5438
 29   0.2896    0.3549    0.1762   1.693  0.4204    0.5457
 30   0.3029    0.2959    0.3001   1.691  0.4188    0.5436
 40   0.2595    0.4117   0.02881   1.674  0.4039    0.5243
 50   0.2731    0.3104    0.2016   1.673  0.4016    0.5212
 75   0.3603    0.3689    0.3005   1.672  0.4009    0.5204
100   0.2984    0.3551    0.1936   1.676  0.4071    0.5284
200   0.3242    0.3443    0.2636   1.667   0.397    0.5153
inf   0.2741    0.3355    0.1604   1.675  0.4046    0.5252
  spectral X: t_half 0.33 us; fraction of the 0-100 us fall done at 3, 10, 30 us: 0.622, 1.117, 0.994; f(30) - f(100) 0.0045; f(100) 0.2984, f(inf) 0.2741
  probe narrow: t_half 6.65 us; fraction done at 3, 10, 30 us: 0.207, 0.682, 0.968; f(30) - f(100) 0.0152; f(100) 0.5284, f(inf) 0.5252
```

```
pooled W = 0, all10 (10 seeds): sum X(t_w)/sum X(0), hole and peak excess ratios, probe K(4.0) and narrow excess (and its ratio to t_w = 0)
t_w         X       h-        h+  K(4.0)  narrow  narrow/0
  0         1        1         1   2.232  0.7346         1
  1 -0.004034 -0.07895   0.08148   2.194  0.6964     0.948
  2   0.02877  -0.1498    0.1463   2.154  0.6552     0.892
  3    0.3697   0.0414     0.686   2.128  0.6295     0.857
  4    0.2345   0.1789     0.248   2.096  0.5975    0.8134
  5    0.2094    0.407  -0.03729   2.064  0.5643    0.7682
  6    0.4283   0.4371    0.3771   2.042  0.5436      0.74
  7    0.1187 -0.03735    0.2948   2.024   0.525    0.7147
  8    0.1887   0.1494    0.1953   2.002  0.5035    0.6854
  9    0.2734   0.2708    0.1935   1.988  0.4902    0.6673
 10    0.1481  0.09066    0.1621   1.975  0.4769    0.6492
 11    0.1679  0.02613    0.3001   1.964  0.4672     0.636
 12    0.1741  -0.1217    0.4521   1.951  0.4547     0.619
 13    0.1962  0.04692    0.3082   1.943  0.4473    0.6089
 14    0.1817   0.2871 0.0001746   1.935  0.4398    0.5987
 15    0.2651   0.2554    0.2435    1.93  0.4346    0.5916
 16     0.261   0.1083    0.4228   1.922  0.4256    0.5794
 17    0.2494   0.2664     0.176   1.915  0.4196    0.5712
 18    0.1492   0.2096   0.04819    1.91  0.4137    0.5631
 19    0.2079 0.005191    0.3776   1.908   0.413    0.5622
 20    0.1165  -0.1078    0.3758   1.905  0.4125    0.5616
 21    0.4219   0.4075    0.3762   1.902  0.4076    0.5549
 22    0.1264  0.09701    0.1209   1.896  0.4027    0.5482
 23 -0.005879  -0.1704   0.09591   1.898  0.4042    0.5502
 24    0.1556   0.1941   0.07556   1.891  0.3988    0.5429
 25    0.3089   0.3759    0.1996   1.888  0.3951    0.5379
 26     0.144  0.04363    0.2594   1.892  0.3987    0.5427
 27    0.2911   0.2097    0.3442   1.885    0.39    0.5309
 28    0.1426  0.01871    0.2383   1.883  0.3896    0.5304
 29    0.2549  0.05669    0.4202   1.883  0.3903    0.5313
 30    0.2421   0.2231    0.2356   1.879  0.3859    0.5254
 40    0.1075 -0.03098    0.2117   1.865  0.3742    0.5094
 50     0.134 -0.04667    0.3119   1.863  0.3705    0.5044
 75    0.2515   0.1219    0.3262   1.863  0.3707    0.5047
100    0.1752  0.02007    0.3081   1.859  0.3691    0.5025
200    0.2522   0.1056    0.3786   1.855  0.3636     0.495
inf    0.1911   0.1168     0.232   1.863  0.3735    0.5084
  spectral X: t_half 0.41 us; fraction of the 0-100 us fall done at 3, 10, 30 us: 0.764, 1.033, 0.919; f(30) - f(100) 0.0668; f(100) 0.1752, f(inf) 0.1911
  probe narrow: t_half 5.60 us; fraction done at 3, 10, 30 us: 0.287, 0.705, 0.954; f(30) - f(100) 0.0229; f(100) 0.5025, f(inf) 0.5084
```

```
pooled W = 10, weak5 (5 seeds): sum X(t_w)/sum X(0), hole and peak excess ratios, probe K(4.0) and narrow excess (and its ratio to t_w = 0)
t_w          X      h-      h+  K(4.0)  narrow  narrow/0
  0          1       1       1   1.949   0.845         1
  1 -0.0007575 0.06682 -0.0662   1.939   0.834    0.9871
  2     0.3608  0.3658  0.2911   1.922  0.8153    0.9649
  3     0.6469  0.6258  0.6654   1.906  0.8032    0.9506
  4     0.3435  0.3574  0.2979   1.896  0.7905    0.9355
  5     0.3718  0.3636   0.344   1.876  0.7681    0.9091
  6     0.5524   0.649  0.4323   1.858  0.7544    0.8929
  7     0.3402  0.2727  0.3946   1.853  0.7482    0.8855
  8     0.4213  0.3934  0.4082    1.84  0.7323    0.8667
  9     0.4111  0.5041  0.3001   1.831  0.7256    0.8587
 10     0.4396  0.4807  0.3793   1.829  0.7237    0.8565
 11     0.4308  0.4405   0.396    1.82  0.7141    0.8451
 12     0.4085  0.3953  0.3931   1.808  0.7028    0.8317
 13     0.3508  0.3242  0.3607   1.811  0.7062    0.8358
 14     0.4762  0.5604   0.362   1.806  0.7017    0.8305
 15     0.4183  0.5139  0.3006   1.798  0.6933    0.8205
 16     0.4028  0.2965  0.4814   1.799  0.6959    0.8236
 17     0.4302  0.4115   0.426   1.797  0.6937     0.821
 18      0.367  0.4998  0.2108   1.794  0.6899    0.8165
 19     0.4134  0.4282  0.3661   1.796  0.6927    0.8198
 20     0.4362  0.4866  0.3563   1.797  0.6935    0.8208
 21     0.3459   0.282  0.3999   1.792  0.6887    0.8151
 22     0.4522   0.448  0.4377   1.795  0.6925    0.8196
 23     0.4295  0.6051  0.2133   1.797  0.6932    0.8204
 24     0.3006  0.2863  0.2916   1.789  0.6869     0.813
 25      0.419  0.3172  0.4971   1.785   0.683    0.8083
 26      0.402  0.5265  0.2624   1.787  0.6836     0.809
 27     0.4107   0.358  0.4329   1.783  0.6803    0.8051
 28     0.4196  0.5014  0.3179    1.78  0.6768     0.801
 29     0.3718  0.3964  0.3101   1.777  0.6734     0.797
 30     0.3619  0.2765  0.4339   1.773  0.6696    0.7925
 40      0.449  0.4037  0.4648    1.76  0.6583    0.7791
 50      0.324  0.3475   0.283   1.765  0.6649    0.7869
 75     0.4964  0.6073  0.3605   1.763  0.6601    0.7812
100     0.3061  0.4857 0.09519   1.754  0.6548    0.7749
200     0.4731  0.3991  0.5315   1.758  0.6576    0.7783
inf     0.3957  0.4083  0.3594    1.75  0.6502    0.7695
  spectral X: t_half 0.35 us; fraction of the 0-100 us fall done at 3, 10, 30 us: 0.509, 0.808, 0.920; f(30) - f(100) 0.0558; f(100) 0.3061, f(inf) 0.3957
  probe narrow: t_half 6.74 us; fraction done at 3, 10, 30 us: 0.219, 0.638, 0.922; f(30) - f(100) 0.0176; f(100) 0.7749, f(inf) 0.7695
```

```
pooled W = 10, all10 (10 seeds): sum X(t_w)/sum X(0), hole and peak excess ratios, probe K(4.0) and narrow excess (and its ratio to t_w = 0)
t_w       X      h-      h+  K(4.0)  narrow  narrow/0
  0       1       1       1   1.939   0.813         1
  1  0.1844  0.3127  0.1187   1.925  0.7987    0.9824
  2  0.1938  0.1902  0.1659    1.91  0.7751    0.9534
  3  0.4534  0.4424  0.4165   1.885  0.7509    0.9236
  4 0.09631 0.06753 0.04399   1.848  0.7145    0.8788
  5  0.3306  0.2709  0.3205   1.835  0.7042    0.8662
  6  0.4994  0.6522  0.3768   1.823  0.6928    0.8521
  7  0.2493  0.1894  0.2881   1.814  0.6781    0.8341
  8  0.2371  0.1461  0.2696   1.802  0.6631    0.8156
  9  0.2754  0.3687  0.1491   1.792   0.657     0.808
 10  0.3626  0.4076  0.3075   1.782  0.6502    0.7997
 11  0.2863  0.3163  0.2007   1.777  0.6451    0.7934
 12  0.2118  0.2045  0.1975   1.772  0.6388    0.7857
 13  0.4041  0.3588   0.432   1.778  0.6428    0.7906
 14  0.2822   0.366  0.1951   1.767  0.6326     0.778
 15  0.2679   0.344  0.1414   1.758  0.6273    0.7715
 16  0.2811  0.1986  0.3188   1.757  0.6263    0.7703
 17   0.264   0.231  0.2739   1.759  0.6267    0.7709
 18  0.3689  0.4323  0.3081   1.761  0.6293     0.774
 19  0.3413  0.3895  0.2728   1.753  0.6236     0.767
 20  0.1798  0.2323 0.06956   1.752  0.6262    0.7702
 21  0.2635  0.1799  0.2863    1.75  0.6209    0.7636
 22  0.3023  0.2815  0.3113   1.753  0.6242    0.7677
 23   0.375  0.4985  0.2577   1.756  0.6298    0.7747
 24  0.3305  0.3595   0.283   1.754  0.6273    0.7716
 25  0.1282 0.08019  0.1169    1.75  0.6218    0.7648
 26  0.2532  0.3059  0.1381   1.744  0.6127    0.7536
 27  0.3808  0.3145  0.4158   1.746  0.6161    0.7578
 28  0.2874  0.3496  0.2418    1.74  0.6117    0.7524
 29  0.3769  0.4458  0.2768   1.742  0.6134    0.7544
 30  0.1852 0.05673  0.2617   1.748  0.6188    0.7611
 40  0.3263  0.2406  0.3365   1.732  0.6043    0.7433
 50  0.1625  0.1605 0.09612   1.737  0.6038    0.7427
 75  0.3469  0.4111  0.2191   1.725  0.5974    0.7348
100  0.3034  0.5039  0.1196   1.724  0.5991    0.7368
200  0.2414  0.1208  0.3378   1.726  0.5999    0.7379
inf  0.2824  0.2855  0.2485   1.717  0.5907    0.7265
  spectral X: t_half 0.43 us; fraction of the 0-100 us fall done at 3, 10, 30 us: 0.785, 0.915, 1.170; f(30) - f(100) -0.1181; f(100) 0.3034, f(inf) 0.2824
  probe narrow: t_half 4.82 us; fraction done at 3, 10, 30 us: 0.290, 0.761, 0.908; f(30) - f(100) 0.0242; f(100) 0.7368, f(inf) 0.7265
```

## Figure

`autoresearch/figures/E092_mark_vs_wait.png`:
- Left: X(t_w)/X(0) on a log axis, with t_w = 0 at the left edge. Thin lines are single seeds; thick lines are
  pooled over ten seeds, and the medium lines over the weak five. The dashed lines are t_w → ∞. The y axis is cut
  at −0.6 to 1.4, so the small-X(0) seeds leave the frame.
- Right: the probe's narrow excess over its t_w = 0 value.
- W = 0 is navy and W = 10 crimson. The legend overlaps the left panel's lowest data slightly.

## Comparison with E091p (Theorist)

**Prediction first opened at 18:31:49** (by `date`). That was after the table commit `41c96a4` (18:31:34) and its
fix `51aeb58` (18:31:49). Prediction: `results.tsv` row E091p, item (1), and `E091_theorist.md` section 6 (commit
`2c3bc87`). The lines are about the **probe peak**, so the probe's narrow excess is the number compared. The
spectral X is given alongside.

| line | predicted | probe narrow excess (ten / weak five) | spectral X (ten / weak five) | verdict |
|---|---|---|---|---|
| ≥ half of the 0–100 µs fall done by 3 µs, both W; wrong if < 1/4 at W 10 | ≥ 0.5 | W 0: 0.29 / 0.21; W 10: 0.29 / **0.22** | W 0: 0.76 / 0.62; W 10: 0.79 / 0.51 | **fails for the probe**; refuted on the weak five (0.22 < 0.25), not on the ten (0.29) |
| at 10 µs the peak keeps 0.65–0.95 (W 10), 0.45–0.80 (W 0) | as stated | W 10: 0.80 / 0.86; W 0: 0.65 / 0.68 | — | holds |
| at 30 µs, 0.08–0.17 above the 100 µs value; wrong if within 0.04 | 0.08–0.17 | W 0: 0.023 / 0.015; W 10: 0.024 / 0.018 | (fluctuates, −0.12 to +0.07) | **refuted**: within 0.04 in all four |
| fraction done equal at W 0 and 10 within 0.2 | ≤ 0.2 | differences at 3 / 10 / 30 µs ≤ 0.06 (ten), ≤ 0.05 (weak five) | — | holds |

**Reading:**
- The Theorist's picture of the time course is half right. **There is no W dependence of the time**, at L = 13:
  the probe's t½ is 5–7 µs at both W, and the fractions done agree within 0.06.
- **The time scale is wrong for the probe.** Its loss is not done by 3 µs: about a quarter is done by then, and
  t½ is 5–7 µs.
- **It is wrong for the slow tail.** No 1/t tail is left at 30 µs: 91–97 % of the fall is done.
- **The spectral X does fall within 1 µs,** close to the Theorist's 0.5–2 µs. So "fast at the NV–P1 shifts" fits
  the bare spectral mark, not the probe.
- Item (2), the per-seed ln K(100)/ln K(0) for 310 and 317, and item (4), ln K from 200 to 400 µs, were not
  computed. (4) needs t_w = 400 µs, which was not sampled. (2) needs per-seed K at 100 µs, which the runner did
  not print, and computing it now would be after reading the prediction.
- **For the human's L = 17 short-wait decision:**
  - The exact L = 13 time course says t_w = 3, 10, 30 µs would see the probe at about 0.86–0.95, 0.65–0.86 and
    0.53–0.79 of its zero-wait excess. That is a readable fall, not three copies of the 100 µs value.
  - It also says the time does not separate W at L = 13.
