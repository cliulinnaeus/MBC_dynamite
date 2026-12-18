# E048 (Numerics, dynamite): independent reproduction of the Theorist's E043

2026-12-17. Tier A, existing data, one process.

- **Files:** script `scripts/ar_E048_reproduce_E043.py` (my own code; the Theorist's script was not used or
  read); numbers `E048_numbers.json`; figure `autoresearch/figures/K9_C2_reproduction.png`.
- **Read:** `E043_theorist.md`.

## Answer

**(1) Weak-tilt subset of K9: agree, with one correction to section 6.**

- The dispatcher's medians are confirmed.
- The section 6 table holds in 9 of 10 cells. The one miss is W = 5 at 2 MHz: 1.11 against at most 1.10.
- Neither wrong-if line is triggered.
- The low-end fall-off at W = 0 fails, as the dispatcher found.

**(2) Golden rule, fit-free: agree, with my own estimator.**

- Tail ratio over S₁(+ω)/S₁(−ω) on resonance has a median of 1.34 (W = 0), 1.06 (W = 5) and 1.04 (W = 10), the
  same as E043 to the digit, with Blackman and with Hann.
- The "lopsided spectrum" at W = 10 is reproduced. About a third of it is shared with the Haar null of the same
  seeds.

**(3) N4: agree to ±0.04.**

- The spectral contrast is 1.30–1.77 in the five weak-tilt seeds and 0.96–0.98 in 311, 314 and 318 at W = 10.
- **As owner I restrict N4 to the tilted seeds** (wording below).

## Method

**Tail ratio.** TR = κ₊/κ₋, with the E041 definition, unchanged.

- Part 1 uses the broad scan of E044 (r309–458).
- Parts 2 and 3 use the fine scan of E041 (r309–318) at 3.5, 4.0 and 4.5 MHz, with E041's tail contrast K.
- Tilt is ⟨sin²θ⟩ at 4.0 MHz from E045.

**Spectral estimator, fixed before comparing with E043.**

- **Data:** C from `results/nv_field_autocorr_L17_W{W}_Omega2.828_n1`. Snapshot 1 is after one cooling cycle at
  4.0 MHz (S₁); snapshot 0 is the Haar state (S₀, the null).
- **Steps:**
  1. Conjugate C (it is stored conjugated) and average it over the 50 initial states.
  2. Compute S(ω) = 2 Re Σ dτ w(τ) e^{iωτ} C(τ) over τ ∈ [0, 200] μs, with trapezoid weights.
- **Primary window:** one-sided Blackman, w = 0.42 + 0.5 cos(πτ/T) + 0.08 cos(2πτ/T), with T = 200 μs. It has
  lower sidelobes and slightly coarser resolution than Hann.
- **Secondary window:** Hann, cos²(πτ/2T), which is E043's choice.
- **Evaluation:** at the single frequency ±ω_d. R = S₁(+ω_d)/S₁(−ω_d); the null is R₀ = S₀(+ω_d)/S₀(−ω_d).

**Null.** R₀ has an rms deviation from 1 of 0.088, 0.065 and 0.066 (W = 0, 5, 10), with a largest deviation of
0.25. With Hann the rms is 0.104, 0.073 and 0.073. E043 quoted 0.06–0.08, with a largest deviation of 0.29.

**Seeds.** Golden-rule statistics use the 8 seeds with a decaying tail, as E041 and E043 do. r313 and r316 have
TR(4.0) < 0 or < 0.6 at every W.

## (1) Weak-tilt subset of K9 (150 realizations)

Median TR [95 % bootstrap], realizations with tilt below 0.1 (n_real = 32 at each W). The n per point is 24–32 and is
in the json.

| ω_d (MHz) | 1 | 2 | 3 | 3.5 | 3.75 | 4.0 | 4.25 | 4.5 | 5 | 6 | 8 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| W = 0 | 1.31 [1.16, 1.52] | 1.50 | 1.39 | 1.42 | – | **1.65** [1.54, 1.74] | – | 1.39 | 1.41 | 1.32 | 1.30 [1.24, 1.41] |
| W = 5 | – | 1.12 [1.09, 1.15] | 1.14 | 1.17 | 1.20 | **1.45** [1.42, 1.52] | 1.19 | 1.18 | 1.19 | 1.16 | – |
| W = 10 | – | 1.03 [1.02, 1.04] | 1.04 | 1.06 | 1.10 | **1.56** [1.51, 1.62] | 1.07 | 1.05 | 1.06 | 1.04 | – |

