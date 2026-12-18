# E062 (Theorist): the lifetime spec E036 after the exact result K15, and where run (b) of E060 stands

2026-12-18. Pen and paper on the numbers of K15 (`E037_density_matrix.md` and its two printed outputs);
nothing computed. Written so that it can be read without E036 or E060.

**Words.** X is the narrow statistic of the mark: the odd part of the bath's field spectrum in the window
at the cooling frequency ω_c = 4.0 minus the same in control windows 1 MHz away. H_B is the Hamiltonian of
the P1 alone, B the field they put on the NV. *Population* is the part of the bath state that is diagonal
in the eigenbasis of H_B; *coherence* is the rest. *Burn window* is 2π/T for a cycle of length T; N is
the number of bath levels in it. Protocol A = wait with the NV decoupled; B = drive off, NV coupled; C =
drive on, no reset. F(t_w) = X(t_w)/X(0), F∞ = the population share of X.

## Short answers

1. **Run (b) is withdrawn as a waiting run.** None of the three readings of E036 survives as written. With
   the NV decoupled the populations of H_B cannot change at any size, so such a run can only show
   dephasing; the slow part that could tell W = 0 from W = 10 is at most 8 % of X(0) at the sizes
   computed, which is one error bar at L = 17. In its place: **one extra snapshot at L = 17**, which
   measures the population share there. About a tenth of the cost.
2. **Does the pooled W = 10 row count as "the share falls with size at W = 10"? No.** It is not a refill
   that grows with size, it is not monotonic, and no waiting run could see it. But the consequence I
   attached to that outcome does apply in part, and I say so in section 4.
3. **One test for the far coherences:** scale the NV–P1 couplings down in the cycle and watch the share.
   Second order in the coupling keeps the share, anything beyond second order loses it. Section 3.
4. **Headline (E060): sentences 5 and 10 change.** Section 4.

## 1. What is left of E036

**A fact I did not use in E036, and it decides the matter.** Under protocol A the state evolves with H_B
alone, so its populations in the eigenbasis of H_B are constant, exactly, at every size and every W. Hence

    X(t_w) = X_pop + X_coh(t_w),      X_pop constant for ever.

Under protocol A there is no refill. Everything that changes is dephasing of coherences. E036 knew this
and called the slow dephasing of coherences *inside* the burn window "refill by the bath's own dynamics".
K15 shows where the coherences are:

| part of X(0), median, L = 7, 10, 12 | W = 0 | W = 10 | what it does under protocol A |
|---|---|---|---|
| population | 0.02 to 0.39 | 0.12 to 0.48 | constant |
| coherences inside the window | −0.01 to 0.08 | 0.00 to 0.02 | dephase slowly (times above T/2π) |
| coherences 1 to 10 windows apart | −0.09 to 0.21 | −0.10 to 0.02 | dephase fast |
| coherences more than 10 windows apart | 0.55 to 1.00 | 0.55 to 0.88 | gone before 20 μs |

**The three readings.**

| reading of E036 | what it said | K15 | status |
|---|---|---|---|
| 1, trivial conservation | F = 1 at every t_w and W | F is at F∞ = 0.2 to 0.9 by 20 μs, then flat to 2000 μs (L = 13, 8 of 10 seeds at each W) | **fails as written.** Its core holds in a new form: a fast drop to the population share, then nothing |
| 2, refill by the bath | F(20 μs) = 1, then a fall to about 2/N on a time τ_h that grows with W | F(20 μs) is already F∞; the part that could fall slowly is ≤ 0.08 of X(0) | **fails** in its first line; the rest cannot be tested (below) |
| 3, refill only through the NV | F = 1 under A, F falls under C | A drops, C *rises* to 1.3 to 2.2 | **fails** in both halves. What is left of it: the fate of the mark is set by what the NV does, with the opposite sign |

Also failed, and mine: "below about one level per window the hole is population". I assumed there is a
hole to speak of. At L = 7 to 9 nothing is resonant within the window, and what X measures there is not a
burned transition; that it is coherence is then no surprise. This is a reading after the fact.

**Is there still a statistic of a waiting run that tells refill from dephasing, and W = 0 from W = 10?**
Normalising to X(20 μs), as the arm suggests, removes the fast drop. What can still move after 20 μs is
the in-window coherence only.
- Size of that signal, taking L = 12 at T = 20 μs (about 8 levels per window, as L = 17 at 200 μs):
  0.08 of X(0) at W = 0 and 0.02 at W = 10. As a fraction of X(20 μs): a fall of about 17 % at W = 0 and
  4 % at W = 10.
- Error at L = 17 with 50 initial states (E036: X(0) ≈ 0.12, error of one window 0.011, so X(20 μs) ≈
  0.05 ± 0.011): the ratio X(t_w)/X(20 μs) is known to about 0.3 per seed and 0.13 for five seeds pooled.
  At W = 0, where X(0) is 0.05, it is worse.
