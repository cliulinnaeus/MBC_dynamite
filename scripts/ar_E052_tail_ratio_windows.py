#!/usr/bin/env python3
"""Autoresearch E052: is the probe asymmetry there when the probe starts, or does it build up over the 200 us?

Data: the K9 files of E044 (job list and loader imported from scripts/ar_E044_tail_ratio_width.py), 150 realizations
r309-458, three W, init-averaged NV energy, dt = 2 us. x = E_NV(t)/E_NV(0).
Windows (fixed by the dispatcher, E052):
    kappa_early = -ln[x(60)/x(4)] / 56 us,   kappa_late = -ln[x(200)/x(60)] / 140 us,
    full (E041): kappa = -ln[x(200)/x(4)] / 196 us.
    TR_w = kappa_+/kappa_- in each window; undefined if either rate <= 0 or a log argument is not positive.
Bins: <sin^2 theta> at 4.0 MHz (E045): < 0.1, 0.1-0.5, > 0.5. Median per probe frequency, 95 % percentile bootstrap
over realizations (2000); n = defined in that window; undefined fraction reported of the realizations present.
Prediction test (queue.md, 50bb151), fixed here before the run: in the weak-tilt bin, excess e_w = median TR_w - 1;
    pass at a frequency if e_early >= 0.5 e_full. "Off resonance" summary = all off-resonance frequencies of that W
    and their count passing; "wrong if" at W = 0 off resonance e_early < 0.5 e_full (reported per frequency and for
    the median over off-resonance frequencies of the bin medians).
Raw curves: pointwise median of x_+(t) and x_-(t) over the weak-tilt bin at 2.0, 4.0, 6.0 MHz.
Outputs: autoresearch/reports/E052_numbers.json, autoresearch/figures/K9_tail_ratio_windows.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E052_tail_ratio_windows.py
"""

import importlib.util
import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

spec = importlib.util.spec_from_file_location("e044", os.path.join(REPO, "scripts", "ar_E044_tail_ratio_width.py"))
e044 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(e044)

REP = os.path.join(REPO, "autoresearch", "reports")
I4, I60, I200 = 2, 30, 100
WIN = {"early": (I4, I60, 56.0), "late": (I60, I200, 140.0), "full": (I4, I200, 196.0)}
COL = {0: NAVY, 5: SKY, 10: CRIMSON}
rng = np.random.default_rng(0)


def rate(x: np.ndarray, a: int, b: int, dt: float) -> np.ndarray:
    with np.errstate(invalid="ignore", divide="ignore"):
        return -np.log(x[:, b] / x[:, a]) / dt


def med_ci(x: np.ndarray) -> list:
    x = x[np.isfinite(x)]
    if len(x) < 3:
        return [float(np.median(x)) if len(x) else None, None, None, int(len(x))]
    bs = [np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(2000)]
    return [float(np.median(x)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), int(len(x))]


