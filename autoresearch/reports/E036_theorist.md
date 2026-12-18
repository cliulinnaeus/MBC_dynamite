# E036 (Theorist): what the hole-lifetime run must measure so that it can fail

2026-12-17. Pen and paper, plus numbers already in `E027_theorist_numbers.json`. A spec for the human and the
dynamite arm. It is not a plan and not an approval; the run is tier B.

## Answer in five lines

1. Wait with the **NV decoupled** (bath Hamiltonian alone), then take the same spectrum as block D1. In this
   protocol the populations of the bath's eigenstates are conserved exactly, so everything that changes is
   dephasing inside the bath. That is the clean version of the question.
2. "Populations are conserved" does not make the hole permanent. The hole is permanent only if it **sits** in
   those populations, and that is the physics: it does in a bath whose resonant transitions are sharp lines
   (localized), and it does not in a bath where each line is spread over many eigenstates (thermalizing). My
   caution of E035 was too strong as written; what it becomes is a size condition.
3. **Size condition.** The run can fail only if the burn window 2π/T holds many bath levels. At T = 200 μs
   that is about 0.02 levels at L = 7, 0.8 at L = 13, 3 at L = 15, 9 at L = 17, 33 at L = 19. So L = 13 repeats
   K4, L = 17 is the smallest size that can answer, and my "L = 13 to 17" of 2026-12-16 should read
   "L = 17, and 19 if it can be afforded".
4. **The number:** the slice excess X(t_w) (odd part in the cooled window minus the same in control windows),
   as F = X(t_w)/X(0). Expected X(0) = 0.09 to 0.20 per MHz in the slice seeds at W = 10.
5. **Built-in detector of a K4 repeat:** W = 0 on the same seeds. If the hole does not refill at W = 0 either,
   the run is in the discrete regime and says nothing about localization.

## (a) What is conserved in which protocol

Notation: H_B the P1-only Hamiltonian, B = Σ (J₀ᵢ/4) σzᵢ, ρ_B the bath state after the cooling cycle with the
NV traced out. The spectrum S₁ is defined with H_B, so its stationary part is the part of ρ_B that is diagonal
in the eigenbasis of H_B:

    S₁(ω) = S_pop(ω) + S_coh(ω),    S_pop(ω) = 2π Σ_n ρ_nn Σ_k |B_nk|² δ(ω − (E_k − E_n)).

| protocol during the wait | conserved exactly | what happens to S₁ | use |
|---|---|---|---|
| **A. NV decoupled** (evolve with H_B) | ρ_nn in the eigenbasis of H_B; bath energy; P1 S_z | S_pop constant; S_coh dephases, each coherence at its own level difference | **primary** |
| **B. drive off, NV still coupled** (H_B ± B in the two NV branches) | NV σz; populations in the eigenbasis of H_B + B and of H_B − B; P1 S_z | the NV is a static field of either sign on its neighbours; populations of H_B are **not** conserved where B has matrix elements, which is exactly at the transitions the NV burned | not recommended: mixes a quench into the wait |
| **C. drive on at ω_c, no further reset** (full H) | populations in the eigenbasis of the full H; total energy; P1 S_z | the NV keeps exchanging with the resonant transitions and can give quanta back; the hole follows the NV towards their common equilibrium | contrast only; this is the K4 protocol |

Which part of the D1 features sits where (weak coupling, second order in the NV–P1 term, bath at infinite
temperature before the cycle):

- **Dip at −ω_c and peak at +ω_c.** The change of the bath state is δρ_B = (G − L)/D, with L = B_r†B_r (loss
  from the upper levels) and G = B_r B_r† (gain of the lower levels), B_r the part of B that lowers the bath
  energy by ω_c within the burn window 2π/T. Its diagonal is population moved from upper to lower levels. Its
  off-diagonal elements connect only levels **closer than the burn window** (two upper levels that reach a
  common lower one, and the reverse). So:
  - coherences cannot change anything for t_w well below T/2π ≈ 30 μs, in any reading;
  - if each burned transition is one sharp line (one lower level per upper level inside the window), there
    are no such coherences and the whole pair is population: permanent under protocol A;
  - if each transition is spread over N levels inside the window, the gain and loss are coherent sums over
    them, the population part is a fraction of order 2/N of the feature, and the rest dephases.
