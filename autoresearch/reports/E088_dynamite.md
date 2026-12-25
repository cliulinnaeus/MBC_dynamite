# E088 (dynamite): hole relaxation at L = 17, results

Run asked by the human (plan.md, section "hole relaxation", steps H1–H8; approved 2026-12-22). This file holds the
results table, committed before the Theorist's prediction (E089) is opened; the comparison follows as a separate
step. Analysis: `notebooks/analysis/master_data_analysis/04_hole_relaxation.ipynb` (loaders `mda.load_hr_probes`,
`mda.load_hr_autocorr`).

## Run

- L = 17, seeds r309–318 × i14–63 (500 pairs), W = 0, 5, 10; cooling cycle 1 (200 μs from |−X⟩ ⊗ Haar) at
  ω_c = 3.0, 4.0, 5.0 MHz, states on disk.
- Wait t_w = 100 and 200 μs (chained) with H = H_P1 (`P1_only`, NV not reset). Bath energy conserved to 2e-12;
  each segment starts exactly at the end of the previous one.
- On each waited state: ±X probe (NV reset, legacy seed = init seed, the same draws as at t_w = 0; full H at ω_d,
  200 μs), full probe grid (9 points at 3.0 and 5.0, 13 at 4.0); and the P1 spectrum C(τ) (H_P1, τ ≤ 200 μs).
- 408 configs, 0 failed configs; 36 tasks failed at start with node I/O errors and were rerun by the controllers.
  t_w = 0 partners: sweep blocks B/C and D1 (3.0, 5.0), December scan (4.0, W = 0, 5), July scan (4.0, W = 10).
- Errors: jackknife over the 10 realizations. Changes against t_w = 0 are paired (same realizations, states and reset
  draws; the same realization is deleted from both).

## Results table (on resonance, ω_d = ω_c)

Tail ratio κ₊/κ₋ (fit-free, κ = −ln[x(200)/x(4)]/196 on the disorder-averaged curves). Narrow excess = κ₊/κ₋ at
ω_c minus its mean at ω_c ± 0.25 MHz; background = that mean. Hole depth = 1 − ⟨S/S₀⟩ on −ω_c ± 0.1 MHz, peak =
⟨S/S₀⟩ on +ω_c ± 0.1 MHz − 1. Δ = paired change from t_w = 0.

