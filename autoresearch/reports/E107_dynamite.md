# E107 (dynamite): the echo at t = T in the L = 17 probe curves

Tier A, data on disk only. This report was written before the Theorist's prediction (E106_theorist.md section 1,
results.tsv E106p) was opened.

- Script: `scripts/ar_E107_echo.py`, numbers in `E107_numbers.json`. It runs in about 1 s on the cached probes.
- Figure: `autoresearch/figures/E107_echo_L17.png`, from notebook 04 section 12. The knobs `FIT`, `T_EXT`, `WD_ON` and
  `WD_OFF` are at the top of that section.

**Data.**
- `mda.load_hr_probes`: cooling at 4.0 MHz; probe at 3.75, 4.0 and 4.25 MHz; W = 0, 5, 10; waits 0 and 100 μs;
  r309–318.
  - The zero-wait entries at W = 0 and 5 come from the December fine scan (`results/detect_cycle1_W{W}_Omega{d}_*`,
    per initial state).
  - At W = 10 they come from the July files (GPU dir, `detect_cycle1_W10_Omega{d}_*`, init-averaged per realization).
- **Grid:** 0 to 200 μs in steps of **2 μs** (101 points). The cycle length T = 200 μs is the last stored point.
- x±(t) = E_NV(t)/E_NV(0) of the ±X probe, with the curves averaged over the 10 realizations, as in E090 and E103.
- Errors: jackknife over the realizations, with the fit redone in each sample.

## 1. The curves near t = T (cooling and probe at 4.0 MHz, unless stated)

**(a) Straight line in ln x fitted on 100–180 μs, deviation at 200 μs** (the definition asked for):

| W | t_w | x−: 4.0 | x−: 3.75 / 4.25 | x+: 4.0 | x+: 3.75 / 4.25 |
|---|---|---|---|---|---|
| 0 | 0 | +0.018 ± 0.004 (5.1σ) | +0.020 / +0.014 | +0.027 ± 0.006 (4.4σ) | +0.031 / +0.021 |
| 0 | 100 | +0.018 ± 0.003 (5.6σ) | +0.020 / +0.015 | +0.025 ± 0.006 (4.5σ) | +0.030 / +0.021 |
| 5 | 0 | +0.022 ± 0.006 (3.8σ) | +0.015 / +0.014 | +0.027 ± 0.008 (3.3σ) | +0.020 / +0.018 |
| 5 | 100 | +0.021 ± 0.005 (4.2σ) | +0.016 / +0.015 | +0.022 ± 0.006 (3.8σ) | +0.020 / +0.018 |
| 10 | 0 | +0.015 ± 0.006 (2.8σ) | +0.005 / +0.005 | +0.014 ± 0.006 (2.3σ) | +0.005 / +0.006 |
| 10 | 100 | +0.015 ± 0.005 (3.1σ) | +0.005 / +0.005 | +0.011 ± 0.004 (2.6σ) | +0.005 / +0.006 |

- **This deviation is mostly not a narrow feature.** The straight line leaves a U-shaped residual inside its own fit
  range (figure), so ln x is convex over 100–200 μs.
- The curvature continues smoothly to 200 μs at every probe frequency and in both curves, with the same size off
  resonance at W = 0 and 5.

**(b) The narrow part: deviation of the last point from a parabola in ln x fitted on 100–198 μs.**

| W | t_w | x−: 4.0 | x+: 4.0 | 3.75 and 4.25, both curves |
|---|---|---|---|---|
| 0 | 0 | +0.0023 ± 0.0022 (1.0σ) | +0.0026 ± 0.0024 (1.1σ) | −0.0016 to +0.0002 |
| 0 | 100 | +0.0010 ± 0.0013 | +0.0001 ± 0.0014 | −0.0012 to −0.0005 |
| 5 | 0 | +0.0062 ± 0.0047 (1.3σ) | +0.0079 ± 0.0067 (1.2σ) | −0.0019 to −0.0008 |
| 5 | 100 | +0.0047 ± 0.0041 | +0.0038 ± 0.0041 | −0.0010 to −0.0001 |
| 10 | 0 | +0.0075 ± 0.0050 (1.5σ) | +0.0084 ± 0.0057 (1.5σ) | −0.0016 to −0.0008 |
| 10 | 100 | +0.0065 ± 0.0042 (1.5σ) | +0.0053 ± 0.0037 (1.4σ) | −0.0015 to −0.0006 |

