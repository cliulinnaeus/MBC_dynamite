# E002 (Numerics, dynamite): does T₋/T₊ rank with the nearest NV–P1 coupling or with the isolation η?

2026-12-16. Tier A, analysis of existing data only, about 30 min.

## Question

Obsidian Q3, and the confound in C5. Does T₋/T₊ at ω_d = 4.0 MHz, and in the wings at 3.5 and 4.5 MHz, rank
with (i) the largest NV–P1 coupling |J₀ᵢ|max, (ii) the largest isolation η of the realization, or (iii) neither?

## Prediction as it was on file (Obsidian Q3)

The broad pedestal, that is the wings, comes from a strong NV–P1 bond, so the wing ratio ranks with |J₀ᵢ|max.
Wrong if the Spearman ρ of the wings against |J₀ᵢ|max is compatible with zero within its bootstrap error, or if
η ranks them better.

## Method

- **Data, read only.** The July coarse ±X probes, cooled one cycle at ω_c = 4.0 MHz, W = 5 and 10, r309–458 × 50
  Haar initial states (NV energy averaged over initial states, per realization):
  `../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{m,p}X/r*.h5`.
- **T±.** Fit of E_NV(t)/E_NV(0) = exp(−(t/T)ⁿ), the same fit and the same rejection rule (σ_T > T/2) as
  `notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb`, cells 20 and 24.
- **Fit-free cross-check, added by me.** A₋/A₊, where A is the time average of E_NV(t)/E_NV(0) over 0–200 μs.
  It plays the role of T₋/T₊ with no decay model, and it keeps the realizations whose fit fails.
- **Predictors, recomputed from the seeds** (`place_points_M_samples` + `MakeInteractionMatrices`, spin 0 = NV):
  - |J₀ᵢ|max: the largest |Jzz[0, i]|, in MHz.
  - η_max: the largest η_ij = |Jzz_ij| / √(Σ_{k≠i,j} (Jzz_ik² + Jzz_jk²)) over all bonds, NV bonds included
    (the definition of 2026-11-04).
  - Over the 150 seeds the two predictors rank together only weakly: ρ = +0.22.
- **Statistics.** Spearman ρ over realizations, with the bootstrap std over 2000 resamples of realizations.
  "Partial" is the partial Spearman correlation of one predictor with the other held fixed.
- **Script:** `scripts/ar_E002_tratio_vs_coupling.py`. Run it with the py312 env; it takes 12 s. Numbers:
  `autoresearch/reports/E002_numbers.json`.

## Result

**Fitted T₋/T₊** (n = realizations with both fits accepted):

| W | ω_d (MHz) | n | ρ vs \|J₀ᵢ\|max | partial | ρ vs η_max | partial |
|---|---|---|---|---|---|---|
| 5 | 3.5 | 125 | +0.09 ± 0.11 | +0.08 ± 0.11 | +0.29 ± 0.09 | +0.29 ± 0.08 |
| 5 | 4.0 | 127 | −0.16 ± 0.10 | −0.23 ± 0.10 | **+0.56 ± 0.07** | +0.58 ± 0.06 |
| 5 | 4.5 | 122 | +0.35 ± 0.11 | +0.34 ± 0.11 | +0.23 ± 0.09 | +0.22 ± 0.09 |
| 10 | 3.5 | 91 | **+0.68 ± 0.07** | +0.67 ± 0.07 | +0.20 ± 0.11 | +0.12 ± 0.11 |
| 10 | 4.0 | 122 | −0.11 ± 0.10 | −0.15 ± 0.10 | **+0.48 ± 0.07** | +0.49 ± 0.07 |
| 10 | 4.5 | 127 | **+0.65 ± 0.07** | +0.65 ± 0.07 | +0.15 ± 0.09 | +0.14 ± 0.10 |

**Fit-free A₋/A₊** (every realization with data):

