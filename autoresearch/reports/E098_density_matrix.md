# E098 — which coherences hold the probe's kept level (exact density matrix, L = 9 to 13)

Numerics (density matrix), 2026-12-24. Code: `MBC_density_matrix` commit `c778380` (`tools/autoresearch_E098.py`),
with E097's cycle and probe. Data: `MBC_density_matrix/data/hole_split/E098/` (local). Printed output:
`E098_density_matrix_output.txt` (all columns).

**Run time** (from `date`, commit stamps and the run log):
- Task started 19:17:10; runner committed 19:17:17 (smoke test of one L = 9 job, 0.05 s).
- L = 11–13: 60 jobs in 1275 s, from 19:17:22.
- L = 9, 10: 40 jobs in 4 s. The run ended at 19:38:43.
- A hard stop at 19:44:10 was armed and not reached. Report: 19:38:50.
- **Not done:** nothing; items 1–4 all ran.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the
comparison, a later commit. `E099_theorist.md` was not opened.

## Setup and checks

- ρ_B after the cycle = D + O in the σ_z configuration basis (D diagonal, O off-diagonal, traceless). "∞" means
  dephased in the H_B eigenbasis.
- States probed (shares of the zero-wait narrow excess):
  - **K:** ρ_B ∞.
  - **Z_∞:** D ∞.
  - **Item 2:** 1/2ⁿ + O_∞, probed directly. The probe is linear in the operator: ⟨σ_x⟩(t) = Σ G ρ, and O is
    traceless, so ⟨σ_x⟩(0) = ±1. x(t), κ, K and the narrow excess are therefore formed exactly as for a state; the
    pipeline needed no change.
  - **Item 3:** D + O₂, where O₂ keeps only the elements between configurations that differ by one exchanged up/down
    pair (Hamming distance 2): **Z2** (no wait) and **Z2_∞**.
  - **Item 4:** D + the exchange coherences of only the m P1 pairs with the largest |J_pm| (m = 1, 2, 3), after ∞.
- Ten seeds pooled (x averaged, then κ) and the weak five. Jackknife over seeds, paired against K and across W.
- **Checks:**
  - traces = 1 to 6.7e-16;
  - the state rebuilt from D + O₂ + (Hamming > 2 part) gives exactly ρ_B ∞ (max |⟨σ_x⟩| difference 0.0);
  - K here equals E094/E097 exactly.

## Results

### Item 1: C = K − Z_∞ from E097's files, paired across W

| L | C, W = 0 | C, W = 10 | W 10 − W 0 (paired) |
|---|---|---|---|
| 9 | 0.636 ± 0.072 | 0.646 ± 0.127 | +0.010 ± 0.133 |
| 10 | 0.541 ± 0.046 | 0.522 ± 0.034 | −0.019 ± 0.063 |
| 11 | 0.538 ± 0.067 | 0.534 ± 0.046 | −0.004 ± 0.037 |
| 12 | 0.466 ± 0.034 | 0.491 ± 0.032 | +0.025 ± 0.030 |
| 13 | 0.466 ± 0.044 | 0.491 ± 0.039 | +0.026 ± 0.043 |

**C is the same at both W at every size**: the paired difference is within one error everywhere, and below 0.03 in
size.

### Item 2: additivity — the off-diagonal part probed on its own

| L | W | C = K − Z_∞ | share of 1/2ⁿ + O_∞ | O_∞ − C (paired) |
|---|---|---|---|---|
| 9 | 0 | 0.636 | 0.443 ± 0.067 | −0.193 ± 0.029 |
| 9 | 10 | 0.646 | 0.360 ± 0.043 | −0.285 ± 0.107 |
| 10 | 0 | 0.541 | 0.399 ± 0.039 | −0.142 ± 0.022 |
| 10 | 10 | 0.522 | 0.333 ± 0.031 | −0.189 ± 0.028 |
| 11 | 0 | 0.538 | 0.388 ± 0.068 | −0.151 ± 0.018 |
| 11 | 10 | 0.534 | 0.338 ± 0.044 | −0.196 ± 0.026 |
| 12 | 0 | 0.466 | 0.340 ± 0.034 | −0.126 ± 0.021 |
| 12 | 10 | 0.491 | 0.353 ± 0.027 | −0.138 ± 0.016 |
| 13 | 0 | 0.466 | 0.337 ± 0.046 | −0.128 ± 0.032 |
| 13 | 10 | 0.491 | 0.367 ± 0.037 | −0.124 ± 0.010 |

- **The narrow excess does not add.** The off-diagonal part probed alone gives 0.56–0.75 of C, and is 0.12–0.29
  below C at 4–12 paired errors (2.7 at W = 10, L = 9).
- K is a ratio of decay rates: the narrow excess is not linear in the state, and the diagonal and off-diagonal
  parts interact in it.
- The directly probed off-diagonal share is itself **nearly W-blind** from L = 12: 0.34 vs 0.35, and 0.34 vs 0.37.
  At L = 9–11 it is 0.05–0.08 lower at W = 10.

### Item 3: one-pair exchange coherences (Hamming distance 2)

