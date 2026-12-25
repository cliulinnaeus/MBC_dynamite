# E094 — how the probe's kept level moves with size, L = 9 to 13 (exact density matrix)

Numerics (density matrix), 2026-12-24. Code: `MBC_density_matrix` commit `2cbe3d5` (`tools/autoresearch_E094.py`).
It runs E092's job unchanged, with only the wait list (0, 100 µs, ∞) and the output directory set per worker.
A figure-only fix (y label) is in `85fd780`. Data: `MBC_density_matrix/data/hole_split/E094/` (local); L = 13 is
read from E092's files. Printed output: `E094_density_matrix_output.txt`.

**Run time** (from `date`, commit stamps and the run log):
- Task started 18:34:14; runner committed 18:34:20.
- One L = 12 job alone: 10.4 s (18:34:20–18:34:31).
- L = 9, 10, 11, 12, the other 79 jobs, four at once: 18:34:36–18:35:59, 83 s.
- Report: 18:36:01.
- All four sizes ran (L = 10 included). No hard stop was needed.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the
comparison, a later commit.

## Setup and checks

- Same as E092: one 200 µs cycle at 4.0 MHz, NV from −X, bath 1/2ⁿ, non-selective. Then the NV is detached and
  the bath evolves alone.
- Probe at t_w = 0, 100 µs and ∞: NV in ±X, drives 3.75, 4.0, 4.25 MHz.
  - K = κ₊/κ₋, with κ = −ln[x(200)/x(4)]/196.
  - Narrow excess = K(4.0) − [K(3.75) + K(4.25)]/2.
  - Share = excess(t_w)/excess(0).
- **Pooled** = x averaged over the seeds, then κ.
- **Errors:** jackknife over the ten seeds (delete one, re-pool), paired across W for the difference.
- A seed's share is **undefined** where its zero-wait excess is below 0.02 or negative.
- **Checks:** tr ρ_B = 1 to 4.4e-16; bath energy constant over t_w to 5.0e-16. L = 13 is E092's data, whose X(0)
  matched E037 to 2e-16.

## Results

**Share kept at t_w = ∞, ten seeds pooled, ± jackknife:**

| L | W = 0 | W = 10 | W 10 − W 0 (paired) | weak five, W 0 / W 10 | without undefined seeds, W 0 / W 10 (n) |
|---|---|---|---|---|---|
| 9 | 0.740 ± 0.076 | 1.059 ± 0.140 | 0.319 ± 0.138 | 0.706 / 0.980 | 0.745 (8) / 0.974 (9) |
| 10 | 0.617 ± 0.058 | 0.924 ± 0.041 | 0.307 ± 0.085 | 0.671 / 0.877 | 0.638 (9) / 0.904 (8) |
| 11 | 0.612 ± 0.075 | 0.837 ± 0.030 | 0.225 ± 0.060 | 0.644 / 0.856 | 0.612 (10) / 0.838 (8) |
| 12 | 0.531 ± 0.046 | 0.797 ± 0.036 | 0.266 ± 0.043 | 0.558 / 0.823 | 0.531 (10) / 0.797 (10) |
| 13 | 0.508 ± 0.056 | 0.727 ± 0.032 | 0.218 ± 0.056 | 0.525 / 0.770 | 0.513 (9) / 0.727 (10) |
| 17 (E090, dynamite, 100 µs) | 0.44 ± 0.09 | 0.60 ± 0.05 | 0.16 | | |

**100 µs against ∞** (ten seeds; share at 100 µs, and 100 µs − ∞):

| L | W = 0 | W = 10 |
|---|---|---|
| 9 | 0.664 (−0.077) | 1.135 (+0.076) |
| 10 | 0.595 (−0.023) | 0.894 (−0.031) |
| 11 | 0.625 (+0.013) | 0.830 (−0.007) |
| 12 | 0.524 (−0.008) | 0.784 (−0.012) |
| 13 | 0.503 (−0.006) | 0.737 (+0.010) |

