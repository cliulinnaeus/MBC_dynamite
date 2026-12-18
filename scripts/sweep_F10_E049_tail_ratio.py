#!/usr/bin/env python3
"""Frequency sweep F10 step d (E049): fit-free tail and plateau ratios of the +-X probe after one cooling cycle at
sqrt2 Omega_c = 3.0 and 5.0 MHz (blocks B + C), with the E041 definitions, beside the existing 4.0 MHz scan.

Definitions (E041, unchanged)
    x(t) = <E_NV(t)> / <E_NV(0)>, mean over the 50 initial states, per realization and probe (+X / -X)
    plateau c = x(2 us); tail kappa = -ln[x(200) / x(4)] / 196 us; TR = kappa_+ / kappa_-; PR = c_- / c_+
    contrast K = TR(delta = 0) / median TR over the off points |delta| >= 0.06 MHz
Block C has 9 probe points per cooling run: delta = 0, +-0.0125, +-0.0375, +-0.25, +-0.5 MHz, so 4 off points
    (+-0.25, +-0.5), not E041's 8. For a like-for-like comparison K4 is also computed at 4.0 MHz from the existing
    scan with the same four off points (3.5, 3.75, 4.25, 4.5 MHz). E041's 8-point K at 4.0 is quoted from
    E041_numbers.json.
Null: each off point j as pseudo-resonance, ln K_j = ln[TR(j) / median TR of the other 3]; sigma_null(W, c) =
    std over the decaying-tail seeds x 4 (changed after the first run, see main); z = ln K / sigma_null.
Errors: bootstrap over the 50 initial states (1000 resamples, paired over probes and frequencies). None for
    W = 10 at 4.0 MHz (July init-averaged files).
Decaying tail: kappa_+ > 0 and kappa_- > 0 at delta = 0 (x(200) < x(4) for both probes). Seeds without one are
    listed; their TR is reported but has no meaning (E041: r313, r316 at 4.0 MHz).

Data (read only)
    3.0, 5.0: results/detect_W{W}_Oc{2.121|3.536}_Od{...}_reset{p,m}X/r{309..318}_i{14..63}.h5
    4.0:      as scripts/ar_E041_tail_ratio_fine_scan.py
Outputs: autoresearch/reports/F10_E049_numbers.json, F10_E049_table.md, autoresearch/figures/F10_E049_tail_ratio.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_F10_E049_tail_ratio.py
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
import ar_E041_tail_ratio_fine_scan as e041  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

RES = os.path.join(REPO, "results")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
OD = {3.0: ["1.768", "1.945", "2.095", "2.112", "2.121", "2.130", "2.148", "2.298", "2.475"],
      5.0: ["3.182", "3.359", "3.509", "3.527", "3.536", "3.544", "3.562", "3.712", "3.889"]}
OC = {3.0: "2.121", 5.0: "3.536"}
DELTA = np.array([-0.5, -0.25, -0.0375, -0.0125, 0.0, 0.0125, 0.0375, 0.25, 0.5])
ON9 = 4
OFF9 = np.array([0, 1, 7, 8])
D40 = e041.WD - 4.0                                                   # 13 points of the 4.0 MHz scan
ON13 = e041.ON
OFF13_4 = np.array([int(np.argmin(np.abs(D40 - d))) for d in (-0.5, -0.25, 0.25, 0.5)])
N_BOOT = 1000


def contrast(TR: np.ndarray, on: int, off: np.ndarray) -> np.ndarray:
    return TR[..., on] / np.median(TR[..., off], axis=-1)


def null_lnK(TR: np.ndarray, off: np.ndarray) -> np.ndarray:
    out = np.empty((TR.shape[0], len(off)))
    for a, j in enumerate(off):
        out[:, a] = np.log(TR[:, j] / np.median(TR[:, [k for k in off if k != j]], axis=-1))
    return out


def load_run(W: int, c: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Returns delta (n_wd,), Ep, Em (n_wd, 10, n_init, 101); n_init = 1 for July W = 10 at 4.0."""
    if c != 4.0:
        Ep = np.array([e041.load_per_init(os.path.join(RES, f"detect_W{W}_Oc{OC[c]}_Od{o}_resetpX")) for o in OD[c]])
        Em = np.array([e041.load_per_init(os.path.join(RES, f"detect_W{W}_Oc{OC[c]}_Od{o}_resetmX")) for o in OD[c]])
        return DELTA, Ep, Em
    if W < 10:
        Ep = np.array([e041.load_per_init(os.path.join(e041.RES, f"detect_cycle1_W{W}_Omega{o}_resetpX")) for o in e041.OMD])
        Em = np.array([e041.load_per_init(os.path.join(e041.RES, f"detect_cycle1_W{W}_Omega{o}_resetmX")) for o in e041.OMD])
    else:
        G = e041.GPU
        Ep = np.array([e041.load_avg(os.path.join(G, f"detect_cycle1_W10_Omega{o}_resetpX")) for o in e041.OMD])
        Em = np.array([e041.load_avg(os.path.join(G, f"detect_cycle1_W10_Omega{o}_resetmX") if o != "2.828"
                                     else os.path.join(G, "prod_reset_L17_Omega2.828_W10_resetmX")) for o in e041.OMD])
    return D40, Ep, Em


