#!/usr/bin/env python3
"""Autoresearch E038: on/off count at the six D2 cooling frequencies, as pre-registered in
autoresearch/reports/E038_dynamite.md (commit b3b8182). This file is committed before its first run; any later
change is listed in the report.

Data (read only)
    S0          December results/nv_field_autocorr_L17_W{W}_Omega2.828_n1, snapshot 0 (Haar)
    S1, 4.0     same files, snapshot 1
    S1, 3.0/5.0 D1 results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1
    S1, D2      results/nv_field_autocorr_L17_W{W}_Oc{0.707,1.414,2.475,3.182,4.243,5.657}_s1
                (sqrt2 Omega_c = 1.0, 2.0, 3.5, 4.5, 6.0, 8.0 MHz)
    W = 0, 5, 10; r309-318; i14-63. Spectra as scripts/sweep_D1_first_look.py (conjugated C, Hann, T = 200 us).

Statistic (note, point 1)
    R(+-w)   = band sum of <S1>_init / band sum of <S0>_init over +-w +- 0.10 MHz
    beta     = ln[R(+w) / R(-w)] / w
    D(w; c)  = beta(w; c) - 1/2 [beta(w; c1) + beta(w; c2)], c1, c2 the off runs of c (table below)
    err      = std over 2000 bootstrap resamples of the 50 initial states, paired across all runs
Cut (point 2)
    main:     D / sqrt(err^2 + sigma_W^2) > 3, one-sided, sigma_W = 0.017 / 0.013 / 0.015 MHz^-1 (W = 0 / 5 / 10)
    rule (c): D > max |D_null| over the 240 null values of that W
Windows (point 3)
    on:   w = c for each D2 run c
    off runs: 1.0 -> (2.0, 3.0); 2.0 -> (1.0, 3.0); 3.5 -> (3.0, 4.0); 4.5 -> (4.0, 5.0); 6.0 -> (5.0, 8.0);
          8.0 -> (5.0, 6.0)
    null: w in {1.5, 2.5, 5.5, 7.0}, for each D2 run c with the off runs of c: 4 x 6 x 10 = 240 per W
    measurable: S0 weight in the 0.2 MHz band >= 0.005 % of the seed's total at both +c and -c (December S0),
                and err(D) <= 0.05 MHz^-1. Otherwise "unmeasurable": excluded from the count, not a fail.
    "Total" S0 weight: band sum over omega in [-25, 25] MHz of the init-averaged S0 on the same 0.005 MHz grid.
Count (point 4)
    M_r measurable D2 windows, P_r of them pass; the seed follows omega_c in D2 if P_r >= max(2, ceil(M_r / 2)).
    Done with the main cut and with rule (c).
Reported: false-pass rate of the main cut on the nulls (above and below), and separately for the low (1.5, 2.5)
    and high (5.5, 7.0) null windows; the cut is not refit.

Outputs: autoresearch/reports/E038_numbers.json, autoresearch/figures/C6_D2_on_off.png, table on stdout.
Run: OMP_NUM_THREADS=4 env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E038_d2_on_off.py
"""

import json
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from plot_style import GUIDE, edge, sequential, use_style  # noqa: E402
from sweep_D1_first_look import read_dir, spectra  # noqa: E402

RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
LABEL = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.5: "3.182", 5.0: "3.536", 6.0: "4.243", 8.0: "5.657"}
D2 = [1.0, 2.0, 3.5, 4.5, 6.0, 8.0]
OFF = {1.0: (2.0, 3.0), 2.0: (1.0, 3.0), 3.5: (3.0, 4.0), 4.5: (4.0, 5.0), 6.0: (5.0, 8.0), 8.0: (5.0, 6.0)}
NULL = [1.5, 2.5, 5.5, 7.0]
H = 0.10
SIGMA = {0: 0.017, 5: 0.013, 10: 0.015}
CUT = 3.0
WEIGHT_MIN = 0.005e-2                                   # fraction of the total
ERR_MAX = 0.05
N_BOOT = 2000
STEP = 0.005


def grid() -> np.ndarray:
    """Union of +-w +- (H + 0.02) for on and null windows, step 0.005 MHz (n_om,)."""
    pts = set()
    for w in D2 + NULL:
        for s in (-1, 1):
            for x in np.arange(-(H + 0.02), H + 0.02 + STEP / 2, STEP):
                pts.add(round(s * w + x, 4))
    return np.array(sorted(pts))


def bsum(S: np.ndarray, om: np.ndarray, centre: float) -> np.ndarray:
    """S (10, 50, n_om) -> per-init band sum over centre +- H (10, 50)."""
    m = (om >= centre - H - 1e-9) & (om <= centre + H + 1e-9)
    return S[..., m].sum(-1)


