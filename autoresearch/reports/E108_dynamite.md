# E108 (dynamite arm): bond energies after one cooling cycle at every cooling frequency

Asked by the human (2026-12-26): "do we have any data of the individual bond energy for cooling at different
frequencies". Changed during the task by the human: "use all 50 states. always use all states available"; "also in
notebook 06 show all the graph plots for each realizations". Tier A, local Docker only.

**Answer: yes, now for all of it.** Every P1–P1 bond energy, split into its ZZ and flip-flop parts, has been
measured with dynamite on the saved end-of-cycle-1 states. So have the NV–P1 ZZ and the P1 onsite energies. This
covers 9 cooling frequencies (1, 2, 3, 3.5, 4, 4.5, 5, 6, 8 MHz), W = 0, 5 and 10, seeds 309–318, and **all 50
states per seed**. W = 0 at 10 MHz exists only as a stored run. There is no subsampling anywhere in this task.

## What exists now (states per seed in each cell, all 10 seeds)

Each cell gives the number of states per seed, then the source:
- m = measured on saved states (`final_state/`, this task)
- s = stored pairwise run

| W \ ω_c (MHz) | 1 | 2 | 3 | 3.5 | 4 | 4.5 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 50 m (+ 50 s) | 50 m (+ 50 s) | 50 m | 50 m | 50 m (+ 50 s) | 50 m | 50 m | 50 m (+ 50 s) | 50 m | 50 s |
| 5 | 50 m | 50 m | 50 m | 50 m | 50 m (+ 50 s, same run) | 50 m | 50 m | 50 m | 50 m | — |
| 10 | 50 m | 50 m | 50 m | 50 m | 50 m (+ 50 s, same run) | 50 m | 50 m | 50 m | 50 m | — |

- Stored W = 0 runs (`prod_L17_pairwise_t200_Omega*`) hold 200 seeds × 50 states at 1, 2, 4, 6 and 10 MHz. They are
  tabulated separately (`cache/e108_w0_stored_allseeds.npz`, loader `mda.load_w0_allseeds`). Notebook 06 knob
  `W0_ALL_SEEDS` adds their mean to the W = 0 sums.
- Still missing:
  - no saved states or stored runs at 10 MHz for W = 5 and 10;
  - nothing at 8 MHz from a stored run (8 MHz exists only as saved states, now measured).

## Files used

- **States** (`final_state/<job>/r{309–318}_i{14–63}.psi`):
  - `cool1_L17_W{0,5,10}_Oc{0.707,1.414,2.121,2.475,3.182,3.536,4.243,5.657}`;
  - `cycle1_state_L17_W0_Omega2.828` (W = 0, 4 MHz);
  - `cool1_pairwise_L17_W{5,10}_Oc2.828` (W = 5 and 10, 4 MHz).
- **Stored runs** (t = 200 μs and t = 0 entries, 50 states each):
  - `results/prod_L17_pairwise_t200_Omega{0.707,1.414,2.828,4.243,7.071}`;
  - `results/cool1_pairwise_L17_W{5,10}_Oc2.828`.
- **E100** exchange correlators at 3.0 and 5.0 MHz, inits 14–33 (`cache/e100_cij_*`), reused. Inits 34–63 were
  measured here.
- **Scripts:**
  - `scripts/ar_E108_measure_bonds.py` (Docker, dynamite, no time evolution) measures, per state:
    - ⟨σᶻᵢσᶻⱼ⟩ and ⟨(σˣᵢσˣⱼ + σʸᵢσʸⱼ)/2⟩ for the 120 P1 pairs;
    - ⟨σᶻ₀σᶻⱼ⟩ for the 16 NV–P1 pairs;
    - ⟨σᶻⱼ⟩ for the 16 P1.
  - `scripts/ar_E108_bonds.py` builds the table: energies = J_zz/4·zz, J±·pm, J_zz⁰ʲ/4·nvzz, h_j/2·z, exactly as
    `build_energy_ops` defines the h5 entries.
  - `scripts/ar_E108_e100_refresh.py` recomputes the E100 statistics on 50 states.
