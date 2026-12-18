# E037 — is the burned slice population or coherence of the bath? (exact, L = 7 to 14)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `4e2c58a`
(`tools/autoresearch_E037.py`: the runner, the definitions and the decision lines, all frozen before the run
and unchanged since). After-the-fact diagnostic: `tools/autoresearch_E037_after.py` (not part of the rule).
Data: `MBC_density_matrix/data/hole_split/E037.pkl`, `E037_wait.pkl` (local). Printed output:
`E037_density_matrix_output.txt`, `E037_density_matrix_after_output.txt`.

**Run time: 36 min for the split plus 17 min for the wait run, 53 min in all. That is over the 30 min budget.**
I timed one L = 14 job alone at 108 s. Run four at a time, each took about 370 s (cpu seconds by size: L = 14
7343 s, L = 13 995 s, the rest under 200 s). I should have timed four parallel jobs, not one.

## Setup (as fixed in the runner)

- One cooling cycle, exact, sector by sector in the P1 S_z: ρ(0) = |−X⟩⟨−X| ⊗ 1/2ⁿ, full H at
  ω_c = √2Ω = 4 MHz for T, trace out the NV → ρ_B. Seeds 309–318, W = 0 and 10, L = 7 to 14 (n = 6 to 13 P1),
  T = 20, 50, 200 µs: 480 points. Realizations for the new (seed, n, W) were exported with
  `tools/export_realization.py` (89 files, none rejected).
- H_B = P1 only. Population part ρ̄ = ρ_B restricted to blocks of degenerate H_B eigenvalues
  (|ΔE| < 1e-8 MHz). There are no such degeneracies at any point, so ρ̄ is the diagonal in the H_B eigenbasis,
  and it is the exact infinite-time average of ρ_B under protocol A. Coherence part = ρ_B − ρ̄.
- Statistic of E036 (b): S = 2 Re ∫₀^200µs cos²(πτ/400) ⟨B(τ)B(0)⟩ e^{iωτ} dτ, as in D1. Band sums are exact
  integrals over c ± 0.10 MHz. S₀ is the same functional of 1/2ⁿ. R = band S₁ / band S₀,
  A(c) = [R(+c) − R(−c)]/c, X = A(4) − [A(3) + A(5)]/2. X is linear in ρ, so X(0) = X_pop + X_coh and
  F_∞ = X_pop / X(0).
- N = (2π/T) · d_max / (4σ_E), from our own spectrum (largest P1 S_z sector), as E036's table counts it.
  Usable point: X(0) > 0.
- Wait run, size and T chosen by the frozen rule: L = 13, T = 50 µs (median N at W = 0: 4.18). Protocols A (NV
  decoupled), B (drive off), C (drive on), starting from |−X⟩⟨−X| ⊗ ρ_B. t_w = 0, 20, 60, 200, 600, 2000 µs,
  and protocol A also at every 10 µs from 1000 to 2000 µs.

## Checks (all pass)

| check | worst |
|---|---|
| ρ_B, sector code against dense expm (E017 builder), L = 7, seeds 309 and 310, both W, T = 50 | 4.4e-15 |
| tr ρ_B = 1 | 1.0e-15 |
| X_pop + X_coh = X(0) | 7.4e-13 |
| t_w = 0 gives X(0), all three protocols | 6.4e-16 |
| bath energy constant under protocol A | 1.0e-15 MHz |
| band sums against a D1-style grid sum (one sector, random ρ; before the run) | agree to grid error |

## Results

Usable points: 354 of 480. Unusable means X(0) ≤ 0; these points are mostly at small X(0).

**F_∞ by levels per window** (median over usable points; number of points in brackets):

| W | N < 1 | 1 – 2 | 2 – 8 | > 8 |
|---|---|---|---|---|
| 0 | 0.064 (86) | 0.128 (29) | 0.259 (40) | 0.528 (19) |
| 10 | 0.162 (125) | 0.459 (20) | 0.430 (29) | 0.332 (6) |

