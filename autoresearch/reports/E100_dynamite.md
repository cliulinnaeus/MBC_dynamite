# E100 (dynamite): which P1 bonds does one cooling cycle mark at L = 17, and how does that change with ω_c?

Tier A, local only, using data on disk. This report was written before the Theorist's prediction (E099_theorist.md
section 5, results.tsv E099p) was opened.

- Script for the measurement: `scripts/ar_E100_measure_cij.py` (dynamite, Docker).
- Script for the analysis: `scripts/ar_E100_bonds.py`. Its numbers are in `E100_numbers.json`.
- Notebook: `notebooks/analysis/master_data_analysis/05_bond_exchange_after_cycle.ipynb`, with knobs at the top. It
  writes the figure `autoresearch/figures/E100_bond_exchange.png`.

## Data used

**States after cycle 1.** Each is 200 μs of cooling from |−X⟩ ⊗ Haar at L = 17.

| ω_c (MHz) | W | source | states used |
|---|---|---|---|
| 3.0 | 0, 5, 10 | `final_state/cool1_L17_W{W}_Oc2.121/r{309..318}_i{14..33}.psi` (dynamite measurement) | 10 seeds × 20 |
| 5.0 | 0, 5, 10 | `final_state/cool1_L17_W{W}_Oc3.536/r{309..318}_i{14..33}.psi` (dynamite measurement) | 10 seeds × 20 |
| 4.0 | 0 | `results/prod_L17_pairwise_t200_Omega2.828/r{309..318}_i{14..33}.h5`, t = 200 entry | 10 × 20 |
| 4.0 | 5, 10 | `results/cool1_pairwise_L17_W{5,10}_Oc2.828/r{309..318}_i{14..33}.h5`, t = 200 entry | 10 × 20 |

- **Source set.** These are the E075 cycle-1 sets: 500 states per (W, ω_c), seeds 309–318 × inits 14–63, at eight
  cooling frequencies plus the 4.0 MHz sets.
- **Measured at 3.0 and 5.0 MHz:** c_ij for all 120 bonds, inits 14–33 only (20 of the 50 per seed), at all three W.
- **4.0 MHz:** c_ij = pm_ij / J±_ij from the stored bond flip-flop energy, on the same 20 inits for comparability.
- **Cross-check of the convention.** On `final_state/cycle1_state_L17_W10_Omega2.828/r309_i14.psi`, dynamite's c_ij
  agrees with pm/J± from `cool1_pairwise_L17_W10_Oc2.828/r309_i14.h5` to 3e-10 for all 120 bonds. This also confirms
  that the couplings recomputed on the host (place_points_M_samples + MakeInteractionMatrices, as in E053b) are those
  of the runs.
- **No pruned bonds.** No bond has J± = 0 in the runs.

**Timing (local Docker, amd64 image emulated on an 8-core arm64 Mac).**
- One state with 120 bonds: 3.7 s for the bonds plus 2.3 s for the first load, alone.
- Production:
  - 8 containers in parallel: 3.2 s/state each; W = 0, 10 × 3.0, 5.0 = 800 states in 5.3 min wall time.
  - 4 containers: 1.2 s/state; W = 5 = 400 states in 2 min.
- In total 1,200 states in about 7.5 min wall time.
- All 500 states per set would have taken about 2.5× as long (about 19 min). That would not fit the 30 min limit with
  the analysis, hence 20 states per seed and all seeds kept.

**Definitions.**
- c_ij = ⟨(σ_x^i σ_x^j + σ_y^i σ_y^j)/2⟩.
- 2|J±_ij| in MHz. H holds (J±/2)(σxσx + σyσy), so 2|J±| is the exchange splitting of the pair.
- b_i = J_zz[0, i]/4.
- Per seed: the mean of c_ij over its 20 states.
- Pooled sums run over seeds of the per-seed sums. Ratios are ratios of pooled sums, with the jackknife over seeds
  deleting the seed from numerator and denominator.

## Noise floor

- Computed on the initial states: the t = 0 entries of the same 4.0 MHz files (the Haar states are the same for every
  ω_c).
- **Per bond and seed** (20 states):
  - rms of the seed-mean c_ij on the initial states: **5.5 × 10⁻⁴**;
  - median spread over states / √20: 6.2 × 10⁻⁴ on the initial states, 4.5–5.0 × 10⁻⁴ after the cycle.
- Per bond after the cycle, |c_ij| reaches 0.01–0.15 for the marked bonds, e.g. seed 315 bond (7, 10) at 5.0 MHz,
  W = 0: c = 0.151.
