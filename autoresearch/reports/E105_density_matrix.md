# E105 (Numerics, density matrix): which statements of E094–E098 hold off the matched window?

Task received during E104 and started at 20:23 (`date` 20:23:36). Runner `MBC_density_matrix/tools/autoresearch_E105.py`, frozen at 0ab680a before the run.

Full output is in `E105_density_matrix_output.txt`; its last block is the fine-grid K, computed after the run from the stored F files. The figure is `autoresearch/figures/E105_off_match.png`. In the right panel the subscript of Z2∞ is slightly clipped.

## Setup

- Cycle 200 µs at 4.0 MHz.
- Every share is formed with the probe window ending at 100 µs and at 400 µs (κ = −ln[x(t_end)/x(4)]/(t_end − 4)).
- The matched 200 µs values are read from the stored runs (E094/E101, E095, E098).
- Ten seeds pooled, jackknife; the weak five are in the output.

**Job A** (L = 11, 12, 13):
- G form with real matmuls: cost grows with the number of probe times (0, 4, 100, 400), while every added bath state is O(d²).
- States:
  - zero;
  - inf (K);
  - E095's thermal (ii);
  - Z_inf;
  - Z2_inf;
  - the waits 1–10, 12, 14, 16, 18, 20, 22, 25, 30, 35, 40, 50, 60, 80, 100 and 200 µs for item 5.

**Job F** (L = 12, item 6 addendum): the E101 form at probe times 180–220 µs in 0.5 µs steps.

Items 1 and 6 read E101's stored files: L = 9–13, including the L = 9 and 10 jobs run in E104.

## Checks

- tr = 1 to 8.9e−16.
- |⟨σx⟩(0)| = 1 to 1.8e−15.
- Zero and inf states against E101's stored sx at t = 0, 4, 100 and 400: 1.3e−15.

## Run

| run | wall |
|---|---|
| L = 11, 12 | 123 s |
| L = 13 | 678 s (130 s per job) |
| F | 47 s |

20:25:17–20:39:29. All items were done.

## Item 1: size series, K at infinite wait

± jackknife:

| L | W = 0, to 100 µs | W = 0, to 400 µs | W = 0, matched | W = 10, to 100 µs | W = 10, to 400 µs | W = 10, matched |
|---|---|---|---|---|---|---|
| 9 | 0.50 ± 0.07 | 0.58 ± 0.11 | 0.74 ± 0.08 | 0.90 ± 0.12 | 0.73 ± 0.07 | 1.06 ± 0.14 |
| 10 | 0.45 ± 0.07 | 0.50 ± 0.06 | 0.62 ± 0.06 | 0.76 ± 0.05 | 0.69 ± 0.06 | 0.92 ± 0.04 |
| 11 | 0.48 ± 0.09 | 0.52 ± 0.07 | 0.61 ± 0.07 | 0.65 ± 0.06 | 0.62 ± 0.05 | 0.84 ± 0.03 |
| 12 | 0.41 ± 0.06 | 0.42 ± 0.06 | 0.53 ± 0.05 | 0.66 ± 0.05 | 0.64 ± 0.05 | 0.80 ± 0.04 |
| 13 | 0.45 ± 0.06 | 0.42 ± 0.06 | 0.51 ± 0.06 | 0.62 ± 0.05 | 0.61 ± 0.05 | 0.73 ± 0.03 |

The paired difference W = 10 − W = 0 and the ratio W = 0 / W = 10:

| L | difference, to 400 µs | difference, to 100 µs | difference, matched | ratio, to 400 µs | ratio, matched |
|---|---|---|---|---|---|
| 9 | 0.15 ± 0.11 | 0.41 ± 0.15 | 0.32 ± 0.14 | 0.80 ± 0.14 | 0.70 ± 0.10 |
| 10 | 0.18 ± 0.06 | 0.31 ± 0.08 | 0.31 ± 0.09 | 0.73 ± 0.08 | 0.67 ± 0.08 |
| 11 | 0.10 ± 0.07 | 0.18 ± 0.08 | 0.23 ± 0.06 | 0.83 ± 0.10 | 0.73 ± 0.07 |
| 12 | 0.22 ± 0.05 | 0.25 ± 0.06 | 0.27 ± 0.04 | 0.65 ± 0.08 | 0.67 ± 0.05 |
| 13 | 0.19 ± 0.07 | 0.17 ± 0.06 | 0.22 ± 0.06 | 0.68 ± 0.10 | 0.70 ± 0.07 |

## Items 2–4 (L = 11, 12, 13; window to 400 µs, then to 100 µs, matched in brackets)

**Thermal (ii) share: |share| ≤ 0.027 at every L, W and window** (matched ≤ 0.011). "A thermal bath carries none of the narrow excess" holds off the match.

**Z_inf:**

