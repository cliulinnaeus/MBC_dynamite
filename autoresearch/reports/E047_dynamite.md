# E047 (Numerics, dynamite): the Theorist's S2 and S3 from E006, on existing data

2026-12-17. Tier A, existing data, one process. Script `scripts/ar_E047_S2_S3_checks.py`, numbers
`E047_numbers.json`, figure `autoresearch/figures/K2_S2_S3_checks.png`. The predictions are in
`E006_theorist.md`, in the table "Existing-data analyses that separate them".

## Answer

- **S3 gives (B), not (A).**
  - There is no plateau-ratio peak at 4.0 MHz. The paired median of 4.0 minus the wings is +0.0002, against
    a typical c₋/c₊ − 1 of 0.005 to 0.06.
  - 3.5 MHz lies above 4.5 MHz at every W. The medians are +0.0057, +0.0023 and +0.0023.
  - The weakly tilted realizations show this most cleanly.
- **S2 is in between.**
  - At τ = 2 μs there is no relation: ρ = +0.03.
  - At τ = 10 μs, ρ = +0.39 [−0.09, +0.71], and W = 5 is above W = 10 in 8 of 10 realizations. The count
    passes; the correlation falls short of 0.5.
  - With the time-resolved c_pred(t) of E012, ρ = +0.48 [+0.02, +0.79] at 10 μs. The direction is the
    non-static one, but it is short of the stated threshold.
- **S4 cannot be done:** no +X probe of an uncooled bath exists on disk.

## S3: plateau ratio c₋/c₊ at 4.0 MHz against the wings

**Data:** c₋/c₊ per realization from E044_numbers.json (key PR), r309–458. At W = 0, the 4.0 MHz point comes from
the other job, `prod_cooling_L17_Omega2.828_reset{p,m}X`, as in E044. A realization is used if c₋/c₊ is defined at
3.5, 4.0 and 4.5 MHz.

**Definitions:** d_peak = PR(4.0) − ½[PR(3.5) + PR(4.5)], and d_wing = PR(3.5) − PR(4.5).

Mean ± SEM, then median [95 % bootstrap] and the number of positive values.

| W | n used / dropped | d_peak mean | d_peak median | d_wing mean | d_wing median |
|---|---|---|---|---|---|
| 0 | 149 / 1 | −0.032 ± 0.033 | −0.0001 [−0.0002, +0.0001], 65 + | +0.087 ± 0.070 | **+0.0057 [+0.0036, +0.0086]**, 117 + |
| 5 | 136 / 14 | +0.012 ± 0.014 | +0.0002 [+0.0001, +0.0004], 86 + | +0.015 ± 0.018 | **+0.0023 [+0.0010, +0.0045]**, 99 + |
| 10 | 111 / 39 | +0.043 ± 0.042 | +0.0002 [+0.0001, +0.0003], 75 + | +0.003 ± 0.010 | **+0.0023 [+0.0004, +0.0057]**, 84 + |

- **Means vs medians.** The means are set by a few strongly tilted realizations where c₋/c₊ reaches 1.3 to 1.9,
  and their errors cover zero. The medians are the robust numbers.

**Split by tilt** (⟨sin²θ⟩ at 4.0 MHz from E045):

| W | tilt | n | mean c₋/c₊ − 1: at 4.0 / wings | d_peak median | d_wing median |
|---|---|---|---|---|---|
| 0 | sin²θ < 0.1 | 32 | 0.0135 / 0.0130 | −0.0000 | +0.0020 [+0.0008, +0.0042] |
| 0 | sin²θ > 0.5 | 37 | 0.081 / 0.212 | −0.0002 | +0.0036 [−0.0002, +0.0147] |
| 5 | sin²θ < 0.1 | 30 | 0.0075 / 0.0072 | +0.0001 | +0.0003 [−0.0000, +0.0007] |
| 5 | sin²θ > 0.5 | 32 | 0.149 / 0.103 | −0.0003 | +0.0044 [+0.0016, +0.0129] |
| 10 | sin²θ < 0.1 | 25 | 0.0049 / 0.0045 | +0.0001 | +0.0001 [−0.0000, +0.0002] |
| 10 | sin²θ > 0.5 | 29 | 0.285 / 0.123 | −0.0008 [−0.0014, −0.0000] | +0.0072 [+0.0015, +0.0177] |

