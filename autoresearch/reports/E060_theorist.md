# E060 (Theorist): the headline after the sweep, the open contradictions, and one proposal for the next cluster run

2026-12-18. Reading and judgement; no new numerics. Written for the human who decides. It replaces E051
(2026-12-17). No run is started by this note and it is not a plan.

**Words used.** The system is one NV driven at the cooling frequency ω_c (4.0 MHz unless said) and 16 P1
spins (L = 17), with onsite disorder W = 0, 5 or 10. A *cycle* is 200 μs of evolution followed by a reset of
the NV. A *seed* is one placement of the P1 (309 to 318 carry most of the data). The *probe* is the NV
itself after the cycle, started at +X and at −X; its *tail ratio* is the ratio of the two slow decay rates,
1 if the bath has no preference. The *bare spectrum* is the spectrum of the field the P1 put on the NV,
computed with the NV removed. A seed is *tilted* when that field is large against ω_c. The *weak five* are
seeds 309, 310, 312, 315, 317. L = 7 means the exact density-matrix runs with 6 P1.

**Marks.** *keep* = the prediction or the rule was on file before the data, or exact numerics. *baseline* =
measured, not blind, or it held only weakly. *post hoc* = found after looking. *hypothesis* = a mechanism
nobody has tested. Ids (K…, N…, E…) point to `autoresearch/findings.md` and `results.tsv`.

## The three sentences that matter most

1. **After one cycle the mark is at the frequency the NV was driven at, and disorder decides whether
   anything else changes** (keep, now at three cooling frequencies blind and nine not blind).
2. **Nothing is known about more than two cycles at L = 17.** The existing chains are void from cycle 3 on,
   and the L = 7 results say that each further reset also erases part of what the earlier ones wrote.
3. **My proposal for the one run: a chain of ten cycles with independent reset draws, recording the energy
   taken in every cycle and the outcome of every reset per trajectory.** Hold the lifetime run until the
   exact small-size computation (E037) reports. Drop the four-seed test.

## 1. The headline, ten sentences

1. One reset cycle leaves a mark that the NV can read back: probed at the cooling frequency, the tail ratio
   has a sharp peak there, in 138 of 150 seeds at W = 10, and the peak moves with ω_c when the cooling is
   done at 3.0, 4.0 or 5.0 MHz. **(K9, K13: keep. Cooled and probed at the same frequency it is 1.4 to 2.3
   from 1 to 8 MHz at every W: K9 step g, baseline.)**
2. Disorder does not make the peak; it removes what is around it: away from ω_c the tail ratio is 1.3 to
   1.5 at W = 0, 1.12 to 1.20 at W = 5 and 1.03 to 1.10 at W = 10, and this is in the state the probe meets,
   not built by the probe. **(K9 with E052: keep.)**
3. At W = 5 and 10 the height of the peak is the ratio of the bare spectra at +ω_c and −ω_c, with nothing
   fitted: within 5 to 16 % in the median at two cooling frequencies where nobody had looked. **(K13: keep,
   for the median over seeds. Seed by seed the two do not rank together: K9 step g, baseline.)**
4. At W = 0 the probe exceeds that spectral ratio by 19 to 49 %. **(K13: keep as a number. Not
   explained.)**
5. In the bare spectrum the mark is narrow and sits at ω_c in five of ten seeds at W = 10, at every
   cooling frequency from 1 to 8 MHz, and there is a hole only where the NV was driven. **(K12: keep.)**
6. In two of the other five seeds the mark is there too, but at the NV's own splitting in the field of its
   strongest neighbour, 0.4 to 3 MHz above ω_c, and it moves with ω_c as that splitting does. **(K14: keep
   for r314 and r318 at W = 10, fails for r311. Summed over the predicted band it is positive in 311 and
   314 by sign only: E058, baseline.)**
7. What separates the five from the others is not the mean tilt of the NV. A count from the couplings
   does separate them: the share of bath configurations that leave almost no field on the NV. **(Mean
   tilt: K12, keep, it was a failed prediction. The count: E056, post hoc, and its own check of the line
   shape failed.)**
