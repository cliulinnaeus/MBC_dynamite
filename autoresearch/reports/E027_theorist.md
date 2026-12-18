# E027 (Theorist): is the broad tilt of S₁/S₀ after one cycle what uniform cooling gives?

2026-12-17. Consistency check, **not a blind prediction**: the measured ratios were in `findings.md` and
`F8_D1_numbers.json` before I wrote anything. Local, existing data only, one process, about 20 minutes.
Script `E027_theorist_predict.py` (numbers `E027_theorist_numbers.json`), add-on `E027_theorist_varcos.py`
(`E027_theorist_varcos.json`). Figure `figures/E027_uniform_cooling_vs_tilt.png`.

## Answer

**No.** Uniform cooling with β fixed by the recorded bath energy gives a tilt that is too small by a factor
1.6 to 5 at W = 0, 4 to 10 at W = 5 and 10 to 26 at W = 10. It also predicts that the tilt falls by a factor 3
from W = 0 to W = 10 (same energy, larger variance); the measured tilt does not fall.

The disorder-averaged curve is also not one object. Read per seed, with the same window under the other two
cooling frequencies as control, it splits into two groups (W = 10):

- **309, 310, 312, 315, 317: a narrow slice.** The odd part sits at ±ω_c and moves with ω_c; away from ω_c it is
  0.002 to 0.013 ± 0.006 MHz⁻¹, against 0.10 to 0.15 on resonance. These are the five seeds in which the NV
  is weakly tilted (⟨sin²θ⟩ = 0.04 to 0.08).
- **311, 314, 316, 318: a broad tilt that does not follow ω_c**, 0.04 to 0.07 MHz⁻¹ at all three windows,
  6 to 40 times the uniform-cooling value of the same seed. These are seeds with a strongly tilted NV
  (⟨sin²θ⟩ = 0.38 to 0.89). Seed 313 (0.93) shows almost nothing.

So the smooth tilt of the first-look figure is the average of four seeds with a broad tilt and five seeds
with a feature at ±ω_c that lands in a different place for each curve. For the target question: at W = 10
half of the seeds answer "narrow slice", and the other half show a broad change that is not cooling of the
whole bath either (the energy is missing by an order of magnitude).

## (a) Derivation

B = Σᵢ (J₀ᵢ/4) σzᵢ, C(τ) = ⟨B(τ)B(0)⟩ evolved under the P1-only Hamiltonian H, and the repo's
S(ω) = 2 Re Σ_τ w(τ) e^{+iωτ} C(τ). In the eigenbasis of H, for a state with populations p_n,

    S(ω) = 2π Σ_{n,m} p_n |B_nm|² δ(ω − (E_m − E_n)).

**Sign.** ω > 0 is the side where the bath goes up in energy (it absorbs), ω < 0 the side where it gives
energy. The NV in −X can only take energy, so it uses the transitions at ω = −ω_c: that is the cooling side,
where the dip is. I did not read the correlator code for this; the assignment is fixed by the recorded
energies through the sum rule below (flip-flop energy falls, so weight must move to ω > 0, and it does).

**Uniform cooling.** The full Hamiltonian conserves the total S_z of the P1 (the NV–P1 coupling is σzσz), and
so does B, so the weights of the S_z sectors cannot change. Uniform cooling is therefore
ρ = (1/D) Σ_m P_m [1 − β(H − ⟨H⟩_m)]. Pairing each transition with its reverse,

    S₁(ω)/S₀(ω) = 1 + βω/2 − β[ε(ω) − ε̄],          R(+ω)/R(−ω) = e^{βω}  (any β, any Gibbs state),

where ε(ω) is the mean of (E_n + E_m)/2 over the transitions at ω, weighted with |B_nm|². The last term is
even in ω; its spectral average is −β Tr(B²H)/(D⟨B²⟩) = −0.0004 to −0.0012 here, negligible. The odd part is
model-free: `R(+ω) − R(−ω) = βω`. I use it as a frequency-resolved inverse temperature,
β_eff(ω) = ln[R(+ω)/R(−ω)]/ω. Uniform cooling is a flat β_eff(ω) at the value the energy fixes.

**Exact sum rule (any state, no thermal assumption).** The first moment of the spectrum is

    ∫ ω S₁(ω) dω/2π = ½⟨[B,[H,B]]⟩ = −(1/8) Σ_{i<j} (J₀ᵢ − J₀ⱼ)² ⟨h_ij⟩,   h_ij = flip-flop term of the pair.