The middle and high tilt bins (0.1–0.5, n = 81; above 0.5, n = 37) are in the json and in panel (a).

- **The background rises with tilt at every W.** At W = 10 the off-resonance level is 1.03–1.10 in the
  weak-tilt bin, 1.09–1.15 in the middle bin and 1.16–1.43 in the high bin.
- **The peak stands at 4.0 MHz in every bin.**
- **The dispatcher's numbers are confirmed:** off resonance 1.30–1.50, 1.12–1.20 and 1.03–1.10 for W = 0, 5, 10;
  1.56 on resonance at W = 10.
- **One addition:** the W = 0 weak-tilt bin also has a peak, 1.65 [1.54, 1.74] against a background of 1.30–1.50.
  So the broad part at W = 0 carries a resonance on top of it. The intervals at 3.5 and 4.5 are [1.30, 1.58] and
  [1.31, 1.47].

**Against section 6.** The table uses the median over 309, 310, 315 and 317.

| | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 1 to 2.5 MHz | 1.16, 1.27 (pred. 1.05–1.35) ✓ | **1.11** (pred. 1.00–1.10) ✗, just above | 1.03 (0.97–1.10) ✓ |
| 3 to 3.5 MHz | 1.25, 1.29 (1.15–1.6) ✓ | 1.13, 1.18 (1.05–1.25) ✓ | 1.03, 1.05 (1.00–1.10) ✓ |
| 4.5 to 6 MHz | 1.26, 1.32, 1.29 (1.15–1.6) ✓ | 1.18, 1.19, 1.12 (1.05–1.3) ✓ | 1.04, 1.03, 1.02 (0.95–1.10) ✓ |
| 6.5 to 8 MHz | 1.32 at 8 MHz (1.1–1.6) ✓ | no data | no data |

- **Wrong-if 1** (W = 0 weak median below 1.10 at both 2 and 7 MHz, with a maximum near 4): not triggered.
  - 2 MHz gives 1.27 and 8 MHz gives 1.32. There is no 7 MHz point; 8 MHz is the nearest.
  - In the 32-realization bin the values are 1.50 and 1.30.
- **Wrong-if 2** (W = 10, a weak-tilt seed above 1.2 outside 4.0 ± 0.25 MHz): not triggered.
  - Across the four seeds the maximum is 1.08.
  - Across all 32 weak-tilt realizations the maximum is 1.14, and none is above 1.2.
- **Failed sub-clause** (W = 0: half of the broad part's 4 MHz value, in TR − 1, reached between 1.5 and
  3.5 MHz on the low side): fails.
  - Taking the broad part at 4 MHz as the mean of 3.5 and 4.5, the four-seed median is 1.275, so half is 1.14.
    The lowest point is 1.16, at 1 MHz.
  - The 32-realization bin gives half = 1.20 against a lowest point of 1.31.
  - There is no fall-off at the low end down to 1 MHz. The W = 0 broad part is flat from 1 to 8 MHz.

## (2) Golden rule, fit-free (r309–318)

Tail ratio over R, 8 seeds.

| | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| on resonance, Blackman: median (range) | **1.34** (1.03–2.44) | **1.06** (0.81–1.65) | **1.04** (0.89–1.30) |
| on resonance, Hann | 1.34 (1.03–2.45) | 1.06 (0.80–1.65) | 1.04 (0.89–1.31) |
| off resonance (3.5, 4.5), Blackman | 1.22 (1.00–3.45) | 1.04 (0.81–1.41) | 0.92 (0.69–1.19) |
| off resonance, Hann | 1.24 (0.97–3.45) | 1.05 (0.81–1.39) | 0.92 (0.69–1.20) |
| seed mean on resonance: tail / R (Blackman) | 2.02 / 1.36 | 1.62 / 1.47 | 1.62 / 1.52 |

- **On resonance:** agrees with E043 to two digits (1.34, 1.06, 1.04). The window does not matter.
- **Off resonance at W = 10: a small disagreement.** I get 0.92 (0.69–1.19); E043 has 0.95 (0.76–1.06).
  - E043's own per-seed numbers give 1.19. For r310 the tail is 1.06 and R(4.5) is 0.89 by both windows
    (E043: 0.88).
  - So E043's off-resonance range at W = 10 looks mis-stated at the top. The median is close.
- **C2 is withdrawn, fit-free, on my numbers too.** Per seed at W = 10, the tail and R on resonance are:

| r309 | r310 | r311 | r312 | r314 | r315 | r317 | r318 |
|---|---|---|---|---|---|---|---|
| 1.75 / 1.95 | 1.71 / 1.64 | 1.64 / 1.27 | 1.61 / 1.38 | 1.52 / 1.47 | 1.45 / 1.50 | 1.55 / 1.56 | 1.75 / 1.35 |

