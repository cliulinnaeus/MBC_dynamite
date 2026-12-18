# E045 (Numerics, dynamite): is the tail-ratio peak at 4.0 MHz set by the NV–P1 couplings, per realization?

2026-12-17. Tier A, existing data, one process. Script `scripts/ar_E045_peak_vs_couplings.py`, numbers
`E045_numbers.json`, figure `autoresearch/figures/K9_peak_vs_couplings.png`.

## Answer

**The background ranks with the couplings; the peak does not.**

- **The off-resonance tail ratio B ranks with |J₀ᵢ|max:**
  - W = 10: ρ = +0.65 [+0.52, +0.75];
  - W = 5: +0.47;
  - W = 0: +0.17.
- **The peak contrast K = TR(4.0)/B is flat in tilt and coupling** at every W (|ρ| ≤ 0.15, every interval
  includes 0).
  - At W = 10, the median K is 1.48 for the 32 weakly tilted realizations (sin²θ < 0.1) and 1.60 for the 25
    strongly tilted ones (sin²θ > 0.5).
  - Where the peak can be measured, it is universal.
- **Strongly tilted realizations drop out instead of showing a small peak.** Their −X or +X tail does not decay,
  so the tail rate is undefined. Those realizations have a median sin²θ of 0.92.

## Method

**Inputs:**

- TR = κ₊/κ₋ and c₋/c₊ per realization (r309–458) and probe frequency, from `E044_numbers.json`. These are the
  July runs, with E041 definitions, unchanged.
- J₀ᵢ rebuilt from the point seed by `couplings()` of `scripts/ar_E007_plateau_vs_static_field.py`. It was
  validated in E007 (ρ(c, c_pred) = 0.95–0.98).
- **Check:** ⟨sin²θ⟩ for r309–318 is 0.04, 0.08, 0.38, 0.08, 0.93, 0.38, 0.07, 0.89, 0.08 and 0.64, the same as
  E027.

**Per realization:**

| Quantity | Definition |
|---|---|
| Background B | Median TR over the points ≥ 0.5 MHz from 4.0: 2, 3, 3.5, 4.5, 5, 6 MHz (W = 0 adds 1 and 8). Needs at least half of them defined. |
| Peak contrast | K = TR(4.0)/B |
| Tilt | ⟨sin²θ⟩ = plain mean over the 2¹⁶ z-configurations of 4b²/(ω² + 4b²), with b = Σᵢ(J₀ᵢ/4)sᵢ and ω = 4.0 MHz |

The tilt follows the requested convention. The code's NV term is (ω/2)σˣ, so this is b²/((ω/2)² + b²).

**Statistics:** Spearman ρ with a 95 % percentile bootstrap interval over realizations (2 000 resamples). n used
and n dropped (missing or undefined) are given for every number.

## Results

ρ [95 % interval]; n used / n dropped.

| Pair | W = 10 | W = 5 | W = 0 |
|---|---|---|---|
| B ~ \|J₀ᵢ\|max | **+0.65 [+0.52, +0.75]**, 148 / 2 | +0.47 [+0.32, +0.59], 147 / 3 | +0.17 [−0.01, +0.34], 146 / 4 |
| B ~ sin²θ | +0.65 [+0.53, +0.75] | +0.46 [+0.31, +0.60] | +0.17 [+0.01, +0.34] |
| K ~ sin²θ | **+0.15 [−0.03, +0.33]**, 138 / 12 | −0.07 [−0.25, +0.12], 138 / 12 | +0.08 [−0.11, +0.26], 140 / 10 |
| K ~ \|J₀ᵢ\|max | +0.13 [−0.06, +0.32] | −0.09 [−0.27, +0.10] | +0.06 [−0.12, +0.25] |
| c₋/c₊ ~ sin²θ | **+0.73 [+0.62, +0.81]**, 150 / 0 | +0.53 [+0.37, +0.67], 149 / 1 | +0.37 [+0.20, +0.52], 150 / 0 |
| c₋/c₊ ~ \|J₀ᵢ\|max | +0.72 [+0.61, +0.80] | +0.53 [+0.37, +0.67] | +0.37 [+0.20, +0.52] |

**Summaries:**

| | W = 10 | W = 5 | W = 0 |
|---|---|---|---|
| Median K (quartiles) | 1.47 (1.36–1.62) | 1.22 (1.15–1.34) | 1.15 (1.09–1.23) |
| Median B | 1.10 | 1.28 | 1.64 |
| TR(4.0) undefined, of present | 12 | 11 | 9 |
| Their median sin²θ | 0.92 | 0.92 | 0.90 |
| Median sin²θ of the defined ones | 0.24 | 0.24 | 0.24 |

- **Tilt and coupling are nearly the same ranking.** sin²θ and |J₀ᵢ|max give the same ρ to ±0.02 in every pair,
  so the data cannot separate the two predictors.
- **Plateau ratio.** c₋/c₊ at 4.0 MHz is 1.00 to 1.01 for sin²θ < 0.1 and spreads up to 1.9 for the tilted
  realizations. This confirms E041 on 150 realizations.

## Against the prediction (8d01d2a)

1. **ρ(B, |J₀ᵢ|max) ≥ +0.4: passes at W = 10 (+0.65) and W = 5 (+0.47), fails at W = 0 (+0.17).** K1 survives
   fit-free on 150 realizations at W = 5 and 10.
2. **ρ(K, sin²θ) ≤ −0.3: fails at every W.** It is +0.15, −0.07 and +0.08, and every interval excludes −0.3. The
   peak does not fall with tilt among the realizations where it is defined.
3. **Undefined realizations have median sin²θ > 0.8: passes** (0.92, 0.92, 0.90).

## What does not fit

- **C6's two groups.** C6 (narrow slice in weakly tilted seeds, broad tilt in strongly tilted ones) is not seen
  in the probe peak.
  - The peak is as large at sin²θ = 0.5–0.9 as at sin²θ < 0.1, as long as the tail decays.
  - The tilt enters in two ways: it sets the background (B), and it makes the tail undefined at sin²θ ≳ 0.85.
  - The tilt does not enter the size of the peak.
- **A few large K values** (5 to 9: one at W = 0, four at W = 10) come from a background near 1 combined with a
  single large on-resonance TR. They do not change the ranks.
