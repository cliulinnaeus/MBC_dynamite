# E017 · density matrix · the echo at t = T resolved by the outcome of the last reset, L = 7

Date 2026-12-16. Tier A: local, no change under `src/`, new data directories only.

## Answer

- **The two outcomes carry echoes of opposite sign.** At W = 10, m = 1: +69 to +391 kHz after outcome +X, −6 to −293 kHz after
  −X, in 5 of 5 predicted seeds. What is recorded without resolving the outcome (−1 to −42 kHz) is the remainder.
- **E014 holds on all four of its tests.** The rival reading, both branches negative and equal to S, fails in 5 of 5 seeds.
- **Ten more seeds agree:** +X positive in 9 of 10, −X negative in 10 of 10. The exception, 323, has almost no tilt and
  ΔE₊ = −0.8 ± 3.4 kHz, that is zero.
- **The recorded echo grows with resets because the cancellation gets worse** (seen after the fact): the −X part grows, the +X
  part does not.

## Question and prediction

Do the two outcomes carry opposite echoes that cancel, or the same small negative echo? Prediction on file before the run:
`E014_theorist.md` (commit 2eede14).

## Method

- Resets 1 to m−1 non-selective; reset m split into ρ± = ⟨±X|ρ|±X⟩ with weights P±; each branch evolved from |−X⟩⟨−X| ⊗ ρ±/P±.
- **Deviation from the task:** the whole chain is redone in numpy from the exported couplings, instead of starting from saved
  states. It avoids some 1600 extra chains and tests more. For one chain (seed 311, W = 10, T = 200, m = 100) the C++ saved state agrees
  with the numpy state to 9 × 10⁻¹³.
- **Choices fixed before looking:** read-out as in D1, D2, E008, same code, for both branches. "Change at t = T" is against the
  branch's own 20 μs running mean; single 0.2 μs sample. ΔE± and P₊ are plain means over the 41 periods. The weighted sum is
  formed per period, then averaged. Background: rms of the averaged profile 4–9 μs from T.
- At m = 0 no reset has acted, so no branches exist; the non-selective m = 0 value is listed.
- Seeds 314–323 had no recorded m = 1 curve; 820 short C++ chains were added for the check.
- Scripts: `MBC_density_matrix/tools/autoresearch_E017.py`, `autoresearch_E017_report.py`. Data: `data/echo_branches_L7/`,
  `data/echo_Tscan_L7_newseeds_m1/`.

## Check, done before any branch number was looked at

P₊E₊(t) + P₋E₋(t) = recorded curve, at all times to 2T + 80 μs, for all recorded observables: largest deviation
**1 × 10⁻¹⁰ MHz** over 2460 cases (15 seeds × W = 10, 0 × m = 1, 100 × 41 periods). Pass mark set beforehand: 10⁻⁹ MHz.

## Figures

| file | shows |
|---|---|
| `figures/E017_branch_profiles_W10.png` | raw NV energy around T, both branches and the recorded curve, seeds 309–313, m = 1 and 100 |
| `figures/E017_branch_profiles_W0.png` | the same at W = 0 |
| `figures/E017_branch_profiles_W10_new_seeds.png` | the same at W = 10 for seeds 314–323 |
| `figures/E017_measured_vs_predicted.png` | measured against predicted ΔE₊ and ΔE₋, W = 10, m = 1; bars: E014 range and background |

## Results, kHz (sharp read-out, mean over 41 periods)

| W | m | seed | P₊ | ΔE₊ (backgr.) | ΔE₋ (backgr.) | weighted sum = S | m = 0 control |
|---|---|---|---|---|---|---|---|
| 10 | 1 | 309 | 0.059 | +68.6 (38) | −5.7 (2.6) | −1.4 | +0.2 |
| 10 | 1 | 310 | 0.061 | +98.5 (45) | −7.3 (3.4) | −0.8 | +0.1 |
| 10 | 1 | 311 | 0.421 | +303.6 (58) | −293.4 (51) | −42.3 | −25.4 |
| 10 | 1 | 312 | 0.169 | +119.1 (18) | −24.5 (6.6) | −0.6 | +8.3 |
| 10 | 1 | 313 | 0.304 | +390.6 (28) | −196.1 (14) | −18.1 | −2.6 |
| 10 | 100 | 309 | 0.035 | +102.6 (56) | −9.1 (3.1) | −5.2 | +0.2 |
| 10 | 100 | 310 | 0.051 | +121.5 (55) | −14.1 (4.7) | −7.1 | +0.1 |
| 10 | 100 | 311 | 0.360 | +347.5 (67) | −411.8 (71) | −140.3 | −25.4 |
| 10 | 100 | 312 | 0.095 | +163.8 (22) | −77.6 (7.0) | −54.8 | +8.3 |
| 10 | 100 | 313 | 0.215 | +337.6 (29) | −173.1 (19) | −64.0 | −2.6 |
| 0 | 1 | 309 | 0.073 | +17.9 (12) | −4.3 (1.2) | −2.7 | −0.2 |
| 0 | 1 | 310 | 0.060 | +64.9 (26) | −3.2 (2.4) | +0.8 | +3.5 |
| 0 | 1 | 311 | 0.438 | +176.0 (43) | −165.9 (36) | −16.4 | +21.9 |
| 0 | 1 | 312 | 0.160 | +71.1 (17) | −15.7 (9.0) | −1.8 | +10.6 |
| 0 | 1 | 313 | 0.294 | +291.4 (73) | −175.9 (33) | −38.6 | +14.8 |
| 0 | 100 | 309 | 0.040 | +44.2 (24) | −19.0 (2.1) | −16.4 | −0.2 |
| 0 | 100 | 310 | 0.043 | +88.9 (26) | −26.8 (4.5) | −21.8 | +3.5 |
| 0 | 100 | 311 | 0.363 | +191.4 (44) | −282.5 (54) | −115.5 | +21.9 |
| 0 | 100 | 312 | 0.098 | +120.4 (29) | −64.2 (10) | −46.5 | +10.6 |
| 0 | 100 | 313 | 0.189 | +374.0 (71) | −239.8 (39) | −123.9 | +14.8 |

