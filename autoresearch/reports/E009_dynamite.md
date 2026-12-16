# E009 (Numerics, dynamite): energy budget of one cycle, NV–P1 term against the bath

2026-12-16. Tier A, analysis of existing data only, about 30 min.

## Question

When the NV energy changes during a cycle, how much of the change did the NV–P1 term take, and how much did the
bath give? The bath here is P1–P1 ZZ + P1–P1 flip-flop + onsite.

Definitions:
- Energy is conserved, so ΔE_NV + ΔE_NV–P1 + ΔE_bath = 0.
- f = −ΔE_bath / ΔE_NV is the bath's share of the NV change.
- g = −ΔE_NV–P1 / ΔE_NV is the NV–P1 term's share, so g = 1 − f.

## Prediction as it was on file (dispatcher's, from K2 and D4)

1. At the plateau (the mean over 2–10 μs), the NV–P1 term absorbs the NV change: |g − 1| < 0.2 and |f| < 0.2.
2. f at 200 μs falls as the coupling grows: ρ(f, |J₀ᵢ|max) < −0.4.
3. f follows the tail fraction: ρ(f, (c − E(200)/E(0)) / (1 − E(200)/E(0))) > 0.8.

## Runs used

All terms are averaged over 50 initial states per realization.

- **COOL.** `results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1` (December), r309–318.
  - Cycle 1 from a fresh |−X⟩ ⊗ Haar state, ω = 4.0 MHz, dt = 2 μs.
  - All five terms are saved, including the onsite term.
  - The terms sum to a constant within 5e-13.
- **PROBE.** `../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{p,m}X` (July),
  r309–458.
  - The cycle after a ±X reset of the cooled state.
  - **These files have no onsite term,** and their "total energy" is NV + NV–P1 + P1–P1 only. I checked: the
    residual is 3e-15, while the recorded total drifts by up to 0.3 MHz.
  - So the onsite change is inferred from conservation of the full H: ΔE_onsite = −Δ(recorded total). With the
    inferred term included, the terms sum to a constant within 4e-15, as they must by construction.
  - In the COOL data, where the onsite term is recorded, it also moves within the first 2 μs (r318, W = 10:
    −0.27 MHz at t = 2 μs). So the fast onsite motion in the inferred term is not an artefact.

Script: `scripts/ar_E009_energy_budget.py` (py312 env, 35 s). Numbers: `autoresearch/reports/E009_numbers.json`.

## Result

In the table, n is the number of realizations; columns give the median and quartiles over realizations.
"Bath share, disorder average" is −ΣΔE_bath / ΣΔE_NV, summed over realizations.

| Run | n | f at plateau (q25 / median / q75) | g at plateau (median) | Fraction passing test 1 | f at 200 μs (q25 / median / q75) | ρ(f, \|J₀ᵢ\|max) | ρ(f, tail fraction) | Bath share, disorder average |
|---|---|---|---|---|---|---|---|---|
| COOL W = 0 | 10 | 0.23 / 0.37 / 0.57 | 0.63 | 0.20 | 0.65 / 0.90 / 0.94 | −0.90 ± 0.11 | +0.89 ± 0.11 | **0.72** |
| COOL W = 5 | 10 | 0.34 / 0.40 / 0.46 | 0.60 | 0.20 | 0.66 / 0.90 / 0.93 | −0.88 ± 0.13 | +0.81 ± 0.18 | **0.69** |
| COOL W = 10 | 10 | 0.21 / 0.30 / 0.39 | 0.70 | 0.20 | 0.59 / 0.78 / 0.84 | −0.78 ± 0.24 | +0.71 ± 0.29 | **0.57** |
| PROBE W = 5, +X (3.5 / 4.0 / 4.5 MHz) | 139–150 | median 0.48–0.49 | 0.51–0.52 | 0.16–0.17 | median 0.91–0.92 | −0.72 to −0.74 (± 0.05) | +0.72 to +0.75 | 0.78–0.79 |
| PROBE W = 5, −X | 147–150 | median 0.39–0.41 | 0.59–0.61 | 0.22–0.25 | median 0.82–0.85 | −0.87 to −0.89 (± 0.03) | +0.90 | 0.67–0.69 |
| PROBE W = 10, +X | 147–150 | median 0.36–0.40 | 0.60–0.64 | 0.18–0.21 | median 0.76–0.79 | −0.72 to −0.75 (± 0.05) | +0.75 to +0.77 | 0.66–0.70 |
| PROBE W = 10, −X | 115–150 | median 0.27–0.30 | 0.70–0.73 | 0.30–0.32 | median 0.66–0.73 | −0.80 to −0.85 (± 0.04) | +0.87 to +0.88 | 0.55–0.60 |

