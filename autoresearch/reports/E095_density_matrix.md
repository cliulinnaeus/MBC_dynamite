# E095 — does a thermal bath state carry the probe's narrow excess? (exact density matrix, L = 9 to 13)

Numerics (density matrix), 2026-12-24. Code: `MBC_density_matrix` commit `404dcb3` (`tools/autoresearch_E095.py`). It
uses E037's cycle and E092's probe (closed form). A figure-only fix after the run is in `3e9cff4` (legends, label).
Data: `MBC_density_matrix/data/hole_split/E095/` (local). Printed output: `E095_density_matrix_output.txt`.

**Run time** (from `date`, commit stamps and the run log):
- Task started 18:41:32; runner committed 18:41:43; smoke test (one L = 9 job, 0.1 s) at 18:41:44.
- L = 11, 12, 13: 60 jobs in 754 s, 18:41:52 to about 18:54:26.
- L = 9, 10: 40 jobs in 4 s; the run ended at 18:54:30.
- A hard stop at 19:08:30 was armed and not reached.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the
comparison, a later commit. Only the `results.tsv` row E095p will be read for it, as instructed.

## Setup

- Per (L, seed, W): one 200 µs cycle at 4.0 MHz, NV from −X, bath 1/2ⁿ, non-selective, NV traced out → ρ_B.
- Five bath states, each probed from ±X at 3.75, 4.0, 4.25 MHz:
  - **zero wait:** ρ_B;
  - **infinite wait:** ρ_B dephased in the H_B eigenbasis (degenerate projection; as E092/E094);
  - **thermal (i):** exp(−βH_B)/Z, one β with tr(ρH_B) = tr(ρ_B H_B);
  - **thermal (ii):** sector by sector in the P1 total S_z, with the sector weights of ρ_B kept and one β_m per
    sector matched to that sector's energy;
  - **identity/2ⁿ:** a check.
- Share = narrow excess of a state / narrow excess at zero wait. Background B = [K(3.75) + K(4.25)]/2 − 1.
- Pooled = x averaged over the seeds, then κ (as E094). Errors are jackknife over the ten seeds, paired across W
  for differences.
- **Conserved quantities of H_B:**
  - total P1 S_z (exact; the sector blocks) and H_B itself;
  - at W = 0, the global spin flip. It maps sector m to −m and is a parity inside the S_z = 0 sector, which exists
    for n even (L = 11, 13). Thermal (ii) does not resolve that parity.
  - I know of no other exact conserved quantity.

**Checks:**
- Traces of all five states = 1 to 6.7e-16.
- Energies of thermal (i) and (ii) equal the target to 7.9e-13 and 2.2e-13, below the requested 1e-10. The β roots
  converge to the same residual.
- Probe on identity/2ⁿ: K = 1 at all three drives to 1.1e-13.
- |⟨σ_x⟩(0)| = 1 to 2.0e-15.
- The infinite-wait probe reproduces E092/E094's stored values exactly (max difference 0.0 over 100 jobs).

## Results

**Share of the zero-wait narrow excess, ten seeds pooled ± jackknife:**