- **There is a one-point step at t = T on resonance only.** It is positive at all six (W, t_w) on resonance, and
  absent or slightly negative at 3.75 and 4.25 MHz.
- It is **the same in x− and x+**, and of similar size at t_w = 0 and 100 μs.
- Pooled it is only 1–1.5σ, because two seeds carry it (item 3). It is resolved in those seeds, but they are what
  makes the jackknife error large.

**(c) A broader part, in x− on resonance at W = 10.** From about 188 μs, x− at 4.0 MHz rises above x− at 4.25 MHz.
- Deviation from the line, in units of 10⁻³, at 4.0 against 4.25 MHz:

  | t (μs) | 190 | 194 | 196 | 198 |
  |---|---|---|---|---|
  | x− | 4.7 against 3.5 | 5.9 against 4.1 | 7.9 against 4.8 | 7.6 against 5.1 |
  | x+ | 3.0 against 3.8 | 3.4 against 4.0 | 5.5 against 4.9 | 6.0 against 5.4 |

- At W = 0 and 5 no such on/off difference is visible before 200 μs.

## 2. Split of the change between the windows 4–150 and 4–200 μs (4.0 MHz)

| W | t_w | Δ ln κ₊ | Δ ln κ₋ | Δ ln(κ₊/κ₋) | Δ narrow excess | κ₋ part | κ₊ part | remainder |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | −0.130 ± 0.017 | −0.160 ± 0.019 | +0.030 ± 0.007 | +0.034 ± 0.006 | +0.049 ± 0.014 | −0.011 ± 0.007 | −0.004 |
| 0 | 100 | −0.132 ± 0.016 | −0.155 ± 0.018 | +0.023 ± 0.007 | +0.017 ± 0.004 | +0.021 ± 0.007 | −0.002 ± 0.004 | −0.001 |
| 5 | 0 | −0.182 ± 0.017 | −0.205 ± 0.019 | +0.024 ± 0.004 | +0.036 ± 0.007 | +0.095 ± 0.024 | −0.042 ± 0.013 | −0.017 |
| 5 | 100 | −0.177 ± 0.014 | −0.199 ± 0.016 | +0.022 ± 0.003 | +0.027 ± 0.005 | +0.052 ± 0.015 | −0.017 ± 0.007 | −0.008 |
| 10 | 0 | −0.221 ± 0.019 | −0.271 ± 0.025 | +0.049 ± 0.011 | +0.078 ± 0.018 | +0.205 ± 0.054 | −0.084 ± 0.024 | −0.043 |
| 10 | 100 | −0.213 ± 0.014 | −0.260 ± 0.021 | +0.047 ± 0.010 | +0.068 ± 0.015 | +0.137 ± 0.039 | −0.042 ± 0.016 | −0.027 |

How the split is made:
- κ₋ part = the excess with κ₋ from the 4–200 window and κ₊ from 4–150, minus the 4–150 excess.
- κ₊ part = the reverse.
- remainder = what the two parts leave unexplained of the total change.

- **Both rates fall with the longer window** (the curvature of 1a), and κ₋ falls more.
- **The κ₋ side carries the rise of the narrow excess.** The κ₊ side partly offsets it.

**How much of the step is the last point?** Windows ending at 196, 198 and 200 μs:

| W | zero-wait excess, 4–196 / 4–198 / 4–200 | share kept f (t_w = 100 μs) | step 198 → 200: excess, f (paired) |
|---|---|---|---|
| 0 | 0.197 / 0.195 / 0.204 | 0.431 / 0.433 / 0.441 | +0.008 ± 0.005, +0.009 ± 0.012 |
| 5 | 0.260 / 0.260 / 0.265 | 0.479 / 0.483 / 0.492 | +0.005 ± 0.003, +0.010 ± 0.009 |
| 10 | 0.427 / 0.424 / 0.441 | 0.594 / 0.595 / 0.607 | +0.017 ± 0.009, +0.012 ± 0.009 |

- With E103's 4–150 values (excess 0.170 / 0.229 / 0.363, f 0.428 / 0.454 / 0.551), most of the 150 → 200 step is
  already there at 198 μs.
- At W = 10 the excess goes 0.363 → 0.424 by 198 μs, then +0.017 at 200. The share kept goes 0.551 → 0.595, then
  +0.012.