So the integrated tilt of the NV-field spectrum is the flip-flop energy of the bonds, weighted with
(J₀ᵢ − J₀ⱼ)². It sees the bonds that contain a P1 close to the NV and nothing else. A tilt in S₁/S₀ is a
statement about those bonds, never about the whole bath.

## (b) β from the energy, no free parameter

ΔE_bath = −β V, with V = Σ_m (D_m/D) Var_m(H) the variance inside the S_z sectors. V is computed from the
couplings rebuilt from the seeds (loader of E011; onsite fields `default_rng(seed).uniform(−W, W)`). Check of
the loader: the variance over the 50 Haar states of each recorded energy term, times 2¹⁶ + 1, divided by my
Tr(H_term²)/D is 1.04 ± 0.04 (onsite), 1.00 ± 0.04 (Ising), 1.06 ± 0.04 (flip-flop). ΔE_bath is the recorded
onsite + P1–P1 energy after the cycle minus the same in the Haar state, mean over 10 × 50.

| W | ΔE_bath at 3.0 / 4.0 / 5.0 (MHz) | V, mean (median) (MHz²) | β_E pooled (MHz⁻¹) | β_E per seed (4.0) |
|---|---|---|---|---|
| 0 | −0.90 / −1.03 / −1.12 | 158 (86) | 0.0057 / 0.0065 / 0.0071 | 0.0009 to 0.061 |
| 5 | −0.79 / −0.97 / −1.08 | 190 (120) | 0.0042 / 0.0051 / 0.0057 | 0.0009 to 0.030 |
| 10 | −0.54 / −0.64 / −0.76 | 285 (208) | 0.0019 / 0.0023 / 0.0027 | 0.0006 to 0.0089 |

Pooled means −ΣΔE/ΣV over seeds. The split of the energy over the terms is what one β would give within a
factor 3: β from the flip-flop term alone is 0.0060 to 0.0071 (W = 0), 0.0041 to 0.0055 (W = 5), 0.0016 to
0.0027 (W = 10), medians over seeds, and β from the diagonal terms alone is 2.1 to 2.8 times that at W = 0
and 5 and 1.0 to 1.6 times at W = 10.

First order is enough for this β: βω/2 ≤ 0.02, the next term (βω/2)²/2 is below 2·10⁻⁴, and β√V = 0.03 to
0.09. The other way round it is not: a uniform state with the measured β_eff ≈ 0.04 MHz⁻¹ has β√V = 0.5 to
0.7 and would have given up βV = 6 to 11 MHz, against 0.5 to 1.1 MHz recorded.

## (c) Predicted against measured

The prediction is weighted as the measured number is (ratio of means, so each seed enters with its S₀ in the
window): R_pred(ω) = Σ_k S₀ₖ(ω)(1 + β_k ω/2)/Σ_k S₀ₖ(ω). Measured values are recomputed from the spectra
with the windows of the first look (±0.10 MHz) and agree with `F8_D1_numbers.json` (0.838 and 1.057 at ∓4.0,
W = 0). Errors: paired bootstrap over the initial states, 0.006 to 0.016.

R(−ω_c) / R(+ω_c), cooled and read at the same frequency:

| W | ω_c | measured | uniform cooling | odd part, measured / predicted |
|---|---|---|---|---|
| 0 | 3.0 | 0.969 / 1.033 | 0.986 / 1.014 | 2.3 |
| 0 | 4.0 | 0.838 / 1.057 | 0.934 / 1.066 | 1.7 |
| 0 | 5.0 | 0.892 / 1.108 | 0.973 / 1.027 | 4.0 |
| 5 | 3.0 | 0.954 / 1.048 | 0.994 / 1.006 | 7.5 |
| 5 | 4.0 | 0.934 / 1.100 | 0.986 / 1.014 | 5.8 |
| 5 | 5.0 | 0.880 / 1.118 | 0.987 / 1.013 | 9.5 |
| 10 | 3.0 | 0.932 / 1.037 | 0.997 / 1.003 | 18 |
| 10 | 4.0 | 0.873 / 1.074 | 0.996 / 1.004 | 25 |
| 10 | 5.0 | 0.841 / 1.071 | 0.994 / 1.006 | 19 |

All 27 combinations (three cooling frequencies read at three windows) are in the json: the ratio is 1.6 to
4.8 at W = 0, 4.2 to 9.8 at W = 5, 10 to 26 at W = 10.

