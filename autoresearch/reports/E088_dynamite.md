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

## Comparison with the Theorist's prediction (E089), written after the table above was committed (211e1da)

Computed with E089's own statistics (weak five 309, 310, 312, 315, 317 pooled; control windows ±1 MHz; K = tail
ratio on resonance over the median at |ω_d − ω_c| ≥ 0.06 MHz). Script `scripts/ar_E088_vs_E089.py`, numbers
`E088_vs_E089_numbers.json`. Errors: jackknife over seeds, paired across t_w.

**Exact statements:** bath energy constant in the wait — **held** (to 2e-12).

| Line | Predicted | Found (W = 10; W = 5 where read) | Verdict |
|---|---|---|---|
| S1 P(t_w) | 0.25–0.6 at W = 5, 10 | W = 10: 0.51, 0.45, 0.47 (t_w = 100; ω_c = 3, 4, 5), 0.43, 0.39, 0.39 (200), errors 0.04–0.12; W = 5: 0.34, 0.38, 0.31 / 0.30, 0.40, 0.19 ± 0.06 | **held** (one W = 5 value below the range, above the 0.15 refutation) |
| S2 n₋, n₊ fall alike | each 0.25–0.6 | W = 10: 0.58/0.49, 0.40/0.48, 0.77±0.34/0.18±0.11 (100); none differ by 3 errors. W = 5, 5.0: n₋(0) ≈ 0, not readable | **held** |
| S3 mark stays in place, same sign | dip −ω_c, peak +ω_c | signs kept at W = 5, 10 except W = 5, 5.0 (n₋(0) = −0.017) | **held** |
| S4 P(100) − P(200) | 0, below 0.05 | W = 10: +0.081 ± 0.024 (3.0), +0.06 ± 0.06, +0.08 ± 0.11 | **held by its wrong-if (< 0.15)**, but one 3.4σ fall at W = 10, 3.0 |
| S5 P(W10) − P(W5) | 0 within 0.25 | −0.01 to +0.21 | **held** |
| S6 broad tilt relative to zero wait | 0.85–1.1, wrong if < 0.7 | W = 0: 0.49–0.66; W = 5: 0.23–0.33; W = 10: 0.13–0.56 | **wrong.** The tilt read at the control windows falls by a third to nearly all, although the bath energy is conserved exactly |
| T1 peak survives | W = 5, 10 yes; W = 0 no peak before or after | yes at every ω_c (K = 1.31–1.47 at W = 10, 1.11–1.15 at W = 5). **W = 0 has a peak at zero wait** (ten-seed narrow excess 0.20–0.22 ± 0.04; weak-five K₀ = 1.12–1.15), and it falls as the others (ln K ratio 0.44–0.60) | **held at W = 5, 10; premise wrong at W = 0** |
| T2 ln K(t_w)/ln K(0) | 0.25–0.6, wrong if ≥ 0.85 | W = 10: 0.71, 0.73, 0.76 (100), 0.68, 0.71, 0.74 (200), ± 0.02–0.03; W = 5: 0.50–0.61 | **outside the range at W = 10, not refuted** |
| T3 [ln K ratio]/P | 1 ± 0.35, wrong if outside 0.5–1.6 by 3 errors | 1.39, 1.60, 1.63 (100), 1.58, 1.79, 1.87 (200), errors ≈ 0.3–0.4 | **missed (all above 1.35), not refuted**: the probe keeps more of its mark than the bare spectrum |
| T4 off-resonance level, Δ ln | 0 within 0.1 (0.2 at W = 0) | −0.023 to +0.004 | **held** |
| T5 peak position and width | at ω_c, width unchanged | at ω_c; 3 points above half height before and after, every case | **held** |
| T6 Δ ln K, 100 vs 200 μs | 0, wrong if > 3 errors at W = 10 | +0.010 ± 0.001, +0.008 ± 0.002, +0.014 ± 0.003 (paired) | **wrong by its criterion**; small (2–4 % of ln K(0)): a slow part keeps falling |
| T7 plateau ratio, strong five | flat in ω_d; excess keeps ≥ 2/3 | flat (on − off ≤ 0.013 after the wait); excess kept 0.78–0.97 (W = 0), 0.52–0.68 (W = 5), 0.48–0.60 (W = 10) | **flatness held; size wrong at W = 5, 10** (one value, W = 10, 3.0, 200 μs, below the even-odds half line) |
| Order P(3.0) ≤ P(4.0) ≤ P(5.0) | 0.3, 0.4, 0.5 | flat: 0.51, 0.45, 0.47 (W = 10, 100) | **not seen; not refuted** |
| Seed 318 peak falls as the five | guess | K 1.45 → 1.22 (4.0), 1.97 → 1.43 (5.0); 3.0 undefined at zero wait | **held** |
| Share of 315 above 312 | weak guess | 0.63 vs 0.44 (4.0), 0.71 vs 0.22 (3.0), 0.76 vs 0.14 (5.0) | **held** |

**The surprise of section 4** (probe peak whole at W = 10, T2 ≥ 0.85) **did not happen**, but the probe sits between
the two readings of section 2: it keeps 0.68–0.76 of ln K where the spectrum keeps 0.39–0.51.

**Section 2's central number held:** the share of the narrow spectral mark that survives is 0.4–0.5 at W = 10 and
0.3–0.4 at W = 5, the same at both waits within 0.1. Not predicted: the broad tilt does not survive (S6), the probe
peak keeps more than the spectrum (T3), and a small slow decline continues from 100 to 200 μs (T6, S4 at 3.0).
