#!/usr/bin/env python3
"""Autoresearch E045: per realization, is the tail-ratio peak at 4.0 MHz (K9, E044) set by the NV-P1 couplings?

Inputs: autoresearch/reports/E044_numbers.json (tail ratio TR = kappa_+/kappa_- and plateau ratio c-/c+ per
realization r309-458 and probe frequency, July runs, E041 definitions), and the couplings J_0i rebuilt from the
point seed (scripts/ar_E007_plateau_vs_static_field.py: couplings(), validated there by c_pred, rho 0.95-0.98).
Per realization:
    background B = median TR over the points >= 0.5 MHz from 4.0 (W = 5, 10: 2, 3, 3.5, 4.5, 5, 6; W = 0: also
                   1 and 8), defined if at least half of them are defined
    peak contrast K = TR(4.0) / B
    |J0i|max; <sin^2 theta> = plain mean over the 2^16 z-configurations of 4b^2/(omega^2 + 4b^2),
    b = sum_i (J0i/4) s_i, omega = 4.0 MHz (the code's NV term is (omega/2) sigma_x, so this is b^2/((omega/2)^2+b^2))
    c-/c+ at 4.0 MHz
Spearman rho with a 95 % percentile bootstrap interval over realizations (2000 resamples); n used and dropped.
Prediction (dispatcher, 8d01d2a): (i) rho(B, |J0i|max) >= +0.4; (ii) rho(K, sin^2) <= -0.3; (iii) realizations
    with TR(4.0) undefined have median sin^2 > 0.8. W = 10 first, then 5 and 0.
Outputs: autoresearch/reports/E045_numbers.json, autoresearch/figures/K9_peak_vs_couplings.png.
"""

import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from ar_E007_plateau_vs_static_field import S_ALL, couplings  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

REP = os.path.join(REPO, "autoresearch", "reports")
SEEDS = list(range(309, 459))
OMEGA = 4.0
rng = np.random.default_rng(45)


def sin2(J0: np.ndarray) -> float:
    b = S_ALL @ (J0 / 4.0)
    return float(np.mean(4 * b ** 2 / (OMEGA ** 2 + 4 * b ** 2)))


def rho_ci(x: np.ndarray, y: np.ndarray) -> dict:
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n = len(x)
    r = spearmanr(x, y)[0]
    bs = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, n, n) for _ in range(2000))]
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    return {"rho": float(r), "lo": float(lo), "hi": float(hi), "n": int(n), "dropped": int(len(ok) - n)}


