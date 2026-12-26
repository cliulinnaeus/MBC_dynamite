#!/usr/bin/env python3
"""E109 R2 (tier A): checks of the L = 9 local test of the fine-wait hole relaxation (sim_configs/hole_relax_fine/local_hrf_*).

Runs checked (L = 9, W = 10, r309-310 x i14-15, cooled at Omega_c = 2.828 = 4.0 MHz):
    local_hrf_wait{0.391,50}_L9_W10            wait t_w = 0.390625 / 50 us directly from the cycle-1 state
                                               (local_cool1_pairwise_L9_W10_Oc2.828), P1_only, NV "same", saved
    local_hrf_detect_t{0.391,50}_L9_W10_reset{p,m}X   +-X probe on each waited state, full_H at Omega_c, 200 us
compared with the H2 runs on disk: local_hr_detect_t{0,100,200}_L9_W10_reset{p,m}X.

Checks
  1. Wait: (P1-P1 + onsite) and NV energy constant during the wait; wait starts at the end of cycle 1; length = t_w.
  2. Probe starts from the waited state: checked in Docker by scripts/ar_E109_local_reset_check.py (the X-basis reset
     projects the NV, which is entangled with the bath, so the bath energy at probe t = 0 is that of the
     conditional state, not the wait's last point).
  3. Probe reset paired with t_w = 0, 100, 200: same outcome per trajectory, reset probability equal to Krylov error.
  4. E_NV(0) = +-Omega/sqrt2 in every probe.
  5. (information) distance of each probe curve from the t_w = 0 curve: small at 0.39 us, larger at 50 and 100 us.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E109_local_check.py
"""

import os

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(REPO, "results")
PAIRS = [(r, i) for r in (309, 310) for i in (14, 15)]
WAITS = {"0.391": 0.390625, "50": 50.0}
OMEGA = 2.82842712474619


def f(job: str, r: int, i: int) -> h5py.File:
    return h5py.File(os.path.join(RES, job, f"r{r}_i{i}.h5"), "r")


def probe(tw: str, s: str) -> str:
    return f"local_hrf_detect_t{tw}_L9_W10_reset{s}X" if tw in WAITS else f"local_hr_detect_t{tw}_L9_W10_reset{s}X"


def main() -> None:
    ok = True

    def report(name: str, val: float, tol: float) -> None:
        nonlocal ok
        good = val <= tol
        ok &= good
        print(f"  {'PASS' if good else 'FAIL'} {name}: {val:.2e} (tol {tol:.0e})")

    print("1. wait: conservation, continuity, length")
    d_cons, d_cont, d_len = 0.0, 0.0, 0.0
    for lab, tw in WAITS.items():
        for r, i in PAIRS:
            c1 = f("local_cool1_pairwise_L9_W10_Oc2.828", r, i)
            h = f(f"local_hrf_wait{lab}_L9_W10", r, i)
            d_cons = max(d_cons, float(np.ptp(h["P1-P1 energy"][()] + h["P1 onsite energy"][()])),
                         float(np.ptp(h["NV energy"][()])))
            for k in ("P1-P1 energy", "P1 onsite energy", "NV energy", "NV-P1 energy"):
                d_cont = max(d_cont, abs(h[k][0] - c1[k][-1]))
            d_len = max(d_len, abs(h["times"][-1] - h["times"][0] - tw))
    report("max change of (P1-P1 + onsite) and of NV energy during the wait", d_cons, 1e-7)
    report("wait start vs end of cycle 1 (all terms)", d_cont, 1e-10)
    report("|wait length - t_w| (us)", d_len, 1e-12)

    print("2. probe starts from the waited state: see scripts/ar_E109_local_reset_check.py (Docker)")

    print("3. probe reset paired with t_w = 0, 100, 200")
    mism, dp = 0, 0.0
    tws = ["0", "0.391", "50", "100", "200"]
    for s in "pm":
        for r, i in PAIRS:
            at = [dict(f(probe(tw, s), r, i).attrs) for tw in tws]
            outs = [str(a.get("reset_outcome")) for a in at]
            mism += len(set(outs)) != 1
            dp = max(dp, float(np.ptp([a.get("reset_prob_X") for a in at])))
            if r == 309 and i == 14:
                print(f"    reset{s}X r{r}_i{i}: outcome {outs}, prob_X "
                      f"{[round(float(a.get('reset_prob_X')), 7) for a in at]}")
    report("trajectories with a different reset outcome across t_w (count)", mism, 0)
    report("spread of reset_prob_X across t_w", dp, 1e-7)

    print("4. E_NV(0) = +-Omega/sqrt2")
    d = 0.0
    for lab in WAITS:
        for s, sign in (("p", 1), ("m", -1)):
            for r, i in PAIRS:
                d = max(d, abs(f(probe(lab, s), r, i)["NV energy"][0] - sign * OMEGA / np.sqrt(2)))
    report("max |E_NV(0) -+ Omega/sqrt2|", d, 1e-9)

    print("5. (information) max |E_NV(t; t_w) - E_NV(t; t_w = 0)| over t, pairs, signs")
    for tw in ["0.391", "50", "100", "200"]:
        d = max(float(np.abs(f(probe(tw, s), r, i)["NV energy"][()] - f(probe("0", s), r, i)["NV energy"][()]).max())
                for s in "pm" for r, i in PAIRS)
        print(f"    t_w = {tw:>5} us: {d:.3e}")

    print("ALL PASS" if ok else "SOME CHECK FAILED")


if __name__ == "__main__":
    main()