- **For the group sums** the floor is the same sum on the initial states (|c| is biased positive).
  - Floor of S, the weighted sum: 0.80 (< 2.5 MHz), 2 × 10⁻⁵ (2.5–3), 0.014 (3–5), 1.1 × 10⁻⁴ (> 5).
  - Floor of the unweighted sum of |c|: 0.52, 0.0034, 0.0069, 0.0087.
  - Every weighted S is 3.5 to 190 floors. The < 2.5 MHz group has the most bonds and is the closest: S is 3.5–5.7
    floors there.
  - The unweighted sum of |c| in the < 2.5 MHz group is **within two floors at W = 10** (1.6–1.7 floors), so no ratio
    is quoted for it. At W = 5 it is 2.6–3.2 floors.
- Noise does not cancel in |c| sums. Over the whole bath, the floor is 18–22 % of the total S at 4.0 MHz.

## (4) Bonds per group per seed (2|J±|)

| seed | 309 | 310 | 311 | 312 | 313 | 314 | 315 | 316 | 317 | 318 |
|---|---|---|---|---|---|---|---|---|---|---|
| < 2.5 MHz | 113 | 113 | 115 | 119 | 115 | 118 | 115 | 117 | 117 | 116 |
| 2.5–3 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 0 | 2 | 0 |
| 3–5 | 4 | 1 | 3 | 0 | 3 | 2 | 1 | 1 | 0 | 1 |
| > 5 | 2 | 5 | 2 | 1 | 2 | 0 | 2 | 2 | 1 | 3 |

- The 3–5 MHz group is empty for **312 and 317**.
- The 2.5–3 MHz group is empty for six seeds and holds 6 bonds in all, in 309, 310, 315 and 317.
- The strongest bond of each seed has 2|J±| = 4.9–36 MHz.

## (1)–(2) Group sums and the ratio 5.0/3.0

S = Σ (b_i − b_j)² |c_ij| (MHz²), pooled over 10 seeds. S_signed uses c_ij with its sign. A = Σ |c_ij|.

| W | group | S at init / 3.0 / 4.0 / 5.0 | **S(5.0)/S(3.0)** | per-seed median of S5/S3 (seeds up) | A(5.0)/A(3.0) | S_signed 5.0/3.0 |
|---|---|---|---|---|---|---|
| 0 | < 2.5 | 0.80 / 3.41 / 3.99 / 4.55 | **1.33 ± 0.12** | 1.18 (6/10) | 0.96 ± 0.15 | 0.8 ± 3.4 |
| 0 | 2.5–3 | 2e-5 / 9.3e-4 / 8.9e-4 / 7.9e-4 | **0.85 ± 0.16** | 1.00 (2/4) | 0.79 ± 0.23 | 0.5 ± 0.6 |
| 0 | 3–5 | 0.014 / 0.375 / 0.372 / 0.447 | **1.19 ± 0.31** | 1.31 (6/8) | 1.39 ± 0.17 | 0.4 ± 2.0 |
| 0 | > 5 | 1.1e-4 / 0.0066 / 0.0107 / 0.0202 | **3.1 ± 2.1** | 1.34 (7/9) | 1.84 ± 0.53 | unreadable |
| 5 | < 2.5 | 0.80 / 3.09 / 4.06 / 4.50 | **1.46 ± 0.23** | 1.30 (9/10) | 1.20 ± 0.09 | 0.8 ± 2.1 |
| 5 | 2.5–3 | 2e-5 / 4.8e-4 / 4.4e-4 / 4.7e-4 | **0.97 ± 0.29** | 0.73 (1/4) | 0.94 ± 0.42 | 0.7 ± 0.8 |
| 5 | 3–5 | 0.014 / 0.295 / 0.377 / 0.416 | **1.41 ± 0.47** | 1.28 (6/8) | 1.49 ± 0.15 | 1.0 ± 1.5 |
| 5 | > 5 | 1.1e-4 / 0.0061 / 0.0113 / 0.0146 | **2.39 ± 0.66** | 1.66 (7/9) | 1.80 ± 0.30 | 5.9 ± 4.5 |
| 10 | < 2.5 | 0.80 / 2.77 / 3.33 / 3.74 | **1.35 ± 0.02** | 1.25 (6/10) | A within 2 floors | 2.2 ± 4.4 |
| 10 | 2.5–3 | 2e-5 / 4.5e-4 / 1.9e-4 / 1.4e-4 | **0.31 ± 0.23** | 0.57 (1/4) | 0.29 ± 0.25 | 0.1 ± 2.1 |
| 10 | 3–5 | 0.014 / 0.268 / 0.310 / 0.337 | **1.26 ± 0.17** | 1.42 (6/8) | 1.38 ± 0.45 | 1.21 ± 0.19 |
| 10 | > 5 | 1.1e-4 / 0.0029 / 0.0025 / 0.0081 | **2.82 ± 0.89** | 1.88 (8/9) | 2.36 ± 0.69 | 3.09 ± 0.52 |