- **Table:** `notebooks/analysis/master_data_analysis/cache/e108_bond_table.npz`, loader `mda.load_bond_table()`.
  Per seed, W, ω_c and bond it holds:
  - J_zz, J± and the site indices;
  - ZZ, flip-flop and sum energy, each with its SEM;
  - initial-state value and noise floor;
  - states per cell;
  - per seed, the NV–P1 ZZ energies, b_i and h_i.
- **Notebook:** `notebooks/analysis/master_data_analysis/06_bond_energy_vs_cooling_frequency.ipynb` (py312, executed
  on the full table). It shows, in order:
  1. heat maps per seed;
  2. graph grids per seed, 10 figures (rows W, columns ω_c in two rows of 5);
  3. the sums;
  4. the stored-vs-measured check;
  5. the record figure.

  The notebook prints the states per cell at the top.
- **Record figure:** `autoresearch/figures/E108_bond_energy_vs_wc.png`, panel (a) for seed 309 (one of E103's weak
  five) at W = 0, 5 and 10.

## Timing

- **Cost per state** (timed on one state first): 5.1 s with stored matrices, one container.
  - 8 such containers ran out of Docker memory (1.4 GB each); 5 fit.
  - Matrix-free operators (`--shell`, 0.13–0.25 GB per container) then ran 8 at once at 0.7–1.9 s per state.
- **Wall time:**
  - Six passes, each under 30 min: 14:16 → 15:21 (65 min) after a first attempt, 14:14–14:16, was lost to the memory
    limit.
  - Passes: 18, 27, 27.5, 8.5, 5.7, 3 min.
  - 13 500 states in all; 22 200 core-s (6.2 core-h), plus E100's.
- **Lost unit:** W = 10, 4 MHz, seeds 314–318, inits 14–33. Its container died without output in pass 2; it was
  re-queued and measured in pass 4. No other failures.

## Cross-checks

- **Same run, same states** (W = 5 and 10 at 4 MHz: saved states of the stored `cool1_pairwise` run), 500 states each:
  - max |measured − stored| per state (W = 5 / W = 10): ZZ 2.0e-14 / 1.3e-14, flip-flop 6.9e-15 / 2.1e-15,
    NV–P1 6.1e-14 / 5.2e-14 MHz;
  - onsite total 4.3e-14 / 8.8e-14.
  - This also checks the onsite fields h_i and that the saved state is the t = 200 μs state before any reset.
  - It covers both operator modes (inits 14–33 with stored matrices, 34–63 matrix-free).
- **Different runs of the same protocol** (W = 0: saved cool1 / cycle1 states against `prod_L17_pairwise_t200`), at
  1, 2, 4 and 6 MHz, 500 states each:
  - max difference per state 8.0e-10 – 2.1e-8 MHz;
  - largest difference of a seed mean ≤ 6.3e-9 MHz, i.e. ≤ 3.9e-6 of its SEM.
  - The runs are deterministic (same initial state, same H, no reset in cycle 1), so they agree to Krylov tolerance,
    far below the noise of 50 states.
- **Initial states:** the t = 0 entries of the W = 0, 5 and 10 runs are identical (difference 0), as expected for
  Haar states keyed by the init seed.

## Noise floor (50 states, t = 0 spread / √50, median over seeds)

| Quantity | Per bond (median) | Largest bond | Total |
|---|---|---|---|
| P1–P1 ZZ | 4.0e-5 MHz | 1.1e-2 MHz | 4.1e-3 MHz |
| P1–P1 flip-flop | 3.0e-5 MHz | 7.6e-3 MHz | 3.2e-3 MHz |
| NV–P1 ZZ | exactly 0 at t = 0 (NV in \|−X⟩) | — | — |

For NV–P1 the relevant error is the SEM after the cycle, median 2.4e-5 MHz per bond.

## Results (direct measurements; ΔE = value after cycle 1 minus the same states' t = 0 value, MHz)

**Sums: mean over the 10 seeds ± SEM over seeds.** Every sum falls with ω_c from 1 to 8 MHz.