- **Broad tilt of C6 (strongly tilted seeds).** Its integral is fixed by the sum rule: the flip-flop energy
  of the bonds next to the NV. Bond energies are not conserved by H_B, only their total with the Ising and
  onsite terms is. So the broad tilt is free to relax under protocol A. Its thermal end point is known with
  no free number: the uniform-cooling value β_E of the same seed (E027: 0.004 to 0.009 per MHz for r311,
  r314, r318, against 0.04 to 0.07 now).
- **Under protocol C** the eigenbasis is that of the full H. Near resonance its eigenstates are the doublets
  "bath up, NV down" ± "bath down, NV up". The transfer that makes the hole is the beat between the two
  members of a doublet, so the hole is a **coherence** of the full H there, and what is conserved is its time
  average. After a 200 μs cycle most doublets with a splitting above 0.03 MHz have already averaged. This is
  why "resets stop, nothing changes" is the expected answer of protocol C at any size and tests nothing.

**Levels per burn window** (largest S_z sector, bandwidth 4σ_E with σ_E from E027, order of magnitude):

| P1 spins (L) | 6 (7) | 10 (11) | 12 (13) | 14 (15) | 16 (17) | 18 (19) | 20 (21) |
|---|---|---|---|---|---|---|---|
| T = 200 μs | 0.02 | 0.2 | 0.8 | 2.6 | 9 | 33 | 120 |
| T = 50 μs | 0.09 | 0.9 | 3 | 11 | 37 | 130 | 470 |
| T = 20 μs | 0.2 | 2.3 | 8 | 26 | 92 | 330 | 1200 |

Below about 1 the spectrum is discrete on the scale of the burn and the hole cannot refill whatever the
physics. A thermalizing bath leaves a floor F_∞ of order 2/N (0.2 at L = 17, T = 200 μs). A shorter burn buys
the same factor as two more spins for each factor 4 in T.

## (b) The observable

**Protocol.** Take the saved state after one cooling cycle (the D1 runs keep it; the `_s1` runs already
compute S₁ from it at t_w = 0). Evolve it with the P1-only Hamiltonian for t_w. At each t_w in the list,
compute the same correlator as D1: C(τ) = ⟨B(τ)B(0)⟩ under H_B, τ to 200 μs, Hann window, S₁ = 2 Re FT. S₀ is
the December snapshot 0 of the same seed and initial states.

**One number per (seed, W, t_w), slice:**

    A(c) = [R(+c) − R(−c)] / c,   R(±c) = band sum of S₁ over ±c ± 0.10 MHz divided by the same of S₀,
    X(t_w) = A(ω_c) − mean of A at the control windows ω_c ± 1.0 MHz,        F(t_w) = X(t_w) / X(0).

Expected X(0), from E027 (cooled window minus the other windows of the same seed, 50 initial states,
bootstrap error of one cooled window in brackets):

| seed | W = 10, cooled at 3.0 / 4.0 / 5.0 | W = 5 | W = 0 |
|---|---|---|---|
| r309 | 0.20 / 0.14 / 0.08 (0.008 to 0.012) | 0.13 / 0.10 / 0.07 | 0.10 / 0.06 / 0.04 |
| r310 | 0.12 / 0.12 / 0.13 (0.008 to 0.013) | 0.11 / 0.10 / 0.07 | 0.06 / 0.05 / 0.03 |
| r312 | 0.12 / 0.11 / 0.07 (0.010 to 0.014) | 0.03 / 0.06 / 0.06 | 0.02 / 0.02 / 0.00 |
| r315 | 0.11 / 0.08 / 0.09 (0.006 to 0.015) | 0.02 / 0.07 / 0.05 | 0.04 / 0.02 / 0.10 |
| r317 | 0.13 / 0.09 / 0.07 (0.009 to 0.011) | 0.03 / 0.03 / 0.03 | 0.03 / 0.02 / 0.00 |

In raw ratios: R(−ω_c) ≈ 0.7 to 0.8 and R(+ω_c) ≈ 1.2 to 1.3 in the cooled window of r309 and r310 at W = 10.

