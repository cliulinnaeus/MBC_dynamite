# E003 · density matrix · free tail after the resets stop (L = 7)

Date 2026-12-16. Tier A: local build, no source change, new data directories only.

## Answer

- **Clock 1 (echo train): short.** The sharp echo is seen at t = T, weakly at 2T, and is lost in the background
  from 3T–4T on. Fitted ratio per period r ≈ 0.2–0.4 for m ≥ 100: the bath forgets the reset period in about one
  period (e-folding T/ln(1/r) ≈ 130–240 μs).
- **No W dependence of r is resolved.** The point estimates go against P-a2 (r is larger at W = 0 than at W = 10).
- **Clock 2 (refill): none at L = 7.** The NV stays colder than the control by the same amount over 50 periods, in
  every seed, at every W and m. Late minus early is below 0.3 kHz in the mean, on a level of 100–220 kHz.

## Question and prediction

Obsidian Q2 and the Theorist's O3. Prediction on file before the run: `E001_theorist.md`, part (a), P-a1 to P-a5.

## Method

A dense cycle that runs past T is a continuation without reset. The dense recording of cycle m + 1 is therefore the
free evolution after m resets, drive on at the same Ω = 2√2.

| set | content | used for |
|---|---|---|
| `data/echo_Tscan_L7_tail10/` | 21 periods T = 120…280 μs (step 8), 5 seeds, W = 0/5/10, m = 0/10/100/1000, tail 10T + 12 μs, 0.2 μs (315 chains) | echo train |
| `data/echo_Tscan_L7_tail50_dt02/` | T = 200 μs, same seeds, W, m, tail 50T, 0.2 μs (15 chains) | refill, raw figure |
| `data/echo_Tscan_L7_tail50/` | same at 1 μs | **not used**, see Caveats |

- Produced by `scripts/run_period_scan.sh`; analysis `tools/autoresearch_E003.py`, both in `MBC_density_matrix`.
- **Departure from the task:** it asked for T = 200 only. At L = 7 a single period cannot show the echo (the bath's
  own oscillation is larger), so the train is read with the period average used for D1–D3. T = 200 is one of the 21.
- **Added after seeing the data:** the m = 0 control scatters at kT as much as the later echoes do, and the same
  scatter reappears at m ≥ 10. So next to the raw S_k I give S_k(m) − S_k(0), taken chain by chain. This was not in
  the prediction; both are shown everywhere.
- r: least-squares geometric fit to the seed mean, k = 1–10. Brackets: 68 % bootstrap over the 5 seeds.
- D_m: means over each period, ±5 μs around kT left out.

## Figures

| file | shows |
|---|---|
| `figures/E003_tail_raw.png` | raw NV energy over 50T, m = 0/10/100/1000 × W, every seed and mean, kT marked |
| `figures/E003_echo_train.png` | S_k against k, every seed, mean, median, control-subtracted mean, predicted envelope, background band; bottom row: the profiles at k = 1, 2, 3 |
| `figures/E003_refill.png` | D_m per period against time, every seed and mean, early and late windows shaded |

## Results: echo train (sharp, kHz)

Raw values. "Background" is the rms of the seed mean 4–9 μs away from kT.

| W | m | k | 309 | 310 | 311 | 312 | 313 | mean ± sem | median | background |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | 100 | 1 | −5.4 | −8.3 | −157.3 | −49.9 | −63.2 | −56.8 ± 27.5 | −49.9 | 7.3 |
| 10 | 100 | 2 | −4.3 | +0.9 | −72.1 | −16.7 | +0.4 | −18.3 ± 13.8 | −4.3 | 5.5 |
| 10 | 100 | 3 | +5.8 | −3.4 | −15.1 | −23.2 | −17.6 | −10.7 ± 5.2 | −15.1 | 9.6 |
| 10 | 1000 | 1 | −8.2 | −11.0 | −175.1 | −48.3 | −77.7 | −64.1 ± 30.6 | −48.3 | 8.5 |
| 10 | 1000 | 2 | −5.2 | −0.3 | −81.8 | −20.5 | +0.4 | −21.5 ± 15.5 | −5.2 | 6.3 |
| 10 | 1000 | 3 | +4.7 | −1.0 | −14.2 | −23.3 | −15.0 | −9.8 ± 5.1 | −14.2 | 11.0 |
| 0 | 100 | 1 | −14.4 | −25.0 | −85.8 | −44.9 | −138.2 | −61.7 ± 22.7 | −44.9 | 10.2 |
| 0 | 100 | 2 | +7.1 | −2.7 | −26.9 | −14.1 | −67.8 | −20.9 ± 13.0 | −14.1 | 9.0 |
| 0 | 100 | 3 | −12.6 | −4.1 | −23.8 | −28.1 | −62.2 | −26.1 ± 9.9 | −23.8 | 12.8 |
| 0 | 1000 | 1 | −13.9 | −28.9 | −85.8 | −47.3 | −133.4 | −61.9 ± 21.6 | −47.3 | 10.1 |
| 0 | 1000 | 2 | +12.5 | −3.4 | −27.4 | −12.1 | −71.9 | −20.5 ± 14.4 | −12.1 | 9.7 |
| 0 | 1000 | 3 | −15.2 | −4.7 | −25.9 | −25.4 | −60.4 | −26.3 ± 9.4 | −25.4 | 11.1 |

