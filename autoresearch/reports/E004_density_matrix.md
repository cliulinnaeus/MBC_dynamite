# E004 · density matrix · figures for D2–D5 and X1, and four readings

Date 2026-12-16. Tier A: analysis of existing data, no runs, no source change.

## Question

Do the figures show what D1 to D5 and X1 claim? Plus the dispatcher's four readings (i)–(iv).

## Prediction on file

The owner's own numbers in D1–D5 and X1 (findings.md as of the E004 task).

## Method

- Script: `MBC_density_matrix/tools/autoresearch_E004.py` (commit in that repo, see reply). Run:
  `cd MBC_density_matrix && ~/anaconda3/envs/py312/bin/python tools/autoresearch_E004.py` (≈ 45 s; profile
  cache in `data/autoresearch_E004/`). It writes all five figures and prints every number below.
- Data: `data/echo_Tscan_L7/` (615 chains, 41 periods × 5 seeds × W 0/5/10, 1000 resets),
  `data/echo_Tscan_L10_m1000/` (105 chains, 21 periods × 5 seeds, W = 10, 1000 resets),
  `data/echo_Tscan_L7_fine/` (0.02 μs), `data/grid_echo_L7/`, `data/grid_echo_L10/` (T = 200 μs),
  `data/xval_L12_R*.csv` + `../MBC_dynamite_gpu/processed_results/xval_dm/` (read only).
- Read-outs as in the echo notebook (`tools/echo_analysis.ridge_stack`): NV energy with a 20 μs running mean
  removed, averaged over reset periods at t = T + d. "Sharp" = single 0.2 μs sample at d = 0; "broad" = average
  over ±1 μs. D4 uses raw values (nothing removed): value at d = 0 minus the level 1–3 μs away.
- Errors: standard error over the 5 seeds (ddof = 1).

## Figures

| file | shows |
|---|---|
| `figures/D2_sharp_vs_resets.png` | top: sharp part vs m + 1 for L = 7 (W = 0, 5, 10) and L = 10 (W = 10), every seed thin, mean ± sem, median; bottom: the per-seed profiles at m = 1000 it is read from, d = 0 marked |
| `figures/D3_broad_vs_resets.png` | same for the ±1 μs read-out; bottom row at m = 10 (the maximum), ±15 μs |
| `figures/D4_energy_per_term.png` | L = 10, W = 10: sharp part of NV, NV–P1, P1–P1, P1 onsite, total vs m, per seed and mean; bottom: raw curves at m = 1000 |
| `figures/D5_step_norm.png` | step norm vs cycle, 30 chains (T = 200), log-log, dashed fits over the last decade, slopes in the legend |
| `figures/X1_zscores_L12.png` | histogram of 3125 z against the unit normal (log y); total-energy block-mean z vs cycle, per seed and mean |

All five rendered and looked at.

## Results

### D2 — sharp part (single sample at t = T, kHz), per seed

| L, W | m | 309 | 310 | 311 | 312 | 313 | mean ± sem | median |
|---|---|---|---|---|---|---|---|---|
| 7, 10 | 1 | −1.4 | −0.8 | −42.3 | −0.6 | −18.1 | −12.7 ± 8.1 | −1.4 |
| 7, 10 | 10 | −4.0 | −3.8 | −88.0 | −32.9 | −49.4 | −35.6 ± 15.7 | −32.9 |
| 7, 10 | 100 | −5.2 | −7.1 | −140.3 | −54.8 | −64.0 | −54.3 ± 24.6 | −54.8 |
| 7, 10 | 1000 | −8.0 | −8.8 | −157.8 | −50.8 | −73.9 | −59.9 ± 27.5 | −50.8 |
| 10, 10 | 1 | −3.2 | −9.5 | −16.7 | +1.4 | −6.9 | −7.0 ± 3.0 | −6.9 |
| 10, 10 | 10 | −6.3 | −19.2 | −58.8 | −10.5 | −46.7 | −28.3 ± 10.4 | −19.2 |
| 10, 10 | 100 | −7.8 | −24.0 | −93.3 | −27.1 | −90.6 | −48.5 ± 18.0 | −27.1 |
| 10, 10 | 300 | −8.5 | −29.8 | −106.7 | −28.3 | −107.6 | −56.2 ± 21.2 | −29.8 |
| 10, 10 | 1000 | −9.0 | −41.6 | −119.5 | −26.5 | −118.7 | −63.1 ± 23.4 | −41.6 |