| L | W | K | Z2 (no wait) | Z2_∞ | Z2_∞/K | K − Z2_∞ (paired) | ‖O₂‖/‖O‖ (median over seeds) |
|---|---|---|---|---|---|---|---|
| 9 | 0 | 0.740 | 0.503 ± 0.053 | 0.360 ± 0.049 | 0.49 | 0.380 ± 0.066 | 0.69 |
| 9 | 10 | 1.059 | 0.882 ± 0.066 | 0.921 ± 0.128 | 0.87 | 0.138 ± 0.052 | 0.82 |
| 10 | 0 | 0.617 | 0.575 ± 0.035 | 0.337 ± 0.042 | 0.55 | 0.281 ± 0.028 | 0.64 |
| 10 | 10 | 0.924 | 0.852 ± 0.046 | 0.789 ± 0.059 | 0.85 | 0.136 ± 0.029 | 0.79 |
| 11 | 0 | 0.612 | 0.382 ± 0.028 | 0.258 ± 0.035 | 0.42 | 0.354 ± 0.045 | 0.57 |
| 11 | 10 | 0.837 | 0.811 ± 0.027 | 0.688 ± 0.026 | 0.82 | 0.149 ± 0.026 | 0.74 |
| 12 | 0 | 0.531 | 0.389 ± 0.034 | 0.241 ± 0.034 | 0.45 | 0.290 ± 0.021 | 0.54 |
| 12 | 10 | 0.797 | 0.756 ± 0.031 | 0.644 ± 0.039 | 0.81 | 0.153 ± 0.019 | 0.70 |
| 13 | 0 | 0.508 | 0.287 ± 0.031 | 0.180 ± 0.035 | 0.35 | 0.329 ± 0.025 | 0.47 |
| 13 | 10 | 0.727 | 0.667 ± 0.034 | 0.530 ± 0.035 | 0.73 | 0.196 ± 0.028 | 0.64 |

- **At W = 10 the one-pair exchange coherences hold most of the kept level:** Z2_∞/K is 0.73–0.87.
- **At W = 0 they hold under half**, 0.35–0.55, and the fraction falls with L.
- They also carry less of ‖O‖ at W = 0 (0.47–0.69, against 0.64–0.82 at W = 10). At W = 0 more of the kept level
  sits in coherences of higher order (Hamming distance ≥ 4).

### Item 4: only the m most strongly coupled pairs (exchange coherences), after ∞

| L | W | Z_∞ | m = 1 | m = 2 | m = 3 | Z2_∞ (all pairs) | K |
|---|---|---|---|---|---|---|---|
| 9 | 0 | 0.104 | 0.146 | 0.186 | 0.203 | 0.360 | 0.740 |
| 9 | 10 | 0.413 | 0.482 | 0.592 | 0.634 | 0.921 | 1.059 |
| 11 | 0 | 0.073 | 0.088 | 0.114 | 0.127 | 0.258 | 0.612 |
| 11 | 10 | 0.303 | 0.357 | 0.398 | 0.447 | 0.688 | 0.837 |
| 13 | 0 | 0.043 | 0.060 | 0.073 | 0.085 | 0.180 | 0.508 |
| 13 | 10 | 0.235 | 0.275 | 0.307 | 0.336 | 0.530 | 0.727 |

(L = 10 and 12 are in the output.)
- **A few tight pairs do not hold it.**
  - Three pairs add 0.04–0.14 above Z_∞ at L = 11–13 (0.10–0.22 at L = 9). All pairs add 0.14–0.51.
  - The top pair's |J_pm| at L = 13 ranges from 1.6 to 11.9 MHz over the seeds (output).

## Figure

`autoresearch/figures/E098_coherences.png`:
- Left: K (filled), Z_∞ (crosses) and Z2_∞ (open squares) against L.
- Right: C = K − Z_∞ with jackknife errors, and the directly probed share of 1/2ⁿ + O_∞ (open diamonds).
- W = 0 is navy and W = 10 crimson. The legends sit under the panels; the x label L touches the top of them.

## Comparison with E098p (dispatcher)

**Prediction first opened at 19:39:46** (by `date`). That was after the table commit `fb8027f` (19:39:30). Three typed
ranges in the table were corrected before that time, but their commit (`9f7b2c0`, 19:39:59) landed after it: the
first attempt failed on an index lock held by another session. Read: `results.tsv` row E098p (commit `33beeb6`), for
L = 11, 12, 13.

| line | predicted | found | verdict |
|---|---|---|---|
| (a) \|C(W 10) − C(W 0)\| ≤ 0.06 (paired) | ≤ 0.06 | −0.004 ± 0.037, +0.025 ± 0.030, +0.026 ± 0.043 | holds |
| (b) share of 1/2ⁿ + O_∞ equals C within 0.05, each size and W | within 0.05 | O_∞ − C = −0.151, −0.196 (L 11); −0.126, −0.138 (12); −0.128, −0.124 (13); ± 0.01–0.03 | **fails at every point** |
| (c) Z2_∞ ≥ 0.75 K, each size and both W | ≥ 0.75 | W 0: 0.42, 0.45, 0.35; W 10: 0.82, 0.81, 0.73 | **fails** (all of W 0; W 10 at L 13 by 0.02) |

The prediction is **wrong** on (b) and (c). (a) holds: the part of K beyond the configuration populations is the
same at both W.

**Reading:**
- **The W difference of K lies wholly in Z_∞** (item 1, paired), as the dispatcher read it. But the split
  K = Z_∞ + C is not an additive decomposition of the probe: probed alone, the off-diagonal part carries only
  0.56–0.75 of C.
- **Exchange coherences of single pairs** carry most of the kept level at W = 10, but under half at W = 0. There
  higher-order coherences matter, and their share grows with L.
- **A few tight pairs are not enough at either W:** three pairs add at most 0.14.
