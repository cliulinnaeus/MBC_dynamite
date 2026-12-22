# E089 (Theorist): prediction for the hole-relaxation run E088, filed before any of its data exists

2026-12-22. Pen and paper. Grounds: K15 (`E037_density_matrix.md`), E062, E063 (rows in `results.tsv`), E041
(tail ratio), E038 (band), E075 (errors). Nothing computed, no file of the new run opened (none exists).
The run is the human's decision; this note does not argue for or against it.

**The run, as told to me.** L = 17, seeds 309 to 318, W = 0, 5, 10, 50 initial states per seed. One cooling
cycle at ω_c = 4.0, 3.0 and 5.0 MHz. Then the NV–P1 interaction is 0 for t_w = 100 and 200 μs, the NV is
not reset before or during the wait. Then the interaction is back on, the NV is reset, and (i) the ±X probe
is scanned over the probe frequency ω_d, (ii) the P1 spectrum S(t_w) is computed from the waited state.
Zero wait: the detect and autocorrelation data on disk.

**Words.** R(±w) = band sum of S(t_w) over band sum of S₀ in ±w ± 0.10 MHz (E038). *Narrow mark* at ±ω_c:
n₋ = R(−ω_c) minus the mean of R at the two control windows 1 MHz to either side, n₊ the same at +ω_c;
X = (n₊ − n₋)/ω_c is the statistic of E036/E075. *Broad tilt*: the odd part of R outside the band, read at
the control windows. P(t_w) = ΣX(t_w)/ΣX(0) over the weakly coupled five (309, 310, 312, 315, 317).
Tail ratio κ₊/κ₋ and its contrast K (on resonance over the median off resonance) as E041.
*Population* = the part of the bath state diagonal in the eigenbasis of the P1 Hamiltonian H_B;
*coherence* = the rest.

## 0. What is derived and what is a guess

- **Derived, exact at any size and W.** With the interaction off the bath evolves under H_B alone. Its
  populations in the eigenbasis of H_B are constant, so X(t_w) = X_pop + X_coh(t_w) and the bath energy is
  constant. Nothing refills. Whatever changes between zero wait and 100 μs is dephasing of coherence.
- **From exact small sizes (K15, L ≤ 14).** The coherence part is half to two thirds of X(0), at W = 0 and
  10 alike, sits between levels more than ten burn windows apart, and is gone by 20 μs. The part that could
  still move after 20 μs (coherence inside the burn window) is at most 0.08 of X(0) at W = 0 and 0.02 at
  W = 10.
- **A guess: the share at L = 17.** Two trends pull against each other. At a fixed burn of 200 μs the
  pooled share falls with size (W = 10: 0.43, 0.35, 0.28, 0.28 at L = 11 to 14). The far coherence needs
  strong NV–P1 coupling (E063: its share falls from 0.52–0.62 to at most 0.11 when the couplings are cut
  by 8), and at L = 17 the couplings are 11/16 to 13/16 of those at L = 12 to 14, which raises the
  population share. I take 0.4, range 0.25 to 0.6. Illustration grade.
- **A guess: the probe reads the same share.** Section 2.

## 1. The lines

One set of lines covers the three cooling frequencies; the last block says what differs between them.
"Error" is the run's own bootstrap error. Unless said, a line is for both t_w.

### Spectrum

| # | number | W = 10 | W = 5 | W = 0 | wrong if |
|---|---|---|---|---|---|
| S1 | P(t_w), weak five pooled | 0.25 to 0.6 | 0.25 to 0.6 | not readable (section 3) | P ≥ 0.8, or P < 0.15, at W = 5 or 10 |
| S2 | n₋(t_w)/n₋(0) and n₊(t_w)/n₊(0), weak five pooled | each 0.25 to 0.6 | each 0.25 to 0.6 | not readable | the two differ by more than 0.3 and 3 errors (one side keeps the mark, the other loses it) |
| S3 | the mark stays where it was | dip at −ω_c, peak at +ω_c, inside the ±0.10 band | same | — | the dip or the peak moves out of the band, or changes sign |
| S4 | P(100) − P(200) | 0 within error; expected size below 0.05 | same | — | \|P(100) − P(200)\| > 0.15 and > 3 errors |
| S5 | P at W = 10 minus P at W = 5 | 0 within 0.25 | | | differ by more than 0.25 and 3 errors |
| S6 | broad tilt, mean of A at the two control windows, ten seeds pooled, relative to zero wait | 0.85 to 1.1 | 0.85 to 1.1 | 0.8 to 1.1 | below 0.7 at any W, or 100 and 200 μs differ by more than 0.15 and 3 errors |

- **S2, ground.** For the population part the dip and the peak are the two ends of the same burned
  transitions, so they should fall by the same factor. Not exact: a level can be the upper end of one
  transition and the lower end of another. Illustration grade.