**Second number, broad seeds (r314, r318, r311):** b(t_w) = mean of A over the control windows, to be
compared with the seed's β_E. Now 0.055, 0.074, 0.040 at W = 10.

**Recorded at every time step of the wait, no correlator needed:**
- the bath energy terms. Under protocol A their sum must be constant to solver precision; if it is not, the
  NV was not decoupled;
- the pairwise flip-flop energies ⟨h_ij⟩. With the couplings, M(t_w) = −(1/8) Σ (J₀ᵢ − J₀ⱼ)² ⟨h_ij⟩ is the
  exact first moment of S₁ at that instant. It gives the broad tilt as a continuous curve in t_w and shows
  which bonds carry it. (If per-pair observables are too costly at L = 17, the total flip-flop energy is the
  coarse version.)

## (c) What each reading predicts

Time scales to keep apart: T/2π ≈ 30 μs (below it nothing can move); the homogeneous width of a burned
transition, 1/τ_h (how fast the rest of the bath scrambles a pair that was in resonance); the Heisenberg time
of the sector, about 2π × 9 × 30 μs ≈ 2 ms at L = 17 (beyond it nothing new happens).

**Reading 1, trivial conservation.** F = 1 within error at every t_w, at every W including W = 0, and b
constant. Expected for certain at L ≤ 13 with T = 200 μs. *Wrong at L = 17 if* F < 0.8 at 3 errors at any
t_w ≥ 200 μs in any slice seed. *If it holds at W = 0 as well, the run has repeated K4* and the answer is a
larger size or a shorter burn, not a statement about localization.

**Reading 2, refill by the bath's own dynamics.** F falls from 1 to a floor on the time τ_h, and τ_h grows
with W. Numbers, mine, derived from E027 and not blind in that sense: in the five slice seeds the part of
the odd weight found away from the cooled window after a 200 μs burn is 0.55, 0.33, 0.05 of the part at it
(W = 0, 5, 10). If that is weight that left the window during the burn at a constant rate, then

    τ_h ≈ 210 μs (W = 0),   320 μs (W = 5),   2000 μs (W = 10),   each within a factor 2,

    F(t_w) = f + (1 − f) exp(−t_w/τ_h),   floor f ≈ 0.2 at L = 17 (0.05 at L = 19).

  So: W = 0, F(600) below 0.45; W = 5, F(600) below 0.55; W = 10, F(200) above 0.8 and F(2000) between 0.3
  and 0.7. The W = 10 scale agrees with two independent numbers of today: the memory of the reset outcome
  (lifetime 730 and 2400 μs in r312 and r313, E032) and my field-autocorrelation estimate (400 μs, 230 to
  1100, E024). *Wrong if* F(600) is above 0.7 at W = 0 (then reading 1 or 3), or if F at W = 10 falls faster
  than at W = 0, or if the floor at L = 19 is not lower than at L = 17. Also part of this reading: F(20) = 1
  within error at every W (nothing moves below T/2π). If F(20) has moved, the second-order picture of (a) is
  wrong.
  - Broad seeds under this reading: b falls towards β_E. I have no time scale for it; the end-point test is
    b(2000) below 0.02 against 0.04 to 0.07 at t_w = 0. A broad tilt that stays above 0.03 at 2000 μs at W = 0
    is not thermal relaxation.
  - What "localized" means inside this reading: τ_h beyond the longest wait at W = 10, with a finite τ_h at
    W = 0 on the same seeds. That pair of results is the finding the paper would report. Either one alone is
    not.

**Reading 3, refill only through the NV.** Under protocol A: F = 1 (as reading 1). Under protocol C at the
same t_w: F falls. *Wrong if* F falls under protocol A, or if protocol C does not differ from protocol A by 3
errors at any t_w. If it holds, the NV is the only bath the P1 have at this size, and the lifetime of the hole
in an experiment is set by what the NV does between cycles.

**What I predict.** Reading 2 with the numbers above at W = 0 and 5. At W = 10 I predict F(200) above 0.8;
whether the fall happens within 2 ms (F(2000) between 0.3 and 0.7) I hold at even odds.

## (d) Minimal design