def main() -> None:
    om = grid()
    om_full = np.round(np.arange(-25.0, 25.0 + STEP / 2, STEP), 4)
    rng = np.random.default_rng(38)
    idx = np.vstack([np.arange(50), rng.integers(0, 50, (N_BOOT, 50))])       # row 0 = identity; same for all
    wins = D2 + NULL
    out = {"settings": {"H": H, "sigma_W": SIGMA, "cut": CUT, "weight_min": WEIGHT_MIN, "err_max": ERR_MAX,
                        "null": NULL, "off": {str(k): v for k, v in OFF.items()}, "n_boot": N_BOOT}}
    for W in WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        Sd = spectra(Cd, tau, om)
        S = {"S0": Sd[:, :, 0], 4.0: Sd[:, :, 1]}
        tot = spectra(Cd[:, :, 0].mean(1), tau, om_full).sum(-1)                  # (10,) total S0 weight
        for c, lab in LABEL.items():
            t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{lab}_s1"), [0])
            assert np.array_equal(tau, t2)
            S[c] = spectra(C1, tau, om)[:, :, 0]
        # beta for every run that appears (on or off), every window, every resample: (n_res, 10 seeds, n_win)
        runs = sorted({c for c in D2} | {x for v in OFF.values() for x in v})
        b0 = {s: np.array([bsum(S["S0"], om, s * w) for w in wins]) for s in (-1, 1)}     # (n_win, 10, 50)
        beta = {}
        for c in runs:
            b1 = {s: np.array([bsum(S[c], om, s * w) for w in wins]) for s in (-1, 1)}
            R = {s: b1[s][:, :, idx].mean(-1) / b0[s][:, :, idx].mean(-1) for s in (-1, 1)}  # (n_win, 10, n_res)
            with np.errstate(invalid="ignore", divide="ignore"):
                beta[c] = (np.log(R[1] / R[-1]) / np.array(wins)[:, None, None]).transpose(2, 1, 0)
        # weight per seed at +-w (fraction of the total), from the init-averaged December S0
        wt = {w: np.minimum(b0[1][wins.index(w)].mean(-1), b0[-1][wins.index(w)].mean(-1)) / tot for w in wins}
        Wres = {"weight": {f"{w:g}": wt[w].tolist() for w in wins}, "total_S0": tot.tolist(), "seeds": {}}
        nulls = []
        for c in D2:
            c1, c2 = OFF[c]
            D = beta[c] - 0.5 * (beta[c1] + beta[c2])                              # (n_res, 10, n_win)
            D0, E = D[0], np.nanstd(D[1:], 0)                                      # (10, n_win)
            for k, r in enumerate(SEEDS):
                q = Wres["seeds"].setdefault(str(r), {"on": {}, "null": {}})
                j = wins.index(c)
                z = D0[k, j] / math.sqrt(E[k, j] ** 2 + SIGMA[W] ** 2)
                meas = bool(wt[c][k] >= WEIGHT_MIN and np.isfinite(E[k, j]) and E[k, j] <= ERR_MAX
                            and np.isfinite(D0[k, j]))
                q["on"][f"{c:g}"] = {"D": float(D0[k, j]), "err": float(E[k, j]), "z": float(z),
                                     "weight": float(wt[c][k]), "measurable": meas}
                for w in NULL:
                    jn = wins.index(w)
                    zn = D0[k, jn] / math.sqrt(E[k, jn] ** 2 + SIGMA[W] ** 2)
                    q["null"][f"{w:g}@{c:g}"] = {"D": float(D0[k, jn]), "err": float(E[k, jn]), "z": float(zn)}
                    nulls.append((w, c, r, float(D0[k, jn]), float(zn)))
        Dn = np.array([x[3] for x in nulls])
        zn = np.array([x[4] for x in nulls])
        fin = np.isfinite(Dn)
        maxnull = float(np.abs(Dn[fin]).max())
        low = np.array([x[0] < 3 for x in nulls])
        Wres["null_summary"] = {
            "n": int(len(Dn)), "n_finite": int(fin.sum()), "max_abs_D": maxnull,
            "rms_D": float(np.sqrt(np.mean(Dn[fin] ** 2))),
            "pass_pos": int((zn[fin] > CUT).sum()), "pass_neg": int((zn[fin] < -CUT).sum()),
            "pass_pos_low": int((zn[fin & low] > CUT).sum()), "n_low": int((fin & low).sum()),
            "pass_pos_high": int((zn[fin & ~low] > CUT).sum()), "n_high": int((fin & ~low).sum()),
            "pass_neg_low": int((zn[fin & low] < -CUT).sum()), "pass_neg_high": int((zn[fin & ~low] < -CUT).sum())}
        follows = {"main": [], "rule_c": []}
        for r in SEEDS:
            q = Wres["seeds"][str(r)]
            on = q["on"]
            M = [c for c in on if on[c]["measurable"]]
            Pm = [c for c in M if on[c]["z"] > CUT]
            Pc = [c for c in M if on[c]["D"] > maxnull]
            need = max(2, math.ceil(len(M) / 2))
            q.update({"M": M, "pass_main": Pm, "pass_c": Pc, "need": need,
                      "follows_main": len(Pm) >= need, "follows_c": len(Pc) >= need})
            if len(Pm) >= need:
                follows["main"].append(r)
            if len(Pc) >= need:
                follows["rule_c"].append(r)
        Wres["follows"] = follows
        out[f"W{W}"] = Wres

        ns = Wres["null_summary"]
        print(f"\nW = {W}: sigma_W {SIGMA[W]}; nulls {ns['n_finite']}/{ns['n']} finite, max |D| {maxnull:.3f}, rms "
              f"{ns['rms_D']:.3f}; main-cut false passes +{ns['pass_pos']} / -{ns['pass_neg']} of {ns['n_finite']} "
              f"(low windows +{ns['pass_pos_low']}/-{ns['pass_neg_low']} of {ns['n_low']}, high "
              f"+{ns['pass_pos_high']}/-{ns['pass_neg_high']} of {ns['n_high']})")
        print("   seed |" + "|".join(f"   {c:>3g} MHz: D ± err (z)    " for c in D2) + "| M P_main P_c")
        for r in SEEDS:
            q = Wres["seeds"][str(r)]
            cells = []
            for c in D2:
                o = q["on"][f"{c:g}"]
                mark = ("*" if o["z"] > CUT else " ") + ("c" if o["D"] > maxnull else " ")
                cells.append(f" {o['D']:+.3f} ± {o['err']:.3f} ({o['z']:+5.1f}){mark}" if o["measurable"]
                             else f" unmeas. (wt {100 * o['weight']:.4f} %)   ")
            print(f"   r{r} |" + "|".join(cells) + f"| {len(q['M'])} {len(q['pass_main'])} {len(q['pass_c'])}"
                  + ("  FOLLOWS(main)" if q["follows_main"] else "") + ("  FOLLOWS(c)" if q["follows_c"] else ""))
        print(f"   follows omega_c in D2: main {follows['main']}; rule (c) {follows['rule_c']}")
        print("   S0 weight (min of +-, % of total) at 1/2/3.5/4.5/6/8 MHz: " + "; ".join(
            f"r{r} " + "/".join(f"{100 * wt[c][k]:.3f}" for c in D2) for k, r in enumerate(SEEDS)))
    with open(os.path.join(REP, "E038_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # figure: one row per W; x = seed; D on at the six D2 frequencies (filled: passes main cut; x: unmeasurable).
    # grey box: range of the 24 null D of the seed; dashed: +- largest |null D| of the W (rule c).
    use_style()
    from matplotlib.lines import Line2D
    cols = dict(zip(D2, sequential(len(D2))))
    fig, axes = plt.subplots(3, 1, figsize=(10.0, 7.6), sharex=True, squeeze=False)
    for ax, W in zip(axes[:, 0], WS):
        Wres = out[f"W{W}"]
        mx = Wres["null_summary"]["max_abs_D"]
        ax.axhline(0, **GUIDE)
        for y in (-mx, mx):
            ax.axhline(y, color="0.55", lw=0.7, ls="--", zorder=1)
        for i, r in enumerate(SEEDS):
            q = Wres["seeds"][str(r)]
            nd = np.array([v["D"] for v in q["null"].values()])
            nd = nd[np.isfinite(nd)]
            ax.add_patch(plt.Rectangle((i - 0.42, nd.min()), 0.84, np.ptp(nd), color="0.88", lw=0, zorder=0))
            for j, c in enumerate(D2):
                o = q["on"][f"{c:g}"]
                x = i + (j - 2.5) * 0.13
                if not o["measurable"]:
                    ax.plot(x, 0, "x", ms=4, color=cols[c], mew=0.9, zorder=3)
                    continue
                err = math.sqrt(o["err"] ** 2 + SIGMA[W] ** 2)
                ax.errorbar(x, o["D"], yerr=err, fmt="none", ecolor=cols[c], elinewidth=0.8, zorder=2)
                filled = o["z"] > CUT
                ax.plot(x, o["D"], "o", ms=5, color=cols[c] if filled else "white",
                        mec=edge(cols[c]) if filled else cols[c], mew=0.8, zorder=3)
            if q["follows_main"]:
                ax.text(i, 1.01, "follows", transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=7)
        ax.text(1.01, 0.5, f"$W$ = {W}", transform=ax.transAxes, rotation=270, va="center", ha="left")
    hd = [Line2D([], [], ls="", marker="o", ms=5, color=cols[c], mec=edge(cols[c]), label=f"{c:g} MHz") for c in D2]
    hd += [Line2D([], [], ls="", marker="o", ms=5, mfc="white", mec="0.3", label="open: below cut"),
           Line2D([], [], ls="", marker="x", ms=4, color="0.3", label="unmeasurable")]
    axes[0, 0].legend(handles=hd, loc="lower center", fontsize=7, ncols=8, bbox_to_anchor=(0.5, 1.07))
    axes[-1, 0].set_xticks(range(10))
    axes[-1, 0].set_xticklabels([f"r{r}" for r in SEEDS])
    axes[-1, 0].set_xlim(-0.6, 9.6)
    axes[1, 0].set_ylabel(r"on − off, $D$ (MHz$^{-1}$)")
    fig.suptitle("D2 cooling frequencies; error bars err $\oplus$ $\sigma_W$; grey: the seed's null windows; dashed: largest null")
    fig.tight_layout(h_pad=1.2, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "C6_D2_on_off.png"))
    print("\nwrote figure")


if __name__ == "__main__":
    main()
