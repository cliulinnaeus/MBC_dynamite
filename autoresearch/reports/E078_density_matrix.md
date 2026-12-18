# E078 — click persistence at L = 14 on the six seeds of E071 (exact density matrix)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `0772cc8` (`tools/autoresearch_E078.py`).
E077's job is unchanged (`autoresearch_E077.m10_job`); only the seed list and output files differ. A figure-only fix
after the run is in `0dc68bd`: the unusable job is not drawn and the medians are those of usable jobs; the
statistics are unchanged. Data: `MBC_density_matrix/data/chain_clicks/E078_N13_r{1,2}.pkl` (local). Printed output:
`E078_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 18:32:42; runner committed 18:32:47.
- Round 1 (309, 310): 18:32:51–18:43:33, 641 s.
- Round 2 (311, 314): 18:43:33–18:54:20, 647 s. It was started by the script only because its expected end, 18:54:13,
  was before minute 27 (18:59:42).
- Report: 18:54:27.

**Prediction:** not opened while this table was written. The time it was first opened is stated in the comparison
section, which is a later commit.

## Setup and checks

- L = 14 (13 P1), T = 200 µs, 4.0 MHz drive, non-selective chain from the maximally mixed bath.
- m = 10 only, lags 1–4; P = C(4; 10)/C(1; 10); W = 0 and 10.
- Seeds 309, 310, 311, 314 are new; 312 and 313 come from E077.
- Checks (as E065): mixture identity to 5.6e-17; branch weights to 6.7e-15.
- A job is **unusable** if C(1; 10) < 0.01.

## Results

**L = 14, per seed:**

| seed | W | p₊(10) | C(1; 10) | C(4; 10) | P | P at L = 13 | change |
|---|---|---|---|---|---|---|---|
| 309 | 0 | 0.069 | 0.0485 | 0.0124 | 0.255 | 0.341 | −0.086 |
| 310 | 0 | 0.126 | 0.0682 | 0.0216 | 0.316 | 0.301 | +0.015 |
| 311 | 0 | 0.284 | 0.0268 | 0.0121 | 0.451 | 0.549 | −0.098 |
| 312 | 0 | 0.082 | 0.0308 | 0.0059 | 0.192 | 0.263 | −0.071 |
| 313 | 0 | 0.476 | 0.0927 | 0.0527 | 0.569 | 0.610 | −0.042 |
| **314** | **0** | 0.290 | **0.0020** | 0.0040 | **1.99, unusable** | 0.759 | — |
| 309 | 10 | 0.037 | 0.0356 | 0.0232 | 0.651 | 0.662 | −0.011 |
| 310 | 10 | 0.111 | 0.0752 | 0.0321 | 0.427 | 0.492 | −0.065 |
| 311 | 10 | 0.286 | 0.0851 | 0.0478 | 0.562 | 0.577 | −0.015 |
| 312 | 10 | 0.074 | 0.0650 | 0.0404 | 0.622 | 0.719 | −0.097 |
| 313 | 10 | 0.478 | 0.2072 | 0.1540 | 0.743 | 0.795 | −0.052 |
| 314 | 10 | 0.281 | 0.0753 | 0.0478 | 0.635 | 0.733 | −0.098 |

**Six-seed medians (309–314):**

| L | med P, W 0 | med P, W 10 | gap | seeds with P(W 10) > P(W 0) |
|---|---|---|---|---|
| 8 | 0.633 | 0.839 | 0.206 | 6/6 |
| 10 | 0.586 | 0.843 | 0.256 | 6/6 |
| 12 | 0.494 | 0.749 | 0.255 | 6/6 |
| 13 | 0.445 | 0.690 | 0.246 | 5/6 |
| **14, all six** | **0.384** | **0.628** | **0.245** | **5/6** (314 fails, through its unusable P) |
| **14, usable only** | **0.316** (5 seeds) | **0.628** | **0.312** | **5/5** |

No job at L = 8–13 is unusable.

- **W = 10, L = 13 → 14:** the median falls 0.690 → 0.628 (−0.062), and every seed falls (−0.011 to −0.098).
- **W = 0, L = 13 → 14:** the median falls by 0.061 with all six, or by 0.129 without 314. Four of five usable seeds
  fall; 310 rises (+0.015).
- **The gap:**
  - With all six it is flat: 0.246 → 0.245. This median of W = 0 includes 314's P = 1.99, which is meaningless
    because C(1) is about 0.
  - Without 314 it grows to 0.312.
  - Either way it does not close.
- **314 at W = 0:** C(1; 10) drops from 0.0135 at L = 13 to 0.0020 at L = 14, and C(4; 10) = 0.0040 is larger than C(1).
  The click correlation of this seed at W = 0 has nearly vanished at cycle 10. It is the seed whose W = 0 chain
  stops at L = 12 (E061, E067). Its p₊ stays at 0.29, so the NV still clicks, but one click no longer predicts the
  next.

## Figure

`autoresearch/figures/E078_persistence_L14_six.png`: P against L = 8–14. Thin lines are the six seeds; thick lines are
the medians of usable jobs. W = 0 is navy and W = 10 crimson. 314 at W = 0, L = 14 is not drawn, and the figure says so.

## Comparison with E078p (dispatcher)

**Prediction first opened at 18:55:14** (by `date`). That was after the table commit `316b1c3` (18:55:07); every
number above was written before. Prediction: `results.tsv` row E078p and `queue.md` row E078 (commit `ed0db53`).

| line | predicted | found | verdict |
|---|---|---|---|
| (a) six-seed median P at W = 10 | 0.55–0.66 | 0.628 | holds |
| (b) gap of the medians | ≥ 0.15 | 0.245 (all six), 0.312 (usable only) | holds either way |
| (c) new four with P larger at W = 10 | ≥ 3 of 4 | 3 of 4 (309, 310, 311); 314 fails through its unusable W = 0 value | holds |

All three lines hold, so the prediction stands.

**What does not fit, or was not foreseen:**
- **314 at W = 0 loses its click correlation at L = 14** (C(1; 10) = 0.002, against 0.0135 at L = 13). The
  prediction does not cover an unusable job. This is the stopped seed of E061 and E067. Whether its W = 0
  correlation is gone or changes sign at a larger L cannot be told from one size.
- **The six-seed gap depends on that one job.** It is flat (0.246 → 0.245) if the meaningless P = 1.99 is counted,
  and it grows to 0.312 if it is not. On the usable jobs it grows, as in E076's ten seeds from L = 12 to 13.
- The W = 10 median keeps falling (−0.062) with no seed rising. As in E077 there is no plateau by L = 14.