def main() -> None:
    e44 = json.load(open(os.path.join(REP, "E044_numbers.json")))
    J0 = np.array([couplings(s)[0] for s in SEEDS])                     # (150, 16)
    jmax = np.abs(J0).max(1)
    s2 = np.array([sin2(j) for j in J0])
    # check against E027's <sin^2 theta> at 4.0 for r309-318
    print("sin^2 theta at 4.0 MHz, r309-318:", " ".join(f"{v:.2f}" for v in s2[:10]))
    out = {"jmax": jmax.tolist(), "sin2": s2.tolist()}
    for W in ("10", "5", "0"):
        d = e44[W]
        wd = np.array(d["wd"])
        TR = np.array([[np.nan if v is None else v for v in row] for row in d["TR"]])   # (150, n_wd)
        PR = np.array(d["PR"], dtype=float)
        on = int(np.where(wd == 4.0)[0][0])
        bg_idx = np.where(np.abs(wd - 4.0) >= 0.5 - 1e-9)[0]
        nbg = np.isfinite(TR[:, bg_idx]).sum(1)
        B = np.where(nbg >= len(bg_idx) / 2, np.nanmedian(TR[:, bg_idx], axis=1), np.nan)
        K = TR[:, on] / B
        pr = PR[:, on]
        present_on = np.isfinite(pr)
        undef_on = present_on & ~np.isfinite(TR[:, on])
        res = {"B": B.tolist(), "K": K.tolist(), "PR_on": pr.tolist(), "n_missing_on": int((~present_on).sum()),
               "n_undefined_on": int(undef_on.sum()),
               "rho": {"B~jmax": rho_ci(jmax, B), "B~sin2": rho_ci(s2, B), "K~sin2": rho_ci(s2, K),
                       "K~jmax": rho_ci(jmax, K), "PR~sin2": rho_ci(s2, pr), "PR~jmax": rho_ci(jmax, pr)},
               "sin2_undefined_on": s2[undef_on].tolist(),
               "median_sin2_undefined_on": float(np.median(s2[undef_on])) if undef_on.any() else None,
               "median_sin2_defined_on": float(np.median(s2[present_on & np.isfinite(TR[:, on])]))}
        out[W] = res
        print(f"\nW = {W}: on-resonance missing {res['n_missing_on']}, undefined {res['n_undefined_on']}; "
              f"median sin^2 of undefined {res['median_sin2_undefined_on']}, of defined {res['median_sin2_defined_on']:.2f}")
        for k, v in res["rho"].items():
            print(f"  rho({k:<8}) {v['rho']:+.2f} [{v['lo']:+.2f}, {v['hi']:+.2f}]  n {v['n']}, dropped {v['dropped']}")
        print(f"  K: median {np.nanmedian(K):.2f}, quartiles {np.nanpercentile(K, [25, 75]).round(2).tolist()}; "
              f"B: median {np.nanmedian(B):.2f}; sin^2 < 0.1: median K {np.nanmedian(K[s2 < 0.1]):.2f} (n {np.isfinite(K[s2 < 0.1]).sum()}), "
              f"sin^2 > 0.5: median K {np.nanmedian(K[s2 > 0.5]):.2f} (n {np.isfinite(K[s2 > 0.5]).sum()})")
    with open(os.path.join(REP, "E045_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    use_style()
    col = {"10": CRIMSON, "5": SKY, "0": NAVY}
    fig, axes = plt.subplots(3, 2, figsize=(7.6, 7.6), sharex="col", squeeze=False)
    for W in ("0", "5", "10"):
        r = out[W]
        for c, (x, xl) in enumerate(((s2, r"$\langle\sin^2\theta\rangle$ at 4.0 MHz"), (jmax, r"$|J_{0i}|_\mathrm{max}$ (MHz)"))):
            for a, (key, yl) in enumerate((("K", r"peak contrast $K$"), ("B", r"background tail ratio"), ("PR_on", r"$c_-/c_+$ at 4.0 MHz"))):
                ax = axes[a, c]
                y = np.array(r[key], dtype=float)
                ax.plot(x, y, "o", ms=3.2, color=col[W], mec=edge(col[W]), mew=0.3, alpha=0.8,
                        label=f"$W$ = {W}" if (a, c) == (0, 0) else None)
                if key != "PR_on":
                    ax.set_yscale("log")
                if c == 0:
                    ax.set_ylabel(yl)
                if a == 2:
                    ax.set_xlabel(xl)
                if c == 1:
                    ax.set_xscale("log")
    for ax in axes.ravel():
        ax.axhline(1, **GUIDE)
    for c in range(2):
        for a_, (lo, hi, tk) in enumerate(((0.5, 10, [0.5, 1, 2, 5, 10]), (0.7, 5, [1, 2, 4]))):
            axes[a_, c].set_ylim(lo, hi)
            axes[a_, c].set_yticks(tk)
            axes[a_, c].set_yticklabels([f"{t:g}" for t in tk])
            axes[a_, c].minorticks_off()
        axes[2, c].set_ylim(0.95, 1.95)
    axes[2, 1].set_xticks([0.3, 1, 3, 10, 30])
    axes[2, 1].set_xticklabels(["0.3", "1", "3", "10", "30"])
    axes[0, 0].legend(loc="upper right", fontsize=7)
    fig.suptitle("150 realizations, one cycle at 4.0 MHz; tail rates as E041")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "K9_peak_vs_couplings.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
