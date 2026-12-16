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

## Method for (b) and (c)

Closed-form estimates evaluated on the couplings the density-matrix arm uses
(`MBC_density_matrix/data/realizations/R{309..313}_N6_W{0,5,10}.txt`, read only). Script:
`autoresearch/reports/E001_theorist_estimate.py` (numpy only, runs in under a second:
`python autoresearch/reports/E001_theorist_estimate.py`). It is not a simulation and not a result. It turns
the working picture into numbers so they can be wrong.

- **Tilt model (b).** For each of the 64 P1 configurations, amplitude (ω/2)·sin²θ and frequency ω_b/2π of
  the NV-energy oscillation after a reset.
- **Pair rate model (c).** Configurations connected by P1 pair flip-flops. A flip-flop of energy ω_pair is
  taken per cycle with the Rabi probability for coupling g = |J₀ᵢ − J₀ⱼ|/4 · 2|Jpm|/ω_pair and detuning
  ω_pair − ω_b, weighted by the NV's lower dressed-state population cos²(θ/2) for cooling and sin²(θ/2) for
  heating, plus the counter-rotating channel. Iterated m times from the uniform distribution. It ignores that
  configurations are not eigenstates (poor at W = 0), the flip-flop energy term, and collective processes.

## (b) Echo off resonance (ω = 3.0 and 5.0 MHz, W = 10, 100 resets)

**I predict that the echo does not need ω = 4.0.** Nothing in the working picture singles out a frequency.

- **P-b1.** The echo is there at both frequencies, negative, and still at t = T. It follows the reset period,
  not ω.
- **P-b2, sharp part.** Its size scales with the tilt amplitude. Seed mean: 0.91 of the ω = 4.0 value at 3.0
  and 1.05 at 5.0, so −49 and −57 kHz against −54.3 ± 24.6. Not resolvable in the mean. The test is per seed,
  where the two groups move in opposite directions:

  | seed | max \|J₀ᵢ\| (MHz) | ratio at 3.0 | ratio at 5.0 |
  |---|---|---|---|
  | 309 | 2.1 | 1.22 | 0.84 |
  | 310 | 2.5 | 1.20 | 0.84 |
  | 312 | 4.0 | 1.06 | 0.92 |
  | 313 | 11.3 | 0.88 | 1.06 |
  | 311 | 17.4 | 0.82 | 1.13 |

- **P-b3, frequency of the fast oscillation inside the echo** (cycles/μs). This is the sharpest test of the
  tilt picture, with no free parameter:

  | seed | ω = 3.0 | ω = 4.0 | ω = 5.0 |
  |---|---|---|---|
  | 309 | 0.53 | 0.68 | 0.83 |
  | 310 | 0.54 | 0.69 | 0.84 |
  | 312 | 0.67 | 0.80 | 0.94 |
  | 313 | 1.06 | 1.16 | 1.26 |
  | 311 | 1.49 | 1.56 | 1.65 |

  The bare values ω/2π are 0.48, 0.64, 0.80. The ω = 4.0 column can be checked today on existing data; the
  arm's conclusions quote 0.7 to 0.9, "faster in some realizations".
- **P-b4, broad part.** Survives at both, within a factor 0.7 to 1.5 of the ω = 4.0 value (−4.6 ± 1.1 at
  m = 100). Not resolvable with 5 seeds.

Wrong if:
- the sharp or the broad echo at 3.0 or 5.0 is below 25 % of its ω = 4.0 value in the seed mean. Then 4.0 MHz
  is special, a resonance with a bath feature, and the picture fails;
- the echo moves away from t = T;
- the fast oscillation sits at ω/2π in every seed instead of the table. Then the tilt picture is wrong;
- seeds 309 and 310 do not grow at 3.0, or seeds 311 and 313 do not grow at 5.0 (weaker: the changes are
  20 % and need the per-seed noise to be below that).

