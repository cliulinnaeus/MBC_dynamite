# E025 — the reset echo at drives ω = 3, 4, 5 and 8 MHz (exact density matrix, L = 7)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `f60eafc`
(`tools/autoresearch_E025.py`, `tools/autoresearch_E025_report.py`), unchanged since the thresholds were fixed
(2026-12-16). Data: `MBC_density_matrix/data/echo_drive_L7/E025.pkl` (local, not in git). Full printed output:
`autoresearch/reports/E025_density_matrix_output.txt`.

## Setup

- L = 7 (NV + 6 P1), seeds 309–323 (15), W = 10 MHz (main) and W = 0, m = 100 resets, 41 reset periods
  T = 120, 124, …, 280 µs, drives ω = √2 Ω = 3, 4, 5, 8 MHz: 4920 runs.
- numpy chain with the E023 map (state after a reset = |−X⟩⟨−X| ⊗ bath). Curves at 0.05 µs, ±20 µs around t = T.
- Read-out as in D2, E008, E017: NV energy minus its 20 µs running mean, one sample at t = T, using every fourth
  point (0.2 µs); mean over the 41 periods. Error = scatter over periods / √41.
- "+X part" = P₊ΔE₊ and "−X part" = P₋ΔE₋ of the last reset outcome; their sum is the recorded echo S.
  "cs" = control-subtracted (m = 0 curve removed). "D" = outcome difference ΔE₊ − ΔE₋.

## Checks (all pass)

| check | worst deviation |
|---|---|
| P₊-weighted outcomes = non-selective curve, 4920 runs | 9.8e-15 MHz |
| 4 MHz recomputed = E017 data | 2.6e-11 MHz |
| C++ code (`build_local/main -Omega`), 9 cases at ω = 3, 5, 8 | ≤ 2.6e-11 MHz |
| read-out at 0.2 µs vs 0.05 µs | ≤ 0.49 kHz (W = 10), ≤ 1.76 kHz (W = 0) |

## Results, W = 10 MHz

Seed means (kHz), number of seeds with a negative value in brackets:

| ω (MHz) | S, all 15 | S, 309–313 | cs, all 15 | +X part | −X part | broad (±1 µs) |
|---|---|---|---|---|---|---|
| 3 | −40.1 (15/15) | −56.9 | −37.7 (15/15) | +41.0 (0/15) | −81.0 (15/15) | −3.5 |
| 4 | −43.6 (15/15) | −54.3 | −43.9 (15/15) | +38.2 (1/15) | −81.8 (15/15) | −5.6 |
| 5 | −42.7 (15/15) | −50.7 | −44.6 (15/15) | +38.7 (0/15) | −81.4 (15/15) | −4.7 |
| 8 | −53.7 (15/15) | −75.3 | −54.2 (15/15) | +30.8 (1/15) | −84.5 (15/15) | −2.5 |

Ratio of the 309–313 seed mean to its 4 MHz value: S 1.05 ± 0.13 (3 MHz), 0.93 ± 0.17 (5 MHz), 1.39 ± 0.21 (8 MHz);
cs 1.00 ± 0.10, 1.09 ± 0.17, 1.54 ± 0.21. Static tilt amplitude ratio ⟨A⟩: 0.91, 1.05, 1.07.

Where the echo sits: deepest point of the period-mean profile within half an oscillation of T lies within 0.1 µs of
T for 12/15 (3 MHz), 13/15 (4), 13/15 (5), 13/15 (8) seeds. Misses: 314, 322, 323 at 3 MHz; 310, 318 at 4 MHz;
317, 322 at 5 and 8 MHz (offsets 0.15–0.65 µs; all have |S| ≤ 70 kHz, most ≤ 15 kHz). Seeds 309–313: 20/20
except 310 at 4 MHz (−0.2 µs). At 4 MHz itself 2 seeds miss, so this is the floor of the criterion.

Change from 4 to 8 MHz, strong seeds (311, 320) vs weak seeds (309, 310, 314, 315, 316):

| quantity | R_strong | R_weak | Q = R_strong / R_weak | 68 % | 95 % | tilt model Q |
|---|---|---|---|---|---|---|
| S | 1.53 ± 0.27 | 0.47 ± 0.10 | 3.26 | 2.50–4.30 | 1.94–5.69 | 2.51 |
| cs | 1.60 ± 0.22 | 0.54 ± 0.10 | 2.93 | 2.36–3.66 | 1.90–4.63 | 2.53 |
| D | 1.30 ± 0.04 | 0.57 ± 0.01 | 2.28 | 2.19–2.37 | 2.11–2.46 | 2.12 |

χ² over the 13 seeds with A ≥ 50 kHz (12 dof), S(ω) = c r S(4), r = A(ω)/A(4) ("tilt") vs r = 1 ("constant"):

| ω | S tilt / constant | cs tilt / constant | D tilt / constant |
|---|---|---|---|
| 3 | 11.5 / 9.3 | 21.2 / 22.1 | 40.1 / 142.7 |
| 5 | 12.2 / 16.3 | 14.3 / 25.1 | 12.5 / 64.8 |
| 8 | 51.7 / 79.9 | 96.1 / 153.3 | 90.0 / 512.1 |

