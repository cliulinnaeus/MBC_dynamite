# E019 · density matrix · does the echo fall as the reset period grows? L = 7

Date 2026-12-16. Tier A: analysis of existing scans, no new chain.

## Answer

- **No fall that this test can see.** Pooled x̄ = **−0.14 ± 0.19** at W = 10 and **−0.06 ± 0.25** at W = 0, where x = (hi − lo)/mean
  and hi, lo are the echo at the 14 longest and 14 shortest periods. E018 holds.
- **The test is weak by itself:** the continuum value −0.55 is only 2.2 and 2.0 errors away.
- **One result points the other way.** With the m = 0 control subtracted, W = 10 gives x̄ = −0.28 ± 0.12, negative in 13 of 13
  seeds. This is E018's secondary statistic, so it does not set the verdict, but it has the smaller error. W = 0 shows nothing
  (+0.02 ± 0.20).
- **Added after seeing the data, and the sharpest number here:** the difference between the two reset outcomes (E017) does not change
  with T: x̄ = **−0.00 ± 0.03** at W = 10, −0.06 ± 0.04 at W = 0 (m = 100). A fall of −0.55 is excluded for it.

## Question and prediction

Does the non-selective echo fall with T, as a diffusing continuum would give? Prediction on file before the analysis:
`E018_theorist.md` (commit 04d8662).

## Method

- m = 100; scans `data/echo_Tscan_L7/` (seeds 309–313) and `echo_Tscan_L7_newseeds/` (314–323); 41 periods, 120 to 280 μs.
- Statistic, 13 seeds and weights exactly as in E018. The 41-period means reproduce the E008 table for all 30 cases.
- **Left open by E018, fixed before looking:** rms with ddof = 1; error of x from the scatter over periods, taken as
  independent; pooled error by propagation with the fixed weights.
- **Second error, for correlated periods:** the same hi − lo read 20–40 μs away from t = T. It gives 0.12 (W = 10) and 0.09
  (W = 0), smaller than the first. The larger one is quoted everywhere.
- Script: `MBC_density_matrix/tools/autoresearch_E019.py`.

## Figures

| file | shows |
|---|---|
| `figures/E019_echo_vs_period.png` | raw s_j against T, every seed, both W, with the lo and hi means |
| `figures/E019_trend_per_seed.png` | x per seed with the predicted band; right panel: pooled values, zoomed |

## Results (kHz; 322 and 323 not pooled)

| seed | W = 10: lo | hi | x | rms/σ₁ | W = 0: lo | hi | x | rms/σ₁ |
|---|---|---|---|---|---|---|---|---|
| 309 | −5.5 | −4.3 | −0.23 ± 0.87 | 0.50 | −17.1 | −18.4 | +0.08 ± 0.89 | 1.62 |
| 310 | −4.6 | −6.9 | +0.32 ± 1.32 | 0.83 | −22.9 | −20.0 | −0.13 ± 0.45 | 0.87 |
| 311 | −167.0 | −114.3 | −0.38 ± 0.38 | 0.69 | −135.4 | −112.4 | −0.20 ± 0.60 | 0.91 |
| 312 | −54.8 | −61.1 | +0.12 ± 0.43 | 0.91 | −19.6 | −29.5 | +0.21 ± 0.65 | 1.16 |
| 313 | −65.6 | −74.6 | +0.14 ± 0.57 | 0.60 | −123.9 | −144.8 | +0.17 ± 0.35 | 0.70 |
| 314 | −5.2 | −4.2 | −0.22 ± 0.58 | 0.66 | −6.1 | −5.5 | −0.10 ± 0.35 | 0.54 |
| 315 | −8.6 | −18.4 | +0.67 ± 0.47 | 0.65 | −33.2 | −18.4 | −0.60 ± 0.26 | 0.59 |
| 316 | −17.0 | −10.3 | −0.46 ± 0.58 | 0.78 | −31.5 | −31.9 | +0.01 ± 0.25 | 0.74 |
| 317 | −18.2 | −19.9 | +0.09 ± 1.00 | 0.64 | −62.4 | −43.7 | −0.35 ± 0.35 | 0.66 |
| 318 | −65.0 | −72.7 | +0.11 ± 0.44 | 1.00 | −103.2 | −75.3 | −0.30 ± 0.34 | 1.05 |
| 319 | −38.9 | −28.2 | −0.32 ± 0.78 | 0.87 | −37.2 | −36.7 | −0.02 ± 1.68 | 1.47 |
| 320 | −108.4 | −83.7 | −0.19 ± 0.42 | 0.64 | −151.1 | −182.9 | +0.22 ± 0.51 | 0.86 |
| 321 | −107.5 | −43.8 | −0.75 ± 0.40 | 0.86 | −124.1 | −147.7 | +0.16 ± 0.32 | 1.25 |
| 322 | −3.9 | −3.8 | −0.03 ± 0.54 | 1.25 | −5.8 | −5.9 | +0.02 ± 0.51 | 1.86 |
| 323 | −11.4 | −14.6 | +0.26 ± 0.28 | 1.90 | −8.8 | −11.4 | +0.26 ± 0.30 | 1.70 |

