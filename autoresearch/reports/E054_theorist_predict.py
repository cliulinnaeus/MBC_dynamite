#!/usr/bin/env python3
"""E054 (Theorist): how much of a label survives one cycle plus reset at L = 7, from the couplings.

No time evolution and no density matrix: three 64 x 64 diagonalizations per seed and matrix arithmetic.

Picture (branches of the NV). In a z-configuration s of the six P1 the NV has dressed states of energy -+ w_s/2,
w_s = sqrt(w^2 + 4 b_s^2), tilt theta_s (tan theta = 2 b_s / w). The reset state -X is cos(theta_s/2) |lower; s>
- sin(theta_s/2) |upper; s>. On each branch the bath moves under its own Hamiltonian
    H_-+ [s, s'] = H_B[s, s'] cos((theta_s - theta_s')/2)  -+  (w_s / 2) delta_ss'        (64 x 64 each)
and the flip-flops also connect the branches with V[s, s'] = H_B[s, s'] sin((theta_s - theta_s')/2).
With C = diag cos(theta/2), S = diag sin(theta/2), neglecting V:
    K_- = C e^{-i H_- T} C + S e^{-i H_+ T} S,      K_+ = S e^{-i H_- T} C - C e^{-i H_+ T} S.
Label = eigenstate |a> of H_- (the branch that carries most of the weight). If H_B commutes with the field these are
E040's labels and <a|K|a'> is diagonal: retention 1. In general the label survives a cycle plus reset with
    R_a = sum_sigma <|<a|K_sigma|a>|^2>_T
        = sum_a1 |C_aa1|^4 + sum_d |<a|S|d>|^4 + sum_a1 |S_aa1 C_a1a|^2 + sum_d |<a|C|d>|^2 |<d|S|a>|^2
(a1: eigenstates of H_-, d: of H_+; the average over the 41 periods removes the cross terms).
Loss through the branch coupling V (energy exchange with the NV), two-level estimate averaged over the periods:
    x_a = 1 - prod_d (1 - c_a 4 V_ad^2 / W_ad^2 <sin^2(W_ad T / 2)>_T),   W_ad^2 = (e_a - e_d)^2 + 4 V_ad^2.
Retention per reset of a seed: r = sum_a g_a R_a (1 - x_a) / sum_a g_a, comb weight g_a = <a|4 C^2 S^2|a>^2.
Prediction for the additive fit of E042 (b_j, j = 1 the last reset): b4/b1 = r^3.

Run: OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python autoresearch/reports/E054_theorist_predict.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E040_theorist_predict as E40  # noqa: E402  (read, bath_h, S, W_NV, PERIODS)

S6, W_NV, PERIODS = E40.S, E40.W_NV, E40.PERIODS
# E042 report (seen): additive fit, W = 10, seeds 309-313: b1..b4
B_SEEN = {309: (37.0, 33.4, 31.2, 29.4), 310: (39.1, 36.6, 35.4, 33.9), 311: (240.8, 191.9, 144.3, 122.9),
          312: (79.5, 46.1, 35.9, 29.7), 313: (202.1, 195.9, 171.2, 164.5)}
# K6 (E017, seen): g = (dE+ - dE-)/static at W = 10, m = 1
G_K6 = {309: 0.59, 310: 0.69, 311: 0.44, 312: 0.37, 313: 0.60, 314: 0.34, 315: 0.42, 316: 0.57, 317: 0.73,
        318: 0.50, 319: 0.63, 320: 0.58, 321: 0.37, 322: 0.20, 323: 0.16}


def retention(seed: int, W: int) -> dict:
    Jzz, Jpm, w = E40.read(seed, W)
    HB = E40.bath_h(Jzz, Jpm, w)                                  # (64, 64), z basis
    b = S6 @ (Jzz[0, 1:] / 4)
    wb = np.sqrt(W_NV ** 2 + 4 * b ** 2)
    th = np.arctan2(2 * b, W_NV)                                  # tilt, sign of b kept
    dth = (th[:, None] - th[None, :]) / 2
    Hm = HB * np.cos(dth) - np.diag(wb / 2)
    Hp = HB * np.cos(dth) + np.diag(wb / 2)
    V = HB * np.sin(dth)
    em, Um = np.linalg.eigh(Hm)                                   # columns: |a>
    ep, Up = np.linalg.eigh(Hp)                                   # columns: |d>
    C, Sg = np.cos(th / 2), np.sin(th / 2)
    Caa = Um.T @ (C[:, None] * Um)                                # <a|C|a1>
    Saa = Um.T @ (Sg[:, None] * Um)
    Cad = Um.T @ (C[:, None] * Up)                                # <a|C|d>
    Sad = Um.T @ (Sg[:, None] * Up)
    R = (Caa ** 4).sum(1) + (Sad ** 4).sum(1) + (Saa ** 2 * Caa.T ** 2).sum(1) + (Cad ** 2 * Sad ** 2).sum(1)
    Pp = ((Saa ** 2) * (Caa.T ** 2)).sum(1) + ((Cad ** 2) * (Sad ** 2)).sum(1)      # P(+ and back in a), period mean
    Pp_tot = 2 * np.einsum("sa,s,sa->a", Um, (C * Sg) ** 2, Um)                      # P(+ | a), period mean
    Rplus = Pp / np.maximum(Pp_tot, 1e-300)                                          # label kept, given outcome +
    Rminus = ((Caa ** 4).sum(1) + (Sad ** 4).sum(1)) / np.maximum(1 - Pp_tot, 1e-300)
    # branch coupling
    Vad = Um.T @ V @ Up
    W2 = (em[:, None] - ep[None, :]) ** 2 + 4 * Vad ** 2
    Wr = np.sqrt(W2)
    s2 = np.mean(np.sin(Wr[None] * PERIODS[:, None, None] / 2) ** 2, 0)
    ca = np.einsum("sa,s,sa->a", Um, C ** 2, Um)                                     # weight of |a> on the lower branch
    p = ca[:, None] * 4 * Vad ** 2 / np.maximum(W2, 1e-300) * s2
    x = 1 - np.prod(1 - np.clip(p, 0, 1), 1)
    g = (4 * np.einsum("sa,s,sa->a", Um, (C * Sg) ** 2, Um)) ** 2                    # comb weight
    av = lambda q: float((g * q).sum() / g.sum())
    ipr = float(((Um ** 2) ** 2).sum(0).mean())
    ov = np.abs(Um.T @ Up) ** 2                                                      # |<a|d>|^2
    return dict(r_BO=av(R), r_x=av(1 - x), r=av(R * (1 - x)), r_plus=av(Rplus), r_minus=av(Rminus),
                r_unweighted=float(R.mean()), x_mean=float(x.mean()), ipr=ipr, branch_overlap=av(ov.max(1)),
                sin2=float((4 * (C * Sg) ** 2).mean()))


if __name__ == "__main__":
    out: dict = {}
    for W in (10, 0):
        print(f"\nW = {W}:  seed  r_BO  r_x   r = r_BO(1-x)  r|+   r|-   r^3   overlap of branches  ipr  <sin^2>" + ("   seen: per step (b4/b1)^(1/3), b2/b1, b4/b1 | K6 g" if W == 10 else ""))
        for seed in range(309, 324):
            q = retention(seed, W)
            out[f"W{W}_r{seed}"] = q
            extra = ""
            if W == 10:
                if seed in B_SEEN:
                    bb = B_SEEN[seed]
                    extra = f"   {(bb[3] / bb[0]) ** (1 / 3):.3f}  {bb[1] / bb[0]:.2f}  {bb[3] / bb[0]:.2f}"
                extra += f" | {G_K6[seed]:.2f}"
            print(f"   r{seed}  {q['r_BO']:.3f} {q['r_x']:.3f} {q['r']:.3f}        {q['r_plus']:.3f} {q['r_minus']:.3f} {q['r'] ** 3:.2f}   "
                  f"{q['branch_overlap']:.3f}              {q['ipr']:.2f} {q['sin2']:.3f}{extra}")
    json.dump(out, open(os.path.join(HERE, "E054_theorist_numbers.json"), "w"), indent=1)
