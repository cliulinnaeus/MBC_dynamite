#!/usr/bin/env python3
"""Autoresearch E012: does the plateau of the FIRST cooling cycle (uniform P1 z-weights, Haar start) show the same
deficit against the static-field value as the probe cycles of E007?

Data (read only), NV energy averaged over initial states per realization, dt = 2 us, omega = 4.0 MHz:
  cycle 1  ../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W5,_W10}/r{309..458}.h5   (July; |-X> x Haar;
           W = 0 has 150 inits, W = 5, 10 have 50 (i14-63))
  probes   ../MBC_dynamite_gpu/results/prod_reset_L17_Omega2.828_W{5,10}_reset{p,m}X/r*.h5  (E007; same seeds)
Static field: c_pred = < h_x^2 / (h_x^2 + b^2) > over all 2^16 z-configurations, h_x = Omega/sqrt2, b = sum J_0i/4 s_i.
Time-resolved (Theorist): c_pred(t) = < cos^2 th + sin^2 th cos(2 |h| t) >, cos^2 th = h_x^2/|h|^2, evaluated at the
same sample times as the data (H = h . sigma, so the NV precesses at 2|h| rad/us).
Measured: E(2 us)/E(0) and the mean over 2-10 us. Deficit = measured - prediction.
Outputs: autoresearch/figures/E012_plateau_first_cycle.png, autoresearch/reports/E012_numbers.json.
Run: ~/anaconda3/envs/py312/bin/python scripts/ar_E012_plateau_first_cycle.py
"""

import json
import os
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

GPU = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
FIG = os.path.join(REPO, "autoresearch", "figures")
REP = os.path.join(REPO, "autoresearch", "reports")
SEEDS = list(range(309, 459))
HX = 4.0 / 2.0                                            # Omega/sqrt2 with sqrt2*Omega = 4.0 MHz
S_ALL = 1 - 2 * ((np.arange(2 ** 16)[:, None] >> np.arange(16)) & 1)          # (65536, 16)
N_BOOT = 2000
rng = np.random.default_rng(0)


def j0(seed: int) -> np.ndarray:
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    _, Jzz = MakeInteractionMatrices(pts, box)
    return Jzz[0, 1:] * 1e-6                                                      # (16,) MHz


def c_pred_t(J0: np.ndarray, t: np.ndarray) -> np.ndarray:
    """Static-field <sigma_x(t)>/<sigma_x(0)> averaged over z-configurations, shape (len(t),); t -> inf mean is c_pred."""
    b = S_ALL @ (J0 / 4.0)                                                        # (65536,)
    h2 = HX ** 2 + b ** 2
    c2 = HX ** 2 / h2
    return np.array([np.mean(c2 + (1 - c2) * np.cos(2 * np.sqrt(h2) * tt)) for tt in t])


def plateau(path: str) -> tuple[float, float] | None:
    if not os.path.exists(path):
        return None
    with h5py.File(path, "r") as h:
        e, t = h["NV energy"][()], h["times"][()]
    y = e / e[0]
    return float(y[1]), float(y[(t >= 2) & (t <= 10)].mean())


def med_err(x: np.ndarray) -> tuple[float, float]:
    x = x[np.isfinite(x)]
    return float(np.median(x)), float(np.std([np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(N_BOOT)]))


