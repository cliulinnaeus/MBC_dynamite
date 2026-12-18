#!/usr/bin/env python3
"""Autoresearch E026: the E010 test of C3 (hole position predicted from the couplings) with the E005 statistic.

Data (read only): results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1, r309-318 x i14-63, omega_c = 4.0 MHz.
S0 = Haar snapshot, S1 = after one cycle; Hann-window spectra as in scripts/ar_E005_dip_vs_local_baseline.py.

Statistic (E005, unchanged): dip c +- 0.10 MHz, flanks c +- [0.30, 0.60]; depth = 1 - R(dip)/mean R(flanks), R = band
sum S1 / band sum S0 over the init-averaged spectra. err_boot: 2000 bootstrap resamples of the 50 inits (S0 and S1
together); err_flank: std over flank choices inner 0.25/0.30/0.35 x outer 0.50/0.60/0.70; err_total in quadrature;
z = depth / err_total. Cuts: z > 3 (nominal) and z > 7.1 (calibrated on the E005 controls, z spread 2.4).

Centres, all on the cooling side (omega < 0):
    pred      -|omega_pred| from autoresearch/reports/E010_theorist.md (E011 item 1 positions)
    -4.0      the drive frequency
    (a)       pred +- 1 MHz and -4.0 +- 1 MHz (shifted controls)
    (b)       scan: the centre of largest z in [-4.6, -3.4] (step 0.005 MHz, 241 centres, about 6 independent
              dip windows of 0.2 MHz); look-elsewhere calibrated by the same scan around -2.0 and -6.0.
Outputs: autoresearch/reports/E026_numbers.json, autoresearch/figures/C3_hole_position_E005_statistic.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E026_predicted_hole_positions.py
"""

import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from ar_E005_dip_vs_local_baseline import TMAX, load  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, sequential, use_style  # noqa: E402

WS = [0, 5, 10]
SEEDS = list(range(309, 319))
PRED = {309: 4.03, 310: 4.03, 311: 4.63, 312: 4.05, 313: 13.99, 314: 4.57, 315: 4.05, 316: 13.67, 317: 4.03,
        318: 7.35}                                                   # |omega| (MHz), E010_theorist.md
DW = 0.005
OM = np.round(np.arange(-15.8, -0.6 + DW / 2, DW), 6)                # (n_om,)
DIP = 20                                                             # 0.10 MHz in grid steps
INNER, OUTER = (50, 60, 70), (100, 120, 140)                         # 0.25/0.30/0.35 and 0.50/0.60/0.70 MHz
MAIN = (60, 120)
N_BOOT = 2000
SCAN = 120                                                           # +- 0.6 MHz
rng = np.random.default_rng(0)


def spectra2d(C: np.ndarray, tau: np.ndarray) -> np.ndarray:
    """C (..., n_tau) -> S (..., n_om), via one 2-D product (BLAS)."""
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    K = np.exp(1j * np.outer(tau, OM)) * (dt * np.cos(np.pi * tau / (2 * TMAX)) ** 2)[:, None]
    shp = C.shape[:-1]
    return 2 * (C.reshape(-1, C.shape[-1]) @ K).real.reshape(*shp, len(OM))


def depth_at(m0: np.ndarray, m1: np.ndarray, idx: np.ndarray, fi: int, fo: int) -> np.ndarray:
    """m0, m1 (..., n_om) init-averaged spectra; idx (n_c,) centre indices -> depth (..., n_c)."""
    c0 = np.concatenate([np.zeros(m0.shape[:-1] + (1,)), np.cumsum(m0, -1)], -1)
    c1 = np.concatenate([np.zeros(m1.shape[:-1] + (1,)), np.cumsum(m1, -1)], -1)

    def R(lo, hi):                                                   # inclusive index bands
        return (c1[..., hi + 1] - c1[..., lo]) / (c0[..., hi + 1] - c0[..., lo])
    base = 0.5 * (R(idx - fo, idx - fi) + R(idx + fi, idx + fo))
    return 1.0 - R(idx - DIP, idx + DIP) / base


def ix(c: float) -> int:
    i = int(round((c - OM[0]) / DW))
    assert abs(OM[i] - c) < 1e-6 and i - 140 >= 0 and i + 141 <= len(OM), c
    return i


def stat(s0: np.ndarray, s1: np.ndarray, idx: np.ndarray) -> dict:
    """s0, s1 (n_init, n_om) of one realization -> depth, err_boot, err_flank, err_total, z at each centre."""
    m0, m1 = s0.mean(0), s1.mean(0)
    d = depth_at(m0, m1, idx, *MAIN)
    var = np.array([depth_at(m0, m1, idx, fi, fo) for fi in INNER for fo in OUTER])
    cnt = rng.multinomial(s0.shape[0], np.full(s0.shape[0], 1 / s0.shape[0]), size=N_BOOT)   # (B, n_init)
    bd = depth_at(cnt @ s0, cnt @ s1, idx, *MAIN)                                              # (B, n_c)
    eb, ef = bd.std(0), var.std(0)
    et = np.hypot(eb, ef)
    return {"depth": d, "err_boot": eb, "err_flank": ef, "err_total": et, "z": d / et}


