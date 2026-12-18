# F10 step f: E013 (hole) and E011 item 2 (probe) against the data

My tables first: `F10_hole_table.md` (f084a5e), `F10_E049_table.md` (e57e802). E011 and E013 were opened after f084a5e. E013 lines use E013's own statistic and classes (E010 code, unchanged).

## A1. Weak seeds at centre ω_c

| Seed | W | 3.0 MHz | 5.0 MHz | 4.0 MHz (reference, same code) |
|---|---|---|---|---|
| r309 | 0 | +0.094±0.016 inconclusive | +0.059±0.024 inconclusive | +0.086±0.022 dip |
| r309 | 5 | +0.116±0.021 dip | +0.143±0.031 dip | +0.171±0.021 dip |
| r309 | 10 | +0.258±0.015 dip | +0.101±0.030 dip | +0.142±0.031 dip |
| r310 | 0 | +0.116±0.016 inconclusive | +0.056±0.050 absent | +0.140±0.032 dip |
| r310 | 5 | +0.119±0.017 inconclusive | +0.085±0.037 inconclusive | +0.190±0.026 dip |
| r310 | 10 | +0.236±0.034 dip | +0.206±0.030 dip | +0.199±0.036 dip |
| r312 | 0 | +0.063±0.012 absent | +0.054±0.045 absent | +0.016±0.021 absent |
| r312 | 5 | +0.056±0.021 absent | +0.077±0.034 inconclusive | +0.083±0.026 inconclusive |
| r312 | 10 | +0.150±0.028 dip | +0.241±0.042 dip | +0.166±0.036 dip |
| r315 | 0 | +0.042±0.018 absent | +0.124±0.025 dip | -0.013±0.031 absent |
| r315 | 5 | +0.045±0.014 inconclusive | +0.019±0.014 absent | +0.154±0.009 dip |
| r315 | 10 | +0.158±0.020 dip | +0.089±0.028 dip | +0.057±0.042 absent |
| r317 | 0 | +0.048±0.014 inconclusive | -0.072±0.038 absent | +0.063±0.022 inconclusive |
| r317 | 5 | +0.064±0.022 inconclusive | -0.017±0.026 absent | +0.052±0.025 inconclusive |
| r317 | 10 | +0.157±0.027 dip | +0.048±0.045 absent | +0.116±0.039 inconclusive |

3.0 MHz, W = 5 and 10 (10 cases): dip 6, absent 1, inconclusive 3, D > 0 in 10. Predicted ≥ 4 dip, ≤ 3 absent, ≥ 8 positive; wrong if ≤ 2 dip or < 6 positive.

5.0 MHz, W = 5 and 10 (10 cases): dip 5, absent 3, inconclusive 2, D > 0 in 9. Predicted ≥ 4 dip, ≤ 3 absent, ≥ 8 positive; wrong if ≤ 2 dip or < 6 positive.
309, 310 at W = 5, 10: 3.0: dip 3/4, D in [+0.116, +0.258]; 5.0: dip 3/4, D in [+0.085, +0.206] (predicted 0.10–0.25, dip in ≥ 3 of 4).
312, 315, 317 at W = 5, 10: 3.0: D > 0 in 6/6, dip or inconclusive in 5/6; 5.0: D > 0 in 5/6, dip or inconclusive in 3/6 (predicted ≥ 5 positive, ≥ 4 dip or inconclusive).
W = 0, 309 and 310 (4 cases): D +0.094 inconclusive, +0.059 inconclusive, +0.116 inconclusive, +0.056 absent (predicted 0.05–0.17, not absent in ≥ 3).

## A2. Hole only where cooled: weak seeds at 5.0 in the 3.0 spectrum and at 3.0 in the 5.0 spectrum

- cooled 3.0, centre 5.0: dip 0 of 10 (predicted ≤ 1; wrong if ≥ 3). D: +0.011, +0.002, -0.045, -0.060, -0.010, +0.091, -0.015, -0.083, -0.043, -0.005
- cooled 5.0, centre 3.0: dip 1 of 10 (predicted ≤ 1; wrong if ≥ 3). D: -0.048, +0.021, +0.026, +0.045, -0.014, -0.034, -0.023, +0.063, +0.028, +0.005

## A3. Depth against frequency and W

