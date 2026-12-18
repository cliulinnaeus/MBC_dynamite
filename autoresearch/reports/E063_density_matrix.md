# E063 — NV–P1 coupling scaled in the cycle: does the far-coherence share stay? (exact, L = 12)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `1ed8995`
(`tools/autoresearch_E063.py`; runner, statistic, checks and decision lines frozen before the run; E037 functions
unchanged). Data: `MBC_density_matrix/data/hole_split/E063.pkl` (local). Printed output:
`E063_density_matrix_output.txt`.

**Run time** (times from `date`):
- Task received 16:49:19. Four jobs timed at once 16:50:10–16:50:35: 23.6 s wall, so 20 jobs would take about
  2 min.
- Runner commit 16:50:39; run 129 s (16:50:39–16:52:49); report 16:52:52.

## Setup

- Spec: E062 section 3. Only change from E037: every J₀ᵢ is multiplied by λ in the full H of the cycle. The
  read-out field B of the spectrum is unscaled (its scale cancels in R).
- L = 12, seeds 309–318, W = 0 and 10, T = 20 and 200 µs, λ = 1, 1/2, …, 1/32: 240 points.
- X(0) = X_pop + X_in (gap < 2π/T) + X_mid (1–10 windows) + X_far (> 10 windows). The parts add up to 1.2e-14.
- c(λ) = ΣX_far/ΣX(0) over the seeds with X(0) > 0 at that λ. Population and in-window shares likewise.
  "Fixed" = the same sums over the seeds usable at every λ of the cell.
- r = c(1/32)/c(1).
- Validity, or the cell is void: ΣX(0) at 1/32 over ΣX(0) at 1/16 (fixed list) in [0.2375, 0.2625];
  |c(1/16) − c(1/32)| ≤ 0.05.

## Results

| cell | c(1) | c(1/2) | c(1/4) | c(1/8) | c(1/16) | c(1/32) | **r** | r fixed | X0(1/32)/X0(1/16) | \|c(1/16)−c(1/32)\| | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W 0, T 20 | 0.519 | 0.286 | 0.161 | 0.054 | 0.010 | 0.001 | 0.002 | −0.039 | 0.441 FAIL | 0.009 ok | **void** |
| W 0, T 200 | 0.545 | 0.476 | 0.351 | 0.052 | −0.013 | −0.040 | −0.073 | −0.063 | 0.510 FAIL | 0.027 ok | **void** |
| W 10, T 20 | 0.577 | 0.498 | 0.270 | 0.055 | −0.028 | −0.046 | −0.079 | −0.339 | 0.251 ok | 0.018 ok | valid: "finite burn, second order" **wrong** |
| W 10, T 200 | 0.625 | 0.563 | 0.349 | 0.108 | 0.031 | −0.030 | −0.048 | −0.062 | 0.499 FAIL | 0.061 FAIL | **void** |

Population share (pooled) from λ = 1 to 1/32:
- W 0, T 20: 0.57 → 0.94
- W 0, T 200: 0.40 → 1.03
- W 10, T 20: 0.47 → 1.00
- W 10, T 200: 0.35 → 1.01

In-window share: 0.01–0.17 at every λ; at most 0.08 except W 0, T 20 at λ = 1/4 (0.17).

**Usable seeds change with λ** (full lists in the printed output):
- W 0, T 20: 8–9 per λ, 6 usable at every λ (309, 310, 311, 315, 316, 317).
- W 0, T 200: 7 at λ = 1, then 10; fixed list of 7.
- W 10, T 20: 7–10, fixed list of 6 (309, 310, 312, 315, 316, 317).
- W 10, T 200: 8 at λ = 1, then 10; fixed list of 8.

On the fixed lists c falls the same way: 0.36 → −0.01, 0.55 → −0.03, 0.54 → −0.18, 0.62 → −0.04.

**Why three cells are void.** X(0) does not fall as λ² between 1/16 and 1/32. It falls by about 2 per halving
(ratio 0.44–0.51), so the burn is not yet in the second-order regime at λ = 1/32 there. Only W 10, T 20 reaches
it (0.251). A burned line with matrix element B_nm and burn T is perturbative only when λ|B_nm|T ≪ 1. At
T = 200 µs that needs λ well below 1/32.

**What all four cells show, void or not:** the far share falls steadily as the coupling is scaled down, from
0.52–0.62 at λ = 1 to ≤ 0.11 at λ = 1/8 and to |c| ≤ 0.05 at 1/32. In step, the population share rises from
0.35–0.57 to 0.94–1.03. In the one valid cell, r = −0.08.

## Figure

`autoresearch/figures/E063_far_share_vs_lambda.png`: c(λ), population share and in-window share against λ (log),
one panel per (W, T); thin lines are the far share per seed with X(0) > 0.

## Comparison with E062 section 3 (Theorist)

Written after the table was committed (`aefc372`, 16:53:26). Spec and prediction: `E062_theorist.md` section 3
(commit a4dd63e).

| E062 statement | found | verdict |
|---|---|---|
| Wrong-if "strong coupling": r ≥ 0.8 | r = −0.08 (valid cell); −0.07, 0.00, −0.05 (void cells) | not met: "strong coupling" stands |
| Wrong-if "finite burn, second order": r ≤ 0.5 | met in the valid cell (W 10, T 20) | **"finite burn" is wrong** there |
| Derived check: X(0) ∝ λ² by λ = 1/16 | holds only at W 10, T 20 (0.251); 0.44–0.51 elsewhere | the second-order regime is not reached at λ = 1/32 at T = 200 µs, or at W 0, T 20 |
| Consequence 3: in second order the shares do not depend on λ | where the curves flatten (1/16 → 1/32), the shares are flat: population ≈ 1, far ≈ 0 | holds, with the second-order far share ≈ 0 |
| Consequence 2: second-order far coherences exist, about 1/40 of the moved population at T = 20 | far share at λ = 1/32 between −0.05 and 0.00 | consistent with a small second-order part; not resolved from 0 |
| Guess: r < 0.5 at T = 200 µs | trend agrees (c 0.55, 0.62 → ≈ 0), but both T = 200 cells are void | not scored |
| Guess: r > 0.5 at T = 20 µs, W = 10 | r = −0.08 | **wrong** |

**Reading.** The far coherences of K15 need the strong NV–P1 coupling. Scaled down, the burned slice becomes
population: share 0.94–1.03 at λ = 1/32, with in-window coherence ≤ 0.08 except one point. That is E036's
weak-coupling picture. At the real coupling, about half of X(0) is far coherence. This holds at both W and
both T.

**What does not fit:**
- The λ² check fails in three of the four cells. There the decision is void by the rule, even though the trend is
  the same as in the valid cell.
- The usable seed list changes with λ in every cell, by up to 3 seeds. On the fixed lists c falls the same way,
  but r_fixed at W 10, T 20 is −0.34: the far share turns negative, not zero, in a few seeds at small λ
  (thin lines below 0).
