"""E011 (Theorist): predictions for the cooling-frequency sweep (L = 17, r309-318), from the couplings.

Not a simulation. Three closed-form pieces, all on the 2^16 P1 z-configurations:

1. Hole profile in the bare-bath spectrum. A flip-flop of P1 pair (i, j) changes the NV field from b to b'.
   Energy conservation with the NV-P1 term kept puts it at the bath frequency (w_b + w_b')/2,
   w_b = sqrt(w_c^2 + 4 b^2). Its weight in S(w) of b_z is (J0i - J0j)^2 * Jpm_ij^2 times the NV flip weight
   w_c^2 / (w_b w_b'). The weighted histogram is the predicted hole profile (shape only).
2. Plateau c_pred = < (w/2)^2 / ((w/2)^2 + b^2) > per seed and frequency (the K2 formula).
3. Pair rate model for ONE cycle at w_c = 4.0 with onsite disorder: Rabi probability per pair and
   configuration, energy removed per site.

Calibration (clearly separate): the measured S1/S0 at w_c = 4.0 from the existing autocorrelation data.

Usage: python autoresearch/reports/E011_theorist_predict.py     (host conda python: numpy, h5py)
"""
from __future__ import annotations

import glob
import itertools
import json
import os
import re
import sys
import types

import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
sys.path.insert(0, REPO)
for _n in ("scipy", "scipy.sparse", "scipy.sparse.linalg", "scipy.sparse.csgraph"):   # host python has no scipy
    sys.modules.setdefault(_n, types.ModuleType(_n))
sys.modules["scipy.sparse.csgraph"].connected_components = None
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402

N, PPM, D_MIN, T = 16, 100.0, 1.0e-9, 200.0
SEEDS = list(range(309, 319))
S = np.array(list(itertools.product([1, -1], repeat=N)), dtype=np.int8)      # (65536, 16)
GRID = np.arange(0.5, 26.0, 0.02)                                             # MHz, hole-profile bins


