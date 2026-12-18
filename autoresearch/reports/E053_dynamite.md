# E053 (Numerics, dynamite): is the bath change after one cycle carried by the bonds next to the NV?

2026-12-17. Tier A, existing data, one process. Script `scripts/ar_E053_bond_energy_vs_weight.py`, numbers
`E053_numbers.json`, figure `autoresearch/figures/K3_bond_energy_vs_weight.png`.

## Scope: W = 5 and 10 are not done here

The pairwise data after one cycle at W = 5 and 10 (`results/cool1_pairwise_L17_W{5,10}_Oc2.828`) is **block E of
the cooling-frequency sweep**. Its analysis is blind until F10 (plan.md, approved by the user), so I did not open
it. The prediction on file (queue.md, 50bb151) is about W = 10, so **it is not tested here**. It goes into F10 with
this script unchanged; only the job list changes.

**Done here:** the pairwise cycle-1 data that already existed.

- Files: `../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W0.1,_W1.0}/r309–458.h5`.
- July GPU runs at W = 0, 0.1 and 1.0; 150 realizations, each averaged over 150 initial states.
- One cycle at 4.0 MHz from |−X⟩ × Haar, t = 0 to 200 μs.

## Answer at W = 0 (W = 0.1 and 1.0 are the same to within 0.01)

**No: at W = 0 the bath change is spread out, not local.**

- **Shares of the bath's energy change** (median over realizations):

  | Bonds | Share |
  |---|---|
  | top 1 bond by weight | 3.6 % |
  | top 3 | 13 % |
  | top 10 (of 120) | 24 % |
  | the 29 bonds that contain one of the two P1s most strongly coupled to the NV | 20 % [16, 25] |

- **The prediction's two clauses, applied at W = 0 for reference only:**
  - Share of at least half: met in 10 % of realizations.
  - Rank correlation of at least +0.5: met in 1 % of realizations.
- **Rank correlation between a bond's energy loss and its weight:** median +0.32 [+0.28, +0.34]. It is positive,
  but weak.
- **Read as a local temperature, those bonds give more asymmetry than the bath as a whole, but not enough:**

  | Reading | R(+4)/R(−4), median | Quartiles |
  |---|---|---|
  | the 29 bonds of the two strongest P1s | 1.18 | 1.08–1.28 |
  | the top 3 bonds by weight | 1.17 | 1.06–1.30 |
  | whole bath, per realization | 1.08 | 1.02–1.15 |
  | whole bath, pooled | 1.03 | – |
  | measured off resonance, weak-tilt bin (E048) | 1.3–1.5 | – |

  The local reading closes about half of the gap in ln R between the bath temperature and the measurement.

## Method

- **Bond energy change.** ΔE_ij = [ZZ_ij + flip-flop_ij](200 μs) − (0). Pairs are read from the h5 attributes
  (`pairs_ZZ` = `pairs_pm`).
- **Check.** The sum over the 120 bonds equals the stored collective `P1-P1 energy` change to 1.6e-15 at every W
  (no onsite term at these W).
- **Bath change.** The mean is −1.10 MHz over 150 realizations, and −1.03 over r309–318. K3/E027 has −1.03 for the
  same 10 seeds, so the bonds reproduce K3 exactly.
- **Weight, fixed before computing.** From the E027 sum rule, ∫ω S₁ dω/2π = −(1/8) Σ (J₀ᵢ − J₀ⱼ)² ⟨h_ij⟩, I take
  w_ij = (J₀ᵢ − J₀ⱼ)² |J±_ij| in MHz³.
- **Rank correlation.** Spearman ρ(−ΔE_ij, w_ij) over the 120 bonds of each realization. Medians carry 95 %
  bootstrap intervals over realizations.
- **Local temperature.**
  - β_S = −Σ_S ΔE / Σ_S Var_ij, with Var_ij = J_zz²/16 + J±²/2. This is the infinite-temperature variance of the
    bond terms; the S_z-sector constraint is ignored.
  - Asymmetry = exp(β × 4.0 MHz), as in E027.
  - Check: the whole-bath version pooled over r309–318 gives β = 0.0065 MHz⁻¹, the same as E027's β_E. So the
    variance matches the Theorist's V.
  - Per-realization medians (0.0185) are higher than the pooled value (0.0075), because V varies a lot between
    realizations.

## Numbers

| | W = 0 | W = 0.1 | W = 1.0 |
|---|---|---|---|
| ΔE_bath, mean (MHz) | −1.096 | −1.099 | −1.070 |
| share, top 1 / 3 / 10 by weight | 0.036 / 0.129 / 0.238 | 0.036 / 0.129 / 0.238 | 0.036 / 0.130 / 0.240 |
| share, bonds of the 2 strongest P1 | 0.202 [0.161, 0.253] | 0.200 | 0.205 |
| ρ(−ΔE, w), median | +0.315 [+0.279, +0.339] | +0.320 | +0.314 |
| fraction of realizations with ρ ≥ 0.5 | 0.01 | 0.02 | 0.03 |
| fraction with near-2 share ≥ 0.5 | 0.10 | 0.09 | 0.09 |
| R(+4)/R(−4): whole bath / top 3 / near 2 (medians) | 1.077 / 1.168 / 1.177 | 1.077 / 1.168 / 1.177 | 1.075 / 1.168 / 1.175 |
| R(+4)/R(−4): whole bath, pooled β | 1.031 | 1.031 | 1.030 |

**The figure.** In the binned medians, the energy a bond gives up rises with w over 10⁻³ to 10 MHz³ and then stays
at about 10⁻³ MHz. The bonds with the largest weight do not give up more than those with moderate weight, and the
quartiles span zero up to 0.003–0.01 MHz.

## Reading

- **At W = 0 the cooling is not local.** Bonds next to the NV carry a fifth of the change, and four fifths sit in
  bonds whose weight in the NV-field spectrum is small. This fits the broad, flat probe asymmetry at W = 0 (K9,
  E048) better than local cooling does.
- **The local-temperature reading still falls short of 1.3–1.5.** So even the near bonds, taken alone, do not
  account for the size of the W = 0 asymmetry. This repeats E043/E048's 1.34 shortfall of the golden rule at
  W = 0.
- **W = 10 is the test.** The prediction expects concentration there. Whether disorder moves the change onto the
  near bonds is the F10 question.

## Limits

- Only W ≤ 1. One cycle, one cooling frequency.
- The infinite-temperature bond variance ignores correlations between bonds that share a spin.
- The weight is the sum-rule weight; it is not the spectral weight at ±4.0 MHz specifically.