def main() -> None:
    sin2 = np.array(json.load(open(os.path.join(REP, "E045_numbers.json")))["sin2"])
    bins = {"<0.1": sin2 < 0.1, "0.1-0.5": (sin2 >= 0.1) & (sin2 <= 0.5), ">0.5": sin2 > 0.5}
    out, curves = {}, {}
    for W, sets in e044.SETS.items():
        wd = [w for w, _ in sets]
        row = {"wd": wd, "bins": {b: {w: {} for w in WIN} for b in bins}, "undefined_frac": {w: [] for w in WIN},
               "n_present": []}
        curves[W] = {}
        for w_d, job in sets:
            Ep, _ = e044.load(job.format("p"))
            Em, _ = e044.load(job.format("m"))
            xp, xm = Ep / Ep[:, :1], Em / Em[:, :1]
            present = np.isfinite(xp[:, 0]) & np.isfinite(xm[:, 0])
            row["n_present"].append(int(present.sum()))
            for wn, (a, b, dt) in WIN.items():
                kp, km = rate(xp, a, b, dt), rate(xm, a, b, dt)
                tr = np.where((kp > 0) & (km > 0) & np.isfinite(kp) & np.isfinite(km), kp / km, np.nan)
                row["undefined_frac"][wn].append(float(1 - np.isfinite(tr[present]).mean()))
                for bn, m in bins.items():
                    row["bins"][bn][wn].setdefault("per_wd", []).append(med_ci(tr[m]))
            if w_d in (2.0, 4.0, 6.0):
                m = bins["<0.1"] & present
                curves[W][w_d] = {"t": list(range(0, 201, 2)), "xp": np.median(xp[m], 0).tolist(),
                                  "xm": np.median(xm[m], 0).tolist(), "n": int(m.sum())}
        # prediction test, weak-tilt bin
        wk = row["bins"]["<0.1"]
        test = []
        for j, w_d in enumerate(wd):
            ee, ef = wk["early"]["per_wd"][j][0] - 1, wk["full"]["per_wd"][j][0] - 1
            test.append({"wd": w_d, "e_early": ee, "e_full": ef, "ratio": ee / ef if ef else None, "pass": bool(ee >= 0.5 * ef)})
        off = [t for t in test if t["wd"] != 4.0]
        ee_off = float(np.median([t["e_early"] for t in off]))
        ef_off = float(np.median([t["e_full"] for t in off]))
        row["test"] = {"per_wd": test, "off_pass_count": f"{sum(t['pass'] for t in off)}/{len(off)}",
                       "on_pass": [t for t in test if t["wd"] == 4.0][0]["pass"], "off_median_e_early": ee_off,
                       "off_median_e_full": ef_off, "off_median_pass": bool(ee_off >= 0.5 * ef_off)}
        out[W] = row
        print(f"\nW = {W}: undefined fraction early " + " ".join(f"{v:.2f}" for v in row["undefined_frac"]["early"])
              + " | late " + " ".join(f"{v:.2f}" for v in row["undefined_frac"]["late"])
              + " | full " + " ".join(f"{v:.2f}" for v in row["undefined_frac"]["full"]))
        for bn in bins:
            for wn in WIN:
                v = row["bins"][bn][wn]["per_wd"]
                print(f"   {bn:7s} {wn:5s}: " + "  ".join(
                    f"{w:g}:{q[0]:.3f}[{q[1]:.3f},{q[2]:.3f}]({q[3]})" if q[1] is not None else f"{w:g}:n{q[3]}"
                    for w, q in zip(wd, v)))
        print("   test weak bin: " + "  ".join(f"{t['wd']:g}: {t['e_early']:+.3f}/{t['e_full']:+.3f}={t['ratio']:.2f}"
                                               f"{'' if t['pass'] else ' FAIL'}" for t in test))
        print(f"   off resonance: {row['test']['off_pass_count']} pass; median e_early {ee_off:+.3f} vs e_full "
              f"{ef_off:+.3f} -> {'pass' if row['test']['off_median_pass'] else 'FAIL'}; on resonance "
              f"{'pass' if row['test']['on_pass'] else 'FAIL'}")
    json.dump({"windows": {k: [v[0] * 2, v[1] * 2, v[2]] for k, v in WIN.items()},
               "results": {str(k): v for k, v in out.items()},
               "curves": {str(W): {str(k): v for k, v in c.items()} for W, c in curves.items()}},
              open(os.path.join(REP, "E052_numbers.json"), "w"), indent=1)

    use_style()
    fig = plt.figure(figsize=(9.6, 5.6))
    gs = fig.add_gridspec(2, 3, height_ratios=[1, 1])
    ax = fig.add_subplot(gs[0, :])
    ax.axhline(1, **GUIDE)
    for W in (0, 5, 10):
        c = COL[W]
        wd = np.array(out[W]["wd"])
        for wn, mk, ls, dx in (("early", "o", "-", -0.04), ("late", "s", "--", 0.04)):
            v = np.array([[np.nan if q is None else q for q in r[:3]] for r in out[W]["bins"]["<0.1"][wn]["per_wd"]], float)
            ax.errorbar(wd + dx, v[:, 0], yerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]], fmt=mk + ls, ms=5, lw=1.0,
                        color=c, mec=edge(c) if wn == "early" else c, mfc=c if wn == "early" else "white", mew=0.8,
                        elinewidth=0.8, label=rf"$W$ = {W}, {wn} (4–60 μs)" if wn == "early" else rf"$W$ = {W}, late (60–200 μs)")
    ax.set_yscale("log")
    ax.set_ylim(0.95, 3.0)
    ax.set_yticks([1, 1.25, 1.5, 2, 3])
    ax.set_yticklabels(["1", "1.25", "1.5", "2", "3"])
    ax.minorticks_off()
    ax.set_xlabel(r"probe frequency $\omega_d$ (MHz)")
    ax.set_ylabel(r"median $\kappa_+/\kappa_-$")
    ax.set_title(r"(a) tail ratio per window, $\langle\sin^2\theta\rangle$ < 0.1")
    ax.legend(loc="upper right", fontsize=6.5, ncol=3)
    for k, w_d in enumerate((2.0, 4.0, 6.0)):
        ax = fig.add_subplot(gs[1, k])
        for W in (0, 5, 10):
            cv = curves[W][w_d]
            c = COL[W]
            ax.plot(cv["t"], cv["xp"], "-", color=c, lw=1.2, label=rf"$W$ = {W}, +X")
            ax.plot(cv["t"], cv["xm"], "--", color=c, lw=1.2, label=rf"$W$ = {W}, −X")
        ax.axvline(60, **GUIDE)
        ax.set_xlabel(r"$t$ (μs)")
        if k == 0:
            ax.set_ylabel(r"median $x_\pm(t)$")
        ax.set_title(rf"(b) $\omega_d$ = {w_d:g} MHz")
        if k == 2:
            ax.legend(loc="upper right", fontsize=6, ncol=2)
    fig.suptitle(r"One cycle at 4.0 MHz, then $\pm$X probe; 150 realizations")
    fig.tight_layout(h_pad=0.8, w_pad=0.5)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "K9_tail_ratio_windows.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