![E027](../figures/E027_uniform_cooling_vs_tilt.png)
*Top: disorder-averaged S₁/S₀ at the six frequencies (points) and uniform cooling with β from the energy
(lines). Middle: β_eff(ω) in bands of 0.5 MHz, horizontal lines at the pooled β_E, dotted lines at ω_c.
Bottom: per seed, odd part divided by ω in the window that was cooled (colour) and in the other windows of
the same seed (grey).*

Things the table shows beyond the size:

- **The W = 0 prediction has the dip at −4.** Uniform cooling with per-seed β reproduces the shape "deeper at
  ∓4 than at ∓3 and ∓5" in all three curves, because the seeds that lose most energy carry most of the S₀
  weight near 4 MHz. So the dip at −4 of the first-look figure at W = 0 is partly a seed-weighting effect: it
  is there for cooling at 3.0 (0.869) and 5.0 (0.815) too.
- **The three curves are not the same curve.** In the middle row the order 3.0 < 4.0 < 5.0 holds in almost
  every band above 3 MHz at all three W (for example 0.029, 0.035, 0.048 in the band 5.5 to 6.0 MHz at W = 10). The energy removed has
  the same order (ratio 5.0 to 3.0: 1.24, 1.37, 1.42).
- **An even part that uniform cooling does not have.** At W = 10 the mean of R(+ω) and R(−ω) is 0.956 to
  0.985, at W = 0 it is 0.94 to 0.95 at ∓4 and 1.00 at ∓3 and ∓5; uniform cooling gives 1.000. Not analysed.

## (d) What separates the two readings

**1. Same seed, same window, other cooling frequency (done here, existing data).** Uniform cooling: the odd
part is the same whether or not the window was the cooled one, and equals β_E. Narrow slice: zero in the
windows that were not cooled. Odd part divided by ω (MHz⁻¹), mean over the three cooled windows ("on") and
over the six others ("off"), z of the difference from a paired bootstrap:

| seed | ⟨sin²θ⟩ | W = 10: on / off (z) | W = 5: on / off (z) | W = 0: on / off (z) | β_E (W = 10) |
|---|---|---|---|---|---|
| 309 | 0.04 | 0.153 / 0.013 (29) | 0.117 / 0.019 (26) | 0.086 / 0.022 (16) | 0.0011 |
| 310 | 0.08 | 0.127 / 0.002 (24) | 0.115 / 0.022 (19) | 0.113 / 0.066 (7.8) | 0.0005 |
| 312 | 0.08 | 0.109 / 0.007 (22) | 0.073 / 0.025 (12) | 0.102 / 0.088 (3.4) | 0.0028 |
| 315 | 0.07 | 0.097 / 0.002 (29) | 0.092 / 0.044 (31) | 0.078 / 0.026 (17) | 0.0034 |
| 317 | 0.08 | 0.103 / 0.006 (16) | 0.056 / 0.026 (10) | 0.068 / 0.052 (5.4) | 0.0026 |
| 311 | 0.38 | 0.054 / 0.040 (6.7) | 0.039 / 0.034 (3.6) | 0.042 / 0.038 (2.7) | 0.0058 |
| 314 | 0.38 | 0.084 / 0.055 (5.2) | 0.049 / 0.040 (2.2) | 0.069 / 0.068 (0.5) | 0.0088 |
| 318 | 0.64 | 0.078 / 0.074 (1.0) | 0.062 / 0.066 (−1.2) | 0.055 / 0.054 (0.3) | 0.0039 |
| 316 | 0.89 | 0.048 / 0.043 (0.7) | 0.052 / 0.050 (0.6) | 0.038 / 0.036 (0.2) | 0.0011 |
| 313 | 0.93 | 0.023 / 0.012 (1.7) | 0.009 / 0.004 (0.7) | 0.014 / 0.010 (0.5) | 0.0019 |

Error of "off": 0.002 to 0.008 (0.014 for 316 at W = 0). The z values use the bootstrap over initial states
only; E005 found that such errors are too small by 2.4 at control frequencies. Here the control is the same
window of the same seed, so structure of S₀ cancels, but I have not calibrated it. Divided by 2.4 the five
weak-tilt seeds still stand at W = 5 and 10 (z ≥ 4).

Reading. At W = 10 the five weak-tilt seeds have nothing away from ω_c within 0.006, which is compatible with
their own β_E (0.0005 to 0.0034) and with zero; the test cannot tell those two apart. On resonance they have
0.10 to 0.15, which is 30 to 250 times β_E. The broad seeds have 0.04 to 0.07 everywhere, 6 to 40 times β_E.
At W = 0 the off-resonance part is 0.02 to 0.09 in every seed except 313, and for 313, 314,
315, 317 it is within a factor 1.5 of the seed's own β_E, for 311 a factor 2, for 309, 310, 312, 316, 318 a
factor 3 to 70. So at W = 0 something broad happens in the weak-tilt seeds as well; uniform cooling has the
right size in four seeds and no skill across seeds (rank correlation of the off-resonance part with β_E:
+0.41, +0.26, +0.47 for W = 0, 5, 10, ten seeds).

