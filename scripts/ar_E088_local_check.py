#!/usr/bin/env python3
"""E088 (tier A): checks of the L = 9 local test of the hole-relaxation chain (sim_configs/hole_relax/local_hr_*).

Chain: cycle-1 state (local_cool1_pairwise_L9_W10_Oc2.828, r309-310 x i14-15) -> wait 100 us with the bath alone
(P1_only, NV_state same, saved) -> wait another 100 us (chained, saved) -> on each state (t_w = 0, 100, 200): the
P1 spectrum (autocorr of B_loc at snapshot 0) and the +-X probe (full_H, reset to +-X, 200 us).

Checks
  1. Wait: bath energy (P1-P1 + onsite) and the NV energy constant during the wait; wait start = end of cycle 1.
  2. Chained states = one in-run evolution: C(tau) from the saved 100 / 200 us states vs the in-run snapshots.
  3. t_w = 0: the spectrum config (P1_only) reproduces the D1 pattern (full_H) at snapshot 0.
  4. Probe reset: same outcome and probability at t_w = 0, 100, 200 for each trajectory (paired).
  5. Reset order: reset-then-wait gives the same probe curves as wait-then-reset.
  6. The wait changes the spectrum (C at t_w = 100 differs from t_w = 0).
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E088_local_check.py
"""

import glob
import os
import re

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(REPO, "results")
PAIRS = [(r, i) for r in (309, 310) for i in (14, 15)]


def f(job: str, r: int, i: int) -> h5py.File:
    return h5py.File(os.path.join(RES, job, f"r{r}_i{i}.h5"), "r")


def main() -> None:
    ok = True

    def report(name: str, val: float, tol: float) -> None:
        nonlocal ok
        good = val <= tol
        ok &= good
        print(f"  {'PASS' if good else 'FAIL'} {name}: {val:.2e} (tol {tol:.0e})")

    jobs = sorted({os.path.basename(d) for d in glob.glob(os.path.join(RES, "local_hr_*"))})
    for j in jobs:
        n = len([p for p in os.listdir(os.path.join(RES, j)) if re.match(r"r\d+_i\d+\.h5$", p)])
        print(f"{j}: {n} files")
        ok &= n == 4

    print("1. wait: conservation and continuity")
    d_cons, d_cont = 0.0, 0.0
    for r, i in PAIRS:
        c1 = f("local_cool1_pairwise_L9_W10_Oc2.828", r, i)
        for w in ("local_hr_wait100_L9_W10", "local_hr_wait200_L9_W10"):
            h = f(w, r, i)
            # H = H_P1 in the wait: P1-P1 and onsite trade energy (flip-flop vs random fields), their sum is
            # conserved; <sigma^x_0> has no dynamics. Tolerance = Krylov (MFN) accuracy over 100 us.
            d_cons = max(d_cons, float(np.ptp(h["P1-P1 energy"][()] + h["P1 onsite energy"][()])))
            d_cons = max(d_cons, float(np.ptp(h["NV energy"][()])))
        h = f("local_hr_wait100_L9_W10", r, i)
        for k in ("P1-P1 energy", "P1 onsite energy", "NV energy", "NV-P1 energy"):
            d_cont = max(d_cont, abs(h[k][0] - c1[k][-1]))
    report("max change of (P1-P1 + onsite) and of NV energy during the wait", d_cons, 1e-7)
    report("wait start vs end of cycle 1 (all terms)", d_cont, 1e-10)

    print("2. chained saved states vs in-run snapshots")
    d = 0.0
    for r, i in PAIRS:
        ci = f("local_hr_inrun_L9_W10", r, i)["autocorr/default/C"][()]
        for k, tw in enumerate((100, 200)):
            cs = f(f"local_hr_spec_t{tw}_L9_W10", r, i)["autocorr/default/C"][0]
            d = max(d, float(np.abs(cs - ci[k]).max()))
    report("max |C_saved - C_inrun|", d, 1e-8)

    print("3. t_w = 0: spectrum config vs D1 pattern")
    d = 0.0
    for r, i in PAIRS:
        a = f("local_hr_spec_t0_L9_W10", r, i)["autocorr/default/C"][0]
        b = f("local_hr_specref_t0_L9_W10", r, i)["autocorr/default/C"][0]
        d = max(d, float(np.abs(a - b).max()))
    report("max |C(P1_only) - C(full_H)| at snapshot 0", d, 1e-12)

    print("4. probe reset paired across t_w")
    mism, dp = 0, 0.0
    for s in ("p", "m"):
        for r, i in PAIRS:
            at = [dict(f(f"local_hr_detect_t{tw}_L9_W10_reset{s}X", r, i).attrs) for tw in (0, 100, 200)]
            outs = [a.get("reset_outcome") for a in at]
            mism += len(set(map(str, outs))) != 1
            dp = max(dp, float(np.ptp([a.get("reset_prob_X") for a in at])))
            if r == 309 and i == 14:
                print(f"    reset{s}X r{r}_i{i}: outcome {outs}, prob_X {[round(float(a.get('reset_prob_X')), 6) for a in at]}")
    report("trajectories with different reset outcome across t_w (count)", mism, 0)
    report("spread of reset_prob_X across t_w (Krylov error of the wait)", dp, 1e-7)

    print("5. reset order: reset-then-wait vs wait-then-reset (+X probe at t_w = 100)")
    d = 0.0
    for r, i in PAIRS:
        a = f("local_hr_resetfirst_detect_L9_W10_resetpX", r, i)
        b = f("local_hr_detect_t100_L9_W10_resetpX", r, i)
        for k in ("NV energy", "NV-P1 energy", "P1-P1 energy", "P1 onsite energy"):
            d = max(d, float(np.abs(a[k][()] - b[k][()]).max()))
    report("max |difference| of the probe curves (Krylov error)", d, 1e-7)

    print("6. the wait changes the spectrum")
    d = 0.0
    for r, i in PAIRS:
        a = f("local_hr_spec_t0_L9_W10", r, i)["autocorr/default/C"][0]
        b = f("local_hr_spec_t100_L9_W10", r, i)["autocorr/default/C"][0]
        d = max(d, float(np.abs(a - b).max()))
    print(f"  max |C(t_w = 100) - C(t_w = 0)| = {d:.3e} (should be clearly > 0)")
    ok &= d > 1e-4

    print("ALL PASS" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
