# E007 (Numerics, dynamite): the plateau of E_NV(t) against the static-field prediction, and the slow tail

2026-12-16. Tier A, analysis of existing data only, about 35 min.

## Question

The raw decays of E002 drop within a few μs to a plateau that is ordered by |J₀ᵢ|max.

1. Is that plateau the static-field effect of the Theorist's C3?
2. With the plateau removed, what does the slow tail rank with, on resonance and in the wings?

This bears on N2, N3, C2, C5 and K1, which all use T from a stretched exponential with no plateau.

## Prediction as it was on file (dispatcher, from C3; not yet confirmed by the Theorist)

For a static field b = Σᵢ (J₀ᵢ/4) sᵢ, the time average of E_NV/E_NV(0) is (Ω_d²/2) / (Ω_d²/2 + b²), the same
for +X and −X. Averaged over all 2¹⁶ P1 z-configurations with equal weight, this gives c_pred(r, Ω_d), with no free
parameter.

- (a) The measured plateau c follows c_pred per realization. Wrong if ρ(c, c_pred) < 0.9 or the median
  |c − c_pred| > 0.1.
- (b) c₋/c₊ = 1. Wrong if it differs from 1 beyond its error in a way that ranks with |J₀ᵢ|max.

## Method

- **Data, read only.** The same coarse ±X probes as E002: W = 5 and 10; 3.5, 4.0 and 4.5 MHz; r309–458. The NV
  energy is averaged over 50 initial states; dt = 2 μs.
- **c_pred.** Computed from the Hamiltonian as coded (`dynamite_simulation.py` L162–163):
  H_NV = (Ω/√2) σˣ₀ and H_NV–P1 = Σ (J₀ᵢ/4) σᶻ₀ σᶻᵢ, with J in MHz. The average runs over all 65 536 z-configurations.
- **Measured plateau.** The fast drop ends within the first sample, so the plateau is taken from the data
  directly:
  - **E(2 μs)/E(0):** the first sample.
  - **The mean of E/E₀ over 2–10 μs.**
- **Fits, as requested.**
  - P: c + (1 − c) exp(−(t/T)ⁿ) over all t.
  - S: A exp(−(t/T)ⁿ) for t ≥ 4 μs.
  - The rejection rule is σ_T > T/2, as in E002.
- **Fit-free tail rate,** added by me: κ = −ln[E(200)/E(4)] / 196 μs. The tail ratio is κ₊/κ₋, the analogue of
  T₋/T₊.
- **Ranking.** Spearman ρ against |J₀ᵢ|max and η_max, with a bootstrap error and the partial ρ, as in E002.
- **Script:** `scripts/ar_E007_plateau_vs_static_field.py` (py312 env, 50 s). Numbers:
  `autoresearch/reports/E007_numbers.json`.

## Result

### (a) The plateau follows the static-field prediction, about 0.07 below it

ρ(measured, c_pred) and the median |measured − c_pred|. Each cell gives −X / +X.

| W | ω_d (MHz) | E(2)/E(0): ρ | median \|Δ\| | 2–10 μs mean: ρ | median \|Δ\| |
|---|---|---|---|---|---|
| 5 | 3.5 | 0.97 / 0.95 | 0.09 / 0.10 | 0.96 / 0.95 | 0.10 / 0.12 |
| 5 | 4.0 | 0.96 / 0.95 | 0.09 / 0.10 | 0.97 / 0.95 | 0.09 / 0.12 |
| 5 | 4.5 | 0.96 / 0.95 | 0.07 / 0.08 | 0.97 / 0.96 | 0.09 / 0.11 |
| 10 | 3.5 | 0.98 / 0.97 | 0.07 / 0.08 | 0.98 / 0.97 | 0.06 / 0.08 |
| 10 | 4.0 | 0.97 / 0.97 | 0.08 / 0.09 | 0.98 / 0.97 | 0.06 / 0.08 |
| 10 | 4.5 | 0.96 / 0.96 | 0.06 / 0.07 | 0.98 / 0.97 | 0.06 / 0.07 |

- **The ranking passes everywhere** (ρ = 0.95–0.98).
- **The offset has one sign.** The signed median is −0.055 to −0.096 at t = 2 μs and −0.055 to −0.119 over
  2–10 μs. The measured plateau sits below c_pred in nearly every realization: the NV loses about 7 % more of its
  energy in the first 2 μs than the static field allows.
- **The size criterion** (median |Δ| ≤ 0.1) passes at W = 10. At W = 5 it is borderline: 0.10–0.12 for +X.
- **The requested fits do not measure the plateau.**
  - The asymptote c of model P has ρ(c, c_pred) = 0.30–0.78 and a median |Δ| of 0.29–0.65. It is the 200 μs
    level, not the plateau.
  - The intercept A of the tail fit has ρ = 0.41–0.64. It often lands above 1, as extrapolations do.
  - Fits fail often. Model P fails in 40–66 of about 150 realizations per cell, model S in 40–97. The failed
    realizations have a median |J₀ᵢ|max of 3–10 MHz.
  - I use neither fit below.

### (b) The ±X asymmetry is in the tail, not in the plateau

Medians over realizations, and Spearman ρ against |J₀ᵢ|max and η_max. The partial ρ, with the other predictor
held fixed, is in brackets.