8. This is not a colder bath: in one cycle the bath gives up 1.04, 1.04 and 0.48 MHz at W = 0, 5, 10;
   at W = 0 that is, as a temperature, a tail ratio of 1.03 to 1.08 at 4 MHz against 1.3 to 1.5
   measured, and the bonds next to the NV do not carry enough of it to pay locally either (1.18). **(K3 with
   F10 step h and E053: keep for the bookkeeping, baseline for the terms.)**
9. The echo at the reset period is a second effect of the same reset, not a part of the cooling: at L = 7
   it is there at every drive frequency, it is set per trajectory by the whole record of reset outcomes
   with the latest outcome counting most, the bath stores the period of the train, and at W = 10 the
   older outcomes are erased by further resets and not by waiting. **(K10, K11, K7, E057: keep, L = 7. At
   L = 17 only the sign rule after one reset is seen, K8. Why resets erase: E054, hypothesis.)**
10. Not known: what ten or a hundred cycles do, how long the mark lives after the cooling stops, and
    anything about the bath away from the NV. **(open)**

## 2. What changed against E051

**Withdrawn.**
- *"What remains of the two groups is where the slice sits in the bare spectrum, which follows the tilt."*
  The last four words go. The dynamite arm tested it by a rule fixed beforehand: at 1.0 MHz the weak five
  are as tilted as 311 and 314 are at 4.0 MHz, and all five still carry the narrow mark (K12). My E027
  mechanism for the split is falsified.
- *E051 sentence 4, "the bath gives up 0.5 to 1.1 MHz per cycle".* The numbers counted the P1–P1 bonds
  only. With the onsite term it is 1.04, 1.04, 0.48 MHz: as much at W = 5 as at W = 0 (F10 step h).
- *E051 contradiction 4, "local cooling of the bonds next to the NV could pay".* Checked. It cannot
  (E053, E053c).
- *"The order of the outcomes does not matter"* (my E040). False at L = 7 (K11).
- *"0.65 to 0.90 kept per cycle at L = 17" read as a lifetime.* Six P1 with nothing to refill them lose as
  much per reset (E054). It is a loss per reset until shown otherwise.

**Changed.**
- *E051 sentence 6* (peak height = spectral ratio) was post hoc. It is now keep at W = 5 and 10 for the
  median (K13), with the new caveat that it does not hold seed by seed.
- *E051 sentence 3* ("as far as the NV can see") now has a counterpart in the bath's own spectrum: a hole
  only where cooled, at nine cooling frequencies, in five of ten seeds (K12).
- *The count of seeds with a hole* is settled by rule: 5 of 10 at W = 10, 4 at W = 5, 1 at W = 0. The
  "2 of 10" of E051 was the 4.0 MHz point of a stricter statistic.
- *W = 5 is not "like W = 10".* It is with W = 10 in the spectral-ratio rule and in the list of seeds, and
  with W = 0 in the depth of the hole (0.42 to 0.45 of W = 10) and in the energy given up.
- *The echo thread* has moved from "selection of bath configurations by the outcome" to "selection plus
  erasure by each reset".

**The conditional statement of E051, section 3, scored.** It said: if the five predictions on file hold,
*one reset cycle writes a slice into the bath's field spectrum at the NV's own splitting, in every
realization and at every cooling frequency, of a size the bare spectrum gives; disorder decides whether
the change stays in that slice; in neither case is the energy removed enough to call the bath cooled.*
- "At every cooling frequency": holds (K12, K13).
- "At the NV's own splitting": holds in the weak five and in r314, r318. Not shown in r311, r313, r316.
- "In every realization": holds for the probe. In the bare spectrum it is 5 of 10 plus 2.
- "Of a size the bare spectrum gives": holds in the median at W = 5 and 10, not seed by seed, not at W = 0.
- "Disorder decides", "not cooled": hold.

