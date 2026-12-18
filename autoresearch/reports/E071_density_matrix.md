# E071 — persistence of the click correlation against bath size (exact density matrix, L = 8 to 13)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `5dac6d6`
(`tools/autoresearch_E071.py`; E065 code unchanged, its size constant set per worker; statistics frozen before the
run). Data: `data/chain_clicks/E071_N7.pkl`, `E071_N9.pkl`, `E071_N12.pkl`; L = 12 from `E065_T200.pkl` (local).
Printed output: `E071_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 17:14:50. Four L = 13 jobs timed at once, 17:15:15–17:19:02: 226 s each. That allows three rounds
  inside the budget, so the L = 13 seed list was cut to 309–314 (the first six by number) before the run.
- Runner commit 17:19:11. L = 8 and 10 took 4 s. L = 13 ran 17:19:18–17:32:02 (764 s).

## Setup

E065 as it stands: T = 200 µs, chain to cycle 9, read-out at cycle 10, lags 1–4. Seeds 309–318 at L = 8, 10, 12;
309–314 at L = 13. W = 0 and 10. P = C(4; 10)/C(1; 10), usable where C(1; 10) > 0.
G(L) = median P(W = 10) − median P(W = 0).

Checks: mixture identity, worst 1.1e-16; weights, worst 2.2e-14.

## Results

All seeds are usable at every size and W (C(1; 10) > 0 everywhere).

| L | seeds | median P, W = 0 | median P, W = 10 | **G** | P(W10) > P(W0) | median C(1; 10), W 0 / W 10 | median p₊, W 0 / W 10 |
|---|---|---|---|---|---|---|---|
| 8 | 10 | 0.640 | 0.859 | **0.219** | 10 of 10 | 0.072 / 0.116 | 0.108 / 0.118 |
| 10 | 10 | 0.575 | 0.841 | **0.266** | 10 of 10 | 0.058 / 0.105 | 0.107 / 0.102 |
| 12 | 10 | 0.447 | 0.765 | **0.318** | 10 of 10 | 0.042 / 0.087 | 0.117 / 0.109 |
| 13 | 6 (309–314) | 0.445 | 0.690 | **0.246** | 5 of 6 (not 314) | 0.043 / 0.076 | 0.210 / 0.195 |

On the six seeds present at every size (309–314), median P:

| W | L = 8 | 10 | 12 | 13 |
|---|---|---|---|---|
| 0 | 0.633 | 0.586 | 0.494 | 0.445 |
| 10 | 0.839 | 0.843 | 0.749 | 0.690 |
| gap | 0.21 | 0.26 | 0.26 | 0.25 |

- **P falls with size at both W.** From L = 8 to 13 it drops by about 0.19 at W = 0 and 0.15 at W = 10 (median,
  six seeds).
- **The gap does not shrink.** It is 0.21 to 0.32 at every size, on all seeds and on the fixed six.
- **The correlation itself, C(1; 10), also falls with size at both W.** W = 10 stays above W = 0 by a factor 1.6–2.1.
- **At L = 13 seed 314 is the one exception:** P is 0.73 at W = 10 against 0.76 at W = 0. At L = 8 to 12 its P is
  larger at W = 10.
- The median p₊ at L = 13 (0.20) is higher than at the other sizes because the six seeds include 311, 313 and 314,
  whose p₊ is about 0.3. It is not a size effect.

## Figure

`autoresearch/figures/E071_persistence_vs_L.png`: P against L, thin lines per seed and the median thick, W = 0 navy
and W = 10 crimson (L = 13 medians on six seeds); right, median C(1; 10) against L.

## Comparison with the dispatcher's prediction (E071p)

Written after the table was committed (`97b04cf`, 17:32:30). Prediction: `results.tsv` row E071p (seeds 309–318,
L = 8 against L = 12).

| line | predicted | found | verdict |
|---|---|---|---|
| (a) median P at W = 0 lower at L = 12 than at L = 8 by ≥ 0.05 | ≥ 0.05 | 0.640 → 0.447: 0.193 | holds |
| (b) median P at W = 10 differs between L = 8 and 12 by < 0.10 | < 0.10 | 0.859 → 0.765: 0.094 | holds, by 0.006 |
| (c) gap larger at L = 12 than at L = 8 by ≥ 0.05 | ≥ 0.05 | 0.219 → 0.318: +0.099 | holds |
| wrong if any fails | — | none fails | **keep** |

**What does not fit, or needs care:**
- The persistence at W = 10 is not size-independent. It falls steadily: 0.859, 0.841, 0.765 on ten seeds, and
  0.84, 0.84, 0.75, 0.69 on the fixed six through L = 13. Line (b) holds only by 0.006. L = 13 continues the fall.
- The gap grows from L = 8 to 12 on all ten seeds (+0.10), but on the fixed six it is flat from L = 10 on: 0.21,
  0.26, 0.26, 0.25. L = 13 does not continue the growth, though that point has six seeds only.
- So, by L = 13: both persistences fall with size, and their difference stays at about 0.25. Whether the
  difference survives to L = 17 depends on whether the W = 10 fall keeps its pace. These sizes cannot tell.
