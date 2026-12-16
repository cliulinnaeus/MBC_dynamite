#!/usr/bin/env python3
"""Autoresearch E007: separate the fast plateau of E_NV(t) from its slow tail; test the plateau against the
static-field prediction with no free parameter.

Data (read only): the July coarse +/-X probes, as in E002 (scripts/ar_E002_tratio_vs_coupling.py):
    ../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{m,p}X/r{seed}.h5
    r309-458, NV energy averaged over 50 Haar initial states; dt = 2 us, t <= 200 us.

Static-field prediction. H = (Omega/sqrt2) sigma_x^0 + sum_i (J_0i/4) sigma_z^0 sigma_z^i + H_P1 (MHz,
dynamite_simulation.py L162-163). With the P1 z-configuration s frozen, the NV sees the field
(Omega/sqrt2, 0, b(s)), b = sum_i (J_0i/4) s_i, and the time average of <sigma_x>/<sigma_x>(0) for an NV
starting along +/-x is h_x^2/|h|^2. Averaged over all 2^16 configurations with equal weight:
    c_pred(r, Omega_d) = mean_s (Omega_d^2/2) / (Omega_d^2/2 + b(s)^2)          (same for +X and -X)

Measured plateau, three ways:
    c_P     dispatcher's model over all t:  E/E0 = c + (1 - c) exp(-(t/T)^n)      (c = long-time asymptote)
    A_S     two-stage model, t >= 4 us:     E/E0 = A exp(-(t/T)^n)               (A = level after the fast
            dephasing, T = slow-tail time; the fast drop happens in < 2 us, i.e. within the first sample)
    c_early fit-free: mean of E/E0 over 2 <= t <= 10 us
Fits are rejected when sigma_T > T/2 or the fit raises, as in E002.

Outputs: autoresearch/figures/E007_plateau_vs_static_field.png, E007_raw_decays_with_fit.png,
         autoresearch/reports/E007_numbers.json.
Run: ~/anaconda3/envs/py312/bin/python scripts/ar_E007_plateau_vs_static_field.py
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
from plot_style import CRIMSON, GUIDE, NAVY, edge, sequential, use_style  # noqa: E402

DATA = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
FIG = os.path.join(REPO, "autoresearch", "figures")
REP = os.path.join(REPO, "autoresearch", "reports")
WS = [5, 10]
FREQS = {3.5: "2.475", 4.0: "2.828", 4.5: "3.182"}       # sqrt2*Omega_d (MHz) -> dir tag
SEEDS = list(range(309, 459))
T_SKIP = 4.0                                              # us: start of the two-stage tail fit
N_BOOT = 2000
rng = np.random.default_rng(0)


def couplings(seed: int) -> tuple[np.ndarray, float]:
    """(J_0i for i = 1..16 in MHz, eta_max) of one realization. J0 shape (16,)."""
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]       # (17, 3)
    _, Jzz = MakeInteractionMatrices(pts, box)
    J = np.abs(Jzz) * 1e-6
    np.fill_diagonal(J, 0.0)
    rowsq = (J ** 2).sum(1)
    i, j = np.triu_indices(17, 1)
    eta = J[i, j] / np.sqrt(rowsq[i] + rowsq[j] - 2 * J[i, j] ** 2)
    return Jzz[0, 1:] * 1e-6, float(eta.max())


S_ALL = 1 - 2 * ((np.arange(2 ** 16)[:, None] >> np.arange(16)) & 1)                 # (65536, 16) of +/-1


def c_pred(J0: np.ndarray, mhz: float) -> float:
    """Static-field time-averaged E_NV/E_NV(0), averaged over all 2^16 P1 z-configurations."""
    hx2 = (mhz / np.sqrt(2) / np.sqrt(2)) ** 2           # (Omega_d/sqrt2)^2, Omega_d = mhz/sqrt2
    b = S_ALL @ (J0 / 4.0)                                # (65536,)
    return float(np.mean(hx2 / (hx2 + b ** 2)))


def _fit(f, t, y, p0, lo, hi):
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p, c = curve_fit(f, t, y, p0=p0, bounds=(lo, hi), maxfev=40000)
        return p, np.sqrt(np.diag(c))
    except Exception:
        return None


def fit_P(t: np.ndarray, y: np.ndarray):
    """E/E0 = c + (1-c) exp(-(t/T)^n) over all t. Returns dict or None."""
    r = _fit(lambda t, c, T, n: c + (1 - c) * np.exp(-(t / T) ** n), t, y, [0.3, 5.0, 0.7],
             [-0.5, 1e-3, 0.05], [1.0, 1e6, 10.0])
    if r is None or not np.isfinite(r[1][1]) or r[1][1] > 0.5 * r[0][1]:
        return None
    return {"c": r[0][0], "T": r[0][1], "n": r[0][2]}


def fit_S(t: np.ndarray, y: np.ndarray):
    """E/E0 = A exp(-(t/T)^n) for t >= T_SKIP. Returns dict or None."""
    m = t >= T_SKIP
    r = _fit(lambda t, A, T, n: A * np.exp(-(t / T) ** n), t[m], y[m], [y[m][0], 200.0, 0.7],
             [-0.5, 1e-1, 0.05], [1.5, 1e7, 10.0])
    if r is None or not np.isfinite(r[1][1]) or r[1][1] > 0.5 * r[0][1]:
        return None
    return {"A": r[0][0], "T": r[0][1], "n": r[0][2]}


def load_nv(d: str) -> tuple[dict[int, np.ndarray], np.ndarray]:
    out, t = {}, None
    for fn in os.listdir(os.path.join(DATA, d)):
        mm = re.match(r"^r(\d+)\.h5$", fn)
        if mm:
            with h5py.File(os.path.join(DATA, d, fn), "r") as h:
                out[int(mm.group(1))] = h["NV energy"][()]
                t = h["times"][()]
    return out, t


def partial_rank(y, x, z) -> float:
    ry, rx, rz = rankdata(y), rankdata(x), rankdata(z)
    c = np.corrcoef([ry, rx, rz])
    return float((c[0, 1] - c[0, 2] * c[1, 2]) / np.sqrt((1 - c[0, 2] ** 2) * (1 - c[1, 2] ** 2)))


def boot(fn, *arrs) -> tuple[float, float]:
    n = len(arrs[0])
    vals = [fn(*(a[idx] for a in arrs)) for idx in (rng.integers(0, n, n) for _ in range(N_BOOT))]
    return float(fn(*arrs)), float(np.nanstd(vals))


def rank_stats(y: np.ndarray, pred: dict[str, np.ndarray]) -> dict:
    ok = np.isfinite(y)
    names = list(pred)
    out = {"n": int(ok.sum())}
    for a, b in ((0, 1), (1, 0)):
        x, z = pred[names[a]][ok], pred[names[b]][ok]
        out[names[a]] = {"rho": boot(lambda y_, x_: spearmanr(y_, x_)[0], y[ok], x),
                         "partial": boot(partial_rank, y[ok], x, z)}
    return out


def main() -> None:
    os.makedirs(FIG, exist_ok=True)
    os.makedirs(REP, exist_ok=True)
    CJ = [couplings(s) for s in SEEDS]
    J0 = np.array([c[0] for c in CJ])                                       # (150, 16)
    pred = {"|J_0i|max": np.abs(J0).max(1), "eta_max": np.array([c[1] for c in CJ])}
    CP = {f: np.array([c_pred(J0[k], f) for k in range(len(SEEDS))]) for f in FREQS}   # (150,) each

    M = {}                       # (W, f, sign) -> dict of (150,) arrays
    raw = {}
    for W in WS:
        for f, tag in FREQS.items():
            for sg in ("m", "p"):
                E, t = load_nv(f"prod_reset_L17_Omega{tag}_W{W}_reset{sg}X")
                raw[W, f, sg] = (t, E)
                a = {k: np.full(len(SEEDS), np.nan) for k in ("cP", "TP", "AS", "TS", "nS", "early", "t2", "kap", "have")}
                for k, s in enumerate(SEEDS):
                    if s not in E:
                        continue
                    y = E[s] / E[s][0]
                    a["have"][k] = 1
                    a["early"][k] = y[(t >= 2) & (t <= 10)].mean()
                    a["t2"][k] = y[np.argmin(np.abs(t - 2.0))]          # first sample after t = 0
                    y4, yend = y[np.argmin(np.abs(t - T_SKIP))], y[-1]
                    if y4 > 0 and yend > 0:
                        a["kap"][k] = -np.log(yend / y4) / (t[-1] - T_SKIP)     # fit-free tail decay rate (1/us)
                    p = fit_P(t, y)
                    if p:
                        a["cP"][k], a["TP"][k] = p["c"], p["T"]
                    q = fit_S(t, y)
                    if q:
                        a["AS"][k], a["TS"][k], a["nS"][k] = q["A"], q["T"], q["n"]
                M[W, f, sg] = a

    res = {}
    print(f"{'W':>3} {'MHz':>4} {'sg':>2} {'n':>4} | {'rho(A_S,cp)':>11} {'med|A_S-cp|':>11} | {'rho(cP,cp)':>10} "
          f"{'med|cP-cp|':>10} | {'rho(early,cp)':>13} {'med|early-cp|':>13} | fails P/S (median |J0|max of fails)")
    for W in WS:
        for f in FREQS:
            for sg in ("m", "p"):
                a, cp = M[W, f, sg], CP[f]
                have = np.isfinite(a["have"])
                row = {}
                for key in ("AS", "cP", "early", "t2"):
                    ok = np.isfinite(a[key])
                    row[key] = {"n": int(ok.sum()), "rho": float(spearmanr(a[key][ok], cp[ok])[0]),
                                "median_abs_diff": float(np.median(np.abs(a[key][ok] - cp[ok]))),
                                "median_diff": float(np.median(a[key][ok] - cp[ok]))}
                fP, fS = have & ~np.isfinite(a["cP"]), have & ~np.isfinite(a["AS"])
                row["fail_P"] = [int(fP.sum()), float(np.median(pred["|J_0i|max"][fP])) if fP.any() else None]
                row["fail_S"] = [int(fS.sum()), float(np.median(pred["|J_0i|max"][fS])) if fS.any() else None]
                res[f"W{W}_{f}_{sg}X"] = row
                print(f"{W:>3} {f:>4} {sg:>2} {int(have.sum()):>4} | {row['AS']['rho']:>11.3f} {row['AS']['median_abs_diff']:>11.3f} | "
                      f"{row['cP']['rho']:>10.3f} {row['cP']['median_abs_diff']:>10.3f} | {row['early']['rho']:>13.3f} "
                      f"{row['early']['median_abs_diff']:>13.3f} | {row['fail_P']} {row['fail_S']} | t2: rho {row['t2']['rho']:.3f}"
                      f" med|d| {row['t2']['median_abs_diff']:.3f} med d {row['t2']['median_diff']:+.3f}; early med d {row['early']['median_diff']:+.3f}")

    print("\nratios (- over +), Spearman vs predictors with bootstrap std:")
    for W in WS:
        for f in FREQS:
            m, p = M[W, f, "m"], M[W, f, "p"]
            ratios = {"A_-/A_+ (S plateau)": m["AS"] / p["AS"], "early_-/early_+": m["early"] / p["early"], "E(2)_-/E(2)_+": m["t2"] / p["t2"],
                      "T_-/T_+ (S tail)": m["TS"] / p["TS"], "kap_+/kap_- (fit-free tail)": p["kap"] / m["kap"], "c_-/c_+ (P asymptote)": m["cP"] / p["cP"]}
            for name, y in ratios.items():
                ok = np.isfinite(y)
                st = rank_stats(y, pred)
                lr = np.log(y[ok])
                st["median"] = float(np.median(y[ok]))
                st["median_log_sem"] = float(1.2533 * lr.std(ddof=1) / np.sqrt(ok.sum()))   # sem of the median of log
                res[f"W{W}_{f}_{name}"] = st
                print(f"{W:>3} {f:>4} {name:<22} n {st['n']:>3} median {st['median']:.3f} (log sem {st['median_log_sem']:.3f}) | "
                      + "  ".join(f"{q}: {st[q]['rho'][0]:+.2f}+/-{st[q]['rho'][1]:.2f} (partial {st[q]['partial'][0]:+.2f})"
                                  for q in pred))
    with open(os.path.join(REP, "E007_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    # ---- figure 1: plateau vs c_pred, rows = measure, columns = omega_d; W = 10 and 5, +X and -X
    use_style()
    col = {("m", 10): CRIMSON, ("p", 10): NAVY}
    fig, axes = plt.subplots(2, 3, figsize=(9, 6), sharex=True, sharey=True, squeeze=False)
    for c_, f in enumerate(FREQS):
        for r_, (key, lab) in enumerate((("t2", r"$E(2\,\mathrm{μs})/E(0)$"), ("early", r"mean $E/E_0$, 2–10 μs"))):
            ax = axes[r_, c_]
            ax.plot([0, 1], [0, 1], **GUIDE)
            for W, mk, alpha in ((5, "s", 0.55), (10, "o", 0.65)):
                for sg in ("p", "m"):
                    y = M[W, f, sg][key]
                    ok = np.isfinite(y)
                    cc = col[sg, 10]
                    ax.plot(CP[f][ok], y[ok], mk, ms=3.2, color=cc, alpha=alpha, mec=edge(cc) if W == 10 else cc,
                            mew=0.3 if W == 10 else 0.6, mfc=cc if W == 10 else "none",
                            label=f"{'−' if sg == 'm' else '+'}$X$, $W$ = {W}")
            rr = res[f"W10_{f}_mX"][key]
            ax.text(0.03, 0.97, rf"$W$ = 10, $-X$: $\rho$ = {rr['rho']:.2f}, med $|\Delta|$ = {rr['median_abs_diff']:.2f}",
                    transform=ax.transAxes, va="top", fontsize=6.5)
            rr = res[f"W10_{f}_pX"][key]
            ax.text(0.03, 0.89, rf"$W$ = 10, $+X$: $\rho$ = {rr['rho']:.2f}, med $|\Delta|$ = {rr['median_abs_diff']:.2f}",
                    transform=ax.transAxes, va="top", fontsize=6.5)
            if r_ == 0:
                ax.set_title(rf"$\sqrt{{2}}\Omega_d$ = {f} MHz")
            if r_ == 1:
                ax.set_xlabel(r"$c_\mathrm{pred}$ (static field)")
            if c_ == 0:
                ax.set_ylabel("measured plateau")
            if c_ == 2:
                ax.text(1.06, 0.5, lab, transform=ax.transAxes, rotation=270, va="center", ha="left", fontsize=7)
    ax = axes[0, 0]
    ax.set_xlim(-0.02, 1.02)
    ax.set_ylim(-0.1, 1.1)
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 0.955))
    fig.suptitle(r"Plateau of $E_\mathrm{NV}(t)/E_\mathrm{NV}(0)$ vs static-field prediction, 150 realizations")
    fig.tight_layout(h_pad=0.6, w_pad=0.4, rect=(0, 0, 1, 0.92))
    p1 = os.path.join(FIG, "E007_plateau_vs_static_field.png")
    fig.savefig(p1)
    plt.close(fig)

    # ---- figure 2: raw decays across the |J0|max range, W = 10, 4.0 MHz, with the fits and c_pred
    order = np.argsort(pred["|J_0i|max"])
    pick = [order[int(q)] for q in np.linspace(5, len(order) - 3, 6)]
    fig, axes = plt.subplots(2, 3, figsize=(9, 5), sharex=True, sharey=True, squeeze=False)
    tt = np.linspace(0, 200, 801)
    for ax, k in zip(axes.ravel(), pick):
        s = SEEDS[k]
        for sg, cc in (("m", CRIMSON), ("p", NAVY)):
            t, E = raw[10, 4.0, sg]
            if s not in E:
                continue
            y = E[s] / E[s][0]
            ax.plot(t, y, "o", ms=2.2, color=cc, mec=edge(cc), mew=0.3, label=f"{'−' if sg == 'm' else '+'}$X$ data")
            i4 = int(np.argmin(np.abs(t - T_SKIP)))
            if y[i4] > 0 and y[-1] > 0:
                kap = -np.log(y[-1] / y[i4]) / (t[-1] - t[i4])
                ts = tt[tt >= t[i4]]
                ax.plot(ts, y[i4] * np.exp(-kap * (ts - t[i4])), "-", lw=0.9, color=cc)
        ax.axhline(CP[4.0][k], color="0.2", lw=0.9, ls="--", label=r"$c_\mathrm{pred}$")
        ax.axhline(0, **GUIDE)
        ax.set_title(rf"r{s}, $|J_{{0i}}|_\mathrm{{max}}$ = {pred['|J_0i|max'][k]:.1f} MHz", fontsize=8)
    for ax in axes[1]:
        ax.set_xlabel(r"$t$ (μs)")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$E_\mathrm{NV}(t)/E_\mathrm{NV}(0)$")
    axes[0, 0].legend(loc="lower left", fontsize=6.5)
    fig.suptitle(r"$W$ = 10, $\sqrt{2}\Omega_d$ = 4.0 MHz; solid: tail rate from $E(4)$ to $E(200)$; dashed: $c_\mathrm{pred}$")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    p2 = os.path.join(FIG, "E007_raw_decays_with_fit.png")
    fig.savefig(p2)
    plt.close(fig)
    print("\nwrote", p1, p2)


if __name__ == "__main__":
    main()