- **S6, why the tilt stays.** The first moment of the odd part of the bath spectrum is the expectation of a
  flip-flop energy weighted by the squared difference of the couplings to the NV (double commutator of B
  with H_B). To first order in the inverse temperature it measures the energy the cycle took, and that
  energy is conserved exactly with the interaction off. It can change in two ways only: its coherence part
  dephases, and energy taken near the NV spreads to P1 far away, which the NV weights less. The cycle is
  200 μs long, so most of that spreading has happened before the wait starts. I allow a fall of up to
  15 % (20 % at W = 0, where energy moves). A tilt that grows is not expected.

### Probe: the tail ratio against probe frequency

Zero-wait values from E041 (cooling at 4.0, mean of the 8 seeds with a defined tail): on resonance 2.02 /
1.62 / 1.62 at W = 0 / 5 / 10, off resonance (3.5, 4.5) 1.97, 1.66 / 1.31, 1.29 / 1.10, 1.09. Contrast K
at W = 10: 1.35 to 1.57 in the weak five.

| # | number | W = 10 | W = 5 | W = 0 | wrong if |
|---|---|---|---|---|---|
| T1 | the peak at ω_d = ω_c survives | yes, sharp, at ω_c | yes, weak | no peak before, none after | W = 10: no peak (pooled ln K of the weak five within 2 errors of 0); or a peak at W = 0 where there was none |
| T2 | height: ln K(t_w)/ln K(0), weak five pooled | 0.25 to 0.6 (K from about 1.47 to 1.10–1.26) | 0.25 to 0.6 (K from about 1.25 to 1.06–1.14); readable pooled only | — | W = 10: ratio ≥ 0.85, or ≤ 0.1 |
| T3 | probe against spectrum: [ln K(t_w)/ln K(0)] / P(t_w) | 1 within 0.35 | not readable | — | W = 10: outside 0.5 to 1.6 by 3 errors |
| T4 | off-resonance level of κ₊/κ₋ (median over \|ω_d − ω_c\| ≥ 0.06 MHz), relative to zero wait, in ln | 0 within 0.1 | 0 within 0.1 | 0 within 0.2 (without 313, 316) | moves toward 1 by more than half of its zero-wait excess, at any W |
| T5 | position and width of the peak | at ω_c within one grid step, no wider than at zero wait by more than one step | same | — | the peak moves or doubles its width |
| T6 | 100 against 200 μs, in K and in the off-resonance level | no difference within error | same | same | \|Δ ln K\| > 3 errors at W = 10 |
| T7 | plateau ratio c₋/c₊ of the strongly coupled seeds (311, 313, 314, 316, 318), on = off resonance | flat in ω_d as before; excess over 1 keeps at least two thirds of its zero-wait size | same | same | a resonance appears in the plateau (on − off > 0.03); or the excess falls below half (guess, even odds only on the size) |

- **T4, ground.** The off-resonance tail ratio is the broad tilt read by the NV, e^{βω} in the simplest
  reading, and the broad tilt stays (S6). At W = 0 the level is large (about 1.7 to 2.0) and noisy (E041:
  errors 0.02 to 0.37).
- **The fitted T₋/T₊: no line.** E083: most fits are extrapolations. One statement survives that: wherever
  the fit is usable at zero wait and after the wait, the fitted contrast should move in the same direction
  as K. I do not give a size.

### What differs between ω_c = 3.0, 4.0 and 5.0

- All lines above hold at each ω_c with the mark at ∓ω_c of that run (E038: the five follow ω_c at nine
  frequencies).
- **Order of the shares, illustration grade:** P(3.0) ≤ P(4.0) ≤ P(5.0), central 0.3, 0.4, 0.5. Ground: the
  far coherence comes from the coupling being strong against the drive (E063), and b/ω is larger at 3.0.
  Wrong if P(3.0) exceeds P(5.0) by more than 0.25 and 3 errors at W = 10.
- At 5.0 the S₀ weight in the band is smallest (312 at W = 10: 0.01 to 0.02 % of the total), so the error
  there is the largest; a seed can drop out as unmeasurable by the E038 rule.
- The broad tilt is ordered with ω_c at zero wait (E027) and keeps that order after the wait.

## 2. Population and coherence at L = 17, and 100 against 200 μs

- **Share that stays for ever with the interaction off:** 0.4 of the zero-wait narrow mark, range 0.25 to
  0.6, the same at W = 5 and 10 within 0.25. **Share that is coherence:** the rest, 0.4 to 0.75, gone before
  20 μs, so gone five to ten times over by the first waiting time of this run.
- **100 against 200 μs: no difference.** Both times are far behind the fast drop, and the only part that
  can move between them is coherence between levels closer than about 1/t_w = 5 to 10 kHz, at most 0.08 of
  X(0) at small sizes. **What would refute it:** |P(100) − P(200)| > 0.15 and > 3 errors at W = 5 or 10
  (S4), or the same in ln K (T6). A fall from 100 to 200 would mean a slow coherence I have not counted (or
  an interaction that is not zero in the wait: the bath energy must be constant to rounding, a check the
  run gives for free). A rise would mean partial recurrence, which I do not expect at 65 536 bath levels.