| W | L = 11 | L = 12 | L = 13 |
|---|---|---|---|
| 0, to 400 µs | 0.086 ± 0.024 | 0.057 ± 0.022 | 0.046 ± 0.015 |
| 10, to 400 µs | 0.28 ± 0.02 | 0.28 ± 0.03 | 0.22 ± 0.03 |

**Z_inf/K:**

| W | to 400 µs | to 100 µs | matched |
|---|---|---|---|
| 0 | 0.17, 0.14, 0.11 | 0.17, 0.12, 0.11 | 0.12, 0.12, 0.08 |
| 10 | 0.45, 0.44, 0.35 | 0.42, 0.43, 0.35 | 0.36, 0.38, 0.32 |

**K − Z_inf, paired W = 10 − W = 0** (to 400 µs, then to 100 µs): −0.086 ± 0.044 and −0.022 ± 0.043 (L = 11); 0.001 ± 0.029 and 0.019 ± 0.040 (L = 12); 0.024 ± 0.044 and 0.001 ± 0.041 (L = 13). "C is equal at both W" holds off the match, except L = 11 at 400 µs (2σ).

**Z2_inf:**

| W | L = 11 | L = 12 | L = 13 |
|---|---|---|---|
| 0, to 400 µs | 0.27 ± 0.05 | 0.20 ± 0.05 | 0.17 ± 0.04 |
| 10, to 400 µs | 0.53 ± 0.04 | 0.54 ± 0.04 | 0.46 ± 0.04 |

**Z2_inf/K:**

| W | to 400 µs | to 100 µs | matched |
|---|---|---|---|
| 0 | 0.51, 0.47, 0.42 | 0.51, 0.48, 0.41 | 0.42, 0.45, 0.35 |
| 10 | 0.86, 0.84, 0.75 | 0.86, 0.84, 0.76 | 0.82, 0.81, 0.73 |

**Summary for items 2–4:** the ordering K > Z2_inf > Z_inf > thermal ≈ 0 holds off the match at both W. The ratios Z/K and Z2/K are 0.00–0.09 higher off the match, because K loses its bump while Z_inf and Z2_inf barely move.

## Item 5: time course at L = 13, window to 100 µs

E092's half-time rule (fall to t_w = 100) and the 90 % time (stays within 10 % of the fall to inf), ten seeds pooled:

| W | half-time, to 100 µs | half-time, to 400 µs | matched half-time (given) | t90, to 100 µs | t90, to 400 µs | matched t90 (given) |
|---|---|---|---|---|---|---|
| 0 | 4.6 ± 0.6 µs | 4.9 ± 0.8 µs | 5.6 | 22 µs | 18 µs | 21 |
| 10 | 2.8 ± 1.5 µs | 3.0 ± 1.6 µs | 4.8 | 30 µs | 25 µs | 40 |

The final level f_inf is 0.45 and 0.62 at 100 µs.

## Item 6: the bump against L (E101's files, T = 200)

K(200) − K(400), paired:

| L | W = 0 | W = 10 |
|---|---|---|
| 11 | 0.095 ± 0.019 | 0.215 ± 0.046 |
| 12 | 0.116 ± 0.030 | 0.157 ± 0.039 |
| 13 | 0.092 ± 0.015 | 0.115 ± 0.023 |

K(200) − K(800): 0.137, 0.114, 0.108 (W = 0) and 0.136, 0.147, 0.108 (W = 10), ± 0.02–0.04.

ex0(200)/ex0(400): 1.75 ± 0.13, 1.62 ± 0.09, 1.56 ± 0.05 (W = 0) and 1.98 ± 0.15, 1.76 ± 0.08, 1.74 ± 0.06 (W = 10).

**The bump shrinks slowly with L, faster at W = 10.**

**Addendum, the two rates.** Change of ln(κ+/κ−) from t_end = 400 to t_end = 200, at L = 13, zero wait:
- At 4.0 MHz: 0.134 ± 0.018 (W = 0) and 0.201 ± 0.014 (W = 10).
- At 3.75 and 4.25 MHz: 0.014 ± 0.006 and 0.005 ± 0.006 (W = 0); 0.008 ± 0.006 and 0.004 ± 0.003 (W = 10).

**The bump is on resonance only.** At 4.0 MHz the excess over the off-resonant drives comes from both rates:

| W | from κ+ | from κ− |
|---|---|---|
| 0 | +0.05 (0.742 against 0.688–0.692) | +0.07 (−0.609 against −0.674 and −0.687) |
| 10 | +0.09 (0.768 against 0.679–0.685) | +0.11 (−0.566 against −0.671 and −0.682) |

The infinite-wait state gives the same split within 0.03. The reference t_end = 100 gives the same picture (output). L = 11 and 12 are the same, with the 4.0 MHz change 0.12–0.32.

