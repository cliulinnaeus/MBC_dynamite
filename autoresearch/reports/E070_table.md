# E070: correlation between successive reset outcomes, L = 17 (dynamite)

C = ⟨P_next⟩(+ at the reset) − ⟨P_next⟩(− at the reset); P_next = (1 + E_NV(T)/(Ω/√2))/2 at the end of the cycle after the reset (P(+) at the next reset; −X is the reset state, P = 0 at the start of every cycle). Outcome rebuilt as E029/E039: + if default_rng(init seed + offset).random() < p, p = P(+) at the end of the cycle before. Error √(var₊/n₊ + var₋/n₋). Cell usable if n₊ ≥ 3 and n₋ ≥ 3. **Bold**: 309, 310, 312, 315, 317; *italic*: 311, 314. Script `scripts/ar_E070_click_correlation.py`.

## 1. Sweep (block A cycle 1 → reset → block B cycle 2 at Od = Oc), pooled over the 8 ω_c

Pooled as asked: the + and − class means over all trajectories of the 8 runs (counts as weights), then the difference. C_strat: inverse-variance mean of the per-ω_c C (removes differences in the P level between ω_c from the pooled C).

| seed | W=0: C pooled | C_strat | n₊/n | W=5: C pooled | C_strat | n₊/n | W=10: C pooled | C_strat | n₊/n |
|---|---|---|---|---|---|---|---|---|---|
| **309** | +0.0862 ± 0.0131 | +0.0195 ± 0.0001 | 74/400 | +0.0828 ± 0.0137 | +0.0326 ± 0.0002 | 49/400 | +0.0765 ± 0.0149 | +0.0343 ± 0.0002 | 35/400 |
| **310** | +0.1302 ± 0.0173 | +0.0054 ± 0.0002 | 75/400 | +0.1142 ± 0.0154 | +0.0091 ± 0.0001 | 69/400 | +0.0952 ± 0.0158 | +0.0369 ± 0.0001 | 44/400 |
| *311* | +0.0121 ± 0.0058 | +0.0028 ± 0.0001 | 159/400 | +0.0215 ± 0.0054 | +0.0123 ± 0.0002 | 157/400 | +0.0473 ± 0.0053 | +0.0344 ± 0.0001 | 146/400 |
| **312** | +0.0997 ± 0.0158 | -0.0253 ± 0.0001 | 97/400 | +0.1017 ± 0.0130 | +0.0139 ± 0.0001 | 87/400 | +0.0985 ± 0.0158 | +0.0305 ± 0.0001 | 49/400 |
| 313 | +0.0281 ± 0.0027 | +0.0260 ± 0.0001 | 172/400 | +0.0805 ± 0.0028 | +0.0788 ± 0.0001 | 171/400 | +0.1388 ± 0.0028 | +0.1345 ± 0.0001 | 171/400 |
| *314* | +0.0212 ± 0.0097 | -0.0158 ± 0.0001 | 146/400 | +0.0201 ± 0.0076 | +0.0004 ± 0.0001 | 150/400 | +0.0637 ± 0.0088 | +0.0256 ± 0.0001 | 121/400 |
| **315** | +0.0515 ± 0.0114 | +0.0031 ± 0.0002 | 106/400 | +0.0580 ± 0.0087 | +0.0309 ± 0.0001 | 97/400 | +0.0611 ± 0.0108 | +0.0347 ± 0.0001 | 54/400 |
| 316 | +0.0411 ± 0.0042 | +0.0344 ± 0.0001 | 164/400 | +0.1656 ± 0.0047 | +0.1525 ± 0.0001 | 159/400 | +0.1826 ± 0.0045 | +0.1677 ± 0.0001 | 161/400 |
| **317** | +0.0516 ± 0.0128 | -0.0081 ± 0.0001 | 116/400 | +0.0755 ± 0.0107 | +0.0183 ± 0.0001 | 98/400 | +0.0993 ± 0.0154 | +0.0438 ± 0.0002 | 49/400 |
| 318 | +0.0306 ± 0.0062 | +0.0135 ± 0.0001 | 147/400 | +0.0521 ± 0.0062 | +0.0328 ± 0.0001 | 147/400 | +0.0943 ± 0.0066 | +0.0763 ± 0.0001 | 140/400 |

| W | seeds C pooled > 0 | seeds C pooled > 2σ | median C pooled | median C_strat |
|---|---|---|---|---|
| 0 | 10/10 | 10/10 | +0.0463 | +0.0043 |
| 5 | 10/10 | 10/10 | +0.0780 | +0.0246 |
| 10 | 10/10 | 10/10 | +0.0947 | +0.0358 |

Seeds with C(W = 10) > C(W = 0), pooled: 7/10.

## 2. Per ω_c (median over seeds of usable cells; counts)