def main() -> None:
    rng = np.random.default_rng(49)
    out = {"delta_3_5": DELTA.tolist(), "delta_4": D40.tolist(), "seeds": SEEDS}
    curves = {}
    for W in WS:
        for c in (3.0, 4.0, 5.0):
            dl, Ep, Em = load_run(W, c)
            on, off = (ON9, OFF9) if c != 4.0 else (ON13, OFF13_4)
            st = e041.stats(Ep.mean(2).transpose(1, 0, 2), Em.mean(2).transpose(1, 0, 2))
            TR, PR = st["TR"], st["PR"]                                   # (10, n_wd)
            K = contrast(TR, on, off)
            nl = null_lnK(TR, off)
            decay = (st["k_p"][:, on] > 0) & (st["k_m"][:, on] > 0)
            # changed after the first run: seeds without a decaying tail (whose TR has no meaning) set the null
            # spread (0.45 at W = 5, 3.0 MHz); sigma_null now uses the decaying-tail seeds only. The all-seed value
            # is kept as sigma_null_all.
            fin = np.isfinite(nl)
            sig_all = float(nl[fin].std())
            fin = fin & decay[:, None]
            sig = float(nl[fin].std())
            e_lnK = e_PR = e_TR = None
            if Ep.shape[2] == 50:
                idx = rng.integers(0, 50, (N_BOOT, 50))
                lk, pr, tr = [], [], []
                for ix in idx:
                    sb = e041.stats(Ep[:, :, ix].mean(2).transpose(1, 0, 2), Em[:, :, ix].mean(2).transpose(1, 0, 2))
                    with np.errstate(invalid="ignore", divide="ignore"):
                        lk.append(np.log(contrast(sb["TR"], on, off)))
                    pr.append(sb["PR"])
                    tr.append(sb["TR"])
                with np.errstate(invalid="ignore"):
                    e_lnK = np.nanstd(np.array(lk), 0).tolist()
                    e_PR = np.nanstd(np.array(pr), 0).tolist()
                    e_TR = np.nanstd(np.array(tr), 0).tolist()
            q = {"TR": TR.tolist(), "PR": PR.tolist(), "K": K.tolist(), "lnK_err": e_lnK, "PR_err": e_PR, "TR_err": e_TR,
                 "c_p": st["c_p"].tolist(), "c_m": st["c_m"].tolist(), "k_p": st["k_p"].tolist(), "k_m": st["k_m"].tolist(),
                 "sigma_null": sig, "sigma_null_all": sig_all, "null_lnK": nl.tolist(), "decaying": decay.tolist(),
                 "TR_on": TR[:, on].tolist(), "TR_off_median": np.median(TR[:, off], -1).tolist(),
                 "PR_on": PR[:, on].tolist(), "PR_off_mean": PR[:, off].mean(-1).tolist()}
            out[f"W{W}_c{c}"] = q
            curves[W, c] = (dl, TR, PR)
            print(f"W = {W:<2} cooled {c} MHz: sigma_null(ln K, 4 off) {sig:.3f}; no decaying tail: "
                  f"{[r for r, d in zip(SEEDS, decay) if not d]}", flush=True)
    e41 = json.load(open(os.path.join(REPO, "autoresearch", "reports", "E041_numbers.json")))
    for W in WS:
        out[f"W{W}_c4.0"]["K_E041_8off"] = e41["per_W"][str(W)]["K"]
    with open(os.path.join(REPO, "autoresearch", "reports", "F10_E049_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # markdown table
    L = ["# F10 step d (E049): tail and plateau ratios at 3.0, 4.0 and 5.0 MHz, per seed", "",
         "TR = κ₊/κ₋, PR = c₋/c₊ (E041). On = probe at the cooling frequency; off = median TR (mean PR) over "
         "δ = ±0.25, ±0.5 MHz. K = TR on / TR off; z = ln K / σ_null (4 pseudo-resonances per seed). "
         "σ_null uses the seeds with a decaying tail only (changed after the first run; the all-seed value is in the json). Bootstrap error of ln K in brackets (none for W = 10 at 4.0, July). † = no decaying tail at δ = 0 "
         "(κ₊ ≤ 0 or κ₋ ≤ 0): TR has no meaning there.", ""]
    for W in WS:
        L += [f"## W = {W}", "",
              "| Seed | 3.0: TR on / off, K (err), z | PR on / off | 4.0: TR on / off, K₄ (z) | PR on / off | "
              "5.0: TR on / off, K (err), z | PR on / off |", "|---|---|---|---|---|---|---|"]
        for k, r in enumerate(SEEDS):
            cells = [f"r{r}"]
            for c in (3.0, 4.0, 5.0):
                q = out[f"W{W}_c{c}"]
                dag = "" if q["decaying"][k] else " †"
                z = np.log(q["K"][k]) / q["sigma_null"] if q["K"][k] > 0 else float("nan")
                err = f" ({q['lnK_err'][k]:.2f})" if q["lnK_err"] is not None else ""
                cells.append(f"{q['TR_on'][k]:.2f} / {q['TR_off_median'][k]:.2f}, {q['K'][k]:.2f}{err}, "
                             f"{z:+.1f}{dag}")
                cells.append(f"{q['PR_on'][k]:.3f} / {q['PR_off_mean'][k]:.3f}")
            L.append("| " + " | ".join(cells) + " |")
        L += ["", "σ_null(ln K): " + ", ".join(f"{c} MHz {out[f'W{W}_c{c}']['sigma_null']:.3f}" for c in (3.0, 4.0, 5.0)),
              ""]
    with open(os.path.join(REPO, "autoresearch", "reports", "F10_E049_table.md"), "w") as fh:
        fh.write("\n".join(L))
    print("\n".join(L))

    # figure: rows W, columns seeds; TR (filled) and PR (open) against delta, the three cooling runs overlaid
    use_style()
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    fig, axes = plt.subplots(3, 10, figsize=(17, 6.6), sharex=True, sharey=True, squeeze=False)
    for a, W in enumerate(WS):
        for k, r in enumerate(SEEDS):
            ax = axes[a, k]
            ax.axhline(1, **GUIDE)
            ax.axvline(0, color="0.75", lw=0.6, ls=":")
            for c in (3.0, 4.0, 5.0):
                dl, TR, PR = curves[W, c]
                m = np.isfinite(TR[k]) & (TR[k] > 0)
                ax.plot(dl[m], TR[k][m], "-o", ms=2.8, lw=0.8, color=col[c], mec=edge(col[c]), mew=0.4,
                        label=f"TR, {c:.1f} MHz")
                ax.plot(dl, PR[k], "--o", ms=2.6, lw=0.6, color=col[c], mfc="white", mew=0.6,
                        label=f"PR, {c:.1f} MHz")
            ax.set_yscale("log")
            ax.set_ylim(0.4, 12)
            ax.set_xlim(-0.55, 0.55)
            if a == 0:
                ax.set_title(f"r{r}")
            if k == 9:
                ax.text(1.06, 0.5, f"$W$ = {W}", transform=ax.transAxes, rotation=270, va="center", ha="left")
            if a == 2:
                ax.set_xticks([-0.5, 0, 0.5])
            if a == 2 and k == 4:
                ax.set_xlabel(r"probe detuning $\delta = \sqrt{2}(\Omega_d - \Omega_c)$ (MHz)")
    axes[1, 0].set_ylabel(r"ratio: TR = $\kappa_+/\kappa_-$ (filled), PR = $c_-/c_+$ (open)")
    h, lab = axes[0, 0].get_legend_handles_labels()
    axes[0, 0].legend(h[::2], [x.replace("TR, ", "cooled at ") for x in lab[::2]], loc="upper left", fontsize=6)
    fig.suptitle("One cycle at the cooling frequency, then ±X probe at ω$_c$ + δ")
    fig.tight_layout(h_pad=0.4, w_pad=0.2)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "F10_E049_tail_ratio.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