- **This run cannot say when the coherence went.** It samples 100 and 200 μs; K15 puts the loss before
  20 μs. The run measures the share, not a lifetime.
- **Does the probe read the same share? A guess, two to one.** At zero wait the probe's peak agrees with the
  spectral mark with its coherence part in it (309, W = 10: ln K = 0.45, D·ω = 0.35 to 0.45). With the NV
  attached the mark is stationary (K15, protocol C), so it lives in the basis the bath has with the NV
  attached. The wait projects it on the bare basis; the probe projects it back. If the mark is the same
  operator that the probe reads (to second order it is: the cycle and the probe couple through the same B
  at the same frequency), both projections lose the same fraction. Hence T3.
- **The other reading, one in three:** the reattached NV dresses the bare populations again and the probe
  finds the mark nearly whole, while the bare spectrum has lost half. See section 4.

## 3. What can be read at W = 0

- **Cannot be read:** S1, S2, S4, S5 at W = 0. ΣX(0) of the weak five is 0.121 ± 0.033 and only 309 and
  310 carry it; E075 gives an error of 0.28 to 0.34 on P at 50 states, as wide as my range. T1 to T3 at
  W = 0 have nothing to read: there is no peak at zero wait (K < 1.25, z ≤ 1.3).
- **Can be read:** S6 (the broad tilt, pooled over ten seeds, is the large signal at W = 0), T4 (the
  off-resonance level, without 313 and 316), T7 (the plateau ratio, known to 0.007), and the 100 against
  200 μs comparison of these three.
- **So at W = 0 the run tests conservation of the broad part and nothing about the narrow mark.** A
  comparison of the narrow share between W = 0 and W = 10 is not in this run at 50 states.

## 4. The outcome that would surprise me most

**At W = 10 the probe's peak is as high after the wait as at zero wait (T2 ratio ≥ 0.85) while the spectral
mark has fallen to below 0.6 (S1 as predicted).**

- What it would mean: the cooling ratio does not read the bare populations of the bath. The mark the NV
  reads is re-formed when the NV is attached again, so it is a property of the bath dressed by the NV, and
  the bare spectrum after a decoupled wait understates it. "Hole relaxation with the interaction off"
  could then not be followed in S(ω), only in the probe, and sentence 3 of the headline (the spectral ratio
  gives the probe's peak height) would hold at zero wait only.
- The mirror case, less surprising: P ≥ 0.8 (S1 wrong). Then at L = 17 the mark is population, K15 does not
  carry over from L ≤ 14, and the weak-coupling trend of E063 wins over the size trend.

## 5. Per seed

- **309, 310, 312, 315, 317 (weakly coupled).** They carry every narrow line. At W = 10 a single seed has
  X(0) = 0.08 to 0.14 ± 0.011 to 0.016, so its own share is known to about 0.12 to 0.2: 309, 310 and 312
  can be read alone, 315 and 317 barely. Per-seed shares at L = 13 ran from 0.19 (312) to 0.94 (315). Guess,
  weak: the same order at L = 17, share of 315 above share of 312. No wrong-if; I would not be surprised
  either way.
- **313, 316 (nearest P1 at 8.1 and 5.9 MHz).** No narrow mark at zero wait and none after: X within 2
  errors of 0 at every W and t_w. The tail ratio stays undefined (κ₋ ≤ 0 comes from the tilt of the NV by
  the couplings, which the wait does not change). Broad tilt as S6, plateau ratio as T7. Wrong if a narrow
  mark appears above 3 errors, or κ₋ turns clearly positive with a peak at ω_c.
- **318 (3.1 MHz).** At zero wait it has a tail peak as high as the five (K = 1.45 at W = 10) without a
  spectral mark. Guess: its peak falls as theirs (T2). If it stays whole while theirs falls, its peak is
  not a mark of the bath that the bare spectrum sees but belongs to the NV and its strongly coupled P1.
- **311, 314.** K = 1.29 and 1.24 at W = 10 (z about 3). After a fall to 0.4 nothing is left to read. No
  line beyond T4 and T7.

## Limits

- Every number for L = 17 here is an extrapolation from L ≤ 14 or a guess, and is marked so. The exact
  statements are two: populations and energy of the bath are constant in the wait.
- K15's statistic X was read at one cooling frequency (4.0) and with controls at 3.0 and 5.0. For runs
  cooled at 3.0 and 5.0 the controls are other windows; the lines assume windows 1 MHz to either side.
- T3 rests on a second-order argument, and E063 showed that the burn is not second order at these
  couplings. That is why I hold it at two to one only.
- My record on this topic: the three readings of E036 failed (E062), and my guess on the far coherences at
  T = 20 μs failed (E063b).