A consistency check, **not** a prediction, because I had seen the D2 figure first: the tilt amplitudes at
ω = 4.0 are 150, 198, 440, 1275, 1607 kHz for seeds 309, 310, 312, 313, 311. The sharp echo at m = 1000 read
off the D2 figure is roughly a tenth of that in each seed (about −10, −10, −50, −70, −160 kHz at W = 10).
So the ordering of the seeds is the ordering of their tilt.

## (c) Where the cold sits

**I predict that the cold does not sit near the NV.** The NV picks pairs by resonance and by how differently
the two P1 couple to it, and after many resets even weakly coupled pairs are pumped (rate per reset
∝ g²/Δ²).

Exact statements, independent of any model. A violation means a bug:
- Σᵢ ⟨σzᵢ⟩ = 0 over the P1 at all times and for every W. Total P1 S_z is conserved and starts at zero.
- At W = 0, ⟨σzᵢ⟩ = 0 for each P1 separately, for every m and t. A π rotation of all spins about x leaves the
  Hamiltonian, the initial state and the reset unchanged.

Predictions from the pair rate model, after m = 1000 unless stated:

- **P-c1, against distance.** No monotonic dependence. The rank correlation between |energy change per
  site| (onsite plus half of each bond) and closeness to the NV is between −0.94 and +0.43 across seeds at
  W = 10, mean −0.2; similar at W = 0 and 5.
- **P-c2, per term at W = 10.** The onsite term carries more than half of the removed bath energy in 3 of 5
  seeds (309, 311, 312), about 60 % on average. The Ising term takes over as W falls: onsite wins in 2 of 5
  seeds at W = 5 and trivially in none at W = 0. At W = 0 the flip-flop term, which the model lacks, should
  carry a large share.
- **P-c3, single sites become polarized at W = 10.** At least one P1 with |⟨σzᵢ⟩| ≥ 0.3 in every seed (model:
  0.68, 0.33, 0.30, 0.75, 0.47), with the sign that lowers its onsite energy. Named case: seed 309, P1 number
  2 (the one closest to the NV, w = −8.8 MHz) goes to ⟨σz⟩ ≥ +0.5, and its partner P1 number 5 to ≤ −0.3
  (1-based order of the realization file).
- **P-c4, spreading with m.** The number of sites that share the change (participation of |Δ⟨σzᵢ⟩|) grows from
  2.6 to 4.8 at m = 10 to 2.8 to 5.7 at m = 1000 (W = 10). Few resets pick the resonant pair; many resets
  reach the rest.
- **P-c5, size.** Bath energy removed (onsite + Ising) of order one NV quantum: 2 to 6 MHz per seed at
  W = 10, about the same at W = 5, growing roughly as log m with no saturation by m = 1000 (in line with D5).
  The model probably overestimates this; I would accept 0.5 to 6 MHz.

Wrong if:
- the per-site change tracks closeness to the NV: rank correlation above +0.6 in at least 4 of 5 seeds at
  W = 10. Then the cold sits next to the NV and "selection by resonance" is wrong;
- the onsite term carries less than 30 % of the removed bath energy at W = 10 in the seed mean;
- no P1 is polarized beyond 0.1 in most seeds at W = 10, m = 1000;
- the removed energy at m = 1000, W = 10 is below 0.3 MHz or above 10 MHz in the seed mean.

## Caveats

- Five seeds, six P1. Per-seed statements are the testable ones; seed means carry errors of 40 %.
- The pair rate model is crude at W = 0, where configurations hybridize. Use its W = 0 numbers only for the
  two exact statements and for "everything sits in the bond terms".
- The working picture is a hypothesis. (b) P-b3 tests it most directly and costs nothing extra once the scan
  at 3.0 and 5.0 exists.

## Next

- Tier A, existing data: check the ω = 4.0 column of P-b3 and the "one tenth of the tilt amplitude" reading
  per seed on the L = 7 fine scan.
- If the tail of E003 shows r(W = 0) < r(W = 10), the same tail at L = 10 is the tier B run worth planning.