def main() -> None:
    t_pl = np.arange(2.0, 10.01, 2.0)
    pred = {}
    for s in SEEDS:
        J = j0(s)
        ct = c_pred_t(J, np.concatenate([[1e4], t_pl]))                           # first entry ~ plateau value
        b = S_ALL @ (J / 4.0)
        pred[s] = {"c": float(np.mean(HX ** 2 / (HX ** 2 + b ** 2))), "c_t2": float(ct[1]),
                   "c_t_mean": float(ct[1:].mean())}
    dirs = {0: "prod_cooling_L17_Omega2.828", 5: "prod_cooling_L17_Omega2.828_W5", 10: "prod_cooling_L17_Omega2.828_W10"}
    res, pts = {}, {}
    for W, d in dirs.items():
        cyc = {s: plateau(os.path.join(GPU, d, f"r{s}.h5")) for s in SEEDS}
        pr = {}
        if W:
            for s in SEEDS:
                v = [plateau(os.path.join(GPU, f"prod_reset_L17_Omega2.828_W{W}_reset{g}X", f"r{s}.h5")) for g in "pm"]
                pr[s] = tuple(np.mean([x[k] for x in v]) for k in (0, 1)) if all(v) else None
        ss = [s for s in SEEDS if cyc[s]]
        row = {"n": len(ss)}
        for k, (iy, cname) in {"t2_vs_c": (0, "c"), "mean_vs_c": (1, "c"), "t2_vs_ct": (0, "c_t2"),
                               "mean_vs_ct": (1, "c_t_mean")}.items():
            dc = np.array([cyc[s][iy] - pred[s][cname] for s in ss])
            row[k] = med_err(dc)
            if W:
                sp = [s for s in ss if pr[s]]
                dp = np.array([pr[s][iy] - pred[s][cname] for s in sp])
                row[k + "_probe"] = med_err(dp)
                row[k + "_paired"] = med_err(np.array([cyc[s][iy] - pr[s][iy] for s in sp]))
                row["n_paired"] = len(sp)
        res[f"W{W}"] = row
        pts[W] = (ss, cyc, pr)
        print(f"W = {W:2d} n = {row['n']}: " + "  ".join(
            f"{k} {row[k][0]:+.3f}+/-{row[k][1]:.3f}" + (f" (probe {row[k + '_probe'][0]:+.3f}, paired cyc-probe "
                                                         f"{row[k + '_paired'][0]:+.3f}+/-{row[k + '_paired'][1]:.3f})" if W else "")
            for k in ("t2_vs_c", "mean_vs_c", "t2_vs_ct", "mean_vs_ct")))
    with open(os.path.join(REP, "E012_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    use_style()
    fig, axes = plt.subplots(1, 3, figsize=(9, 3.4), sharex=True, sharey=True, squeeze=False)
    for c_, W in enumerate((0, 5, 10)):
        ax = axes[0, c_]
        ax.plot([0, 1], [0, 1], **GUIDE)
        ss, cyc, pr = pts[W]
        if W:
            sp = [s for s in ss if pr[s]]
            ax.plot([pred[s]["c"] for s in sp], [pr[s][1] for s in sp], "o", ms=3, color=SKY, alpha=0.45,
                    mec=edge(SKY), mew=0.3, label="probe cycle (±X mean)", zorder=2)
        ax.plot([pred[s]["c"] for s in ss], [cyc[s][1] for s in ss], "o", ms=3.5, color=CRIMSON, alpha=0.75,
                mec=edge(CRIMSON), mew=0.3, label="first cooling cycle", zorder=3)
        r = res[f"W{W}"]["mean_vs_c"]
        txt = rf"cycle 1: median $\Delta$ = {r[0]:+.3f} ± {r[1]:.3f}"
        if W:
            q = res[f"W{W}"]["mean_vs_c_probe"]
            txt += "\n" + rf"probe: median $\Delta$ = {q[0]:+.3f} ± {q[1]:.3f}"
        ax.text(0.04, 0.96, txt, transform=ax.transAxes, va="top", fontsize=6.5)
        ax.set_title(rf"$W$ = {W}")
        ax.set_xlabel(r"$c_\mathrm{pred}$ (static field)")
    axes[0, 0].set_ylabel(r"mean $E_\mathrm{NV}/E_\mathrm{NV}(0)$, 2–10 μs")
    axes[0, 2].legend(loc="lower right", fontsize=6.5)
    fig.suptitle(r"Plateau vs static-field prediction, $\sqrt{2}\Omega$ = 4.0 MHz, r309–458")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    p = os.path.join(FIG, "E012_plateau_first_cycle.png")
    fig.savefig(p)
    plt.close(fig)
    print("wrote", p)


if __name__ == "__main__":
    main()
