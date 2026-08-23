# Plan: ε-pilot for importance-sampled NV reset (pre-production)

Pick ε for the production 3-cycle N=1000 IS chain by a pilot sweep
ε ∈ {0.02, 0.05, 0.1, 0.2} (ε = 0 baseline = existing traj_conv data, W ≡ 1).
Scale: 2 H seeds (312, 313) × 100 Haar (init seeds 14–113) × 4 resets (cycles 2–5),
10 steps at dt = 20.0. All arms chain off existing `final_state/traj_conv_cycle1_*`
states (cycle-2 configs set `reset_sampling_chain_start: true`). CRN across arms via
`per_trajectory` reset policy. 3,200 pairs ≈ 125 CPU-h, chunked 20 pairs/task.

Selection criterion (per user): **per-Hamiltonian** variance ratio
R_h^{(n)}(ε) = V_h^{(n)}(ε) / V_h^{(n)}(0) with V_h = Var_a[W·O] (ddof=1) —
recommend ε with R_h < 1 consistently for BOTH seeds over n ≤ 2 (n ≤ 4 margin);
flag non-robust ε; never average over Hamiltonians; never score on rare-outcome counts.
Weight sanity: |W̄_h − 1| < 4·std_a(W)/√N_Haar, N_eff,h, max/min W, fallback count.

Full design: `.claude/plans/i-have-a-quantum-nifty-globe.md` (approved 2026-08-20).

## Checklist

- [x] 0. Plan approved
- [x] 1. `scripts/make_eps_pilot_configs.py` → 16 yamls `sim_configs/eps_pilot/`
- [x] 2. `scripts/cycle_chain.sh` + `scripts/cycle_chain_controller.sbatch`
      (generic serial cycle chain: submit → drain → filesystem check → resubmit ≤5 → next;
      chunk_sweep.sh gained HANDOFF_CMD/exit-75 + IS sidecar completeness check)
- [x] 3. `scripts/analyze_eps_pilot.py` (per-H V_h, R_h, W̄_h ± SE, N_eff,h,
      pathology; plots vs n; tables at n=2 (all five ε) and n=4 (IS arms only))
- [x] 4. Local smoke (Docker, L=11): 20-pair chain c1→{IS c2,c3 | baseline c2,c3},
      analyzer end-to-end on smoke output (7 PNGs + summary + recommendation);
      `cycle_chain.sh --dry-run` on real configs: 10 chunks of 20, sizing OK (47/60 min)
- [x] 5. Commit + push; `git pull` on cluster
- [x] 6. Cluster prereqs: 200 cycle-1 `.vec` verified; queue headroom OK
- [x] 7. Launched 4 controllers on `yao`; **all 4 chains complete 4/4 cycles
      2026-08-22, 3200/3200 pairs, zero failures**. Two operational fixes en route:
      `wait_chunk_sweep` drain poll now filters by user (jobid reuse collided with
      another user's job, `30c5600`), and task walltime 240 → 360 min after measuring
      76 s/step under four-arm yao contention (`4e92e76`)
- [x] 8. rsync `results/eps_pilot_*` local (3,200 h5)
- [x] 9. Analyzer run → 7 PNGs + `eps_pilot_summary.txt`.
      **Result: ε = 0.2 recommended** — R_h < 1 on all four P1 observables for BOTH
      H seeds at the production horizon n = 2, monotone in ε (so the optimum may lie
      above 0.2), weights healthy (worst N_eff 85.5/100 at n=4, |W̄−1| well inside
      4·SE, zero zero-weight fallbacks). Caveat: NV-sector variance *rises* sharply
      for r312 (R_h up to 51 at n=2) because W·O injects Var(W) into an observable
      that barely differs between branches — adopt ε>0 only when the P1 sector is
      the target.
- [x] 10. BENCHMARKS.md row (contention scaling, deadline-guard sizing); commit

## Next (production chain)

Run the 3-cycle N=1000 IS chain at **ε = 0.2** (`scripts/cycle_chain.sh`, 360-min
tasks). Optional first: a short ε ∈ {0.3, 0.4} arm at n ≤ 2 to see whether the
monotone trend continues before committing the production budget.
