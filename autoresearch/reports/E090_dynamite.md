# E090 (dynamite): error bars for the share kept, per W (E088 data)

Tier A, data on disk only. Script `scripts/ar_E090_share_kept.py` (numbers `E090_numbers.json`); figure
`autoresearch/figures/E090_share_kept_vs_W.png` from notebook 04, section 9 (rerunnable). Written before the
dispatcher's prediction (queue.md E090, results.tsv E090p) was opened.

**Definitions.** Narrow excess = tail ratio κ₊/κ₋ at ω_d = ω_c minus its mean at ω_c ± 0.25 MHz, on the curves
averaged over the realizations. Share kept f(W, ω_c, t_w) = narrow excess at t_w / at t_w = 0. Errors: jackknife
over the 10 realizations, the same realization deleted from numerator and denominator, and from both W in a
difference. Pooled over ω_c: F(W) = mean of f over the three ω_c, with the jackknife done on F itself (a seed is
deleted at all three ω_c at once, so shared seeds count once).

## 1. Share kept f

| t_w | W | ω_c = 3.0 | 4.0 | 5.0 | pooled F |
|---|---|---|---|---|---|
| 100 | 0 | 0.396 ± 0.079 | 0.441 ± 0.081 | 0.481 ± 0.107 | 0.440 ± 0.088 |
| 100 | 5 | 0.476 ± 0.055 | 0.492 ± 0.057 | 0.515 ± 0.059 | 0.494 ± 0.056 |
| 100 | 10 | 0.591 ± 0.047 | 0.607 ± 0.052 | 0.604 ± 0.061 | 0.601 ± 0.053 |
| 200 | 0 | 0.379 ± 0.065 | 0.420 ± 0.072 | 0.472 ± 0.108 | 0.424 ± 0.081 |
| 200 | 5 | 0.451 ± 0.052 | 0.452 ± 0.053 | 0.482 ± 0.057 | 0.461 ± 0.053 |
| 200 | 10 | 0.571 ± 0.045 | 0.588 ± 0.050 | 0.574 ± 0.062 | 0.578 ± 0.052 |

The errors of f (0.05–0.11) are much larger than the paired errors of the change in κ₊/κ₋ in E088 (0.01–0.03),
because f divides by the zero-wait excess, which differs from seed to seed.

## 2. Differences between W (paired across W)

| t_w | pair | ω_c = 3.0 | 4.0 | 5.0 | **pooled** |
|---|---|---|---|---|---|
| 100 | W10 − W0 | +0.195 ± 0.065 | +0.166 ± 0.068 | +0.123 ± 0.085 | **+0.161 ± 0.072 (2.3σ)** |
| 100 | W10 − W5 | +0.115 ± 0.040 | +0.115 ± 0.039 | +0.089 ± 0.041 | **+0.107 ± 0.040 (2.7σ)** |
| 100 | W5 − W0 | +0.079 ± 0.030 | +0.051 ± 0.033 | +0.034 ± 0.054 | **+0.055 ± 0.038 (1.4σ)** |
| 200 | W10 − W0 | +0.192 ± 0.054 | +0.168 ± 0.059 | +0.102 ± 0.087 | **+0.154 ± 0.065 (2.4σ)** |
| 200 | W10 − W5 | +0.121 ± 0.041 | +0.137 ± 0.038 | +0.092 ± 0.044 | **+0.117 ± 0.040 (2.9σ)** |
| 200 | W5 − W0 | +0.072 ± 0.021 | +0.031 ± 0.025 | +0.010 ± 0.058 | **+0.038 ± 0.033 (1.1σ)** |

Pooling barely shrinks the error below that of a single ω_c: the three cooling frequencies use the same ten seeds and
their f move together, so they are close to one measurement, as the dispatcher noted.

## 3. Per seed (t_w = 100 μs)

f per seed from that seed's init-averaged curves; zero-wait excess error = jackknife over its 50 initial states.
"Defined" = zero-wait excess above 2 of its errors at both W = 0 and W = 10.
- ω_c = 3.0: 7 seeds defined (309, 310, 311, 312, 314, 315, 317); f(W10) > f(W0) in 6. Exception 314
  (0.28 against 0.53).
- ω_c = 5.0: 8 seeds defined (309, 310, 311, 312, 313, 315, 317, 318); f(W10) > f(W0) in 8.
- ω_c = 4.0: **0 defined by this rule**: the W = 10 zero-wait probes are the July files, already averaged over the
  initial states, so no per-seed error exists. Their excesses are large (0.31–0.66); if the W = 10 error is not
  required, 8 seeds are defined at W = 0 (309–312, 314, 315, 317, 318) and f(W10) > f(W0) in 8.
- In all: **14 of 15** defined seed-frequency cases (3.0 and 5.0) have f(W10) > f(W0); 22 of 23 with 4.0 added. The
  cases are not independent (the same seeds at different ω_c).
- 313 and 316 (strongly coupled) have undefined or erratic tail ratios at most W and are left out by the rule; 318 is
  undefined at W = 10, 3.0.