- **The pooled sums are dominated by two seeds.** 313 and 316 each have a P1 next to the NV, so (b_i − b_j)² reaches
  44–76 MHz² on its bonds. Their share of S(3.0) is:
  - 74–85 % in the < 2.5 MHz group;
  - 48–73 % in the 3–5 MHz group;
  - 17–45 % in the > 5 MHz group.
  - The per-seed medians are given next to the pooled ratios for this reason.
- **The signed sums cancel** in every group except 3–5 and > 5 at W = 10. J± changes sign from bond to bond, and so
  does c.
- **The 2.5–3 MHz group** has 6 bonds in 4 seeds. Its ratios rest on those few bonds.

## (3) At 4.0 MHz: where S sits

| W | share of S from bonds > 5 MHz (pooled; per seed) | share from the strongest bond of each seed (max 2\|J±\|) | share from the single largest contributor of each seed (pooled; median) |
|---|---|---|---|
| 0 | 0.0025 ± 0.0017; 0.00–0.05, except seed 315: 0.42 | 0.0007 ± 0.0005 | 0.34 ± 0.09; median 0.25 |
| 5 | 0.0025 ± 0.0028 | 0.0004 ± 0.0004 | 0.32 ± 0.12; median 0.26 |
| 10 | 0.0007 ± 0.0007; 0.00–0.01, except seed 315: 0.35 | 0.0001 ± 0.0001 | 0.37 ± 0.12; median 0.23 |

- Bonds above 5 MHz carry almost nothing, and the strongest bond of each seed carries nothing (≤ 0.07 %).
- The weight (b_i − b_j)² of a close pair is small, because both spins sit at nearly the same distance from the NV.
- The exception is seed 315: bond (7, 10) at 2|J±| = 5.07 MHz has weight 0.084 MHz² but c = 0.151 at 5.0 MHz (W = 0).
  It carries 35–42 % of that seed's S at 4.0 MHz.
- A single bond carries a quarter (median) to a third (pooled) of the S of its seed. The top five bonds carry 32–80 %.

**What the largest contributors are, at 4.0 MHz.**
- Most of them are bonds below 1.1 MHz with a large weight, for example 313 (7, 12) and 316 (10, 15), with (b_i − b_j)²
  = 44–76 MHz².
- Three of them are in the 3–5 MHz group or just above it: 311 (1, 15) at 3.82 MHz, 314 (7, 9) at 3.96, 315 (7, 10) at
  5.07.
- How c changes with ω_c on those three, at W = 0 (ω_c = 3.0 → 4.0 → 5.0):

| bond | 2\|J±\| (MHz) | c at 3.0 | 4.0 | 5.0 |
|---|---|---|---|---|
| 311 (1, 15) | 3.82 | 0.028 | 0.038 | 0.045 |
| 314 (7, 9) | 3.96 | −0.054 | −0.070 | −0.080 |
| 315 (7, 10) | 5.07 | 0.014 | 0.049 | 0.151 |

- Bonds 311 and 314 already carry 60–70 % of their 5.0 MHz value at 3.0 MHz, where 2|J±| > ω_c. The same holds at
  W = 10: 0.025 → 0.051 and −0.011 → −0.017.

## Answers

- **Ratio 5.0/3.0 by group.**
  - Weighted S rises with ω_c in every group except 2.5–3 MHz: about 1.2–1.5 below 2.5 MHz and at 3–5 MHz, about
    2.4–3.1 above 5 MHz.
  - The 3–5 MHz group rises by 1.19 ± 0.31 (W = 0), 1.41 ± 0.47 (W = 5) and 1.26 ± 0.17 (W = 10). That is no more
    than the bulk group (1.33–1.46).
  - The 2.5–3 MHz group falls: 0.85 ± 0.16, 0.97 ± 0.29, 0.31 ± 0.23, from 6 bonds.
- **No switch-on at 2|J±| = ω_c.** Bonds with 2|J±| above ω_c are marked at 3.0 MHz at 60–70 % of their 5.0 MHz level.
- **Fractions at 4.0 MHz.**
  - Bonds above 5 MHz: 0.07–0.25 % of S pooled, mostly from seed 315's 5.07 MHz bond. That bond is 35–42 % of its own
    seed.
  - The strongest bond of each seed: ≤ 0.07 %.
  - The single largest contributor of each seed: 23–37 %.

## What does not fit