### The three tests

1. **Contradicted.** At the plateau the NV–P1 term takes only 0.5–0.7 of the NV change, not about 1. The bath
   already gives 0.3–0.5 of it, and only 16–32 % of realizations pass the test.
   - The raw terms show why. In every realization the P1–P1 ZZ, flip-flop and onsite terms move within the first
     2 μs, together with the NV–P1 term.
   - The plateau is the NV aligning with its static field (K2), but the energy for that is not taken by the NV–P1
     term alone.
2. **Supported.** f at 200 μs falls with the coupling everywhere: ρ = −0.72 to −0.90.
   - Weakly coupled NVs take 90–100 % of their energy change from the bath.
   - NVs with |J₀ᵢ|max ≳ 20 MHz take only 10–30 % from the bath; the rest sits in the NV–P1 bond.
3. **Supported, but with the threshold met only in some runs.** ρ(f, tail fraction) is +0.87 to +0.90 for −X
   probes and for the cooling cycle at W = 0 and 5. It is +0.72 to +0.77 for +X probes, and +0.71 ± 0.29 for
   the cooling cycle at W = 10 (n = 10).

**Answer to the project question, for one cooling cycle at 4.0 MHz:** of the energy the NV gains, **72 %
(W = 0), 69 % (W = 5) and 57 % (W = 10) comes out of the bath** (disorder average over 10 realizations). The rest
is stored in the NV–P1 bond. The bath share falls with disorder and with the coupling of the nearest P1.

## Figures

- `autoresearch/figures/E009_energy_terms_raw.png`: every energy term minus its t = 0 value, for the +X probe at
  W = 10 and 4.0 MHz, for E007's six realizations (|J₀ᵢ|max from 0.8 to 37 MHz). The sum is drawn dashed and is
  flat at 0. Each panel title gives f.
- `autoresearch/figures/E009_bath_share_vs_coupling.png`: f at 200 μs against |J₀ᵢ|max, one point per
  realization, with ρ on each panel. Columns are W = 0, 5, 10. Large red points are the cooling cycle; small
  points are the ±X probes at 4.0 MHz, which are not available at W = 0 in this set. The cooling points fall
  inside the probe cloud.

## Verdict

- **(1) contradicts:** the bath moves at the plateau.
- **(2) supports.**
- **(3) supports** for −X and for the cooling cycle at W ≤ 5. It is marginal for +X (ρ ≈ 0.75) and for the
  cooling cycle at W = 10 (n = 10).

## Caveats

- **The probe onsite term is inferred, not measured.** The inference relies on the July runs evolving with
  the onsite term in H (they are W = 5 and 10 runs) and on Krylov conservation of the full H.
- **f is a ratio,** so it becomes ill-conditioned where ΔE_NV is small. This is not an issue here: |ΔE_NV| at
  200 μs is at least 0.1 MHz in every realization shown.
- **The cooling-cycle statistics come from 10 realizations,** and their spread is physical.
- **dt = 2 μs:** the first 2 μs, where the bath already moves, is not resolved.

## Next

Which bath term moves within 2 μs? Split f at the plateau into ZZ, flip-flop and onsite. The onsite and ZZ terms
change only through flip-flops, so a fast change means strongly coupled P1–P1 pairs flip-flop within 2 μs.
Compare it with the largest P1–P1 Jpm of each realization. Tier A, about 20 min.