Fast frequency near t = T (E008 estimator): on the +X outcome within 10 % of the tilt-model frequency
⟨s²ω_b⟩/⟨s²⟩/2π for 15, 15, 14, 14 of 15 seeds (3, 4, 5, 8 MHz); on the recorded curve 14, 12, 11, 13. Nearer to
ω/2π than to the model: +X 0, 0, 0, 1 seeds.

## Results, W = 0

| ω (MHz) | S, all 15 | S, 309–313 | cs, all 15 | +X part | −X part |
|---|---|---|---|---|---|
| 3 | −61.1 (15/15) | −64.7 | −60.7 (15/15) | +25.9 (0/15) | −87.0 (15/15) |
| 4 | −57.7 (15/15) | −64.8 | −60.4 (15/15) | +26.4 (1/15) | −84.1 (15/15) |
| 5 | −73.3 (15/15) | −85.0 | −72.1 (15/15) | +22.9 (0/15) | −96.2 (15/15) |
| 8 | −83.2 (15/15) | −114.9 | −86.0 (15/15) | +19.7 (1/15) | −102.9 (15/15) |

309–313 ratio to 4 MHz: S 1.00 ± 0.13, 1.31 ± 0.21, 1.77 ± 0.25 (model 0.91, 1.05, 1.07). At t = T within 0.1 µs:
12, 14, 15, 14 of 15. Q (4 → 8 MHz): S 4.99 (68 % 4.05–6.42, 95 % 3.25–8.13), cs 4.19, D 2.50 (2.22–2.82); model
2.53, 2.53, 2.13. R_strong = 2.17 ± 0.48 (model 1.42), R_weak = 0.44 ± 0.05 (0.56). χ² S tilt / constant: 11.3 / 14.1,
14.4 / 27.3, 46.5 / 106.2; D: 41.5 / 77.4, 32.2 / 92.4, 94.2 / 427.1. Frequency, +X within 10 %: 11, 13, 14, 14.

## What does not fit (seen before opening the predictions)

- At 8 MHz single seeds leave the tilt line by far more than their errors: W = 10, 313 2.77 ± 0.75 (model 1.03),
  317 2.73 ± 1.26 (0.72), 322 1.53 ± 0.38 (0.51); 315 0.09 ± 0.12 (0.57), 318 0.30 ± 0.11 (0.69). χ² ≈ 4/dof for S
  and ≈ 8/dof for cs and D. The tilt model orders the seeds but does not give the 8 MHz size seed by seed.
- At W = 0 the strong seeds grow more than the model: 320 2.52 ± 0.63 (1.51), 313 2.58 ± 0.50 (1.03); Q = 4.99
  lies above the model 2.53 at 95 %.
- Recorded-curve frequency misses where the −X part dominates the oscillation: 313 at 8 MHz (0.64 vs 1.63; +X 1.69),
  321 at W = 0 (0.45 vs 0.81–1.05 at 3–5 MHz, +X also 0.45). Seed 323 returns 0.30, the estimator's floor
  (oscillation too small).
- The −X part barely changes with ω (−81 → −85 kHz at W = 10) while P₊ falls ×3–5 from 3 to 8 MHz on the weak
  seeds; the +X part shrinks (+41 → +31). The recorded echo is the difference of the two.

## Figures

- `autoresearch/figures/E025_echo_vs_drive.png` — S and cs vs ω, every seed, W = 10, with the tilt and the
  "nearest P1 alone" lines from the recorded 4 MHz value.
- `autoresearch/figures/E025_change_at_8MHz.png` — 8/4 MHz ratio vs max|J₀ᵢ|, every seed, both W.
- `autoresearch/figures/E025_frequency.png` — measured vs predicted fast frequency, every seed.
- `autoresearch/figures/E025_profiles_recorded.png`, `E025_profiles_outcomes.png` — period-mean profiles ±3 µs.

## Comparison with the predictions on file

The table above was committed as `2f21cc9` before `E001_theorist.md` and `E018_theorist.md` were opened. The
thresholds used are the ones in the docstring of `tools/autoresearch_E025.py` (`f60eafc`).

### E001 part (b): echo off resonance, ω = 3 and 5 MHz, W = 10, seeds 309–313

