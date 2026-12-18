# E075 (dynamite): can the snapshot run of E062 be made on the code as it stands, and what does it cost?

Information for the human's choice of the next tier B run, not a plan. Sources: the code (`dynamite_simulation.py`, `run_single_job.py`), `BENCHMARKS.md`, the December 4.0 MHz autocorrelation data on disk, and one local Docker test at L = 9. Nothing touched on the cluster or in the four core files. Script for item 5: `scripts/ar_E075_snapshot_error.py`, numbers `E075_numbers.json`.

The run (E062 §1, "Run (b), rewritten"): L = 17, seeds 309, 310, 312, 315, 317, W = 0, 5, 10, from the saved states after one cooling cycle at 4.0 MHz (the X of E036/E062 is defined at ω_c = 4.0 with controls at 3.0 and 5.0), 50 initial states. Evolve with the bath alone for t_w = 20 and 60 μs, take the D1 spectrum at both. P(t_w) = ΣX(t_w)/ΣX(0) over the five seeds. That is 5 × 3 × 50 = **750 trajectories, 1 500 spectra**.

## 1. NV decoupled from the config: yes

`hamiltonian.type` selects the evolution Hamiltonian (`build_hamiltonian`, `dynamite_simulation.py:111-185`; validated in `run_single_job.py:902`):
- **`P1_only`: protocol A.** H = H_P1 (P1–P1 Ising + flip-flop + onsite), with no NV drive and no NV–P1 coupling.
- **`P1+NV-P1_ising`: protocol B.** H_P1 plus the NV–P1 Ising coupling, no drive.
- `full_H` is the default.

Combine it with `simulation.NV_state: "same"` (no reset on load; the NV is left as the cycle ended), `input.use_saved_state: true` and the cycle-1 state directory. No code change is needed.

