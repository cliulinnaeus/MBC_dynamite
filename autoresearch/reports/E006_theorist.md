# E006 (Theorist): sharp echo of ten unseen seeds, and a check of the static-field prediction in K2

Written 2026-12-16. Part 1 was written before the density-matrix arm ran seeds 314 to 323.

## Part 1: prediction for seeds 314 to 323 at L = 7

**Question.** Is the size of the sharp echo set by the tilt amplitude of each seed?

**Short answer.** My picture fixes the **order** of the seeds and the **frequency** of the fast oscillation,
both from the couplings with no free number. It does **not** fix the size. The sizes below are calibrated on
the five seeds already measured, so treat the order as the prediction and the sizes as a calibrated guess.

### What is derived and what is calibrated

Derived (tilt model, 64 P1 z-configurations, ω = √2·Ω = 4 MHz):

- b = Σᵢ (J₀ᵢ/4)·sᵢ, ω_b = √(ω² + 4b²), sin²θ = 4b²/ω_b²
- tilt amplitude A = ⟨(ω/2)·sin²θ⟩: how far the NV energy can swing after a reset to −X
- fast frequency f = ⟨sin²θ·ω_b⟩ / ⟨sin²θ⟩ / 2π

Calibrated on seeds 309 to 313 (D2, L = 7, m = 100):

- **W = 10:** |S| = 0.00983·A^1.288 (log-log least squares; the five points scatter by a factor 1.7). The
  ratio |S|/A is not constant there: 0.035, 0.036, 0.125, 0.050, 0.087 for 309, 310, 312, 313, 311. My earlier
  "about a tenth" was too simple at W = 10.
- **W = 0:** |S| = 0.10·A. Per-seed values at W = 0 are not in `findings.md`; I read them by eye from the D2
  figure at m = 1000 (ratios 0.07 to 0.13). The m = 100 mean on file (−64.8) is within 4 % of the m = 1000 mean.

The order of the five known seeds by A is the order of their measured echo, but those were known to me.

### The table

Couplings built with the repo's geometry helpers, N_p1 = 6, 100 ppm, d_min = 1 nm. They reproduce the exported
files of seeds 309 to 313 to better than 1e-9 MHz. Script: `autoresearch/reports/E006_theorist_predict.py`
(numpy only, under a second). Numbers: `autoresearch/reports/E006_theorist_numbers.json`.

Sharp echo S = single 0.2 μs sample at t = T, kHz, after m = 100 resets, T = 200 μs.

| seed | max \|J₀ᵢ\| (MHz) | A (kHz) | f (cycles/μs) | S at W = 10 | range | S at W = 0 | range |
|---|---|---|---|---|---|---|---|
| 314 | 0.95 | 56 | 0.66 | −2 | above −10 | −6 | above −12 |
| 315 | 1.80 | 155 | 0.70 | −6 | −16 to −3 | −15 | −25 to −10 |
| 316 | 2.25 | 175 | 0.69 | −8 | −19 to −3 | −18 | −28 to −11 |
| 317 | 4.09 | 466 | 0.83 | −27 | −67 to −11 | −47 | −75 to −29 |
| 318 | 5.12 | 578 | 0.80 | −35 | −89 to −14 | −58 | −92 to −36 |
| 319 | 4.36 | 478 | 0.83 | −28 | −70 to −11 | −48 | −77 to −30 |
| 320 | 23.55 | 1774 | 2.00 | −150 | −376 to −60 | −177 | −284 to −111 |
| 321 | 5.66 | 647 | 0.93 | −41 | −103 to −16 | −65 | −104 to −40 |
| 322 | 0.70 | 24 | 0.64 | −1 | above −10 | −2 | above −12 |
| 323 | 0.64 | 27 | 0.65 | −1 | above −10 | −3 | above −12 |

Predicted order of |S|, largest first: **320, 321, 318, 319, 317, 316, 315, 314, 323, 322.**
Predicted mean over the ten: −30 kHz (W = 10), −44 kHz (W = 0). Predicted median: −17 and −32.

Ranges: a factor 2.5 either way at W = 10, a factor 1.6 at W = 0. For the three seeds with A below 60 kHz the
prediction is "below the per-seed noise", which I put at 10 kHz.

### What would count as wrong

Order (the real test):
- Spearman ρ between measured |S| and A over the ten seeds. I predict ρ ≥ 0.8 at each W. **Wrong if ρ < 0.6**
  at either W. The five smallest seeds may shuffle among themselves in the noise; that alone costs about 0.1.
- Two groups: each of the five seeds with A > 400 kHz (317, 318, 319, 320, 321) has a larger |S| than each of
  the five with A < 200 kHz. Wrong if more than 2 of the 25 pairs are reversed.
- Seed 320 is the largest at both W. Wrong if it is not among the top two.

Size (calibrated, weaker):
- W = 10: measured/predicted between 0.4 and 2.5 for at least 5 of the 7 seeds with A ≥ 150 kHz, and
  |S| < 10 kHz for 314, 322, 323.
- W = 0: measured/predicted between 0.6 and 1.6 for at least 5 of those 7, and |S| < 12 kHz for the three.
- Sign negative in at least 9 of 10 seeds at each W.
- If the order passes and the size fails, the tilt sets who shows the echo but something else sets how much.
  The exponent 1.29 and the factor 0.10 then go, the picture stays.

Frequency: the dominant fast frequency of the NV energy within ±3 μs of t = T agrees with f to 10 % for seeds
with max |J₀ᵢ| < 6 MHz, and to 20 % for seed 320, whose distribution of ω_b is broad. Wrong if the frequency
sits at ω/2π = 0.64 in every seed.

### Notes for the arm

- Seed 320: the quarter period, 0.125 μs, is shorter than the 0.2 μs sample step. The sample at exactly t = T
  is still the peak; its neighbours alias.
- The tilt does not depend on W, so any W dependence of |S| per seed measures the part I cannot derive (how
  efficiently the resets redistribute the configurations). The calibration says weak-tilt seeds gain most at
  W = 0: a factor 2 to 3 for A below 200 kHz, none for the strongest.

## Part 2: the static-field prediction used in K2

Pending: follows below in this file.
