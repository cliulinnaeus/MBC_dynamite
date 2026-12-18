# E076 — click persistence at L = 13 on all ten seeds; L = 14 timed, not run (exact density matrix)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `bf9e848` (`tools/autoresearch_E076.py`).
It calls E071's job and summary unchanged (`autoresearch_E071.sized_job`, `autoresearch_E071.summary`); only the
output file, the L = 13 merge, the L = 14 timing and the figure are new. Data: `MBC_density_matrix/data/chain_clicks/
E076_N12.pkl` (local; E071's files untouched). Printed output: `E076_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 18:03:46; runner committed 18:04:39.
- L = 13, eight jobs, four at a time: 18:04:42–18:11:43, wall 420 s (209–211 s per job).
- L = 14 timing: 18:11:46–18:14:52. Report: 18:14:57.

## Setup

Same as E071:
- T = 200 µs, 4.0 MHz drive, non-selective chain from the maximally mixed bath.
- Click correlation at m = 10, lags 1–4; P = C(4; 10)/C(1; 10).
- W = 0 and 10.
- New: L = 13 (12 P1) on seeds 315–318. With E071's 309–314, all ten seeds now exist at L = 8, 10, 12, 13.

**Checks** (as E065): mixture identity p₊a + p₋b = p₊(m + l) to 2.8e-17; branch weights p₊ + p₋ = 1 to 1.8e-14.
The six-seed W = 10 medians reproduce E071's 0.84, 0.84, 0.75, 0.69.

## Results

**All ten seeds per size** (every seed usable: C(1; 10) > 0 everywhere):

| L | med P, W 0 | med P, W 10 | gap G | seeds with P(W 10) > P(W 0) | med C(1; 10), W 0 | W 10 |
|---|---|---|---|---|---|---|
| 8 | 0.640 | 0.859 | 0.219 | 10/10 | 0.072 | 0.116 |
| 10 | 0.575 | 0.841 | 0.266 | 10/10 | 0.058 | 0.105 |
| 12 | 0.447 | 0.765 | 0.318 | 10/10 | 0.042 | 0.087 |
| **13** | **0.339** | **0.679** | **0.340** | **9/10** | **0.046** | **0.076** |

At L = 13 the exception is 314: P = 0.759 at W 0 and 0.733 at W 10.

**By seed group** (median P, W 0 / W 10, and G):

| L | E071 six (309–314) | G | new four (315–318) | G |
|---|---|---|---|---|
| 8 | 0.633 / 0.839 | 0.206 | 0.704 / 0.935 | 0.231 |
| 10 | 0.586 / 0.843 | 0.256 | 0.467 / 0.830 | 0.363 |
| 12 | 0.494 / 0.749 | 0.255 | 0.412 / 0.789 | 0.378 |
| 13 | 0.445 / 0.690 | 0.246 | 0.300 / 0.661 | 0.360 |

- **P falls with L at both W, and faster from L = 12 to 13** in the ten-seed medians: W 10 0.765 → 0.679, W 0
  0.447 → 0.339. In the six seeds of E071 the fall from 12 to 13 is smaller (0.749 → 0.690 at W 10).
- **The gap does not close.** With ten seeds it grows: 0.22, 0.27, 0.32, 0.34. On E071's six it is flat from L = 10
  (0.26, 0.26, 0.25). The four new seeds have the larger gap (0.36–0.38 from L = 10).
- At L = 13 W = 0 falls faster than W = 10. The ratio of the medians, W 10 / W 0, goes 1.34, 1.46, 1.71, 2.00.
- The spread at L = 13 is wide: P at W 10 is 0.49–0.81, at W 0 0.18–0.76.
- **C(1; 10) also falls with L at W 10**: 0.116 → 0.076. At W 0 it is flat from L = 12 (0.042, 0.046).

**L = 14: timed, not run.** Four partial jobs (313 and 312, both W) were run at once:
- Build (eigh of every sector block): 62–64 s.
- One cycle of the chain: 24.2 s.
- A full job is 180 branch units (60 cycles' worth): **about 1515 s (25 min) per job, four at once.** This is
  extrapolated; the energies are not counted.
- At 18:14:52, 11 min of the 30 were used and 19 were left. One round of 25 min does not fit, so L = 14 was not run.

Per-seed values at L = 13 (p₊, C(1–4; 10), P, N3) are in the output file.

## Figure

`autoresearch/figures/E076_persistence_L13_L14.png`: E071's left panel with ten seeds at every size. Thin lines are
single seeds; thick lines are the medians of ten. There are no L = 14 points.

## Comparison with E076p (dispatcher)

(After this table is committed.)
