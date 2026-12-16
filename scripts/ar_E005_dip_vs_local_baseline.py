#!/usr/bin/env python3
"""Autoresearch E005, part 1: depth of the cooling hole against its LOCAL baseline, per realization and W.

Data (read only): results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1/r{309..318}_i{14..63}.h5 (December).
C stored conjugated; snapshot 0 = Haar state (S0), snapshot 1 = after one cycle at sqrt2*Omega = 4.0 (S1).
Spectrum exactly as notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb, cell 12, Hann window:
    S(omega) = 2 Re sum_tau w(tau) dtau e^{i omega tau} C(tau),   w = cos^2(pi tau / 2 T),  T = 200 us.

Windows, FIXED BEFORE LOOKING AT ANY PER-SEED OUTCOME (stated in the E005 report):
    dip      [c - 0.10, c + 0.10]          (the hole is ~0.2 MHz wide, report section 3.3)
    flanks   [c - 0.60, c - 0.30] and [c + 0.30, c + 0.60]   (0.2 MHz gap, so a dip displaced by ~0.1 does
             not leak into the baseline)
    R(win) = sum_win S1 / sum_win S0  (paired band ratio)
    depth  = 1 - R(dip) / mean(R(left flank), R(right flank))
    error  = std of depth over 2000 bootstrap resamples of the 50 initial states (S0 and S1 resampled together)
    a dip counts if depth > 3 * error.
Centres c: -4.0 (cooling side, the question), +4.0 (heating side), -2.0 and -6.0 (controls).
Position: |omega| of the minimum of the paired S1/S0 (init means) within [c - 0.3, c + 0.3].

Outputs: autoresearch/figures/N1_dip_vs_local_baseline.png, autoresearch/reports/E005_dip_numbers.json.
Run: ~/anaconda3/envs/py312/bin/python scripts/ar_E005_dip_vs_local_baseline.py
"""

import glob
import json
import os
import re
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import GUIDE, sequential, use_style  # noqa: E402

FIG = os.path.join(REPO, "autoresearch", "figures")
REP = os.path.join(REPO, "autoresearch", "reports")
WS = [0, 5, 10]
CENTRES = [-4.0, 4.0, -2.0, -6.0]
HALF_DIP, FL_IN, FL_OUT = 0.10, 0.30, 0.60
DW = 0.005                                                  # omega grid step (MHz, repo convention)
TMAX = 200.0
N_BOOT = 2000
rng = np.random.default_rng(0)


