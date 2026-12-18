# E065 — exact click record of the reset chain at L = 12: correlation between reset outcomes

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `984788b`
(`tools/autoresearch_E065.py`; runner and definitions frozen before the run, E037/E061 functions unchanged).
Data: `MBC_density_matrix/data/chain_clicks/E065_T200.pkl`, `E065_T20.pkl` (local). Printed output:
`E065_density_matrix_output.txt`.

**Run time** (times from `date` and the commit stamps):
- Task started 16:55:46. Four jobs timed at once at 16:56: 30.0 s wall, so 20 jobs take about 2.5 min per T. On that
  basis T = 20 µs was included.
- Runner commit 16:56:55. Run: T = 200 µs 156 s, T = 20 µs 164 s, finished 17:02:15.

## Setup

- Chain of E061 (L = 12, n = 11, ω_c = 4 MHz), non-selective up to cycle m − 1.
- At cycle m the X-basis read-out branches the bath: K± = (V₀ ± V₁)/√2, weights p±.
- Each branch is carried non-selectively. At cycle m + l the conditional is P(+ at m + l | σ at m), and
  C(l; m) = P(+|+) − P(+|−), for l = 1…4 and m = 1, 10, 30.
- Seeds 309–318, W = 0 and 10, T = 200 and 20 µs.
- dE± = change of ⟨H_P1⟩ of the normalised branch over cycle m + 1.
- N3 = 9[a(1−a)/p₊ + b(1−b)/p₋]/C(1; 10)², with a = P(+|+) and b = P(+|−): the number of click pairs needed to
  see C(1; 10) at 3 binomial errors.

## Checks

p₊P(+|+) + p₋P(+|−) = non-selective p₊(m + l): worst 1.1e-16. p₊ + p₋ = 1: worst 8.7e-15.

## Results, m = 10

| seed | W = 0, T 200: p₊ | C(1) | C(4) | N3 | W = 10, T 200: p₊ | C(1) | C(4) | N3 | W = 10, T 20: C(1) |
|---|---|---|---|---|---|---|---|---|---|
| 309 | 0.061 | 0.035 | 0.018 | 10 400 | 0.044 | 0.047 | 0.033 | 7 710 | 0.046 |
| 310 | 0.116 | 0.074 | 0.023 | 2 240 | 0.101 | 0.075 | 0.045 | 2 360 | 0.061 |
| 311 | 0.315 | 0.028 | 0.013 | 11 400 | 0.323 | 0.090 | 0.052 | 1 160 | 0.086 |
| 312 | 0.090 | 0.041 | 0.014 | 7 170 | 0.076 | 0.089 | 0.071 | 2 080 | 0.095 |
| 313 | 0.270 | 0.138 | 0.097 | 522 | 0.256 | 0.206 | 0.162 | 247 | 0.200 |
| 314 | 0.304 | 0.035 | 0.026 | 7 420 | 0.288 | 0.121 | 0.096 | 667 | 0.123 |
| 315 | 0.065 | 0.043 | 0.018 | 7 310 | 0.059 | 0.066 | 0.044 | 3 830 | 0.061 |
| 316 | 0.119 | 0.020 | 0.007 | 25 000 | 0.117 | 0.080 | 0.060 | 1 960 | 0.083 |
| 317 | 0.085 | 0.060 | 0.024 | 3 710 | 0.074 | 0.085 | 0.071 | 2 240 | 0.083 |
| 318 | 0.205 | 0.081 | 0.045 | 1 570 | 0.208 | 0.134 | 0.115 | 609 | 0.143 |
| **median** | | **0.042** | | **7 240** | | **0.087** | | **2 020** | **0.084** |

Counts (fixed statistics, printed output):
- C(1; m) > 0 in every seed at every m, W and T, except at m = 1 (W = 0: 9/10 at T = 200, 8/10 at T = 20).
- Median C(1; m) at m = 1, 10, 30:
  - T = 200: W 0 0.016, 0.042, 0.041; W 10 0.064, 0.087, 0.092.
  - T = 20: W 0 0.015, 0.032, 0.036; W 10 0.062, 0.084, 0.095.