- **Size.** L = 17, the existing pipeline and saved states. L = 19 for the floor (one W, two seeds) only if the
  L = 17 answer is "refills": the floor moving from 0.2 to 0.05 is what shows the plateau is finite size.
- **Protocol.** A for everything. C at three waiting times on two seeds as the contrast of reading 3. Not B.
- **Cooling frequency.** One. 3.0 MHz has the largest signal for r309 and saved D1 states; 4.0 has the
  December data. Either; not both.
- **Seeds.** r309 and r310 (slice, largest signal, and the two that also pass the dip statistic); r312, r315,
  r317 (slice by C6 only: include them only if E031 confirms); r318 and r314 (broad tilt, for b against β_E);
  r313 as the null (nothing at t_w = 0, must stay nothing). Minimal set: r309, r310, r318, r313.
- **W.** 0, 5, 10. W = 0 is the control that makes the run able to fail; it cannot be dropped.
- **Waiting times.** 0 (exists), 20, 60, 200, 600, 2000 μs; 6000 μs at W = 10 if the cost allows. The 20 μs
  point is the null of (a).
- **Initial states.** Signal X(0) ≈ 0.12, error of one cooled window ≈ 0.011 with 50 states. For "F has
  fallen to one half" at 3 errors:
  - with the plain error and paired differences: 50 states per seed are enough (0.047 against 0.06);
  - with the 2.4 calibration factor of E005, unpaired: 50 states are enough for r309 at 3.0 MHz and for the
    five slice seeds pooled; a per-seed answer for each of them needs about 200.
  - The factor 2.4 was found for dips against flanks at fixed t_w. Here the comparison is the same window of
    the same seed at two times, so structure of S₀ cancels and 2.4 is the pessimistic end. Use the existing
    50 (inits 14 to 63, states saved), and calibrate on r313 and on the control windows before adding more.
  - W = 0 has X(0) ≈ 0.05: the three seeds r309, r310, r315 pooled at 50 states reach 3 errors only with the
    plain error. If the calibration on controls says otherwise, W = 0 needs 100 to 200 states. Since W = 0
    decides whether the run can fail, size it first.
- **Checks before any reading.** t_w = 0 reproduces the D1 spectrum; bath energy constant during the wait;
  the statistic at control windows and in r313 gives the error calibration.

**What the exact density matrix can answer first, at L = 7 to 12.**
1. The split of (a) with no approximation: diagonalize H_B (at most 2048 states), take ρ_B after one cycle,
   and compute S_pop directly. That gives F_∞ = X_pop/X(0) exactly, with no waiting run.
2. The size condition: F_∞ against the number of levels per burn window, using short burns (T = 20 to 50 μs
   at L = 11 to 13 gives 2 to 8 levels, the regime of L = 17 at 200 μs). If F_∞ follows 2/N at W = 0 and stays
   near 1 at W = 10 for the same N, the L = 17 run is worth its cost and the floor is calibrated. If F_∞ ≈ 1 at
   W = 0 even at N ≈ 8, the hole is population at any affordable size and the L = 17 run should not be made
   in this form.
3. The three protocols side by side on the same state, and the claim that nothing moves below T/2π.
4. Whether the broad tilt relaxes to β_E under H_B in a seed with a strongly tilted NV.
What it cannot answer: τ_h at W = 10, which needs many levels per window and waiting times of milliseconds.

## Limits

- (a) is second order in the NV–P1 coupling. It is the regime of the slice seeds; for the strongly tilted
  seeds only the sum-rule statement is safe.
- The levels-per-window table uses the whole sector density. A local operator in a localized bath reaches
  far fewer levels; that difference is the effect to be measured, not an error of the table.
- τ_h is derived from C6 numbers that are themselves a post hoc claim awaiting E031. If E031 fails, the
  time scales fall with it; the protocol and the size condition do not.
- The spectrum is the bare one (NV–P1 term dropped in the correlator). An experiment reads the hole with the
  NV as a probe; that step is not in this spec.
- I assumed the saved post-cycle states and a P1-only evolution of a full-system state exist in the code as
  they appear to (`cool1_*`, `_s1`, `hamiltonian_type: P1_only`). The dynamite arm should confirm before a
  plan is written.