def geometry(seed: int) -> dict:
    box = (N / (PPM * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(N, box, d_min=D_MIN, M=1, seed=int(seed))[0]
    Jpm, Jzz = MakeInteractionMatrices(pts, box)
    return dict(J0=Jzz[0, 1:] * 1e-6, Jzz=Jzz[1:, 1:] * 1e-6, Jpm=Jpm[1:, 1:] * 1e-6,
                r=np.linalg.norm(pts[1:] - pts[0], axis=1) * 1e9)


def hole_profile(g: dict, wc: float) -> np.ndarray:
    """Predicted hole profile on GRID (normalised to unit sum), smoothed to the Hann resolution (0.06 MHz)."""
    J0, Jpm = g["J0"], g["Jpm"]
    b = S @ (J0 / 4)
    wb = np.sqrt(wc ** 2 + 4 * b ** 2)
    h = np.zeros(GRID.size - 1)
    for i in range(N):
        for j in range(i + 1, N):
            m = S[:, i] != S[:, j]
            b2 = b[m] - (J0[i] * S[m, i] + J0[j] * S[m, j]) / 2
            wb2 = np.sqrt(wc ** 2 + 4 * b2 ** 2)
            wgt = (J0[i] - J0[j]) ** 2 * Jpm[i, j] ** 2 * wc ** 2 / (wb[m] * wb2)
            h += np.histogram(0.5 * (wb[m] + wb2), bins=GRID, weights=wgt)[0]
    k = np.exp(-0.5 * (np.arange(-10, 11) * 0.02 / 0.025) ** 2); k /= k.sum()
    h = np.convolve(h, k, mode="same")
    return h / h.sum()


def profile_stats(h: np.ndarray) -> tuple[float, float, float, float]:
    """Peak position, 16-84 % width, weight within +-0.1 MHz of the peak, median."""
    x = 0.5 * (GRID[1:] + GRID[:-1])
    c = np.cumsum(h)
    q = lambda p: float(np.interp(p, c, x))
    pk = float(x[np.argmax(h)])
    return pk, q(0.84) - q(0.16), float(h[np.abs(x - pk) <= 0.1].sum()), q(0.5)


def c_pred(g: dict, w: float) -> float:
    b = S @ (g["J0"] / 4)
    return float(((w / 2) ** 2 / ((w / 2) ** 2 + b ** 2)).mean())


def measured_hole() -> dict:
    """Calibration: S1/S0 on the cooling side at w_c = 4.0 from the existing data. Returns per (seed, W):
    position and value of the minimum in |w| in [3.9, 4.6] and the baseline (median over 3.3-3.8 and 4.7-5.2)."""
    import h5py
    out = {}
    w = np.arange(3.2, 5.3, 0.01)
    for W in (0, 5, 10):
        files = sorted(glob.glob(os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1", "r*_i*.h5")))
        C = {}
        for f in files:
            r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
            with h5py.File(f, "r") as hf:
                C.setdefault(r, []).append(np.conj(hf["autocorr/default/C"][()])); tau = hf["autocorr/tprime"][()]
        dt = np.full(tau.size, tau[1] - tau[0]); dt[[0, -1]] /= 2
        K = np.exp(-1j * np.outer(tau, w)) * (dt * np.cos(np.pi * tau / (2 * tau[-1])) ** 2)[:, None]   # cooling side: -|w|
        box = np.ones(7) / 7
        for r in SEEDS:
            c = np.array(C[r])                                               # (n_init, 2, n_tau)
            s = 2 * (c @ K).real                                             # (n_init, 2, n_w)
            s0, s1 = np.convolve(s[:, 0].mean(0), box, "same"), np.convolve(s[:, 1].mean(0), box, "same")
            rat = s1 / s0
            base = np.median(rat[((w >= 3.3) & (w <= 3.8)) | ((w >= 4.7) & (w <= 5.2))])
            m = (w >= 3.9) & (w <= 4.6)
            k = np.argmin(np.where(m, rat, np.inf))
            out[r, W] = (float(w[k]), float(rat[k]), float(base))
    return out


def one_cycle(g: dict, seed: int, W: float, wc: float = 4.0) -> dict:
    """Pair rate model, one cycle: energy removed per site (onsite + Ising attributed to the two flipped sites)."""
    J0, Jzz, Jpm = g["J0"], g["Jzz"], g["Jpm"]
    wi = np.random.default_rng(seed=seed).uniform(-W, W, size=N)
    b = S @ (J0 / 4)
    wb = np.sqrt(wc ** 2 + 4 * b ** 2); th = np.arctan2(2 * np.abs(b), wc)
    Sf = S.astype(float)
    site_on, site_zz, pair_E = np.zeros(N), np.zeros(N), {}
    for i in range(N):
        for j in range(i + 1, N):
            oth = [k for k in range(N) if k not in (i, j)]
            d_on = Sf[:, i] * (wi[i] - wi[j])
            d_zz = Sf[:, i] * (Sf[:, oth] @ ((Jzz[i, oth] - Jzz[j, oth]) / 2))
            m = (S[:, i] != S[:, j]) & (d_on + d_zz > 0)                     # configuration is the upper one
            delta = (d_on + d_zz)[m]
            b2 = b[m] - (J0[i] * Sf[m, i] + J0[j] * Sf[m, j]) / 2
            wb2 = np.sqrt(wc ** 2 + 4 * b2 ** 2); th2 = np.arctan2(2 * np.abs(b2), wc)
            wp = np.hypot(delta, 2 * Jpm[i, j])
            gg = abs(J0[i] - J0[j]) / 4 * (2 * abs(Jpm[i, j]) / wp) * np.cos(0.5 * (th[m] + th2))
            R = np.sqrt(4 * gg ** 2 + (wp - 0.5 * (wb[m] + wb2)) ** 2)
            P = 4 * gg ** 2 / R ** 2 * np.sin(R * T / 2) ** 2
            net = P * (np.cos(th[m] / 2) ** 2 - np.sin(th2 / 2) ** 2) / S.shape[0]
            e_on, e_zz = -(net * d_on[m]).sum(), -(net * d_zz[m]).sum()
            # onsite change per site: site i loses w_i*s_i, site j gains w_j*s_i (s_j = -s_i)
            site_on[i] += -(net * wi[i] * Sf[m, i]).sum(); site_on[j] += (net * wi[j] * Sf[m, i]).sum()
            site_zz[i] += e_zz / 2; site_zz[j] += e_zz / 2
            pair_E[i, j] = e_on + e_zz
    return dict(site=site_on + site_zz, on=site_on.sum(), zz=site_zz.sum(), pair=pair_E, w=wi)


if __name__ == "__main__":
    G = {r: geometry(r) for r in SEEDS}
    res = {}
    print("1. predicted hole profile (shape only): peak |w|, 16-84 % width, weight within +-0.1 MHz of the peak")
    print(f"{'seed':>5} {'max|J0|':>8} | " + " | ".join(f"{'w_c=' + str(wc):^26}" for wc in (3.0, 4.0, 5.0)))
    for r in SEEDS:
        cells = []
        for wc in (3.0, 4.0, 5.0):
            pk, wd, conc, med = profile_stats(hole_profile(G[r], wc))
            res[f"{r}_{wc}"] = dict(peak=pk, width=wd, conc=conc, median=med)
            cells.append(f"{pk:6.2f} (+{pk - wc:4.2f}) {wd:5.2f} {conc:5.2f}")
        print(f"{r:>5} {abs(G[r]['J0']).max():8.2f} | " + " | ".join(cells))

    print("\n   calibration: measured S1/S0 minimum on the cooling side at w_c = 4.0 (position, value, baseline), W = 0 / 5 / 10")
    meas = measured_hole()
    for r in SEEDS:
        print(f"{r:>5}  pred peak {res[f'{r}_4.0']['peak']:5.2f}  | " + " | ".join(
            f"{meas[r, W][0]:5.2f} {meas[r, W][1]:.2f} ({meas[r, W][2]:.2f})" for W in (0, 5, 10)))
        res[f"{r}_meas"] = {str(W): meas[r, W] for W in (0, 5, 10)}

    print("\n2. plateau c_pred(seed, w) from the static-field formula")
    ws = (1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 8.0)
    print(f"{'seed':>5} " + " ".join(f"{w:6.1f}" for w in ws))
    for r in SEEDS:
        cp = [c_pred(G[r], w) for w in ws]
        res[f"{r}_cpred"] = dict(zip(map(str, ws), cp))
        print(f"{r:>5} " + " ".join(f"{x:6.3f}" for x in cp))

    print("\n4. pair rate model, ONE cycle at w_c = 4.0: bath energy removed (kHz), onsite share, sites, top pair")
    for W in (5.0, 10.0):
        for r in SEEDS:
            oc = one_cycle(G[r], r, W)
            e = 1e3 * oc["site"]
            part = np.abs(e).sum() ** 2 / (e ** 2).sum()
            (i, j), ev = min(oc["pair"].items(), key=lambda kv: kv[1])
            tot = 1e3 * (oc["on"] + oc["zz"])
            rk = np.argsort(np.argsort(G[r]["r"]))                             # 0 = closest to the NV
            rho = np.corrcoef(np.argsort(np.argsort(-np.abs(e))), rk)[0, 1]
            top2 = np.sort(np.abs(e))[::-1][:2].sum() / np.abs(e).sum()
            res[f"{r}_cycle_W{W:g}"] = dict(total_kHz=float(tot), onsite_share=float(oc["on"] / (oc["on"] + oc["zz"])),
                                           sites=float(part), top_pair=[int(i) + 1, int(j) + 1],
                                           top_pair_share=float(ev / (oc["on"] + oc["zz"])), rho_distance=float(rho))
            print(f" W={W:4.0f} r{r}: total {tot:7.0f}, onsite share {oc['on'] / (oc['on'] + oc['zz']):5.2f}, sites {part:4.1f}, "
                  f"top pair {i + 1}-{j + 1} ({1e3 * ev:6.0f} kHz, NV-distance ranks {rk[i] + 1},{rk[j] + 1}; "
                  f"detuning w_i-w_j = {oc['w'][i] - oc['w'][j]:+.2f}), top-2 site share {top2:.2f}, rank corr with closeness {rho:+.2f}")
    json.dump(res, open(os.path.join(REPO, "autoresearch/reports/E011_theorist_numbers.json"), "w"), indent=1)
