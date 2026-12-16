# E008 · density matrix · is the sharp echo typical or rare? Ten new seeds at L = 7

Date 2026-12-16. Tier A: local build, no source change, new data directory only.

## Answer

- **Typical in sign, very uneven in size.** The sharp echo is negative in 10 of 10 new seeds and 15 of 15 in all, at
  both W. Its size runs from 4 to 150 kHz.
- **The couplings alone fix the order.** Spearman ρ between measured size and the Theorist's tilt amplitude A, new
  seeds only: **+0.98 at W = 10, +0.92 at W = 0** (wrong below 0.6). Seed 320 is first at W = 10, second at W = 0.
- **|J₀ᵢ|max does as well:** +0.95 and +0.90. A and |J₀ᵢ|max are themselves correlated at +0.99, so this run cannot
  tell the tilt picture from "the nearest P1 sets the size".

## Question and prediction

Per-seed sharp echo for seeds 314–323. Predictions on file before the run: `E006_theorist.md` part 1 (commit 71e08b6,
17:08; the chains started at 18:01), and the dispatcher's weaker one in the task.

## Method

- 820 chains: seeds 314–323 × W = 0, 10 × 41 periods (T = 120…280 μs, step 4), m = 0 and m = 100, 0.2 μs.
  `scripts/run_period_scan.sh`, output `data/echo_Tscan_L7_newseeds/`. Seeds 309–313: the D2 scan, `data/echo_Tscan_L7/`.
- Checks before the run: the exporter reproduces the stored seed-311 files byte for byte, and one chain reproduces
  its D2 counterpart exactly.
- Statistic as in D2 and E003, coded before the new data were looked at: NV energy, 20 μs running mean removed, single
  sample at exactly t = T, mean over the 41 periods. Broad: the same over ±1 μs. Background: rms of the seed's own
  profile 4–9 μs away from T.
- Analysis: `MBC_density_matrix/tools/autoresearch_E008.py`.

## Figures

| file | shows |
|---|---|
| `figures/E008_measured_vs_predicted.png` | measured against predicted size, all 15 seeds labelled, both W, bars = background |
| `figures/E008_profiles_new_seeds.png` | NV profile within ±3 μs of T for the ten new seeds at both W, with the m = 0 control and the background band |

## Results (m = 100, kHz)

| seed | \|J₀ᵢ\|max (MHz) | A | W = 10: pred. | sharp | broad | backgr. | W = 0: pred. | sharp | broad | backgr. |
|---|---|---|---|---|---|---|---|---|---|---|
| 309 | 2.08 | 150 | (−6) | −5.2 | −2.5 | 1.4 | (−15) | −16.4 | −0.7 | 1.8 |
| 310 | 2.50 | 198 | (−9) | −7.1 | −2.9 | 2.3 | (−20) | −21.8 | +3.5 | 3.7 |
| 311 | 17.40 | 1607 | (−132) | −140.3 | −7.3 | 27.6 | (−161) | −115.5 | −3.4 | 24.7 |
| 312 | 4.04 | 440 | (−25) | −54.8 | −7.3 | 6.4 | (−44) | −46.5 | +4.6 | 6.8 |
| 313 | 11.32 | 1275 | (−98) | −64.0 | −3.0 | 14.1 | (−127) | −123.9 | −5.5 | 34.8 |
| 314 | 0.95 | 56 | −2 | −4.4 | −1.5 | 0.7 | −6 | −6.0 | −0.1 | 1.5 |
| 315 | 1.80 | 155 | −6 | −14.9 | −0.3 | 5.9 | −15 | −24.9 | +5.1 | 4.5 |
| 316 | 2.25 | 175 | −8 | −14.6 | −6.9 | 2.5 | −18 | −30.9 | +1.1 | 8.2 |
| 317 | 4.09 | 466 | −27 | −17.8 | −1.2 | 5.5 | −47 | −53.0 | +3.5 | 12.4 |
| 318 | 5.12 | 578 | −35 | −69.4 | −21.9 | 41.5 | −58 | −93.6 | +10.8 | 15.9 |
| 319 | 4.36 | 478 | −28 | −32.9 | −1.5 | 8.0 | −48 | −25.3 | +1.6 | 15.3 |
| 320 | 23.55 | 1774 | −150 | −127.3 | −2.7 | 30.6 | −177 | −141.8 | −7.3 | 30.1 |
| 321 | 5.66 | 647 | −41 | −84.9 | −11.7 | 19.9 | −65 | −148.7 | −0.2 | 44.8 |
| 322 | 0.70 | 24 | −1 | −3.8 | −2.9 | 0.6 | −2 | −6.0 | −5.1 | 1.3 |
| 323 | 0.64 | 27 | −1 | −12.5 | −10.5 | 2.3 | −3 | −10.5 | −8.9 | 1.5 |

Brackets: calibration seeds, not a prediction.

| | W = 10: mean ± sem | median | negative | W = 0: mean ± sem | median | negative |
|---|---|---|---|---|---|---|
| new 10 | −38.2 ± 13.2 | −16.3 | 10/10 | −54.1 ± 17.3 | −28.1 | 10/10 |
| all 15 | −43.6 ± 11.7 | −17.8 | 15/15 | −57.7 ± 13.4 | −30.9 | 15/15 |
| all 15, control subtracted | −43.9 ± 11.1 | −29.9 | 15/15 | −60.4 ± 15.0 | −26.2 | 15/15 |
| all 15, broad | −5.6 ± 1.5 | −2.9 | 15/15 | −0.1 ± 1.4 | −0.1 | 8/15 |