def load(W: int) -> tuple[list[int], np.ndarray, np.ndarray]:
    """Seeds, tau (n_tau,), C (n_real, n_init, 2, n_tau) real, conjugation as in the notebook."""
    raw, tau = {}, None
    for f in glob.glob(os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1", "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            raw[r, i] = h["autocorr/default/C"][()]
            tau = h["autocorr/tprime"][()]
    seeds, inits = sorted({k[0] for k in raw}), sorted({k[1] for k in raw})
    assert len(raw) == len(seeds) * len(inits) == 500
    C = np.conj(np.array([[raw[r, i] for i in inits] for r in seeds]))
    return seeds, tau, C


def spectra(C: np.ndarray, tau: np.ndarray, omega: np.ndarray) -> np.ndarray:
    """(n_real, n_init, 2, n_omega) Hann-window spectra."""
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    w = dt * np.cos(np.pi * tau / (2 * TMAX)) ** 2
    return 2 * (C @ (np.exp(1j * np.outer(tau, omega)) * w[:, None])).real


def depth(s0: np.ndarray, s1: np.ndarray, om: np.ndarray, c: float) -> float:
    """s0, s1: (n_init, n_omega) for one realization; returns the local dip depth."""
    def R(lo, hi):
        m = (om >= lo - 1e-9) & (om <= hi + 1e-9)
        return s1[:, m].mean(0).sum() / s0[:, m].mean(0).sum()
    base = 0.5 * (R(c - FL_OUT, c - FL_IN) + R(c + FL_IN, c + FL_OUT))
    return 1.0 - R(c - HALF_DIP, c + HALF_DIP) / base


def main() -> None:
    os.makedirs(FIG, exist_ok=True)
    res, curves = {}, {}
    for W in WS:
        seeds, tau, C = load(W)
        for c in CENTRES:
            om = np.round(np.arange(c - 0.7, c + 0.7 + DW / 2, DW), 6)
            S = spectra(C, tau, om)                                          # (10, 50, 2, n_om)
            for k, r in enumerate(seeds):
                s0, s1 = S[k, :, 0], S[k, :, 1]
                d = depth(s0, s1, om, c)
                n = s0.shape[0]
                bs = [depth(s0[idx], s1[idx], om, c) for idx in (rng.integers(0, n, n) for _ in range(N_BOOT))]
                e = float(np.std(bs))
                ratio = s1.mean(0) / s0.mean(0)
                near = np.abs(om - c) <= 0.3
                pos = float(abs(om[near][np.argmin(ratio[near])]))
                res[f"W{W}_r{r}_c{c:+.1f}"] = {"depth": float(d), "err": e, "sigma": float(d / e), "pos_absmin": pos}
                if c == -4.0:
                    curves[W, r] = (om, ratio)
    with open(os.path.join(REP, "E005_dip_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    seeds = list(range(309, 319))
    for c in CENTRES:
        print(f"\ncentre {c:+.1f} MHz: depth ± err (sigma) [position of min]; counted if depth > 3 err")
        cnt = {W: 0 for W in WS}
        for r in seeds:
            line = f"  r{r}"
            for W in WS:
                q = res[f"W{W}_r{r}_c{c:+.1f}"]
                hit = q["depth"] > 3 * q["err"]
                cnt[W] += hit
                line += f"   W{W:<2} {q['depth']:+.3f} ± {q['err']:.3f} ({q['sigma']:+5.1f}){'*' if hit else ' '} [{q['pos_absmin']:.3f}]"
            print(line)
        print("  count: " + ", ".join(f"W{W} {cnt[W]}/10" for W in WS))

    # figure: cooling side, per realization, three W as colours, windows shaded, depths written
    use_style()
    col = dict(zip(WS, sequential(3)))
    fig, axes = plt.subplots(2, 5, figsize=(15, 5.4), sharex=True, sharey=True, squeeze=False)
    for ax, r in zip(axes.ravel(), seeds):
        ax.axvspan(-4.0 - HALF_DIP, -4.0 + HALF_DIP, color="0.8", alpha=0.6, lw=0)
        for lo, hi in ((-4.0 - FL_OUT, -4.0 - FL_IN), (-4.0 + FL_IN, -4.0 + FL_OUT)):
            ax.axvspan(lo, hi, color="0.9", alpha=0.6, lw=0)
        ax.axhline(1, **GUIDE)
        for i, W in enumerate(WS):
            om, ratio = curves[W, r]
            ax.plot(om, ratio, lw=0.9, color=col[W], label=f"$W$ = {W}")
            q = res[f"W{W}_r{r}_c-4.0"]
            ax.text(0.03, 0.05 + 0.09 * i, f"$W$ = {W}: {q['depth']:+.3f} ± {q['err']:.3f}"
                    + (" *" if q["depth"] > 3 * q["err"] else ""), transform=ax.transAxes, fontsize=6.5, color=col[W])
        ax.set_title(f"r{r}")
        ax.set_xlim(-4.7, -3.3)
        ax.set_ylim(0.4, 1.4)
    for ax in axes[1]:
        ax.set_xlabel(r"$\omega$ (MHz)")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$S_1/S_0$")
    axes[0, 0].legend(loc="upper left", fontsize=6.5)
    fig.suptitle("Cooling side: dip window (dark) and flanking baseline (light); depth = 1 − R(dip)/R(flanks), * > 3σ")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "N1_dip_vs_local_baseline.png"))
    plt.close(fig)
    print("\nwrote figure")


if __name__ == "__main__":
    main()