Local check at L = 9 (`sim_configs/e073/local_e075_snapshot_L9_W10.yaml`: seed 313, W = 10, 4 states loaded from the E073 test's cycle 1, P1_only, 60 μs at dt = 20, snapshots at 20 and 60 μs):
- 4/4 pairs ran with 0 failures in 83 s.
- The NV energy is constant over the wait (−0.797653 at every point, equal to the end of cycle 1): no drive and no coupling act on the NV.
- The bath energy (onsite + P1–P1) is constant, and equals the end of cycle 1 to 6 digits: no reset back-action, evolution under H_P1.
- `autocorr/default/C` has shape (2, 2001) at snapshot_times [20, 60].

## 2. The D1 spectrum after a wait: yes, in one config, no chaining

The autocorrelation already takes snapshots at any grid times of the main evolution (`autocorr.snapshot_times`; the December `_n1` runs used [0, 200]). The C(τ′) at each snapshot is evolved under H_P1, the same correlator as D1 (B_loc, τ′ to 200 μs, n_tprime 2001). So one config does the wait and both spectra:
- `hamiltonian.type: P1_only`, `NV_state: "same"`, `total_time: 60`, `dt: 20`, `autocorr.snapshot_times: [20.0, 60.0]`, `save_final_state: false`.
- Add `hpc.slepc_args: ['-mfn_max_it', '10000']` for safety. dt = 20 ran at L = 17 in the eps_pilot without it; the raised cap costs nothing.
- **No state storage:** nothing is saved. Results are about 70 KB per pair (two complex C of 2001 points), about 50 MB in all.
- **Configs:** seeds are contiguous within a config (`point_seed + r_idx`). The five seeds need 4 configs per W (309–310, 312, 315, 317), 12 in all. Alternatively, all ten seeds 309–318 take 3 configs at twice the cost.
- **X(0) needs no new run.** The December `nv_field_autocorr_L17_W{W}_Omega2.828_n1` files hold snapshot 1 at t = 200 of the same trajectories (seeds 309–318, inits 14–63; identical to the saved cycle-1 states to 4.4e-9, BENCHMARKS 2026-12-07) and snapshot 0 (Haar) for S₀.
- **Splitting by wait time** (one config with snapshot [20] and one with [60]) halves the per-task tail for the same core-hours; the 60 μs wait costs minutes.

## 3. Cycle-1 states on disk: all needed ones, locally

At 4.0 MHz (Ω = 2.828), seeds 309–318 × inits 14–63, `final_state/`:

| W | directory | states |
|---|---|---|
| 0 | `cycle1_state_L17_W0_Omega2.828` | 500 (10 seeds × 50) |
| 5 | `cycle1_state_L17_W5_Omega2.828`, also `cool1_pairwise_L17_W5_Oc2.828` | 500 each |
| 10 | `cool1_pairwise_L17_W10_Oc2.828` (also `cycle1_state_L17_W10_Omega2.828`, seeds 309–313 only, 250) | 500 |

- Cycle-1 states at the eight other cooling frequencies (1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; `cool1_L17_W{W}_Oc*`) are also all local: 24 × 500.
- On the cluster: not checked (tier A). These were made 2026-12-07 to 12-16, inside the 90-day purge window, but the purge has hit before. If missing, the five seeds × 3 W are 750 × 2.1 MB = 1.6 GB to upload from local.
- **Remaking them** would cost one cycle per trajectory: ≈ 0.3 core-h each (freq sweep block A), ≈ 220 core-h for 750.

## 4. Cost (BENCHMARKS.md, packed nodes)

The spectra dominate. The 60 μs wait is about 30 dt = 2 step-equivalents, about 5 minutes per trajectory.

| basis | per trajectory (2 spectra) | 750 trajectories |
|---|---|---|
| D1, one snapshot of a loaded state, n_tprime 2001 (12-16→18, 12 000 pairs, 26 200 core-h): 2.2 core-h per spectrum; median 119 min, p90 195, max 298 | ≈ 4.4 core-h | **≈ 3 300 core-h** |
| December `_n1` runs, two snapshots, n_tprime 2001 (`sapphire,shared`), minus their 16–30 min cycle: W10 median 348–432 min, W5 204, W0 248; max 539 | ≈ 3.1–6.9 h by W | **≈ 3 350 core-h** |
| Theorist: one spectrum ≈ 1 h | 2 h | 1 500 core-h |

- **Estimate: ≈ 3 300 core-h, about twice the Theorist's 1 500.** One hour per spectrum is the uncontended rate (65–81 min per snapshot on a lightly loaded node). Packed `shared`/`sapphire` nodes run 2–3× slower (memory bandwidth). Packed `sapphire` is slower than `shared`.
- **Sizing:** 750 tasks × 1 pair, `sapphire,shared`, `time_minutes: 720`. BENCHMARKS asks ≥ 12 h for two snapshots at W = 10 (worst observed 539 min). `mem_mb: 3072` (MaxRSS 1.43 GB). Split by wait time: 1 500 tasks of one spectrum, `time_minutes: 480` as D1.
- **Wall:** ≈ 12 h if all tasks start at once. Start latency on `shared` reached about 14 h for the last tasks of a 50-task array on 2026-12-01 (fair-share), so plan for 12–30 h.
- **GPU:** the autocorrelation has never run on GPU, and the GPU directory is purged. Not an option today.

## 5. The error the existing D1 data implies

X(0) per seed at 4.0 MHz from the `_n1` files, by E036's formula: A(c) = [R(+c) − R(−c)]/c with band ±0.10 MHz; X = A(4.0) − ½[A(3.0) + A(5.0)]; bootstrap over the 50 states.

| seed | W = 0 | W = 5 | W = 10 |
|---|---|---|---|
| 309 | 0.058 ± 0.011 | 0.095 ± 0.008 | 0.139 ± 0.012 |
| 310 | 0.047 ± 0.021 | 0.097 ± 0.014 | 0.106 ± 0.011 |
| 312 | 0.001 ± 0.013 | 0.054 ± 0.011 | 0.119 ± 0.015 |
| 315 | 0.006 ± 0.011 | 0.074 ± 0.004 | 0.078 ± 0.015 |
| 317 | 0.008 ± 0.012 | 0.024 ± 0.007 | 0.085 ± 0.016 |
| **ΣX(0)** | **0.121 ± 0.033** | **0.343 ± 0.021** | **0.526 ± 0.030** |

These agree with E036's table (e.g. 309 at W = 10: 0.14).

**Projected error of P = ΣX(t_w)/ΣX(0).** I take X(t_w) = P·X(0) with the same noise per window as X(0), which is E062's own assumption, and the noise of X(t_w) and X(0) as independent:

| W | P = 0.3 | P = 0.5 | P = 0.8 |
|---|---|---|---|
| 0 | **0.28** | **0.30** | **0.34** |
| 5 | 0.07 | 0.07 | 0.08 |
| 10 | 0.06 | 0.07 | 0.07 |

- **At W = 0 the error exceeds the Theorist's 0.2 limit**, for any P. Even the noise of X(t_w) alone, with X(0) taken as exact, gives 0.27.
- W = 0's ΣX(0) is carried by 309 and 310. The other three are zero within their error (0.001–0.008 ± 0.012) and add only noise. Summing 309 + 310 alone still gives ≈ 0.24–0.29.
- If the noise of X(t_w) and X(0) is correlated, because the same 50 states enter both, the error would be lower. Nothing on disk measures that correlation.
- **To reach 0.2 at W = 0** with independent noise needs N ≈ 50 × (0.28–0.34 / 0.2)² ≈ **100–150 states per seed**. That means new cycle-1 states (inits 64 onwards: ≈ 0.3 core-h each) and new X(0) spectra (≈ 2.2 core-h each) as well as the two wait spectra. That is ≈ 7 core-h per new trajectory, ≈ 1 800–3 500 core-h more at W = 0 alone for 50–100 new states × 5 seeds.

## 6. What would make the run worthless as specified

1. **The W = 0 error with 50 states: σ_P ≈ 0.28–0.34 > 0.2.** By the Theorist's own clause, line 3 (W = 0 against W = 10) cannot be read, and the run gives only the W = 5 and W = 10 shares (σ_P ≈ 0.06–0.08). Fixing it means 2–3× the states at W = 0, which roughly doubles the cost.
2. `NV_state` other than `"same"`. "-X" or "+X" would X-measure and reset the NV on load: a reset, not a wait.
3. `hamiltonian.type` left at the default `full_H`: the wait would run with drive and coupling on (protocol C).
4. X(0) taken from anything other than the December `_n1` snapshot 1 of the same trajectories. The snapshot run loads exactly those states (same seeds and inits), so P is paired by construction. Mixing in states from other inits would break the pairing.
5. Not worthless but worth knowing: the cost is about twice the Theorist's figure, because packed nodes run the τ′ evolution 2–3× slower than one hour per spectrum.
