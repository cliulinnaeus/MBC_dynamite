#!/usr/bin/env python3
"""Autoresearch E028 part 1: do strongly coupled seeds lose spectral weight over a band ending at the predicted
splitting (an edge), rather than in a dip?

Data (read only): December runs results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1, r309-318 x i14-63,
omega_c = 4.0 MHz; S0 = Haar snapshot, S1 = after one cycle; Hann-window spectra as in E005 / E026.

Edge statistic at a centre c < 0 (cooling side), width w:
    R(a, b) = band sum S1 / band sum S0 of the init-averaged spectra over [a, b]
    step    = 1 - R(c, c + w) / R(c - w, c)        inside = towards -omega_c, outside = beyond c
err_boot: 2000 bootstrap resamples of the 50 inits; err_width: std of step over w = 0.4, 0.6, 0.8 MHz;
err_total = err_boot (+) err_width; main w = 0.6; z = step / err_total.
Test centres: -|omega_pred| from E010_theorist.md for r318 (7.35), r311 (4.63), r314 (4.57); r313 (13.99) and
r316 (13.67) reported only if measurable (err_total < 0.1).
Controls, fixed before the run (dispatcher, E028): the same statistic at c +- 1.0 and c +- 2.0 MHz for the same
seeds, and at c = -7.35 in the nine other seeds. Judged against the z spread of the controls.

Outputs: autoresearch/reports/E028_numbers.json, autoresearch/figures/C3_edge_statistic.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E028_edge_statistic.py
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
PRED = {311: 4.63, 313: 13.99, 314: 4.57, 316: 13.67, 318: 7.35}
DW = 0.005
OM = np.round(np.arange(-17.0, -0.5 + DW / 2, DW), 6)
WIDTHS = (80, 120, 160)                                              # 0.4, 0.6, 0.8 MHz in grid steps
MAIN = 120
N_BOOT = 2000
rng = np.random.default_rng(0)


def spectra2d(C: np.ndarray, tau: np.ndarray) -> np.ndarray:
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    K = np.exp(1j * np.outer(tau, OM)) * (dt * np.cos(np.pi * tau / (2 * TMAX)) ** 2)[:, None]
    shp = C.shape[:-1]
    return 2 * (C.reshape(-1, C.shape[-1]) @ K).real.reshape(*shp, len(OM))


def ix(c: float) -> int:
    i = int(round((c - OM[0]) / DW))
    assert abs(OM[i] - c) < 1e-6 and i - 160 >= 0 and i + 161 <= len(OM), c
    return i


def step_at(m0: np.ndarray, m1: np.ndarray, i: int, w: int) -> np.ndarray:
    """m0, m1 (..., n_om) -> step (...) at centre index i, width w steps."""
    def R(lo, hi):
        return m1[..., lo:hi + 1].sum(-1) / m0[..., lo:hi + 1].sum(-1)
    return 1.0 - R(i, i + w) / R(i - w, i)


def stat(s0: np.ndarray, s1: np.ndarray, c: float) -> dict:
    i = ix(c)
    m0, m1 = s0.mean(0), s1.mean(0)
    st = float(step_at(m0, m1, i, MAIN))
    ew = float(np.std([step_at(m0, m1, i, w) for w in WIDTHS]))
    cnt = rng.multinomial(s0.shape[0], np.full(s0.shape[0], 1 / s0.shape[0]), size=N_BOOT)
    eb = float(step_at(cnt @ s0 / s0.shape[0], cnt @ s1 / s0.shape[0], i, MAIN).std())
    et = float(np.hypot(eb, ew))
    return {"centre": c, "step": st, "err_boot": eb, "err_width": ew, "err_total": et, "z": st / et}


def main() -> None:
    out, curves = {}, {}
    for W in WS:
        seeds, tau, C = load(W)
        assert seeds == SEEDS
        S = spectra2d(C, tau)
        for k, r in enumerate(SEEDS):
            s0, s1 = S[k, :, 0], S[k, :, 1]
            curves[W, r] = s1.mean(0) / s0.mean(0)
            if r in PRED:
                c = -PRED[r]
                out[f"test_W{W}_r{r}"] = stat(s0, s1, c)
                for d in (-2.0, -1.0, 1.0, 2.0):
                    if -16.2 <= c + d <= -1.4:
                        out[f"ctl_shift_W{W}_r{r}_{d:+.0f}"] = stat(s0, s1, round(c + d, 6))
            if r != 318:
                out[f"ctl_735_W{W}_r{r}"] = stat(s0, s1, -7.35)
    with open(os.path.join(REPO, "autoresearch", "reports", "E028_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    meas = {k: v for k, v in out.items() if v["err_total"] < 0.1}
    zc = np.array([v["z"] for k, v in meas.items() if k.startswith("ctl")])
    s = zc.std()
    print(f"controls (measurable, err_total < 0.1): n = {len(zc)}, mean z {zc.mean():+.2f}, std z {s:.2f}, "
          f"|z| > 3: {int((abs(zc) > 3).sum())}, z > 3: {int((zc > 3).sum())}, 95th pct z {np.percentile(zc, 95):+.2f}, "
          f"max z {zc.max():+.2f}")
    n_unm = sum(1 for k, v in out.items() if k.startswith("ctl") and v["err_total"] >= 0.1)
    print(f"controls not measurable: {n_unm}")
    for r in PRED:
        for W in WS:
            q = out[f"test_W{W}_r{r}"]
            sh = " ".join(f"{d:+.0f}:{out[f'ctl_shift_W{W}_r{r}_{d:+.0f}']['z']:+5.1f}" for d in (-2.0, -1.0, 1.0, 2.0)
                          if f"ctl_shift_W{W}_r{r}_{d:+.0f}" in out)
            print(f"r{r} W{W:<2} c {q['centre']:+.2f}: step {q['step']:+.3f} ± {q['err_total']:.3f} "
                  f"(boot {q['err_boot']:.3f}, width {q['err_width']:.3f}) z {q['z']:+5.1f}  z/std {q['z'] / s:+5.1f}"
                  f"{'  UNMEASURABLE' if q['err_total'] >= 0.1 else ''} | shifts {sh}")
    print("step at -7.35 in the other seeds (z): " + "; ".join(
        f"r{r} " + "/".join(f"{out[f'ctl_735_W{W}_r{r}']['z']:+.1f}" for W in WS) for r in SEEDS if r != 318))

    use_style()
    col = dict(zip(WS, sequential(3)))
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.2), squeeze=False)
    k = 20                                                           # 0.1 MHz boxcar, display only
    for ax, r in zip(axes[0], (318, 311, 314)):
        c = -PRED[r]
        lo, hi = c - 1.5, -3.0
        ax.axhline(1, **GUIDE)
        ax.axvspan(c, c + 0.6, color=CRIMSON, alpha=0.16, lw=0, zorder=0)
        ax.axvspan(c - 0.6, c, color=GRAY, alpha=0.18, lw=0, zorder=0)
        ax.axvline(c, color=CRIMSON, lw=0.8, zorder=1)
        ax.axvline(-4.0, color=GRAY, lw=0.8, ls=":", zorder=1)
        m = (OM >= lo) & (OM <= hi)
        for W in WS:
            y = np.convolve(curves[W, r], np.ones(k) / k, mode="same")
            ax.plot(OM[m], y[m], lw=0.8, color=col[W], label=f"$W$ = {W}")
        ax.set_xlim(lo, hi)
        ax.set_ylim(0.5, 1.3)
        ax.set_title(f"r{r}, predicted −{PRED[r]:.2f}")
        ax.set_xlabel(r"$\omega$ (MHz)")
    axes[0, 0].set_ylabel(r"$S_1/S_0$")
    axes[0, 0].legend(loc="lower left", fontsize=7)
    fig.suptitle(r"$\sqrt{2}\Omega_c$ = 4.0 MHz; red: inside window, grey: outside window, dotted: −4.0 MHz; 0.1 MHz boxcar")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    path = os.path.join(REPO, "autoresearch", "figures", "C3_edge_statistic.png")
    assert not os.path.exists(path)
    fig.savefig(path)
    print("wrote", path)


if __name__ == "__main__":
    main()