- Bonds with exchange splitting above the cooling frequency are not unburnable: at ω_c = 3.0 MHz, bonds at 3.8–4.0 MHz
  hold 60–70 % of the c_ij they hold at 5.0 MHz.
- The weighted sum S is carried mostly by low-splitting bonds (< 1.1 MHz) next to the NV, where (b_i − b_j)² is large.
  It is not carried by pairs just below ω_c.
- In the pooled sums, two seeds with a P1 next to the NV (313, 316) carry most of S.
- Not resolved: the unweighted Σ|c| in the < 2.5 MHz group at W = 10 is within two noise floors. With 20 states per
  seed the per-bond floor (5.5 × 10⁻⁴) is comparable to |c| for most of the 113–119 weak bonds.

## Against the Theorist's prediction (E099p, `E099_theorist.md` section 5)

- The table was committed as e667a7e at 2026-12-24 19:35:27.
- `E099_theorist.md` and results.tsv row E099p were first opened at 19:39:01.
- One check was added afterwards, for the prediction's own refutation clause: whether the same bonds carry S at 3.0
  and at 5.0 MHz. It is `overlap_3_5` in `ar_E100_bonds.py` / `E100_numbers.json`.

| E099p line | prediction | found | verdict |
|---|---|---|---|
| 3 < 2\|J±\| < 5 MHz | weighted Σ(b_i − b_j)²\|c_ij\| at least 2× larger at 5.0 than at 3.0, most clearly at W = 0 | S(5.0)/S(3.0) = 1.19 ± 0.31 (W0), 1.41 ± 0.47 (W5), 1.26 ± 0.17 (W10). Per-seed medians 1.28–1.42; no seed group reaches 2 in the median. 2 is excluded at 2.6σ (W0) and 4.4σ (W10). W0 is the least clear, not the most | **refuted** |
| same group, "cannot be burned at 3.0" | bonds above ω_c are not burned | at 3.0 MHz the 3.8–4.0 MHz bonds (311 (1, 15), 314 (7, 9)) hold 60–70 % of their 5.0 MHz c_ij | **refuted** |
| 2\|J±\| < 2.5 MHz | change < 30 % between 3.0 and 5.0 | S5/S3 = 1.33 ± 0.12 (W0), 1.46 ± 0.23 (W5), 1.35 ± 0.02 (W10). Per-seed medians 1.18–1.30; unweighted Σ\|c\| 0.96 ± 0.15 and 1.20 ± 0.09 | **borderline**: inside within 1σ at W0 and W5; outside at W10 (2.5σ above 1.30) |
| at 4.0: 2\|J±\| > 5 MHz | < 1/4 of Σ(b_i − b_j)²\|c_ij\| | 0.25 %, 0.25 %, 0.07 % pooled; one seed (315) reaches 0.35–0.42 | **held**, by a factor of 100. The cause is the small weight (b_i − b_j)² of close pairs, not a small c |
| refutation clause (a) | "the same bonds carry the change at 3.0 and at 5.0" refutes | the same bond has the largest S at both ω_c in 8/10 (W0), 9/10 (W5), 7/10 (W10) seeds. The top five overlap in 2–5 bonds (median 4). The rank correlation of the bonds' S between 3.0 and 5.0 is 0.85–0.92 (median per seed) | **met: by its own clause, the mechanism is refuted** |
| refutation clause (b) | the strongest bond of each seed carries most of S at 4.0 | ≤ 0.07 % | not met |

**Notes.**
- **What the data show instead.** Cooling at any of the three frequencies marks mostly the same bonds: low-splitting
  bonds (< 1.1 MHz) with a spin next to the NV, plus a few 3.8–5.1 MHz bonds. A higher ω_c raises their |c_ij| by
  20–50 % rather than switching new bonds on.
- **The one bond that behaves like the mechanism.** Seed 315 (7, 10) at 5.07 MHz: c = 0.014 → 0.049 → 0.151 as ω_c goes
  3 → 4 → 5 MHz at W = 0, i.e. ×11 as ω_c approaches its splitting. Its weight is small, so it does not move the
  group sums. It is the only bond resonant within 0.1 MHz of a cooling frequency.
- **Limit of this test.** Per bond and seed, the noise floor of c (5.5 × 10⁻⁴ at 20 states) hides any change in most
  of the 113–119 weak bonds. The verdicts above rest on the weighted sums and the few strong bonds, which are 20–190
  floors.
- **The statistic is not the one the probe reads.** The test measures exchange correlations c_ij on the cycle-1 state
  at t = 200 μs, not the level the probe keeps after the wait. The Theorist's claim is that the kept level sits in
  these exchange states, so it stands or falls with c_ij only as far as that link holds.
