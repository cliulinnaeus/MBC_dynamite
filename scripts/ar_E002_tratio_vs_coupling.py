#!/usr/bin/env python3
"""Autoresearch E002: does the +/-X probe ratio T-/T+ rank with the nearest NV-P1 coupling or with isolation eta?

Data (read only): July coarse +/-X probes, cooled one cycle at omega_c = 4.0 MHz, W = 5 and 10,
r309-458 x 50 Haar inits (batched, init-averaged NV energy per realization):
    ../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{m,p}X/r{seed}.h5
    (omega_d = sqrt2 * Omega_d = 3.5, 4.0, 4.5 MHz).
T+/- from a stretched-exponential fit of E_NV(t)/E_NV(0) = exp(-(t/T)^n), exactly as in
notebooks/analysis/autocorr/nv_field_autocorr_L17_W0_W5_W10.ipynb (cells 20, 24); a fit with sigma_T > T/2 is
dropped, as there.

Predictors, recomputed from the seeds with place_points_M_samples + MakeInteractionMatrices (spin 0 = NV):
    |J_0i|max  largest NV-P1 Ising coupling |Jzz[0, i]| (MHz)
    eta_max    max over all bonds (i, j), NV bonds included, of
               eta_ij = |Jzz_ij| / sqrt(sum_{k != i, j} (Jzz_ik^2 + Jzz_jk^2))       (2026-11-04 definition)
Statistics over realizations: Spearman rho, 2000 bootstrap resamples of realizations (error = std), and the
partial Spearman correlation of each predictor controlling for the other (Pearson partial correlation of ranks).

Outputs: autoresearch/figures/E002_Tratio_vs_coupling_eta.png (scatter, all realizations, both W),
         autoresearch/figures/E002_raw_decays_W10.png (raw E_NV(t) the ratios are read from),
         autoresearch/reports/E002_numbers.json.
Run: ~/anaconda3/envs/py312/bin/python scripts/ar_E002_tratio_vs_coupling.py
"""

import json
import os
import re
import sys
import warnings

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.optimize import curve_fit  # noqa: E402
from scipy.stats import rankdata, spearmanr  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, edge, use_style  # noqa: E402

DATA = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
FIG = os.path.join(REPO, "autoresearch", "figures")
REP = os.path.join(REPO, "autoresearch", "reports")
WS = [5, 10]
FREQS = {3.5: "2.475", 4.0: "2.828", 4.5: "3.182"}        # sqrt2*Omega_d (MHz) -> dir tag
N_BOOT = 2000
rng = np.random.default_rng(0)