**The item E043 could not explain** (W = 10, weak-tilt seeds 309, 310, 312, 315, 317). It is reproduced.

- **R at 3.5 MHz:** 1.27, 1.22, 1.14, 1.23 and 1.13. E043: 1.13–1.29.
- **R at 4.5 MHz:** 0.94, 0.89, 0.92, 1.09 and 0.95, so below 1 in 4 of 5.
- **The tail does not follow:** 1.04–1.08 at 3.5 MHz and 1.03–1.06 at 4.5 MHz.
- **What is new here: the Haar null of the same seeds leans the same way,** though less. R₀ at 3.5 MHz is 1.01,
  0.99, 1.06, 1.05 and 1.08 (mean 1.04); at 4.5 MHz it is 0.99, 0.94, 0.95, 0.99 and 0.93 (mean 0.96).
  - S₀ and S₁ share the initial states and the Hamiltonian, so their sampling errors are correlated.
  - Dividing by R₀ leaves 1.16 (3.5) against 1.00 (4.5). The 3.5 − 4.5 difference falls from 0.24 to 0.16, still
    about twice the null spread of one difference (about 0.09).
  - About a third of the lopsidedness is finite-sample structure; the rest remains unexplained.
- **It has the same sign as the S3 result of E047:** c₋/c₊ is larger at 3.5 than at 4.5 at every W.

## (3) N4: spectral contrast next to the tail contrast

R(4.0)/mean(R(3.5), R(4.5)) with Blackman (Hann in brackets where it differs by 0.02 or more), next to K from
E041.

| seed | W = 0: R contrast / K | W = 5 | W = 10 |
|---|---|---|---|
| 309 | 1.30 / 1.25 | 1.69 / 1.37 | **1.77** / 1.57 |
| 310 | 1.37 (1.33) / 1.24 | 1.40 / 1.36 | **1.55** / 1.54 |
| 312 | 1.02 / 1.07 | 1.28 / 1.21 | **1.34** / 1.46 |
| 315 | 1.05 / 1.10 | 1.16 / 1.16 | **1.30** / 1.35 |
| 317 | 1.07 / 1.06 | 1.18 / 1.16 | **1.50** / 1.43 |
| 311 | 1.03 / 1.13 | 0.99 / 1.20 | **0.98** / 1.29 |
| 314 | 0.99 / 1.03 | 1.01 / 1.09 | **0.98** / 1.24 |
| 318 | 1.00 / 1.24 | 1.03 / 1.27 | **0.96** / 1.45 |

- **The E043 numbers agree within 0.04 in every cell.** At W = 10 the five weak seeds give 1.30–1.77 (E043:
  1.30–1.78), and 311, 314, 318 give 0.96–0.98 (E043: 0.95–0.98).
- **Owner's decision: restrict N4.** As written, "the spectrum at the probe frequency does not explain the
  resonance" rested on a band ratio of the disorder-averaged spectrum (flat, about 1.2–1.3).
  - **Weak-tilt seeds:** per seed, the bare spectrum has a peak at ±4.0 MHz of the right size, growing with W like
    the tail peak. There N4 is wrong.
  - **Tilted seeds 311, 314 and 318:** the bare spectrum at ±ω_d has no peak at any W (0.96–1.03), while the tail
    has one (K = 1.13–1.45). There N4 holds.
  - **New wording:** "In strongly tilted realizations (311, 314, 318) the bare spectrum at ±ω_d has no peak at
    the cooling frequency, while the tail ratio does; in weakly tilted ones the per-seed spectrum accounts for
    the peak."
  - The Theorist's reason (a slice at ω_b, not at ω_c) is untested here.

## What does not fit

- **W = 0, tilted seeds: the tail asymmetry is 1.4–2.4 times the bare spectral ratio.** Example r311: tail 2.40
  against R 1.17. The golden rule from the bare spectrum fails there.
  - Two candidates: the plateau and tilt factor, or a frequency other than ±ω_d.
- **The lopsided spectrum around 4.0 MHz in the weak seeds at W = 10** is only partly sampling structure, and the
  NV's tail does not report it.

## Limits

- Ten seeds for parts 2 and 3; 8 with a tail, 5 of them weak-tilt.
- Single-frequency R has a null spread of about 0.07, so agreement between seeds closer than that means nothing.
- I did not do the tilt-corrected GR1 and GR2 versions of E043, only GR0.