| L | W | infinite wait (E094) | thermal (i) | thermal (ii) | weak five: ∞ / (i) / (ii) |
|---|---|---|---|---|---|
| 9 | 0 | 0.740 ± 0.076 | −0.015 ± 0.015 | 0.002 ± 0.018 | 0.706 / −0.007 / 0.009 |
| 9 | 10 | 1.059 ± 0.140 | 0.001 ± 0.002 | 0.002 ± 0.002 | 0.980 / −0.001 / 0.000 |
| 10 | 0 | 0.617 ± 0.058 | −0.028 ± 0.020 | −0.025 ± 0.021 | 0.671 / −0.021 / −0.019 |
| 10 | 10 | 0.924 ± 0.041 | −0.002 ± 0.001 | −0.001 ± 0.001 | 0.877 / −0.001 / −0.000 |
| 11 | 0 | 0.612 ± 0.075 | 0.004 ± 0.009 | 0.006 ± 0.009 | 0.644 / 0.009 / 0.010 |
| 11 | 10 | 0.837 ± 0.030 | −0.002 ± 0.000 | −0.001 ± 0.000 | 0.856 / −0.001 / −0.001 |
| 12 | 0 | 0.531 ± 0.046 | −0.011 ± 0.011 | −0.011 ± 0.011 | 0.558 / −0.001 / −0.000 |
| 12 | 10 | 0.797 ± 0.036 | −0.002 ± 0.001 | −0.002 ± 0.001 | 0.823 / −0.001 / −0.001 |
| 13 | 0 | 0.508 ± 0.056 | −0.010 ± 0.008 | −0.009 ± 0.008 | 0.525 / −0.002 / −0.002 |
| 13 | 10 | 0.727 ± 0.032 | −0.002 ± 0.001 | −0.002 ± 0.001 | 0.770 / −0.001 / −0.001 |

W 10 − W 0 of the thermal (ii) share, paired: −0.000 ± 0.019, 0.024 ± 0.021, −0.007 ± 0.009, 0.009 ± 0.011,
0.007 ± 0.008 (L = 9–13).

- **The thermal states carry no narrow excess.** Their share is −0.03 to +0.01 at W = 0 and within ±0.003 at
  W = 10, at every size, for both (i) and (ii). The infinite-wait state keeps 0.51–1.06.
- **What the probe keeps is therefore memory beyond energy (and S_z) conservation.** None of it is the thermal
  value of the conserved quantities. The infinite-wait state differs from the thermal state only in how the
  populations are spread over the H_B eigenstates within each sector. That spread carries the whole kept level.

**Background B and K(4.0)** (ten seeds pooled):

| L | W | B zero | B ∞ | B (i) | B (ii) ± | K(4.0) zero | ∞ | (i) | (ii) |
|---|---|---|---|---|---|---|---|---|---|
| 9 | 0 | 0.367 | 0.366 | 0.268 | 0.268 ± 0.089 | 2.69 | 2.35 | 1.25 | 1.27 |
| 9 | 10 | 0.061 | 0.083 | 0.017 | 0.019 ± 0.007 | 2.46 | 2.57 | 1.02 | 1.02 |
| 10 | 0 | 0.458 | 0.448 | 0.234 | 0.241 ± 0.087 | 2.31 | 1.97 | 1.21 | 1.22 |
| 10 | 10 | 0.146 | 0.140 | 0.013 | 0.014 ± 0.004 | 2.02 | 1.95 | 1.01 | 1.01 |
| 11 | 0 | 0.375 | 0.396 | 0.253 | 0.261 ± 0.133 | 2.50 | 2.09 | 1.26 | 1.27 |
| 11 | 10 | 0.131 | 0.145 | 0.018 | 0.019 ± 0.006 | 2.22 | 2.06 | 1.02 | 1.02 |
| 12 | 0 | 0.435 | 0.431 | 0.243 | 0.248 ± 0.129 | 2.17 | 1.82 | 1.23 | 1.24 |
| 12 | 10 | 0.083 | 0.095 | 0.018 | 0.019 ± 0.006 | 1.89 | 1.74 | 1.02 | 1.02 |
| 13 | 0 | 0.497 | 0.490 | 0.316 | 0.321 ± 0.161 | 2.23 | 1.86 | 1.31 | 1.31 |
| 13 | 10 | 0.126 | 0.127 | 0.021 | 0.022 ± 0.006 | 1.94 | 1.72 | 1.02 | 1.02 |

- **The background does not move with the wait.** Zero wait and infinite wait agree within 0.022.
- **The thermal state keeps part of the background:**
  - at W = 0, about 0.5–0.7 of it (0.23–0.32 against 0.37–0.50);
  - at W = 10, about 0.1–0.2 (0.013–0.022 against 0.06–0.15).
