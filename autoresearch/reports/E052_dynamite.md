# E052 (Numerics, dynamite): is the probe asymmetry there from the start, or does it build up?

2026-12-17. Tier A, existing data, one process. Script `scripts/ar_E052_tail_ratio_windows.py`, numbers
`E052_numbers.json`, figure `autoresearch/figures/K9_tail_ratio_windows.png`.

## Answer

**It is there from the start; the dispatcher's prediction (queue.md, 50bb151) passes at every W, on and off
resonance.**

- **The test.** In the weak-tilt bin, the early-window excess of the tail ratio over 1 is 0.66–0.90 of the
  full-window excess at W = 0, 0.78–0.94 at W = 5 and 0.75–1.42 at W = 10. The threshold is 0.5. Off resonance
  8/8 frequencies pass at every W; on resonance passes at every W.
- **The "wrong if" line is not met.** At W = 0 off resonance, the median early excess is +0.27 against a full
  excess of +0.39. The lowest single frequency is 2 MHz, at 0.66.
- **What the Theorist suspected is partly right at W = 0.** The late-window tail ratio is larger than the early one
  there: 1.35–1.78 against 1.26–1.37 off resonance. The asymmetry is present early and grows over the probe. At
  W = 10 off resonance, early and late are equal (1.03–1.05), except near resonance (3.5–4.25 MHz), where the early
  window is larger.
- **On resonance the late window is larger at every W:** 1.84 / 1.58 / 1.75 late against 1.46 / 1.35 / 1.43 early
  (W = 0 / 5 / 10).

## Method

- **Data.** The K9 files of E044 (job list and loader imported from `scripts/ar_E044_tail_ratio_width.py`),
  r309–458.
  - W = 0: 1–8 MHz. The 4.0 MHz point comes from `prod_cooling_L17_Omega2.828_reset{p,m}X`.
  - W = 5 and 10: 2–6 MHz.
  - x = E_NV(t)/E_NV(0), dt = 2 μs.
- **Windows,** as given by the dispatcher, not moved:

  | Rate | Definition |
  |---|---|
  | κ_early | −ln[x(60)/x(4)]/56 μs |
  | κ_late | −ln[x(200)/x(60)]/140 μs |
  | κ_full | −ln[x(200)/x(4)]/196 μs (E041) |

  TR = κ₊/κ₋ in each window. It is undefined if either rate is ≤ 0.
- **Bins and statistics.** Tilt bins by ⟨sin²θ⟩ at 4.0 MHz (E045). Median per frequency, with a 95 % percentile
  bootstrap over realizations (2 000 resamples).
- **The test, fixed in the script header before the run.** Excess e = median TR − 1 in the weak-tilt bin. A
  frequency passes if e_early ≥ 0.5 e_full.

## Undefined fraction (of the realizations present, all bins)

| W | early | late | full |
|---|---|---|---|
| 0 | 0.03–0.06; **0.19 at 1 MHz** | 0.00–0.07; **0.34 at 1 MHz, 0.13 at 2 MHz** | 0.03–0.06; 0.37 at 1 MHz, 0.12 at 2 MHz |
| 5 | 0.03–0.07 | 0.01–0.07 | 0.02–0.07 |
| 10 | 0.03–0.08 | 0.01–0.03; 0.13 at 4.0 MHz | 0.02–0.08 |

- **The early window is not undefined more often.** The late window is, at W = 0 below 3 MHz, where x⁻ flattens
  after 60 μs.
- At W = 10 on resonance, the late window is undefined in 13 % of realizations.

## Weak-tilt bin (⟨sin²θ⟩ < 0.1, n = 24–32 per point)

Median TR [95 %]. The full table for all three bins is in the json.

**W = 0**

| MHz | 1 | 2 | 3 | 3.5 | 4.0 | 4.5 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| early | 1.27 | 1.33 | 1.26 | 1.31 | **1.46** | 1.28 | 1.37 | 1.27 | 1.27 [1.20, 1.35] |
| late | 1.64 [1.19, 2.49] | 1.78 | 1.49 | 1.46 | **1.84** | 1.44 | 1.41 | 1.37 | 1.35 |
| full | 1.31 | 1.50 | 1.39 | 1.42 | **1.65** | 1.39 | 1.41 | 1.32 | 1.30 |
| early excess / full excess | 0.86 | 0.66 | 0.67 | 0.73 | 0.72 | 0.71 | 0.90 | 0.83 | 0.90 |

**W = 5**

| MHz | 2 | 3 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|---|
| early | 1.10 | 1.11 | 1.16 | 1.19 | **1.35** | 1.17 | 1.15 | 1.17 | 1.15 |
| late | 1.13 | 1.16 | 1.19 | 1.18 | **1.58** | 1.18 | 1.18 | 1.20 | 1.18 |
| early excess / full excess | 0.83 | 0.81 | 0.91 | 0.93 | 0.78 | 0.92 | 0.87 | 0.92 | 0.94 |

**W = 10**

| MHz | 2 | 3 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|---|
| early | 1.03 | 1.04 | 1.09 | 1.14 | **1.43** | 1.09 | 1.05 | 1.05 | 1.03 |
| late | 1.03 | 1.04 | 1.04 | 1.04 | **1.75** | 1.05 | 1.05 | 1.04 | 1.04 |
| early excess / full excess | 1.10 | 0.99 | 1.42 | 1.41 | 0.75 | 1.21 | 0.96 | 0.94 | 0.91 |

**Other bins.** The middle (0.1–0.5) and high (> 0.5) tilt bins follow the same pattern at W = 0, with the late
window larger than the early one:

- middle bin: 1.64–2.78 late against 1.54–1.81 early;
- high bin: 1.39–3.54 late against 1.35–1.78 early.

At W = 10 the tilted bins show the early window above the late one near resonance (3.5–4.25 MHz), as in the weak bin.

## The curves (panel b)

These are the pointwise medians of x₊(t) and x₋(t) over the weak-tilt bin.

- **At 6 MHz and W = 0,** +X and −X separate gradually. The gap grows through the whole probe: the curves are close
  below 20 μs and clearly apart by 60 μs. Both curves keep decaying; neither levels off.
- **At 2 MHz,** there is a fast drop to about 0.6–0.7 in the first 5 μs (the tilt plateau), then a decay that
  depends strongly on W.
  - At W = 0, x₋ levels off near 0.2 after about 100 μs, while x₊ keeps falling. This is the late-window
    undefined fraction above.
  - At W = 10, x₊ and x₋ lie on top of each other.
- **At 4.0 MHz and W = 10,** −X levels off at about 0.75 while +X keeps decaying. That is the late-window peak.

## Reading

- The broad W = 0 asymmetry does not need the probe to build it. At least two thirds of it is in the first 56 μs.
- It does also grow during the probe: the late-window ratio is 1.1–1.3 times the early one off resonance. So both
  readings hold in part.
- Read through the golden rule, the bath is colder for the NV at every frequency from the first tens of μs. The
  asymmetry growing later is what a −X curve approaching its steady value would give. That is not tested here; it
  would need the steady values.

## Limits

- The windows are fixed but arbitrary. x(4) sits right after the fast drop, which at 2 MHz is not complete by 4 μs
  in all realizations.
- Medians over 24–32 realizations per point. The late window at W = 0, 1–2 MHz, has wide intervals
  ([1.19, 2.49] at 1 MHz).
