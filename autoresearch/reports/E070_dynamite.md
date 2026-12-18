# E070 (dynamite): correlation between successive reset outcomes, L = 17

C = ⟨P₂⟩(+ at reset 1) − ⟨P₂⟩(− at reset 1), with P₂ = (1 + E_NV(T)/(Ω/√2))/2 at the end of cycle 2 (the probability of + at the next reset; −X is the reset state). Analysis of data on disk only. Script `scripts/ar_E070_click_correlation.py` (committed before its first run, 6562242). Full table `E070_table.md`, numbers `E070_numbers.json`, figure `autoresearch/figures/E070_click_L17.png`. Run time 25 s, one process.

## Data and outcome rebuild

- **Sweep:** cycle 1 is block A (`cool1_L17_W{W}_Oc{o}`), cycle 2 is block B (`detect_W{W}_Oc{o}_Od{o}_resetmX`, Od = Oc), as in E066. W = 0, 5, 10; ω_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; seeds 309–318; inits 14–63. That gives 240 cells of 50 trajectories.
- **traj_conv:** W = 10, 4.0 MHz, seeds 312 and 313, 1000 trajectories each, over cycles 1, 2 and 3_seedfix.
- **Outcome rebuild (as E029/E039):** p = (1 + E_NV(T)/(Ω/√2))/2 at the end of the cycle before the reset; the outcome is + if `default_rng(init seed + offset).random() < p`. The configs use the legacy policy, with offset 0 in the sweep and in traj_conv reset 1, and offset 30000 in reset 2 (cycle3_seedfix).
- **Check against E034:** traj_conv 312 gives ⟨P₂⟩₊ = 0.1518 and ⟨P₂⟩₋ = 0.1191; 313 gives 0.5436 and 0.4061. Both match E034's numbers.
- **The exact Ω matters:** Ω/√2 = ω_c/2 exactly; the Oc labels in the job names are rounded to 3 decimals.

## Pooling over the 8 frequencies: two ways, and only one is clean

The task asks to pool the two class means over the 8 runs, weighted by trajectory counts, and then take the difference. That mixes the frequencies. The + fraction changes with ω_c (n₊ per cell ranges from 2 to 23 of 50), and so does the level of P₂. The + class therefore holds mostly trajectories from the runs with high P₂, and the pooled C picks up the spread of P₂ between frequencies.
- Example, seed 310 at W = 0: pooled C = +0.130, while every per-ω_c C is between −0.03 and +0.03.
- I report both. **C_strat** is the inverse-variance mean of the per-ω_c C; it compares + with − at the same frequency. It is the one to read. The pooled C is in the table as asked.

## Results

Per seed, C_strat (the pooled-class C is in brackets). The error is from the spread of P₂ within each class over the 50 Haar states. That spread is tiny (typicality), so the per-seed errors are 1e-4 or less.

| seed | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| **309** | +0.020 (+0.086) | +0.033 (+0.083) | +0.034 (+0.077) |
| **310** | +0.005 (+0.130) | +0.009 (+0.114) | +0.037 (+0.095) |
| *311* | +0.003 (+0.012) | +0.012 (+0.021) | +0.034 (+0.047) |
| **312** | −0.025 (+0.100) | +0.014 (+0.102) | +0.031 (+0.098) |
| 313 | +0.026 (+0.028) | +0.079 (+0.081) | +0.135 (+0.139) |
| *314* | −0.016 (+0.021) | +0.000 (+0.020) | +0.026 (+0.064) |
| **315** | +0.003 (+0.052) | +0.031 (+0.058) | +0.035 (+0.061) |
| 316 | +0.034 (+0.041) | +0.153 (+0.166) | +0.168 (+0.183) |
| **317** | −0.008 (+0.052) | +0.018 (+0.075) | +0.044 (+0.099) |
| 318 | +0.014 (+0.031) | +0.033 (+0.052) | +0.076 (+0.094) |

**Counts**
- Seeds with C > 0, C_strat (pooled-class C in brackets):
  - W = 0: 7/10 (10/10); 7 are above 3σ and 3 below −3σ.
  - W = 5: 10/10 (10/10).
  - W = 10: 10/10 (10/10).
- Seeds with C(W = 10) > C(W = 0): 10/10 for C_strat, 7/10 for the pooled-class C.
- Medians, C_strat: **+0.004 (W0), +0.025 (W5), +0.036 (W10)**. Pooled-class C: +0.046, +0.078, +0.095.
- Usable cells (n₊ ≥ 3 and n₋ ≥ 3): 79 at W0, 80 at W5, 78 at W10, out of 80 each. The 3 cells that fail are all at 8 MHz (n₊ = 2).
- All cells: C > 0 in 52/79 (W0), 73/80 (W5), 78/78 (W10).

**Per cooling frequency** (median over seeds, usable cells; table §2):
- W = 10 is positive at every ω_c: +0.086 at 1 MHz falling to +0.022 at 8 MHz.
- W = 5 runs from +0.042 to +0.000.
- **W = 0 changes sign:** +0.018 to +0.024 at 1–3 MHz, about 0 at 4.5 MHz, −0.021 at 8 MHz. The W = 0 seeds go negative from 4.5 MHz on (5/10, 4/10, 4/10, 3/9 seeds positive).
- C(W10) > C(W0) in 8/8 to 10/10 seeds at every ω_c.

