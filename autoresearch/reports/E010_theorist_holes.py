"""E010 (Theorist): S1/S0 at the predicted hole positions, existing 4.0 MHz data, with controls and the C3 figure.

Analysis of existing dynamite output only (numpy, h5py, matplotlib). The test and its thresholds were written
into E010_theorist.md before this script was run.

Usage:  MPLBACKEND=Agg ~/anaconda3/envs/py312/bin/python autoresearch/reports/E010_theorist_holes.py
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import h5py
import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
sys.path.insert(0, REPO)
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, edge, sequential, style_context  # noqa: E402

WS = [0, 5, 10]
SEEDS = list(range(309, 319))
PRED = {309: 4.03, 310: 4.03, 311: 4.63, 312: 4.05, 313: 13.99, 314: 4.57, 315: 4.05, 316: 13.67, 317: 4.03, 318: 7.35}
W_C, HALF, FL0, FL1 = 4.0, 0.2, 0.6, 1.0                 # window half-width and flank range, MHz
OM = np.arange(1.0, 16.5, 0.01)                          # |omega| grid, MHz
RNG = np.random.default_rng(20261216)


def load(W: int) -> tuple[dict, np.ndarray]:
    """C per seed, shape (n_init, 2, n_tau) = [C0, C1], as <b_z(tau) b_z(0)>; and the tau grid."""
    C: dict = {}
    for f in sorted(glob.glob(os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1", "r*_i*.h5"))):
        r = int(re.findall(r"r(\d+)_i\d+\.h5", f)[0])
        with h5py.File(f, "r") as h:
            C.setdefault(r, []).append(np.conj(h["autocorr/default/C"][()])); tau = h["autocorr/tprime"][()]
    return {r: np.array(v) for r, v in C.items()}, tau


def spectra(c: np.ndarray, tau: np.ndarray, side: int) -> tuple[np.ndarray, np.ndarray]:
    """Hann-window S0, S1 per init at omega = side*|omega|; each (n_init, n_om)."""
    if side not in _K:                                   # kernel (n_tau, n_om), built once per side
        dt = np.full(tau.size, tau[1] - tau[0]); dt[[0, -1]] /= 2
        _K[side] = np.exp(1j * side * np.outer(tau, OM)) * (dt * np.cos(np.pi * tau / (2 * tau[-1])) ** 2)[:, None]
    n = c.shape[0]
    s = 2 * (c.reshape(2 * n, -1) @ _K[side]).real.reshape(n, 2, -1)   # 2-D product so BLAS is used
    return s[:, 0], s[:, 1]


_K: dict = {}


def depth(s0: np.ndarray, s1: np.ndarray, centre: float, boot: int = 0) -> tuple[float, float]:
    """D = ratio(flanks) - ratio(window), ratios of band sums over inits; bootstrap sigma over inits if boot > 0."""
    d = np.abs(OM - centre)
    win, fl = d <= HALF, (d >= FL0) & (d <= FL1)
    a0, a1, f0, f1 = s0[:, win].sum(1), s1[:, win].sum(1), s0[:, fl].sum(1), s1[:, fl].sum(1)   # (n_init,)
    D = f1.sum() / f0.sum() - a1.sum() / a0.sum()
    if not boot:
        return float(D), np.nan
    idx = RNG.integers(0, s0.shape[0], size=(boot, s0.shape[0]))
    Db = f1[idx].sum(1) / f0[idx].sum(1) - a1[idx].sum(1) / a0[idx].sum(1)
    return float(D), float(Db.std(ddof=1))


def smooth_ratio(s0: np.ndarray, s1: np.ndarray, width: float) -> np.ndarray:
    k = np.ones(int(round(width / 0.01)) + 1); k /= k.size
    return np.convolve(s1.mean(0), k, "same") / np.convolve(s0.mean(0), k, "same")


if __name__ == "__main__":
    rows, curves = [], {}
    for W in WS:
        C, tau = load(W)
        for r in SEEDS:
            s0c, s1c = spectra(C[r], tau, -1)                                  # cooling side
            s0h, s1h = spectra(C[r], tau, +1)                                  # heating side (mirror)
            p = PRED[r]
            D, sig = depth(s0c, s1c, p, boot=400)
            Dh, sigh = depth(s0h, s1h, p, boot=400)
            ctr = [c for c in np.arange(2.0, 11.01, 0.5) if abs(c - p) >= 1.2]
            Dc = np.array([depth(s0c, s1c, c)[0] for c in ctr])
            rs = smooth_ratio(s0c, s1c, 0.2)
            m = np.abs(OM - p) <= 0.6
            pos = float(OM[m][np.argmin(rs[m])])
            p75, p90 = np.percentile(Dc, [75, 90])
            if sig > 0.1:
                verdict = "unmeasurable"
            elif D >= 0.05 and D >= 3 * sig and D > p90:
                verdict = "dip"
            elif D < 2 * sig or D < p75:
                verdict = "absent"
            else:
                verdict = "inconclusive"
            rows.append(dict(seed=r, W=W, pred=p, D=D, sigma=sig, ctrl_p75=float(p75), ctrl_p90=float(p90),
                             ctrl_mean=float(Dc.mean()), ctrl_sd=float(Dc.std(ddof=1)), n_ctrl=len(ctr),
                             rank_among_ctrl=int((Dc > D).sum()) + 1, pos=pos, D_heat=Dh, sigma_heat=sigh, verdict=verdict))
            curves[r, W] = (smooth_ratio(s0c, s1c, 0.1), pos, float(rs[m].min()))

    print(f"{'seed':>5} {'W':>3} {'pred':>6} {'D':>7} {'sigma':>6} {'D/sig':>6} {'ctrl p75':>8} {'p90':>6} {'rank':>7} {'min at':>7} {'D heat':>7} {'verdict':>13}")
    for x in rows:
        print(f"{x['seed']:>5} {x['W']:>3} {x['pred']:6.2f} {x['D']:+7.3f} {x['sigma']:6.3f} {x['D'] / x['sigma']:+6.1f} "
              f"{x['ctrl_p75']:+8.3f} {x['ctrl_p90']:+6.3f} {x['rank_among_ctrl']:>3}/{x['n_ctrl'] + 1:<3} {x['pos']:7.2f} "
              f"{x['D_heat']:+7.3f} {x['verdict']:>13}")
    json.dump(rows, open(os.path.join(REPO, "autoresearch/reports/E010_theorist_numbers.json"), "w"), indent=1)

    col = dict(zip(WS, sequential(3)))
    with style_context():
        fig, axes = plt.subplots(5, 2, figsize=(9.0, 13.5), sharey=True)
        for k, r in enumerate(SEEDS):
            ax = axes[k // 2, k % 2]
            p = PRED[r]
            hi = max(9.0, p + 1.6)
            ax.axhline(1, **GUIDE); ax.axvline(W_C, **GUIDE)
            ax.axvspan(p - HALF, p + HALF, color=CRIMSON, alpha=0.12, lw=0)
            for a, b in ((p - FL1, p - FL0), (p + FL0, p + FL1)):
                ax.axvspan(a, b, color=GRAY, alpha=0.15, lw=0)
            ax.axvline(p, color=CRIMSON, lw=0.8, ls="--")
            m = (OM >= 3.0) & (OM <= hi)
            txt = []
            for W in WS:
                y, pos, ymin = curves[r, W]
                ax.plot(OM[m], y[m], color=col[W], lw=0.9, label=f"$W$ = {W} MHz")
                ax.plot([pos], [ymin], "v", ms=5, color=col[W], mec=edge(col[W]), mew=0.6, zorder=4)
                x = next(q for q in rows if q["seed"] == r and q["W"] == W)
                txt.append("n.m." if x["verdict"] == "unmeasurable" else f"{x['D']:+.2f}")
            ax.set_xlim(3.0, hi); ax.set_ylim(0.3, 1.5)
            ax.set_title(f"r{r}, predicted {p:.2f} MHz", fontsize=13)
            ax.text(0.98, 0.04, "$D$ = " + ", ".join(txt), transform=ax.transAxes, ha="right", va="bottom", fontsize=11,
                    bbox=dict(fc="white", ec="none", alpha=0.8, pad=1.5), zorder=5)
            if k % 2 == 0:
                ax.set_ylabel(r"$S_1/S_0$")
            if k // 2 == 4:
                ax.set_xlabel(r"$|\omega|$ (MHz)")
        h, lab = axes[0, 0].get_legend_handles_labels()
        fig.tight_layout(h_pad=0.6, w_pad=1.6, rect=(0, 0, 1, 0.965))
        fig.legend(h, lab, loc="upper center", ncol=3, handlelength=1.2, columnspacing=1.2, fontsize=13,
                   title=r"Cooling side, $\omega_c$ = 4.0 MHz", title_fontsize=14)
        fig.savefig(os.path.join(REPO, "autoresearch/figures/C3_predicted_hole_positions.png"))