Figure matches the numbers. **Corrections to D2:**
- "Sign 5 of 5" is true but misleading at m = 1, L = 7: three seeds are −0.6 to −1.4 kHz, i.e. nothing. The
  m = 1 sharp part is two seeds (311, 313). At L = 10, m = 1 it is 4 of 5 (312 is +1.4).
- Seed-to-seed spread is 20× (−8 to −158 kHz at L = 7, m = 1000). Mean and median differ by up to 2× at
  L = 10 (−63 vs −42). Two seeds (311 and 313) carry the mean at both sizes; 309 stays below 10 kHz
  everywhere.
- "Still growing at L = 10": grows from 300 to 1000 in 4 of 5 seeds (312 shrinks slightly), so the trend is
  real per seed, not only in the mean; the size of the step (+12 %) is inside the seed spread.

### D3 — broad part (±1 μs, kHz)

Figure matches D3's numbers (W = 10: L = 7 −4.6 ± 1.1, −2.8 ± 1.1, −1.4 ± 1.4 at m = 100, 300, 1000; L = 10
−7.5 ± 1.9, −3.5 ± 1.2, −1.1 ± 2.2 at m = 10, 100, 1000). The bottom row shows a dip a few μs wide at d = 0 in
every W = 5, 10 seed and in the mean; at W = 0 it is a weak dip in a noisy background (m = 10).

### D4 — energy per term, L = 10, W = 10 (sharp part, kHz)

Numbers confirmed (m = 1000: NV −62.1, NV–P1 +57.2, P1–P1 +1.4, onsite +3.5, total 0.0). Per seed, NV–P1 is the
largest compensating term in **all 5 seeds** at m = 1000. At m = 10 it is not: in 310 and 311 the onsite term
takes more (+8.8, +29.3) than NV–P1 (+1.5, +18.4). The bath terms change sign between seeds (onsite +25.6 in
311, −9.6 in 313 at m = 1000), so their small means are cancellation, not absence. Total is 0 to 0.05 kHz.

### D5 — step norm

Confirmed: last step norm 1.8e-7 to 1.0e-4; median late slope −1.22 (range −0.65 to −3.21); below 1e-6 in 4 of
30 (L = 7 W = 0 seed 311; L = 10 W = 0 seeds 311, 312; L = 10 W = 5 seed 311). Caveat seen in the figure: several
chains bend downward over the last decade (strongest at W = 0), so "power law" is a local description; those
chains may be approaching a fixed point faster than the fitted slope says.

### X1 — L = 12 z-scores

Confirmed: 3125 points, max |z| = 3.74, 4 above 3σ (8.4 expected for independent points). Total-energy
block-mean z: +0.03, +0.47, +0.54, +0.55, +0.63 over cycles 1–5.

**Not in the claim before, visible in the figure:** the whole z distribution is shifted, mean +0.20, sd 0.93.
Cycle 1 (no reset, weight ≡ 1): +0.02; cycles 2–5: +0.21 to +0.28. By observable: NV −0.14, NV–P1 +0.15,
P1–P1 ZZ +0.18, flip-flop +0.28, onsite +0.27, total +0.44. So the one-sided offset flagged for the total
energy is present in the bath observables too, at about +0.2 sem, and only in the weighted (post-reset)
cycles. Its significance cannot be judged from this data: all points of a seed share the same 100 initial
states (block means of 21 points scatter with sd 0.82, not the 0.22 of independent points), so a KS test
(p ~ 1e-51) is not meaningful. Suggested wording for X1: "agree within about 0.2–0.4 sem, with a one-sided
offset of that size in the reset cycles, unresolved (same 100 initial states; the weighted estimator is the
suspect)."

## Answers to the four readings

**(i) W = 0 vs W = 10, sharp part.** L = 7, m = 100: W = 0 −64.8 ± 23.0, W = 5 −59.5 ± 24.4, W = 10
−54.3 ± 24.6 (m = 1000: −67.5, −64.5, −59.9). Mean ordering as the dispatcher reads it, but not resolved:
paired by seed, W0 − W10 = −11, −15, +25, +8, −60 → −10.5 ± 14.2 kHz; medians reverse the order (−46.5,
−40.1, −54.8). Right conclusion: **the sharp part does not need disorder** (W = 0: 5/5 seeds negative from
m = 1), and no W dependence is resolved. L = 10 has no period scan at W = 0, 5. The single-period grid (one T
per chain, bath structure ≈ 20 kHz rms) gives m = 100: W = 0 −35.7 ± 16.8 (4/5 negative), W = 5 −42.9 ± 18.9,
W = 10 −40.7 ± 14.0; m = 1000: −30.4 ± 19.3, −39.9 ± 27.8, −36.3 ± 22.2. Same answer: present at W = 0, no W
dependence resolved.

