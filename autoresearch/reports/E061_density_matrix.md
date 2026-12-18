# E061 — chain without read-out at L = 12: bath energy given up per cycle (exact density matrix)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `953e4e3`
(`tools/autoresearch_E061.py`; runner, definitions and statistics frozen before the run). Data:
`MBC_density_matrix/data/chain_energy/E061.pkl` (local). Printed output: `E061_density_matrix_output.txt`.

**Run time.** Task started 16:30. I timed four chains at once before freezing: 38.6 s for 10 cycles and 39.9 s for 2,
so set-up dominates. On that basis I included T = 200 µs. Run 663 s (16:34–16:45), with a hard stop set at 22 min.
Table committed 16:46:10 (`335c4e7`). The first launch used `timeout`, which macOS lacks; it ran nothing and cost 1 min.

## Setup

- Non-selective chain: ρ(0) = |−X⟩⟨−X| ⊗ 1/2¹¹. Each cycle: full H, drive at ω_c = 4 MHz, for T; then trace out the
  NV and reset it to |−X⟩. L = 12, seeds 309–318, W = 0 and 10, T = 20, 50 µs and the control 200 µs,
  m = 1…100. Exact, sector by sector in the P1 S_z.
- dE(m) = change of ⟨H_P1⟩ (P1–P1 plus onsite) over cycle m. The two terms are also recorded apart.
  p₊(m) = probability of +X at the end of cycle m (NV polarisation lost). step(m) = ‖ρ_B(m) − ρ_B(m−1)‖_F.
- r10 = dE(10)/dE(1), r100 = dE(100)/dE(1); usable where dE(1) < 0. Pooled ratio = Σ_seeds dE(m) / Σ_seeds dE(1).
  cum100 = E(100) − E(0).

## Checks

max |tr ρ_B − 1| = 6.4e-14 over all cycles. ρ_B after cycle 1 equals the E037 cooling code exactly (0.0;
309, W = 10, T = 20).

## Results

All 60 chains are usable (dE(1) < 0 everywhere).

| T (µs) | W | median dE(1) (MHz) | median r10 | median r100 | pooled m = 10 | pooled m = 100 | median cum100 (MHz) | r10(W0) > r10(W10) |
|---|---|---|---|---|---|---|---|---|
| 20 | 0 | −0.348 | 0.399 | 0.100 | 0.248 | 0.038 | −5.70 | **4 of 10** |
| 20 | 10 | −0.281 | 0.364 | 0.131 | 0.377 | 0.101 | −5.81 | |
| 50 | 0 | −0.479 | 0.327 | 0.046 | 0.214 | 0.029 | −6.13 | **5 of 10** |
| 50 | 10 | −0.325 | 0.351 | 0.121 | 0.355 | 0.091 | −6.42 | |
| 200 | 0 | −0.538 | 0.266 | 0.034 | 0.198 | 0.025 | −6.55 | **3 of 10** |
| 200 | 10 | −0.350 | 0.313 | 0.109 | 0.349 | 0.089 | −6.82 | |

- **r10 does not separate W = 0 from W = 10.** The paired count is 4, 5 and 3 of 10. The medians differ by ≤ 0.05
  at every T.
- **At m = 100 they differ, and the difference is carried by three seeds.** At W = 0, seeds 311, 314 and 316 stop
  giving energy: r100 is 1e-4 to 2e-3 at every T. Their NV keeps losing polarisation (p₊(100) = 0.28–0.30 in 311
  and 314, 0.10 in 316), yet the bath energy barely moves. The other seven W = 0 seeds look like W = 10
  (r100 0.01–0.18).
  - After the fact, not a fixed statistic: r100(W0) < r100(W10) in 9 of 10 seeds at each T.
  - The pooled ratio at m = 100 is 2.5–3.5× lower at W = 0.
- **The cumulative energy after 100 cycles is the same at both W**: −5.7 vs −5.8 MHz at T = 20, −6.6 vs
  −6.8 at T = 200 µs.
- **Energy terms at W = 10:** in most seeds the onsite term carries most of dE(1). The P1–P1 term is small or of
  either sign: dE1_pp is positive in 309, 315 and 316, and +0.001 in 310 (T = 20).
- **The T = 200 µs control behaves like T = 20 and 50 µs.** The r10 count is 3 of 10, and the r10 medians are within 0.14
  of those at the shorter T.

## Figure

`autoresearch/figures/E061_energy_per_cycle.png`: |dE(m)|/|dE(1)| against m, log-log, one panel per T, W = 0 navy,
W = 10 crimson, thin lines per seed and the median thick. The three W = 0 seeds that stop are the three steep thin
navy curves.

## Comparison with the dispatcher's prediction (E061p)

Written after the table was committed (`335c4e7`; two typed statements corrected in `7a5da06`, no number
changed). Prediction: `results.tsv` row E061p.

| line | predicted | found | verdict |
|---|---|---|---|
| r10(W0) > r10(W10), T = 20 µs | ≥ 7 of 10 | 4 of 10 (5 at T = 50, 3 at T = 200) | **fails** |
| median r10 W0 / W10, T = 20 µs | ≥ 1.5 | 0.399 / 0.364 = 1.10 (0.93 at T = 50, 0.85 at T = 200) | **fails** |
| wrong if < 7 of 10 or medians within a factor 1.5 | — | both met | **wrong**: r10 does not separate W at L = 12 |

**What does not fit the picture behind the prediction (W = 0 refills, so it keeps giving energy longer):**
- At m = 100 the order is reversed. W = 0 gives up less, not more: r100(W0) < r100(W10) in 9 of 10 seeds at each
  T, and the pooled ratio is 2.5–3.5× lower. This is after the fact, not a fixed statistic.
- The reversal is carried by three W = 0 seeds (311, 314, 316), whose bath gives less than 3 % of dE(1) per cycle by
  m = 30 (T = 20 µs) while the NV keeps losing polarisation (p₊ ≈ 0.3 in 311 and 314). Their bath is still not near the
  ground state. A trapped (dark) bath state at W = 0 would explain it, plausibly from the spin-flip symmetry of
  H_P1 at W = 0, but I have not tested this.
- The cumulative energy after 100 cycles is the same at both W, within 0.1–0.3 MHz of −6 MHz.
- The T = 200 µs control does not stand apart from T = 20 and 50 µs.