| W | ω_c | t_w | κ₊/κ₋ | Δκ₊/κ₋ | narrow excess | Δ narrow | background | Δ background | hole depth | peak |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 3.0 | 0 | 1.730 ± 0.161 | | 0.217 ± 0.039 | | 1.513 ± 0.171 | | 0.033 ± 0.043 | 0.035 ± 0.013 |
| 0 | 3.0 | 100 | 1.574 ± 0.154 | −0.157 ± 0.025 | 0.086 ± 0.026 | −0.131 ± 0.023 | 1.488 ± 0.170 | −0.026 ± 0.005 | 0.006 ± 0.034 | 0.025 ± 0.021 |
| 0 | 3.0 | 200 | 1.564 ± 0.156 | −0.166 ± 0.024 | 0.082 ± 0.023 | −0.135 ± 0.023 | 1.482 ± 0.169 | −0.031 ± 0.007 | −0.010 ± 0.043 | 0.022 ± 0.017 |
| 0 | 4.0 | 0 | 1.716 ± 0.144 | | 0.204 ± 0.042 | | 1.512 ± 0.150 | | 0.158 ± 0.093 | 0.058 ± 0.054 |
| 0 | 4.0 | 100 | 1.586 ± 0.138 | −0.130 ± 0.022 | 0.090 ± 0.030 | −0.114 ± 0.020 | 1.496 ± 0.150 | −0.016 ± 0.004 | 0.137 ± 0.098 | 0.034 ± 0.037 |
| 0 | 4.0 | 200 | 1.577 ± 0.138 | −0.138 ± 0.023 | 0.086 ± 0.028 | −0.118 ± 0.020 | 1.492 ± 0.150 | −0.020 ± 0.005 | 0.132 ± 0.104 | 0.029 ± 0.037 |
| 0 | 5.0 | 0 | 1.695 ± 0.123 | | 0.208 ± 0.046 | | 1.487 ± 0.136 | | 0.108 ± 0.021 | 0.109 ± 0.049 |
| 0 | 5.0 | 100 | 1.588 ± 0.119 | −0.107 ± 0.025 | 0.100 ± 0.036 | −0.108 ± 0.022 | 1.488 ± 0.138 | +0.001 ± 0.014 | 0.094 ± 0.013 | 0.069 ± 0.041 |
| 0 | 5.0 | 200 | 1.587 ± 0.119 | −0.108 ± 0.026 | 0.098 ± 0.036 | −0.110 ± 0.022 | 1.489 ± 0.138 | +0.002 ± 0.017 | 0.083 ± 0.013 | 0.061 ± 0.062 |
| 5 | 3.0 | 0 | 1.454 ± 0.046 | | 0.269 ± 0.036 | | 1.185 ± 0.039 | | 0.046 ± 0.017 | 0.048 ± 0.051 |
| 5 | 3.0 | 100 | 1.294 ± 0.026 | −0.160 ± 0.024 | 0.128 ± 0.025 | −0.141 ± 0.021 | 1.166 ± 0.036 | −0.019 ± 0.005 | 0.003 ± 0.009 | 0.003 ± 0.036 |
| 5 | 3.0 | 200 | 1.283 ± 0.028 | −0.171 ± 0.023 | 0.121 ± 0.025 | −0.148 ± 0.020 | 1.162 ± 0.035 | −0.023 ± 0.005 | −0.010 ± 0.018 | 0.007 ± 0.026 |
| 5 | 4.0 | 0 | 1.501 ± 0.036 | | 0.265 ± 0.036 | | 1.237 ± 0.045 | | 0.065 ± 0.018 | 0.099 ± 0.032 |
| 5 | 4.0 | 100 | 1.350 ± 0.026 | −0.151 ± 0.017 | 0.130 ± 0.028 | −0.134 ± 0.017 | 1.220 ± 0.044 | −0.017 ± 0.004 | 0.014 ± 0.007 | 0.035 ± 0.032 |
| 5 | 4.0 | 200 | 1.334 ± 0.027 | −0.168 ± 0.018 | 0.120 ± 0.026 | −0.145 ± 0.016 | 1.214 ± 0.043 | −0.022 ± 0.005 | 0.007 ± 0.018 | 0.042 ± 0.033 |
| 5 | 5.0 | 0 | 1.556 ± 0.051 | | 0.284 ± 0.036 | | 1.271 ± 0.066 | | 0.120 ± 0.039 | 0.118 ± 0.015 |
| 5 | 5.0 | 100 | 1.406 ± 0.043 | −0.149 ± 0.017 | 0.146 ± 0.031 | −0.138 ± 0.016 | 1.260 ± 0.064 | −0.011 ± 0.005 | 0.046 ± 0.016 | 0.033 ± 0.029 |
| 5 | 5.0 | 200 | 1.393 ± 0.045 | −0.162 ± 0.018 | 0.137 ± 0.029 | −0.147 ± 0.016 | 1.256 ± 0.064 | −0.015 ± 0.006 | 0.045 ± 0.010 | 0.032 ± 0.027 |
| 10 | 3.0 | 0 | 1.594 ± 0.049 | | 0.488 ± 0.046 | | 1.106 ± 0.014 | | 0.069 ± 0.064 | 0.039 ± 0.036 |
| 10 | 3.0 | 100 | 1.381 ± 0.034 | −0.213 ± 0.030 | 0.289 ± 0.038 | −0.200 ± 0.028 | 1.092 ± 0.011 | −0.013 ± 0.004 | 0.020 ± 0.040 | −0.004 ± 0.005 |
| 10 | 3.0 | 200 | 1.369 ± 0.034 | −0.225 ± 0.030 | 0.279 ± 0.038 | −0.209 ± 0.027 | 1.090 ± 0.010 | −0.016 ± 0.005 | 0.029 ± 0.019 | 0.003 ± 0.003 |
| 10 | 4.0 | 0 | 1.543 ± 0.053 | | 0.441 ± 0.062 | | 1.102 ± 0.017 | | 0.128 ± 0.013 | 0.074 ± 0.012 |
| 10 | 4.0 | 100 | 1.360 ± 0.051 | −0.183 ± 0.013 | 0.268 ± 0.060 | −0.173 ± 0.012 | 1.092 ± 0.013 | −0.009 ± 0.005 | 0.080 ± 0.037 | 0.023 ± 0.025 |
| 10 | 4.0 | 200 | 1.349 ± 0.049 | −0.194 ± 0.014 | 0.260 ± 0.058 | −0.182 ± 0.012 | 1.089 ± 0.013 | −0.013 ± 0.005 | 0.051 ± 0.020 | −0.000 ± 0.010 |
| 10 | 5.0 | 0 | 1.651 ± 0.086 | | 0.542 ± 0.104 | | 1.110 ± 0.031 | | 0.159 ± 0.019 | 0.072 ± 0.042 |
| 10 | 5.0 | 100 | 1.431 ± 0.069 | −0.220 ± 0.033 | 0.327 ± 0.090 | −0.214 ± 0.031 | 1.104 ± 0.026 | −0.006 ± 0.006 | 0.062 ± 0.026 | −0.008 ± 0.025 |
| 10 | 5.0 | 200 | 1.413 ± 0.067 | −0.238 ± 0.036 | 0.311 ± 0.087 | −0.231 ± 0.034 | 1.102 ± 0.025 | −0.008 ± 0.007 | 0.058 ± 0.011 | −0.001 ± 0.032 |