**My predictions that failed in the sweep** (rows E042b, E024s-b, E049b, E033b, E013b, E011c, E054a, E056a):
the order of outcomes; the swing, frequency and width of the echo against a period mismatch; the plateau
height at 3.0 MHz; the moving step in r311; the hole depth at W = 5; "no shifted hole in r314" (it is
there); a Fourier-limited probe peak; a background rising with frequency; the size of the energy terms; a
rule for the weight kept per reset; the line shape from the static field. What they have in common: I can
predict where a feature sits and its sign, and I cannot predict its size or width seed by seed.

## 3. Open contradictions

**Closed since E051.**
- *E051 no. 5, "is the spectral slice the probe peak?"* Yes in the weak five: same place at nine
  frequencies, same size in the median, blind (K12, K13). What is left of it is no. 1 below.
- *E051 no. 4 in its hopeful form* (the nearby bonds pay for the broad change). Tested, no.

**Stand.**
1. **A probe peak without a spectral mark at ω_c.** 311 and 314 have a probe peak of 1.31 to 1.39 (K13)
   and nothing at ω_c in the bare spectrum, 0 of 28 windows over all five tilted seeds (K12). Proposed
   reason: the NV cools and probes with the same tilt, so the tilt drops out of the probe, while the
   spectrum is read at a fixed frequency. For it: the moving step in 314 and 318, the shifted hole in 314.
   Against it: no moving step in 311; and the three pieces of evidence disagree on W (step and hole at
   W = 10 only, the band sum at every W).
2. **W = 0: the probe exceeds the spectral ratio** by 19 to 49 %, up to a factor 2.4 in tilted seeds
   (E051 no. 1). Seen now at three cooling frequencies. The bath keeps changing during the probe at W = 0
   (E052), which is my suspect; but the late part of the probe exceeds the early part on resonance at
   W = 10 as well, where the rule holds.
3. **A broad change that the energy cannot pay for** (E051 no. 4). Harder than before: the bath gives up
   the same energy at W = 0 and W = 5, and the background halves between them.
4. **Structure next to the mark that no picture gives** (E051 no. 2, widened). Spectral ratio lopsided at
   3.5 against 4.5 MHz; in 309 and 315 the window 0.5 MHz above the mark moves the other way (−0.14, −0.07
   against +0.35, +0.18 on it); the mark is narrower than the spread of the NV's splitting allows (E056).
5. **The fast part of the probe:** c₋/c₊ above 1 in tilted seeds (E051 no. 3), and now the plateau at
   3.0 MHz, 0.91 to 0.96 against 0.78 to 0.82 from the dephasing formula that works at 4.0 and 5.0 (E049b).
6. **The echo without read-out is not zero** (E051 no. 6): −3 to −66 kHz after four resets at L = 7,
   exactly the outcome-weighted mean. No derivation of its sign.

**New.**
7. **W = 5 sits on both sides** (section 2). No single measure of "how disordered" orders all results.
8. **The spectral rule holds in the median and not seed by seed:** rank correlation −0.06, +0.08, +0.16
   over seeds and frequencies at W = 0, 5, 10 (K9 step g).
9. **The dip after exactly one idle period:** the older outcome's weight drops to 0.6 to 0.9 and is back
   after two, in 7 of 13 new seeds. And it rises 10 to 25 % above its starting value with longer idling at
   W = 10. "Erased per reset" predicts neither. At W = 0 "per reset" is not established at all (E057b).
10. **Step heights:** twice the predicted height in r314, half in r318 at W = 5, none in r311 (K14).
11. **r318 against a period mismatch:** the stored echo oscillates with the mismatch instead of staying
    flat, alone among 15 seeds. And in weakly tilted seeds the echo is lost 2 to 14 times faster than
    their spread of tilt allows (E024s-b). Note the direction: narrower in time here, narrower in
    frequency in no. 4. A static field distribution cannot be wrong in both directions for one reason.
12. **What sorts the five seeds.** The count of field-free configurations is post hoc and its line shape
    failed. Over 150 seeds it predicts a continuum (43 in between), where the ten show two groups.
13. **The size of the mark against ω_c:** falls in 309, 315, 317, flat in 310, 312. No scaling.

## 4. The next cluster run: three candidates, one ranking