Control subtracted, S_k(m) − S_k(0):

| W | m | k = 1 | k = 2 | k = 3 | k = 4 |
|---|---|---|---|---|---|
| 10 | 10 | −32.2 ± 12.2 (med −42.1) | −5.0 ± 1.6 (−3.2) | −4.0 ± 3.6 (−0.6) | +1.1 ± 4.0 (−1.0) |
| 10 | 100 | −51.9 ± 21.9 (−56.6) | −15.0 ± 5.7 (−15.1) | −6.8 ± 6.1 (−0.8) | −2.0 ± 9.1 (−2.4) |
| 10 | 1000 | −59.1 ± 24.6 (−62.2) | −18.2 ± 7.2 (−15.2) | −5.9 ± 6.0 (−1.9) | −5.6 ± 14.3 (−2.7) |
| 5 | 100 | −61.2 ± 24.3 (−47.2) | −13.5 ± 6.3 (−7.4) | −2.0 ± 2.8 (−0.9) | −9.2 ± 5.4 (−3.1) |
| 5 | 1000 | −69.0 ± 28.4 (−53.1) | −14.0 ± 9.5 (−1.3) | −2.8 ± 2.6 (−4.1) | −11.8 ± 7.4 (−8.0) |
| 0 | 100 | −73.2 ± 26.5 (−54.0) | −25.7 ± 13.8 (−18.8) | −17.5 ± 8.0 (−9.4) | −6.4 ± 8.6 (+0.1) |
| 0 | 1000 | −73.4 ± 25.5 (−56.4) | −25.2 ± 15.1 (−16.8) | −17.7 ± 7.7 (−7.7) | −3.4 ± 8.1 (−4.1) |

At W = 10 and k = 2 the subtraction turns 3 or 4 negative seeds of 5 into 5 of 5 (m = 100 and 1000).

Ratio r:

| m | W | raw | control subtracted |
|---|---|---|---|
| 10 | 0 / 5 / 10 | 0.38 / 0.42 / 0.25 | 0.33 / 0.20 / 0.18 |
| 100 | 0 | 0.46 [0.34, 0.52] | 0.43 [0.30, 0.50] |
| 100 | 5 | 0.41 [0.35, 0.46] | 0.23 [0.19, 0.27] |
| 100 | 10 | 0.32 [0.28, 0.39] | 0.30 [0.23, 0.49] |
| 1000 | 0 | 0.43 [0.30, 0.49] | 0.40 [0.28, 0.46] |
| 1000 | 5 | 0.39 [0.31, 0.48] | 0.22 [0.14, 0.31] |
| 1000 | 10 | 0.33 [0.28, 0.40] | 0.30 [0.25, 0.47] |

The fit is carried by seeds 311 and 313, as in D2: leaving out 311 moves r(W = 10) from 0.30 to 0.47–0.49.

## Results: refill (NV energy, T = 200, kHz)

| W | m | 309 | 310 | 311 | 312 | 313 | late mean | late median | late − early, mean ± sem |
|---|---|---|---|---|---|---|---|---|---|
| 10 | 10 | −56.6 | −31.2 | −83.3 | −161.0 | −185.4 | −103.5 | −83.3 | +0.26 ± 0.17 |
| 10 | 100 | −88.2 | −35.0 | −104.0 | −231.7 | −340.8 | −159.9 | −104.0 | +0.19 ± 0.19 |
| 10 | 1000 | −108.0 | −40.3 | −105.8 | −262.5 | −344.5 | −172.2 | −108.0 | −0.16 ± 0.24 |
| 5 | 1000 | −65.8 | −131.2 | −199.7 | −268.4 | −426.9 | −218.4 | −199.7 | +0.29 ± 0.48 |
| 0 | 1000 | −112.5 | −41.4 | −162.3 | −188.3 | −249.4 | −150.8 | −162.3 | −0.24 ± 0.45 |

Per-seed columns are the late window [40T, 50T]; early is [2T, 5T]. The level depends on the seed by up to 10×; its
constancy does not. Seeds 309 and 312 show regular beats of up to ±20 kHz, with no trend.

## Against the predictions