The echo exceeds twice the seed's background in 14 of 15 seeds at each W (not 318 at W = 10, not 319 at W = 0).

Measured order, W = 10: 320, 321, 318, 319, 317, 315, 316, 323, 314, 322. W = 0: 321, 320, 318, 317, 316, 319, 315, 323,
322, 314. Spearman with the predicted order:

| | W = 10: A | \|J₀ᵢ\|max | W = 0: A | \|J₀ᵢ\|max |
|---|---|---|---|---|
| new 10 | +0.98 | +0.95 | +0.92 | +0.90 |
| new 10, control subtracted | +0.99 | +0.96 | +0.94 | +0.93 |
| all 15 | +0.93 | +0.90 | +0.93 | +0.92 |

## Against the predictions

| prediction (E006) | W = 10 | W = 0 |
|---|---|---|
| ρ ≥ 0.8, wrong below 0.6 | 0.98, **holds** | 0.92, **holds** |
| 320 largest, wrong if not in the top two | first, holds | second (321 is first), not wrong |
| groups A > 400 above A < 200, wrong if > 2 of 25 pairs reversed | 0, holds | 1, holds |
| sign negative in ≥ 9 of 10 | 10, holds | 10, holds |
| size within range for ≥ 5 of the 7 seeds with A ≥ 150 | 7 of 7, holds | **2 of 7, fails** (315 and 318 miss by 1 %; 316 and 321 above, 319 below) |
| 314, 322, 323 below 10 (12) kHz | **323 fails** at 12.5 | holds |
| fast frequency within 10 % (320: 20 %) | 7 of 9; 320 fails | 7 of 9; 320 holds |

- **Order passes, size at W = 0 fails.** By E006's own rule, the factor 0.10 goes and the picture stays.
- **322 and 323 show no fast oscillation.** Their echo is a smooth dip several μs wide, so most of their "sharp" value is
  the broad part. The single sample does not separate the two in weak-tilt seeds.
- **Frequency.** Estimated from the spectrum within ±3 μs of T, resolution about 0.2 cycles/μs. It follows the predicted
  f (0.64 to 2.0) and is not 0.64 in every seed. Failures: 323 (no line, the peak is the slow dip), 321 (−12 % at
  W = 10, a second line at 0.46 at W = 0), 320 at W = 10 (peak at 2.5, which is the Nyquist limit of 0.2 μs steps, so not a
  measurement).
- Dispatcher's prediction (≥ 8 of 10 negative, median −5 to −65): holds at both W.

## Added after seeing the data

- **Is the rank correlation just noise size?** The background also grows with A (ρ = +0.92, +0.99), and even the m = 0
  control gives ρ = +0.50, +0.71 in size. So ρ of |S| alone is not a clean test. What noise cannot give is the sign: the
  control is negative in 8 and 6 of 15 seeds, the echo in 15 and 15, at a median of 4.3 and 4.7 times the background.
  Relative to its background the echo does **not** grow with A (ρ = −0.27, −0.43 for 15 seeds). My reading, not tested: the coupling sets how
  strongly the NV oscillates; a roughly common share of that is phase-locked to the reset period.
- **W dependence with 15 seeds.** Paired S(W = 0) − S(W = 10) = −14.1 ± 6.2 kHz, median −11.2, larger at W = 0 in 11 of 15
  seeds. With five seeds E004 could not resolve this (−10.5 ± 14.2). 2.3 sem, not a planned test: a hint that the sharp
  echo is stronger without disorder.

## Consequence for D2

"Two of five seeds carry the sharp part" was a sample of a broad distribution, not two odd seeds. With 15 seeds the three
largest hold 54 % (W = 10) and 48 % (W = 0) of the summed size. D2's mean (−54 at m = 100) stays inside the error of the
15-seed mean (−43.6 ± 11.7). Quote the median, −18, and the mean together.

## The question on reset outcomes

**C++ code: no. With an analysis script: yes, without touching `src/`.**

- `apply_nv_reset` always sums both outcomes, and a run cannot start from a saved state. A branch cannot be followed there.
- At L = 7 the state is 128 × 128, so a Python script can do it. `-save_final_state` gives ρ just before reset number m. The
  script projects it on the NV |−X⟩ and |+X⟩ outcomes (weights p₋ and p₊, the second followed by the flip), evolves each branch
  with H built from the exported couplings, and reads the echo at t = T.
- **Built-in check:** p₋ × branch₋ + p₊ × branch₊ must reproduce the recorded non-selective curve to rounding.
- **Cost (estimate):** outcome of the last reset, all earlier ones averaged: about 5 min of chains for 15 seeds × 2 W × 41
  periods, plus about 1 min of Python. Fits tier A. Following full outcome records over many resets is also possible by
  sampling records in the same script, roughly 0.1–0.3 s per record of 100 resets.
- Caveat: H is then built a second time, in Python. The check above covers it.

## Verdict

Supports E006 in order, group split and sign at both W, and in size at W = 10. Contradicts its size factor at W = 0. Does
not separate the tilt amplitude from |J₀ᵢ|max.

## Caveats

- L = 7 and one concentration. The seed-to-seed spread is the spread of the nearest P1 distance in a six-spin bath.
- 0.2 μs steps undersample seed 320 away from t = T; the sample at T itself is exact.
- "W = 10" is one disorder draw per seed, "W = 0" the same positions without disorder.
- Cost: 9.7 min of runs at 4 processes, about 12 min in all.

## Next

Tier A, about 10 min: the outcome-resolved echo for the last reset, as described above.