- Median N3 at m = 10: T = 200, W 0 7 240 (522–25 000) and W 10 2 020 (247–7 710); T = 20, W 0 10 800 and W 10 1 900.
- dE₊ − dE₋ > 0 (a + click followed by a cycle in which the bath gives less) in 1 of 10 at m = 10, every W and T. In
  the other nine the bath gives more after a + click. The exception is 314: at W = 0, dE₊ = +0.09 MHz (the bath
  takes energy). At W = 10 the exception is 314 at both T (dE₊ = −0.12 against dE₋ = −0.16 at T = 200).

After the fact (not fixed statistics):
- C(1; 10) is larger at W = 10 than at W = 0 in 10 of 10 seeds at both T. In 310 at T = 200 the two are equal
  within 0.001.
- The correlation lasts longer at W = 10. Median C(4)/C(1) is 0.76 at W = 10 against 0.45 at W = 0 (T = 200), and
  0.78 against 0.57 at T = 20.
- By seed group: 313, 318 and 314 (W = 10) have the largest C and the smallest N3 (250–670). The five slice seeds
  (309, 310, 312, 315, 317) sit at 0.05–0.09 (W = 10).

## Figure

`autoresearch/figures/E065_click_correlation.png`: C(l; m = 10) against l at T = 200 µs, one panel per W. Navy
309, 310, 312, 315, 317; crimson 311, 314; grey 313, 316, 318.

## Comparison with the dispatcher's prediction (E065p) and the Theorist's lines

Written after the table was committed (`b996c19`, 17:02:56; one seed name corrected in `3bd2dd7`, no number
changed). Predictions: `results.tsv` row E065p (dispatcher) and `E060_theorist.md`, rank 1, "Click record" and
"Erasure". The Theorist's message of today was not available to me; it is not scored here.

| line | predicted | found (W = 10, T = 200, m = 10) | verdict |
|---|---|---|---|
| E065p: \|C(1)\| < 0.02 in ≥ 4 of 309, 310, 312, 315, 317 | ≥ 4 of 5 | 0 of 5 (0.047, 0.075, 0.089, 0.066, 0.085) | **wrong** (wrong-if: two or more reach 0.02) |
| E065p: C(1) > +0.05 in 311 and 314 | both | 0.090, 0.121 | holds |
| E060: weak five, P(+\|+) < P(+\|−) at lag 1 | C(1) < 0 | C(1) > 0 in all five, every m and T | **wrong**: the weak five show the L = 7 sign. The result is exact, so its error is zero |
| E060: 311, 314 opposite sign to the weak five | C > 0 | C > 0 | holds (and so do the weak five) |
| E060 erasure: in 311 and 314, C falls 0.65–0.95 per lag, faster at W = 0; wrong if no fall over four lags | | per-lag factor (C(4)/C(1))^{1/3}: 311 0.84, 314 0.93 at W = 10; 0.78, 0.90 at W = 0 | holds |

**What does not fit:**
- The sign is the same in every seed: a + click is followed by more + clicks, at every W, m and T. The size
  separates W (W = 10 > W = 0 in 10 of 10, after the fact) more than it separates the seed groups. The weak five
  are not near zero. 313 and 318, which are in neither group, have the largest C.
- A + click marks a cycle after which the bath gives *more* energy (9 of 10 at every W and T). The exception,
  314, is the seed whose W = 0 chain stopped in E061. The "+ is a quantum taken from a finite slice" picture
  expects the opposite.
- N3 for a trajectory run: about 2 000 click pairs per seed at W = 10 (250–7 700) and 7 000 at W = 0 (500–25 000),
  at L = 12. This is for C(1; 10) alone, at 3 binomial errors.
