#!/usr/bin/env python3
"""Checks of the local L = 9 runs of the cooling-frequency sweep (plan.md 2026-12-14, step F2).

Run the 11 configs of sim_configs/freq_sweep/local.txt first, in list order (Docker):

    python submit_jobs.py sim_configs/freq_sweep/<config>.yaml --local N    # N = 2 for the autocorr configs

then, on the host (pure numpy / h5py, no dynamite):

    python tests/freq_sweep_local_check.py

Checks, for W = 10 and W = 0 at sqrt2*Omega_c = 3.0 MHz:
  T1  cooling run -> probe chain: E_NV(0) = -/+ Omega/sqrt2 for the cooling run and the +/-X probes,
      total energy conserved, state norm 1.
  T2  state loading with NV_state "same": every observable at t = 0 of the from-state run equals the last
      point of the cooling run.
  T3  autocorrelation from the saved state = in-run snapshot at t = 200 us of a fresh run (the December
      method), and it is not the Haar-state C (the cooled state really was loaded).
and for the bond-resolved run (W = 10, Omega = 2 sqrt2, CPU noshell + prune_zeros):
  T4  bond sums equal the collective energies; the parts add up to the total energy; the saved state equals
      the December state of the same seeds made without pairwise observables (if present on disk).
"""

import os
import sys

import h5py
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = [(r, i) for r in (309, 310) for i in (14, 15)]
OBS = ["NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1-P1 energy", "total energy"]
OMEGA = 3.0 / 2 ** 0.5                 # cooling and detection Rabi frequency of the local chain
TOL_EXACT = 1e-10                      # quantities that must agree to solver precision
TOL_C = 1e-8                           # plan F2: autocorrelation from state vs in-run snapshot

failures: list[str] = []


def load(job: str, r: int, i: int) -> dict[str, np.ndarray]:
    """All datasets of results/<job>/r{r}_i{i}.h5, keyed by their full h5 path."""
    out: dict[str, np.ndarray] = {}
    with h5py.File(os.path.join(ROOT, "results", job, f"r{r}_i{i}.h5"), "r") as f:
        f.visititems(lambda n, o: out.__setitem__(n, o[()]) if isinstance(o, h5py.Dataset) else None)
    return out


def state(job: str, r: int, i: int) -> np.ndarray:
    """Saved dynamite state as a complex vector, shape (2**L,). PETSc binary: 8-byte header, big-endian."""
    return np.fromfile(os.path.join(ROOT, "final_state", job, f"r{r}_i{i}.psi.vec"), dtype=">c16", offset=8)


def check(label: str, value: float, tol: float, at_least: bool = False) -> None:
    ok = value >= tol if at_least else value <= tol
    print(f"  {'ok  ' if ok else 'FAIL'}  {label}: {value:.2e} ({'>=' if at_least else '<='} {tol:.0e})")
    if not ok:
        failures.append(label)