- 309, 310, W = 5, 10: D(ω_c)/D_ref(4.0) = r309 W5 3.0: 0.68, r309 W5 5.0: 0.84, r309 W10 3.0: 1.81, r309 W10 5.0: 0.71, r310 W5 3.0: 0.63, r310 W5 5.0: 0.45, r310 W10 3.0: 1.18, r310 W10 5.0: 1.04. In 0.5–1.6: 6 of 8.
- mean D of the five at 3.0: W = 0 +0.073, W = 5 +0.080, W = 10 +0.192; W0/W10 = 0.38 (predicted 0.3–0.7), W5/W10 = 0.42 (within 30 %).
- mean D of the five at 5.0: W = 0 +0.044, W = 5 +0.061, W = 10 +0.137; W0/W10 = 0.32 (predicted 0.3–0.7), W5/W10 = 0.45 (within 30 %).

## A4. r314: the separating test

| W | cooled 3.0, centre 3.71 | cooled 3.0, centre 4.70 | cooled 5.0, centre 5.47 | at ω_c: 3.0 / 5.0 |
|---|---|---|---|---|
| 0 | +0.001±0.007 absent | +0.016±0.007 absent | -0.040±0.018 absent | absent / absent |
| 5 | +0.036±0.026 absent | -0.033±0.029 absent | -0.006±0.018 absent | absent / absent |
| 10 | +0.142±0.023 dip | -0.230±0.033 absent | +0.286±0.037 dip | absent / absent |

Position check (minimum of S₁/S₀ smoothed over 0.2 MHz, ω_c + 0.2 to ω_c + 1.3), W = 10: 3.86 (cooled 3.0; Shift needs 3.71 ± 0.25), 5.64 (cooled 5.0; Shift needs 5.47 ± 0.25).
r314 at centre ω_c: 0 dip of 6 (wrong if ≥ 2).

## A5. r311, r313, r316, r318 at centre ω_c (24 cases)

dip in 1 of 24 (wrong if ≥ 2): r311 W0 5.0: dip; r311 W5 5.0: inconclusive; r318 W0 3.0: inconclusive; r318 W10 3.0: inconclusive; r318 W10 5.0: inconclusive

## A6. r318 at centre 7.95 in the spectrum cooled at 5.0

W = 0: -0.044±0.037 absent; W = 5: -0.024±0.033 absent; W = 10: +0.093±0.033 inconclusive (Drive: no dip; dip in ≥ 2 W counts for Shift).

## E011 item 2: probe resonance (blocks B + C, fit-free tail ratio)

- P2a, W = 5, 3.0 MHz: offset of the maximum of TR in the five sharp seeds: [0.0, 0.0, 0.0, 0.0, 0.0] (wrong if non-zero in ≥ 3).
- P2a, W = 5, 5.0 MHz: offset of the maximum of TR in the five sharp seeds: [0.0, 0.0, 0.0, 0.0, 0.0] (wrong if non-zero in ≥ 3).
- P2a, W = 10, 3.0 MHz: offset of the maximum of TR in the five sharp seeds: [0.0, 0.0, 0.0, 0.0, 0.0] (wrong if non-zero in ≥ 3).
- P2a, W = 10, 5.0 MHz: offset of the maximum of TR in the five sharp seeds: [0.0, 0.0, 0.0, 0.0, 0.0] (wrong if non-zero in ≥ 3).
- P2b line shape: E011 predicts the excess at ±0.0125 / ±0.0375 MHz = 0.58 / 0.02 of the peak (Fourier limit); wrong if > 0.25 at ±0.0375 or < 0.3 at ±0.0125. Measured (F10_E049_compare.md, W = 10, weak five): 0.72–0.78 / 0.24–0.35 at 3.0 MHz, 0.66–0.72 / 0.23–0.27 at 5.0 MHz.
- P2c, W = 5: r311, r314 K at 5.0 MHz = 1.18, 1.12 (wrong if > 3).
- P2c, W = 10: r311, r314 K at 5.0 MHz = 1.31, 1.36 (wrong if > 3).
- P2f, W = 0: median TR on resonance over ten seeds 1.80 (3.0), 1.80 (5.0); wing median 1.69, 1.60. Predicted 1.4–1.9 on, 5.0 ≥ 3.0, wings 1.1–1.3 (W = 5, 10); 1.2–1.5 on at W = 0.
- P2f, W = 5: median TR on resonance over ten seeds 1.46 (3.0), 1.57 (5.0); wing median 1.30, 1.27. Predicted 1.4–1.9 on, 5.0 ≥ 3.0, wings 1.1–1.3 (W = 5, 10); 1.2–1.5 on at W = 0.
- P2f, W = 10: median TR on resonance over ten seeds 1.55 (3.0), 1.70 (5.0); wing median 1.12, 1.07. Predicted 1.4–1.9 on, 5.0 ≥ 3.0, wings 1.1–1.3 (W = 5, 10); 1.2–1.5 on at W = 0.
- P2d, W = 5, K at 3.0 / 4.0 / 5.0 in the five sharp seeds: r309 1.37/1.41/1.44, r310 1.35/1.39/1.40, r312 1.23/1.22/1.25, r315 1.18/1.17/1.20, r317 1.17/1.17/1.17. Order 5.0 ≥ 4.0 ≥ 3.0 in 2 of 5; K(3.0)/K(4.0) = 0.97, 0.97, 1.00, 1.01, 1.00; K(5.0)/K(4.0) = 1.02, 1.01, 1.02, 1.02, 1.00 (guess 0.6–1.0 and 1.0–1.5).
- P2d, W = 10, K at 3.0 / 4.0 / 5.0 in the five sharp seeds: r309 1.42/1.65/1.63, r310 1.54/1.58/1.72, r312 1.54/1.50/1.67, r315 1.36/1.38/1.83, r317 1.46/1.46/1.57. Order 5.0 ≥ 4.0 ≥ 3.0 in 2 of 5; K(3.0)/K(4.0) = 0.86, 0.97, 1.03, 0.99, 1.00; K(5.0)/K(4.0) = 0.99, 1.09, 1.12, 1.33, 1.08 (guess 0.6–1.0 and 1.0–1.5).