- **The one-point step at t = T is 2–4 % of the zero-wait narrow excess** and +0.01 of the share kept (≤ 1σ).

## 3. Per seed at W = 10, zero wait, 4.0 MHz

Deviation of the last point from the 100–180 μs line, in units of the rms residual of that seed's fit. July files
are init-averaged, so there is no per-seed jackknife.

| seed | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 |
|---|---|---|---|---|---|---|---|---|---|---|
| x− | +0.006 (7.0) | +0.008 (5.9) | +0.026 (9.1) | +0.006 (4.7) | **+0.245 (8.1)** | +0.018 (6.3) | +0.005 (6.1) | **+0.140 (9.0)** | +0.006 (5.4) | +0.027 (5.7) |
| x+ | +0.003 (2.7) | +0.005 (8.7) | −0.005 (−1.0) | +0.005 (6.9) | **+0.295 (7.9)** | +0.021 (5.9) | +0.007 (5.5) | **+0.164 (8.8)** | +0.006 (5.2) | +0.026 (4.7) |

- **313 and 316 jump at the last point.** In ln x, by 0.14–0.29 at 4.0 MHz; the point at 198 μs is 0.04 (x−).
- The jump is equal in x− and x+, and the same at t_w = 100 μs (+0.11 to +0.20).
- At 4.25 MHz these seeds show no jump (−0.007 to −0.016).
- 311, 314 and 318 step by 0.02–0.03. 311's step is in x− only.
- The weak five step by 0.005–0.008, which is mostly the smooth curvature of 1a.
- These two seeds (313, 316) each have a P1 next to the NV (E100: (b_i − b_j)² up to 44–76 MHz²).

## 4. Earlier peaks (K9, K13, N3) with the window ending at 150 μs

All of these runs stored the full curve on the same 2 μs grid. The data are the cached `mda.load_probes` entries:
- `sweep` = K13 blocks B, C: `results/detect_W{W}_Oc{2.121,3.536}_Od*_reset{p,m}X`, r309–318 × 50.
- `dec_fine` = N3 at W = 0 and 5: `results/detect_cycle1_W{W}_Omega*_reset{p,m}X`.
- `jul_coarse` / `jul_fine` = K9 and N3 at W = 10: GPU dir `detect_cycle1_*`, 112–150 realizations, init-averaged.

Values are from the pooled curves.

| W | source, ω_c | n | TR on resonance 150 → 200 | narrow excess 150 → (198) → 200 | contrast K 150 → 200 | TR ≥ 0.5 MHz off, median |
|---|---|---|---|---|---|---|
| 0 | sweep, 3.0 | 10 | 1.669 → 1.730 | 0.174 → (0.216) → 0.217 | 1.118 → 1.146 | 1.491 → 1.509 |
| 0 | dec_fine, 4.0 | 10 | 1.665 → 1.716 | 0.170 → (0.195) → 0.204 | 1.101 → 1.124 | 1.482 → 1.500 |
| 0 | jul_coarse, 4.0 | 150 | 1.755 → 1.805 | (no ±0.25 probes) | 1.110 → 1.131 | 1.581 → 1.596 |
| 0 | sweep, 5.0 | 10 | 1.660 → 1.695 | 0.177 → (0.199) → 0.208 | 1.121 → 1.140 | 1.469 → 1.479 |
| 5 | sweep, 3.0 | 10 | 1.415 → 1.454 | 0.232 → (0.266) → 0.269 | 1.200 → 1.230 | 1.170 → 1.173 |
| 5 | dec_fine, 4.0 | 10 | 1.466 → 1.501 | 0.229 → (0.260) → 0.265 | 1.174 → 1.203 | 1.220 → 1.221 |
| 5 | jul_coarse, 4.0 | 149 | 1.498 → 1.541 | 0.213 → (0.247) → 0.252 | 1.177 → 1.206 | 1.271 → 1.276 |
| 5 | sweep, 5.0 | 10 | 1.527 → 1.556 | 0.256 → (0.277) → 0.284 | 1.211 → 1.233 | 1.250 → 1.249 |
| 10 | sweep, 3.0 | 10 | 1.496 → 1.594 | 0.388 → (0.467) → 0.488 | 1.369 → 1.463 | 1.078 → 1.075 |
| 10 | jul_coarse, 4.0 | 150 | 1.484 → 1.559 | 0.352 → (0.414) → 0.432 | 1.345 → 1.418 | 1.096 → 1.094 |
| 10 | jul_fine, 4.0 | 150 | 1.484 → 1.559 | 0.353 → (0.415) → 0.433 | 1.289 → 1.363 | 1.104 → 1.101 |
| 10 | sweep, 5.0 | 10 | 1.567 → 1.651 | 0.450 → (0.503) → 0.542 | 1.423 → 1.505 | 1.087 → 1.085 |