def fit_T(t: np.ndarray, y: np.ndarray) -> tuple[float, float, float] | None:
    """Fit y/y[0] = exp(-(t/T)^n). Returns (T, sigma_T, n), or None if it fails or sigma_T > T/2."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p, c = curve_fit(lambda t, T, n: np.exp(-(t / T) ** n), t - t[0], y / y[0], p0=[50.0, 0.5],
                             bounds=([1e-3, 0.05], [1e6, 10.0]), maxfev=20000)
    except Exception:
        return None
    s = float(np.sqrt(c[0, 0]))
    return (float(p[0]), s, float(p[1])) if s < 0.5 * p[0] else None


def load_nv(d: str) -> tuple[dict[int, np.ndarray], np.ndarray]:
    """Init-averaged NV energy per realization: {seed: (101,)}, and the time axis (101,)."""
    out, t = {}, None
    for fn in os.listdir(os.path.join(DATA, d)):
        m = re.match(r"^r(\d+)\.h5$", fn)
        if m:
            with h5py.File(os.path.join(DATA, d, fn), "r") as h:
                out[int(m.group(1))] = h["NV energy"][()]
                t = h["times"][()]
    return out, t


def predictors(seed: int) -> tuple[float, float]:
    """(|J_0i|max in MHz, eta_max) of one realization."""
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]       # (17, 3)
    _, Jzz = MakeInteractionMatrices(pts, box)                                         # (17, 17), Hz
    J = np.abs(Jzz) * 1e-6
    np.fill_diagonal(J, 0.0)
    rowsq = (J ** 2).sum(1)                                                            # (17,)
    i, j = np.triu_indices(17, 1)
    env = rowsq[i] + rowsq[j] - 2 * J[i, j] ** 2                                       # sum over k != i, j
    eta = J[i, j] / np.sqrt(env)
    return float(J[0, 1:].max()), float(eta.max())


def partial_rank(y: np.ndarray, x: np.ndarray, z: np.ndarray) -> float:
    """Partial Spearman correlation of y and x controlling for z (Pearson partial correlation of ranks)."""
    ry, rx, rz = rankdata(y), rankdata(x), rankdata(z)
    c = np.corrcoef([ry, rx, rz])
    return float((c[0, 1] - c[0, 2] * c[1, 2]) / np.sqrt((1 - c[0, 2] ** 2) * (1 - c[1, 2] ** 2)))


def boot(fn, *arrs: np.ndarray) -> tuple[float, float]:
    """Statistic on the full sample and its bootstrap std over resampled realizations."""
    n = len(arrs[0])
    vals = [fn(*(a[idx] for a in arrs)) for idx in (rng.integers(0, n, n) for _ in range(N_BOOT))]
    return float(fn(*arrs)), float(np.nanstd(vals))


def main() -> None:
    os.makedirs(FIG, exist_ok=True)
    os.makedirs(REP, exist_ok=True)
    seeds = list(range(309, 459))
    P = np.array([predictors(s) for s in seeds])                     # (150, 2)
    pred = {"|J_0i|max": P[:, 0], "eta_max": P[:, 1]}
    print(f"predictors: Spearman(|J0|max, eta_max) over 150 seeds = {spearmanr(P[:, 0], P[:, 1])[0]:+.2f}")

    ratio = {}                                                        # (W, f) -> (150,) with NaN
    raw = {}
    n_drop = {}
    area = {}                                                          # (W, f) -> (150,) fit-free A-/A+
    for W in WS:
        for f, tag in FREQS.items():
            (Em, t), (Ep, _) = (load_nv(f"prod_reset_L17_Omega{tag}_W{W}_reset{s}X") for s in ("m", "p"))
            r = np.full(len(seeds), np.nan)
            area[W, f] = np.full(len(seeds), np.nan)
            miss = fail = 0
            for k, s in enumerate(seeds):
                if s not in Em or s not in Ep:
                    miss += 1
                    continue
                fm, fp = fit_T(t, Em[s]), fit_T(t, Ep[s])
                if fm is None or fp is None:
                    fail += 1
                    continue
                r[k] = fm[0] / fp[0]
            for k, s in enumerate(seeds):
                if s in Em and s in Ep:
                    area[W, f][k] = np.mean(Em[s] / Em[s][0]) / np.mean(Ep[s] / Ep[s][0])
            ratio[W, f] = r
            raw[W, f] = (t, Em, Ep)
            n_drop[W, f] = (miss, fail)

    res = {}
    print(f"\n{'W':>3} {'MHz':>4} {'n':>4}  " + "  ".join(f"{'rho ' + p:>22} {'partial':>16}" for p in pred))
    for W in WS:
        for f in FREQS:
            y = ratio[W, f]
            ok = np.isfinite(y)
            row = {"n": int(ok.sum()), "missing": n_drop[W, f][0], "fit_fail": n_drop[W, f][1],
                   "median": float(np.median(y[ok]))}
            names = list(pred)
            for a, b in ((0, 1), (1, 0)):
                x, z = pred[names[a]][ok], pred[names[b]][ok]
                row[names[a]] = {"rho": boot(lambda y_, x_: spearmanr(y_, x_)[0], y[ok], x),
                                 "partial": boot(partial_rank, y[ok], x, z)}
            a = area[W, f]
            oka = np.isfinite(a)
            row["fit_free"] = {p: {"rho": boot(lambda y_, x_: spearmanr(y_, x_)[0], a[oka], pred[p][oka]),
                                   "partial": boot(partial_rank, a[oka], pred[p][oka],
                                                   pred[[q for q in pred if q != p][0]][oka])} for p in pred}
            row["fit_free"]["n"] = int(oka.sum())
            row["fit_free"]["rho_vs_fit_ratio"] = float(spearmanr(a[ok], y[ok])[0])
            failed = oka & ~ok
            row["median_J0_fit_failed"] = float(np.median(pred["|J_0i|max"][failed])) if failed.any() else None
            row["median_J0_fit_ok"] = float(np.median(pred["|J_0i|max"][ok]))
            res[f"W{W}_{f}"] = row
            print(f"{W:>3} {f:>4} {row['n']:>4}  " + "  ".join(
                f"{row[p]['rho'][0]:+.2f} +/- {row[p]['rho'][1]:.2f}{'':>9} {row[p]['partial'][0]:+.2f} +/- {row[p]['partial'][1]:.2f}"
                for p in names) + f"   (missing {row['missing']}, fit fails {row['fit_fail']})")
    print("\nfit-free A-/A+ (time-averaged E/E0, no decay model):")
    for W in WS:
        for f in FREQS:
            ff = res[f"W{W}_{f}"]["fit_free"]
            print(f"{W:>3} {f:>4} {ff['n']:>4}  " + "  ".join(
                f"{p}: rho {ff[p]['rho'][0]:+.2f} +/- {ff[p]['rho'][1]:.2f}, partial {ff[p]['partial'][0]:+.2f} +/- {ff[p]['partial'][1]:.2f}"
                for p in pred) + f"   | rank corr with T-/T+ {ff['rho_vs_fit_ratio']:+.2f}"
                f" | median |J0|max: fit fails {res[f'W{W}_{f}']['median_J0_fit_failed']}, ok {res[f'W{W}_{f}']['median_J0_fit_ok']:.2f}")
    with open(os.path.join(REP, "E002_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    # ---- figure 1: scatter, rows = omega_d, columns = predictor, both W
    use_style()
    col = {5: NAVY, 10: CRIMSON}
    fig, axes = plt.subplots(3, 2, figsize=(6.4, 7.2), sharex="col", sharey="row", squeeze=False)
    for r_, f in enumerate([3.5, 4.0, 4.5]):
        for c_, p in enumerate(pred):
            ax = axes[r_, c_]
            ax.axhline(1.0, **GUIDE)
            for W in WS:
                y = ratio[W, f]
                ok = np.isfinite(y)
                ax.plot(pred[p][ok], y[ok], "o", ms=3.5, color=col[W], alpha=0.6, mec=edge(col[W]), mew=0.4,
                        label=f"$W$ = {W}", zorder=3 if W == 10 else 2)
                rho, e = res[f"W{W}_{f}"][p]["rho"]
                pr, pe = res[f"W{W}_{f}"][p]["partial"]
                ax.text(0.03, 0.97 - 0.11 * (W == 10), rf"$\rho$ = {rho:+.2f} ± {e:.2f}  (partial {pr:+.2f} ± {pe:.2f})",
                        transform=ax.transAxes, va="top", ha="left", fontsize=6.5, color=col[W])
            ax.set_xscale("log")
            ax.set_yscale("log")
            if r_ == 2:
                ax.set_xlabel(r"$|J_{0i}|_\mathrm{max}$ (MHz)" if c_ == 0 else r"$\eta_\mathrm{max}$")
            if c_ == 0:
                ax.set_ylabel(r"$T_-/T_+$")
            if c_ == 1:
                ax.text(1.06, 0.5, rf"$\sqrt{{2}}\Omega_d$ = {f} MHz", transform=ax.transAxes, rotation=270,
                        va="center", ha="left")
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 0.955))
    fig.suptitle(r"$\pm X$ probe after one cycle at 4.0 MHz, 150 realizations")
    fig.tight_layout(h_pad=0.6, w_pad=0.4, rect=(0, 0, 1, 0.95))
    p1 = os.path.join(FIG, "E002_Tratio_vs_coupling_eta.png")
    fig.savefig(p1)
    plt.close(fig)

    # ---- figure 2: the raw decays the ratios are read from, W = 10, all three omega_d, coloured by |J0|max
    fig, axes = plt.subplots(2, 3, figsize=(9, 5), sharex=True, sharey=True, squeeze=False)
    cmap = plt.get_cmap("viridis")
    lj = np.log10(pred["|J_0i|max"])
    norm = plt.Normalize(lj.min(), lj.max())
    for c_, f in enumerate([3.5, 4.0, 4.5]):
        t, Em, Ep = raw[10, f]
        for r_, (E, lab) in enumerate(((Em, r"$-X$"), (Ep, r"$+X$"))):
            ax = axes[r_, c_]
            for k, s in enumerate(seeds):
                if s in E:
                    ax.plot(t, E[s] / E[s][0], lw=0.5, alpha=0.5, color=cmap(norm(lj[k])))
            ax.axhline(0, **GUIDE)
            if r_ == 0:
                ax.set_title(rf"$\sqrt{{2}}\Omega_d$ = {f} MHz")
            if r_ == 1:
                ax.set_xlabel(r"$t$ (μs)")
            if c_ == 0:
                ax.set_ylabel(r"$E_\mathrm{NV}(t)/E_\mathrm{NV}(0)$")
            if c_ == 2:
                ax.text(1.06, 0.5, f"reset to {lab}", transform=ax.transAxes, rotation=270, va="center", ha="left")
    sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
    fig.suptitle(r"$W$ = 10, 150 realizations, init-averaged")
    fig.tight_layout(h_pad=0.6, w_pad=0.4, rect=(0, 0, 0.9, 1))
    cb = fig.colorbar(sm, ax=axes, fraction=0.025, pad=0.06)
    cb.set_label(r"$\log_{10}|J_{0i}|_\mathrm{max}$ (MHz)")
    p2 = os.path.join(FIG, "E002_raw_decays_W10.png")
    fig.savefig(p2)
    plt.close(fig)
    print("\nwrote", p1, p2)


if __name__ == "__main__":
    main()
