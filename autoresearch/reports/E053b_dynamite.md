# E053b (Numerics, dynamite): P1–P1 bond energy change after one cycle against the sum-rule weight, W = 5 and 10

2026-12-18, F10 step c. Sweep block E: `results/cool1_pairwise_L17_W{5,10}_Oc2.828`, one cycle at 4.0 MHz from
|−X⟩ ⊗ Haar, r309–318 × i14–63.

- Script `scripts/ar_E053b_bond_energy_blockE.py` (729d60f). It is a copy of the E053 script. Changed:
  - the data source (per-init files, averaged over the 50 inits per realization before anything else; linear);
  - the job list and the colours;
  - the two-panel width and the title;
  - the output names.
  All definitions are E053's.
- Numbers in `E053b_numbers.json`; figure `autoresearch/figures/K3_bond_energy_vs_weight_blockE.png`.
- **This table was committed before I opened the prediction in `autoresearch/queue.md` at 50bb151.**

## Own table

Medians over realizations, with 95 % bootstrap intervals. The W ≤ 1 rows are E053 (July, 150 realizations ×
150 inits); the W = 5, 10 rows are block E (10 realizations × 50 inits).

| W | n | ΔE_bath, r309–318 mean | Top 1 | Top 3 | Top 10 | Bonds of the 2 strongest P1 | ρ(−ΔE, w) | Asym. near-2 / bath |
|---|---|---|---|---|---|---|---|---|
| 0 | 150 | −1.028 | 0.036 | 0.129 | 0.238 | 0.202 [0.161, 0.253] | +0.315 [0.279, 0.339] | 1.177 / 1.077 |
| 1 | 150 | −1.005 | 0.036 | 0.130 | 0.240 | 0.205 | +0.314 | 1.175 / 1.075 |
| **5** | 10 | **−0.536** | 0.015 | 0.072 | 0.105 | **0.123 [0.059, 0.390]** | **+0.226 [0.156, 0.415]** | 1.079 / 1.029 |
| **10** | 10 | **−0.204** | 0.021 | 0.136 | 0.173 | **0.129 [−0.055, 0.426]** | **+0.099 [−0.013, 0.329]** | 1.006 / 1.010 |

- The sum of bonds equals the collective P1–P1 energy change to 2e-15.
- The bath gives up less energy with disorder: −1.03, −0.54 and −0.20 MHz at W = 0, 5 and 10.
- With disorder, the share carried by the bonds of the two strongest P1 does not rise. It falls from 0.20 to
  0.12–0.13. ρ falls from +0.32 to +0.23 and +0.10. The intervals at W = 10 are wide (10 realizations).

Per seed at W = 10 (share near-2, ρ):

| | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 |
|---|---|---|---|---|---|---|---|---|---|---|
| Share near-2 | −0.05 | −0.09 | 0.27 | −0.06 | 0.22 | 0.54 | 0.32 | 0.78 | 0.04 | −0.09 |
| ρ | −0.01 | −0.06 | 0.44 | 0.09 | 0.15 | 0.33 | 0.03 | 0.46 | 0.11 | −0.05 |

At W = 10 the C6 "narrow" seeds (309, 310, 312, 317) have near-2 shares of about zero. The large shares are in
311, 313, 314 and 316, the seeds with a strongly tilted NV. That split was not part of the question and is
reported as seen.

## Against the prediction (opened after 5027b1f)

The prediction is in `autoresearch/queue.md` at 50bb151, row E053, and was unopened before 5027b1f. At W = 10:

- the bonds containing one of the two P1 most strongly coupled to the NV carry **at least half** of the P1–P1
  change (median over realizations);
- ρ(ΔE, w) ≥ **+0.5**.

| Quantity, W = 10 | Predicted | Measured (median, 95 %) | Verdict |
|---|---|---|---|
| Share, bonds of the 2 strongest P1 | ≥ 0.5 | 0.129 [−0.055, 0.426] | **fails**; the upper bound is below 0.5 |
| ρ(−ΔE, w) | ≥ +0.5 | +0.099 [−0.013, 0.329] | **fails**; the upper bound is below 0.5 |

Both parts fail. At W = 5 they fail as well: 0.12 [0.06, 0.39] and +0.23 [0.16, 0.42].

**The broad bath change is not local cooling of the bonds next to the NV at either W.** Disorder makes it less
concentrated by weight, not more: ρ is +0.32 at W = 0 and +0.10 at W = 10. Only 2 of the 10 seeds reach a
near-2 share ≥ 0.5 (314: 0.54; 316: 0.78). Both are strongly tilted seeds outside the C6 group.

Caveat: 10 realizations against E053's 150. The W = 0 interval was ±0.05 there; here it is about ±0.25.