Seeds 314–323, W = 10, m = 1:

| seed | P₊ | ΔE₊ | ΔE₋ | S | (ΔE₊ − ΔE₋)/static = g |
|---|---|---|---|---|---|
| 314 | 0.029 | +19.6 | −1.1 | −0.6 | 0.34 |
| 315 | 0.063 | +60.6 | −7.8 | −3.5 | 0.42 |
| 316 | 0.063 | +76.7 | −9.8 | −4.3 | 0.57 |
| 317 | 0.138 | +278.2 | −33.8 | +9.2 | 0.73 |
| 318 | 0.211 | +156.9 | −49.8 | −6.5 | 0.50 |
| 319 | 0.140 | +238.3 | −42.4 | −2.9 | 0.63 |
| 320 | 0.458 | +510.0 | −421.1 | +4.5 | 0.58 |
| 321 | 0.258 | +120.3 | −100.0 | −43.6 | 0.37 |
| 322 | 0.022 | +4.6 | −0.6 | −0.5 | 0.20 |
| 323 | 0.036 | −0.8 | −5.2 | −5.1 | 0.16 |

The other cases (W = 0, m = 100) give the same signs: ΔE₊ > 0 in 14 of 15 and ΔE₋ < 0 in 15 of 15 in every one.

## Against the prediction (W = 10, m = 1)

| E014 | measured | |
|---|---|---|
| wrong if ΔE₊ ≤ 0 in ≥ 2 seeds | 0 | holds |
| wrong if ΔE₋ > 0 in ≥ 2 seeds | 0 | holds |
| wrong if ΔE₊ − ΔE₋ below 19, 23, 204, 59, 147 in ≥ 3 | 0 (74, 106, 597, 144, 587) | holds |
| wrong if rank order of ΔE₊ − ΔE₋ below 0.6 | 1.0 (same order) | holds |
| ΔE₊ in its range | 5 of 5 | holds |
| ΔE₋ in its range | 3 of 5; 309 and 310 too large (−5.7, −7.3) | partly |
| g = 0.35 | 0.59, 0.69, 0.44, 0.37, 0.60 | inside 0.2–0.7, centre too low |
| P₊ 0.04–0.05, 0.05–0.06, 0.40–0.43, 0.11–0.14, 0.32–0.35 | 0.059, 0.061, 0.421, 0.169, 0.304 | only 311 inside |

- **Seeds 314–323.** E014 gives no numbers. Bar set from its formula after seeing the first five seeds but before these: signs
  in ≥ 8 of 10 (9 and 10), Spearman ≥ 0.6 (0.93), g in 0.2–0.7 (8 of 10; 317 and 323 outside). Median g over all 15 seeds: 0.50.
- **m = 100.** Signs 5 of 5 as predicted. ΔE₊ is 0.86 to 1.50 times its m = 1 value (predicted 0.3 to 1.5). ΔE₋ is more negative in
  4 of 5, not in 313 (−196 to −173).

## Added after seeing the data

**Why the recorded echo grows with resets.** The weighted parts P₊ΔE₊ and P₋ΔE₋ add up to S. Means over 15 seeds, kHz:

| W | m | +X part | −X part | sum S | share of −X part cancelled, median |
|---|---|---|---|---|---|
| 10 | 1 | +44 | −52 | −8 | 0.75 |
| 10 | 100 | +38 | −82 | −44 | 0.26 |
| 0 | 1 | +24 | −40 | −16 | 0.37 |
| 0 | 100 | +26 | −84 | −58 | 0.12 |

The −X part is larger at m = 100 in 14 of 15 seeds at W = 10 and 15 of 15 at W = 0; the +X part stays about the same. E014 cancels exactly
and takes S from data, so this growth is the part that still needs an explanation. The weaker cancellation at W = 0 goes with
the stronger echo there (E008).

**How far the locked oscillation reaches (the dispatcher's reading of the E008 figure). I agree.** The point at T is the central
extremum of an oscillation locked to the reset period. For the recorded curve at m = 100 it mostly falls to the level expected from
averaging 41 unrelated periods within about 4 to 10 μs, but in 318 (W = 10) it is still three times that level at 20–40 μs. In the +X
branch it is above that level at 20–40 μs in most seeds.

**Consequence for "background".** The 4–9 μs window contains locked signal, so it overstates the noise. E008's "318 does not exceed
twice its background at W = 10" is an effect of this: against the averaging level (12 kHz) its echo is 5.7 times. 319 at W = 0 stays
unresolved (1.8 times).

## Verdict

Supports E014. Excludes the same-echo-in-both-branches reading for L = 7.

## Caveats

- ΔE₊ and ΔE₋ are not independent: their weighted sum is S by linearity. With S small, one number is free per seed, the difference.
- The +X branch is rare in weak-tilt seeds (P₊ of 2 to 6 %), so its large echo carries little weight.
- In 309 ΔE₊ is below twice its 4–9 μs background, because the oscillation hardly decays there; it is 20 times its sem over periods.
- L = 7 only, one concentration, one disorder draw per seed. Only the last reset is resolved.
- Cost: about 15 min in all, 4 processes at most.

## Next

Tier A: which term makes the −X part grow with m. Compare ρ₋ at m = 1 and m = 100 in the same script, for example by
restarting from the m = 100 populations without their coherences.
