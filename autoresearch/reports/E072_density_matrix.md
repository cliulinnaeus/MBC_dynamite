# E072 — how much of the click correlation is the conservation of the P1 total S_z? (exact, L = 12)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `4b51400` (runner and definitions frozen
before the run, before E069 was read). Bug fix `9d1c7c2`, after the first part-1 run and before any result was
looked at: the branch after the read-out was advanced one cycle too many, which shifted the lag by one. The
check against E065 caught it (3e-2). That output is kept as `E072_split.pkl`, unused; the results below are from
`E072_split_v2.pkl` and `E072_S.pkl` (local). Printed output: `E072_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 17:34:04. Four jobs timed at once, 17:34:55–17:37:48: split 7.4 s, tree 165 s.
- Runner commit 17:37:56. First part-1 run 42 s, failed its check; fix 17:38:50; part 1 38 s (done 17:39:29).
- Part 2 ran 17:39:31–17:53:55 (863 s). Report 17:54:00.
- About 20 min of the 30.

## Formula (part 1)

The bath state before cycle m = 10 is ρ = ⊕_k ρ_k with sector weights W_k. The read-out σ at m gives sector weights
π_k^σ = tr(K_σ ρ_k K_σ†)/p_σ; the non-selective map keeps them. Let q_k^σ(l) be the probability of + at cycle m + l
within sector k of branch σ (normalised to the sector), and q̄_k(l) the same for the non-selective chain. Then

    C(l) = Σ_k π_k^+ q_k^+(l) − Σ_k π_k^− q_k^−(l)                      (as E065)
    C_btw(l) = Σ_k (π_k^+ − π_k^−) q̄_k(l)
    C_in(l) = C(l) − C_btw(l) = Σ_k [π_k^+ (q_k^+ − q̄_k) − π_k^− (q_k^− − q̄_k)].

C_btw changes with l only through q̄_k(l); the π are fixed at the read-out.

## Checks (all pass)

| check | worst |
|---|---|
| C(l) against E065 (same seeds, W, T, m) | 1.9e-16 |
| sector traces of each branch constant over l | 5.3e-16 |
| Σ_σ p_σ π_k^σ q_k^σ / W_k = q̄_k (mixture inside each sector) | 1.2e-15 |
| part 2: record weights sum to 1; weighted mean of P(+ \| record) = non-selective p₊(m) | 1.6e-15; 5.0e-16 |

## Results, part 1 (m = 10)

| seed | W | C(1) | C(4) | C_btw(1) | C_btw(4) | C_in(1) | C_in(4) | P_in | C_in(4)/C(4) |
|---|---|---|---|---|---|---|---|---|---|
| 309 | 0 | 0.0354 | 0.0184 | 0.0006 | 0.0005 | 0.0348 | 0.0178 | 0.51 | 0.97 |
| 310 | 0 | 0.0743 | 0.0232 | 0.0012 | 0.0010 | 0.0731 | 0.0222 | 0.30 | 0.96 |
| 311 | 0 | 0.0283 | 0.0132 | 0.0006 | 0.0005 | 0.0277 | 0.0127 | 0.46 | 0.96 |
| 312 | 0 | 0.0405 | 0.0136 | 0.0002 | 0.0002 | 0.0402 | 0.0134 | 0.33 | 0.99 |
| 313 | 0 | 0.1382 | 0.0965 | 0.0003 | 0.0003 | 0.1379 | 0.0962 | 0.70 | 1.00 |
| 314 | 0 | 0.0352 | 0.0256 | 0.0006 | 0.0006 | 0.0346 | 0.0250 | 0.72 | 0.98 |
| 315 | 0 | 0.0427 | 0.0182 | 0.0003 | 0.0003 | 0.0424 | 0.0179 | 0.42 | 0.98 |
| 316 | 0 | 0.0198 | 0.0070 | 0.0008 | 0.0008 | 0.0190 | 0.0062 | 0.33 | 0.88 |
| 317 | 0 | 0.0596 | 0.0237 | 0.0002 | 0.0001 | 0.0595 | 0.0236 | 0.40 | 0.99 |
| 318 | 0 | 0.0811 | 0.0446 | 0.0011 | 0.0011 | 0.0800 | 0.0435 | 0.54 | 0.98 |
| 309 | 10 | 0.0468 | 0.0332 | 0.0002 | 0.0002 | 0.0466 | 0.0330 | 0.71 | 0.99 |
| 310 | 10 | 0.0749 | 0.0449 | 0.0012 | 0.0011 | 0.0737 | 0.0437 | 0.59 | 0.97 |
| 311 | 10 | 0.0897 | 0.0522 | 0.0024 | 0.0024 | 0.0873 | 0.0498 | 0.57 | 0.95 |
| 312 | 10 | 0.0885 | 0.0708 | 0.0002 | 0.0002 | 0.0883 | 0.0705 | 0.80 | 1.00 |
| 313 | 10 | 0.2057 | 0.1619 | 0.0006 | 0.0006 | 0.2051 | 0.1613 | 0.79 | 1.00 |
| 314 | 10 | 0.1206 | 0.0960 | 0.0005 | 0.0005 | 0.1201 | 0.0955 | 0.80 | 0.99 |
| 315 | 10 | 0.0661 | 0.0437 | 0.0002 | 0.0002 | 0.0658 | 0.0434 | 0.66 | 1.00 |
| 316 | 10 | 0.0803 | 0.0596 | 0.0010 | 0.0010 | 0.0793 | 0.0586 | 0.74 | 0.98 |
| 317 | 10 | 0.0852 | 0.0712 | 0.0004 | 0.0004 | 0.0848 | 0.0708 | 0.83 | 0.99 |
| 318 | 10 | 0.1342 | 0.1146 | 0.0008 | 0.0008 | 0.1334 | 0.1137 | 0.85 | 0.99 |

**Fixed statistics:**
- n1 (W = 10, C_in(4)/C(4) > 0.5): **10 of 10**.
- n2 (W = 0, C_in falls by more than half from lag 1 to 4): **6 of 10**.
- n3 (P_in(W10) > P_in(W0)): **10 of 10**.
- Median P_in: **0.440** (W = 0) and **0.763** (W = 10). The full P has medians 0.446 and 0.765.

**The S_z part is small.** C_btw(1) is 0.0002–0.0024, at most 4 % of C(1) (316 at W = 0; 1–3 % in the others), and it
stays flat over the four lags. The persistence gap is carried by the within-sector part.

## Results, part 2: S(m), all 512 records of nine resets

| W | median S(2) | median S(10) | median S(10)/S(2) | S(10)/S(2) larger at W = 10 |
|---|---|---|---|---|
| 0 | 0.0062 | 0.0205 | 2.58 | **2 of 10** (310, 316) |
| 10 | 0.0199 | 0.0438 | 2.06 | |

The spread of P(+) over the records grows with m at both W. In absolute terms it is larger at W = 10 in 10 of 10
seeds at m = 10 (1.2–5.1×) and in 9 of 10 at m = 2. It grows by a *smaller* factor from m = 2 to 10 at W = 10, because it starts
higher. Every S(m) rises monotonically in m in every seed.

## Figure

`autoresearch/figures/E072_sz_split.png`: left, median C_btw (dashed, squares) and C_in (solid) against lag, W = 0
navy and W = 10 crimson; right, P_in at W = 10 against W = 0, one point per seed, diagonal. The legend slightly
overlaps the W = 10 curve at lags 3–4; I left it as it is because of the time limit.

## Comparison with E069 sections 2 and 8 (Theorist)

Written after the table was committed (`7aa6523`, 17:54:38; three typed S numbers corrected in `6381a15`).
Lines: E069 section 2 ("A split the arm can make exactly"), and section 8 ("Before it, free", which refers to
the line of 4.3).

**Definition of S.** E069 defines S(m) as the variance over records of P(+ at m) divided by p̄(1 − p̄). The task
asked for the standard deviation, and that is what the runner reports. For the comparison I also computed the
Theorist's version from the same records (after the fact, same data). The count is the same under both.

| line | predicted | found | verdict |
|---|---|---|---|
| §2: W = 10, within-sector part > half of C(4; 10) in ≥ 7 of 10 | ≥ 7 | n1 = 10 of 10 (share 0.95–1.00) | holds |
| §2: W = 0, within part falls by more than half from lag 1 to 4 in ≥ 7 of 10 | ≥ 7 | n2 = 6 of 10 | **fails** by one (the other four keep 0.51, 0.70, 0.72, 0.54) |
| §2 (derived): the between part cannot decay | — | C_btw flat over four lags, but only 0.0002–0.0024 | holds; it is a negligible floor |
| §8/4.3: S(10)/S(2) larger at W = 10 in ≥ 8 of 10; wrong if < 6 | ≥ 8 | 2 of 10 (std, as run); 2 of 10 (E069's normalised variance) | **wrong** |
| §8/4.3: median S(10)/S(2) at W = 10 above 3.5; wrong if < 2.5 | > 3.5 | 2.06 (std); 5.09 (E069's normalised variance) | depends on the definition: wrong as run, holds in E069's own |

**What does not fit:**
- The S_z conservation is not the memory. The between-sector part is at most 4 % of C(1), and P_in equals P to
  0.01 in median. The longer persistence at W = 10 (P_in 0.76 against 0.44, 10 of 10 seeds) sits within sectors.
- S(m) grows more at W = 0, not at W = 10. The record's spread starts much smaller at W = 0 (median S(2) 0.006
  against 0.020) and grows by a larger factor; it stays smaller in absolute terms in 10 of 10 seeds at m = 10. As a
  growth factor, S(10)/S(2) does not separate W the way C(4)/C(1) does. "If that fails, S is not the statistic"
  (E069 §8) applies.
