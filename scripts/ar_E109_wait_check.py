#!/usr/bin/env python3
"""E109 R5 (tier A): checks of the 72 L = 17 fine-wait results (results/hr_wait{lab}_L17_W{W}_Oc{oc}).

Each wait evolves the cycle-1 state with P1_only for one step of t_w (NV left alone), so per pair:
  1. completeness: 500 h5 per config (10 seeds 309-318 x inits 14-63), two time points each;
  2. length: times = [0, t_w] exactly;
  3. conservation: bath energy (P1-P1 + onsite) and NV energy unchanged over the wait (P1_only commutes with both
     only up to the Krylov tolerance; NV-P1 energy is not conserved and is not checked);
  4. start: every term at t = 0 equals the t = 0 point of the existing t_w = 100 wait (results/hr_wait100_...), which
     starts from the same state, and the last point of the cycle-1 run (results/<STATE_DIRS>) where that h5 is on disk
     (not for cycle1_state_L17_W0_Omega2.828, made by another run; the t_w = 100 comparison covers those pairs).
Reports, per wait, the max over its 9 configs x 500 pairs.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E109_wait_check.py
"""

import os
import sys

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from make_freq_sweep_configs import omega_of  # noqa: E402
from make_hole_relax_configs import STATE_DIRS  # noqa: E402
from make_hole_relax_fine_configs import WAITS  # noqa: E402

RES = os.path.join(REPO, "results")
PAIRS = [(r, i) for r in range(309, 319) for i in range(14, 64)]
TERMS = ("P1-P1 energy", "P1 onsite energy", "NV energy", "NV-P1 energy", "total energy")


def read(path: str) -> dict[str, np.ndarray]:
    """All datasets of one result file; 'P1 onsite energy' is zero where the run had no onsite term (W = 0)."""
    with h5py.File(path, "r") as f:
        d = {k: f[k][()] for k in f.keys() if isinstance(f[k], h5py.Dataset)}
    d.setdefault("P1 onsite energy", np.zeros_like(d["times"]))
    return d


def main() -> None:
    ok = True
    tol = {"length": 1e-12, "conservation": 1e-7, "start": 1e-10}
    print(f"{'t_w (us)':>9} {'files':>11} {'|len - t_w|':>12} {'bath, NV drift':>15} {'start vs cycle 1':>17} "
          f"{'start vs t_w=100':>17} {'(cycle-1 h5 used)':>18}")
    for tw, lab in WAITS.items():
        n, n_c1, d_len, d_cons, d_c1, d_100 = 0, 0, 0.0, 0.0, 0.0, 0.0
        for (W, mhz), src in STATE_DIRS.items():
            oc = omega_of(mhz)
            job = f"hr_wait{lab}_L17_W{W}_Oc{oc:.3f}"
            for r, i in PAIRS:
                p = os.path.join(RES, job, f"r{r}_i{i}.h5")
                if not os.path.exists(p):
                    continue
                n += 1
                h = read(p)
                p1 = os.path.join(RES, src, f"r{r}_i{i}.h5")
                c1 = read(p1) if os.path.exists(p1) else None      # cycle1_state_L17_W0_Omega2.828: no local h5
                n_c1 += c1 is not None
                w100 = read(os.path.join(RES, f"hr_wait100_L17_W{W}_Oc{oc:.3f}", f"r{r}_i{i}.h5"))
                d_len = max(d_len, float(np.max(np.abs(h["times"] - [0.0, tw]))))
                bath = h["P1-P1 energy"] + h["P1 onsite energy"]
                d_cons = max(d_cons, float(np.ptp(bath)), float(np.ptp(h["NV energy"])))
                for k in TERMS:
                    if c1 is not None:
                        d_c1 = max(d_c1, abs(h[k][0] - c1[k][-1]))
                    d_100 = max(d_100, abs(h[k][0] - w100[k][0]))
        good = (n == 9 * len(PAIRS) and d_len <= tol["length"] and d_cons <= tol["conservation"]
                and d_c1 <= tol["start"] and d_100 <= tol["start"])
        ok &= good
        print(f"{tw:>9.4g} {n:>5}/{9 * len(PAIRS):<5} {d_len:>12.1e} {d_cons:>15.1e} {d_c1:>17.1e} {d_100:>17.1e} {n_c1:>18}"
              f"  {'PASS' if good else 'FAIL'}")
    print(f"tolerances: length {tol['length']:.0e}, drift {tol['conservation']:.0e}, start {tol['start']:.0e}")
    print("ALL PASS" if ok else "SOME FAIL")


if __name__ == "__main__":
    main()