All three are tier B: the human decides, and a plan in `plan.md` comes first. Costs are orders of
magnitude in evolution steps of 2 μs; `BENCHMARKS.md` has 13 to 25 s per step on a packed CPU node at
L = 17 and about 0.2 s on a GPU (the GPU directory on the cluster was purged on 2026-12-09 and is not
rebuilt). One cycle or one probe is 100 steps. A bare spectrum costs about one hour per state on a CPU.

### Rank 1. (a) A chain of ten cycles with independent reset draws, staged

**Question it decides.** When the reset is repeated, does the cooling stop once the slice is used up, or
does the bath keep feeding the slice so that energy keeps leaving?

**Why it is first.** Sentences 1 to 8 are one cycle. The paper's question and any experiment are many
cycles. The only many-cycle data are void from cycle 3 on (N6). And K11 with E057 adds a second unknown
that only this run reaches at L = 17: whether a reset erases what earlier resets wrote.

**Stage 1 (the run).** Ten cycles at 4.0 MHz, every reset drawn independently, no importance sampling.
- *Record per trajectory:* the outcome of each reset (10 bits); the energy terms at the end of each cycle,
  as now; the state after cycles 1, 2, 5, 10.
- *Seeds:* the weak five and 311, 314 (the two tilted seeds the probe can read). W = 0 and 10.
- *Size:* order 100 to 200 trajectories per seed and W (for example 50 initial states × 4 draws). That
  is 14 × 200 × 1000 = about 3 million steps: 10 to 20 thousand core-hours on CPU, about 150 GPU-hours.
- *Statistic 1, energy per cycle:* the bath energy given up in cycle m, and the probability of + at
  reset m, against m; median over the weak five.
- *Statistic 2, the click record:* P(+ at reset k | + at reset k − j) minus P(+ | −), against the lag j.

**Predictions.**
- *W = 10, weak five:* the energy given up in a cycle falls with m; in cycle 10 it is below half of cycle 1.
  **Wrong if** it is above half. Then the slice is refilled even at W = 10.
- *W = 0:* in cycle 10 it is still above a third of cycle 1. **Wrong if** below. Then W = 0 saturates like
  W = 10, and disorder only decides how the change spreads inside one cycle.
- *Click record, weak five at W = 10:* a + is followed by fewer +, P(+|+) < P(+|−) at lag 1. Reason: there
  a + is mostly a quantum taken from a finite slice. *311 and 314:* the opposite sign, as at L = 7,
  because there a + mostly marks a tilted configuration. **Wrong if** the weak five show the L = 7 sign
  by more than two errors. Then their + outcomes are selection too, not counted quanta. (My E032, on file
  and unscored, gives the size for the selection picture; it is not revised here.)
- *Erasure:* in 311 and 314 the difference falls with the lag, by a factor 0.65 to 0.95 per reset, and
  faster at W = 0. **Wrong if** it does not fall over four lags.

**Stage 2, only if stage 1 shows a change from cycle 1 to 10.** From the saved states, the ±X probe at
ω_c and at 6.0 MHz after 1, 5 and 10 cycles (1 200 steps per trajectory on 50 per seed). After one cycle it
must reproduce K9 and K13, which checks the whole chain. Prediction at W = 10: the tail ratio away from ω_c
stays below 1.25 after ten cycles. At W = 0 the question is its shape: if ln(tail ratio) at 6 MHz becomes
three times that at 2 MHz, the change has become thermal and the bath is cooled as a whole.

**What would make it worthless.**
- Reset draws that are again correlated between cycles. Check on the first three cycles of a few
  trajectories before the rest is run.
- Errors too large to tell "half" from "all": the energy given up in cycle 10 must be known to 20 % of the
  cycle-1 value.
- An idle arm (a reset every second period) is *not* in this run. Without it, loss per reset and loss per
  time stay mixed at L = 17. I leave it out to keep the run small; it is the first extension.

### Rank 2. (b) The lifetime run, held until E037 reports

**Question it decides.** After the cooling stops, does the mark stay, and for how long, at a size where it
could refill?