- **The probe's kept level falls with size at both W.**
  - W = 0: 0.74 → 0.51 from L = 9 to 13.
  - W = 10: 1.06 → 0.73.
  - The weak five fall alike (0.71 → 0.53 and 0.98 → 0.77).
  - The L = 17 values (0.44, 0.60) lie below L = 13 at both W, which is where a continued fall would put them.
- **The difference W 10 − W 0 shrinks slowly:** 0.32 ± 0.14, 0.31 ± 0.09, 0.23 ± 0.06, 0.27 ± 0.04, 0.22 ± 0.06.
  From L = 11 it is 0.22–0.27, against 0.16 at L = 17. It stays positive at every size, by 2.3σ at L = 9 and by
  3.6σ or more from L = 10.
- **100 µs equals ∞ from L = 10 on**, within 0.031 (and within 0.013 from L = 11). At L = 9 they differ by 0.08 at
  both W, about one jackknife error.
- **Undefined per-seed shares** (zero-wait excess < 0.02 or negative): 9 of the 100 jobs.
  - W = 0: 311 at L = 9 and 10, 314 at L = 9, 313 at L = 13.
  - W = 10: 309 at L = 10 and 11, 311 at L = 10, 314 at L = 9 and 11.
  - Leaving them out moves the pooled share by at most 0.09 (W = 10, L = 9), and by at most 0.03 from L = 10.
- **Per-seed shares above 1** occur where the zero-wait excess is small: 313 at W = 10 at every L (1.07–4.6), and
  a few L = 9 seeds. Pooling x before forming κ keeps them from dominating the pooled numbers.
- **Spectral X(∞)/X(0)** (ten seeds) is 0.07–0.45 at W = 0 and 0.18–0.53 at W = 10, with no monotone trend in L. It
  is noisy because ΣX(0) is small at some sizes.

**Dominant P1 of L = 17** (Theorist's E080, couplings × 16/n):
- 313's enters at L = 13.
- 316's enters at L = 16 and 318's at L = 17, so neither is present at any size here.
- 309, 311 and 312 are smooth.
- The pooled W = 10 share shows no jump at L = 13 (0.80 → 0.73, a step of −0.07, against −0.09 from 10 to 11 and −0.04 from 11 to 12). At L = 13, 313's
  zero-wait excess at W = 10 drops to 0.137 (1.77 at L = 12), so 313 carries little weight in the pooled excess
  there. At W = 0 its share is undefined at L = 13.

## Figure

`autoresearch/figures/E094_level_vs_L.png`: share kept at t_w = ∞ against L = 9–13. Ten seeds pooled with jackknife
error bars (thick), the weak five as thin lines, and E090's L = 17 values at 100 µs as open diamonds. W = 0 is navy
and W = 10 crimson.

## Comparison with E094p (dispatcher)

**Prediction first opened at 18:37:02** (by `date`). That was after the table commit `7984195` (18:36:48) and its fix
`688a1ca` (18:37:02). Prediction: `results.tsv` row E094p and `queue.md` row E094 (commit `d12f570`), for L = 9, 11,
12, 13. L = 10 was run in addition.

| line | predicted | found | verdict |
|---|---|---|---|
| (a) W 10 above W 0 at every size, by 0.12–0.35 | 0.12–0.35 | 0.319, 0.225, 0.266, 0.218 (L = 9, 11, 12, 13); L = 10 0.307 | holds |
| (b) L = 13 the lowest share, or within 0.05 of it, at both W | as stated | lowest at both W (0.508, 0.727) | holds |
| (c) the difference at L = 13 not the smallest by more than 0.05 | as stated | it is the smallest (0.218), by 0.007 below L = 11's 0.225 | holds, barely |

All three lines hold, so the prediction stands.

**What the lines do not show:**
- **The difference does drift down:** 0.32 (L = 9) to 0.22 (L = 13), and 0.16 at L = 17 in dynamite. The step is
  within the jackknife errors (0.14 at L = 9, about 0.05 from L = 11). (c) holds because L = 11 and 13 are
  nearly equal, not because the difference is flat.
- From L = 11 the difference is 0.22–0.27 with errors of 0.04–0.06, so flat within errors over L = 11–13. Whether
  it shrinks toward L = 17's 0.16 cannot be told from these sizes.
