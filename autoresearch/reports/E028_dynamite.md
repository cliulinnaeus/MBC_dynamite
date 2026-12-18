# E028 (Numerics, dynamite): an edge at the predicted splitting, and the order of operations at a cycle boundary

2026-12-17. Tier A, existing data and read-only code.

## Part 1: do strongly coupled seeds lose weight over a band that ends at the predicted splitting?

### Question

E026 found no dip at the displaced predicted positions. The dispatcher read the r318 panel of the E026 figure as a
step: S₁/S₀ drops from about 1.05 to about 0.75 at the predicted −7.35 MHz and stays low towards −ω_c. A
dip-against-flanks statistic gives zero for an edge by construction.

### Method

- **Data.** December, ω_c = 4.0 MHz, r309–318 × i14–63, W = 0, 5, 10. Spectra as in E005 and E026.
- **Edge statistic at centre c < 0.**
  - step = 1 − R(c, c + w) / R(c − w, c), with R = band sum S₁ / band sum S₀.
  - The inside band [c, c + w] lies towards −ω_c; the outside band lies beyond c.
- **Errors.**
  - Bootstrap over the 50 initial states, 2 000 resamples.
  - The spread over widths w = 0.4, 0.6 and 0.8 MHz, added in quadrature.
  - The main width is w = 0.6.
- **Test centres.** −7.35 (r318), −4.63 (r311), −4.57 (r314). For r313 (−13.99) and r316 (−13.67) a result counts
  only if err_total < 0.1.
- **Controls, fixed by the dispatcher before the run:**
  - the same statistic at c ± 1.0 and c ± 2.0 MHz for the same seeds;
  - −7.35 in the nine other seeds.
  - The test centres are judged against the z spread of the measurable controls.
- **Script.** `scripts/ar_E028_edge_statistic.py`. Numbers in `autoresearch/reports/E028_numbers.json`.

### Result

- **Controls.** 62 are measurable and 25 are not, mostly the r313 and r316 shifts above 10 MHz where S₀ vanishes.
  - Mean z −0.20, standard deviation 1.48.
  - z > 3 once (r315 W = 5 at −7.35, z = 3.3), |z| > 3 twice; the 95th percentile is +2.1 and the maximum +3.3.
  - So the edge statistic is better calibrated than the dip statistic of E005 (spread 2.4).

| Seed | c | W = 0: step ± err (z) | W = 5 | W = 10 |
|---|---|---|---|---|
| **r318** | −7.35 | +0.091 ± 0.033 (2.7) | **+0.156 ± 0.038 (4.1)** | **+0.228 ± 0.036 (6.4)** |
| r311 | −4.63 | −0.063 ± 0.006 (−11.4) | −0.016 ± 0.006 (−2.6) | −0.005 ± 0.009 (−0.5) |
| r314 | −4.57 | −0.063 ± 0.012 (−5.4) | +0.003 ± 0.033 (0.1) | +0.006 ± 0.067 (0.1) |
| r313 | −13.99 | +0.084 ± 0.096 (0.9) | +0.151 ± 0.077 (1.9) | unmeasurable |
| r316 | −13.67 | unmeasurable | unmeasurable | −0.121 ± 0.115 (−1.0) |

- **r318: an edge at the predicted splitting.**
  - The step is positive in all three W and grows with disorder: 0.09, 0.16 and 0.23.
  - At W = 10 (z = 6.4) and W = 5 (z = 4.1) it lies above every one of the 62 controls (maximum +3.3). Measured
    against the control spread (z / 1.48), W = 10 gives 4.3 and W = 5 gives 2.8.
  - Its own shifted controls (±1, ±2 MHz) give z between −2.6 and +1.6.
  - At −7.35, none of the nine other seeds shows a step above 2.1, except r315 W = 5 (3.3). That spectrum is the
    one with the broad structure that already failed the E005 control.
  - The figure shows the same thing: the drop sits at −7.35 in all three W, and S₁/S₀ stays at 0.7–0.9 from
    there to about −5 MHz.
- **r311: no edge of the predicted sign.** The step is negative: the inside band is less depleted than the
  outside. It is strong only at W = 0 (z = −11.4, err 0.006), where S₁/S₀ rises slightly above 1 between −4.6
  and −4.1 MHz. At W = 10 it is zero.