**Verdict: (B).** (A) predicts that c₋/c₊ − 1 is larger at 4.0 MHz by about the tail-ratio contrast
(1.6 against 1.2, so at least 1.3 times).

- In the weakly tilted group the ratio of 4.0 to the wings is 1.04, 1.04 and 1.09.
- In the strongly tilted group the median d_peak is zero or slightly negative.
- 3.5 above 4.5 holds at every W, most clearly in the strongly tilted group.
- **Caveat for the Theorist.** 3.5 > 4.5 is also what the static tilt alone gives, since sin²θ grows as ω falls,
  and c₋/c₊ ranks with sin²θ (E045, ρ = +0.37 to +0.73). So this test does not separate (B) from a plain tilt
  scaling.

## S2: normalised deficit against the early field decorrelation

**Data:** r309–318 at W = 5 and 10, 20 points per τ.

- **x = 1 − Re C₀(τ)/C₀(0).** C₀ is the Haar (snapshot 0) NV-field autocorrelation from
  `results/nv_field_autocorr_L17_W{W}_Omega2.828_n1`, averaged over 50 initial states. Check: C₀(0) = ΣJ₀ᵢ²/16
  to 1e-3.
- **y = −Δc/[c(1 − c)].** c = c_pred is the static value, and Δc is the measured value minus c_pred, as in E012.
  - τ = 2 μs is paired with the first sample (t = 2 μs).
  - τ = 10 μs is paired with the mean over 2–10 μs.
  - Primary: the first cooling cycle (|−X⟩ × Haar).
  - Secondary: the mean of the ±X probes (E007 data), and Δc against the time-resolved c_pred(t).
- **Statistics:** Spearman ρ over 20 points with a 95 % bootstrap interval (4 000 resamples).

| Deficit | τ | ρ [95 %] | y: W5 > W10 | x: W5 > W10 | ρ within W = 5 / W = 10 |
|---|---|---|---|---|---|
| cycle 1, static c | 2 μs | +0.03 [−0.41, +0.44] | 7/10 | 9/10 | +0.01 / −0.10 |
| cycle 1, static c | 10 μs | **+0.39 [−0.09, +0.71]** | **8/10** | 10/10 | +0.30 / +0.03 |
| probe ±X, static c | 2 μs | +0.01 [−0.44, +0.45] | 6/10 | 9/10 | +0.01 / −0.10 |
| probe ±X, static c | 10 μs | +0.39 [−0.10, +0.72] | 8/10 | 10/10 | +0.30 / +0.03 |
| cycle 1, c_pred(t) | 2 μs | +0.40 [−0.13, +0.77] | 7/10 | 9/10 | +0.35 / +0.50 |
| cycle 1, c_pred(t) | 10 μs | +0.48 [+0.02, +0.79] | 8/10 | 10/10 | +0.36 / +0.30 |

**Verdict:** The non-static column needs ρ ≥ 0.5 and W = 5 above W = 10 in at least 8 of 10 realizations.

- **Count:** passes at τ = 10 μs (8/10), fails at τ = 2 μs (7/10).
- **Correlation:** below 0.5 everywhere, though the 10 μs interval includes 0.5. Much of the pooled ρ is the
  W split itself: x is larger at W = 5 in 10 of 10 realizations. Within one W the correlation is weak.
- **"No relation" (cooled column):** that fits τ = 2 μs with the static c.
- **Why the static-c version is noisier:** r316 (sin²θ = 0.89) has y < 0 at both W. Its single dominant P1 leaves
  an undamped precession term in the 2 μs sample, which E006 and E012 already describe. The c_pred(t) version
  removes it, and then ρ rises to +0.40 and +0.48.
- With 20 points this does not decide between the two columns.

## S4

Not possible: no probe of an uncooled bath exists (every ±X probe follows a cooling cycle).

## I5 rewording (from the I5 figure, commit 1d98fe1)

Strongly coupled bonds take up more correlation than thermal, by an amount that grows smoothly with their
isolation η and has no threshold at η ≈ 2–3. The ratio of bond energy to its thermal value reaches about 10 for
P1–P1 bonds and about 60 for NV–P1 bonds at η > 1. Proposed wording: "the more isolated a bond, the further its
correlation overshoots its thermal value."
