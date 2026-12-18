#!/usr/bin/env python3
"""Frequency sweep F10 step g (task 2): cool and detect at the same frequency, against cool at 4.0 and detect at omega.

Definitions (E041, unchanged): x(t) = <E_NV(t)> / <E_NV(0)>, init-averaged, per realization and probe (+X / -X);
    tail kappa = -ln[x(200) / x(4)] / 196 us; TR = kappa_+ / kappa_- (NaN unless both kappa > 0);
    plateau c = x(2 us); PR = c_- / c_+;
    A = 1/2 [(1 - x_+(200)) + (1 - x_-(200))], the fraction of the reset NV energy gone after the probe cycle
    (my reading of E011's "energy absorbed in the second cycle"; stated here before the comparison).

Diagonal (cooled at omega_c, probed at omega_c), r309-318 x i14-63:
    1, 2, 3.5, 4.5, 6, 8 MHz: block B results/detect_W{W}_Oc{o}_Od{o}_reset{p,m}X
    3, 5 MHz: block C, delta = 0 (Od = Oc)
    4 MHz: the December/July fine scan at 4.0 (as F10_E049: W = 0, 5 per-init local; W = 10 July init-averaged)
    Errors per seed: bootstrap over the 50 inits (500 resamples); none at 4.0, W = 10.
Off-diagonal (cooled at 4.0, probed at omega), July ../MBC_dynamite_gpu/results, init-averaged files, the E044 sets:
    W = 0: 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz (150 inits); W = 5, 10: 2, 3, 3.5, 3.75, 4.25, 4.5, 5, 6 MHz (50 inits).
    Only r309-318 are used here, so both arms share the realizations (not the initial states).
D/O = diagonal / off-diagonal at the same omega, per seed; seed median, 95 % bootstrap over seeds (2000).
Spectral side: S1(+omega_c)/S1(-omega_c), band sums over omega_c +- 0.10 MHz of the init-averaged Hann spectrum
    (E038's estimator), S1 after one cycle at omega_c (December at 4.0, D1, D2); S0 ratio as the check (must be 1).
    Rank correlation of ln TR(diag) with ln R_S over seeds and the 9 omega_c, per W.
Outputs: autoresearch/reports/F10_task2_numbers.json, F10_task2_table.md,
         autoresearch/figures/F10_task2_diag_offdiag.png, F10_task2_TR_vs_spectral.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_F10_task2_diag_offdiag.py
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
import ar_E041_tail_ratio_fine_scan as e041  # noqa: E402
import ar_E044_tail_ratio_width as e044  # noqa: E402
import sweep_F10_E049_tail_ratio as e049  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, edge, sequential, use_style  # noqa: E402
from sweep_D1_first_look import read_dir, spectra  # noqa: E402

RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
WEAK = [309, 310, 312, 315, 317]
LABEL = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.0: "2.828", 4.5: "3.182", 5.0: "3.536",
         6.0: "4.243", 8.0: "5.657"}
WC = list(LABEL)
H = 0.10
RNG = np.random.default_rng(2026_12_18)
N_BOOT = 500
YMAX = 5.0


def stats_x(Ep: np.ndarray, Em: np.ndarray) -> dict:
    """Ep, Em (..., 101) init-averaged NV energy -> TR, PR, A (...)."""
    xp, xm = Ep / Ep[..., :1], Em / Em[..., :1]
    with np.errstate(invalid="ignore", divide="ignore"):
        kp = -np.log(xp[..., 100] / xp[..., 2]) / 196.0
        km = -np.log(xm[..., 100] / xm[..., 2]) / 196.0
        TR = np.where((kp > 0) & (km > 0), kp / km, np.nan)
    return {"TR": TR, "PR": xm[..., 1] / xp[..., 1], "A": 0.5 * ((1 - xp[..., 100]) + (1 - xm[..., 100]))}


def diag_run(W: int, c: float) -> tuple[np.ndarray, np.ndarray]:
    """Per-init Ep, Em (10, n_init, 101) of the diagonal run at omega_c."""
    if c == 4.0:
        d, Ep, Em = e049.load_run(W, 4.0)
        return Ep[e049.ON13], Em[e049.ON13]
    o = LABEL[c]
    return (e041.load_per_init(os.path.join(RES, f"detect_W{W}_Oc{o}_Od{o}_resetpX")),
            e041.load_per_init(os.path.join(RES, f"detect_W{W}_Oc{o}_Od{o}_resetmX")))


def spectral_ratio(W: int) -> tuple[dict, dict]:
    """S1(+c)/S1(-c) and S0(+c)/S0(-c) per seed (10,) for each omega_c."""
    om = np.round(np.concatenate([np.arange(-c - H, -c + H + 1e-9, 0.005) for c in WC]
                                 + [np.arange(c - H, c + H + 1e-9, 0.005) for c in WC]), 4)
    tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
    S = spectra(Cd.mean(1), tau, om)                                     # (10, 2, n_om)
    S0 = S[:, 0]
    R1, R0 = {}, {}
    for c in WC:
        if c == 4.0:
            S1 = S[:, 1]
        else:
            t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{LABEL[c]}_s1"), [0])
            assert np.array_equal(tau, t2)
            S1 = spectra(C1.mean(1), tau, om)[:, 0]
        mp = np.abs(om - c) <= H + 1e-9
        mm = np.abs(om + c) <= H + 1e-9
        R1[c] = S1[:, mp].sum(1) / S1[:, mm].sum(1)
        R0[c] = S0[:, mp].sum(1) / S0[:, mm].sum(1)
    return R1, R0


def med_ci(v: np.ndarray) -> tuple[float, float, float]:
    v = v[np.isfinite(v)]
    if v.size == 0:
        return np.nan, np.nan, np.nan
    b = np.median(v[RNG.integers(0, v.size, (2000, v.size))], 1)
    return float(np.median(v)), float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))


def main() -> None:
    out = {}
    for W in WS:
        q = {"diag": {}, "off": {}, "spec": {}}
        for c in WC:
            Ep, Em = diag_run(W, c)                                           # (10, n_init, 101)
            st = stats_x(Ep.mean(1), Em.mean(1))
            err = {}
            if Ep.shape[1] > 1:
                idx = RNG.integers(0, Ep.shape[1], (N_BOOT, Ep.shape[1]))
                bs = stats_x(Ep[:, idx].mean(2), Em[:, idx].mean(2))         # (10, N_BOOT)
                err = {k: np.nanstd(bs[k], 1) for k in bs}
            q["diag"][f"{c:g}"] = {k: st[k].tolist() for k in st}
            q["diag"][f"{c:g}"].update({f"{k}_err": (err[k].tolist() if err else [None] * 10) for k in st})
        for w, job in e044.SETS[W]:
            if w == 4.0:
                continue
            Ep, _ = e044.load(job.format("p"))
            Em, _ = e044.load(job.format("m"))
            st = stats_x(Ep[:10], Em[:10])
            q["off"][f"{w:g}"] = {k: st[k].tolist() for k in st}
        R1, R0 = spectral_ratio(W)
        q["spec"] = {f"{c:g}": {"R1": R1[c].tolist(), "R0": R0[c].tolist()} for c in WC}
        # D/O at common frequencies
        q["DO"] = {}
        for w in q["off"]:
            if w not in q["diag"]:
                continue
            d = {k: np.array(q["diag"][w][k], float) / np.array(q["off"][w][k], float) for k in ("TR", "PR", "A")}
            q["DO"][w] = {k: d[k].tolist() for k in d}
            q["DO"][w].update({f"{k}_med_all": med_ci(d[k]) for k in d})
            q["DO"][w].update({f"{k}_med_weak": med_ci(d[k][[SEEDS.index(r) for r in WEAK]]) for k in d})
        # rank correlation TR(diag) vs R_S
        x = np.concatenate([np.log(R1[c]) for c in WC])
        y = np.concatenate([np.log(np.array(q["diag"][f"{c:g}"]["TR"], float)) for c in WC])
        ok = np.isfinite(x) & np.isfinite(y)
        rho = spearmanr(x[ok], y[ok])[0]
        okw = ok & np.tile(np.isin(SEEDS, WEAK), len(WC))
        q["rho_TR_spec"] = {"all": float(rho), "n": int(ok.sum()), "weak": float(spearmanr(x[okw], y[okw])[0]),
                            "n_weak": int(okw.sum())}
        out[f"W{W}"] = q
    with open(os.path.join(REP, "F10_task2_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # table
    L = ["# F10 step g (task 2): cool and detect at the same frequency (diagonal) against cool at 4.0, detect at ω "
         "(off-diagonal)", "",
         "Script `scripts/sweep_F10_task2_diag_offdiag.py`. r309–318; diagonal = blocks B + C + the 4.0 scan, "
         "off-diagonal = July (E044 sets). Medians over seeds with 95 % bootstrap intervals.", ""]
    for W in WS:
        q = out[f"W{W}"]
        L += [f"## W = {W}", "", "| ω (MHz) | TR diag, median [CI] | TR off | D/O TR, all | D/O TR, weak five | PR diag | PR off | "
              "D/O A, all | S₁(+)/S₁(−), median | S₀ ratio (check) |", "|---|---|---|---|---|---|---|---|---|---|"]
        for c in WC:
            k = f"{c:g}"
            d = q["diag"][k]
            o = q["off"].get(k)
            td = med_ci(np.array(d["TR"], float))
            to = med_ci(np.array(o["TR"], float)) if o else None
            DO = q["DO"].get(k)
            fmt = lambda t: f"{t[0]:.2f} [{t[1]:.2f}, {t[2]:.2f}]" if t and np.isfinite(t[0]) else "—"  # noqa: E731
            L.append(f"| {c:g} | {fmt(td)} | {fmt(to)} | {fmt(DO['TR_med_all']) if DO else '—'} | "
                     f"{fmt(DO['TR_med_weak']) if DO else '—'} | {np.nanmedian(d['PR']):.3f} | "
                     f"{(f'{np.nanmedian(o['PR']):.3f}' if o else '—')} | {fmt(DO['A_med_all']) if DO else '—'} | "
                     f"{np.median(q['spec'][k]['R1']):.3f} | {np.median(q['spec'][k]['R0']):.3f} |")
        r = q["rho_TR_spec"]
        L += ["", f"Rank correlation, ln TR(diag) against ln S₁(+ω_c)/S₁(−ω_c): ρ = {r['all']:+.2f} (n = {r['n']}), "
              f"weak five {r['weak']:+.2f} (n = {r['n_weak']}).", ""]
    with open(os.path.join(REP, "F10_task2_table.md"), "w") as fh:
        fh.write("\n".join(L))
    print("\n".join(L))

    # figure 1: TR diag vs off per W (top), D/O (bottom)
    use_style()
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 5.6), sharex=True, sharey="row", squeeze=False)
    for j, W in enumerate(WS):
        q = out[f"W{W}"]
        ax = axes[0, j]
        ax.axhline(1, **GUIDE)
        for k, r in enumerate(SEEDS):
            col = CRIMSON if r in WEAK else NAVY
            ax.plot(WC, [q["diag"][f"{c:g}"]["TR"][k] for c in WC], "-", color=col, lw=0.5, alpha=0.35, zorder=1)
        for arm, col, lab, mk in (("diag", CRIMSON, r"diagonal: cool and probe at $\omega$", "o"),
                                  ("off", NAVY, r"off-diagonal: cool at 4.0, probe at $\omega$", "s")):
            ws = [c for c in WC if f"{c:g}" in q[arm]]
            m = np.array([med_ci(np.array(q[arm][f"{c:g}"]["TR"], float)) for c in ws])
            ax.errorbar(ws, m[:, 0], yerr=[m[:, 0] - m[:, 1], m[:, 2] - m[:, 0]], fmt=mk + "-", ms=5, color=col,
                        mec=edge(col), elinewidth=0.8, lw=1.0, label=lab, zorder=3)
        ax.set_title(f"$W$ = {W}")
        ax = axes[1, j]
        ax.axhline(1, **GUIDE)
        ws = [float(w) for w in q["DO"]]
        for key, col, lab in (("TR_med_all", NAVY, "all ten"), ("TR_med_weak", CRIMSON, "weak five")):
            m = np.array([q["DO"][f"{w:g}"][key] for w in ws])
            ax.errorbar(np.array(ws) + (0.06 if key.endswith("weak") else -0.06), m[:, 0],
                        yerr=[m[:, 0] - m[:, 1], m[:, 2] - m[:, 0]], fmt="o", ms=5, color=col, mec=edge(col),
                        elinewidth=0.8, label=lab, zorder=3)
        ax.set_xlabel(r"$\omega$ (MHz)")
    axes[0, 0].set_ylabel(r"tail ratio $\kappa_+/\kappa_-$, median")
    axes[1, 0].set_ylabel("diagonal / off-diagonal")
    axes[0, 0].legend(loc="upper left", fontsize=7)
    axes[1, 0].legend(loc="upper left", fontsize=7)
    axes[0, 0].set_yscale("linear")
    axes[0, 0].set_ylim(0.9, 5.0)                                      # a few tilted-seed lines (TR up to 40) leave the frame
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "F10_task2_diag_offdiag.png"))

    # figure 2: TR(diag) vs spectral ratio
    cols = dict(zip(WC, sequential(len(WC))))
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.4), sharey=True, squeeze=False)
    for j, W in enumerate(WS):
        q = out[f"W{W}"]
        ax = axes[0, j]
        ax.axhline(1, **GUIDE)
        ax.axvline(1, **GUIDE)
        for c in WC:
            x = np.array(q["spec"][f"{c:g}"]["R1"])
            y = np.array(q["diag"][f"{c:g}"]["TR"], float)
            weak = np.isin(SEEDS, WEAK)
            hi = y > YMAX
            yc = np.minimum(y, YMAX)
            ax.plot(x[weak & ~hi], yc[weak & ~hi], "o", ms=5, color=cols[c], mec=edge(cols[c]), mew=0.6, zorder=3,
                    label=f"{c:g}" if j == 0 else None)
            ax.plot(x[~weak & ~hi], yc[~weak & ~hi], "o", ms=5, mfc="white", mec=cols[c], mew=0.8, zorder=2)
            ax.plot(x[hi], yc[hi], "^", ms=5, mfc="white", mec=cols[c], mew=0.8, zorder=2)
        r = q["rho_TR_spec"]
        ax.set_yscale("linear")
        ax.set_ylim(0.9, YMAX * 1.08)
        ax.set_title(rf"$W$ = {W}, $\rho$ = {r['all']:+.2f}")
        ax.set_xlabel(r"$S_1(+\omega_c)/S_1(-\omega_c)$")
    axes[0, 0].set_ylabel(r"diagonal tail ratio $\kappa_+/\kappa_-$")
    axes[0, -1].legend(title=r"$\omega_c$ (MHz); open: tilted seeds; ▲: above 5", fontsize=6, title_fontsize=6,
                       ncols=3, loc="upper right")
    fig.tight_layout(w_pad=0.4)
    fig.savefig(os.path.join(FIG, "F10_task2_TR_vs_spectral.png"))
    print("wrote figures")


if __name__ == "__main__":
    main()
