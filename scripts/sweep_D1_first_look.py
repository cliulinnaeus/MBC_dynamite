#!/usr/bin/env python3
"""Frequency sweep, step F8 decision: first look at block D1 (S_1 after one cooling cycle at 3.0 and 5.0 MHz).

Data (read only):
    D1        results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1/r{309..318}_i{14..63}.h5   C (1, 2001)
    December  results/nv_field_autocorr_L17_W{W}_Omega2.828_n1/r..._i....h5                     C (2, 2001)
              snapshot 0 = Haar state (S_0, independent of Omega), snapshot 1 = after one cycle at 4.0 MHz.
C is stored conjugated (as in notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb); spectrum
S(omega) = 2 Re sum_tau w(tau) dtau e^{i omega tau} C(tau), Hann window w = cos^2(pi tau / 2T), T = 200 us.

Hole statistic, fixed in plan.md (F10) on 2026-12-16 17:35 before any D1 result was opened, identical to
scripts/ar_E005_dip_vs_local_baseline.py with the centre at c = -omega_c:
    dip c +- 0.10 MHz, flanks c +- [0.30, 0.60], depth = 1 - R(dip) / mean R(flanks), R = band sum S_1 / band sum S_0,
    paired bootstrap over the 50 initial states (2000 resamples), counted if depth > 3 errors.
    Mirror at +omega_c. Controls: each cooled spectrum evaluated at the two frequencies at which it was not cooled.
Also, disorder averaged: R(+-omega_c) in the dip window, S_1/S_0 averaged over realizations and initial states.

Outputs: autoresearch/figures/F8_D1_first_look.png, autoresearch/reports/F8_D1_numbers.json, table on stdout.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_D1_first_look.py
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
from plot_style import CRIMSON, GUIDE, NAVY, SKY, use_style  # noqa: E402

RES = os.path.join(REPO, "results")
WS = [0, 5, 10]
OMC = {3.0: "2.121", 4.0: "2.828", 5.0: "3.536"}            # sqrt2*Omega_c (MHz) -> Omega_c label
HALF_DIP, FL_IN, FL_OUT = 0.10, 0.30, 0.60
TMAX, N_BOOT = 200.0, 2000
rng = np.random.default_rng(0)


def read_dir(d: str, snaps: list[int]) -> tuple[np.ndarray, np.ndarray]:
    """Returns tau (n_tau,) and C (n_real=10, n_init=50, len(snaps), n_tau), conjugated."""
    raw, tau = {}, None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            raw[r, i] = h["autocorr/default/C"][()][snaps]
            t = h["autocorr/tprime"][()]
        assert tau is None or np.array_equal(t, tau)
        tau = t
    seeds, inits = sorted({k[0] for k in raw}), sorted({k[1] for k in raw})
    assert seeds == list(range(309, 319)) and inits == list(range(14, 64)) and len(raw) == 500, d
    C = np.conj(np.array([[raw[r, i] for i in inits] for r in seeds]))
    assert np.isfinite(C).all(), d
    return tau, C


def spectra(C: np.ndarray, tau: np.ndarray, omega: np.ndarray) -> np.ndarray:
    """(..., n_tau) -> (..., n_omega), Hann window."""
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    w = dt * np.cos(np.pi * tau / (2 * TMAX)) ** 2
    return 2 * (C @ (np.exp(1j * np.outer(tau, omega)) * w[:, None])).real


def band(om: np.ndarray, lo: float, hi: float) -> np.ndarray:
    return (om >= lo - 1e-9) & (om <= hi + 1e-9)


def depth(s0: np.ndarray, s1: np.ndarray, om: np.ndarray, c: float) -> float:
    """s0, s1: (n_init, n_omega) of one realization."""
    def R(lo, hi):
        m = band(om, lo, hi)
        return s1[:, m].mean(0).sum() / s0[:, m].mean(0).sum()
    return 1.0 - R(c - HALF_DIP, c + HALF_DIP) / (0.5 * (R(c - FL_OUT, c - FL_IN) + R(c + FL_IN, c + FL_OUT)))


def main() -> None:
    om = np.round(np.arange(-8.0, 8.0 + 0.0025, 0.005), 6)
    S0, S1 = {}, {}
    for W in WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        S = spectra(Cd, tau, om)                                     # (10, 50, 2, n_om)
        S0[W], S1[W, 4.0] = S[:, :, 0], S[:, :, 1]
        for wc in (3.0, 5.0):
            tau2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{OMC[wc]}_s1"), [0])
            assert np.array_equal(tau, tau2)
            S1[W, wc] = spectra(C1, tau, om)[:, :, 0]
    out = {}
    seeds = list(range(309, 319))
    print("Hole depth at -omega_c (cooling side) per realization; * = depth > 3 errors. Controls: the same\n"
          "spectrum at the other two -omega. Mirror: the same spectrum at +omega_c.")
    for W in WS:
        for wc in (3.0, 4.0, 5.0):
            row = {}
            for c in (-3.0, -4.0, -5.0, wc):
                d, e = [], []
                for k in range(10):
                    s0, s1 = S0[W][k], S1[W, wc][k]
                    d.append(depth(s0, s1, om, c))
                    e.append(np.std([depth(s0[ix], s1[ix], om, c) for ix in (rng.integers(0, 50, 50) for _ in range(N_BOOT))]))
                d, e = np.array(d), np.array(e)
                row[f"{c:+.1f}"] = {"depth": d.tolist(), "err": e.tolist(), "n_sig": int((d > 3 * e).sum()),
                                    "median_depth": float(np.median(d))}
            # disorder-averaged band ratio in the dip window at -omega_c and +omega_c
            for sgn in (-1, 1):
                m = band(om, sgn * wc - HALF_DIP, sgn * wc + HALF_DIP)
                row[f"Ravg{sgn * wc:+.1f}"] = float(S1[W, wc][:, :, m].mean((0, 1)).sum() / S0[W][:, :, m].mean((0, 1)).sum())
            out[f"W{W}_wc{wc}"] = row
            hole = row[f"{-wc:+.1f}"]
            ctrl = [f"{c}: {row[c]['n_sig']}/10" for c in ("-3.0", "-4.0", "-5.0") if c != f"{-wc:+.1f}"]
            print(f"W = {W:<2} cooled at {wc} MHz: hole at -{wc}: {hole['n_sig']}/10 significant, median depth "
                  f"{hole['median_depth']:+.3f} | controls {', '.join(ctrl)} | mirror +{wc}: "
                  f"{row[f'{wc:+.1f}']['n_sig']}/10 (median {row[f'{wc:+.1f}']['median_depth']:+.3f}) | "
                  f"<S1/S0> at -wc {row[f'Ravg{-wc:+.1f}']:.3f}, +wc {row[f'Ravg{wc:+.1f}']:.3f}")
            print("      per seed: " + " ".join(
                f"r{s}:{hole['depth'][k]:+.2f}{'*' if hole['depth'][k] > 3 * hole['err'][k] else ' '}" for k, s in enumerate(seeds)))
    with open(os.path.join(REPO, "autoresearch", "reports", "F8_D1_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # figure: disorder-averaged S1/S0 against omega, one column per W, three cooling frequencies
    use_style()
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    fig, axes = plt.subplots(1, 3, figsize=(10, 3.0), sharey=True, squeeze=False)
    k = int(round(0.05 / 0.005))                                     # 0.05 MHz boxcar, display only
    for ax, W in zip(axes[0], WS):
        ax.axhline(1, **GUIDE)
        for wc in (3.0, 4.0, 5.0):
            r = S1[W, wc].mean((0, 1)) / S0[W].mean((0, 1))
            r = np.convolve(r, np.ones(k) / k, mode="same")
            ax.plot(om, r, lw=0.9, color=col[wc], label=rf"$\sqrt{{2}}\Omega_c$ = {wc:.1f} MHz")
            for s in (-1, 1):
                ax.axvline(s * wc, color=col[wc], lw=0.6, ls=":", zorder=1)
        ax.set_title(f"$W$ = {W}")
        ax.set_xlim(-7, 7)
        ax.set_ylim(0.5, 1.5)
        ax.set_xlabel(r"$\omega$ (MHz)")
    axes[0, 0].set_ylabel(r"$\langle S_1\rangle / \langle S_0\rangle$")
    axes[0, 0].legend(loc="upper left", fontsize=7)
    fig.suptitle("One cooling cycle, 10 realizations × 50 initial states")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "F8_D1_first_look.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