## Against the prediction

| E018 | W = 10 | W = 0 | |
|---|---|---|---|
| x̄ in −0.25 to +0.25; wrong beyond ±0.35 | −0.14 ± 0.19 | −0.06 ± 0.25 | holds |
| x̄(0) − x̄(10) within ±0.35 | +0.08 | | holds |
| wrong if x < 0 in ≥ 12 of 13 | 7 | 7 | holds |
| rms within a factor 2.5 of σ₁ in ≥ 9 of 13 | 13 (median ratio 0.69) | 13 (median 0.87) | holds |
| secondary: control subtracted | **−0.28 ± 0.12, 13 of 13 negative** | +0.02 ± 0.20, 4 of 13 | W = 10 in E018's "undecided" zone |

## Added after seeing the data

**The same x on the two outcomes of E017.** Weights (mean/rms)², since E008 has none for these.

| quantity | W = 10, m = 1 | W = 10, m = 100 | W = 0, m = 1 | W = 0, m = 100 |
|---|---|---|---|---|
| ΔE₊ − ΔE₋ | +0.01 ± 0.03 | −0.00 ± 0.03 | −0.09 ± 0.05 | −0.06 ± 0.04 |
| P₊ΔE₊ | −0.02 ± 0.05 | +0.01 ± 0.05 | −0.01 ± 0.11 | −0.07 ± 0.09 |
| P₋ΔE₋ | +0.05 ± 0.07 | −0.04 ± 0.06 | −0.24 ± 0.12 | −0.09 ± 0.08 |

- E018 got −0.55 by reading E014's survival factor g as exp(−T/τ). g describes ΔE₊ − ΔE₋, so this row tests that step directly:
  **g does not depend on T between 120 and 280 μs at L = 7.**
- W = 0 may have a small fall of 5 to 10 %, at 1.5 to 2 errors. Not established.

**The W = 10 control-subtracted trend.** It survives other weightings (−0.23 ± 0.10 by signal to noise, −0.29 ± 0.11 equal). In four
blocks of T the echo is 1.05, 1.08, 1.08, 0.78 of its mean: flat, then lower above 244 μs. That is not the shape of a steady decay. I
cannot say whether it is real. Periods beyond 280 μs would decide it.

## Verdict

Supports E018: no fall with T at L = 7 within the resolution. A fall as large as −0.55 is excluded for the outcome difference, and
disfavoured at about 2 errors for the recorded echo. A fall of 20 to 30 % of the recorded echo at W = 10 is not excluded.

## Caveats

- Effective number of seeds after weighting: about 8 of 13. 312 carries 25 % at W = 10, 309 24 % at W = 0.
- My errors (0.19, 0.25) are larger than E018's expected 0.14 to 0.2.
- L = 7 only. It says nothing about a bath with a continuum, as E018 states.
- T spans a factor 2.3. A decay time far above 280 μs would not show.
- Cost: about 4 min, one process.

## Next

Tier A, new chains, about 5 min: W = 10, m = 0 and 100, periods 284 to 440 μs, 15 seeds, to see if the drop above 244 μs goes on.