**Decision lines, over usable points with N ≥ 2:**

| line | number | rule | result |
|---|---|---|---|
| "follows 2/N" (W = 0) | median F_∞/(2/N) = 0.905, 59 points | in [0.5, 2] | met |
| "population" (W = 0) | median F_∞ = 0.367 | > 0.7 | not met |
| "W = 10 near 1" | median F_∞ = 0.370, 35 points | > 0.7 | not met |

**Per (W, L, T)** (median N, median F_∞, pooled ΣX_pop/ΣX(0), median X(0)): see the printed output. In short,
at W = 0 the median F_∞ is between −0.13 and 0.06 at L = 7–9. It rises to 0.13–0.25 at L = 10, 0.13–0.63 at
L = 11–13 and 0.27–0.60 at L = 14. The pooled values are −0.03 to 0.10 at L = 7–9, then 0.19–0.30, 0.20–0.57 and
0.27–0.74. At W = 10 the median is 0.02–0.35 at L = 7–10 and 0.15–0.66 at L = 11–14. **F_∞ grows with size and with N at both
W.** It does not fall like 2/N.

**Which coherences carry X_coh** (after the fact; seeds 309–318, L = 7, 10, 12, T = 20 and 200, median fraction of
X(0); the parts add up to 8e-13):

| W | L | T | population | coherences with gap < 2π/T | 1–10 windows | > 10 windows |
|---|---|---|---|---|---|---|
| 0 | 7 | 20 / 200 | 0.02 / 0.02 | 0.00 / 0.00 | 0.21 / −0.01 | 0.78 / 1.00 |
| 0 | 10 | 20 / 200 | 0.25 / 0.13 | 0.02 / −0.01 | 0.09 / 0.03 | 0.57 / 0.86 |
| 0 | 12 | 20 / 200 | 0.39 / 0.38 | 0.08 / 0.02 | −0.09 / 0.05 | 0.55 / 0.60 |
| 10 | 7 | 20 / 200 | 0.22 / 0.25 | 0.00 / 0.00 | 0.02 / 0.00 | 0.88 / 0.75 |
| 10 | 10 | 20 / 200 | 0.12 / 0.35 | 0.01 / 0.00 | −0.02 / 0.00 | 0.88 / 0.65 |
| 10 | 12 | 20 / 200 | 0.48 / 0.30 | 0.02 / 0.01 | −0.10 / 0.00 | 0.55 / 0.65 |

The coherence part is carried almost entirely by coherences between H_B levels **more than ten burn windows
apart**. Coherences inside the window (the only ones second-order perturbation theory allows, E036 (a)) carry at
most 8 % in the median.

**Wait run, L = 13, T = 50 µs** (X(t_w)/X(0), per seed in the printed output; figure below):

- Protocol A drops to F_∞ by the first waiting time, 20 µs, and stays there. The late mean (1000–2000 µs) is
  within 0.1 of F_∞ in 8 of 10 seeds at each W. The misses are 314 and 318 at W = 0 and 311 and 313 at W = 10,
  all with |X(0)| ≤ 0.04: the ratio is noise there.
- Protocol B (drive off) follows A within about 0.1–0.2 in most seeds.
- Protocol C (drive on, no reset) keeps cooling. In the seeds with a clear X(0) (309, 310, 312, 315, 317 at both W),
  X stays at 0.7 × X(0) or above and in most of them rises to 1.3–2.2 × X(0). The exceptions are 312 at
  W = 10 (0.7–1.04) and 315 at W = 0 (it falls back to 0.91 by 2000 µs).

## Figures

- `autoresearch/figures/E037_Finf_vs_levels.png`: F_∞ against N, both W, colour by L, marker by T, the 2/N line.
  25 points fall outside −0.5…2 and are drawn clipped at the edge; all of them have small X(0).
- `autoresearch/figures/E037_wait_protocols.png`: X(t_w)/X(0), protocols A, B, C, one panel per seed and W,
  F_∞ dashed; the thin line is A on the late grid.