| line | prediction | measured (W = 10) | verdict |
|---|---|---|---|
| P-b1 | echo present, negative, at t = T, at 3 and 5 MHz | 15/15 negative at every drive; 309–313 seed mean 105 % (3 MHz) and 93 % (5 MHz) of 4 MHz, limit 25 %; trough within 0.1 µs of T for 309–313 at 3 and 5 MHz | **holds** |
| P-b2 mean | seed mean 0.91 (3 MHz), 1.05 (5 MHz) of 4 MHz | S 1.05 ± 0.13, 0.93 ± 0.17; cs 1.00 ± 0.10, 1.09 ± 0.17 | **holds** within 1σ (not resolvable, as stated) |
| P-b2 per seed | 309, 310 grow at 3 MHz (1.22, 1.20); 311, 313 grow at 5 MHz (1.13, 1.06) | S: 309 1.33 ± 0.91, 310 1.72 ± 1.18; 311 0.70 ± 0.24, 313 1.38 ± 0.44. cs: 1.45 ± 0.46, 0.99 ± 0.49; 1.03 ± 0.26, 1.42 ± 0.34 | **not decided**: per-seed errors (0.2–1.2) are larger than the 20 % changes, as the Theorist warned. 311 at 5 MHz goes the wrong way in S (1.8σ from 1.13), not in cs |
| P-b2, outcome difference (secondary, not in E001) | E014 static ratios 1.21/0.84, 1.19/0.85, 1.05/0.93, 0.94/1.01, 0.87/1.08 | D 1.23/0.83, 1.20/0.87, 1.07/0.93, 1.12/0.99, 0.84/1.07 (errors 0.03–0.07) | direction right in 10/10, size within 2σ in 9/10 (313 at 3 MHz off) |
| P-b3 | fast frequency 0.53, 0.54, 0.67, 1.06, 1.49 (3 MHz) and 0.83, 0.84, 0.94, 1.26, 1.65 (5 MHz) cycles/µs, not ω/2π = 0.48, 0.80 | +X outcome: 0.55, 0.56, 0.68, 1.16, 1.37 and 0.84, 0.85, 0.93, 1.39, 1.64; 15/15 and 14/15 seeds within 10 %, none nearer ω/2π | **holds** (313 at 5 MHz 10.3 % off). On the recorded curve 311 and 313 miss at 5 MHz (1.31, 0.88), where the −X part carries the oscillation |
| P-b4 | broad part within 0.7–1.5 of 4 MHz (−4.6 ± 1.1) | −2.8 (0.60 ± 0.19) at 3 MHz, −3.8 (0.82 ± 0.20) at 5 MHz | **holds** at 5 MHz; 3 MHz just below the range, within 0.5σ |
| wrong if | below 25 %, moved from T, or frequency at ω/2π in every seed | none of the three | picture survives |

### E018 part 1: drive at 8 MHz separates "tilt amplitude" from "nearest P1 alone"

| line | prediction | measured | verdict |
|---|---|---|---|
| 311, 320 grow | A ratios 1.31, 1.51 | W = 10: 1.18 ± 0.30, 1.92 ± 0.48; W = 0: 1.75 ± 0.53, 2.52 ± 0.63 | **holds** for 320; 311 within 1σ of both 1.31 and 1 at W = 10 |
| 309, 310, 314, 315, 316 halve | 0.55–0.57 (314: 0.52) | W = 10: 0.27, 1.42 ± 0.84, 0.31, 0.09, 0.51; pooled R_weak 0.47 ± 0.10. W = 0: 0.29, 0.80, 0.28, 0.43, 0.28; pooled 0.44 ± 0.05 | **holds** pooled; 310 at W = 10 does not halve (1σ) |
| ratio of the two changes Q | 2.3–2.9 (tilt); 1 (nearest P1 alone). Pre-set: tilt if Q > 1.6, decisive if 1 is > 2 errors away | W = 10: Q = 3.26, 95 % 1.94–5.69. W = 0: 4.99, 95 % 3.25–8.13 | **tilt favoured, decisive at both W.** At W = 10 the predicted range lies inside the 68 % interval; at W = 0 Q is above it at 95 % |
| reversal of A with ω (falls ~1/ω for weak, rises for \|J₀ᵢ\|max > 2ω) | — | seen in S, cs and D (figure `E025_change_at_8MHz.png`) | **holds** |

### What does not fit

1. **Size per seed at 8 MHz.** The tilt line orders the seeds but misses single seeds by far more than their
   errors: χ² 52 (S), 96 (cs), 90 (D) for 12 dof at W = 10; 313 grows ×2.8 ± 0.8 against 1.03, 317 ×2.7 ± 1.3
   against 0.72, 322 ×1.5 ± 0.4 against 0.51; 315 drops to 0.09 ± 0.12 against 0.57. "Constant" is worse in
   every case (χ² 80, 153, 512).
2. **W = 0 strong seeds grow more than the tilt amplitude**: Q = 4.99 vs 2.3–2.9; 320 2.52 ± 0.63 vs 1.51,
   313 2.58 ± 0.50 vs 1.03. The static model has no W in it; E018's κ = 0.11 (W = 0) vs 0.08 (W = 10) is a
   different, ω-independent factor and cannot produce this.
3. **The −X part does not follow A.** It stays at −81 to −85 kHz (W = 10) from 3 to 8 MHz while P₊ falls 3–5×;
   the +X part falls (+41 → +31). The tilt picture as written predicts the recorded echo, not this split.
4. Per-seed E001 P-b2 at 3 and 5 MHz cannot be decided with 41 periods; the outcome difference D, which has
   errors 5–10× smaller, follows the static E014 ratios in direction for all 10 seed-drive pairs.
