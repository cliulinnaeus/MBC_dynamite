"""E020 (Theorist): how much of a comb in the P1 z-populations is carried by conserved populations of the bath.

Illustration for a prediction, not a result. It diagonalizes the 64 x 64 P1-only Hamiltonian of each L = 7 seed
(couplings read from the density-matrix arm's exported realization files) and evolves nothing. The NV is absent.

    comb written by one reset (static tilt model):  c_s(T) = sin^2(theta_s) cos(w_b(s) T),  s = z-configuration
    O[n, s] = |<n|s>|^2,  n = eigenstate of the P1-only Hamiltonian
    M = O^T O  = long-time average of the z -> z transition probability (populations of n conserved, coherences lost)
    g_bath = < c M c > / < c c >      share of the comb that is still there one period later   (mean over 41 periods)
    h      = < c M M c > / < c M c >  share of the conserved part that survives removing coherences in the z basis
    ipr    = mean over n of sum_s O[n, s]^2

Usage: python autoresearch/reports/E020_theorist_bath.py   (host conda python, numpy only)
"""
from __future__ import annotations

import itertools
import json
import os

import numpy as np

REAL = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"
OUT = "/Users/cheliu/Documents/Code/MBC_dynamite/autoresearch/reports/E020_theorist_numbers.json"
W_NV = 4.0
S = np.array(list(itertools.product([1, -1], repeat=6)), dtype=float)     # (64, 6), z-configurations
G_MEASURED = {309: 0.59, 310: 0.69, 311: 0.44, 312: 0.37, 313: 0.60, 314: 0.34, 315: 0.42, 316: 0.57, 317: 0.73,
              318: 0.50, 319: 0.63, 320: 0.58, 321: 0.37, 322: 0.20, 323: 0.16}   # E017, W = 10, m = 1


def read(seed: int, W: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Jzz (7, 7), Jpm (7, 7), w (6,) in MHz from an exported realization file."""
    L = open(os.path.join(REAL, f"R{seed}_N6_W{W}.txt")).read().split("\n")
    def block(key: str, n: int) -> np.ndarray:
        k = next(i for i, l in enumerate(L) if l.startswith(key))
        return np.array([[float(x) for x in l.split()] for l in L[k + 1:k + 1 + n]])
    w = block("w ", 1)[0] if any(l.startswith("w ") for l in L) else np.zeros(6)
    return block("Jzz", 7), block("Jpm", 7), w


def bath_h(Jzz: np.ndarray, Jpm: np.ndarray, w: np.ndarray) -> np.ndarray:
    """P1-only Hamiltonian in the z-configuration basis, shape (64, 64)."""
    H = np.diag(S @ (w / 2))
    for i, j in itertools.combinations(range(6), 2):
        H += np.diag(Jzz[i + 1, j + 1] / 4 * S[:, i] * S[:, j])
        for a in range(64):
            if S[a, i] == 1 and S[a, j] == -1:              # up-down <-> down-up
                t = S[a].copy(); t[i], t[j] = -1, 1
                b = int(np.nonzero((S == t).all(1))[0][0])
                H[a, b] += Jpm[i + 1, j + 1]; H[b, a] += Jpm[i + 1, j + 1]
    return H


if __name__ == "__main__":
    Ts = np.arange(120, 281, 4.0)
    rows = []
    print("seed   W=10: g_bath  h    ipr   g_meas |  W=0: g_bath  h    ipr")
    for seed in range(309, 324):
        r = dict(seed=seed, g_measured_W10=G_MEASURED[seed])
        for W in (10, 0):
            Jzz, Jpm, w = read(seed, W)
            b = S @ (Jzz[0, 1:] / 4)
            wb = np.sqrt(W_NV ** 2 + 4 * b ** 2)
            s2 = 4 * b ** 2 / wb ** 2
            O = np.linalg.eigh(bath_h(Jzz, Jpm, w))[1].T ** 2      # (64, 64): O[n, s]
            M = O.T @ O
            c = s2[None, :] * np.cos(np.outer(Ts, wb))             # (41, 64)
            cM = c @ M
            r[f"g_bath_W{W}"] = float((cM * c).sum() / (c * c).sum())
            r[f"h_W{W}"] = float((cM * cM).sum() / (cM * c).sum())
            r[f"ipr_W{W}"] = float((O ** 2).sum(1).mean())
        rows.append(r)
        print(f"{seed}   {r['g_bath_W10']:10.2f} {r['h_W10']:5.2f} {r['ipr_W10']:5.2f} {r['g_measured_W10']:7.2f} | "
              f"{r['g_bath_W0']:10.2f} {r['h_W0']:5.2f} {r['ipr_W0']:5.2f}")
    gb = np.array([r["g_bath_W10"] for r in rows]); gm = np.array([r["g_measured_W10"] for r in rows])
    rk = lambda v: np.argsort(np.argsort(v)).astype(float)
    print("W = 10: Spearman(g_bath, g measured) over 15 seeds = %.2f; median g_bath %.2f, measured %.2f; ratio measured/g_bath median %.2f"
          % (np.corrcoef(rk(gb), rk(gm))[0, 1], np.median(gb), np.median(gm), np.median(gm / gb)))
    print("W = 0: median g_bath %.2f, median h %.2f;  W = 10: median h %.2f"
          % tuple(np.median([r[k] for r in rows]) for k in ("g_bath_W0", "h_W0", "h_W10")))
    json.dump(rows, open(OUT, "w"), indent=1)
