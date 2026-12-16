# E001 (Theorist): predictions for three density-matrix experiments at L = 7

Written 2026-12-16, before any of the three runs. Pen and paper, plus numbers already on file in
`findings.md` (D1 to D5) and in `MBC_density_matrix/analysis/echo_vs_resets_conclusions.md`. No simulation.

Units: NV energies in kHz, frequencies ω = √2·Ω in MHz, T = 200 μs, m = number of resets, k = echo order
(t = kT after the last reset). "Sharp" and "broad" are the density-matrix arm's own read-outs (single sample
at t = kT; ±1 μs mean).

## Working picture behind the predictions (hypothesis, not a finding)

With the NV–P1 Ising term kept, the NV sees H = (ω/2)·σx + b·σz for each P1 z-configuration, with
b = Σᵢ (J₀ᵢ/4)·sᵢ. Its axis is tilted by θ, tan θ = 2b/ω, and its splitting is ω_b = √(ω² + 4b²) (C3).

- **Sharp part.** A reset to −X is not an eigenstate when b ≠ 0, so the NV energy oscillates at ω_b with
  amplitude ω·sin²θ, and the NV–P1 term oscillates against it with the total fixed. Summed over
  configurations this dephases within a few μs. It comes back at t = T if the configuration populations carry
  a modulation of period 2π/T in ω_b. The resets write that modulation, a little per reset. This reading
  fits three facts on file: the oscillation is faster than ω/2π (0.7 to 0.9 against 0.64 cycles/μs), the late
  sharp echo is an exchange between the NV term and the NV–P1 term (D4), and it needs no disorder (D2 figure),
  because tilt and flip-flops exist at W = 0.
- **Broad part.** A population grating of the energy-exchange transitions. One cycle of length T empties a
  bath mode of detuning Δ by an amount ∝ sin²(ΔT/2), which is a grating of period 2π/T in Δ. The next cycle
  reads it back at t = T. Its width in time, a few μs, is the inverse of the 0.2 MHz hole width (C4). It fades
  as the resonant modes empty.

## (a) E003: relaxation after the resets stop

### Which wait Hamiltonian

**Drive left on at the same Ω (the no-reset tail).**

1. The Hamiltonian does not change at the last reset, so everything in the tail is relaxation. Each other
   choice is a quench.
2. **Drive off** sets the NV term to zero and conserves σz of the NV. The bath then evolves under H_pp ± b_z:
   each P1 gets a static field ±J₀ᵢ/4 and each pair's detuning moves by (J₀ᵢ − J₀ⱼ)/2, which is of order MHz
   for the strongly coupled seeds. The thermometer is gone and the hole is moved. Useful as a control only.
3. **Detuned drive** turns the NV into a thermometer at another frequency, where it starts absorbing from
   modes that were never cooled. That is the experiment "where is the cold in frequency" (Q5), not relaxation.
   The NV-mediated shifts (∝ b²/ω) change as well.

**Control that must be run with it:** the same 50 T tail with m = 0 (NV at −X, bath as at the start of a
chain, no reset). The NV's own relaxation has a slow tail that is not the bath relaxing. Every statement
about slow relaxation below is about the difference D_m(t) = E_m(t) − E_0(t), in windows away from t = kT.

### One clock or two

Two in principle. At L = 7 I expect only the first to be visible.

**Clock 1: how long the bath remembers the reset period (the echo train).**

- **P-a1.** The sharp echo recurs at every multiple of T with the same negative sign and a geometric
  envelope, S_k = S_1·r^(k−1). From the arm's own values at T and 2T, r = 0.45 ± 0.10 at m = 100 and 1000
  (L = 7, W = 10). So S_3 = −11 kHz (range −6 to −18), S_4 = −5, S_5 = −2, and nothing above 3 kHz for k ≥ 6.
  At m = 10, r ≈ 0.25 (taken from the L = 10 value, no L = 7 number is on file): S_2 ≈ −9, S_3 ≈ −2. The
  e-folding time of the train is T/ln(1/r) ≈ 1.25 T = 250 μs for m ≥ 100.
- **P-a2.** r depends on W although S_1 does not: r(W = 0) ≤ 0.7·r(W = 10) at m ≥ 100. Reason: the modulation
  survives only while the P1 z-configuration holds, and disorder is what freezes it (C5 at L = 17).
  Confidence: low to moderate.
- **P-a3.** Broad part at k = 1 as in D1 and D3 (−7 at m = 10, within 3 of zero at m = 1000). At k ≥ 2 never
  beyond −4. Absent at W = 0 for m ≥ 100.

Wrong if:
- the train does not decay: S_3 ≥ 0.8·S_2, or any echo above 10 kHz at k ≥ 6 for m ≥ 100. That would mean
  comb teeth much narrower than 1/T, a mode-locked bath with long memory. Then the number to report is the k
  at which S_k halves;
- the sign alternates with k;
- r(W = 0) ≥ r(W = 10). Then freezing of the configuration is not what sets the memory.

**Clock 2: the cold spreading out of the modes the NV talks to (refill).** Read from D_m(t) and from the bath
energies per term.

- **P-a4.** D_m(t) < 0 through the whole tail for every W and every m ≥ 10: the NV stays colder than in the
  uncooled control. |D_m| does not decay: its mean over [40T, 50T] is at least 0.8 of its maximum over the
  tail. **No refill at L = 7 at any W.** Reasons: at W = 10, six spins with fields spread over 10 MHz are
  frozen and there is nothing to refill from; at W = 0, spreading among six spins takes much less than T, so
  it is finished before the tail starts.
- **P-a5.** Slow features in the tail are beats of a small closed system, not relaxation: per seed they have
  either sign, and the sign of (late window − early window) agrees in at most 3 of 5 seeds. The seed mean of
  that change is below 2 sem for the NV, P1–P1 and onsite energies. The total is flat to rounding.

Wrong if:
- |D_m| falls by more than 30 % from the window [2T, 5T] to [40T, 50T] with the same sign in at least 4 of 5
  seeds at W = 10. That is a refill clock inside a frozen six-spin bath, and my picture of where the cold sits
  would be wrong;
- the onsite energy rises while the P1–P1 energy falls (or the reverse) by more than 2 sem: internal
  redistribution that I say is absent.

If a decay of |D_m| shows at W = 5 only, that fits the two-clock picture and is the case to repeat at L = 10.

### Caveats and one cheap addition

- A closed bath of 64 configurations cannot refill from a reservoir, and total P1 S_z is conserved by the full
  Hamiltonian. A null result for clock 2 at L = 7 is what I expect and says nothing about L = 17. The decisive
  L = 7 number is r against W.
- Read the tail at d = t − kT with the same sharp and broad definitions as D1 to D3, for k = 1 to 10, and use
  window means for the baseline.
- Addition, if it fits the budget: at t = 50T apply one more reset and record one more cycle. Its absorption
  against the last cycle of the train is the direct burn, wait, probe number. Prediction: equal within 10 % at
  W = 10.

## (b) Echo off resonance

Pending: follows below in this file.

## (c) Where the cold sits

Pending: follows below in this file.