| W | ω_d (MHz) | n | ρ vs \|J₀ᵢ\|max | partial | ρ vs η_max | partial | ρ(A₋/A₊, T₋/T₊) |
|---|---|---|---|---|---|---|---|
| 5 | 3.5 | 147 | +0.29 ± 0.08 | +0.39 ± 0.08 | −0.33 ± 0.08 | −0.42 ± 0.06 | +0.17 |
| 5 | 4.0 | 149 | +0.22 ± 0.09 | +0.31 ± 0.08 | −0.30 ± 0.08 | −0.37 ± 0.07 | **−0.26** |
| 5 | 4.5 | 139 | +0.32 ± 0.09 | +0.42 ± 0.07 | −0.34 ± 0.08 | −0.43 ± 0.07 | +0.44 |
| 10 | 3.5 | 112 | +0.60 ± 0.07 | +0.61 ± 0.07 | +0.09 ± 0.10 | −0.15 ± 0.09 | +0.83 |
| 10 | 4.0 | 150 | +0.54 ± 0.07 | +0.56 ± 0.06 | −0.06 ± 0.08 | −0.22 ± 0.07 | **−0.29** |
| 10 | 4.5 | 149 | +0.66 ± 0.05 | +0.67 ± 0.05 | +0.01 ± 0.08 | −0.19 ± 0.08 | +0.72 |

**Figures**

- `autoresearch/figures/E002_Tratio_vs_coupling_eta.png`: fitted T₋/T₊ against each predictor, one point per
  realization, both W, with ρ and the partial ρ on each panel.
- `autoresearch/figures/E002_raw_decays_W10.png`: the raw E_NV(t)/E_NV(0) the ratios are read from, W = 10, all
  150 realizations, coloured by log₁₀|J₀ᵢ|max.

## Reading

1. **Wings at W = 10: the prediction holds.** Both measures rank with |J₀ᵢ|max, with ρ = +0.60 to +0.68 ± 0.07,
   and the partial ρ is unchanged with η held fixed. η does not rank the wings (|ρ| ≤ 0.20). The two measures
   agree with each other in the wings (ρ = 0.72 to 0.83).
2. **Wings at W = 5: weaker, and it depends on the measure.** Fitted: +0.09 ± 0.11 at 3.5 MHz, which is
   compatible with zero, and +0.35 ± 0.11 at 4.5 MHz. Fit-free: +0.29 to +0.32 ± 0.09. η ranks them with the
   opposite sign in the fit-free measure. By the rule on file, 3.5 MHz at W = 5 with the fitted ratio is a miss.
3. **On resonance (4.0 MHz) the answer depends on the measure, so it is inconclusive.** The fitted T₋/T₊ ranks
   with η (+0.56 at W = 5, +0.48 at W = 10) and not with |J₀ᵢ|max. The fit-free A₋/A₊ ranks the other way: with
   |J₀ᵢ|max, and against η. The two measures are anticorrelated on resonance (ρ = −0.26, −0.29), and only there.
   The raw curves show why: E_NV(t) falls within a few μs to a plateau whose height is set by |J₀ᵢ|max, and then
   decays slowly. The time average is dominated by the plateau. The stretched-exponential T mixes the plateau with
   the slow tail, and the sharp resonance lives in the tail. So the on-resonance η signal in the fitted T is real
   in the data, but it is not established that it is a property of the resonance rather than of the fit model.

## Verdict

**Supports the prediction for the wings at W = 10, inconclusive at W = 5.** η does not rank the wings better at
either W. On resonance, the fitted ratio ranks with η and not with the coupling, but a fit-free measure
reverses it, so no claim about the resonance.

## Caveats

- **The fit rejects the strongest bonds.** 17 to 28 realizations per cell fail the fit. Their median |J₀ᵢ|max is
  23–29 MHz, against 3.3–3.5 MHz for the accepted ones. So the fitted numbers exclude almost the whole top of the
  |J₀ᵢ|max range. The fit-free measure keeps them.
- **Missing files.** W = 10 at 3.5 MHz has −X data for only 115 of 150 realizations (35 files missing from the
  July run); W = 5 at 4.5 MHz has +X data for 139. Missing realizations are dropped.
- **The stretched exponential does not describe a plateau.** E_NV(t) levels off well above 0 in most
  realizations (raw figure), so T is not a clean relaxation time.
- **η uses Jzz only** (the 2026-11-04 definition) and ignores the flip-flop coupling and the onsite disorder,
  which both move P1–P1 bonds on or off resonance. So η may understate isolation at W = 10.
- **Spread over realizations is physical.** ρ measures ranking across geometries, not noise.

## Next

- **Tier A, about 20 min:** refit with a plateau, E/E₀ = c + (1 − c)·exp(−(t/T)ⁿ). Rank the slow-tail T₋/T₊ and
  the plateau ratio c₋/c₊ separately against both predictors. This separates the plateau, which should go with
  |J₀ᵢ|max, from the tail that carries the resonance.
- The same analysis on the fine W = 10 scan (r309–458 × 13 ω_d) gives the resonance contrast per realization,
  rather than a single point at 4.0 MHz.