- **So no.** A 17 % fall against an error of 13 % or more decides nothing, and the difference between the
  two W is smaller still. It would take about ten times the initial states.
- These sizes are an extrapolation from L ≤ 12 by the number of levels per window. That is a guess. The
  one-snapshot run below checks it before anything larger is spent.

**Run (b), rewritten: one snapshot, not a waiting run.**
- *Question:* at L = 17, how much of the narrow mark of K12 is population of the bare bath, and does that
  share depend on W?
- *Run:* from the saved states after one cycle, evolve with H_B for 20 μs and for 60 μs, and take the bare
  spectrum at both. Weak five (309, 310, 312, 315, 317), W = 0, 5, 10, the 50 initial states that exist.
  Two spectra per state: about 1 500 core-hours (one spectrum is about one hour on a CPU).
- *Statistic:* P(t_w) = ΣX(t_w)/ΣX(0) over the five seeds, paired bootstrap over initial states.
- *Expectation, a guess from L = 11 to 14:* P = 0.3 to 0.5 at every W.
- *Wrong-if lines.*
  1. P(20 μs) ≥ 0.8 at W = 10. Then at L = 17 the mark is population, and K15 does not carry over from
     small sizes.
  2. P(60 μs) below P(20 μs) by more than 3 errors at any W. Then something slower than the far
     coherences is there, and waits of 200, 600, 2000 μs become worth their cost: the waiting run comes
     back.
  3. P(60 μs) at W = 0 and at W = 10 differ by more than 0.2 and by more than 3 errors. Then the
     population share tells the two apart at L = 17, which it does not at L ≤ 14.
  4. P(60 μs) < 0.2 at W = 10. Then the mark of K12 is not a hole in the bath's populations at all.
- *Worthless if* the error of P at W = 0 exceeds 0.2 (X(0) is small there). Then line 3 cannot be read
  and the run only gives the W = 10 and W = 5 shares.
- *What it is not:* a lifetime. It cannot fail in the sense E036 asked for.

**The only waiting protocol with a live question is C**, drive on and no reset, and that is a longer
cycle. K15 at L = 13: the mark keeps growing to 2000 μs at both W. Whether it grows at L = 17, and whether
W separates there, is the cooling question itself, and the chain of E060 asks it in the form experiments
use. I do not propose a separate run for it.

**Where this leaves the ranking of E060.** (a), the chain of ten cycles, stays first; K15 does not touch
it. (b) as a waiting run is withdrawn. The one-snapshot run takes its place at rank 2 and is cheap. (c)
stays dropped.

## 2. Does the pooled W = 10 row move (b) to rank 1?

The row: share 0.43, 0.35, 0.28, 0.28 at L = 11 to 14 for T = 200 μs. In E060 I wrote: *if the share falls
with size at W = 10 as well, the slice is transient even with disorder, sentence 5 becomes a statement
about 200 μs only, and (b) moves to rank 1.*

**No**, for three reasons.
1. *It is not the effect that sentence was about.* The sentence stood inside the picture in which the
   share starts near 1 and falls because more and more levels share one burned transition. K15 finds a
   share near 0.3 to 0.5 at every size from L = 11 and at both W, carried by coherences far outside the
   window. That is a property of how the NV writes the mark, not of the size of the bath.
2. *It is not a trend.* The same row for T = 50 μs is 0.48, 0.39, 0.41, 0.48, for T = 20 μs 0.57, 0.47,
   0.50, 0.32, and from L ≤ 10 to L = 11 the share goes up (0.05 to 0.27, then 0.43 to 0.57). Four sizes,
   ten seeds, pooled sums led by the seeds with the largest X(0).
3. *No waiting run could show it.* The drop is over before the first waiting time. A run whose answer
   arrives before its first sample is not the run to put first.

**But half of the consequence applies.** With the NV decoupled, a half to two thirds of the mark is gone
within 20 μs at L ≤ 14, with disorder as without. In that sense the mark as read in the bare spectrum is
partly a property of the moment the cycle ends. I change sentence 5 for it (section 4).

## 3. The far coherences: one test

**Derived (exact to second order in the NV–P1 coupling, any T, any H_B, no rotating-wave step).** Write
the coupling as σz ⊗ B and start from −X with the bath at infinite temperature. Then

    ρ_B(T) = (1/D) [ 1 + B̃ B̃† − B̃† B̃ ] + (fourth order),     B̃_nm = B_nm · F(ω + E_n − E_m),
    F(x) = (e^{ixT} − 1) / (ix),

in the eigenbasis of H_B (interaction picture). Three consequences:
1. *Only even orders occur.* Each σz flips the NV between −X and +X, and the trace over the NV keeps terms
   with an even number of flips. So the first correction to second order is fourth order.