| | prediction | outcome |
|---|---|---|
| P-a1 | r = 0.45 ± 0.10 (W = 10, m ≥ 100), same sign, S₃ ≈ −11 | Negative sign at k = 1, 2: yes. r = 0.30–0.33, below the predicted centre, interval overlaps. S₃ = −10 raw, −6 ± 6 subtracted: agrees in size, but is **not resolved** (background 10). |
| P-a1 | nothing above 3 kHz for k ≥ 6 | **Not testable**: background is 4–15 kHz. No negative train is visible there. |
| P-a1, m = 10 | r ≈ 0.25 | 0.25 raw, 0.18 subtracted: agrees. |
| P-a2 | r(W = 0) ≤ 0.7 r(W = 10) | **Not supported.** r(0) − r(10) = +0.13 [−0.06, +0.19] (m = 100), +0.10 [−0.08, +0.16] (m = 1000). The predicted inequality holds in 7–9 % of bootstrap samples. |
| P-a3 | broad part at k ≥ 2 never beyond −4 | Holds: most negative mean −3.7 ± 0.6 (W = 5, m = 100, k = 2). |
| P-a4 | D_m < 0 throughout, late ≥ 0.8 of maximum | Holds: negative in every window of all 45 chains; late/max median 0.96–0.99, lowest single seed 0.80 (beats of seed 309). |
| P-a5 | no common sign, change below 2 sem | Size holds for every term (largest 1.7 sem, onsite, W = 10, m = 1000: +0.6 ± 0.4). The "at most 3 of 5" sign count is 4 of 5 in several rows, at 0.0–0.4 kHz. |

"Wrong if" conditions that are met **by the letter**:

- r(W = 0) ≥ r(W = 10): met by the point estimates, not resolved.
- S₃ ≥ 0.8 S₂: met in the raw W = 0 means (1.25, 1.29), not after subtracting the control (0.68, 0.70). The control
  itself reads −8.6 at k = 3.
- Echo above 10 kHz at k ≥ 6: raw means reach +15.5 (W = 0, k = 9) and +15.4 (W = 10, k = 8). Both are **positive**; the
  first is in the control (+17.4), the second equals its background (14.9). I do not count them as echoes.

The refill and redistribution conditions are not met anywhere.

**Seen, not predicted:** at W = 0 and m ≥ 100 the broad part is gone at k = 1 but reads −2 to −3 kHz at k = 4 and 5, 5 of
5 seeds (control −1.2 and −0.3). Background 0.7–0.9. It is one pattern among 90 values looked at; treat it as a hint.
At W = 5 and 10, m = 100, the broad part at 2T (−3.7 ± 0.6, −3.6 ± 1.0; 5 of 5 seeds) is nearly as large as at T
(−3.1, −4.7), so it does not follow the r of the sharp part.

## Verdict

P-a3 and P-a4 supported. P-a1 supported in sign and rough size, r on the low side. P-a2 contradicted in direction,
inconclusive in size. P-a5 supported in size.

As the Theorist wrote beforehand, no refill at L = 7 is what a closed six-spin bath must give and says nothing about L = 17.

## Caveats

- **1 μs sampling is not enough for window means.** It aliases the NV oscillation and shifted single windows by up to
  22 kHz. With it, seed 311 showed a slow drift of 3–5 kHz that vanishes at 0.2 μs. The `E003_refill.png` and
  `E003_tail_raw.png` of 17:03 came from that set and are replaced. The same trap can affect window means of any
  dynamite run with dt ≥ 1 μs.
- Five seeds, two of which carry the sharp train. 21 periods leave a background of 5–15 kHz; k ≥ 3 needs more periods.
- Budget: about 42 min of run time in total (19 min before the crash at 8 processes, then 18 and 4 min at 4), **over
  the 30 min of tier A**, under the 60 min stop. The last 4 min replaced the aliased set.

## Not done

The Theorist's extra reset at 50T plus one more cycle. All cycles of a run share one length T and a run cannot start
from a saved state, so it needs a source change (tier B): either a per-cycle length or a start-from-state option.

## X1 bookkeeping

- **6 against 7 observables:** the P1–P1 energy is the sum of P1–P1 ZZ and flip-flop. It is compared too, but left out
  of the count because it is not independent.
- **3125 against 3150 points:** 5 × 5 × 6 × 21 = 3150. The NV–P1 energy at t = 0 of each cycle is zero in every
  trajectory, so its sem is 0 and z is undefined: 5 × 5 = 25 points. They are checked separately and match to
  4.7e-16 MHz.
- Wording for X1: "7 energy observables, 6 of them independent; 3125 z-scores plus 25 exact zeros."

## Next

Tier A, about 12 min at 4 processes: the 20 intermediate periods (T = 124…276) for W = 0 and 10, m = 0 and 100 only.
That lowers the background by about √2 and tests r(W = 0) against r(W = 10). E008 (more seeds) helps more if only one
can be run, because the seed spread dominates the error.
