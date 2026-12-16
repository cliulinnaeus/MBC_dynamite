"""E014 (Theorist): echo at t = T resolved by the outcome of the reset, static-field (tilt) model.

Not a simulation: no Hamiltonian is evolved. For each P1 z-configuration s the NV sees (w/2) sx + b sz with
b = sum_i (J0i/4) s_i, splitting w_b = sqrt(w^2 + 4 b^2), sin^2(theta) = 4 b^2 / w_b^2. Reset state -X.

Cycle 1, configuration s:   <sx>_s(T) = -[cos^2 + sin^2 cos(w_b T)]
X measurement at T:         P(+X | s) = sin^2(theta) sin^2(w_b T / 2),  P(-X | s) = 1 - P(+X | s)
Cycle 2, branch +/-:        <sx>_pm(t) = -sum_s p(s | pm) [cos^2 + sin^2 cos(w_b t)]
At t = T the term cos(w_b (t - T)) rephases. Period-averaged echo (in <sx>):
    branch +X: +(1/4) <sin^4> / P+ ,   branch -X: -(1/4) <sin^4> / P- ,   P+ = <sin^2>/2,  weighted sum exactly 0.
NV energy = (w/2) <sx>, w = sqrt2 * Omega = 4 MHz.

Usage:  python autoresearch/reports/E014_theorist_predict.py     (host conda python, numpy only)
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import types

import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
REAL = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"
sys.path.insert(0, REPO)
for _n in ("scipy", "scipy.sparse", "scipy.sparse.linalg", "scipy.sparse.csgraph"):   # geometry helpers need numpy only
    sys.modules.setdefault(_n, types.ModuleType(_n))
sys.modules["scipy.sparse.csgraph"].connected_components = None
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402

W_NV, PPM, D_MIN = 4.0, 100.0, 1.0e-9
S_NS_M1 = {309: -1.4, 310: -0.8, 311: -42.3, 312: -0.6, 313: -18.1}       # D2, L = 7, W = 10, m = 1, kHz
S_NS_M100 = {309: -5.2, 310: -7.1, 311: -140.3, 312: -54.8, 313: -64.0}   # D2, m = 100


def exported(seed: int) -> np.ndarray:
    """J0i (MHz, shape (6,)) from the density-matrix arm's exported realization file."""
    lines = open(os.path.join(REAL, f"R{seed}_N6_W10.txt")).read().split("\n")
    k = next(i for i, l in enumerate(lines) if l.startswith("Jzz"))
    return np.array([float(x) for x in lines[k + 1].split()])[1:]


def built(seed: int, n: int) -> np.ndarray:
    """J0i (MHz, shape (n,)) from the repo's geometry helpers, as the simulations build them."""
    box = (n / (PPM * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(n, box, d_min=D_MIN, M=1, seed=int(seed))[0]
    return MakeInteractionMatrices(pts, box)[1][0, 1:] * 1e-6


def configs(J0: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """w_b and sin^2(theta) for all 2^n z-configurations, each shape (2^n,)."""
    s = np.array(list(itertools.product([1.0, -1.0], repeat=J0.size)))     # (2^n, n)
    b = s @ (J0 / 4)
    wb = np.sqrt(W_NV ** 2 + 4 * b ** 2)
    return wb, 4 * b ** 2 / wb ** 2


def analytic(J0: np.ndarray) -> dict:
    """Period-averaged branch echoes of the NV energy in kHz, uniform configuration weights."""
    _, s2 = configs(J0)
    m2, m4 = s2.mean(), (s2 ** 2).mean()
    p_plus = m2 / 2
    a = 1e3 * (W_NV / 2) * m4 / 4
    return dict(sin2=m2, sin4=m4, P_plus=p_plus, dE_plus=a / p_plus, dE_minus=-a / (1 - p_plus),
                spread=a * np.sqrt(1 / p_plus + 1 / (1 - p_plus)))


def ridge(J0: np.ndarray, periods: np.ndarray) -> dict:
    """The same through the arm's read-out: value at t = T minus the mean over T +- 10 us, averaged over periods."""
    wb, s2 = configs(J0)
    d = np.arange(-10.0, 10.01, 0.2)
    out = {"+": [], "-": [], "P": []}
    for T in periods:
        pp = s2 * np.sin(wb * T / 2) ** 2                       # P(+X | s), (2^n,)
        sx = -((1 - s2)[:, None] + s2[:, None] * np.cos(np.outer(wb, T + d)))   # (2^n, n_d)
        for key, w in (("+", pp), ("-", 1 - pp)):
            e = 1e3 * (W_NV / 2) * (w @ sx) / w.sum()
            out[key].append(e[d.size // 2] - e.mean())
        out["P"].append(pp.mean())
    return dict(dE_plus=float(np.mean(out["+"])), dE_minus=float(np.mean(out["-"])), P_plus=float(np.mean(out["P"])),
                P_plus_range=[float(np.min(out["P"])), float(np.max(out["P"]))],
                dE_plus_sd=float(np.std(out["+"])), dE_minus_sd=float(np.std(out["-"])))


if __name__ == "__main__":
    res = {"L7": {}, "L17": {}}
    periods = np.arange(120.0, 280.01, 4.0)
    print("L = 7 (static model, uniform weights; kHz)")
    for seed in (309, 310, 311, 312, 313):
        J0 = exported(seed)
        assert np.abs(J0 - built(seed, 6)).max() < 1e-9
        a, r = analytic(J0), ridge(J0, periods)
        res["L7"][seed] = dict(analytic=a, ridge=r)
        print(f"r{seed}: <sin2> {a['sin2']:.3f} <sin4> {a['sin4']:.3f} P+ {a['P_plus']:.3f} | analytic dE+ {a['dE_plus']:+8.1f} dE- {a['dE_minus']:+8.1f} "
              f"| read-out dE+ {r['dE_plus']:+8.1f} (sd over T {r['dE_plus_sd']:.0f}) dE- {r['dE_minus']:+8.1f} (sd {r['dE_minus_sd']:.0f}) "
              f"P+ {r['P_plus']:.3f} [{r['P_plus_range'][0]:.3f}, {r['P_plus_range'][1]:.3f}]")
    print("L = 17 (calibration of the survival factor g on the I4 spreads)")
    obs = {312: dict(spread=np.sqrt(17.5 ** 2 - 3.8 ** 2), median_minus=-9.0 + 2.3), 313: dict(spread=np.sqrt(275.0 ** 2 - 13.5 ** 2))}
    for seed in (312, 313):
        a = analytic(built(seed, 16))
        g = obs[seed]["spread"] / a["spread"]
        res["L17"][seed] = dict(analytic=a, observed=obs[seed], g_from_spread=g)
        print(f"r{seed}: <sin2> {a['sin2']:.3f} <sin4> {a['sin4']:.3f} P+ {a['P_plus']:.3f} | ideal dE+ {a['dE_plus']:+.1f} dE- {a['dE_minus']:+.1f} "
              f"spread {a['spread']:.1f} | observed spread {obs[seed]['spread']:.1f} -> g = {g:.2f}"
              + (f"; observed median {obs[seed]['median_minus']:+.1f} vs g*dE- = {g * a['dE_minus']:+.1f}" if seed == 312 else ""))
    json.dump(res, open(os.path.join(REPO, "autoresearch/reports/E014_theorist_numbers.json"), "w"), indent=1, default=float)
