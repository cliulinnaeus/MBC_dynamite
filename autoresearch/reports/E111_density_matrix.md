# E111 (density matrix): fitted cooling ratio T−/T+ against the detached wait, exact, L = 11, 12, 13

Exact partner of the L = 17 cluster run E109. Tier A, local.

## Times (from `date`, log stamps and commit stamps)

- Task received: before 15:59:57 (first `date` of the session's work on it).
- Runner frozen: DM repo `1bea7f4` (16:02:19), `tools/autoresearch_E111.py`.
- Pass 1: 16:02:22 – 16:25:34 (88 of 90 jobs; the deadline guard did not start L = 13, W = 5, seeds 317 and 318).
- Pass 2: 16:25:55 – 16:29:04 (those 2 jobs).
- Analysis: `tools/autoresearch_E111_report.py`, which imports `mda.py` from MBC_dynamite. It ran after pass 2 ended, because of the 4-process limit.
- Table commit and prediction opening: see the end of this file.

## What was computed

- **Protocol (E092/E105).**
  1. Cycle: NV from −X, bath in the full state 1/2ⁿ, 200 µs at 4.0 MHz (g = Ω/√2 = 2). Then the NV is traced out.
  2. Wait: NV detached, bath under H_B alone, t_w = 0, 0.390625, 0.78125, 1.5625, 3.125, 6.25, 12.5, 25, 50, 100, 200 µs. No reset.
  3. Probe: NV reset to +X and to −X, driven at ω_d = 3.9625, 4.0 and 4.0375 MHz. ⟨σx⟩ is recorded every 2 µs from 0 to 200 µs (101 points).
- **State.** The bath starts in the full mixed state 1/2ⁿ, which is the exact trace over all 2ⁿ bath initial states, so there is no state sampling. The density matrix is exact, dense, and blocked by P1 total S_z.
  - The probe uses the E101 M form, which is exact at every time.
  - E_NV of the probe is proportional to ⟨σx⟩, so x(t) = sx(t)/sx(0) is the dynamite x(t).
- **Size.** L = 11, 12, 13 (n = L − 1 P1), W = 0, 5, 10, seeds 309–318: 90 jobs.
  - W = 0 and 10 come from the stored realization files.
  - W = 5 has no file at n = 10–12. It was built in memory by `export_realization.build_realization`, the same call as the files. On seed 309 W = 0, the build matches the stored files to ≤ 6e−14 in J.
- **Check.** At L = 12 (seeds 309 W0 and 313 W10), the zero-wait 4.0 MHz curves equal E105's job F at t = 0, 4, 180, 190 and 200 µs, with difference 0.0.
- **Fit.** `mda.fit_T`, `fit_flag`, `fit_ratio` and `disorder_ratio` are imported, not reimplemented. The fit is exp(−(t/T)ⁿ) with p0 = (50, 0.5), T in [1e−3, 1e6] and n in [0.05, 10].
  - A fit is not usable if σ_T > 0.5 T. "fast" means T < 2 µs; "beyond" means T > the window.
  - R = T−/T+. The seed average is `ratio_of_means` with a jackknife over seeds; `mean_of_ratios` is also computed.
  - Every per-seed ratio is listed in the output file.
  - The cut at 150 µs uses the first 76 points.
- **Fit-free.** The fit-free tail ratio is `mda.tail_ratio` κ+/κ− of the seed-averaged curves, with t1 = 4 and t2 = the window end, and a jackknife over seeds. Nothing is subtracted anywhere.
- **Files.**
  - Full output: `E111_density_matrix_output.txt`. It has every cell at all 3 drives and both windows: R, error, both flags, T±, n±, mean_of_ratios, the usable and suspect seed counts, the tail ratio, and the per-seed R.
  - Data: DM repo `data/hole_split/E111/`, plus the cache `E111_cells.pkl`.

## Main result: at L ≤ 13 the fitted ratio is never a clean measurement

- **Flags.** Of the 594 fitted ratios (9 (L, W) × 11 waits × 3 drives × 2 windows), none rests on two "ok" fits.
  - Window 200, 33 cells per (L, W) (11 waits × 3 drives), by fit pair (+ and −, either order):

    | L | W = 0 | W = 5 | W = 10 |
    |---|---|---|---|
    | 11 | beyond/beyond 22, beyond/n.u. 11 | beyond/beyond 22, beyond/n.u. 11 | n.u./n.u. 22, beyond/n.u. 11 |
    | 12 | beyond/beyond 33 | beyond/beyond 33 | beyond/beyond 11, beyond/n.u. 22 |
    | 13 | beyond/beyond 22, ok/beyond 11 | beyond/beyond 33 | beyond/beyond 33 |

  - The 11 ok/beyond cells at L = 13, W = 0 are the on-resonance cells: T+ = 159–199 µs < 200, T− is beyond.

- **Cause.** It is visible in `E111_L13_W{0,5,10}_probe_fits.png`:
  - x(t) drops to about 0.6 within the first 2 µs.
  - Then it decays slowly and levels off: x(200) ≈ 0.36–0.40 for +X and about 0.5 for −X at L = 13, W = 0.
  - The stretched exponential follows this only with n = 0.06–0.18. T is then far outside the window: at L = 13, W = 0, on resonance, T+ = 159–199 µs and T− = 3.6e3–7.4e3 µs. At W = 10 and at L = 11, T− sits at the bound 1e6.
  - R is therefore an extrapolation: 10–500 with "beyond" flags, NaN where a fit is not usable.
  - At L = 12, W = 10, 3.9625 MHz, R = 1.0000 ± 0 only because both T sit at the 1e6 bound. It is not a measurement.
- **Usable cells.** Where R is finite with a defined error, it falls with the wait on resonance. The cleanest pools are L = 13, W = 0 and W = 5 and L = 12, W = 0.
  - L = 13, W = 0: R 46.8 → 17.9. f(t_w) = 0.12, 0.20, 0.24, 0.42, 0.65, 0.84, 0.95, 0.99, 0.99, 1 at t_w = 0.39 … 200 µs.
  - Off resonance, R falls by less: L = 13, W = 0, 13.0 → 10.1 and 12.3 → 9.6.
- **Cut at 150 µs (the echo, E101).** R on resonance moves a lot:

  | L, W | R(0): 200 → 150 µs | R(200): 200 → 150 µs |
  |---|---|---|
  | L = 13, W = 0 | 46.8 → 28.0 (−40 %) | 17.9 → 12.7 (−29 %) |
  | L = 13, W = 5 | 53.0 → 28.2 (−47 %) | 15.8 → 10.2 (−35 %) |
  | L = 13, W = 10 | 49.9 → 72.0 (+44 %) | 28.7 → 42.6 (+48 %) |
  | L = 12, W = 0 | 486 → 155 (−68 %) | 89 → 41 (−54 %) |
  | L = 12, W = 5 | 381 → 206 (−46 %) | 130 → 42 (−68 %) |

  - Off resonance, the median R150/R200 − 1 over all 3 drives and all waits is −8 % at L = 13 W0, +1 % at W5 and +159 % at W10. At W10 the fits are at the bound, so these numbers mean nothing.
- **f(t_w) on resonance from R** (window 200):
  - L = 12, W = 0: 0.21, 0.33, 0.39, 0.63, 0.82, 0.93, 0.98, 1.01, 1.02, 1 (errors 0.01–0.10).
  - L = 13, W = 5: 0.22, 0.30, 0.35, 0.54, 0.74, 0.88, 0.94, 0.97, 0.99, 1.
  - NaN where R(0) or R(200) is not usable: L = 11 all W, L = 12 W10.
  - L = 13, W = 10 has finite R, so its f is in the output, but its errors are as large as R.

## Fit-free tail ratio κ+/κ− (directly measured, nothing subtracted)

It is finite in every cell, with jackknife errors of 0.017–0.26.

- **On resonance, window 200, t_w = 0 → 200 µs:**

  | L | W = 0 | W = 5 | W = 10 |
  |---|---|---|---|
  | 13 | 2.232 → 1.855 | 1.882 → 1.604 | 1.939 → 1.726 |
  | 12 | 2.167 → 1.830 | 1.963 → 1.720 | 1.888 → 1.714 |
  | 11 | 2.501 → 2.096 | 2.244 → 1.950 | 2.217 → 2.039 |

- **Off resonance (3.9625 MHz)** it falls by much less: L = 13, 1.621 → 1.556 (W0), 1.360 → 1.290 (W5), 1.368 → 1.292 (W10).
- **Window 150:** the tail ratio on resonance is 0.11–0.60 lower than with the 200 window, which is the matched-window echo of E101. For example, at L = 13, W = 0 it goes 2.057 → 1.742.
- **The same f built from the tail ratio** (not asked for; derived the same way) at L = 13: 0.03, 0.09, 0.14, 0.29, 0.52, 0.76, 0.91, 0.98, 0.99, 1 (W0); 0.05, 0.10, 0.15, 0.33, 0.58, 0.76, 0.86, 0.94, 0.97, 1 (W5); −0.05, 0.01, 0.11, 0.29, 0.62, 0.83, 0.89, 0.95, 1.01, 1 (W10).
  - Half the fall happens by t_w ≈ 6 µs and 90 % by about 25 µs, at every W.

## Tables (on resonance, 4.0 MHz; off-resonance R in the last column, window 200)

"n.u." = not usable. f(t_w) is from R only. Errors are jackknife over the 10 seeds.

**L = 11, W = 0** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | NaN | beyond+n.u. | 571.3 ± 606.1 | beyond | NaN | 2.501 ± 0.228 | 1.977 ± 0.150 | 256.6 / 161.1 |
| 0.390625 | NaN | beyond+n.u. | 503.0 ± 730.4 | beyond | NaN | 2.523 ± 0.256 | 1.947 ± 0.149 | 237.0 / 146.2 |
| 0.78125 | NaN | beyond+n.u. | 472.2 ± 500.5 | beyond | NaN | 2.503 ± 0.243 | 1.910 ± 0.132 | 224.3 / 142.3 |
| 1.5625 | NaN | beyond+n.u. | 465.7 ± 680.8 | beyond | NaN | 2.444 ± 0.214 | 1.885 ± 0.134 | 221.9 / 136.7 |
| 3.125 | NaN | beyond+n.u. | 416.1 ± 445.6 | beyond | NaN | 2.340 ± 0.206 | 1.825 ± 0.119 | 212.4 / 131.2 |
| 6.25 | NaN | beyond+n.u. | 383.4 ± 481.3 | beyond | NaN | 2.260 ± 0.201 | 1.743 ± 0.103 | 204.0 / 126.6 |
| 12.5 | NaN | beyond+n.u. | 333.1 ± 304.5 | beyond | NaN | 2.150 ± 0.168 | 1.701 ± 0.097 | 191.3 / 115.8 |
| 25 | NaN | beyond+n.u. | 331.6 ± 295.8 | beyond | NaN | 2.079 ± 0.141 | 1.658 ± 0.090 | 188.3 / 116.0 |
| 50 | NaN | beyond+n.u. | 335.4 ± 291.9 | beyond | NaN | 2.086 ± 0.151 | 1.642 ± 0.087 | 189.7 / 114.0 |
| 100 | NaN | beyond+n.u. | 325.1 ± 288.3 | beyond | NaN | 2.097 ± 0.159 | 1.660 ± 0.091 | 183.9 / 112.9 |
| 200 | NaN | beyond+n.u. | 343.7 ± 304.7 | beyond | NaN | 2.096 ± 0.150 | 1.672 ± 0.091 | 191.1 / 116.2 |

**L = 11, W = 5** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 2.244 ± 0.200 | 1.789 ± 0.104 | 17.5 / 13.3 |
| 0.390625 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 2.220 ± 0.200 | 1.702 ± 0.087 | 15.7 / 11.7 |
| 0.78125 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 2.196 ± 0.195 | 1.695 ± 0.086 | 14.6 / 11.3 |
| 1.5625 | NaN | beyond+n.u. | 77.4 ± 84.3 | beyond | NaN | 2.133 ± 0.191 | 1.650 ± 0.080 | 14.2 / 10.4 |
| 3.125 | NaN | beyond+n.u. | 71.5 ± 114.6 | beyond | NaN | 2.095 ± 0.189 | 1.630 ± 0.079 | 13.2 / 10.0 |
| 6.25 | NaN | beyond+n.u. | 62.0 ± 118.4 | beyond | NaN | 2.006 ± 0.152 | 1.583 ± 0.077 | 12.7 / 9.3 |
| 12.5 | NaN | beyond+n.u. | 55.8 ± 118.8 | beyond | NaN | 1.965 ± 0.159 | 1.554 ± 0.067 | 11.8 / 8.8 |
| 25 | NaN | beyond+n.u. | 54.5 ± 116.5 | beyond | NaN | 1.957 ± 0.172 | 1.541 ± 0.069 | 12.0 / 9.1 |
| 50 | NaN | beyond+n.u. | 53.9 ± 104.0 | beyond | NaN | 1.931 ± 0.158 | 1.536 ± 0.071 | 12.2 / 8.8 |
| 100 | NaN | beyond+n.u. | 52.3 ± 112.6 | beyond | NaN | 1.917 ± 0.149 | 1.524 ± 0.066 | 11.3 / 8.2 |
| 200 | NaN | beyond+n.u. | 55.7 ± 118.0 | beyond | NaN | 1.950 ± 0.164 | 1.546 ± 0.071 | 12.2 / 8.8 |

**L = 11, W = 10** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.217 ± 0.198 | 1.784 ± 0.101 | NaN / NaN |
| 0.390625 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.307 ± 0.232 | 1.709 ± 0.091 | NaN / NaN |
| 0.78125 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.251 ± 0.211 | 1.667 ± 0.084 | NaN / NaN |
| 1.5625 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.197 ± 0.182 | 1.661 ± 0.073 | NaN / NaN |
| 3.125 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.190 ± 0.215 | 1.647 ± 0.087 | NaN / NaN |
| 6.25 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.119 ± 0.186 | 1.605 ± 0.085 | NaN / NaN |
| 12.5 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.070 ± 0.163 | 1.577 ± 0.074 | NaN / NaN |
| 25 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.076 ± 0.173 | 1.567 ± 0.076 | NaN / NaN |
| 50 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.078 ± 0.181 | 1.610 ± 0.086 | NaN / NaN |
| 100 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.033 ± 0.165 | 1.571 ± 0.078 | NaN / NaN |
| 200 | NaN | beyond+n.u. | NaN | n.u. | NaN | 2.039 ± 0.175 | 1.577 ± 0.077 | NaN / NaN |

**L = 12, W = 0** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | 486.3 ± 403.2 | beyond | 154.7 ± 94.6 | beyond | 0.00 ± 0.00 | 2.167 ± 0.116 | 1.983 ± 0.111 | 39.7 / 38.1 |
| 0.390625 | 402.4 ± 313.6 | beyond | 122.4 ± 67.6 | beyond | 0.21 ± 0.09 | 2.150 ± 0.115 | 1.921 ± 0.113 | 37.7 / 36.0 |
| 0.78125 | 356.7 ± 276.7 | beyond | 111.6 ± 62.4 | beyond | 0.33 ± 0.09 | 2.134 ± 0.116 | 1.910 ± 0.113 | 36.6 / 35.2 |
| 1.5625 | 330.3 ± 243.0 | beyond | 107.9 ± 56.8 | beyond | 0.39 ± 0.10 | 2.103 ± 0.113 | 1.909 ± 0.112 | 35.2 / 33.5 |
| 3.125 | 237.5 ± 167.8 | beyond | 83.1 ± 42.4 | beyond | 0.63 ± 0.10 | 2.047 ± 0.117 | 1.848 ± 0.114 | 32.6 / 31.4 |
| 6.25 | 161.4 ± 117.3 | beyond | 62.7 ± 33.5 | beyond | 0.82 ± 0.05 | 1.944 ± 0.118 | 1.773 ± 0.114 | 29.8 / 28.7 |
| 12.5 | 115.0 ± 90.2 | beyond | 49.7 ± 28.9 | beyond | 0.93 ± 0.02 | 1.872 ± 0.111 | 1.724 ± 0.107 | 27.7 / 26.9 |
| 25 | 95.3 ± 74.3 | beyond | 42.8 ± 25.0 | beyond | 0.98 ± 0.01 | 1.844 ± 0.110 | 1.688 ± 0.106 | 26.9 / 26.3 |
| 50 | 86.0 ± 65.2 | beyond | 39.3 ± 22.2 | beyond | 1.01 ± 0.01 | 1.817 ± 0.111 | 1.673 ± 0.104 | 26.4 / 24.9 |
| 100 | 82.5 ± 65.3 | beyond | 37.8 ± 22.6 | beyond | 1.02 ± 0.01 | 1.811 ± 0.114 | 1.660 ± 0.107 | 25.8 / 25.1 |
| 200 | 88.7 ± 65.7 | beyond | 40.6 ± 22.4 | beyond | 1.00 ± 0.00 | 1.830 ± 0.104 | 1.680 ± 0.103 | 26.1 / 25.0 |

**L = 12, W = 5** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | 380.6 ± 486.7 | beyond | 206.0 ± 149.0 | beyond | 0.00 ± 0.00 | 1.963 ± 0.085 | 1.702 ± 0.049 | 28.4 / 27.5 |
| 0.390625 | 343.2 ± 279.5 | beyond | 141.3 ± 94.9 | beyond | 0.15 | 1.972 ± 0.089 | 1.652 ± 0.050 | 25.3 / 22.9 |
| 0.78125 | 331.2 ± 274.1 | beyond | 126.1 ± 84.7 | beyond | 0.20 ± 0.30 | 1.937 ± 0.095 | 1.630 ± 0.051 | 23.4 / 22.4 |
| 1.5625 | 319.6 ± 246.5 | beyond | 120.4 ± 77.1 | beyond | 0.24 ± 0.33 | 1.898 ± 0.087 | 1.623 ± 0.053 | 22.4 / 20.8 |
| 3.125 | 289.8 ± 184.1 | beyond | 91.9 ± 57.3 | beyond | 0.36 ± 0.42 | 1.855 ± 0.091 | 1.575 ± 0.056 | 20.1 / 18.4 |
| 6.25 | 233.6 ± 130.1 | beyond | 64.7 ± 38.3 | beyond | 0.59 ± 0.39 | 1.801 ± 0.091 | 1.524 ± 0.053 | 17.8 / 16.4 |
| 12.5 | 162.6 ± 95.4 | beyond | 50.0 ± 28.7 | beyond | 0.87 ± 0.15 | 1.751 ± 0.092 | 1.493 ± 0.048 | 17.0 / 15.8 |
| 25 | 145.5 ± 95.7 | beyond | 46.1 ± 26.0 | beyond | 0.94 ± 0.12 | 1.733 ± 0.092 | 1.479 ± 0.047 | 16.0 / 15.0 |
| 50 | 132.9 ± 90.8 | beyond | 43.8 ± 24.6 | beyond | 0.99 ± 0.03 | 1.711 ± 0.085 | 1.475 ± 0.049 | 16.0 / 15.0 |
| 100 | 122.7 ± 83.0 | beyond | 40.3 ± 22.2 | beyond | 1.03 ± 0.08 | 1.705 ± 0.083 | 1.465 ± 0.048 | 14.7 / 13.9 |
| 200 | 129.9 ± 90.5 | beyond | 41.9 ± 23.5 | beyond | 1.00 ± 0.00 | 1.720 ± 0.085 | 1.470 ± 0.048 | 15.0 / 14.3 |

**L = 12, W = 10** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.888 ± 0.090 | 1.611 ± 0.046 | 1.0 / NaN |
| 0.390625 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.904 ± 0.107 | 1.541 ± 0.044 | 1.0 / NaN |
| 0.78125 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.907 ± 0.112 | 1.532 ± 0.041 | 1.0 / NaN |
| 1.5625 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.894 ± 0.112 | 1.530 ± 0.046 | 1.0 / NaN |
| 3.125 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.818 ± 0.104 | 1.492 ± 0.046 | 1.0 / NaN |
| 6.25 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.794 ± 0.104 | 1.474 ± 0.045 | 1.0 / NaN |
| 12.5 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.769 ± 0.092 | 1.455 ± 0.040 | 1.0 / NaN |
| 25 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.735 ± 0.090 | 1.440 ± 0.042 | 1.0 / NaN |
| 50 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.755 ± 0.094 | 1.455 ± 0.041 | 1.0 / NaN |
| 100 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.718 ± 0.091 | 1.430 ± 0.039 | 1.0 / NaN |
| 200 | NaN | beyond+n.u. | NaN | beyond+n.u. | NaN | 1.714 ± 0.084 | 1.440 ± 0.040 | 1.0 / NaN |

**L = 13, W = 0** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | 46.8 ± 26.5 | beyond | 28.0 ± 13.5 | beyond | 0.00 ± 0.00 | 2.232 ± 0.159 | 2.057 ± 0.158 | 13.0 / 12.3 |
| 0.390625 | 43.3 ± 24.2 | beyond | 25.8 ± 12.3 | beyond | 0.12 ± 0.04 | 2.221 ± 0.159 | 2.025 ± 0.157 | 12.6 / 12.0 |
| 0.78125 | 41.0 ± 22.7 | beyond | 24.4 ± 11.4 | beyond | 0.20 ± 0.05 | 2.196 ± 0.154 | 2.002 ± 0.152 | 12.4 / 11.7 |
| 1.5625 | 39.9 ± 21.7 | beyond | 24.1 ± 11.2 | beyond | 0.24 ± 0.07 | 2.181 ± 0.152 | 1.996 ± 0.150 | 12.2 / 11.5 |
| 3.125 | 34.8 ± 18.5 | beyond | 21.6 ± 9.8 | beyond | 0.42 ± 0.06 | 2.121 ± 0.150 | 1.956 ± 0.149 | 11.7 / 11.2 |
| 6.25 | 28.0 ± 14.9 | beyond | 18.3 ± 8.4 | beyond | 0.65 ± 0.05 | 2.035 ± 0.153 | 1.888 ± 0.148 | 11.2 / 10.7 |
| 12.5 | 22.4 ± 12.1 | beyond | 15.4 ± 7.2 | beyond | 0.84 ± 0.03 | 1.945 ± 0.151 | 1.821 ± 0.145 | 10.7 / 10.3 |
| 25 | 19.3 ± 10.8 | beyond | 13.5 ± 6.7 | beyond | 0.95 ± 0.02 | 1.888 ± 0.155 | 1.766 ± 0.150 | 10.5 / 9.9 |
| 50 | 18.1 ± 10.3 | beyond | 12.9 ± 6.4 | beyond | 0.99 ± 0.01 | 1.863 ± 0.152 | 1.748 ± 0.149 | 10.3 / 9.7 |
| 100 | 18.3 ± 10.4 | beyond | 13.0 ± 6.5 | beyond | 0.98 ± 0.01 | 1.859 ± 0.153 | 1.747 ± 0.150 | 10.2 / 9.7 |
| 200 | 17.9 ± 10.0 | beyond | 12.7 ± 6.3 | beyond | 1.00 ± 0.00 | 1.855 ± 0.154 | 1.742 ± 0.148 | 10.1 / 9.6 |

**L = 13, W = 5** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | 53.0 ± 33.5 | beyond | 28.2 ± 13.6 | beyond | 0.00 ± 0.00 | 1.882 ± 0.062 | 1.705 ± 0.048 | 8.7 / 9.1 |
| 0.390625 | 44.9 ± 29.0 | beyond | 23.7 ± 11.4 | beyond | 0.22 ± 0.09 | 1.868 ± 0.059 | 1.673 ± 0.045 | 8.0 / 8.5 |
| 0.78125 | 41.9 ± 26.8 | beyond | 22.2 ± 10.4 | beyond | 0.30 ± 0.08 | 1.855 ± 0.057 | 1.651 ± 0.043 | 7.9 / 8.3 |
| 1.5625 | 40.0 ± 25.4 | beyond | 21.8 ± 10.3 | beyond | 0.35 ± 0.11 | 1.840 ± 0.060 | 1.645 ± 0.046 | 7.7 / 8.0 |
| 3.125 | 32.8 ± 20.1 | beyond | 18.4 ± 8.4 | beyond | 0.54 ± 0.10 | 1.789 ± 0.060 | 1.605 ± 0.046 | 7.2 / 7.5 |
| 6.25 | 25.3 ± 14.5 | beyond | 15.0 ± 6.4 | beyond | 0.74 ± 0.05 | 1.722 ± 0.061 | 1.553 ± 0.044 | 6.7 / 7.0 |
| 12.5 | 20.2 ± 11.0 | beyond | 12.5 ± 5.2 | beyond | 0.88 ± 0.02 | 1.670 ± 0.060 | 1.505 ± 0.044 | 6.3 / 6.6 |
| 25 | 18.2 ± 9.6 | beyond | 11.4 ± 4.6 | beyond | 0.94 ± 0.01 | 1.642 ± 0.057 | 1.489 ± 0.040 | 6.1 / 6.4 |
| 50 | 16.8 ± 8.6 | beyond | 10.8 ± 4.2 | beyond | 0.97 ± 0.01 | 1.620 ± 0.053 | 1.472 ± 0.038 | 5.8 / 6.3 |
| 100 | 16.2 ± 8.4 | beyond | 10.3 ± 4.0 | beyond | 0.99 ± 0.00 | 1.611 ± 0.055 | 1.467 ± 0.039 | 5.6 / 6.0 |
| 200 | 15.8 ± 8.1 | beyond | 10.2 ± 4.0 | beyond | 1.00 ± 0.00 | 1.604 ± 0.053 | 1.458 ± 0.038 | 5.7 / 6.0 |

**L = 13, W = 10** (drive 4.0 MHz)

| t_w (µs) | R, 200 µs | flags | R, cut 150 µs | flags | f(t_w), 200 | κ+/κ−, 200 | κ+/κ−, 150 | R off (3.9625 / 4.0375), 200 |
|---|---|---|---|---|---|---|---|---|
| 0 | 49.9 ± 131.2 | beyond | 72.0 ± 177.9 | beyond | 0.00 | 1.939 ± 0.045 | 1.658 ± 0.031 | 11.2 / 8.3 |
| 0.390625 | 44.9 ± 116.1 | beyond | 63.6 ± 155.3 | beyond | 0.24 | 1.950 ± 0.049 | 1.623 ± 0.032 | 10.5 / 7.8 |
| 0.78125 | 44.0 ± 113.9 | beyond | 61.8 ± 151.6 | beyond | 0.28 | 1.937 ± 0.046 | 1.599 ± 0.034 | 10.6 / 8.0 |
| 1.5625 | 42.5 ± 117.5 | beyond | 61.1 ± 149.5 | beyond | 0.35 | 1.917 ± 0.046 | 1.596 ± 0.038 | 10.1 / 7.6 |
| 3.125 | 39.0 ± 108.7 | beyond | 56.4 ± 139.3 | beyond | 0.51 | 1.877 ± 0.049 | 1.568 ± 0.037 | 9.7 / 7.3 |
| 6.25 | 34.7 ± 97.6 | beyond | 50.4 ± 124.8 | beyond | 0.72 | 1.808 ± 0.050 | 1.529 ± 0.035 | 9.3 / 6.9 |
| 12.5 | 31.6 ± 89.3 | beyond | 46.7 ± 100.3 | beyond | 0.86 | 1.763 ± 0.045 | 1.498 ± 0.032 | 8.9 / 6.7 |
| 25 | 30.1 ± 85.6 | beyond | 44.4 ± 91.7 | beyond | 0.93 | 1.750 ± 0.047 | 1.488 ± 0.031 | 8.8 / 6.5 |
| 50 | 29.4 ± 84.0 | beyond | 43.1 ± 88.7 | beyond | 0.97 | 1.737 ± 0.047 | 1.478 ± 0.029 | 8.7 / 6.5 |
| 100 | 29.0 ± 82.7 | beyond | 43.1 ± 86.1 | beyond | 0.99 | 1.724 ± 0.048 | 1.471 ± 0.030 | 8.5 / 6.3 |
| 200 | 28.7 ± 81.9 | beyond | 42.6 ± 84.2 | beyond | 1.00 | 1.726 ± 0.046 | 1.470 ± 0.031 | 8.3 / 6.3 |

## Comparison with row E111p

- **Order of events.**
  - Table committed in `e55482e` (16:33:14); DM-repo analysis code in `90e6188` (16:33:14).
  - Row E111p opened at 16:33:18 (`date`), read from `bff6a3c:autoresearch/results.tsv` (committed 15:59:20). Only that row was printed.
  - Row E109p was not opened. f(t_w) is the definition given in the task: [R(0) − R(t_w)]/[R(0) − R(200)].
- **Inputs.** All items are evaluated at L = 13, window 200, on resonance, with ratio_of_means.
  - At W = 10 every R rests on two "beyond" fits with T− at the 1e6 bound, and the jackknife of f is undefined (NaN), so the W = 10 values carry no error.

| Item | Prediction | W = 0 | W = 10 | Verdict |
|---|---|---|---|---|
| (a) | f(0.39) ≤ 0.15 | 0.121 ± 0.042 | 0.235 | holds at W0, **fails at W10** |
| (b) | 0.20 ≤ f(3.125) ≤ 0.45 | 0.416 ± 0.064 | 0.514 | holds at W0, **fails at W10** |
| (c) | 0.65 ≤ f(12.5) ≤ 0.90 | 0.843 ± 0.033 | 0.864 | holds |
| (d) | f(25) ≥ 0.85 | 0.952 ± 0.019 | 0.933 | holds |
| (e) | [R(200)−1]/[R(0)−1] at W10 exceeds W0 by ≥ 0.10 | 0.368 ± 0.071 | 0.567 | holds (difference 0.199) |
| (f) | wing R at no wait exceeds its zero-wait reference by > 2 errors | see below | see below | **fails** under either reading |
| (g) | T− flagged "beyond" at W10, zero wait, on resonance | (T− 7420 µs, beyond; T+ ok) | beyond, T− = 1e6 (bound) | holds (guess) |

- **Item (f) is ambiguous.** Both readings fail:
  - (i) Wing R at zero wait against wing R at t_w = 200: 13.05 ± 8.21 vs 10.14 (0.35 errors) and 12.28 ± 8.26 vs 9.61 (0.32) at W0; 11.2 ± 38.8 vs 8.3 (0.08) and 8.3 ± 30.2 vs 6.3 (0.07) at W10.
  - (ii) On-resonance R against wing R at zero wait: 1.22 and 1.24 combined errors (W0), 0.28 and 0.31 (W10).
- **Verdict.** E111p is **wrong**: (a) and (b) fail at W = 10, and (f) fails at both W. (a)–(e) hold at W = 0, and (g) holds.
  - The W = 10 failures rest on R values that are extrapolations from fits at the parameter bound.
  - The fit-free tail ratio at L = 13, W = 10 would give f = −0.05, 0.29, 0.83, 0.89 at t_w = 0.39, 3.125, 12.5, 25. That would satisfy (a)–(d), but it is not the quantity the row names.