2. *Second order does contain far coherences.* For two levels n, m with E_m − E_n = ω (the two ends of a
   burned transition, ω_c·T/2π windows apart) the terms with the diagonal of B give

       ρ_nm ≈ (1/D) · B_nm (B_mm − B_nn) · T · F*(ω),        |F(ω)| = 2 |sin(ωT/2)| / ω.

   Against the population moved on the same transition, |B_nm|² T²/D, this is smaller by
   2|sin(ωT/2)|/(ωT), which is at most 1/400 at T = 200 μs and 1/40 at T = 20 μs, and larger by
   |B_mm − B_nn|/|B_nm|, which is large for a pair that is far detuned and weakly mixed (the usual case at
   W = 10). Only the *difference* of the diagonal elements enters; the common static field drops out.
3. *In second order the share does not depend on the coupling strength.* Every term carries the same
   factor (coupling)². Scale all J₀ᵢ by λ: X(0) falls as λ², and X_pop/X(0), X_far/X(0) stay fixed.

**So the two causes the arm names differ in exactly one thing.** "Non-secular terms of a finite burn" is
the second-order far coherence above: it stays when the coupling is scaled down. "The coupling to the
nearest P1 is not small against the drive" is everything beyond second order: it goes away as λ → 0.

**The test** (E037 code, the split and the after-the-fact breakdown by distance unchanged; only a factor
λ on the NV–P1 couplings *in the cycle*).
- L = 12, seeds 309 to 318, W = 0 and 10, T = 20 and 200 μs, λ = 1, 1/2, 1/4, 1/8, 1/16, 1/32. That is 240
  points of the size that took under 200 cpu-seconds for 60 in E037.
- *Statistic:* the pooled far share c(λ) = ΣX_far/ΣX(0) over the seeds with X(0) > 0 ("far" = more than
  ten windows apart, the arm's own class), and r = c(1/32)/c(1), per W and T.
- *Checks that must hold, or the test is void (derived):* X(0) at λ = 1/32 is a quarter of X(0) at
  λ = 1/16 within 5 %; c(1/16) and c(1/32) agree within 0.05.
- **Wrong-if for "strong coupling":** r ≥ 0.8. The far share is then a second-order effect and is there
  at any coupling.
- **Wrong-if for "non-secular terms of a finite burn":** r ≤ 0.5. Most of the far share then needs the
  coupling to be strong.
- 0.5 < r < 0.8: both contribute, in the proportion r.
- The four cells (two W, two T) are read separately. From consequence 2 the second-order part should
  weigh ten times more at T = 20 μs than at 200 μs.

**My guess, not derived:** r below 0.5 at T = 200 μs (strong coupling: in these realizations the largest
coupling is at or above the drive in about half), r above 0.5 at T = 20 μs at W = 10. I hold the first at
two to one, the second at even odds.

**If it comes out "second order":** the formula gives a further signature for free. The far part of a
burned transition follows sin(ωT) in the burn length, period 2π/ω ≈ 1.6 μs. Two burns half a period apart
then give far parts of opposite sign and the same population part.

**What either answer means.** In both cases the mark is not stationary under H_B but under the
Hamiltonian the bath has while the NV is attached. That is why it survives protocol C and the probe, and
dies in 20 μs under protocol A.

## 4. The headline note E060: what changes

- **Sentence 5 changes.** Old: "In the bare spectrum the mark is narrow and sits at ω_c in five of ten
  seeds at W = 10 […] and there is a hole only where the NV was driven. (K12: keep.)" Add: *as read at the
  moment the cycle ends. At L = 7 to 14 a half to two thirds of this statistic is coherence between bath
  levels, at W = 0 and 10 alike, and is gone within 20 μs once the NV is decoupled; the rest is conserved
  (K15: keep, exact, small sizes). The share at L = 17 is not known.*
- **Sentence 10 changes.** "How long the mark lives after the cooling stops" has a first answer at
  L ≤ 14 and a different form. With the NV removed: part of it for 20 μs or less, the rest for ever, by a
  conservation law that says nothing about disorder. With the NV attached and driven: it stays or grows.
  The open question is no longer a lifetime of the bath alone; it is what the NV does to the mark between
  and during cycles. That is the chain.
- **Sentence 3 keeps its wording.** One note: the spectral ratio that gives the probe's peak height is
  taken from the snapshot at the end of the cycle, with the coherent part in it. The probe keeps the NV
  attached, so this is consistent with K15 (protocol C keeps the mark). Whether the population part alone
  would give the peak is not known.
- **Section 4 of E060, rank 2:** replaced by section 1 above.
- No other sentence changes.

## Limits

- K15 is L ≤ 14. Everything said about L = 17 here is extrapolation, and the one-snapshot run exists to
  replace it.
- The second-order formula is exact to that order, but at T = 200 μs the resonant transitions are driven
  past the point where second order holds (coupling times T above 1). The λ scan goes down to 1/32 for
  that reason.
- I got the three readings of E036 wrong for one cause: I treated the bath state after the cycle as
  diagonal in the bare bath's eigenbasis up to coherences inside the burn window. The NV's own field on
  its neighbours makes that false at every size computed.
