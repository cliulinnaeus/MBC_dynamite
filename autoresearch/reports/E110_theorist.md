# E110 (Theorist): prediction for E109, the fitted cooling ratio against the detached wait at L = 17

2026-12-26. Clock when the lines below were fixed: **16:01:22** (`date`); at that moment 0 files matching
`E109` or `E111` in `reports/`. I have not opened the results rows E109p or E111p, nor `results.tsv` or
`queue.md` since E106. Sources: the anchors in the task message, and the exact time course of E092 and
E101 as quoted in earlier task messages. Nothing computed beyond arithmetic on those numbers. Marks:
**derived**, **guess**, **post hoc**.

**The quantity, as the human set it.** R = T₋/T₊, each T from a fit of E_NV(t)/E_NV(0) to exp(−(t/T)^n) on
0 to 200 μs, seed-averaged curves. Nothing subtracted. To state a time course I use only measured R of the
same run family:

    f(t_w) = [R(0) − R(t_w)] / [R(0) − R(200 μs)],

with R(0) and R(200) the measured anchors. f is a way of writing R(t_w), not a baseline.

## 1. R(t_w) on resonance

**Expectation in one line (guess, scaled from the exact L = 13 course):** a smooth, monotonic fall, half
done at 5 to 11 μs at every W and every ω_c, nine tenths done by 25 μs at W = 0 and 5, with a slower last
fifth at W = 10.

| t_w (μs) | 0.39 | 0.78 | 1.56 | 3.125 | 6.25 | 12.5 | 25 | 50 |
|---|---|---|---|---|---|---|---|---|
| f, W = 0 and 5 | 0.00–0.08 | 0.02–0.12 | 0.07–0.22 | 0.17–0.38 | 0.35–0.60 | 0.58–0.85 | 0.82–1.0 | 0.93–1.05 |
| f, W = 10 | 0.00–0.08 | 0.02–0.12 | 0.07–0.22 | 0.17–0.38 | 0.33–0.58 | 0.52–0.78 | 0.70–0.92 | 0.82–1.0 |

The same in R at ω_c = 4.0 MHz (centre of each range):

| t_w (μs) | 0 (anchor) | 1.56 | 3.125 | 6.25 | 12.5 | 25 | 50 | 200 (anchor) |
|---|---|---|---|---|---|---|---|---|
| W = 0 | 2.94 | 2.87 | 2.81 | 2.72 | 2.61 | 2.52 | 2.49 | 2.48 |
| W = 5 | 2.62 | 2.52 | 2.43 | 2.29 | 2.13 | 2.00 | 1.94 | 1.93 |
| W = 10 | 8.2 | 7.6 | 7.0 | 6.2 | 5.3 | 4.6 | 4.2 | 3.8 |

At 3.0 and 5.0 MHz: the same f, applied to that frequency's anchors.

**Grounds.**
- E092, exact, L = 13: the fall is 0.29, 0.71 to 0.76, 0.91 to 0.95 done at 3, 10, 30 μs. That is close to
  1 − exp(−t/8 μs), with a slower end at W = 10 (nine tenths at 40 to 50 μs, E101).
- L = 17 has couplings 12/16 of L = 13's, and the half-time grew with size in E097 (2.9, 3.5, 5.6 μs at
  L = 9, 11, 13). I scale the time by 1.3 to 1.7: a time constant of 8 to 14 μs.
- The fit turns the mark into R through a steep curve (section 4), so f in R runs slightly ahead of the
  mark itself, by up to 0.07 at W = 10. Inside the ranges.

**Wrong-if lines.**
1. *Half time.* The wait at which f = 0.5 (interpolated on the grid) is between 5 and 11 μs, at each W and
   each ω_c. **Wrong if below 3 μs or above 16 μs** in any of the nine cases whose error allows the reading.
2. *No sub-2 μs loss.* f(1.56 μs) ≤ 0.25. **Wrong if above 0.35**: then the probe loses its mark as fast as
   the bare spectrum does (E092: within 1 μs), which the exact code does not show at L = 13.
3. *Nearly done by 50 μs.* f(50 μs) ≥ 0.82. **Wrong if below 0.70** at any W.
4. *Monotonic.* **Wrong if R at any wait exceeds R(0) by more than two errors,** or R rises between two
   neighbouring waits by more than two errors.
5. *No dependence on ω_c.* Half times at 3.0, 4.0, 5.0 MHz within a factor 1.5 of each other at fixed W.
   **Wrong if they differ by more than a factor 2 between 3.0 and 5.0.** (If the time were set by the
   NV's field-dependent shift b²/ω it would grow as ω_c, a factor 1.7. I do not expect it; I note the
   direction.)
6. *W.* Half time the same at W = 0, 5, 10 within a factor 1.5. The end is slower at W = 10: f(25 μs) at
   W = 10 below f(25 μs) at W = 0 by 0.05 to 0.25. **Wrong if the half times differ by more than a factor
   2.5 between W = 0 and 10, or if f(25) at W = 10 exceeds that at W = 0 by more than 0.10.**
7. *Against the exact L = 13 course.* The half time at L = 17 is longer than at L = 13 (5 to 6 μs), not
   shorter. **Wrong if below 4 μs at W = 0.**

**Where the lines may not be readable.** At W = 10 and at 5.0 MHz the anchors rest on fits whose T₋ is
longer than the window. If the jackknife error of R exceeds a quarter of R(0) − R(200) there, lines 1, 5
and 6 are void for those cases and I say so now.

## 2. The wings, ω_c ± 0.0375 MHz