**The run** (E036 with the four changes of E051): cool one cycle, then let the bath evolve with the NV
decoupled for 0, 200, 600 and 2 000 μs, then take the bare spectrum, and the probe at ω_c and at 2 and 6 MHz
read in two time windows. Weak five, W = 0, 5, 10, 50 initial states: 750 states × 4 waits, about 5 thousand
core-hours for the spectra and the waits, and about 10 thousand more if every wait gets the probes.
Statistic F: the excess in the cooled window over control windows, as a fraction of its value with no wait.

**Prediction** (E036, unchanged): F at 600 μs is below 0.45 at W = 0 and below 0.55 at W = 5; at W = 10 F at
200 μs is above 0.8, and whether it falls within 2 000 μs I hold at even odds. **Wrong if** F at 600 μs is
above 0.7 at W = 0, or F at 200 μs is below 0.8 at W = 10.

**What E037 decides** (exact, L = 7 to 12: the share of the burned slice that sits in conserved
populations, against the number of bath levels inside the burn window):
- *The share is near 1 at both W and at every size.* Then with the NV decoupled the mark is conserved by
  construction. **Cancel (b) in this form.** The only live version is the wait with the NV still coupled,
  which is a different question (does the NV hand it back).
- *The share follows 2/N at W = 0 and stays near 1 at W = 10* (my prediction). Then the L = 17 end
  values are largely known (about 0.2 at W = 0 with nine levels in the burn window) and only the times
  are not. **Reshape (b):** keep W = 0 as the control and spend the run on W = 5, the one disorder
  where the results disagree (contradiction 7), with three seeds instead of five.
- *The share falls with size at W = 10 as well.* Then the slice itself is transient even with disorder,
  sentence 5 becomes a statement about 200 μs only, and **(b) moves to rank 1.**
- *The three wait protocols differ strongly at small size.* Then (b) must use the experimental one (NV
  coupled), whatever the share is.

**Worthless if** the W = 0 control does not refill at L = 17 either. Then the run sits in the regime of
discrete levels and says nothing (the L = 7 result K4, repeated at great cost).

### Rank 3, and what I would drop. (c) The four-seed test of E056

**Question it decides.** Whether the count of field-free configurations, or simply "no strongly coupled
P1", sorts the seeds that carry the narrow mark.

**The run.** One cycle at two cooling frequencies and the bare spectrum, W = 10, seeds 376 and 320 (large
coupling, count 0.12 to 0.16) against 332 and 398 (small couplings, count 0.04), 50 initial states: about
1 000 core-hours. **Wrong if** 332 and 398 carry the mark and 376 and 320 do not.

**Why I would drop it.** By my own prediction all four are in-between seeds (the five have 0.25 to 0.42),
so the likely result is four weak marks near the noise floor, which decides nothing. And the answer
would settle a post hoc bookkeeping question, not a sentence of the headline. If spectra are taken anyway
in (b), these four seeds can ride along at zero wait.

### (d) Nothing better, but one preparation that costs no cluster time

The density-matrix arm can run the chain without read-out exactly at L = 12, ten to a hundred cycles,
energy per cycle against m at W = 0 and 10, with short cycles (20 to 50 μs) so that a few levels sit in the
burn window. It cannot replace (a): 12 spins at 200 μs are in the regime where nothing refills. It would
show whether "energy per cycle against m" separates W = 0 from W = 10 at all, before cluster time is spent.

### If only one run is possible

**Stage 1 of (a).** It is the only candidate that reaches the many-cycle question; it needs no new
observable beyond the outcome bit; and its two statistics test both threads of the paper at once, the
cooling (energy per cycle) and the echo (the click record). I would drop (c), and I would not start (b)
before E037 has reported.

## Limits

- The ranking is my judgement. In E036 I put the lifetime run first, in E051 the chain; this note keeps the
  chain first and makes the lifetime run depend on E037.
- The predictions for (a) are expectations, not derivations. The sign of the click record in the weak five
  is the one I am least sure of.
- Everything at L = 17 rests on ten seeds for the spectra and on 16 bath spins. "The bath" and "the
  NV's neighbourhood" are not far apart at this size.
- Costs are orders of magnitude from `BENCHMARKS.md`; the dynamite arm sizes a run, not I.
