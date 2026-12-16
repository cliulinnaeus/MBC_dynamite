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

Pen and paper. Read: `findings.md` K2 and `reports/E007_dynamite.md`.

### The formula is right

For a static field b the NV sees H = a·σx + b·σz with a = Ω_d/√2. A Bloch vector starting at ±x̂ precesses about
n = (a, 0, b)/√(a² + b²):

⟨σx⟩(t) = ±[cos²θ + sin²θ·cos(ω_b t)], cos²θ = a²/(a² + b²), ω_b = 2√(a² + b²).

The second term dephases over configurations, so E(t)/E(0) → ⟨(Ω_d²/2)/(Ω_d²/2 + b²)⟩. That is c_pred.
Two things follow from the same line:

- **In this model the plateau is exactly the same for +X and −X, for any distribution of b**, uniform or
  not. cos²θ is even in b and does not know the sign of the reset.
- A single sample at t = 2 μs still holds the term ⟨sin²θ·cos(ω_b t)⟩ where one P1 dominates b, because then
  |b| takes nearly one value and nothing dephases. That adds scatter of either sign, not a deficit.
  Evaluating c_pred(t) = ⟨cos²θ + sin²θ·cos(ω_b t)⟩ at the sample times removes it, with no new parameter.

### Equal weighting after one cooling cycle is good to about 0.005

Only even moments of b enter. ⟨b²⟩ = Σᵢ J₀ᵢ²/16 + Σ_{i≠j} J₀ᵢJ₀ⱼ⟨sᵢsⱼ⟩/16. A flip-flop swaps ↑↓ and ↓↑, which
leaves sᵢsⱼ of that pair unchanged, so the first-order effect of cooling on ⟨b²⟩ is zero. What is left is
second order in the site polarizations, J₀ᵢJ₀ⱼ⟨sᵢ⟩⟨sⱼ⟩/8 for a cooled pair. One cycle removes at most 1.2 MHz,
a third of a quantum, so |⟨sᵢ⟩| is at most about 0.15 on two sites. With dc/d ln b² = −c(1 − c):

|Δc| ≲ c(1 − c) × 2 × 0.02 × |J₀ᵢJ₀ⱼ|/Σ J₀ₖ² ≤ 0.005, and of either sign, since J₀ᵢJ₀ⱼ has either sign.

### Can a cooled z-distribution explain the deficit and the asymmetry? No.

- Deficit: too small by more than a factor 10, and without a fixed sign.
- ±X asymmetry: exactly zero in the static model, whatever the distribution.

### What can

The deficit says the field is **not static** over the first 2 to 10 μs. Read as extra field variance,
Δc = −c(1 − c)·Δln b², so −0.07 at c = 0.5 needs Δln b² ≈ +0.28. That form peaks at mid-range plateaus, as
observed. Read as the first part of the NV's relaxation, it is a loss of 10 to 15 % of the dressed
polarization in 2 μs. Both readings give:

- one sign (anything non-static lowers |E|);
- more at W = 5 than at W = 10 (the field is less frozen there: C₀(200 μs)/⟨b_z²⟩ is 0.24–0.62 against
  0.42–0.83);
- growth with the plateau window. E007 already shows it: −0.096 at 2 μs against −0.119 over 2 to 10 μs at
  the upper end.

So flip-flops of the strongly coupled P1 within the first few μs are the natural cause of the deficit.

The asymmetry needs more than a moving field. On an infinite-temperature bath a field that only switches is
±X symmetric. Two candidates:

- **(A) Early energy exchange with the cooled bath.** After one cycle S₁(+ω) exceeds S₁(−ω) by 10 to 30 %
  over a broad range, so +X loses energy faster than −X. Size: (deficit/c) × (spectral asymmetry) ≈
  (0.07/0.6) × 0.2 ≈ 0.02. Sign: −X above +X. Both as observed. It grows with the coupling because the early
  loss does.
- **(B) The bath Hamiltonian depends on the NV's dressed state**, H_pp ∓ √(a² + b_z²). The NV-mediated term
  shifts pair detunings by about J₀ᵢJ₀ⱼ/(8a), which is 0.3 to 0.6 MHz for |J₀ᵢ|max of 5 to 10 MHz, with
  opposite sign for ±X. Different pairs then flip-flop in the two cases. It scales as |J₀ᵢ|max²/Ω_d.

### Existing-data analyses that separate them

| Analysis (data on disk) | Cooled distribution | Non-static field | My call |
|---|---|---|---|
| **S1.** Plateau of the first cooling cycle itself (−X on the Haar state, exactly uniform weights, same 150 realizations, dt = 2 μs) against c_pred | deficit gone | same −0.07 | same deficit, within 0.02 |
| **S2.** Deficit/(c(1 − c)) against 1 − C₀(τ)/C₀(0) at τ = 2 and 10 μs, r309–318 at W = 5 and 10 (S₀ data, 20 points) | no relation | rank correlation ≥ 0.5, and W = 5 above W = 10 in at least 8 of 10 realizations | as in the column |
| **S3.** Plateau ratio −X/+X at 4.0 MHz against the wings, paired over the 150 realizations | — | (A): ratio − 1 larger at 4.0 by about the tail-ratio contrast (1.6 against 1.2). (B): no peak at 4.0, larger at 3.5 than at 4.5 | (A), low confidence |
| **S4.** If a +X probe of an uncooled bath exists: its plateau against the first cycle's | — | (A): ratio 1.000. (B): asymmetry still there | (A) |

S1 is the decisive one for the question as asked, and costs a few minutes on existing files.

### Caveats

- Orders of magnitude only; nothing here is fitted.
- (A) and (B) are not exclusive. S3 and S4 measure their shares.
- dt = 2 μs: the drop itself is not resolved in the dynamite data. The density-matrix arm at 0.02 μs steps
  could show the precession and its dephasing directly at L = 7 or 10.