def main() -> None:
    out, curves = {}, {}
    for W in WS:
        seeds, tau, C = load(W)
        assert seeds == SEEDS
        S = spectra2d(C, tau)                                        # (10, 50, 2, n_om)
        for k, r in enumerate(SEEDS):
            s0, s1 = S[k, :, 0], S[k, :, 1]
            curves[W, r] = s1.mean(0) / s0.mean(0)
            p = -PRED[r]
            named = {"pred": p, "-4.0": -4.0, "pred-1": p - 1, "pred+1": p + 1, "-4.0-1": -5.0, "-4.0+1": -3.0}
            res = stat(s0, s1, np.array([ix(v) for v in named.values()]))
            row = {name: {key: float(res[key][j]) for key in res} | {"centre": v}
                   for j, (name, v) in enumerate(named.items())}
            for tag, c in (("scan-4.0", -4.0), ("scan-2.0", -2.0), ("scan-6.0", -6.0)):
                idx = np.arange(ix(c) - SCAN, ix(c) + SCAN + 1)
                sc = stat(s0, s1, idx)
                j = int(np.argmax(sc["z"]))
                row[tag] = {key: float(sc[key][j]) for key in sc} | {"centre": float(OM[idx[j]])}
            out[f"W{W}_r{r}"] = row
    with open(os.path.join(REPO, "autoresearch", "reports", "E026_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    def flag(z: float) -> str:
        return "**" if z > 7.1 else ("*" if z > 3 else "  ")
    print("z at each centre (depth); * z > 3, ** z > 7.1. Scan: best centre in +-0.6 MHz and its z.")
    for r in SEEDS:
        for W in WS:
            q = out[f"W{W}_r{r}"]
            print(f"r{r} W{W:<2} pred {q['pred']['centre']:+6.2f}: z {q['pred']['z']:+6.1f}{flag(q['pred']['z'])}"
                  f" ({q['pred']['depth']:+.3f}, err {q['pred']['err_total']:.3f}) | -4.0: {q['-4.0']['z']:+6.1f}"
                  f"{flag(q['-4.0']['z'])} ({q['-4.0']['depth']:+.3f}) | pred-+1: {q['pred-1']['z']:+5.1f} {q['pred+1']['z']:+5.1f}"
                  f" | -4+-1: {q['-4.0-1']['z']:+5.1f} {q['-4.0+1']['z']:+5.1f} | scan -4: {q['scan-4.0']['centre']:+.3f}"
                  f" z {q['scan-4.0']['z']:+5.1f}{flag(q['scan-4.0']['z'])} | ctl scans max z -2: {q['scan-2.0']['z']:+5.1f},"
                  f" -6: {q['scan-6.0']['z']:+5.1f}")
    for name in ("pred", "-4.0", "pred-1", "pred+1", "-4.0-1", "-4.0+1", "scan-4.0", "scan-2.0", "scan-6.0"):
        z = np.array([out[f"W{W}_r{r}"][name]["z"] for W in WS for r in SEEDS])
        print(f"{name:>9}: z > 3 in {int((z > 3).sum())}/30, z > 7.1 in {int((z > 7.1).sum())}/30")

    # figure
    use_style()
    col = dict(zip(WS, sequential(3)))
    fig, axes = plt.subplots(2, 5, figsize=(15, 5.6), squeeze=False)
    k = 10                                                           # 0.05 MHz boxcar, display only
    for ax, r in zip(axes.ravel(), SEEDS):
        p = -PRED[r]
        lo, hi = min(p, -4.0) - 0.9, max(p, -4.0) + 0.9
        ax.axhline(1, **GUIDE)
        ax.axvspan(p - 0.1, p + 0.1, color=CRIMSON, alpha=0.18, lw=0, zorder=0)
        ax.axvline(-4.0, color=GRAY, lw=0.8, ls=":", zorder=1)
        m = (OM >= lo) & (OM <= hi)
        for W in WS:
            y = np.convolve(curves[W, r], np.ones(k) / k, mode="same")
            ax.plot(OM[m], y[m], lw=0.8, color=col[W], label=f"$W$ = {W}")
        ax.set_xlim(lo, hi)
        ax.set_ylim(0.4, 1.5)
        ax.set_title(f"r{r}, predicted −{PRED[r]:.2f}")
        ax.set_xlabel(r"$\omega$ (MHz)")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$S_1/S_0$")
    axes[0, 0].legend(loc="lower left", fontsize=7)
    fig.suptitle(r"$\sqrt{2}\Omega_c$ = 4.0 MHz; red band: predicted hole (±0.1 MHz), dotted: −4.0 MHz; 0.05 MHz boxcar")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    path = os.path.join(REPO, "autoresearch", "figures", "C3_hole_position_E005_statistic.png")
    assert not os.path.exists(path)
    fig.savefig(path)
    print("wrote", path)


if __name__ == "__main__":
    main()