| ω_c (MHz) | W=0: median C | C>0 | usable | n₊ range | W=5: median C | C>0 | usable | n₊ range | W=10: median C | C>0 | usable | n₊ range | C(W10) > C(W0) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.0 | +0.0175 | 10/10 | 10/10 | 19–23 | +0.0419 | 10/10 | 10/10 | 13–23 | +0.0858 | 10/10 | 10/10 | 9–23 | 10/10 |
| 2.0 | +0.0235 | 10/10 | 10/10 | 14–23 | +0.0454 | 10/10 | 10/10 | 9–23 | +0.0577 | 10/10 | 10/10 | 7–23 | 10/10 |
| 3.0 | +0.0193 | 8/10 | 10/10 | 9–22 | +0.0379 | 10/10 | 10/10 | 7–22 | +0.0465 | 10/10 | 10/10 | 4–22 | 9/10 |
| 3.5 | +0.0093 | 8/10 | 10/10 | 8–21 | +0.0345 | 10/10 | 10/10 | 6–21 | +0.0394 | 10/10 | 10/10 | 4–21 | 9/10 |
| 4.5 | -0.0027 | 5/10 | 10/10 | 6–21 | +0.0244 | 10/10 | 10/10 | 4–21 | +0.0289 | 10/10 | 10/10 | 3–21 | 9/10 |
| 5.0 | -0.0085 | 4/10 | 10/10 | 4–21 | +0.0169 | 9/10 | 10/10 | 4–21 | +0.0257 | 10/10 | 10/10 | 3–21 | 10/10 |
| 6.0 | -0.0110 | 4/10 | 10/10 | 3–21 | +0.0086 | 8/10 | 10/10 | 3–21 | +0.0246 | 10/10 | 10/10 | 3–21 | 10/10 |
| 8.0 | -0.0205 | 3/9 | 9/10 | 2–20 | +0.0003 | 6/10 | 10/10 | 3–19 | +0.0222 | 8/8 | 8/10 | 2–19 | 8/8 |

## 3. Does the shared draw bias C? (outcome effect at fixed p)

The + class is the set of init labels whose draw u is below p. The 50 draws are the same in every cell, and p varies little over the 50 Haar states of one cell, so the classes are nearly the same init labels in every cell of a seed. C would be biased if P_next depended on the initial state through p. Test: within each cell, regress P_next on the outcome and on p − ⟨p⟩; C_adj is the outcome effect at fixed p. Median over usable cells, and the spread of p over the 50 states:

| W | median C | median C_adj | median slope dP_next/dp | median sd of p over inits | median ⟨p⟩₊ − ⟨p⟩₋ |
|---|---|---|---|---|---|
| 0 | +0.0063 | +0.0064 | +0.089 | 0.0013 | -0.0001 |
| 5 | +0.0273 | +0.0274 | +0.127 | 0.0012 | -0.0001 |
| 10 | +0.0413 | +0.0413 | +0.224 | 0.0011 | -0.0000 |

Mean draw over inits 14–63: 0.524. Outcome counts against Σp (all cells of a W):

- W = 0: n₊ = 1256, Σp = 1457.7 (binomial sd ≤ 38.2; the 50 draws are shared, so cells are not independent)
- W = 5: n₊ = 1184, Σp = 1397.9 (binomial sd ≤ 37.4; the 50 draws are shared, so cells are not independent)
- W = 10: n₊ = 970, Σp = 1167.9 (binomial sd ≤ 34.2; the 50 draws are shared, so cells are not independent)

## 4. traj_conv, W = 10, 4.0 MHz, 1000 trajectories per seed (independent draws)

Reset 1: offset 0, p from cycle 1; reset 2: cycle3_seedfix, offset 30000, p from cycle 2 (clean, N6).

| seed | C(reset 1 → P end c2) | C(reset 2 → P end c3) | C(2;1): reset 1 → P end c3 | C(2;1)/C(1;1) | n₊ reset 1, reset 2 |
|---|---|---|---|---|---|
| **312** | +0.0326 ± 0.0001 | +0.0426 ± 0.0002 | +0.0185 ± 0.0009 | 0.57 ± 0.03 | 138, 104 |
| 313 | +0.1375 ± 0.0001 | +0.1421 ± 0.0034 | +0.1308 ± 0.0039 | 0.95 ± 0.03 | 461, 467 |

Class means (P_next | +, P_next | −), and C_adj at fixed p:

| seed | link | ⟨P⟩₊ | ⟨P⟩₋ | C_adj |
|---|---|---|---|---|
| 312 | reset 1 → c2 | 0.1518 | 0.1191 | +0.0326 ± 0.0001 |
| 312 | reset 2 → c3 | 0.1495 | 0.1068 | +0.0420 ± 0.0002 |
| 312 | reset 1 → c3 | 0.1272 | 0.1087 | +0.0185 ± 0.0012 |
| 312 | reset 1 → c3, within reset 2 = + / − | | | +0.0012 ± 0.0003 / +0.0195 ± 0.0001 (plain C) |
| 313 | reset 1 → c2 | 0.5436 | 0.4061 | +0.1375 ± 0.0001 |
| 313 | reset 2 → c3 | 0.5435 | 0.4014 | +0.1241 ± 0.0001 |
| 313 | reset 1 → c3 | 0.5382 | 0.4075 | +0.1306 ± 0.0039 |
| 313 | reset 1 → c3, within reset 2 = + / − | | | +0.1067 ± 0.0001 / +0.1139 ± 0.0001 (plain C) |

Bath energy (full: onsite + ZZ + flip-flop), r_m = dE(m)/dE(1), estimators as E066 (a: from the measured cycle start; b: from the end of the previous cycle; cv: control variate on the reset jump, β pooled over the two seeds):

| seed | dE(1) | r2 cv | r3 cv | r3/r2 cv | r3 a | r3 b | mean jump reset 2 |
|---|---|---|---|---|---|---|---|
| **312** | -0.4684 | 0.7580 ± 0.0003 | 0.6476 ± 0.0016 | 0.854 | 0.6443 | 0.5860 | +0.0273 ± 0.0138 |
| 313 | -0.3747 | 0.6116 ± 0.0019 | 0.4933 ± 0.0030 | 0.807 | 0.4928 | 0.4829 | +0.0037 ± 0.0067 |
