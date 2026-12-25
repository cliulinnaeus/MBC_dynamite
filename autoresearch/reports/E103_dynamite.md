# E103 (dynamite): does the share kept depend on the tail window of the probe's rates?

Tier A, data on disk only. This report was written before the dispatcher's prediction (queue.md E103, results.tsv
E103p) was opened.

- Script: `scripts/ar_E103_window.py`, numbers in `E103_numbers.json`. It runs in about 1 s on the cached probes
  (`mda.load_hr_probes`).
- Figure: `autoresearch/figures/E103_share_vs_window.png`, from notebook 04 section 11. The window list is a knob at the
  top of that section.

**Definition** (E090, unchanged apart from the window):
- κ = −ln[x(t₂)/x(t₁)]/(t₂ − t₁), and the tail ratio is κ₊/κ₋.
- Narrow excess = tail ratio at ω_d = ω_c minus the mean at ω_c ± 0.25 MHz. At ω_c = 4.0 MHz the probes are at 3.75,
  4.0 and 4.25 MHz.
- Share kept f = excess(t_w)/excess(0).
- Curves are averaged over the 10 realizations (309–318 × 50 initial states) before the tail ratio is taken.
- Errors: jackknife over the realizations, paired across t_w, across W, and across windows.
- Windows (t₁, t₂) = (4, 50), (4, 100), (4, 150), (4, 200) μs, plus (20, 200) μs. The time grid has every window end
  exactly.
- Check: the (4, 200) μs row reproduces E090 to every digit (0.441 ± 0.081, 0.492 ± 0.057, 0.607 ± 0.052).
- The same code gives 3.0 and 5.0 MHz at no extra cost, so they are included, and so is the mean over the three ω_c.

## 1. Share kept at ω_c = 4.0 MHz

| t_w | window (μs) | W = 0 | W = 5 | W = 10 | W10 − W0 | W10 − W5 |
|---|---|---|---|---|---|---|
| 100 | 4–50 | 0.413 ± 0.119 | 0.426 ± 0.071 | 0.539 ± 0.078 | +0.126 ± 0.099 | +0.113 ± 0.040 |
| 100 | 4–100 | 0.394 ± 0.113 | 0.443 ± 0.060 | 0.541 ± 0.071 | +0.147 ± 0.097 | +0.098 ± 0.046 |
| 100 | 4–150 | 0.428 ± 0.092 | 0.454 ± 0.063 | 0.551 ± 0.067 | +0.123 ± 0.082 | +0.097 ± 0.049 |
| 100 | 4–200 | 0.441 ± 0.081 | 0.492 ± 0.057 | 0.607 ± 0.052 | +0.166 ± 0.068 | +0.115 ± 0.039 |
| 100 | 20–200 | 0.450 ± 0.070 | 0.497 ± 0.056 | 0.619 ± 0.044 | +0.169 ± 0.056 | +0.123 ± 0.036 |
| 200 | 4–50 | 0.356 ± 0.127 | 0.400 ± 0.061 | 0.512 ± 0.078 | +0.156 ± 0.098 | +0.111 ± 0.048 |
| 200 | 4–100 | 0.393 ± 0.098 | 0.408 ± 0.060 | 0.522 ± 0.068 | +0.129 ± 0.085 | +0.114 ± 0.049 |
| 200 | 4–150 | 0.403 ± 0.086 | 0.412 ± 0.062 | 0.537 ± 0.062 | +0.135 ± 0.076 | +0.126 ± 0.045 |
| 200 | 4–200 | 0.420 ± 0.072 | 0.452 ± 0.053 | 0.588 ± 0.050 | +0.168 ± 0.059 | +0.137 ± 0.038 |
| 200 | 20–200 | 0.432 ± 0.061 | 0.462 ± 0.051 | 0.604 ± 0.042 | +0.172 ± 0.044 | +0.142 ± 0.032 |