**2. Below ω_c.** Resonant exchange smeared by the NV's own tilt moves weight only at |ω| ≥ ω_c, because the
NV frequency is ω_b = √(ω_c² + 4b²) ≥ ω_c. The broad seeds, cooled at 5.0 and read at 3.0, show 0.036 (311),
0.059 (314), 0.064 (316), 0.059 (318) at W = 10, comparable to their values at 5.0 (0.044 to 0.091). So their tilt is not the resonant
slice smeared upward. The disorder-averaged β_eff is flat from 1 to 7 MHz for the same reason.

**3. What the broad tilt ranks with.** Post hoc, ten seeds: rank correlation of the off-resonance part with
the spread of cos θ = ω_c/ω_b over bath configurations: +0.75 (W = 10), +0.49 (W = 5), +0.20 (W = 0); with
⟨sin²θ⟩: +0.58, +0.24, −0.07. A candidate mechanism, pen and paper, not checked: the NV starts in −X, which
is a mixture of the two dressed states with weights cos²(θ/2), sin²(θ/2) that depend on the bath
configuration, and the bath evolves under a different effective Hamiltonian in each (H ∓ ω_b(B)/2). The
bath's reduced state then leaves the identity without any transition at ω_c, at all frequencies at which
flip-flops change B, by an amount set by how much cos θ varies between configurations. That is zero for a
weakly tilted NV (309 group) and small for a saturated one (313), as seen. To second order in the NV–P1
coupling this term is absent and only transitions within 2π/T ≈ 0.03 MHz of ω_c change their populations, so
a broad tilt needs a strongly coupled P1. This is the same two-branch structure as K6; it is a proposal.

**4. The dip and peak pair.** Yes, it is the same first-order effect on the resonant transitions only. For
populations in the eigenbasis of H, S₁(−ω) counts the upper level of every pair with gap ω and S₁(+ω) the
lower one. Moving population δ from upper to lower changes S₁(−ω) by −δ|B|² and S₁(+ω) by +δ|B|², equal and
opposite, and because S₀ is even the same holds for the ratio. Uniform cooling is δ = βω/2 on every pair.
The pair at ∓ω_c is δ ≠ 0 only on pairs with gap ω_c, with a local β_eff(ω_c) = 0.10 to 0.15 MHz⁻¹ at W = 10,
that is, an effective temperature of 7 to 10 MHz in the 0.2 MHz window and nothing elsewhere. The levels
that gained or lost population also take part in transitions at other gaps; that changes the spectrum
elsewhere with no fixed sign in ω, so it can add an even part but not a tilt.

**Tests that would settle it, for the numerics arm.**
- Preregister the on/off statistic of point 1 in F10 as the two-sided test (dip minus peak, control = same
  window under the other cooling frequencies) and calibrate its z on windows that were never cooled.
- Per-bond flip-flop energies after the cycle. With the sum rule they say which bonds carry the tilt.
  Uniform cooling: ⟨h_ij⟩ = −β Jpm_ij²/2 on every bond with one β.
- Per-seed β_eff(ω) below ω_c in the broad seeds at 0.5 MHz resolution (I read only three windows per seed).
- Two cycles: uniform cooling adds β; a saturated slice does not deepen.

## Limits

- Not blind. The two groups and the correlate in point 3 were found in the data here. The five weak-tilt
  seeds are the five I named as hole seeds before E005 judged that count unsupported, so I have a stake in
  this statistic; it needs the arm's calibrated test before it is used to revise N1.
- Ten seeds, one cycle, windows ±0.10 MHz at 3, 4, 5 MHz per seed; coarse bands only in the disorder average.
- β_E uses the whole bath's variance. V is dominated by a few strongly bound pairs and the onsite term, which
  an exchange of 0.5 to 1 MHz cannot cool. "Uniform over an active part" is not excluded by the average: the
  measured tilt and energy fit a part carrying 17 to 27 MHz² (6 to 16 % of the mean V) at all three W. That reading
  has a free parameter, and at W = 10 it is excluded per seed by the five seeds with no off-resonance part.
- The mechanism in point 3 is not derived beyond the statement above and predicts no number yet.
