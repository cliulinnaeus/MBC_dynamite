"""E001 (Theorist): pen-and-paper estimates turned into numbers. NOT a simulation and not a result.

Reads the exported realizations of the density-matrix repo (read-only) and evaluates two closed-form models:

(b) tilt model: for each P1 z-configuration the NV sees H = (w/2) sx + b sz, b = sum_i (J0i/4) s_i. After a
    reset to -X the NV energy oscillates at w_b = sqrt(w^2 + 4 b^2) with amplitude (w/2) sin^2(theta),
    tan(theta) = 2b/w. Printed: configuration-averaged amplitude and amplitude-weighted frequency at
    w = 3, 4, 5 MHz.
(c) pair rate model: configurations are connected by P1 pair flip-flops. A flip-flop that lowers the bath
    energy by w_pair is taken with the Rabi probability for coupling g and detuning
    D = w_pair - (w_b + w_b')/2, times the NV's lower-dressed-state weight cos^2(theta/2); the reverse is taken
    with sin^2(theta/2). Iterated for m cycles from the uniform distribution.

Usage: python E001_theorist_estimate.py   (host conda python, numpy only)
"""
from __future__ import annotations

import itertools
import os

import numpy as np

REAL = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"
SEEDS = [309, 310, 311, 312, 313]
PERIODS = np.arange(120.0, 281.0, 4.0)          # us, the 41 reset periods of the scan


def load(seed: int, W: int) -> dict:
    """Parse one exported realization file. Returns Jzz (7, 7), Jpm (7, 7), w (6,), points (7, 3)."""
    out, lines = {}, open(os.path.join(REAL, f"R{seed}_N6_W{W}.txt")).read().split("\n")
    i = 0
    while i < len(lines):
        t = lines[i].split()
        if t and t[0] in ("points", "Jzz", "Jpm"):
            n = int(t[1])
            out[t[0]] = np.array([[float(x) for x in lines[i + 1 + r].split()] for r in range(n)])
            i += n
        elif t and t[0] == "w":
            out["w"] = np.array([float(x) for x in lines[i + 1].split()]) if int(t[1]) else np.zeros(6)
            i += 1
        i += 1
    out.setdefault("w", np.zeros(6))
    return out


S = np.array(list(itertools.product([1, -1], repeat=6)), dtype=float)      # (64, 6) configurations


def tilt_table() -> None:
    print("(b) tilt model: <(w/2) sin^2 theta> in kHz and amplitude-weighted frequency in cycles/us")
    print(f"{'seed':>5} {'max|J0i|':>9} " + "".join(f"{'w=' + str(w):>22}" for w in (3, 4, 5)))
    tot = {w: [] for w in (3, 4, 5)}
    for seed in SEEDS:
        J0 = load(seed, 10)["Jzz"][0, 1:]
        b = S @ (J0 / 4)
        cells = []
        for w in (3.0, 4.0, 5.0):
            wb = np.sqrt(w ** 2 + 4 * b ** 2)
            s2 = 4 * b ** 2 / wb ** 2
            amp = 1e3 * (w / 2) * s2.mean()
            f = (s2 * wb).sum() / s2.sum() / (2 * np.pi)
            tot[int(w)].append(amp)
            cells.append(f"{amp:9.0f} kHz {f:5.2f} c/us")
        print(f"{seed:>5} {abs(J0).max():9.2f} " + "".join(f"{c:>22}" for c in cells))
    a = {w: np.array(v) for w, v in tot.items()}
    print("ratio to w = 4, seed mean of amplitudes:  w=3: %.2f   w=5: %.2f" % (a[3].mean() / a[4].mean(), a[5].mean() / a[4].mean()))
    print("ratio to w = 4, per seed:  w=3: " + " ".join(f"{x:.2f}" for x in a[3] / a[4]) + "   w=5: " + " ".join(f"{x:.2f}" for x in a[5] / a[4]))


