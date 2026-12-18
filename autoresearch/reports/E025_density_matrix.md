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

(Added after the table above was committed; see below.)