- K(4.0) of the thermal states is 1.21–1.31 (W 0) and 1.01–1.02 (W 10), all background.

**β** (1/MHz; H in MHz as in the code), over the ten seeds:

| L | W = 0, thermal (i): median (range) | (ii) median over sectors | W = 10, (i): median (range) | (ii) |
|---|---|---|---|---|
| 9 | 0.028 (0.001–0.091) | 0.021 | 0.0027 (0.0008–0.0096) | 0.0026 |
| 10 | 0.015 (0.001–0.079) | 0.011 | 0.0021 (0.0002–0.0053) | 0.0019 |
| 11 | 0.0098 (0.001–0.104) | 0.0081 | 0.0025 (0.0005–0.0059) | 0.0023 |
| 12 | 0.013 (0.001–0.104) | 0.0093 | 0.0019 (0.0004–0.0065) | 0.0019 |
| 13 | 0.017 (0.001–0.121) | 0.013 | 0.0022 (0.0004–0.0060) | 0.0017 |

The cycle leaves the bath near infinite temperature: β ≈ 0.01–0.03 /MHz at W = 0 and 0.002 /MHz at W = 10. The
one-temperature β at W = 0 is 4–10× that at W = 10 (medians).

**Frobenius ratio ‖ρ_∞ − ρ_(ii)‖ / ‖ρ_∞ − 1/2ⁿ‖** over seeds:
- W = 0: median 0.82–0.95 (range 0.32–0.996).
- W = 10: median 0.985–0.989 (range 0.88–0.999).

So 82–99 % (by this norm) of what the cycle leaves behind, after dephasing, is not thermal. At W = 10 almost none
of it is.

## Figure

`autoresearch/figures/E095_thermal_reference.png`:
- Left: share of the narrow excess against L, infinite wait (filled) and thermal (ii) (open), with jackknife errors.
- Right: background B for zero wait (dotted), infinite wait (filled) and thermal (ii) (open).
- W = 0 is navy and W = 10 crimson.

## Comparison with E095p

**Prediction first opened at 18:55:51** (by `date`). That was after the table commit `acca808` (18:55:33) and its fix
`3eb25d2` (18:55:51). Read: `results.tsv` row E095p (dispatcher, commit `e94f845`).

The Theorist's line for E095 in `E096_theorist.md` was **not read**: that file also holds the E097 prediction,
which must stay closed until the E097 table is committed. That line is left for the dispatcher to compare.

| line | predicted | found (thermal (ii); (i) the same within 0.01) | verdict |
|---|---|---|---|
| (a) \|thermal share\| ≤ 0.15 at L = 11, 12, 13, both W | ≤ 0.15 | ≤ 0.011 everywhere (W 0: 0.006, −0.011, −0.009; W 10: −0.001, −0.002, −0.002) | holds |
| (b) W 0, L = 12 and 13: thermal background within 25 % of the infinite-wait background | within 25 % | L 12: 0.248 vs 0.431 (−42 %); L 13: 0.321 vs 0.490 (−34 %) | **fails** |
| (c) W 10 agreement worse than W 0 at L = 13 | worse | W 10: 0.022 vs 0.127 (−82 %); W 0: −34 % | holds |

The prediction is **wrong** on (b). The thermal state carries none of the narrow excess, as (a) said. But it also
carries only 0.57–0.66 of the broad background at W = 0, and 0.1–0.2 at W = 10. The broad asymmetry is not all
thermal: at W = 0 a third to two fifths of it is also memory beyond the conserved quantities, and at W = 10 most
of it. (c) holds in the sense that the thermal part of the background is smaller at W = 10 than at W = 0.

**Not foreseen:**
- The thermal narrow excess is not merely small but zero within errors (|share| ≤ 0.03 at every size, jackknife
  0.001–0.02).
- The background of the infinite-wait state equals that of the zero-wait state (within 0.022). The wait removes
  only the narrow excess and leaves the broad part.
