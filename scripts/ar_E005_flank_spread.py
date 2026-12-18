#!/usr/bin/env python3
"""Autoresearch E005, parts 1-2: dip depth with an error bar that includes the choice of flank, and a clean figure.

Same data, spectra and dip window as scripts/ar_E005_dip_vs_local_baseline.py (December, omega_c = 4.0 MHz,
r309-318 x i14-63, S0 = Haar snapshot, S1 = after one cycle). New here:
    flank variants  inner edge 0.25 / 0.30 / 0.35 MHz x outer edge 0.50 / 0.60 / 0.70 MHz from the centre (9 choices)
    err_flank       standard deviation of the depth over the 9 choices
    err_total       sqrt(err_boot^2 + err_flank^2), err_boot from the first run (E005_dip_numbers.json, flanks 0.30-0.60)
    pass            depth (main choice 0.30-0.60) > 3 err_total; at +4.0 also the two-sided |depth| > 3 err_total
Centres: -4.0 (question), +4.0 (mirror), -2.0 and -6.0 (controls, any pass there is false).

Outputs: autoresearch/reports/E005_flank_numbers.json, autoresearch/figures/N1_dip_vs_local_baseline_v2.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E005_flank_spread.py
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
from ar_E005_dip_vs_local_baseline import load, spectra  # noqa: E402
from plot_style import GUIDE, edge, sequential, use_style  # noqa: E402

REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
CENTRES = [-4.0, 4.0, -2.0, -6.0]
HALF_DIP = 0.10
INNER, OUTER = (0.25, 0.30, 0.35), (0.50, 0.60, 0.70)
SEEDS = list(range(309, 319))


def depth(s0: np.ndarray, s1: np.ndarray, om: np.ndarray, c: float, fi: float, fo: float) -> float:
    """s0, s1: (n_init, n_omega) of one realization; dip c +- HALF_DIP, flanks c +- [fi, fo]."""
    def R(lo, hi):
        m = (om >= lo - 1e-9) & (om <= hi + 1e-9)
        return s1[:, m].mean(0).sum() / s0[:, m].mean(0).sum()
    return 1.0 - R(c - HALF_DIP, c + HALF_DIP) / (0.5 * (R(c - fo, c - fi) + R(c + fi, c + fo)))


def main() -> None:
    with open(os.path.join(REP, "E005_dip_numbers.json")) as fh:
        first = json.load(fh)
    res, curves = {}, {}
    for W in WS:
        seeds, tau, C = load(W)
        assert seeds == SEEDS
        for c in CENTRES:
            om = np.round(np.arange(c - 0.75, c + 0.75 + 0.0025, 0.005), 6)
            S = spectra(C, tau, om)                                     # (10, 50, 2, n_om)
            for k, r in enumerate(SEEDS):
                s0, s1 = S[k, :, 0], S[k, :, 1]
                var = np.array([depth(s0, s1, om, c, fi, fo) for fi in INNER for fo in OUTER])
                q = first[f"W{W}_r{r}_c{c:+.1f}"]
                main_d = depth(s0, s1, om, c, 0.30, 0.60)
                assert abs(main_d - q["depth"]) < 1e-9                  # same statistic as the first run
                ef = float(var.std())
                et = float(np.hypot(q["err"], ef))
                res[f"W{W}_r{r}_c{c:+.1f}"] = {"depth": main_d, "err_boot": q["err"], "err_flank": ef,
                                               "err_total": et, "range_flank": [float(var.min()), float(var.max())],
                                               "z": main_d / et}
                if c == -4.0:
                    curves[W, r] = (om, s1.mean(0) / s0.mean(0))
    with open(os.path.join(REP, "E005_flank_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    for c in CENTRES:
        print(f"\ncentre {c:+.1f}: depth, err_boot, err_flank, err_total, z (pass: depth > 3 err_total)")
        for W in WS:
            p_old = [r for r in SEEDS if first[f"W{W}_r{r}_c{c:+.1f}"]["sigma"] > 3]
            p_new = [r for r in SEEDS if res[f"W{W}_r{r}_c{c:+.1f}"]["z"] > 3]
            two = [r for r in SEEDS if abs(res[f"W{W}_r{r}_c{c:+.1f}"]["z"]) > 3]
            print(f"  W = {W:<2} pass, boot only: {p_old}; with flank: {p_new}; two-sided |z| > 3: {two}")
            for r in SEEDS:
                q = res[f"W{W}_r{r}_c{c:+.1f}"]
                print(f"     r{r} {q['depth']:+.3f}  {q['err_boot']:.3f}  {q['err_flank']:.3f}  {q['err_total']:.3f}  {q['z']:+5.1f}")

    # figure: rows 1-2 the S1/S0 curves per seed (no text on the data), row 3 the depths with total error bars
    use_style()
    col = dict(zip(WS, sequential(3)))
    fig = plt.figure(figsize=(15, 8.2))
    gs = fig.add_gridspec(3, 5, height_ratios=[1, 1, 1.05])
    axes = [fig.add_subplot(gs[i // 5, i % 5]) for i in range(10)]
    for i, (ax, r) in enumerate(zip(axes, SEEDS)):
        ax.axvspan(-4.0 - HALF_DIP, -4.0 + HALF_DIP, color="0.82", lw=0)
        for lo, hi in ((-4.6, -4.3), (-3.7, -3.4)):
            ax.axvspan(lo, hi, color="0.93", lw=0)
        ax.axhline(1, **GUIDE)
        for W in WS:
            om, ratio = curves[W, r]
            ax.plot(om, ratio, lw=0.9, color=col[W], label=f"$W$ = {W}")
        ax.text(0.04, 0.95, f"r{r}", transform=ax.transAxes, va="top", ha="left")
        ax.set_xlim(-4.7, -3.3)
        ax.set_ylim(0.4, 1.45)
        if i % 5:
            ax.set_yticklabels([])
        else:
            ax.set_ylabel(r"$S_1/S_0$")
        if i >= 5:
            ax.set_xlabel(r"$\omega$ (MHz)")
        else:
            ax.set_xticklabels([])
    axes[0].legend(loc="lower left", fontsize=7)
    ax = fig.add_subplot(gs[2, :])
    ax.axhline(0, **GUIDE)
    for j, W in enumerate(WS):
        x = np.arange(10) + (j - 1) * 0.22
        d = np.array([res[f"W{W}_r{r}_c-4.0"]["depth"] for r in SEEDS])
        e = np.array([res[f"W{W}_r{r}_c-4.0"]["err_total"] for r in SEEDS])
        sig = d > 3 * e
        ax.errorbar(x, d, yerr=e, fmt="none", ecolor=col[W], elinewidth=0.8, zorder=2)
        ax.plot(x[sig], d[sig], "o", ms=6, color=col[W], mec=edge(col[W]), mew=0.6, zorder=3,
                label=f"$W$ = {W}, > 3 errors")
        ax.plot(x[~sig], d[~sig], "o", ms=6, mfc="white", mec=col[W], mew=0.9, zorder=3)
    ax.set_xticks(range(10))
    ax.set_xticklabels([f"r{r}" for r in SEEDS])
    ax.set_xlim(-0.5, 9.5)
    ax.set_ylabel("depth at −4.0 MHz")
    ax.legend(loc="upper right", fontsize=7, ncols=3)
    fig.suptitle(r"$\sqrt{2}\Omega_c$ = 4.0 MHz; dip window dark, flanks light; open circles below 3 errors")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    out = os.path.join(FIG, "N1_dip_vs_local_baseline_v2.png")
    assert not os.path.exists(out)
    fig.savefig(out)
    print("\nwrote", out)


if __name__ == "__main__":
    main()