Fitted T₋/T₊ (ratio of means) on resonance, t_w = 0 / 100 / 200 (`*` = suspect fit, mostly a tail extrapolation):
W = 0: 1.88 / 1.70 / 1.69 (3.0), 2.94 / 2.50 / 2.48 (4.0), 5.1 / 4.0 / 4.0* (5.0); W = 5: 1.81 / 1.49 / 1.46,
2.62 / 1.99 / 1.93, 3.8 / 2.7 / 2.6*; W = 10: 4.7 / 2.7 / 2.6*, 8.2 / 4.0 / 3.8*, 12.2 / 5.5 / 5.2*.

## What the numbers say

1. **The narrow probe resonance relaxes, and it relaxes fast.** The tail ratio has a narrow peak at ω_d = ω_c (width
   ≈ ±0.04 MHz) on a broad background. After 100 μs of bath-only wait the narrow excess keeps 40–48 % of its t_w = 0
   value at W = 0, 48–51 % at W = 5 and 59–61 % at W = 10; from 100 to 200 μs it falls only by another 1–3 % of the
   t_w = 0 value (1–4 %). Every paired change of κ₊/κ₋ at 100 μs is 4–14 σ.
   So most of what relaxes does so within 100 μs, and the rest is stable on 100–200 μs.
2. **The broad background barely changes:** −0.031 to +0.002 (about 2 % of its value at most). The cooling asymmetry that is
   not tied to the exact cooling frequency survives the wait.
3. **The fraction that survives grows with W** (≈ 0.42 at W = 0, 0.49 at W = 5, 0.60 at W = 10 at t_w = 100) and does
   not depend on ω_c at fixed W within the errors.
4. **Spectrum.** At W = 5 and 10 the S/S₀ features at ±ω_c (dip at −ω_c, peak at +ω_c, on top of a broad tilt) shrink
   within 100 μs: the depth by 40–100 % (least at W = 10, 4.0 MHz: 0.128 → 0.080, then 0.051 at 200 μs), the
   peak by 65–100 %; the broad tilt flattens too. At W = 0 the dip at 4.0 and 5.0 MHz changes little
   (0.158 → 0.132 ± 0.10, 0.108 → 0.083 ± 0.013): it sits on the notch near −4.2 MHz that is present for every ω_c at
   W = 0 and does not relax. At W = 0, ω_c = 3.0 there is no significant dip at any t_w.
5. **Fitted ratio** falls with the wait as the tail ratio does (W = 10: 8.2 → 3.8 at 4.0), but the W = 10 and 5.0 MHz
   values rest on suspect fits; the tail ratio is the number to use.

## Limits

- Two waits only; the relaxation time of the narrow part is < 100 μs, not resolved. A t_w between 0 and 100 μs
  (e.g. 10, 30 μs) would resolve it.
- Spectrum hole statistics are noisy at W = 0 (E075's projection: 0.28–0.34, not readable at 50 states).
- W = 10 at 4.0 MHz: t_w = 0 from the July scan (GPU-generated states, init-averaged files), the waits from the
  sweep block-E states (equal to the December states to 1e-13, F2). The July W = 10 states were not compared with
  them state by state here; the paired change at that point assumes they are the same trajectories (same seeds,
  protocol and reset policy). Its Δ (−0.183 ± 0.013) is in line with 3.0 and 5.0 at W = 10.
