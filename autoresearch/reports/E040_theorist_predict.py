#!/usr/bin/env python3
"""E040 (Theorist): echo at t = T per history of reset outcomes at L = 7, stored-comb (label) picture.

Not a simulation of the experiment: the NV is never evolved against the bath and no density matrix is propagated.
The only matrix diagonalized is the 64 x 64 P1-only Hamiltonian (as in E020), to get the part of the NV's field
that is constant in time.

Labels and their static field (two variants):
  Z : the 64 z-configurations s,                 b_s = sum_i (J0i/4) s_i                (E014; upper bound, g = 1)
  E : the 64 eigenstates n of the P1-only H,     b_n = <n| B |n> = sum_s |<n|s>|^2 b_s   (central, couplings alone)
Per label, NV from -X in the field (w/2) sx + b sz:  w_b = sqrt(w^2 + 4 b^2), sin^2 = 4 b^2 / w_b^2,
  E_label(t) = -(w/2) [cos^2 + sin^2 cos(w_b t)],     p+(label) = sin^2 sin^2(w_b T / 2),   p- = 1 - p+.
A reset with outcome sigma multiplies the weight of each label by p_sigma (labels never change: retention 1).
  P(history)        = < prod_k p_{sigma_k} >                      (uniform prior over labels)
  echo(history)     = sum_label weight * stat(E_label) / sum weight
  P(+ next | hist)  = sum weight * p+ / sum weight
stat = value at t = T minus the mean over T +- 10 us on the 0.2 us grid (read-out of K6), then the plain mean over
the 41 periods T = 120, 124, ..., 280 us. Also given: the mean over periods weighted by P(history; T).

Calibrated variant E+ (two numbers per seed and W, both from K6 = E017, one reset, already seen):
  eps   : label-independent extra probability of +, so that P+ equals the measured one (0 if the model is above);
  kappa : scale on the comb part of the signal, so that dE+ - dE- at one reset equals the measured one.

Run: OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python autoresearch/reports/E040_theorist_predict.py
"""
from __future__ import annotations

import itertools
import json
import os

import numpy as np

REAL = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"
HERE = os.path.dirname(os.path.abspath(__file__))
W_NV = 4.0                                             # sqrt2 * Omega, MHz (repo convention, no 2 pi)
PERIODS = np.arange(120.0, 280.01, 4.0)                # (41,)
D = np.arange(-10.0, 10.01, 0.2)                       # (101,)
S = np.array(list(itertools.product([1, -1], repeat=6)), dtype=float)     # (64, 6)

# K6 / E017, one reset (m = 1): P+, dE+, dE-, S  (kHz).  W = 10: seeds 309-323.  W = 0: seeds 309-313.
K6 = {10: {309: (0.059, 68.6, -5.7, -1.4), 310: (0.061, 98.5, -7.3, -0.8), 311: (0.421, 303.6, -293.4, -42.3),
           312: (0.169, 119.1, -24.5, -0.6), 313: (0.304, 390.6, -196.1, -18.1), 314: (0.029, 19.6, -1.1, -0.6),
           315: (0.063, 60.6, -7.8, -3.5), 316: (0.063, 76.7, -9.8, -4.3), 317: (0.138, 278.2, -33.8, 9.2),
           318: (0.211, 156.9, -49.8, -6.5), 319: (0.140, 238.3, -42.4, -2.9), 320: (0.458, 510.0, -421.1, 4.5),
           321: (0.258, 120.3, -100.0, -43.6), 322: (0.022, 4.6, -0.6, -0.5), 323: (0.036, -0.8, -5.2, -5.1)},
      0: {309: (0.073, 17.9, -4.3, -2.7), 310: (0.060, 64.9, -3.2, 0.8), 311: (0.438, 176.0, -165.9, -16.4),
          312: (0.160, 71.1, -15.7, -1.8), 313: (0.294, 291.4, -175.9, -38.6)}}
# D2: recorded (non-selective) sharp echo at L = 7, W = 10, kHz, m = 1, 10, 100, 1000
D2 = {309: (-1.4, -4.0, -5.2, -8.0), 310: (-0.8, -3.8, -7.1, -8.8), 311: (-42.3, -88.0, -140.3, -157.8),
      312: (-0.6, -32.9, -54.8, -50.8), 313: (-18.1, -49.4, -64.0, -73.9)}