## Comparison with E036 (Theorist)

Written after the table was committed (`38599be`; ranges corrected in `e65484e`, no count or decision line
changed). Prediction: `E036_theorist.md`, "What the exact density matrix can answer first", points 1 to 3, and
section (a). Decision lines as fixed in the runner (`4e2c58a`).

| E036 statement | found | verdict |
|---|---|---|
| Point 1: the split is computable exactly | yes, X_pop + X_coh = X(0) to 7e-13, no degeneracies | holds |
| (a) and point 3: below about one level per window the hole is population ("cannot refill whatever the physics") | median F_∞ 0.06 (W = 0) and 0.16 (W = 10) at N < 1 | **fails** |
| (a): coherences link only levels closer than the window | in-window coherences carry ≤ 8 % of X(0) in the median; coherences across more than 10 windows carry 55–100 % | the in-window part holds, but most of the coherence part is not of that kind |
| Point 2: thermalizing bath F_∞ ≈ 2/N at W = 0 | the median ratio F_∞/(2/N) is 0.905 over N ≥ 2, so the line is **met in number**, but F_∞ grows with N (0.06, 0.13, 0.26, 0.53 across the bins), opposite to 2/N | met as fixed; the shape is not 2/N |
| Point 2: W = 10 stays near 1 at the same N | median 0.37 at N ≥ 2 (0.46, 0.43, 0.33 by bin), close to W = 0 | **not met** |
| Point 2: "population at any affordable size" if F_∞ ≈ 1 at W = 0 near N ≈ 8 | 0.53 at N > 8 (19 points, L = 13–14); median 0.37 at N ≥ 2 | **not met** |
| Point 3 and reading 2: F(20 µs) = 1 (nothing moves below T/2π) | at T = 50 µs (T/2π = 8 µs) protocol A has already dropped to F_∞ at t_w = 20 µs; times below 8 µs were not sampled | not tested below T/2π; the whole drop happens before 20 µs |
| Protocol A ends on F_∞ | late mean within 0.1 of F_∞ in 8/10 seeds at each W; the misses have |X(0)| ≤ 0.04 | holds (a check of (1)) |
| Protocol C: the NV keeps exchanging | X rises above X(0) in most clear seeds | as E036 says |

**What this means for the L = 17 lifetime run (my reading; the decision is the human's):**

- None of E036's two outcomes is met. F_∞ is neither ≈ 2/N with W = 10 near 1, nor ≈ 1 at W = 0. At L = 12–14,
  about half of X(0) is population. The rest sits in coherences between H_B levels far apart, which dephase under
  protocol A within the first 20 µs. Near L = 17 the trend points to a larger population share (0.5–0.7 by
  extrapolation, not computed).
- At these sizes the split does not tell W = 0 from W = 10. So it gives no sign that the population part is
  what localization protects.
- Practical consequence: an L = 17 run with protocol A should show a fast drop to a plateau before its first
  waiting point (20 µs), at both W. E036's reading-1 test ("wrong if F < 0.8 at any t_w ≥ 200 µs") would then
  fire from this dephasing, not from refill. If the run is made, I would normalise to X(20 µs) rather than to
  X(0), and test refill only as a change after 20 µs.

**Not explained:**
- Why far-off-resonant coherences carry so much of X. Candidates:
  - the NV–P1 coupling is not perturbative for the nearest P1. Max |J₀ᵢ| is 1.0–17 MHz over seeds 309–318
    at n = 6, 9, 12, and 43 MHz once; it is at or above ω_c = 4 MHz in about half of them. Then ρ_B is closer to
    diagonal in the eigenbasis of H_B ± B/2 than in that of H_B;
  - non-secular second-order terms of a finite T.
  I have not separated them.
- The scatter of F_∞ at small |X(0)|: 126 of 480 points have X(0) ≤ 0, and the clipped points in the figure all
  have small X(0).