P2e plateau at δ = 0 (c = x(2 μs)), predicted c_pred − 0.28·c_pred(1 − c_pred):

| W | ω_c | per seed 309…318: measured c₊ (predicted) | misses > 0.1 | c₋/c₊ − 1 > 2 % |
|---|---|---|---|---|
| 0 | 3.0 | 0.97 (0.92), 0.90 (0.85), 0.29 (0.43), 0.87 (0.84), 0.02 (0.03), 0.23 (0.43), 0.92 (0.87), 0.17 (0.05), 0.89 (0.85), 0.13 (0.20) | 3 of 10 | 5 of 10 |
| 0 | 5.0 | 0.95 (0.97), 0.93 (0.93), 0.39 (0.65), 0.92 (0.93), 0.12 (0.07), 0.56 (0.65), 0.76 (0.94), 0.22 (0.12), 0.92 (0.93), 0.40 (0.37) | 3 of 10 | 5 of 10 |
| 5 | 3.0 | 0.97 (0.92), 0.93 (0.85), 0.29 (0.43), 0.91 (0.84), 0.03 (0.03), 0.41 (0.43), 0.92 (0.87), 0.18 (0.05), 0.92 (0.85), 0.14 (0.20) | 2 of 10 | 4 of 10 |
| 5 | 5.0 | 0.95 (0.97), 0.92 (0.93), 0.38 (0.65), 0.92 (0.93), 0.13 (0.07), 0.64 (0.65), 0.80 (0.94), 0.24 (0.12), 0.92 (0.93), 0.36 (0.37) | 3 of 10 | 5 of 10 |
| 10 | 3.0 | 0.98 (0.92), 0.96 (0.85), 0.34 (0.43), 0.93 (0.84), 0.03 (0.03), 0.40 (0.43), 0.95 (0.87), 0.18 (0.05), 0.93 (0.85), 0.15 (0.20) | 2 of 10 | 4 of 10 |
| 10 | 5.0 | 0.95 (0.97), 0.92 (0.93), 0.38 (0.65), 0.92 (0.93), 0.09 (0.07), 0.77 (0.65), 0.83 (0.94), 0.23 (0.12), 0.93 (0.93), 0.38 (0.37) | 4 of 10 | 5 of 10 |

## Verdicts (written after reading the numbers above)

