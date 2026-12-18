#!/usr/bin/env python3
"""E069 (Theorist): spread of the NV's tilt over the configurations of the P1, from the NV-P1 couplings alone.

For a P1 configuration s (s_i = +-1) the NV sees the field b_s = sum_i (J_0i / 4) s_i and precesses about an
axis tilted by theta_s, sin^2(theta_s) = 4 b_s^2 / (w^2 + 4 b_s^2), w = drive splitting (MHz). Probability of
+X after a cycle from -X: p(s) = sin^2(theta_s) * sin^2(w_b T / 2).

  fbar  = mean_s  sin^2(theta_s) / 2                      (precession phase averaged)
  V_avg = var_s   sin^2(theta_s) / 2                      (phase averaged: the bath moves during the cycle)
  V_frz = (3/8) mean_s sin^4(theta_s) - fbar^2            (phase definite and unrelated between configurations)
  Q0    = V_avg / (fbar (1 - fbar))                       click correlation C(1) if every click were tilt, the
                                                          configuration never changed, and the phase averaged
  Q10   = (V_avg + KAPPA (V_frz - V_avg)) / (fbar (1 - fbar))   the same with a share KAPPA = 0.2 of definite
                                                          phase. THE number of E069 for W = 10. KAPPA is read off
                                                          two seeds (313, 314 at L = 12) by hand: post hoc.

No bath Hamiltonian, no W, no data. Arithmetic on couplings; not a simulation.

Run:  python autoresearch/reports/E069_theorist_tilt.py l17            (L = 17 geometry, seeds 309-318)
      python autoresearch/reports/E069_theorist_tilt.py l12 324 336    (L = 12 realization files, seeds a..b)
"""
from __future__ import annotations

import itertools
import sys

import numpy as np

KAPPA = 0.2
DM = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"


def numbers(j0: np.ndarray, w: float) -> tuple[float, float, float, float, float]:
    """Return (fbar, V_avg, V_frz, Q0, Q10) for NV-P1 couplings j0 (MHz, shape (n,)) and drive splitting w (MHz)."""
    n = len(j0)
    s = np.array(list(itertools.product((-1.0, 1.0), repeat=n)))        # (2^n, n)
    b = s @ (j0 / 4.0)
    st = 4 * b ** 2 / (w ** 2 + 4 * b ** 2)                              # sin^2 theta, (2^n,)
    fbar = float(np.mean(st) / 2)
    v_avg = float(np.var(st / 2))
    v_frz = float(3 / 8 * np.mean(st ** 2) - fbar ** 2)
    d = fbar * (1 - fbar)
    return fbar, v_avg, v_frz, v_avg / d, (v_avg + KAPPA * (v_frz - v_avg)) / d


def j0_l12(seed: int) -> np.ndarray:
    """NV row of the Jzz block of the L = 12 realization file (couplings do not depend on W)."""
    lines = open(f"{DM}/R{seed}_N11_W10.txt").read().split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("Jzz"))
    return np.array(lines[i + 1].split(), float)[1:]


if __name__ == "__main__":
    if sys.argv[1] == "l17":
        sys.path.insert(0, __file__.rsplit("/", 1)[0])
        import E011_theorist_predict as P11
        for w in (2.0, 3.5, 4.5, 6.0):
            print(f"L = 17, w = {w} MHz\nseed   fbar    V_avg     V_frz      Q0      Q10")
            for seed in range(309, 319):
                f, va, vf, q, q10 = numbers(np.asarray(P11.geometry(seed)["J0"]).ravel(), w)
                print(f"{seed}  {f:.4f}  {va:.5f}  {vf:.5f}  {q:.4f}  {q10:.4f}")
    else:
        a, b_ = int(sys.argv[2]), int(sys.argv[3])
        print("L = 12, w = 4.0 MHz\nseed   fbar    V_avg     V_frz      Q0      Q10")
        for seed in range(a, b_ + 1):
            f, va, vf, q, q10 = numbers(j0_l12(seed), 4.0)
            print(f"{seed}  {f:.4f}  {va:.5f}  {vf:.5f}  {q:.4f}  {q10:.4f}")