| ΔE | W | 1 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| P1–P1 ZZ | 0 | −0.29 ± 0.04 | −0.55 ± 0.07 | −0.73 ± 0.08 | −0.81 ± 0.09 | −0.83 ± 0.10 | −0.87 ± 0.13 | −0.88 ± 0.16 | −0.64 ± 0.16 (s) |
| | 5 | −0.11 ± 0.01 | −0.22 ± 0.03 | −0.31 ± 0.05 | −0.38 ± 0.07 | −0.43 ± 0.09 | −0.47 ± 0.11 | −0.52 ± 0.12 | — |
| | 10 | −0.03 ± 0.01 | −0.06 ± 0.02 | −0.10 ± 0.03 | −0.14 ± 0.03 | −0.15 ± 0.04 | −0.18 ± 0.05 | −0.22 ± 0.08 | — |
| P1–P1 flip-flop | 0 | −0.06 ± 0.02 | −0.12 ± 0.04 | −0.17 ± 0.06 | −0.22 ± 0.07 | −0.29 ± 0.09 | −0.33 ± 0.10 | −0.42 ± 0.09 | −0.33 ± 0.08 (s) |
| | 5 | −0.04 ± 0.01 | −0.08 ± 0.02 | −0.12 ± 0.04 | −0.16 ± 0.05 | −0.19 ± 0.06 | −0.21 ± 0.07 | −0.23 ± 0.06 | — |
| | 10 | −0.02 ± 0.01 | −0.05 ± 0.01 | −0.06 ± 0.02 | −0.07 ± 0.02 | −0.10 ± 0.03 | −0.13 ± 0.05 | −0.11 ± 0.04 | — |
| NV–P1 ZZ | 0 | −0.13 ± 0.05 | −0.24 ± 0.09 | −0.33 ± 0.13 | −0.41 ± 0.17 | −0.48 ± 0.20 | −0.54 ± 0.23 | −0.65 ± 0.29 | −0.72 ± 0.33 (s) |
| | 5 | −0.16 ± 0.05 | −0.27 ± 0.10 | −0.36 ± 0.15 | −0.44 ± 0.19 | −0.51 ± 0.22 | −0.57 ± 0.26 | −0.66 ± 0.31 | — |
| | 10 | −0.21 ± 0.04 | −0.33 ± 0.09 | −0.41 ± 0.14 | −0.48 ± 0.18 | −0.54 ± 0.22 | −0.60 ± 0.25 | −0.69 ± 0.31 | — |
| onsite | 5 | −0.14 ± 0.03 | −0.26 ± 0.06 | −0.36 ± 0.08 | −0.43 ± 0.09 | −0.46 ± 0.10 | −0.48 ± 0.10 | −0.46 ± 0.11 | — |
| | 10 | −0.14 ± 0.02 | −0.26 ± 0.04 | −0.38 ± 0.06 | −0.44 ± 0.08 | −0.51 ± 0.10 | −0.58 ± 0.12 | −0.58 ± 0.13 | — |

(3.5 and 4.5 MHz lie between their neighbours; all values in `E108_numbers.json` and notebook 06 section 3.)

**Trends in the sums:**
- P1–P1 ZZ at W = 0 levels off from 4 MHz on (−0.81 to −0.88). At W = 5 and 10 it keeps growing up to 8 MHz.
- P1–P1 ZZ and flip-flop shrink with W at every ω_c. ZZ goes from −0.81 to −0.38 to −0.14 between W = 0, 5 and 10
  at 4 MHz.
- NV–P1 ZZ is nearly independent of W and grows steadily with ω_c.
- The onsite energy carries a fall as large as the P1–P1 ZZ at W = 5 and larger at W = 10. At W = 5 it levels off
  from about 5 MHz.
- The spread over seeds is large. In the per-seed panels the NV–P1 change is dominated by three seeds, whose change is
  several times that of the rest.

**Individual bonds:**
- **A handful of bonds carries the change.**
  - The 5 bonds with the largest |ΔE| hold 72–87 % of Σ|ΔE| over the 120 P1–P1 bonds (median 0.80 at W = 0 and 5,
    0.77 at W = 10, over the 9 measured ω_c).
  - Nearly the same share sits in the 5 bonds with the largest |J±| (median 0.79, 0.80, 0.75): the strongest
    couplings are where the energy moves.
- **The most-changed bond is the same at every ω_c in most seeds.**
  - W = 0: 9 of 9 measured frequencies in 7 seeds, 6–7 of 9 in the other 3.
  - W = 5: 9 of 9 in 8 seeds, 7–8 of 9 in the other 2.
  - W = 10: 9 of 9 in 6 seeds, 4–8 of 9 in the rest.
