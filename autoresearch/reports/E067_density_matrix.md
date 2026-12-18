# E067 — do the stopped W = 0 chains give energy again at another drive? (exact density matrix, L = 12)

Numerics (density matrix), 2026-12-18. Code: `MBC_density_matrix` commit `eba72c4` (`tools/autoresearch_E067.py`;
runner and statistics frozen before the run, before E064/E069 were read). Figure-only fix after the run: `bf53f91` (ticks, labels, size). Data: `MBC_density_matrix/data/chain_energy/E067.pkl` (local). Printed output:
`E067_density_matrix_output.txt`.

**Run time** (from `date` and commit stamps):
- Task started 17:56:59. Four jobs timed at once 17:57:37–17:58:35: 57.6 s.
- Runner commit 17:58:40. Run 119 s, report 18:00:41.

## Setup

- E061 chain: L = 12, T = 50 µs, drive 4.0 MHz, non-selective, reset to −X. The bath state after 100 cycles is
  recomputed (it matches E061 to 1.8e-14).
- Each chain is continued for ten cycles with the drive at ω′ = 2, 3, 6, 8 MHz and at 4.0 MHz (the null).
- g(ω′) = dE of the first continued cycle / dE(1) of the original chain. **g > 0: the bath gives energy; g < 0: it
  takes energy.**
- Stopped chains: 311, 314, 316 at W = 0. Controls: (a) 313 at W = 0; (b) 311, 314, 316 at W = 10.
- Checks: dE(1), dE(100), p₊(1) against E061, 1.8e-14; p₊dE₊ + p₋dE₋ = dE(100), 8.9e-16; traces, 5.1e-14.

## Results

**g(ω′)** (first continued cycle):

| chain | dE(1) (MHz) | dE(100) | ω′ = 2 | 3 | **4 (null)** | 6 | 8 |
|---|---|---|---|---|---|---|---|
| 311, W 0 (stopped) | −1.370 | −3.0e-4 | −0.249 | −0.114 | **2.1e-4** | 0.094 | 0.097 |
| 314, W 0 (stopped) | −0.941 | −5.4e-5 | −0.137 | −0.045 | **5.5e-5** | 0.040 | 0.044 |
| 316, W 0 (stopped) | −0.870 | −7.4e-4 | −0.023 | 0.015 | **8.2e-4** | −0.014 | −0.010 |
| 313, W 0 (control a) | −0.444 | −0.037 | −0.124 | 0.034 | **0.083** | 0.372 | 0.590 |
| 311, W 10 (control b) | −0.963 | −0.043 | −0.107 | −0.009 | **0.044** | 0.333 | 0.473 |
| 314, W 10 (control b) | −0.510 | −0.037 | −0.040 | 0.082 | **0.072** | 0.336 | 0.429 |
| 316, W 10 (control b) | −0.418 | −0.046 | 0.237 | 0.367 | **0.111** | 0.644 | 0.637 |

**Ten continued cycles, Σ dE / dE(1):**

| chain | ω′ = 2 | 3 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| 311 W 0 | −1.26 | −0.52 | 0.002 | 0.38 | 0.40 |
| 314 W 0 | −0.56 | −0.17 | 0.0005 | −0.09 | −0.15 |
| 316 W 0 | −0.08 | 0.07 | 0.007 | −0.09 | −0.07 |
| 313 W 0 | −0.63 | 0.38 | 0.79 | 1.95 | 3.16 |
| W 10 (311, 314, 316) | −0.57, −0.04, 1.33 | 0.01, 0.59, 1.85 | 0.41, 0.69, 1.08 | 1.69, 1.70, 2.97 | 1.75, 2.01, 3.43 |

p₊ at the end of the first continued cycle is printed in the output. In the stopped chains it falls with ω′, from
0.25–0.41 at 2 MHz to 0.03–0.16 at 8 MHz.

- **Null:** at 4 MHz the stopped chains stay stopped (g 5e-5 to 8e-4). The controls still give 0.04–0.11.
- **Moving the drive up to 6 and 8 MHz:**
  - 311 gives again, at about a tenth of its first cycle (g 0.09–0.10; ten cycles 0.38–0.40 of dE(1)).
  - 314 gives about half that in the first cycle (0.04), but over ten cycles it *takes* energy (−0.09, −0.15).
  - 316 takes energy (g ≈ −0.01).
  - The controls give 0.33–0.64 in the first cycle, 3.5–7× more than 311.
- **Moving it down to 2 MHz:** every stopped chain takes energy (g −0.02 to −0.25), and so do 313 and two of
  the W = 10 controls. At 2 MHz the bath is heated, not cooled, in most chains; this is not special to the
  stopped ones.