R(200) on the wings may not exist, so within this run I compare centre and wings by

    g(t_w) = [R(0.39) − R(t_w)] / [R(0.39) − R(50)]     and     ρ(t_w) = R(wing) / R(centre).

**My line: in proportion.** g on the wings equals g at the centre within 0.15 at 3.125, 6.25 and 12.5 μs;
the wings never rise; ρ rises steadily toward 1 with the wait (most at W = 10, where the peak is tallest),
because the centre has more to lose.

- **Wrong if** R on a wing exceeds its 0.39 μs value by more than two errors at any later wait, or g on the
  wings differs from g at the centre by more than 0.25 at two of those three waits.
- Odds as I hold them: in proportion six in ten; centre first, wings later, a quarter; a rise on the wings
  one in seven.

**What each outcome would mean.**

| outcome | meaning |
|---|---|
| wings fall in proportion | The burned line is narrower than the NV's own line (burn window 0.005 MHz against a probe peak of ±0.04) and stays where it is. The loss is dephasing of coherence at fixed frequency. Local structure with fixed transition frequencies. |
| wings rise at intermediate waits, centre falls | Spectral diffusion: the burned transitions move by 0.02 to 0.04 MHz within 3 to 25 μs because their neighbours flip. The hole broadens before it settles; its area is kept while its height falls. Then "share kept" at the centre understates what survives. |
| centre falls first, wings later | The part lost first is the most frequency-selective part: the phase-matched (echo-like) piece tied to the field of all spins, which exists only on resonance. A many-spin coherence goes first, a broader plain hole after. |
| wings fall first | The wings were coherence to a larger share than the centre: the centre is the population core. |

## 3. Form in time

- **Expected (guess):** close to a single exponential at W = 0 and 5; two scales at W = 10, about four
  fifths with the fast time and one fifth with a time of 40 to 80 μs (equivalently a stretched form with
  exponent 0.6 to 0.8). Not a power law. Not Gaussian: the exact course at L = 13 is already linear in t at
  3 μs.
- **The number that tells them apart on this grid:**

      q = ln[1 − f(25 μs)] / ln[1 − f(6.25 μs)].

  | form | q |
  |---|---|
  | single exponential | 4 |
  | stretched, exponent β | 4^β (β = 0.6: 2.3) |
  | power law or logarithm | 1.5 to 2.5 |
  | Gaussian | 16 |

- **My line:** q between 3 and 4.5 at W = 0 and 5, between 2 and 3.3 at W = 10. **Wrong if** q exceeds 6 at
  any W (a sharp time scale) or is below 1.8 at W = 0 (a power law).
- Early times: f(1.56)/f(0.78) between 1.6 and 2.6 (linear onset; 4 would be a quadratic onset). I expect
  the errors there to be too large to read it.

## 4. What the fitted ratio can and cannot show

**Arithmetic on the anchors (post hoc).** At 4.0 MHz the fitted R is close to a power of the fit-free tail
ratio of the same curves: 1.716² = 2.94 and 1.586² = 2.52 against R = 2.94 and 2.50 at W = 0; the powers
that match the zero-wait values are 2.0, 2.4 and 4.9 at W = 0, 5, 10, and they then give 2.04 and 4.4 at
100 μs against 1.99 and 4.0 found. So the fit amplifies, by a power that grows with W.

**Can show.**
- The shape and the time scale of the fall, the order of the W in time, the dependence on ω_c, centre
  against wings. All of section 1 to 3 survive any monotonic map.
- It is nearly free of the echo at t = T: the spike sits on the last of 101 fitted points. In that respect
  the fit is the better number than the tail ratio, whose end point is the spike.

**Cannot show.**
- **A share that can be compared across W.** The same fractional loss of the mark is a different
  fractional loss of R at W = 0 and at W = 10, because the power differs. "R falls from 8.2 to 3.8 at
  W = 10 and from 2.9 to 2.5 at W = 0" does not mean W = 10 loses more.
- Anything where T₋ is longer than the window (W = 10, and 5.0 MHz): there R is an extrapolation, and T
  and n trade against each other. Reporting the pair (T, n) for both signs next to R would show it.
- The plateau: the curve drops fast in the first 2 μs and then decays slowly; a stretched exponential has
  no plateau and puts part of that drop into T and n (E041).

**A second directly measured quantity I would report next to the fit (the human decides).**

- **The probe curves themselves at one fixed time off the echo: x₋(100 μs) and x₊(100 μs), on resonance,
  per W and t_w.** Nothing subtracted, nothing fitted.
- Why: each is **linear in the bath state** (derived, E091 section 0). It is the only kind of number in
  this run for which "the part carried by populations" is exact and for which contributions add; R and the
  tail ratio are ratios of rates and do not (E098). Its jackknife error is simple. 100 μs is clear of the
  first 4 μs and of the echo at 200 μs.
- My line for it: x₋(100) falls and x₊(100) rises with the wait, both with the half time of section 1
  within a factor 1.5; x₋ carries at least two thirds of the change of x₋ − x₊.
- A check that costs nothing: refit with the last point (200 μs) left out. R should move by less than its
  error except in seeds 313 and 316 (E107).

## Limits

- The time course is scaled from one exact size (L = 13) read through a matched window; off the match the
  course at L = 13 is known only through its 90 % time.
- My record on this number: five mechanisms or lines withdrawn in three days (E096, E099, E102, E106).
  The lines here are extrapolations of a measured curve, not consequences of a mechanism, and I hold them
  for that reason more firmly than the mechanisms.