- With the window ended at 150 μs, the narrow excess is 0.80–0.83 of its 200 μs value at W = 10, 0.85–0.90 at W = 5,
  and 0.80–0.85 at W = 0.
- The background (TR ≥ 0.5 MHz off) changes by ≤ 0.02.
- The last point alone (198 → 200) is +0.001 to +0.009 at W = 0 and 5, and +0.018 to +0.039 at W = 10 (4–7 % of the
  peak).
- K9's on-resonance TR at W = 10 (1.80 in K9, which uses the mean of per-realization ratios) would be lower by about
  0.08 with the 150 μs window. In the pooled form shown here it goes 1.559 → 1.484.

## 5. A stored probe curve past t = T

- **Data:** `../MBC_dynamite_gpu/results/cool_cycle15_t400_W10_Omega2.828` and `cool_cycle15_t600_W10_Omega2.828`
  (July GPU, W = 10, 4.0 MHz, 150 realizations, init-averaged).
- It is −X followed by 400 or 600 μs of drive at 4.0 MHz, starting from the state after cycle 14 (each cycle 200 μs).
  This is the x− curve only; there is no +X counterpart. The 0–400 μs parts of the two runs are identical.
- **Around t = 200** (line fitted on 100–180 μs):
  - a bump over 188–212 μs: +0.005 to +0.013, 3–5σ;
  - t = 200 itself: +0.010 ± 0.007;
  - then a dip at 228–236 μs: −0.003 to −0.006, about −3 to −4σ;
  - back on the line at 240.
- **Around t = 400** (line fitted on 300–380 μs): **a single point at t = 400 μs, +0.221 (8.6σ)**, with 396 and 404 μs
  on the line (≤ 0.002).
- So the far side of the T = 200 feature in this run is a broad bump of about ±12 μs, followed by an undershoot. The
  large one-point spike in this run is at 2T, not at T.

## Answers

1. **Is it a narrow feature at t = T, and in which curve?** Yes and no.
   - Narrow part: a one-point step at exactly t = T, on resonance only, equal in x− and x+, of +0.002 (W0) to
     +0.005–0.008 (W5, W10) pooled. It is carried by the two seeds with a P1 next to the NV.
   - Broader part: in x− on resonance at W = 10, from about 188 μs.
   - The large deviation from a straight-line extrapolation (+0.011 to +0.027, 2–6σ) is smooth curvature, present
     off resonance too.
2. **How much of the probe peak is it?**
   - The one-point step at t = T: 2–4 % of the zero-wait narrow excess in the hole-relaxation probes, 4–7 % at W = 10
     in the K13 sweep data, and +0.01 of the share kept.
   - The whole change from the 150 μs to the 200 μs window: 10–20 % of the narrow excess. Most of it is already there
     at 198 μs and comes through κ₋.
   - The share kept moves 0.551 → 0.595 → 0.607 (W = 10; windows 150 / 198 / 200 μs).

## What does not fit

- In the long run (cycle 15) the one-point spike is at t = 400 = 2T (+0.22), while t = T shows only a ±12 μs bump.
  In the hole-relaxation probes the spike is at T.
  - The two probes start differently: after cycle 1 from |−X⟩ ⊗ Haar, against after cycle 14.
  - The 2 μs grid cannot resolve a spike narrower than 2 μs, so its size at either time depends on where the grid
    falls.
- The pooled one-point step is not resolved (1–1.5σ), because it rests on two seeds.
- The step is equal in x− and x+, yet the narrow excess moves through κ₋. That is because κ₋ < κ₊ on resonance: the
  same shift of ln x(T) moves ln κ₋ more.

## Against the Theorist's prediction (E106p, `E106_theorist.md` section 1)

- The table was committed as 8bc09d2 at 2026-12-24 20:28:51.
- `E106_theorist.md` and results.tsv row E106p were first opened at 20:28:56.
- **Added after opening:** item 8 in `ar_E107_echo.py` / `E107_numbers.json`. It splits the last-point step (windows
  4–198 → 4–200 μs) into κ₊ and κ₋, because the 150 → 200 split of item 2 is dominated by the smooth curvature,
  which is not the echo.

