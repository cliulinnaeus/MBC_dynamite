# E012 (Numerics, dynamite): plateau of the first cooling cycle against the static-field value

2026-12-16. Tier A, analysis of existing data only, about 15 min.

## Question

K2 found the plateau of E_NV/E_NV(0) about 0.07 below the static-field value c_pred. Two possible causes:

- the bath was cooled before the probe, so the P1 z-configurations are no longer equally weighted;
- the field is not static during the first 2–10 μs.

## Prediction as it was on file (Theorist, E006 part 2)

The first cooling cycle starts from −X on the Haar state, where the z-weights are exactly uniform. If the
deficit came from a cooled distribution, it would vanish there. The Theorist predicts the same deficit,
−0.07 ± 0.02.

The prediction is wrong if either:

- the median signed deficit of cycle 1 lies within ±0.02 of 0, or
- it differs from the probe-cycle deficit of the same realizations by more than 0.02.

## Method

- **Cycle 1.** `../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W5,_W10}`, r309–458, ω = 4.0 MHz,
  dt = 2 μs, |−X⟩ ⊗ Haar. Initial states per realization: 150 at W = 0 and 50 (i14–63) at W = 5 and 10.
  These are the same seeds and initial states as the probes, so every probe realization has a paired cycle-1
  value. I used these July runs instead of the December r309–318 runs, which cover only 10 realizations.
- **Probes.** The ±X files of E007 at 4.0 MHz. Each realization contributes the mean of its +X and −X plateaus.
- **Measured plateau.** E(2 μs)/E(0), and the mean of E/E(0) over 2–10 μs.
- **c_pred.** The average of h_x²/|h|² over all 2¹⁶ z-configurations, with h = (Ω/√2, 0, b).
- **Time-resolved c_pred(t).** The Theorist's improvement: ⟨cos²θ + sin²θ cos(2|h|t)⟩ evaluated at the sample
  times.
- **Errors.** Bootstrap over realizations of the median.
- Script: `scripts/ar_E012_plateau_first_cycle.py`. Numbers: `autoresearch/reports/E012_numbers.json`.

## Result

Median signed deficit, measured minus predicted, n = 150 per W. Paired values are cycle 1 minus probe for the
same realization.

| W | Measure | Prediction | Cycle 1 | Probe | Paired (cycle 1 − probe) |
|---|---|---|---|---|---|
| 0 | E(2)/E(0) | c_pred | −0.081 ± 0.010 | n/a | n/a |
| 0 | 2–10 μs mean | c_pred | −0.100 ± 0.012 | n/a | n/a |
| 0 | E(2)/E(0) | c_pred(t) | −0.032 ± 0.008 | n/a | n/a |
| 0 | 2–10 μs mean | c_pred(t) | −0.091 ± 0.012 | n/a | n/a |
| 5 | E(2)/E(0) | c_pred | −0.089 ± 0.008 | −0.085 | −0.001 |
| 5 | 2–10 μs mean | c_pred | −0.108 ± 0.012 | −0.103 | −0.001 |
| 5 | E(2)/E(0) | c_pred(t) | −0.035 ± 0.005 | −0.033 | −0.001 |
| 5 | 2–10 μs mean | c_pred(t) | −0.100 ± 0.011 | −0.098 | −0.001 |
| 10 | E(2)/E(0) | c_pred | −0.077 ± 0.007 | −0.073 | −0.002 |
| 10 | 2–10 μs mean | c_pred | −0.072 ± 0.007 | −0.068 | −0.002 |
| 10 | E(2)/E(0) | c_pred(t) | −0.021 ± 0.005 | −0.019 | −0.002 |
| 10 | 2–10 μs mean | c_pred(t) | −0.065 ± 0.007 | −0.061 | −0.002 |

The bootstrap error on the paired difference is below 0.001.

- **The deficit is already present in the first cycle,** where the z-weights are uniform: −0.07 to −0.11. The
  paired difference from the probe cycle of the same realization is only −0.001 to −0.002. So the cooled
  z-distribution does not cause the deficit; the Theorist's prediction holds.
- **The time-resolved c_pred(t) accounts for most of the deficit at the first sample.** At t = 2 μs the deficit
  shrinks from about −0.08 to −0.02 to −0.035: the configuration-averaged precession has not yet dephased at
  2 μs.
- **It does not account for it later.** Over 2–10 μs the deficit stays at −0.065 to −0.10, and it is larger than
  at 2 μs. The NV keeps losing energy beyond what a static field allows, so **the field is not static over
  2–10 μs**. This fits E009, where the bath terms already move within the first samples.

## Figure

`autoresearch/figures/E012_plateau_first_cycle.png`: the 2–10 μs mean against c_pred, one point per
realization, one column per W, with y = x. Red points are the first cooling cycle and light blue points the
probe cycle of the same realization. The light blue points sit almost exactly under the red ones (paired
difference ≤ 0.002), which is itself the result.

## Verdict

**Supports the Theorist (E006 part 2).** The deficit is the same in the first cycle (paired difference
≤ 0.002), so it is not caused by the cooled z-distribution. At t = 2 μs most of it is incomplete dephasing;
over 2–10 μs it is non-static bath dynamics.

## Caveats

- **dt = 2 μs.** c_pred(t) at 2 μs depends steeply on t for strongly coupled NVs, so the residual at the first
  sample is uncertain.
- **The W = 0 cycle-1 run averages 150 initial states,** against 50 for the others.
- **No probe data at W = 0** in this set.