def chain_checks(W: int) -> None:
    obs = OBS + (["P1 onsite energy"] if W else [])
    cool = f"local_cool1_L9_W{W}_Oc2.121"
    e0 = norm = cons = load_diff = traj = dC = 0.0
    cmax = 0.0
    for r, i in PAIRS:
        c = load(cool, r, i)
        s1 = load(f"local_nv_field_autocorr_L9_W{W}_Oc2.121_s1", r, i)
        ref = load(f"local_nv_field_autocorr_L9_W{W}_Oc2.121_ref", r, i)
        assert ("P1 onsite energy" in c) == bool(W), "onsite dataset must exist only with disorder"
        e0 = max(e0, abs(c["NV energy"][0] + OMEGA / 2 ** 0.5))
        norm = max(norm, abs(np.linalg.norm(state(cool, r, i)) - 1.0))
        cons = max(cons, float(np.ptp(c["total energy"])))
        load_diff = max(load_diff, max(abs(s1[k][0] - c[k][-1]) for k in obs))
        traj = max(traj, max(float(np.abs(ref[k] - c[k]).max()) for k in obs))
        C_state, C_run = s1["autocorr/default/C"], ref["autocorr/default/C"]      # (1, n_tprime) each
        assert s1["autocorr/snapshot_times"][0] == 0.0 and ref["autocorr/snapshot_times"][0] == 200.0
        assert np.array_equal(s1["autocorr/tprime"], ref["autocorr/tprime"])
        dC = max(dC, float(np.abs(C_state - C_run).max()))
        cmax = max(cmax, float(np.abs(C_run).max()))
    print(f"W = {W}: cooling run at Omega_c = {OMEGA:.4f}")
    check("T1 |E_NV(0) + Omega/sqrt2|, cooling run", e0, TOL_EXACT)
    check("T1 | |psi(200)| - 1 |", norm, TOL_EXACT)
    check("T1 total-energy ptp, cooling run", cons, TOL_EXACT)
    check("T2 |obs(0) from state - obs(200) of cooling run|", load_diff, TOL_EXACT)
    check("T3 reference run vs cooling run, all observables", traj, TOL_EXACT)
    check(f"T3 |C from state - C in-run| (max |C| = {cmax:.2f})", dC, TOL_C)
    for sign, tag in ((+1, "p"), (-1, "m")):
        e0 = cons = 0.0
        for r, i in PAIRS:
            p = load(f"local_detect_W{W}_Oc2.121_Od2.121_reset{tag}X", r, i)
            e0 = max(e0, abs(p["NV energy"][0] - sign * OMEGA / 2 ** 0.5))
            cons = max(cons, float(np.ptp(p["total energy"])))
        name = "+X" if sign > 0 else "-X"
        check(f"T1 |E_NV(0) - ({name[0]}Omega/sqrt2)|, probe {name}", e0, TOL_EXACT)
        check(f"T1 total-energy ptp, probe {name}", cons, TOL_EXACT)
    # The loaded state is the cooled one, not the Haar state: C_1 differs from the December local C_0
    # (same seeds, W = 10; C_0 does not depend on Omega).
    old = "local_nv_field_autocorr_L9"
    if W == 10 and os.path.isdir(os.path.join(ROOT, "results", old)):
        diff = 0.0
        for r, i in PAIRS:
            d = load(old, r, i)
            new = load(f"local_nv_field_autocorr_L9_W{W}_Oc2.121_s1", r, i)
            k0 = int(np.argmin(np.abs(d["autocorr/snapshot_times"])))
            # The old run may use a coarser t' grid: compare on the t' values both grids contain.
            t_old, t_new = np.round(d["autocorr/tprime"], 9), np.round(new["autocorr/tprime"], 9)
            _, i_old, i_new = np.intersect1d(t_old, t_new, return_indices=True)
            if len(i_old) < 10:
                continue
            C0, C1 = d["autocorr/default/C"][k0][i_old], new["autocorr/default/C"][0][i_new]
            diff = max(diff, float(np.abs(C1 - C0).max()))
        if diff > 0.0:
            check("T3 |C_1 from state - C_0 of the Haar state| (must differ)", diff, 1e-4, at_least=True)


def pairwise_checks() -> None:
    job = "local_cool1_pairwise_L9_W10_Oc2.828"
    zz = pm = nv = parts = cons = 0.0
    for r, i in PAIRS:
        d = load(job, r, i)
        assert d["pairwise/P1-P1/ZZ"].shape == (28, 101) and d["pairwise/NV-P1/ZZ"].shape == (8, 101)
        zz = max(zz, float(np.abs(d["pairwise/P1-P1/ZZ"].sum(0) - d["P1-P1 ZZ"]).max()))
        pm = max(pm, float(np.abs(d["pairwise/P1-P1/pm"].sum(0) - d["P1-P1 flip-flop"]).max()))
        nv = max(nv, float(np.abs(d["pairwise/NV-P1/ZZ"].sum(0) - d["NV-P1 energy"]).max()))
        total = d["NV energy"] + d["NV-P1 energy"] + d["P1-P1 energy"] + d["P1 onsite energy"]
        parts = max(parts, float(np.abs(total - d["total energy"]).max()))
        cons = max(cons, float(np.ptp(d["total energy"])))
    print("Bond-resolved run, W = 10, Omega = 2 sqrt2 (CPU noshell + prune_zeros)")
    check("T4 |sum of P1-P1 ZZ bonds - collective|", zz, TOL_EXACT)
    check("T4 |sum of P1-P1 flip-flop bonds - collective|", pm, TOL_EXACT)
    check("T4 |sum of NV-P1 bonds - collective|", nv, TOL_EXACT)
    check("T4 |sum of parts - total energy|", parts, TOL_EXACT)
    check("T4 total-energy ptp", cons, TOL_EXACT)
    old = "local_cycle1_state_L9_ref100"        # December: same seeds and H, 100 steps of dt = 2, no pairwise
    if os.path.isdir(os.path.join(ROOT, "final_state", old)):
        ov = max(abs(1.0 - abs(np.vdot(state(old, r, i), state(job, r, i)))) for r, i in PAIRS)
        check(f"T4 1 - |<psi|psi_December>| ({old})", ov, TOL_EXACT)


def main() -> int:
    for W in (10, 0):
        chain_checks(W)
    pairwise_checks()
    print("\nALL PASS" if not failures else f"\n{len(failures)} FAILED: {failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