**(ii) One seed dominating.** Per-seed tables above (D2) and here for D1 (broad, W = 10):

| L | m | 309 | 310 | 311 | 312 | 313 | mean ± sem | median |
|---|---|---|---|---|---|---|---|---|
| 7 | 1 | −1.5 | −1.4 | −5.5 | −13.1 | −3.3 | −5.0 ± 2.2 | −3.3 |
| 7 | 10 | −3.5 | −3.1 | −7.8 | −15.0 | −5.5 | −7.0 ± 2.2 | −5.5 |
| 10 | 1 | −2.0 | −10.7 | −4.6 | −2.8 | −3.3 | −4.7 ± 1.6 | −3.3 |
| 10 | 10 | −3.5 | −13.4 | −8.6 | −3.6 | −8.5 | −7.5 ± 1.9 | −8.5 |

Broad part (D1): all 5 seeds negative at both sizes; the largest seed is 312 at L = 7 and 310 at L = 10, but
the median is 50–110 % of the mean, so no single seed makes it. Sharp part (D2): **two** seeds, 311 and 313,
dominate at both sizes (not 310 at L = 10); medians are −1.4 (L = 7, m = 1) and −27 to −42 kHz (L = 10,
m ≥ 100). Report the median next to the mean for D2.

**(iii) m = 1 dip against the m = 0 background (fine scan, L = 7, W = 10, 8 μs running mean removed).**
m = 0: mean of seeds at d = 0 −5.0 ± 7.6; for |d| > 1 μs the mean has rms 4.7 kHz, range −7.8 to +12.2.
m = 1: −14.0 ± 11.9 at d = 0, three times the background rms of the mean, but per seed −0, −1, −56, +10, −23:
seed 311 alone. Seed 311 already reads −33 at d = 0 with m = 0 (its own structure; its rms away from d = 0 is
17 kHz), so its m = 1 excess is about −23 kHz. **The sharp dip at m = 1 is not established at L = 7.** The m = 1
evidence for D1 is the broad read-out (−5.0 ± 2.2, all 5 seeds negative, off-ridge rms 1.0 kHz) and the
L = 10 scan (broad −4.7 ± 1.6, 5/5; sharp −7.0 ± 3.0, 4/5). The sharp part becomes clear from m ≈ 10
(−33.9 ± 18.2 in the fine scan, 5/5 seeds negative, background 5.5 kHz).

**(iv) "Broad part already gone at W = 0".** The dispatcher is right. L = 7, W = 0: −3.2 ± 1.8 (m = 1),
−4.1 ± 1.6 (3), −3.9 ± 1.1 (5), −3.4 ± 0.9 (10), −2.2 ± 1.2 (30), −0.3 ± 1.9 (100), +1.1 ± 2.3 (1000).
Wording: "At W = 0 the broad part appears like at W = 5 and 10 but smaller (peak −4.1 ± 1.6 at m = 3, against
−6.0 and −7.1), and fades first: gone within errors by m = 100, while W = 5 and 10 still show −2.7 ± 1.4 and
−4.6 ± 1.1 there."

## Verdict

**Supports** D3, D4, D5 and X1 as numbers; **corrections** to D1/D2 wording: the sharp part at m = 1 is not
established at L = 7 (one seed, partly its own background), and the sharp part is carried by two of five seeds
(report the median). X1 gains a caveat: +0.2 sem one-sided offset across the bath observables in the reset
cycles. (i): sharp part present at W = 0; no W dependence resolved at either L. (iv): wording fixed as above.

## Caveats

- Five Hamiltonians; all errors are seed spreads. The figures stay owner-only (no cross-code check of the
  echo).
- L = 10 has a period scan only at W = 10; W-dependence at L = 10 comes from single-period chains.
- D3/D2 figures replace the copies the dispatcher took from `MBC_density_matrix/analysis/figures/`; the
  originals there are untouched.

## Next

- Tier A, ~10 min: period scan at L = 7 with more seeds (e.g. 10 new seeds × 21 periods × W = 10, 100 resets) to
  turn "two seeds carry the sharp part" into a distribution. Needs realization export for new seeds (local).
- Tier B: L = 10 period scan at W = 0, 5 (cluster), to answer (i) at L = 10.
