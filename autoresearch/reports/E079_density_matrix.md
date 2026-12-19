# E079 — lag-2 over lag-1 click correlation at the first read-out, R = C(2; 1)/C(1; 1), against L (exact density matrix)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `584f034` (`tools/autoresearch_E079.py`).
The L = 14 jobs are E077's job (E071 job) with `autoresearch_E065.M_LIST = (1,)`. A figure-only fix after the run is
in `ab4398c`: the y range, the unusable point drawn at the edge with its value, and the legend placement; the
statistics are unchanged. Data: L = 8, 10, 13 from `E071_N{7,9,12}.pkl`, L = 12 from `E065_T200.pkl`, L = 14 from
`E079_N13.pkl` (new, local). Printed output: `E079_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 18:57:40; runner committed 18:58:46.
- Timing of one L = 14 job (build + 2 cycles), 18:58:47–19:00:03: build 40.4 s, cycle 17.8 s. The round was
  estimated at 394 s with four at once.
- L = 14 round: 19:00:06–19:07:04, 417 s (415–417 s per job). Report 19:07:11.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the comparison,
a later commit.

## Setup and checks

- T = 200 µs, 4.0 MHz drive, NV reset to −X, bath maximally mixed at the start.
- C(l; 1) = P(+ at read-out 1 + l | + at 1) − P(+ at 1 + l | − at 1). R = C(2; 1)/C(1; 1).
- R is unusable if C(1; 1) < 0.01.
- L = 14 checks (as E065): mixture identity to 5.6e-17; branch weights to 4.4e-16.

## Results

| W | seed | L = 8 | 10 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|
| **10** | **312** | 0.764 | 0.811 | 0.826 | 0.775 | **0.683** |
| | C(1; 1), C(2; 1) | 0.053, 0.041 | 0.084, 0.068 | 0.069, 0.057 | 0.049, 0.038 | 0.039, 0.027 |
| **10** | **313** | 0.914 | 0.867 | 0.920 | 0.999 | **0.957** |
| | C(1; 1), C(2; 1) | 0.153, 0.140 | 0.177, 0.154 | 0.166, 0.153 | 0.217, 0.217 | 0.203, 0.195 |
| 0 | 312 | 0.452 | 0.232 | 0.336 | −0.114 | −1.91, **unusable** (C(1; 1) = 0.0035) |
| | C(1; 1), C(2; 1) | 0.043, 0.019 | 0.0105, 0.0024 | 0.019, 0.006 | 0.014, −0.002 | 0.0035, −0.0067 |
| 0 | 313 | 0.934 | 0.753 | 0.850 | 0.948 | 0.932 |
| | C(1; 1), C(2; 1) | 0.096, 0.090 | 0.126, 0.095 | 0.109, 0.092 | 0.111, 0.105 | 0.089, 0.083 |

**Straight line through R at L = 10, 12, 13, 14 (W = 10), at L = 17:**

| seed | slope per spin | R(17), fit | rms residual of the fit | R(17), E070 (dynamite) | fit − E070 |
|---|---|---|---|---|---|
| 312 | −0.029 | **0.635** | 0.035 | 0.57 ± 0.03 | +0.065 |
| 313 | +0.028 | **1.067** | 0.026 | 0.95 ± 0.03 | +0.117 |

- **312, W = 10:** R falls from L = 12 on (0.826, 0.775, 0.683), by 0.05 and then 0.09 per spin. The line through
  10–14 gives 0.635 at L = 17, 0.065 above E070's 0.57; that is about 2 errors of E070, and twice the fit's rms
  residual. Continuing the last step (−0.09 per spin) would reach 0.57 by L = 15 or 16. The direction is right; the
  line from 10 is too shallow, because R rises from 10 to 12.
- **313, W = 10:** the points are not on a line (0.867, 0.920, 0.999, 0.957). The line goes above 1 at L = 17, but
  **the L = 14 value itself, 0.957, is within 0.007 of E070's 0.95**, and so is L = 13 (0.999, within 2 errors).
- **313 changes at L = 13.** p₊(1) jumps from about 0.3 (0.29 at W = 10, 0.31 at W = 0) to 0.48–0.49 and stays there at L = 14. E070's 313 has
  461 + outcomes in 1000 at reset 1, about 0.46. So from L = 13 on, the 313 cluster has the NV tilt of the L = 17
  system; below L = 13 it does not. This is a hypothesis: a strongly coupled P1 enters as the 12th spin, which I have
  not checked from the couplings. A straight line through L = 10 and 12 mixes the two regimes and is not a sound
  extrapolation for 313.
- **312: p₊(1) at L = 14 is 0.117 against E070's 138/1000 = 0.138.** C(1; 1) is 0.039 against 0.0326, and C(2; 1)
  0.027 against 0.0185. The L = 14 values are 20–45 % above L = 17 and still falling with L.
- **313: C(1; 1) at L = 14 is 0.203 against 0.1375 at L = 17, and C(2; 1) 0.195 against 0.131.** Both are about
  48 % higher, while their ratio agrees. The amplitude does not converge by L = 14; the ratio does.
- **W = 0:** 313 is between 0.75 and 0.95 (0.93 at L = 14). 312's R falls through 0 at L = 13 and is unusable at L = 14, because C(1; 1) =
  0.0035 and C(2; 1) is negative. E070 has W = 0 only in the sweep, which has one reset, so there is no lag 2 at
  L = 17 to compare.

## Conditions: this chain against E070's traj_conv (L = 17)

From E070's report and the traj_conv configs (`sim_configs/traj_conv/`):

| condition | E079 (exact, L ≤ 14) | E070 traj_conv (L = 17) | same? |
|---|---|---|---|
| cycle length | 200 µs | 200 µs (`total_time: 200.0`, dt 2) | yes |
| drive | Ω = 2√2, 4.0 MHz | `Omega: 2.828…`, 4.0 MHz | yes |
| NV start and reset state | −X | `NV_state: "-X"`, reset to −X | yes |
| which read-out | read-out 1 = end of cycle 1; lag 2 = end of cycle 3 | reset 1 → end of cycle 3 | yes |
| bath start | maximally mixed (exact) | 1000 Haar pure states (500 init seeds × 2 init-seed sets) | same in expectation; E070's error is from this sampling |
| outcomes | exact branch weights | sampled, legacy draws (offset 0 at reset 1, 30000 at reset 2); about 14 % fewer + than Σp | E070 found C_adj = C to 1e-4, so the draw bias does not move C |
| C estimator | exact conditional probability | class means of P₂ = (1 + E_NV/(Ω/√2))/2 at the end of the next cycle | the same quantity in expectation |
| system | first n P1 of the same seed's L = 17 draw, in a box at 100 ppm for n spins | 16 P1 at 100 ppm, `dimer_cutoff_ratio: 1.33`, `truncate_ensemble: null` | **not the same cluster**: the small-L systems are not the L = 17 system with spins removed. I did not check whether the `prunning` block changes the L = 17 Hamiltonian. |
| W | first n onsite fields of the same stream | W = 10 | same family |

**No condition makes the comparison unsound.** The cycle, drive, read-out index and estimator all match. What limits
it is the system, not the conditions:
- The small-L clusters are rescaled draws, so a straight line in L is a guess about how the cluster family converges.
- For 313 that family changes regime at L = 13.

## Figure

`autoresearch/figures/E079_lag2_ratio_vs_L.png`: R against L = 8–14 for 312 (circles) and 313 (squares). W = 10 is
crimson and W = 0 navy. The dashed lines are the fits from L = 10 extended to L = 17, and the grey stars with error
bars are E070's L = 17 values. The unusable point (312, W = 0, L = 14) is drawn open at the lower edge, with its
value written beside it.

## Comparison with E079p (dispatcher)

**Prediction first opened at 19:08:25** (by `date`). That was after the table commit `a5ab334` (19:08:08) and its
fix `cc5fed1` (19:08:23). Prediction: `results.tsv` row E079p and `queue.md` row E079 (commit `b893f80`).

| line | predicted | found | verdict |
|---|---|---|---|
| (a) 313: R(L = 14) ≥ 0.85 | ≥ 0.85 | 0.957 | holds |
| (b) 312: R(L = 14) in 0.62–0.80 and below R(L = 12) | 0.62–0.80, < 0.826 | 0.683 | holds |
| (c) 312: line through L = 10–14 at L = 17 | 0.42–0.72 | 0.635 | holds |

All three lines hold, so the prediction stands.

**Not in the prediction:**
- **The m = 1 ratios are close to the m = 10 ratios the prediction was built on.** 313 differs by 0.03 or less at every L (to the two decimals of the m = 10 values).
  312 is 0.02–0.06 lower at m = 1 (0.811, 0.826, 0.775, 0.683 against 0.86, 0.85, 0.81, 0.74 at L = 10–14).
- **313's line goes past E070 (1.07 against 0.95).** The single L = 14 point matches E070 better than any
  extrapolation does. The jump in p₊ at L = 13 points to a change of cluster, not a trend.
- **The amplitudes C(1; 1) and C(2; 1) at L = 14 are 20–50 % above L = 17 in both seeds**; only the ratio is close.
  An extrapolation of R says nothing about whether C itself has converged.