Item 8 (4.0 MHz):

| W | t_w | Δ ln κ₊ | Δ ln κ₋ | Δ ln(κ₊/κ₋) | −Δ ln κ₋ / Δ ln(κ₊/κ₋) |
|---|---|---|---|---|---|
| 0 | 0 | −0.009 ± 0.003 | −0.013 ± 0.005 | +0.004 ± 0.002 | 3.2 |
| 0 | 100 | −0.007 ± 0.002 | −0.010 ± 0.003 | +0.003 ± 0.002 | 3.6 |
| 5 | 0 | −0.016 ± 0.008 | −0.019 ± 0.009 | +0.003 ± 0.001 | 7.3 |
| 5 | 100 | −0.013 ± 0.006 | −0.016 ± 0.007 | +0.004 ± 0.002 | 4.4 |
| 10 | 0 | −0.028 ± 0.013 | −0.039 ± 0.018 | +0.011 ± 0.006 | 3.5 |
| 10 | 100 | −0.021 ± 0.009 | −0.032 ± 0.014 | +0.012 ± 0.006 | 2.7 |

| E106 claim | found | verdict |
|---|---|---|
| The bump is the echo of D1 for x₋: a raised x₋(T), narrow in t | a one-point step at t = T on resonance (item 1b), < 2 μs wide (one sample) | **held** for x₋, but see the next row |
| x₊(T) moves little; the bump is not symmetric in the probe's sign | the step in ln x is the same in x₊ as in x₋: +0.0084 against +0.0075 (W10), +0.0079 against +0.0062 (W5); in seeds 313/316, x₊ +0.29/+0.16 against x₋ +0.25/+0.14. \|Δ ln κ₊\| is 0.64–0.86 of \|Δ ln κ₋\| | **refuted**: x₊(T) is raised as much as x₋(T) |
| Line: ≥ 2/3 of Δ ln(κ₊/κ₋) at t_end = T from κ₋; refuted if κ₊ carries half or more | all of the rise of ln(κ₊/κ₋) comes from κ₋ (2.7–7.3 times the net). κ₊ moves the other way and cancels 64–86 % of κ₋'s change. On 150 → 200 (item 2) likewise: κ₋ part +0.05 to +0.20 of the excess, κ₊ part −0.01 to −0.08 | **held in its letter**. The reason is not the one argued: both curves are raised by the same Δ ln x, and κ₋ < κ₊ makes ln κ₋ move more |
| Narrow in probe frequency: adds to the narrow excess, not to the background | the step is absent at 3.75 and 4.25 MHz (−0.002 to +0.000), in both curves, every W and t_w. The predicted scale of 0.05–0.1 MHz is not tested (no probe between 4.0 and ±0.25 is used here) | **held** at ±0.25 MHz |
| The echo stays at t = T after a detached wait | at t_w = 100 μs the step is at t = 200 μs, of similar size (W10: +0.0065 against +0.0075 in x₋) | **held** |
| A weaker second echo at 2T | in the cycle-15 run (item 5), a single point at t = 400 = 2T is +0.22 (8.6σ), while t = T shows a ±12 μs bump without a resolved spike (+0.010 ± 0.007) | **not as predicted**: at 2T it is stronger, not weaker, in the one run that reaches 2T. That run starts after cycle 14, not cycle 1 |

**Notes.**
- **What is the echo's share of the peak?** The one-point step is 2–4 % of the zero-wait narrow excess (hole-relaxation
  probes) and 4–7 % at W = 10 in the K13 sweep data.
- The rest of the change between the 150 μs and 200 μs windows (10–20 % of the excess) is not the echo:
  - it is smooth curvature, mostly present by 198 μs;
  - in x₋ at W = 10 it comes with an on-resonance excess from about 188 μs.
  - Whether that broader x₋ part belongs to the echo at L = 17 (an echo a few μs wide, with D1's "few μs") cannot be
    told from a 2 μs grid. It is about 10 μs wide here.
- **The echo rests on the two seeds with a P1 next to the NV (313, 316).** This fits a refocusing whose detuning range
  is set by the strongest NV–P1 coupling. It also means that the pooled step at L = 17 is not resolved (1–1.5σ).