Mean over the three ω_c, t_w = 100 μs (E090's pooled F):

| window (μs) | W = 0 | W = 5 | W = 10 | W10 − W0 | W10 − W5 |
|---|---|---|---|---|---|
| 4–50 | 0.364 ± 0.127 | 0.429 ± 0.066 | 0.542 ± 0.071 | +0.178 ± 0.101 | +0.112 ± 0.043 |
| 4–100 | 0.378 ± 0.114 | 0.441 ± 0.061 | 0.541 ± 0.067 | +0.163 ± 0.088 | +0.099 ± 0.043 |
| 4–150 | 0.418 ± 0.098 | 0.458 ± 0.060 | 0.552 ± 0.064 | +0.134 ± 0.080 | +0.094 ± 0.046 |
| 4–200 | 0.440 ± 0.088 | 0.494 ± 0.056 | 0.601 ± 0.053 | +0.161 ± 0.072 | +0.107 ± 0.040 |
| 20–200 | 0.444 ± 0.087 | 0.501 ± 0.056 | 0.614 ± 0.047 | +0.171 ± 0.069 | +0.113 ± 0.037 |

3.0 and 5.0 MHz are in the json and in the figure. At 3.0 MHz, W = 0 has the steepest window dependence (0.26 → 0.40
at t_w = 100 μs). At 5.0 MHz the W = 0 errors are 0.11–0.18.

## 2. Paired change with the window: f(window) − f(4–50 μs)

| ω_c | t_w | window | W = 0 | W = 5 | W = 10 |
|---|---|---|---|---|---|
| 4.0 | 100 | 4–100 | −0.019 ± 0.035 | +0.016 ± 0.021 | +0.002 ± 0.012 |
| 4.0 | 100 | 4–150 | +0.015 ± 0.043 | +0.027 ± 0.024 | +0.011 ± 0.013 |
| 4.0 | 100 | 4–200 | +0.028 ± 0.050 | +0.066 ± 0.028 | +0.068 ± 0.031 |
| 4.0 | 100 | 20–200 | +0.037 ± 0.059 | +0.070 ± 0.031 | +0.080 ± 0.042 |
| 4.0 | 200 | 4–200 | +0.065 ± 0.059 | +0.052 ± 0.021 | +0.077 ± 0.033 |
| 3.0 | 100 | 4–200 | +0.140 ± 0.042 | +0.069 ± 0.017 | +0.038 ± 0.021 |
| 5.0 | 100 | 4–200 | +0.059 ± 0.091 | +0.060 ± 0.025 | +0.072 ± 0.019 |

- Over 50 → 150 μs the share is flat within 0.03 at 4.0 MHz (≤ 1σ).
- The rise comes in the last step, 150 → 200 μs: +0.04 (W5) and +0.06 (W10), +0.01 at W0, giving +0.03 to +0.07 from 50 to 200 μs. That is about
  2σ at W = 5 and 10, and not resolved at W = 0.
- The same pattern holds at 5.0 MHz: W = 10 +0.072 ± 0.019, of which +0.022 by 150 μs.
- At 3.0 MHz, W = 0 rises steadily (+0.047, +0.106, +0.140 ± 0.042) and W = 10 only in the last step.
- Moving the start from 4 to 20 μs adds +0.00 to +0.03 (within error).

## 3. Numerator or denominator? (ω_c = 4.0 MHz)

| window (μs) | excess(0), W = 0 / 5 / 10 | excess(100), W = 0 / 5 / 10 | background(0), W = 0 / 5 / 10 |
|---|---|---|---|
| 4–50 | 0.092 ± 0.029 / 0.160 ± 0.026 / 0.267 ± 0.038 | 0.038 / 0.068 / 0.144 | 1.449 / 1.241 / 1.132 |
| 4–100 | 0.133 ± 0.034 / 0.201 ± 0.029 / 0.322 ± 0.040 | 0.052 / 0.089 / 0.174 | 1.473 / 1.237 / 1.112 |
| 4–150 | 0.170 ± 0.039 / 0.229 ± 0.031 / 0.363 ± 0.046 | 0.073 / 0.104 / 0.200 | 1.495 / 1.237 / 1.105 |
| 4–200 | 0.204 ± 0.042 / 0.265 ± 0.036 / 0.441 ± 0.062 | 0.090 / 0.130 / 0.268 | 1.512 / 1.237 / 1.102 |
| 20–200 | 0.237 ± 0.047 / 0.321 ± 0.044 / 0.596 ± 0.078 | 0.107 / 0.159 / 0.369 | 1.525 / 1.229 / 1.067 |

- **Both move, almost in proportion.** From 50 to 200 μs the zero-wait excess grows ×2.2 (W0), ×1.7 (W5), ×1.65
  (W10). The waited excess grows ×2.4, ×1.9, ×1.86.
- The narrow excess itself is a strongly window-dependent quantity: a longer window resolves a larger excess. But the
  share of it kept after the wait moves by only 0.03–0.07.
- The background moves by at most 0.06: up at W0 (1.45 → 1.51), flat at W5, down at W10 (1.13 → 1.10, and 1.07 with
  the 20 μs start).

## 4. Per seed at W = 10 (ω_c = 4.0 MHz, t_w = 100 μs)

| window | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4–100 | 0.78 | 0.66 | 0.27 | 0.62 | 0.09 | 0.23 | 0.66 | 0.34 | 0.65 | 0.26 |
| 4–200 | 0.80 | 0.68 | 0.35 | 0.64 | undef. | 0.32 | 0.66 | undef. | 0.66 | 0.45 |

- "undef." means the per-seed tail ratio is undefined (κ ≤ 0) at one of the three probe frequencies.
- **Weak five** (309, 310, 312, 315, 317): 0.62–0.78 at 100 μs and 0.64–0.80 at 200 μs. They are uniform as in E093,
  and the window changes each by ≤ 0.02.
- **The other five are not uniform** and lie lower: 0.09–0.34 at 100 μs, 0.32–0.45 at 200 μs. These are the more
  strongly coupled seeds. They carry the window dependence: 311 +0.08, 314 +0.09, 318 +0.19.
- The pooled share rises with the window because its strongly coupled seeds rise, not the weak five.
- On this statistic E093's "uniform across seeds" holds for the weak five only. E093 measured ln K on the weak five.
- t_w = 200 μs and 3.0 / 5.0 MHz are in the json. Seed 313 at 3.0 MHz gives meaningless ratios (14.9, −52.7) because
  its zero-wait excess is near 0.

## Answers

- **Share kept vs window.**
  - 50 → 150 μs: flat within 0.03.
  - 150 → 200 μs: +0.04 to +0.06 at W = 5 and 10, +0.01 at W = 0.
  - In total +0.03 to +0.07 (2σ at W = 5, 10) at 4.0 and 5.0 MHz. At 3.0 MHz, W = 0 rises +0.14 ± 0.04.
  - The ordering in W and the differences do not depend on the window: W10 − W0 = +0.12 to +0.17 and W10 − W5 =
    +0.10 to +0.14 at every window.
  - The 20 μs start gives the same as the 4 μs start within error.
- **Numerator or denominator.** Both grow ×1.65–2.4 with the window, nearly in proportion, so f barely moves. The
  background moves ≤ 0.06.
- **Run time:** about 1 s for all windows, W and ω_c on the cached probes.

## What does not fit

- The rise of f is concentrated in the last window step (150 → 200 μs) at W = 5 and 10 and at 4.0 and 5.0 MHz, not
  spread over the window length. A smooth "longer window resolves finer structure" should rise steadily.
- The per-seed table shows that the window dependence comes from the strongly coupled seeds, whose zero-wait excess is
  small. The weak five do not move.
- At 3.0 MHz, W = 0 rises steadily (0.26 → 0.40). This is the only case with a steady trend, and the least precise one.

## Against the dispatcher's prediction (E103p, queue.md row E103)

- The table was committed as 0d1e7d7 at 2026-12-24 19:49:54.
- queue.md row E103 and results.tsv row E103p were first opened at 19:49:57.
- Nothing was computed after opening them. The numbers are the table's, at t_w = 100 μs.

| line | prediction | found (4.0 MHz; 3.0, 5.0, mean over ω_c) | verdict |
|---|---|---|---|
| (a) | \|f(4–100) − f(4–200)\| ≤ 0.10 at each W | 4.0: 0.047 / 0.049 / 0.066 (W0/5/10), paired errors about 0.03–0.05. 3.0: 0.092 / 0.061 / 0.047. 5.0: 0.045 / 0.048 / 0.067. Mean over ω_c: 0.062 / 0.053 / 0.060 | **held** (3.0 MHz W = 0 is at 0.092, near the edge) |
| (b) | W0 < W5 < W10 at windows ending at 100, 150, 200 μs | holds in the central values at all three windows and all three ω_c. W10 > W5 is resolved (2–3σ), W5 > W0 is not (difference 0.02–0.11 against errors 0.06–0.12) | **held** in the central values; the lower half is not resolved |
| (c) | W10 − W0 in [0.08, 0.25] at 100, 150, 200 | 4.0: +0.147 ± 0.097, +0.123 ± 0.082, +0.166 ± 0.068. 3.0: +0.240, +0.189, +0.195. 5.0: +0.101, +0.091, +0.123. Mean over ω_c: +0.163, +0.134, +0.161 | **held**. The band is only about one error wide on each side, so the test is weak |

**Notes.**
- None of the three lines tests the question behind E103, i.e. whether f grows with the window. The answer to that is
  in section 2 above: flat from 50 to 150 μs, then +0.04 to +0.06 in the last step, carried by the strongly coupled
  seeds.
- That is consistent with (a) but would not have been caught by it. A steady rise of 0.05 per 50 μs would also pass (a).
- The Theorist's caution in E102 (the 100 μs shares are upper bounds on the infinite-wait level) concerns t_w, not the
  window. E103 does not test it: f at t_w = 200 μs lies 0.01–0.05 below t_w = 100 μs at every window.
