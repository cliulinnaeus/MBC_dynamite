#!/usr/bin/env python3
"""Autoresearch E047: the Theorist's existing-data checks S2 and S3 (autoresearch/reports/E006_theorist.md).

S3  Plateau ratio c-/c+ (E041/E044 definition, x(2 us) of the -X probe over the +X probe) at 4.0 MHz against the
    wings, paired over realizations r309-458, per W. Per-realization values from autoresearch/reports/E044_numbers.json
    (key PR, shape (150, n_freq)). W = 0 at 4.0 MHz comes from prod_cooling_L17_Omega2.828_reset{p,m}X (E044).
    d_peak = PR(4.0) - [PR(3.5) + PR(4.5)] / 2,  d_wing = PR(3.5) - PR(4.5); mean and SEM over realizations
    where all three are finite. Tilt split with <sin^2 theta> at 4.0 MHz from E045_numbers.json (< 0.1, > 0.5).
S2  Normalised deficit against the early decorrelation of the bath field, r309-318, W = 5 and 10:
    deficit as in E012, measured plateau minus the static value c_pred = <h_x^2 / (h_x^2 + b^2)> (2^16 z-configs):
        tau = 2 us  <->  deficit at t = 2 us (first sample);  tau = 10 us  <->  mean over 2-10 us minus c_pred.
    Measured on the first cooling cycle (|-X> x Haar, prod_cooling_L17_Omega2.828_W{5,10}) as primary, and on the
    +/-X probe cycle mean (prod_reset_..._reset{p,m}X, the E007 data) as secondary.
    y = -deficit / (c_pred (1 - c_pred))  (positive = plateau below the static value)
    x = 1 - Re C0(tau) / C0(0), C0 = Haar (snapshot 0) NV-field autocorrelation, init-averaged,
        results/nv_field_autocorr_L17_W{W}_Omega2.828_n1 (stored conjugated; Re part used).
    Spearman rho over the 20 points with a 95 % percentile bootstrap (resample points, 4000); and the count of
    realizations with y(W = 5) > y(W = 10).
Outputs: autoresearch/reports/E047_numbers.json, autoresearch/figures/K2_S2_S3_checks.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E047_S2_S3_checks.py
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
from scipy.stats import spearmanr  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

GPU = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
SEEDS_ALL = list(range(309, 459))
SEEDS_S2 = list(range(309, 319))
HX = 2.0
S_ALL = 1 - 2 * ((np.arange(2 ** 16)[:, None] >> np.arange(16)) & 1)          # (65536, 16)
rng = np.random.default_rng(0)
COL = {0: NAVY, 5: SKY, 10: CRIMSON}


def j0(seed: int) -> np.ndarray:
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    _, Jzz = MakeInteractionMatrices(pts, box)
    return Jzz[0, 1:] * 1e-6                                                      # (16,) MHz


def mean_sem(x: np.ndarray) -> tuple[float, float, int]:
    x = x[np.isfinite(x)]
    return float(x.mean()), float(x.std(ddof=1) / np.sqrt(len(x))), int(len(x))


def med_boot(x: np.ndarray) -> tuple[float, float, float, int]:
    """Median, 95 % bootstrap interval, number of positive values."""
    x = x[np.isfinite(x)]
    bs = [np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(2000)]
    return float(np.median(x)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), int((x > 0).sum())


def plateau(path: str) -> tuple[float, float] | None:
    if not os.path.exists(path):
        return None
    with h5py.File(path, "r") as h:
        e, t = h["NV energy"][()], h["times"][()]
    y = e / e[0]
    assert abs(t[1] - 2.0) < 1e-9
    return float(y[1]), float(y[(t >= 2) & (t <= 10)].mean())


def c0(W: int) -> tuple[np.ndarray, np.ndarray]:
    """tau (n_tau,), Re C0 init-averaged (10 seeds, n_tau)."""
    d = os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1")
    acc: dict[int, list] = {}
    tau = None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, _ = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            acc.setdefault(r, []).append(np.conj(h["autocorr/default/C"][0]).real)
            tau = h["autocorr/tprime"][()]
    assert sorted(acc) == SEEDS_S2 and all(len(v) == 50 for v in acc.values()), d
    return tau, np.array([np.mean(acc[r], axis=0) for r in SEEDS_S2])


def s3() -> dict:
    e44 = json.load(open(os.path.join(REP, "E044_numbers.json")))
    sin2 = np.array(json.load(open(os.path.join(REP, "E045_numbers.json")))["sin2"])     # (150,)
    out = {}
    for W in ("0", "5", "10"):
        wd = list(e44[W]["wd"])
        PR = np.array(e44[W]["PR"], dtype=float)                                          # (150, n_freq)
        a, b, c = (PR[:, wd.index(f)] for f in (3.5, 4.0, 4.5))
        ok = np.isfinite(a) & np.isfinite(b) & np.isfinite(c)
        dpk = np.where(ok, b - (a + c) / 2, np.nan)
        dwg = np.where(ok, a - c, np.nan)
        row = {"n_used": int(ok.sum()), "n_dropped": int((~ok).sum()),
               "d_peak": mean_sem(dpk), "d_wing": mean_sem(dwg),
               "d_peak_median": med_boot(dpk), "d_wing_median": med_boot(dwg),
               "PR_minus1_4.0": mean_sem(np.where(ok, b - 1, np.nan)),
               "PR_minus1_wings": mean_sem(np.where(ok, (a + c) / 2 - 1, np.nan)),
               "d_peak_values": [None if not np.isfinite(v) else float(v) for v in dpk],
               "d_wing_values": [None if not np.isfinite(v) else float(v) for v in dwg]}
        for lab, m in (("sin2<0.1", sin2 < 0.1), ("sin2>0.5", sin2 > 0.5)):
            row[lab] = {"d_peak": mean_sem(np.where(m, dpk, np.nan)), "d_wing": mean_sem(np.where(m, dwg, np.nan)),
                        "d_peak_median": med_boot(np.where(m, dpk, np.nan)),
                        "d_wing_median": med_boot(np.where(m, dwg, np.nan)),
                        "PR_minus1_4.0": mean_sem(np.where(m & ok, b - 1, np.nan)),
                        "PR_minus1_wings": mean_sem(np.where(m & ok, (a + c) / 2 - 1, np.nan))}
        out[W] = row
        print(f"S3 W={W:>2}: n {row['n_used']}/{row['n_dropped']}  d_peak {row['d_peak'][0]:+.4f}+/-{row['d_peak'][1]:.4f}"
              f"  d_wing(3.5-4.5) {row['d_wing'][0]:+.4f}+/-{row['d_wing'][1]:.4f}  PR-1: 4.0 {row['PR_minus1_4.0'][0]:.4f}"
              f" wings {row['PR_minus1_wings'][0]:.4f}")
        print(f"      median d_peak {row['d_peak_median']}  median d_wing {row['d_wing_median']}")
        for lab in ("sin2<0.1", "sin2>0.5"):
            q = row[lab]
            print(f"      {lab}: n {q['d_peak'][2]} d_peak {q['d_peak'][0]:+.4f}+/-{q['d_peak'][1]:.4f} d_wing "
                  f"{q['d_wing'][0]:+.4f}+/-{q['d_wing'][1]:.4f}  PR-1 4.0 {q['PR_minus1_4.0'][0]:.4f} wings "
                  f"{q['PR_minus1_wings'][0]:.4f}  med d_peak {np.round(q['d_peak_median'], 4).tolist()} med d_wing "
                  f"{np.round(q['d_wing_median'], 4).tolist()}")
    return out


def rho_boot(x: np.ndarray, y: np.ndarray) -> tuple[float, float, float]:
    r = spearmanr(x, y).statistic
    bs = []
    for _ in range(4000):
        k = rng.integers(0, len(x), len(x))
        if len(np.unique(x[k])) > 2:
            bs.append(spearmanr(x[k], y[k]).statistic)
    lo, hi = np.nanpercentile(bs, [2.5, 97.5])
    return float(r), float(lo), float(hi)


def s2() -> dict:
    pred, pred_t, checks = {}, {}, []
    t_pl = np.arange(2.0, 10.01, 2.0)
    for s in SEEDS_S2:
        J = j0(s)
        b = S_ALL @ (J / 4.0)
        h2 = HX ** 2 + b ** 2
        pred[s] = float(np.mean(HX ** 2 / h2))
        ct = np.array([np.mean(HX ** 2 / h2 + (1 - HX ** 2 / h2) * np.cos(2 * np.sqrt(h2) * tt)) for tt in t_pl])
        pred_t[s] = (float(ct[0]), float(ct.mean()))                    # E012 c_pred(t): at 2 us, mean over 2-10 us
        checks.append(float(np.sum(J ** 2) / 16))
    out: dict = {"c_pred": pred}
    pts = {}
    for W in (5, 10):
        tau, C = c0(W)
        i2, i10 = int(np.argmin(abs(tau - 2))), int(np.argmin(abs(tau - 10)))
        x2, x10 = 1 - C[:, i2] / C[:, 0], 1 - C[:, i10] / C[:, 0]
        cyc = [plateau(os.path.join(GPU, f"prod_cooling_L17_Omega2.828_W{W}", f"r{s}.h5")) for s in SEEDS_S2]
        prb = []
        for s in SEEDS_S2:
            v = [plateau(os.path.join(GPU, f"prod_reset_L17_Omega2.828_W{W}_reset{g}X", f"r{s}.h5")) for g in "pm"]
            prb.append(tuple(np.mean([q[k] for q in v]) for k in (0, 1)) if all(v) else (np.nan, np.nan))
        cp = np.array([pred[s] for s in SEEDS_S2])
        norm = cp * (1 - cp)
        ct2 = np.array([pred_t[s][0] for s in SEEDS_S2])
        ct10 = np.array([pred_t[s][1] for s in SEEDS_S2])
        y = {"cycle1_ct": (-(np.array([c[0] for c in cyc]) - ct2) / norm, -(np.array([c[1] for c in cyc]) - ct10) / norm),
             "cycle1": (-(np.array([c[0] for c in cyc]) - cp) / norm, -(np.array([c[1] for c in cyc]) - cp) / norm),
             "probe": (-(np.array([c[0] for c in prb]) - cp) / norm, -(np.array([c[1] for c in prb]) - cp) / norm)}
        pts[W] = {"x2": x2, "x10": x10, "y": y, "C00": C[:, 0]}
        print(f"S2 W={W}: C0(0) vs sum J^2/16 max rel diff {np.max(abs(C[:, 0] / np.array(checks) - 1)):.2e}")
        print("   x(2)  " + " ".join(f"{v:.3f}" for v in x2))
        print("   x(10) " + " ".join(f"{v:.3f}" for v in x10))
        print("   y2 c1 " + " ".join(f"{v:+.3f}" for v in y["cycle1"][0]))
        print("   y10c1 " + " ".join(f"{v:+.3f}" for v in y["cycle1"][1]))
    for src in ("cycle1", "probe", "cycle1_ct"):
        for k, (xk, iy) in {"tau2": ("x2", 0), "tau10": ("x10", 1)}.items():
            X = np.concatenate([pts[W][xk] for W in (5, 10)])
            Y = np.concatenate([pts[W]["y"][src][iy] for W in (5, 10)])
            ok = np.isfinite(X) & np.isfinite(Y)
            r = rho_boot(X[ok], Y[ok])
            n_above = int(np.sum(pts[5]["y"][src][iy] > pts[10]["y"][src][iy]))
            n_x_above = int(np.sum(pts[5][xk] > pts[10][xk]))
            r_w = {W: float(spearmanr(pts[W][xk], pts[W]["y"][src][iy]).statistic) for W in (5, 10)}
            out[f"{src}_{k}"] = {"rho": r, "n": int(ok.sum()), "n_W5_above_W10_y": n_above,
                                 "n_W5_above_W10_x": n_x_above, "rho_within_W": r_w}
            print(f"S2 {src} {k}: rho {r[0]:+.2f} [{r[1]:+.2f}, {r[2]:+.2f}] n {ok.sum()}; y W5>W10 in {n_above}/10;"
                  f" x W5>W10 in {n_x_above}/10; within-W rho {r_w[5]:+.2f} / {r_w[10]:+.2f}")
    out["points"] = {str(W): {"x2": pts[W]["x2"].tolist(), "x10": pts[W]["x10"].tolist(),
                              **{f"y_{s}_{t}": pts[W]["y"][s][i].tolist() for s in ("cycle1", "probe", "cycle1_ct")
                                 for i, t in ((0, "2"), (1, "10"))}} for W in (5, 10)}
    out["c_pred_t"] = pred_t
    out["_pts"] = pts
    return out


def main() -> None:
    r3 = s3()
    r2 = s2()
    pts = r2.pop("_pts")
    json.dump({"S3": r3, "S2": r2}, open(os.path.join(REP, "E047_numbers.json"), "w"), indent=1)

    use_style()
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), squeeze=False)
    ax = axes[0, 0]
    ax.axhline(0, **GUIDE)
    for k, W in enumerate((0, 5, 10)):
        r = r3[str(W)]
        for j, (key, mk, lab) in enumerate((("d_peak", "o", "4.0 − mean(3.5, 4.5)"), ("d_wing", "s", "3.5 − 4.5"))):
            xs = k + (j - 0.5) * 0.36
            v = np.array([q for q in r[f"{key}_values"] if q is not None])
            ax.plot(xs + rng.uniform(-0.08, 0.08, len(v)), v, mk, ms=2.2, color=COL[W], alpha=0.3, mew=0, zorder=1)
            md, lo, hi, _ = r[f"{key}_median"]
            ax.errorbar(xs, md, yerr=[[md - lo], [hi - md]], fmt=mk, ms=6, color=COL[W], mec=edge(COL[W]), mew=0.6,
                        elinewidth=0.8, zorder=3, label=lab if W == 0 else None)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels([r"$W$ = 0", r"$W$ = 5", r"$W$ = 10"])
    ax.set_yscale("symlog", linthresh=1e-3, linscale=0.6)
    ax.set_ylim(-0.3, 0.3)
    ax.set_yticks([-0.1, -0.01, -0.001, 0, 0.001, 0.01, 0.1])
    ax.set_yticklabels(["−0.1", "−0.01", "−0.001", "0", "0.001", "0.01", "0.1"])
    ax.set_ylabel(r"paired $\Delta(c_-/c_+)$")
    ax.set_title("S3: median, 95 % interval")
    leg = ax.legend(loc="upper left", fontsize=7)
    for h in leg.legend_handles:
        h.set_color("0.35")
    ax = axes[0, 1]
    for W in (5, 10):
        p = pts[W]
        ax.plot(p["x2"], p["y"]["cycle1"][0], "o", ms=6, color=COL[W], mec=edge(COL[W]), mew=0.6,
                label=rf"$W$ = {W}, $\tau$ = 2 μs", zorder=3)
        ax.plot(p["x10"], p["y"]["cycle1"][1], "D", ms=5, color=COL[W], mfc="white", mec=COL[W], mew=1.0,
                label=rf"$W$ = {W}, $\tau$ = 10 μs", zorder=3)
    ax.axhline(0, **GUIDE)
    ax.set_xlabel(r"$1 - C_0(\tau)/C_0(0)$")
    ax.set_ylabel(r"$-\Delta c\,/\,[c(1-c)]$")
    ax.set_title("S2: r309–318, first cycle")
    ax.legend(loc="best", fontsize=6.5)
    fig.suptitle(r"$\sqrt{2}\Omega$ = 4.0 MHz; S3 over r309–458")
    fig.tight_layout(h_pad=0.6, w_pad=0.6)
    fig.savefig(os.path.join(FIG, "K2_S2_S3_checks.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
