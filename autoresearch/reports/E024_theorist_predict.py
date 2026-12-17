"""E024 (Theorist): the stored echo against the mismatch delta between the earlier reset period and the read-out time.

Formulas over the 64 P1 z-configurations from the couplings only; nothing is evolved. Static tilt model:

    F_w(delta) = < w cos(w_b delta) > / < w >,   envelope |C_w| = | < w exp(i w_b delta) > | / < w >

for three weights w: s2 (uniform stored comb), s4 (the E018 packet), s4(1 - s2) (comb where the reset kicks most),
with s2 = sin^2(theta). Measured numbers typed in below are copied from E023_density_matrix.md (recorded echo S, kHz).

Usage: python autoresearch/reports/E024_theorist_predict.py   (host conda python, numpy only)
"""
from __future__ import annotations

import json
import os

import numpy as np

import E006_theorist_predict as P

W_NV = 4.0
# E023: seed -> (m=1, m=100, T'->T) at W = 10 and at W = 0
E023 = {309: ((-1.4, -5.2, 0.2), (-2.7, -16.4, 3.8)), 310: ((-0.8, -7.1, 0.1), (0.8, -21.8, 1.0)),
        311: ((-42.3, -140.3, -10.4), (-16.4, -115.5, -17.3)), 312: ((-0.6, -54.8, 14.1), (-1.8, -46.5, 20.7)),
        313: ((-18.1, -64.0, -7.5), (-38.6, -123.9, -15.1)), 314: ((-0.6, -4.4, -0.3), (-0.3, -6.0, 0.0)),
        315: ((-3.5, -14.9, -3.0), (-1.1, -24.8, -2.1)), 316: ((-4.3, -14.6, -3.3), (-17.5, -30.9, -16.4)),
        317: ((9.2, -17.8, 3.0), (-31.1, -53.0, -23.6)), 318: ((-6.5, -69.4, -14.7), (-11.5, -93.6, -27.5)),
        319: ((-2.8, -32.8, 3.6), (-7.2, -25.3, 0.6)), 320: ((4.5, -127.3, -5.5), (-46.8, -141.8, -63.3)),
        321: ((-43.6, -84.9, -7.0), (-61.7, -148.7, -47.2)), 322: ((-0.5, -3.8, -0.8), (-1.4, -6.0, -1.3)),
        323: ((-5.1, -12.5, -0.7), (-3.4, -10.5, -3.4))}

if __name__ == "__main__":
    d = np.arange(0, 40.0001, 0.01)                                  # us, shape (4001,)
    rows = []
    print("seed | f_tilt  first zero  F at half period | half-width of envelope (us): s2   s4   kick | F(40): s2    s4   kick | measured residual at 40: W=10   W=0")
    for seed in range(309, 324):
        J0 = P.couplings(seed)
        b = P.S @ (J0 / 4); wb = np.sqrt(W_NV ** 2 + 4 * b ** 2); s2 = 4 * b ** 2 / wb ** 2
        E = np.exp(1j * np.outer(d, wb))                             # (4001, 64)
        r = dict(seed=seed)
        for name, w in (("s2", s2), ("s4", s2 ** 2), ("kick", s2 ** 2 * (1 - s2))):
            C = E @ w / w.sum()
            env = np.abs(C); F = C.real
            below = np.nonzero(env < 0.5)[0]
            r[f"half_{name}"] = float(d[below[0]]) if below.size else 99.0
            r[f"F40_{name}"] = float(F[-1])
            r[f"env40_{name}"] = float(env[-1])
            r[f"env10_{name}"] = float(env[1000]); r[f"env20_{name}"] = float(env[2000])
            if name == "s2":
                z = np.nonzero(F < 0)[0][0]
                r["first_zero"] = float(d[z]); r["f_tilt"] = float((w * wb).sum() / w.sum() / (2 * np.pi))
                k = int(round(0.5 / r["f_tilt"] / 0.01)); r["F_half_period"] = float(F[k])
                r["F_curve_s2"] = [float(x) for x in F[::10]]        # step 0.1 us
        for W, i in ((10, 0), (0, 1)):
            s1, s100, sx = E023[seed][i]
            r[f"resid40_W{W}"] = (sx - s1) / (s100 - s1)
        rows.append(r)
        print(f"{seed} | {r['f_tilt']:5.2f}  {r['first_zero']:8.2f}  {r['F_half_period']:12.2f} | {r['half_s2']:22.1f} {r['half_s4']:5.1f} {r['half_kick']:5.1f} | "
              f"{r['F40_s2']:9.2f} {r['F40_s4']:5.2f} {r['F40_kick']:5.2f} | {r['resid40_W10']:24.2f} {r['resid40_W0']:6.2f}")
    rk = lambda v: np.argsort(np.argsort(v)).astype(float)
    for W in (10, 0):
        m = np.array([r[f"resid40_W{W}"] for r in rows])
        for name in ("s2", "s4", "kick"):
            p = np.array([r[f"F40_{name}"] for r in rows])
            print(f"W = {W:2d}, weight {name:4s}: Pearson(F(40), measured residual) = {np.corrcoef(p, m)[0, 1]:+.2f}, Spearman = {np.corrcoef(rk(p), rk(m))[0, 1]:+.2f}, "
                  f"same sign in {int((np.sign(p) == np.sign(m)).sum())} of 15, mean predicted {p.mean():+.2f}, measured {m.mean():+.2f}")
    print("envelope (weight s2) at 10, 20, 40 us per seed:")
    for r in rows:
        print(r["seed"], f"{r['env10_s2']:.2f} {r['env20_s2']:.2f} {r['env40_s2']:.2f}")
    json.dump(rows, open(os.path.join(P.REPO, "autoresearch/reports/E024_theorist_numbers.json"), "w"), indent=1)