**Read-out branches at cycle 100 of the original chain (4.0 MHz):**

| chain | p₊ | dE₊ (MHz) | p₋ | dE₋ (MHz) | p₊dE₊ | p₋dE₋ | dE(100) |
|---|---|---|---|---|---|---|---|
| **314, W 0** | **0.302** | **−0.404** | **0.698** | **+0.174** | **−0.1218** | **+0.1217** | **−5.4e-5** |
| 311, W 0 | 0.280 | +0.349 | 0.720 | −0.136 | +0.0976 | −0.0979 | −3.0e-4 |
| 316, W 0 | 0.105 | −0.126 | 0.895 | +0.014 | −0.0133 | +0.0125 | −7.4e-4 |
| 313, W 0 | 0.269 | −2.116 | 0.731 | +0.727 | −0.569 | +0.532 | −0.037 |
| 311, W 10 | 0.257 | +0.313 | 0.743 | −0.167 | +0.081 | −0.124 | −0.043 |
| 314, W 10 | 0.283 | −0.330 | 0.717 | +0.078 | −0.093 | +0.056 | −0.037 |
| 316, W 10 | 0.095 | −1.301 | 0.905 | +0.085 | −0.124 | +0.077 | −0.046 |

In 314 at W = 0, a + read-out takes 0.40 MHz out of the bath and a − read-out puts 0.17 MHz back. The two flows
cancel to 5e-5, i.e. to 0.04 % of either. Two flows that cancel are the rule here, not the exception. In 311 the
signs are reversed: the bath *gains* in the + branch.

## Figure

`autoresearch/figures/E067_stopped_chains.png`: g against ω′ (symlog), stopped chains crimson with seed labels,
313 at W = 0 grey dashed, W = 10 controls grey.

## Comparison with E064 section 3 and the E069 remark on 314 (Theorist)

Written after the table was committed (`72c6916`, 18:01:29; one typed ratio corrected in `b23a163`). Predictions:
`E064_theorist.md` section 3, "One test"; `E069_theorist.md` section 3, the remark on 314.

| line | predicted | found | verdict |
|---|---|---|---|
| E064: null g(4 MHz) < 0.003 | < 0.003 | 2.1e-4, 5.5e-5, 8.2e-4 | holds |
| E064 "used up": g ≥ 0.05 at one ω′ or more, in each of 311, 314, 316 | 3 of 3 | 311 yes (0.097 at 8); 314 no (max 0.044); 316 no (max 0.015 at 3) | **fails** in 2 of 3 |
| E064 wrong-if "dark": g < 0.01 at all four ω′ in ≥ 2 of 3 | — | 311: no; 314: no (0.040, 0.044); 316: no (0.0145 at 3 MHz) | not met, but 316 misses it by 0.005 at one frequency |

**Reading.** The three stopped chains do not behave alike:
- **311** is used up at 4 MHz and gives again higher up: about a tenth of its first cycle at 6–8 MHz, and 0.4 of
  dE(1) over ten cycles. That is E064's picture.
- **314** gives a little in the first cycle at 6–8 MHz (0.04) but takes energy over ten cycles. Close to dark.
- **316** is dark at every drive, within ±0.015 of dE(1), and takes energy slightly at 6–8 MHz.

So "used up only at the NV's splitting" holds for one seed of three. The controls give 3.5–7× more at 6–8 MHz.

**E069 remark on 314 (two flows that cancel).**
- **Holds:** at cycle 100 (T = 50 µs) the + branch takes 0.40 MHz out of the bath (weight 0.30) and the −
  branch puts 0.17 MHz back (weight 0.70); they cancel to 5e-5 MHz.
- **The signs are the other way round from E069's printed numbers.** E069 quotes the change over the *next*
  cycle after the read-out (E065, m = 30, T = 200), where after a + the bath takes. Here, as the task asked, the
  change is over the cycle that the read-out closes, and in that cycle a + means the bath gave. Both can hold:
  the + cycle gives and the cycle after it takes back.
- **Not special to 314:** two cancelling flows are present in every chain, stopped or not (the table above). In
  the controls they simply do not cancel. In 311 the bath gains in the + branch, as E069 also notes from E065.

**What does not fit:**
- **"Dark at every drive" vs. "used up at the splitting" is not one answer for the three.** 316 is dark, 311 is used
  up, 314 is in between.
- **2 MHz heats in most chains, controls included** (g < 0 in 6 of 7). A drive below 4 MHz is not a test of a
  used-up slice: there the NV gives energy to the bath.