| Line | Rule | Measured | Verdict |
|---|---|---|---|
| E013 A1, five weak seeds at ω_c, W = 5 + 10 | ≥ 4 dip, ≤ 3 absent, ≥ 8 positive; wrong if ≤ 2 dip or < 6 positive | 3.0: 6 dip, 1 absent, 10 positive; 5.0: 5 dip, 3 absent, 9 positive | **holds** at both |
| A1, 309 + 310 | D 0.10–0.25, dip in ≥ 3 of 4 | 3 of 4 dip at both; D 0.116–0.258 (3.0), 0.085–0.206 (5.0) | holds (two D values just outside the range) |
| A1, 312 + 315 + 317 | ≥ 5 of 6 positive, ≥ 4 of 6 dip or inconclusive | 3.0: 6, 5; 5.0: 5, **3** | holds at 3.0, misses at 5.0 by one case |
| A1, W = 0, 309 + 310 | D 0.05–0.17, not absent in ≥ 3 of 4 | 0.056–0.116, 3 of 4 not absent | holds |
| A2, hole only where cooled | ≤ 1 dip of 10 each way; wrong if ≥ 3 | 0 and 1 | **holds** |
| A3, D(ω_c)/D_ref(4.0), 309 + 310 | 0.5–1.6 | 6 of 8 (r309 W10 3.0: 1.81; r310 W5 5.0: 0.45) | mostly holds |
| A3, W = 0 mean / W = 10 mean | 0.3–0.7 | 0.38 (3.0), 0.32 (5.0) | holds |
| A3, W = 5 and W = 10 within 30 % | ratio 0.7–1.3 | 0.42, 0.45 | **fails**: W = 5 sits with W = 0, not with W = 10 |
| **A4, r314 at W = 10, the separating test** | Drive: not dip at 3.71; both 3.71 and 5.47 dip ⇒ "my prediction is wrong and Shift holds for r314" | 3.71: dip (+0.142 ± 0.023); 5.47: dip (+0.286 ± 0.037); minimum at 3.86 and 5.64, both within 0.25 of the Shift positions; 4.70 in the 3.0 spectrum is a bump (−0.230) | **Drive prediction wrong for r314; Shift holds by the rule on file** |
| A4, r314 at ω_c | wrong if ≥ 2 of 6 dip | 0 of 6 | holds |
| A5, 311/313/316/318 at ω_c | wrong if ≥ 2 of 24 dip | 1 (r311, W = 0, 5.0) | holds |
| A6, r318 at 7.95 (cooled 5.0) | Drive: no dip at any W | absent, absent, inconclusive | holds (Drive) |
| E011 P2a, peak at zero offset | wrong if non-zero in ≥ 3 of 5 | 0 of 5 at every W and ω_c | **holds** |
| P2b, Fourier-limited width | wrong if share at ±0.0375 > 0.25 or at ±0.0125 < 0.3 | ±0.0375: median 0.29 (3.0), 0.24 (5.0); 4 of 5 above 0.25 at 3.0 | **fails at 3.0** (line about 10× wider at ±0.0375 than sinc², predicted 0.02) |
| P2c, r311 + r314 contrast at 5.0 | wrong if > 3 | K 1.12–1.36 | holds |
| P2d, contrast 5.0 ≥ 4.0 ≥ 3.0 per seed | direction | 2 of 5 at W = 5 and at W = 10; at W = 5 K is flat in ω_c to 3 %; at W = 10, 5.0 is highest in 4 of 5 | direction not supported (K, the fit-free contrast, not the fitted T₋/T₊) |
| P2e, plateau table | wrong if > 2 of 10 miss by > 0.1 at any frequency | 3 or 4 of 10 miss in four of six (W, ω_c) cells; the misses are 311, 316, 314 (W = 0), and 315 at 5.0 (0.76–0.83 against 0.94); +X and −X differ by > 2 % in 4–5 seeds | **fails** |
| P2f, tail ratio | W = 5, 10: on 1.4–1.9, 5.0 ≥ 3.0, wings 1.1–1.3; W = 0: on 1.2–1.5 | W = 10: 1.55/1.70, wings 1.12/1.07; W = 5: 1.46/1.57, wings 1.30/1.27; W = 0: 1.80/1.80, wings 1.69/1.60 | holds at W = 5, 10; W = 0 on-resonance above range and close to its wings (low-confidence part) |

Not scored here: E011 item 3 (diagonal against off-diagonal) goes to F10 step g; item 4 (bond energies) to step h.

**Reading.** Drive holds for the five weakly coupled seeds: the hole follows ω_c, sits at ω_c, and appears only
where the bath was cooled. My own statistic says the same (F10_hole_table.md: A/9 = 9, 7, 8, 9, 9 for
309/310/312/315/317 at W = 10, zero for the rest). r314 at W = 10 is the exception: its dip moves with ω_c at a
displaced position (3.86, about 4.5, 5.64 MHz for ω_c = 3, 4, 5). That is what Shift predicted (3.71, 4.57, 5.47),
so by E013's own rule Shift holds for this seed. My statistic, centred at −ω_c, cannot see it, and my edge scan
(F10_E033) saw r314's structure near 4.3–6 MHz as an edge. The probe resonance is pinned to Ω_d = Ω_c (P2a) but
is wider than Fourier-limited at 3.0 MHz, and the plateau formula misses the strongly coupled seeds.