def read(seed: int, W: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Jzz (7, 7), Jpm (7, 7), w (6,) in MHz from an exported realization file of the density-matrix arm."""
    L = open(os.path.join(REAL, f"R{seed}_N6_W{W}.txt")).read().split("\n")

    def block(key: str, n: int) -> np.ndarray:
        k = next(i for i, l in enumerate(L) if l.startswith(key))
        return np.array([[float(x) for x in l.split()] for l in L[k + 1:k + 1 + n]])
    w = block("w ", 1)[0] if any(l.startswith("w ") for l in L) else np.zeros(6)
    return block("Jzz", 7), block("Jpm", 7), w


def bath_h(Jzz: np.ndarray, Jpm: np.ndarray, w: np.ndarray) -> np.ndarray:
    """P1-only Hamiltonian in the z-configuration basis, shape (64, 64). Same as E020."""
    H = np.diag(S @ (w / 2))
    for i, j in itertools.combinations(range(6), 2):
        H += np.diag(Jzz[i + 1, j + 1] / 4 * S[:, i] * S[:, j])
        for a in range(64):
            if S[a, i] == 1 and S[a, j] == -1:
                t = S[a].copy(); t[i], t[j] = -1, 1
                b = int(np.nonzero((S == t).all(1))[0][0])
                H[a, b] += Jpm[i + 1, j + 1]; H[b, a] += Jpm[i + 1, j + 1]
    return H


def tables(b: np.ndarray, eps: float = 0.0, kappa: float = 1.0, mmax: int = 4) -> dict:
    """All histories up to mmax resets for labels with static fields b (n_labels,). Energies in kHz."""
    wb = np.sqrt(W_NV ** 2 + 4 * b ** 2)
    s2 = 4 * b ** 2 / wb ** 2
    t = PERIODS[:, None, None] + D[None, None, :]                                   # (41, 1, 101)
    e_const = -1e3 * (W_NV / 2) * (1 - s2)[None, :, None]
    e_osc = -1e3 * (W_NV / 2) * s2[None, :, None] * np.cos(wb[None, :, None] * t)   # (41, n, 101)
    e = e_const + kappa * e_osc
    stat = e[:, :, D.size // 2] - e.mean(-1)                                        # (41, n)
    pp = np.clip(s2[None, :] * np.sin(np.outer(PERIODS, wb) / 2) ** 2 + eps, 0, 1)  # (41, n)
    out = {"": dict(P=1.0, echo=float(stat.mean(1).mean()), Pnext=float(pp.mean(1).mean()),
                    Pnext_ratio=float(pp.mean()))}
    for m in range(1, mmax + 1):
        for h in itertools.product("+-", repeat=m):                                # oldest reset first
            wgt = np.ones_like(pp)
            for c in h:
                wgt = wgt * (pp if c == "+" else 1 - pp)
            PT = wgt.mean(1)                                                        # (41,) probability per period
            eT = (wgt * stat).sum(1) / wgt.sum(1)
            qT = (wgt * pp).sum(1) / wgt.sum(1)
            out["".join(h)] = dict(P=float(PT.mean()), echo=float(eT.mean()), echo_sd_T=float(eT.std()),
                                   echo_Pw=float((PT * eT).sum() / PT.sum()), Pnext=float(qT.mean()),
                                   Pnext_ratio=float((PT * qT).sum() / PT.sum()), Pmin_T=float(PT.min()))
    return out


def labels(seed: int, W: int) -> tuple[np.ndarray, np.ndarray, float]:
    """Static fields of the z-configurations and of the bath eigenstates, each (64,), and the mean IPR."""
    Jzz, Jpm, w = read(seed, W)
    bz = S @ (Jzz[0, 1:] / 4)
    O = np.linalg.eigh(bath_h(Jzz, Jpm, w))[1].T ** 2                               # O[n, s]
    return bz, O @ bz, float((O ** 2).sum(1).mean())


def calibrate(bE: np.ndarray, k6: tuple[float, float, float, float]) -> tuple[float, float]:
    """eps and kappa of variant E+ from the one-reset numbers of K6."""
    t0 = tables(bE, mmax=1)
    eps = max(0.0, k6[0] - t0["+"]["P"])
    t1 = tables(bE, eps=eps, mmax=1)
    kappa = (k6[1] - k6[2]) / (t1["+"]["echo"] - t1["-"]["echo"])
    return eps, float(kappa)


if __name__ == "__main__":
    res: dict = {}
    for W in (10, 0):
        for seed in range(309, 324):
            bz, bE, ipr = labels(seed, W)
            r = dict(ipr=ipr, Z=tables(bz), E=tables(bE))
            k6 = K6[W].get(seed)
            if k6 is not None:
                eps, kappa = calibrate(bE, k6)
                r["Eplus"] = tables(bE, eps=eps, kappa=kappa)
                r["calib"] = dict(eps=eps, kappa=kappa, K6=dict(P_plus=k6[0], dE_plus=k6[1], dE_minus=k6[2], S=k6[3]))
            res[f"W{W}_r{seed}"] = r
    json.dump(res, open(os.path.join(HERE, "E040_theorist_numbers.json"), "w"), indent=1)

    # ---- printed summary ----
    print("One reset, model against K6 (not blind): P+ | dE+ | dE- | g = (dE+ - dE-)/static(Z)")
    for W in (10, 0):
        gE, gM = [], []
        for seed in range(309, 324):
            r = res[f"W{W}_r{seed}"]
            if "calib" not in r:
                continue
            k = r["calib"]["K6"]; z, e = r["Z"], r["E"]
            stat = z["+"]["echo"] - z["-"]["echo"]
            gE.append((e["+"]["echo"] - e["-"]["echo"]) / stat); gM.append((k["dE_plus"] - k["dE_minus"]) / stat)
            print(f"W{W:<2d} r{seed}: P+ Z {z['+']['P']:.3f} E {e['+']['P']:.3f} meas {k['P_plus']:.3f} | dE+ Z {z['+']['echo']:+7.1f} "
                  f"E {e['+']['echo']:+7.1f} meas {k['dE_plus']:+7.1f} | dE- Z {z['-']['echo']:+7.1f} E {e['-']['echo']:+7.1f} "
                  f"meas {k['dE_minus']:+7.1f} | g E {gE[-1]:.2f} meas {gM[-1]:.2f} | ipr {r['ipr']:.2f} eps {r['calib']['eps']:.3f} "
                  f"kappa {r['calib']['kappa']:.2f} | m=0 stat Z {z['']['echo']:+.1f} E {e['']['echo']:+.1f}")
        rk = lambda v: np.argsort(np.argsort(v)).astype(float)
        print(f"   W = {W}: Spearman(g_E, g measured) = {np.corrcoef(rk(np.array(gE)), rk(np.array(gM)))[0, 1]:.2f}, "
              f"median g_E {np.median(gE):.2f}, measured {np.median(gM):.2f}, median measured/g_E {np.median(np.array(gM) / np.array(gE)):.2f}")
    for W in (10, 0):
        for seed in range(309, 314):
            r = res[f"W{W}_r{seed}"]
            print(f"\n=== W = {W}, r{seed}: eps {r['calib']['eps']:.3f}, kappa {r['calib']['kappa']:.2f} ===")
            print("history     P(E)    P(E+)   echo E   echo E+  (P-wtd E+)  sd_T(E+)  P(+next) E   E+    echo Z")
            for h in r["E"]:
                if h == "":
                    continue
                e, p, z = r["E"][h], r["Eplus"][h], r["Z"][h]
                print(f"{h:<8s} {e['P']:8.2e} {p['P']:8.2e} {e['echo']:+8.1f} {p['echo']:+8.1f} {p['echo_Pw']:+9.1f} {p['echo_sd_T']:8.1f}"
                      f"   {e['Pnext']:.3f}  {p['Pnext']:.3f}  {z['echo']:+8.1f}")
            p = r["Eplus"]
            for m in range(1, 5):
                hs = ["".join(h) for h in itertools.product("+-", repeat=m)]
                print(f"   m = {m}: sum P = {sum(p[h]['P'] for h in hs):.6f}; Born-weighted echo (plain means) "
                      f"{sum(p[h]['P'] * p[h]['echo'] for h in hs):+.2f} against model m = 0 level {p['']['echo']:+.2f}")