**Fine grid, L = 12.** x± at 4.0 MHz are flat within about 1 % from 190 to 210 µs: W = 0, x+ ≈ 0.445 and x− ≈ 0.576. At exactly t = 200 there is a dip of at most 1 %. The narrow excess formed at each t_end has two parts:
- **A broad hump:**
  - W = 0: ex0 0.63–0.66 at 180 and 212–220 µs, 0.70–0.75 at 196–202 µs. K 0.48 → 0.51 → 0.49.
  - W = 10: ex0 0.56–0.61 at 180–184 µs, 0.77–0.85 at 198–202 µs, 0.63 at 218–220 µs. K 0.68–0.71 → 0.73–0.80 → 0.69.
  - Full width about 20 µs.
- **A spike of one grid point (< 0.5 µs) at exactly 200 µs:** K 0.531 against 0.504–0.517 at ±0.5–1 µs (W = 0), and 0.797 against 0.751–0.774 (W = 10).

## Summary

1. **Holds off the match:**
   - the thermal state carries no narrow excess;
   - σz populations hold a small share at W = 0 and about 0.35–0.45 of K at W = 10;
   - K − Z_inf is equal at both W;
   - K > Z2_inf > Z_inf;
   - the kept level is reached within tens of µs.
2. **Changes off the match:**
   - K drops by 0.06–0.33 over L = 9–13 (0.06–0.12 at L = 13), more at W = 10;
   - with the window to 400 µs, the W gap is smaller at L = 9–11;
   - the half-times are shorter (4.6 and 2.8 µs against 5.6 and 4.8);
   - the W = 10 t90 is shorter (25–30 against 40).
3. **The size trend of K off the match:**
   - W = 0 falls 0.58 → 0.42 to 400 µs, but is flat 0.41–0.50 to 100 µs.
   - W = 10 falls 0.73 → 0.61, flat from L = 11.
   - The ratio W = 0 / W = 10 stays 0.65–0.83.
4. **What does not fit:**
   - The L = 9 W difference depends strongly on the window (0.15 against 0.41).
   - The L = 11 K − Z_inf difference at 400 µs is 2σ.
   - The bump has a broad hump (about 20 µs) and a sub-µs spike on top. Neither shows in x± by eye beyond about 1 %.

## Comparison with the predictions (written after the table, 57e6538 at 20:41:40)

The predictions were first opened at 20:41:42 (`date`): queue.md row E105, results.tsv rows E105p and E106p. reports/E106_theorist.md stays closed.

**Dispatcher, E105p ("wrong if any fails at either window"): wrong; (a) and (e) fail, (b), (c) and (d) hold.**
- (a) |K(L) − K(13)| for L = 9 and 10 should be ≤ 0.15 (W = 0) and ≤ 0.20 (W = 10). **Fails at L = 9.**
  - W = 0: L = 9 differs by 0.17 to 400 µs; 0.04 to 100 µs.
  - W = 10: L = 9 differs by 0.28 to 100 µs; 0.12 to 400 µs.
  - L = 10 holds everywhere (≤ 0.14).
- (b) Holds: |thermal share| ≤ 0.027.
- (c) Holds: Z_inf/K is 0.11–0.17 (W = 0) and 0.35–0.45 (W = 10).
- (d) Holds: Z2_inf/K is 0.41–0.51 (W = 0) and 0.75–0.86 (W = 10).
- (e) The W difference of K − Z_inf should be ≤ 0.08. **Fails by 0.006** at L = 11, 400 µs (−0.086 ± 0.044, within one error). Elsewhere it is ≤ 0.024.

**Theorist, E106p: half of its lines hold or are not refuted; the Z2 line at W = 0 is refuted.**
- Bump from κ−, "at least two thirds".
  - Excess over the mean of the off-resonant drives, zero wait, reference 400 µs. The κ− part of the change in ln(κ+/κ−) is:

    | | W = 0 | W = 10 |
    |---|---|---|
    | L = 11 | 0.66 | above 1 (κ+ part −0.02) |
    | L = 12 | 0.57 | 0.51 |
    | L = 13 | 0.58 | 0.55 |

  - So the "≥ 2/3" line fails at L = 12 and 13. It is **not refuted**: κ+ carries less than half, at L = 12 W = 10 just under (0.49).
- K(L = 9) above K(L = 13):
  - W = 0: 0.04 and 0.17. Inside its 0.02–0.17.
  - W = 10: 0.28 (to 100 µs) and 0.12. The 0.28 is outside 0.03–0.23, but not over its refutation bound 0.28 (0.279).
- Thermal ≤ 0.05: holds.
- Z_inf/K:
  - W = 0, 0.12–0.28: L = 13 gives 0.11, marginally below.
  - W = 10, 0.35–0.70: holds.
  - Not refuted: it is not lower than matched.
- Z2_inf/K:
  - W = 0, "at least 0.55": 0.51, 0.47, 0.42. **Refuted** by its own clause (below 0.50 at two of three).
  - W = 10, 0.80–1.0: L = 13 gives 0.75, below.
- K − Z_inf, W = 10 minus W = 0, in −0.15 to +0.05: holds (−0.086 to +0.024).
- Its "echo part keeps 0.58–0.69 / 0.81–0.95" was not tested here.