def chain(seed: int, W: int, w: float = 4.0) -> dict:
    """Pair rate model. Returns the per-cycle transition matrix M (64, 64) and bookkeeping arrays."""
    d = load(seed, W)
    J0, Jzz, Jpm, wi = d["Jzz"][0, 1:], d["Jzz"][1:, 1:], d["Jpm"][1:, 1:], d["w"]
    b = S @ (J0 / 4)
    wb = np.sqrt(w ** 2 + 4 * b ** 2)
    th = np.arctan2(2 * np.abs(b), w)
    E_on = S @ (wi / 2)                                                     # (64,) onsite energy
    E_zz = np.einsum("ci,ij,cj->c", S, np.triu(Jzz, 1) / 4, S)              # (64,) P1-P1 Ising energy
    E = E_on + E_zz
    index = {tuple(c): n for n, c in enumerate(S)}
    M = np.zeros((64, 64))                                                  # M[c', c] = prob c -> c' per cycle
    pair_flow = {}
    for n, c in enumerate(S):
        for i in range(6):
            for j in range(i + 1, 6):
                if c[i] == c[j]:
                    continue
                c2 = c.copy(); c2[i], c2[j] = c[j], c[i]
                n2 = index[tuple(c2)]
                if E[n] <= E[n2]:
                    continue                                                # handle each pair of configs once, from the top
                delta = E[n] - E[n2]
                wp = np.hypot(delta, 2 * Jpm[i, j])
                g = abs(J0[i] - J0[j]) / 4 * (2 * abs(Jpm[i, j]) / wp) * np.cos(0.5 * (th[n] + th[n2]))
                wnv = 0.5 * (wb[n] + wb[n2])

                def rabi(D: float) -> float:
                    R = np.sqrt(4 * g ** 2 + D ** 2)
                    return 4 * g ** 2 / R ** 2 * np.mean(np.sin(R * PERIODS / 2) ** 2)

                P, Pc = rabi(wp - wnv), rabi(wp + wnv)                      # resonant and counter-rotating channel
                cn, sn = np.cos(th[n] / 2) ** 2, np.sin(th[n] / 2) ** 2
                c2_, s2_ = np.cos(th[n2] / 2) ** 2, np.sin(th[n2] / 2) ** 2
                M[n2, n] += P * cn + Pc * sn                                # bath goes down (NV up, or both down)
                M[n, n2] += P * s2_ + Pc * c2_                              # bath goes up (NV down, or both up)
                pair_flow[(n, n2, i, j)] = (P, g, wp - wnv, wp)
    out_sum = M.sum(0)
    scale = np.where(out_sum > 1, 1 / out_sum, 1.0)
    M = M * scale[None, :]
    M[np.arange(64), np.arange(64)] = 1 - M.sum(0)
    return dict(M=M, E_on=E_on, E_zz=E_zz, J0=J0, w=wi, pts=d["points"], pair_flow=pair_flow, wb=wb, th=th)


def cold_table() -> None:
    print("\n(c) pair rate model. Energies in kHz, relative to the uniform (infinite-temperature) bath.")
    for W in (0, 5, 10):
        print(f"\nW = {W}")
        for seed in SEEDS:
            ch = chain(seed, W)
            M, pts = ch["M"], ch["pts"]
            r = np.linalg.norm(pts[1:] - pts[0], axis=1) * 1e9             # nm, straight-line (not minimum image)
            order = np.argsort(-np.abs(ch["J0"]))                           # P1 ranked by |J0i|, strongest first
            p0 = np.full(64, 1 / 64)
            line = []
            for m in (10, 100, 1000):
                p = np.linalg.matrix_power(M, m) @ p0
                dsz = S.T @ (p - p0)                                        # (6,) change of <sz_i>
                de_on = 1e3 * ch["w"] / 2 * dsz                             # (6,) onsite energy change per site
                dE_on, dE_zz = 1e3 * (p - p0) @ ch["E_on"], 1e3 * (p - p0) @ ch["E_zz"]
                part = (np.abs(dsz).sum() ** 2 / (dsz ** 2).sum()) if (dsz ** 2).sum() > 0 else np.nan
                line.append((m, dE_on, dE_zz, part, dsz, de_on))
            m, dE_on, dE_zz, part, dsz, de_on = line[-1]
            top2 = np.argsort(-np.abs(dsz))[:2]
            rank = {int(s): int(np.where(order == s)[0][0]) + 1 for s in top2}
            print(f" r{seed}: " + " | ".join(f"m={mm}: onsite {a:7.0f}, Ising {bb:6.0f}, sites {pp:.1f}" for mm, a, bb, pp, _, _ in line))
            print(f"        m=1000 d<sz> per site: " + " ".join(f"{x:+.2f}" for x in dsz)
                  + f"   top two sites {top2[0] + 1},{top2[1] + 1} (|J0| rank {rank[int(top2[0])]},{rank[int(top2[1])]};"
                  f" r = {r[top2[0]]:.1f}, {r[top2[1]]:.1f} nm)")
            share = np.sort(np.abs(dsz))[::-1][:2].sum() / np.abs(dsz).sum() if np.abs(dsz).sum() > 1e-9 else np.nan
            p = np.linalg.matrix_power(M, 1000) @ p0                        # bond-resolved Ising energy change
            Jb = np.triu(load(seed, W)["Jzz"][1:, 1:], 1) / 4
            db = 1e3 * Jb * (np.einsum("c,ci,cj->ij", p - p0, S, S))
            ib = np.unravel_index(np.argmin(db), db.shape)
            site_e = 0.5 * (db + db.T).sum(1) + de_on                        # per-site energy: onsite + half of its bonds
            rho = np.corrcoef(np.argsort(np.argsort(-np.abs(site_e))), np.argsort(np.argsort(r)))[0, 1]
            print(f"        coldest bond {ib[0] + 1}-{ib[1] + 1}: {db[ib]:.0f} of {db.sum():.0f} kHz;  per-site energy change: "
                  + " ".join(f"{x:.0f}" for x in site_e) + f";  rank corr(|per-site change|, closeness to NV) = {rho:+.2f}")
            print(f"        share of |d<sz>| on the top two sites: {share:.2f};  NV tilt cos(theta), config mean: {np.cos(ch['th']).mean():.2f}")


if __name__ == "__main__":
    tilt_table()
    cold_table()