| W | ω_d | plateau E(2)₋/E(2)₊ | ρ vs \|J₀ᵢ\|max | ρ vs η | tail κ₊/κ₋ | ρ vs \|J₀ᵢ\|max | ρ vs η |
|---|---|---|---|---|---|---|---|
| 5 | 3.5 | 1.021 ± 0.017 | +0.48 ± 0.08 (+0.50) | −0.04 | 1.31 | +0.47 ± 0.07 (+0.56) | −0.25 ± 0.08 |
| 5 | 4.0 | 1.021 ± 0.011 | +0.53 ± 0.08 (+0.55) | −0.03 | 1.62 | +0.33 ± 0.10 (+0.33) | +0.01 ± 0.09 |
| 5 | 4.5 | 1.021 ± 0.007 | +0.54 ± 0.08 (+0.55) | −0.01 | 1.29 | +0.44 ± 0.08 (+0.53) | −0.29 ± 0.08 |
| 10 | 3.5 | 1.023 ± 0.015 | +0.67 ± 0.07 (+0.66) | +0.15 | 1.12 | +0.54 ± 0.09 (+0.51) | +0.19 ± 0.10 |
| 10 | 4.0 | 1.017 ± 0.016 | +0.72 ± 0.05 (+0.72) | +0.13 | 1.61 | +0.22 ± 0.10 (+0.17) | +0.31 ± 0.08 |
| 10 | 4.5 | 1.015 ± 0.008 | +0.73 ± 0.04 (+0.73) | +0.14 | 1.11 | +0.50 ± 0.08 (+0.52) | −0.03 ± 0.08 |

The error on the plateau ratio is the error of the median from the spread of log-ratios. The plateau rows use
112–150 realizations per cell and the tail rows 111–149.

- **The plateau asymmetry is small:** 1.5–2.3 % in the median, 1–3σ from 1 cell by cell. But it ranks clearly with
  |J₀ᵢ|max (+0.48 to +0.73), and does not rank with η. Strongly coupled NVs keep a slightly higher plateau after a
  −X reset than after a +X reset. **Prediction (b) fails on the letter.** The static picture, which is symmetric in
  ±X, misses a small asymmetry set by the strongest bond.
- **The tail asymmetry is large:** κ₊/κ₋ = 1.11–1.31 in the wings and 1.61–1.62 on resonance, at both W. This is
  where T₋/T₊ lives.
- **The tail in the wings ranks with |J₀ᵢ|max** (+0.44 to +0.54, unchanged with η fixed), at both W. So K1
  (E002: the wings at W = 10 rank with |J₀ᵢ|max) survives removing the plateau. At W = 5 the fit-free tail gives
  the same ranking, which E002's fitted ratio did not.
- **The tail on resonance ranks with neither predictor strongly.**
  - W = 5: |J₀ᵢ|max +0.33 ± 0.10, η +0.01.
  - W = 10: |J₀ᵢ|max +0.22 ± 0.10, η +0.31 ± 0.08.
  - The η signal that the stretched-exponential T showed on resonance in E002 (+0.48 to +0.56) shrinks to
    +0.31 ± 0.08 at W = 10, and to zero at W = 5.

## Figures

- `autoresearch/figures/E007_plateau_vs_static_field.png`: the measured plateau against c_pred, per
  realization. Top row: E(2 μs)/E(0). Bottom row: the 2–10 μs mean. Columns: ω_d. Shown are ±X at W = 10 (filled)
  and W = 5 (open), with the line y = x.
- `autoresearch/figures/E007_raw_decays_with_fit.png`: six realizations at W = 10 and 4.0 MHz, spread over the
  |J₀ᵢ|max range (0.8 to 37 MHz). Each panel shows the raw ±X data, c_pred dashed, and the tail-rate chord from
  E(4) to E(200). The ±X curves separate in the tail, not at the drop.

## Verdict

- **(a) Supports:** the plateau is the static-field dephasing (ρ ≥ 0.95, no free parameter), with a one-signed
  deficit of about 0.07. The size criterion passes at W = 10 and is borderline at W = 5.
- **(b) Contradicts, weakly:** the plateau carries a 2 % ±X asymmetry that ranks with |J₀ᵢ|max.
- **For N2, N3, C2 and C5:** the large ±X asymmetry is in the slow tail. A stretched exponential with no plateau
  mixes in the plateau; the fit-free tail ratio is the cleaner quantity.

## Caveats

- **dt = 2 μs.** The fast drop is not resolved. E(2) is one sample and may hold residual precession at ω_NV:
  the scatter in the top row of the plateau figure is larger than the 2–10 μs mean.
- **The chord rate κ is not a fit.** It assumes nothing about the tail's shape and is only a rate between two
  times.
- **"Equal weight over z-configurations" assumes an infinite-temperature bath.** After one cooling cycle the bath
  is slightly polarized, and that could move c_pred, so the 0.07 deficit is not yet explained. Candidates for the
  Theorist: flip-flops of the strongest P1 during the first 2 μs, or the cooled bath's z-distribution.
- **Missing files:** W = 10 at 3.5 MHz has −X data for 115 of 150 realizations.

## Next

- **Theorist:** does a finite-temperature (cooled) z-distribution, or a single flip-flop of the strongest bond,
  give both the −0.07 deficit and the 2 % ±X plateau asymmetry that grows with |J₀ᵢ|max?
- **Tier A:** redo C2 and N3 with the fit-free tail ratio κ₊/κ₋ in place of T₋/T₊, on the fine W = 0/5/10 scans.