- **r314: no edge of the predicted sign.** Negative at W = 0 (z = −5.4, over a smooth monotonic slope), zero at
  W = 5 and 10.
- **r313, r316:** not measurable or not significant.

### Figure

`autoresearch/figures/C3_edge_statistic.png`: S₁/S₀ (0.1 MHz boxcar, display only) for r318, r311 and r314, from
beyond c to −3 MHz, three W. The inside window is red, the outside window grey, c is a red line and −4.0 MHz is
dotted.

### Verdict, part 1

**r318 loses weight over a band that ends at the predicted splitting.**

- The edge is clear at W = 10, present at W = 5, and weak at W = 0.
- So C3's position for r318 is supported, as an edge of a depleted band rather than as a dip.
- r311 and r314 show no such edge; r313 and r316 cannot be tested.
- One of three testable displaced seeds is a pass. It is the one whose prediction lies far from ω_c; for r311 and
  r314 (4.6 MHz) the inside band also overlaps the hole at ω_c.
- This edge was found after looking at the E026 figure. The controls were fixed before the run, but the choice
  of r318 as interesting was not blind.

## Part 2 (I4): is the last point at t = T measured before anything is done to the state?

**Yes.** In a chained cycle, the last point of cycle k is measured on the evolved state before it is saved, and
nothing is done to the state in between. The first point of cycle k + 1 is measured on the state after the NV
reset. So the two points are different states whenever a reset fires.

### Order, cycle k (job that saves the state)

1. **Evolve to t = T.** `dynamite_simulation.py:2732`: `self._H.evolve(psi, t=dts[step], result=result_state)`.
2. **Measure on that state.** `dynamite_simulation.py:2736–2739`: every observable on `result_state`.
3. **Autocorrelation snapshot**, if requested, on the same `result_state` (`:2746–2751`).
4. **Swap buffers** (`:2760`): `psi` now holds the state at T.
5. **Save that state.** After the loop, `dynamite_simulation.py:2836–2837`: `_save_state(psi, final_state_path)`,
   plus the weight sidecar. The path comes from `run_single_job.py:560–563`.

The batch-init path (`simulate_over_init_states`) has the same order: load at `:3337`, reset at `:3338–3349`,
save at `:3423`.

No reset and no other operation lies between the measurement at T and the save. The saved state is the measured
state.

### Order, cycle k + 1 (job that loads it)

1. **Load.** `dynamite_simulation.py:2465`: `init_state = _load_state(state_load_path)`.
2. **Reset.** If `NV_state` is not `"same"`, `dynamite_simulation.py:2489–2499` calls `_nv_reset_on_loaded`
   (`:668`). That function:
   - measures the NV in the X basis, drawing the outcome from the seeded RNG (`:739–740`);
   - projects onto that outcome and renormalizes (`:760–761`);
   - applies σᶻ on the NV if the outcome is the wrong one (`:764–765`).
   The P1 part changes by measurement back-action, since the NV and the bath are entangled at T.
3. **First point at t = 0.** `dynamite_simulation.py:2700–2701` measures every observable on `self._init_state`,
   which is the post-reset state (`:2511`).

### Answer to I4

- **The last point of cycle k and the first point of cycle k + 1 are not the same state.** They differ by the
  projective X measurement of the NV and its back-action on the bath. They coincide only with `NV_state: "same"`.
  That case was checked: bit-identical in F2 (L = 9), and C(t′) equal to 7e-11 at L = 17 in F5.
- **Correction (2026-12-17, from the dispatcher).** An earlier version said the spread jump at t = T comes from
  the back-action of the next reset. That is wrong: the jump I4 saw is at the last point of cycles 2 and 3, on the
  pre-reset state, which the next reset cannot touch. What can displace it is the outcome of the reset that
  started the cycle. E029 shows that this is the case: s(T) splits by that outcome, at ±40 kHz in r312 and
  ±290 kHz in r313.
- **Ways it could still be an artefact, in any analysis that stitches cycles:**
  - **Reused reset draws (N6).** Under the `legacy` seed policy, a chain with reused draws gives correlated
    branches from cycle 3 on. That shows up as a jump in the mean and a biased spread. The 1 → 2 boundary is
    clean.
  - **Stitching in the analysis.** If the plot places the post-reset t = 0 point of cycle k + 1 at the same time
    T as the pre-reset point, without marking the reset, the jump looks like a discontinuity in the dynamics.
    It is two different states at the same nominal time.