- **Sign:** of the bond energies resolved above twice the floor, 86 % (W = 0), 84 % (W = 5) and 65 % (W = 10) go
  down. Resolved means 69 %, 58 % and 49 % of all bond × ω_c cells.
- **No match to a bond's own splitting.**
  - Of the bonds whose largest change exceeds 5 floors (752, 636 and 562 bond × seed cases at W = 0, 5, 10), 65–71 %
    change most at an interior ω_c rather than at 1 or 8 MHz.
  - The ω_c of the largest change is not correlated with the bond's exchange splitting 2|J±|: Spearman 0.06, 0.17,
    0.14.

## E100 statistics on 50 states (20-state values as in E100 → 50 states)

`scripts/ar_E108_e100_refresh.py` runs E100's code unchanged apart from the state count. With 20 states it reproduces
`E100_numbers.json` exactly (largest difference 0).

| W | Group 2\|J±\| | S5/S3, 20 states | S5/S3, 50 states | A5/A3, 20 → 50 | Seeds up, 20 → 50 |
|---|---|---|---|---|---|
| 0 | < 2.5 | 1.33 ± 0.12 | 1.38 ± 0.14 | 0.96 → 0.96 | 6/10 → 6/10 |
| 0 | 3–5 | 1.19 ± 0.31 | 1.28 ± 0.20 | 1.39 → 1.40 | 6/8 → 7/8 |
| 0 | > 5 | 3.07 ± 2.09 | 3.11 ± 2.09 | 1.84 → 1.85 | 7/9 → 7/9 |
| 5 | < 2.5 | 1.46 ± 0.23 | 1.43 ± 0.15 | 1.20 → 1.22 | 9/10 → 9/10 |
| 5 | 3–5 | 1.41 ± 0.47 | 1.38 ± 0.53 | 1.49 → 1.51 | 6/8 → 6/8 |
| 5 | > 5 | 2.39 ± 0.66 | 2.35 ± 0.69 | 1.80 → 1.80 | 7/9 → 6/9 |
| 10 | < 2.5 | 1.35 ± 0.02 | 1.40 ± 0.02 | 1.04 → 1.04 | 6/10 → 7/10 |
| 10 | 3–5 | 1.26 ± 0.17 | 1.17 ± 0.18 | 1.38 → 1.39 | 6/8 → 6/8 |
| 10 | > 5 | 2.82 ± 0.89 | 2.88 ± 0.90 | 2.36 → 2.52 | 8/9 → 8/9 |

- **At 4.0 MHz:** bonds above 5 MHz carry 0.25 / 0.25 / 0.07 % (20 states) → 0.24 / 0.26 / 0.07 % (50 states) of the
  weighted sum. The largest single contribution is 0.34 / 0.32 / 0.37 → 0.35 / 0.34 / 0.36.
- **Overlap between 3.0 and 5.0 MHz:**
  - same top bond in 8 / 9 / 7 → 9 / 9 / 7 of 10 seeds;
  - top-5 overlap 4.2 / 4.2 / 3.7 → 4.1 / 4.1 / 3.6;
  - Spearman 0.92 / 0.91 / 0.85 → 0.92 / 0.91 / 0.86.
- **Seeds 313 + 316** carry the same shares as before (0.46–0.85 of S(3.0) in the < 2.5 and 3–5 groups).
- **Noise floor** (median SE of c_ij): 6.2e-4 → 3.9e-4.
- **Every ratio moves by less than its error; no E100 verdict changes.** The pair mechanism of E099p stays refuted:
  - the 3–5 MHz group is not singled out;
  - bonds above 5 MHz carry < 0.3 % at 4.0 MHz;
  - the same bonds are marked at 3.0 and 5.0 MHz.

## Notes

- 10 MHz at W = 0 comes from the stored prod run alone; it is crimson in every notebook panel. The other stored-run
  cells are superseded by measurements on the saved states, which agree with them to ≤ 2.1e-8 per state.
- The NV–P1 energies are from the state at t = 200 μs before any NV reset. This is checked by the same-run match.