Per-seed f at W = 0 / 5 / 10 (100 μs) for the seeds defined at 3.0: 309 0.57/0.68/0.78, 310 0.37/0.45/0.66,
311 0.20/0.26/0.33, 312 0.20/0.41/0.61, 314 0.53/0.16/0.28, 315 0.37/0.48/0.63, 317 0.24/0.43/0.63. All values in
`E090_numbers.json`.

## 4. Spectral share (E089: P = ΣX(t_w)/ΣX(0), weak five)

| t_w | W | ω_c = 3.0 | 4.0 | 5.0 | pooled |
|---|---|---|---|---|---|
| 100 | 0 | 0.29 ± 0.13 | 0.38 ± 0.26 | 0.37 ± 0.13 | 0.35 ± 0.08 |
| 100 | 5 | 0.34 ± 0.06 | 0.38 ± 0.11 | 0.31 ± 0.15 | 0.34 ± 0.06 |
| 100 | 10 | 0.51 ± 0.09 | 0.45 ± 0.09 | 0.47 ± 0.12 | 0.48 ± 0.09 |
| 200 | 0 | 0.25 ± 0.09 | 0.34 ± 0.18 | 0.35 ± 0.09 | 0.31 ± 0.11 |
| 200 | 5 | 0.30 ± 0.05 | 0.40 ± 0.09 | 0.19 ± 0.06 | 0.30 ± 0.05 |
| 200 | 10 | 0.43 ± 0.10 | 0.39 ± 0.04 | 0.39 ± 0.09 | 0.41 ± 0.07 |

Pooled differences: W10 − W5 = +0.14 ± 0.05 (100 μs), +0.11 ± 0.04 (200 μs); W10 − W0 = +0.13 ± 0.03 (100),
+0.10 ± 0.11 (200); W5 − W0 = −0.01 ± 0.05 (100), −0.01 ± 0.09 (200). The jackknife runs over five seeds only and
is unstable: the W10 − W0 error is 0.03 at 100 μs and 0.11 at 200 μs.
- **W = 0 is not readable** as expected: ΣX(0) of the weak five is 0.12–0.21 (0.41–0.66 at W = 10), per-ω_c errors
  0.09–0.26, and only 9 of the 15 seed-frequency X(0) exceed 2 of their initial-state errors (15 of 15 at W = 5
  and at W = 10). Per-seed X(100)/X(0) at W = 0 runs from −16 to 1.5.
- Per seed at W = 10 (100 μs): 309 0.64–0.67, 315 0.63–0.76 keep the most; 312 0.14–0.44 and 310 0.27–0.47 the least.

## 5. Background at ω_c ± 0.5 MHz instead of ± 0.25

Pooled differences, 100 / 200 μs: W10 − W0 = +0.161 ± 0.073 / +0.153 ± 0.067; W10 − W5 = +0.100 ± 0.039 /
+0.111 ± 0.040; W5 − W0 = +0.061 ± 0.042 / +0.041 ± 0.038. **Sign and size hold** (changes ≤ 0.007).

## 6. Answer

The share kept is larger at W = 10 than at W = 5 by 0.11 ± 0.04 (2.7–2.9σ) and than at W = 0 by 0.16 ± 0.07
(2.2–2.4σ) in the tail-ratio narrow excess, with the same sign in 14 of 15 defined seeds, and W10 − W5 = +0.11 to
+0.14 ± 0.04–0.05 in the spectral share. W = 0 → 5 is not resolved (1.1–1.4σ; spectral −0.01). So **"the share kept
grows with W" is supported at about 2.5–3σ for W = 5 → 10, not beyond 3σ, and not at all for W = 0 → 5.**

## What does not fit

- Seed 314 at 3.0 MHz keeps more at W = 0 (0.53) than at W = 10 (0.28); 314 at 4.0 and 5.0 has a zero-wait excess
  at W = 0 near 0 (f = −1.4 and −193), so its W = 0 share is not meaningful there.
- The spectral W5 − W0 is 0 (−0.01) where the probe's is +0.04 to +0.06; both are within their errors.
- The five-seed spectral jackknife gives errors that change by a factor of 3 between t_w = 100 and 200 μs for the
  same difference; its pooled errors should not be trusted below about 0.05.

## Comparison with the dispatcher's prediction (queue.md E090, results.tsv E090p)

Table committed 2026-12-24 18:02:37 PST (1196106); prediction opened 18:02:40 PST.

| Part | Predicted | Found | Verdict |
|---|---|---|---|
| Size | f(W10) − f(W0) at 100 μs = 0.10 to 0.28 at each ω_c | +0.195, +0.166, +0.123 (3.0, 4.0, 5.0) | **held** |
| (a) | ≥ 2 paired errors at two of the three ω_c | 3.0σ (3.0), 2.4σ (4.0), 1.4σ (5.0) | **held** (two of three) |
| (b) | f(W10) > f(W0) in ≥ 6 of the defined seeds (two thirds if fewer than 9) | 3.0: 6 of 7; 5.0: 8 of 8; 4.0: none defined by the rule (W = 10 files init-averaged), 8 of 8 without the W = 10 error | **held** |

The prediction holds in all parts. It does not cover W = 5 → 10 (2.7–2.9σ pooled, the best-measured step) or
W = 0 → 5 (not resolved). It speaks of the difference at each frequency, but those differences are not three
independent tests; pooled with the shared seeds counted once, W10 − W0 is 2.3σ.