**Do the shared draws bias C? (task item 2)**
- **Not measurably.** The draws do not depend on the state, and within a cell p hardly varies over the 50 Haar states (median sd 0.0011–0.0013). The + and − classes have the same mean p to 1e-4.
- Regressing P₂ on the outcome and on p − ⟨p⟩ within each cell gives C_adj = C to 1e-4: median +0.0064 / +0.0274 / +0.0413, against C = +0.0063 / +0.0273 / +0.0413 for W0 / W5 / W10.
- What the shared draws do cause:
  - The cells are not independent: the + class is nearly the same set of init labels in every cell of a seed.
  - There are fewer + outcomes than Σp: 1256 against 1458 (W0), 1184 against 1398 (W5), 970 against 1168 (W10), about 14 % fewer in each. This is the same draw set as the E066 caveat (mean u = 0.524).
  - The counts change the weights of the pooled C, but not the per-cell C, which is a difference of two class means that are each nearly constant.

## traj_conv, W = 10, 4.0 MHz (1000 independent draws per seed)

| seed | C: reset 1 → end c2 | C: reset 2 → end c3 | lag 2, C(2; 1): reset 1 → end c3 | C(2; 1)/C(1; 1) | n₊ at reset 1, reset 2 |
|---|---|---|---|---|---|
| **312** | +0.0326 ± 0.0001 | +0.0426 ± 0.0002 | +0.0185 ± 0.0009 | 0.57 ± 0.03 | 138, 104 |
| 313 | +0.1375 ± 0.0001 | +0.1421 ± 0.0034 | +0.1308 ± 0.0039 | 0.95 ± 0.03 | 461, 467 |

- **Lag 1 at reset 2.** The value at reset 2 is as large as at reset 1, or larger. At fixed p (C_adj) it is +0.042 for 312 and +0.124 for 313.
- **Lag 2 differs between the seeds.**
  - In 312 it halves. Within each reset-2 class the lag-2 effect is +0.001 (reset 2 = +) and +0.019 (reset 2 = −), so most of it goes through reset 2.
  - In 313 it hardly decays (0.95). It stays at +0.11 within both reset-2 classes: a direct memory of reset 1, not passed on through reset 2.
- **Bath energy**, full bath, E066 estimators, cv primary:

  | seed | r2 | r3 | r3/r2 |
  |---|---|---|---|
  | **312** | 0.758 | 0.648 ± 0.002 | 0.854 |
  | 313 | 0.612 | 0.493 ± 0.003 | 0.807 |

  - Estimator a gives the same values. Estimator b gives r3 = 0.586 (312) and 0.483 (313).
  - The mean bath-energy jump at reset 2 is +0.027 ± 0.014 (312, 2σ) and +0.004 ± 0.007 (313).
  -

## What does not fit / caveats

1. **The pooled-class C asked for is dominated by mixing over frequencies.** At W = 0 it gives 10/10 seeds positive and a median of +0.046. Compared at the same frequency, the median is +0.004, with 3 seeds clearly negative (312, 314, 317). The W ordering, C(W10) > C(W0), holds under both statistics.
2. **At W = 0 the sign depends on ω_c:** C is positive below 4 MHz and negative above 4.5 MHz. At W = 10 it is positive at every ω_c, but it falls about 4× from 1 to 8 MHz. No sweep frequency is 4.0 MHz. The 4.0 MHz numbers exist only in traj_conv (W = 10, two seeds).
3. **313 and 316 carry the largest C at W = 5 and 10** (0.08–0.17). These are the two seeds with the lowest r2 in E066, where the NV–P1 coupling is strongest. In the five weak seeds C_strat is +0.03 to +0.04 at W = 10.
4. **The sweep has only one reset**, so lag 2 and C at the second reset exist only in traj_conv (two seeds).
5. **The errors are statistical over the Haar states only.** Each cell has 50 draws, and the same draws are used in every cell. The sign counts across cells of one seed are therefore not independent tests.

## Comparison with the dispatcher's prediction (E070p, 5f014d9), written after the table was committed (41909b4)

- **(a) C > 0 in ≥ 8 of 10 seeds at W = 10:** 10/10 with the pooled-class C as defined, and 10/10 with C_strat. **Holds.**
- **(b) C(W = 10) > C(W = 0) in ≥ 7 of 10 seeds:** 7/10 with the pooled-class C as defined (exactly at the threshold), 10/10 with C_strat. **Holds.**
- **(c) traj_conv, both seeds:**
  - Lag 2 ≥ 0.7 of lag 1: 313 gives 0.95 ± 0.03 (holds); 312 gives 0.57 ± 0.03 (**fails**, 4σ below 0.7).
  - r3/r2 in [0.7, 0.9]: 0.854 (312) and 0.807 (313). Holds.
- **Verdict by the rule on file** (wrong if either part of (c) fails in either seed): **wrong**, on the 312 lag-2 ratio alone. (a) and (b) hold.

Not in the prediction:
- At W = 0 the sign of C depends on the cooling frequency: positive below 4 MHz, negative from 4.5 MHz.
- Compared at the same frequency, the W = 0 median is only +0.004, with 3 seeds clearly negative.
- In 312 the lag-2 effect goes almost entirely through reset 2. In 313 it is a direct memory of reset 1.
