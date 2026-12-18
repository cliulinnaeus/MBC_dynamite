#!/usr/bin/env python3
"""Autoresearch E044: width in probe frequency of the +-X asymmetry left by one cycle at 4.0 MHz, per W.

Definitions: E041 unchanged (x = <E_NV(t)>/<E_NV(0)>; kappa = -ln[x(200)/x(4)]/196 us; TR = kappa_+/kappa_-).
TR is undefined if kappa_+ <= 0, kappa_- <= 0 or the log argument is not positive.
Data (read only, July, ../MBC_dynamite_gpu/results; files init-averaged, so errors come from the seed spread only):
    W = 0:     prod_reset_L17_Omega{Od}_reset{p,m}X, Od -> sqrt2 Od = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; 4.0 MHz from
               prod_cooling_L17_Omega2.828_reset{p,m}X (chain runs B/C, a different job of the same protocol).
               150 realizations (r309-458) x 150 initial states; cycle 1 = prod_cooling_L17_Omega2.828.
    W = 5, 10: prod_reset_L17_Omega{Od}_W{W}_reset{p,m}X, sqrt2 Od = 2, 3, 3.5, 3.75, 4, 4.25, 4.5, 5, 6 MHz,
               150 realizations x 50 initial states; cycle 1 = prod_cooling_L17_Omega2.828_W{W}.
Seed mean: mean (and median) of TR over the seeds with a defined TR at that frequency, error std / sqrt(n).
Null as in E041, on 9 points: the 4.0 MHz point is "on", the other 8 are "off"; each off point j as pseudo-on,
    K_j = TR(j) / median TR of the other 7 off points; sigma_null = std of ln K_j over seeds x 8 (finite values).
Prediction (dispatcher, 9e4d7be): W = 0 seed-mean TR > 1.5 over at least +-1 MHz around 4.0; W = 10 seed-mean TR
    < 1.2 at every point more than 0.25 MHz from 4.0.
Outputs: autoresearch/reports/E044_numbers.json, autoresearch/figures/N2_tail_ratio_width.png.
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
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

GPU = os.path.join(os.path.dirname(REPO), "MBC_dynamite_gpu", "results")
SEEDS = list(range(309, 459))
SETS = {
    0: [(1.0, "prod_reset_L17_Omega0.707_reset{}X"), (2.0, "prod_reset_L17_Omega1.414_reset{}X"),
        (3.0, "prod_reset_L17_Omega2.121_reset{}X"), (3.5, "prod_reset_L17_Omega2.475_reset{}X"),
        (4.0, "prod_cooling_L17_Omega2.828_reset{}X"), (4.5, "prod_reset_L17_Omega3.182_reset{}X"),
        (5.0, "prod_reset_L17_Omega3.536_reset{}X"), (6.0, "prod_reset_L17_Omega4.243_reset{}X"),
        (8.0, "prod_reset_L17_Omega5.657_reset{}X")],
}
for W in (5, 10):
    SETS[W] = [(w, f"prod_reset_L17_Omega{o}_W{W}_reset{{}}X") for w, o in
               ((2.0, "1.414"), (3.0, "2.121"), (3.5, "2.475"), (3.75, "2.652"), (4.0, "2.828"), (4.25, "3.005"),
                (4.5, "3.182"), (5.0, "3.536"), (6.0, "4.243"))]


def load(job: str) -> tuple[np.ndarray, int]:
    """(150, 101) init-averaged NV energy, NaN rows for realizations without a final file (unfinished July tasks);
    n_init from the attribute."""
    E, n_init = [], set()
    for r in SEEDS:
        f = os.path.join(GPU, job, f"r{r}.h5")
        if not os.path.exists(f):
            E.append(np.full(101, np.nan))
            continue
        with h5py.File(f, "r") as h:
            e = h["NV energy"][()]
            assert len(e) == 101 and np.isfinite(e).all() and h["times"][-1] == 200.0, (job, r)
            E.append(e)
            n_init.add(int(h.attrs["n_init_states"]))
    assert len(n_init) == 1, (job, n_init)
    return np.array(E), n_init.pop()


def main() -> None:
    out = {}
    for W, sets in SETS.items():
        wd = np.array([w for w, _ in sets])
        TR, PR, ninit = [], [], set()
        for w, job in sets:
            Ep, n1 = load(job.format("p"))
            Em, n2 = load(job.format("m"))
            ninit |= {n1, n2}
            xp, xm = Ep / Ep[:, :1], Em / Em[:, :1]
            with np.errstate(invalid="ignore", divide="ignore"):
                kp = -np.log(xp[:, 100] / xp[:, 2]) / 196.0
                km = -np.log(xm[:, 100] / xm[:, 2]) / 196.0
            tr = np.where((kp > 0) & (km > 0) & np.isfinite(kp) & np.isfinite(km), kp / km, np.nan)
            TR.append(tr)
            PR.append(xm[:, 1] / xp[:, 1])
        TR, PR = np.array(TR).T, np.array(PR).T                           # (150 seeds, 9)
        on = int(np.where(wd == 4.0)[0][0])
        off = [j for j in range(len(wd)) if j != on]
        nl = []
        for j in off:
            others = [k for k in off if k != j]
            nl.append(np.log(TR[:, j] / np.nanmedian(TR[:, others], axis=1)))
        nl = np.array(nl).ravel()
        nl = nl[np.isfinite(nl)]
        present = np.isfinite(PR)                                         # both probe files exist
        defined = np.isfinite(TR)
        common = present.all(1)                                           # realizations present at all 9 points
        TRc = np.where(common[:, None], TR, np.nan)
        mean = np.nanmean(TR, 0)
        err = np.nanstd(TR, 0) / np.sqrt(defined.sum(0))
        med = np.nanmedian(TR, 0)
        out[W] = {"wd": wd.tolist(), "n_real": len(SEEDS), "n_init": sorted(ninit), "TR": np.where(defined, TR, None).tolist(),
                  "PR": PR.tolist(), "mean": mean.tolist(), "err": err.tolist(), "median": med.tolist(),
                  "frac_undefined": (1 - defined.mean(0)).tolist(), "sigma_null": float(nl.std()),
                  "sigma_null_robust": float(1.4826 * np.median(np.abs(nl - np.median(nl)))), "n_null": int(len(nl)),
                  "PR_mean": np.nanmean(PR, 0).tolist(), "n_present": present.sum(0).tolist(),
                  "frac_undefined_of_present": (1 - defined.sum(0) / present.sum(0)).tolist(),
                  "n_common": int(common.sum()), "mean_common": np.nanmean(TRc, 0).tolist(),
                  "err_common": (np.nanstd(TRc, 0) / np.sqrt(np.isfinite(TRc).sum(0))).tolist()}
        print(f"\nW = {W}: {len(SEEDS)} realizations x {sorted(ninit)} initial states; sigma_null(ln K) {nl.std():.3f} "
              f"(robust {out[W]['sigma_null_robust']:.3f}, {len(nl)} values)")
        for j, w in enumerate(wd):
            print(f"  {w:5.2f} MHz: present {present[:, j].sum():3d}, undefined among them "
                  f"{100 * (1 - defined[:, j].sum() / present[:, j].sum()):4.1f} %; TR mean {mean[j]:5.2f} +- {err[j]:.2f}, "
                  f"median {med[j]:5.2f}; common-subset mean {out[W]['mean_common'][j]:5.2f} +- {out[W]['err_common'][j]:.2f}; "
                  f"c-/c+ mean {np.nanmean(PR[:, j]):.3f}")
        print(f"  realizations present at all 9 points: {common.sum()}")
    # prediction checks
    m0 = np.array(out[0]["mean"]); w0 = np.array(out[0]["wd"]); e0 = np.array(out[0]["err"])
    m10 = np.array(out[10]["mean"]); w10 = np.array(out[10]["wd"]); e10 = np.array(out[10]["err"])
    band = np.abs(w0 - 4.0) <= 1.0 + 1e-9
    far = np.abs(w10 - 4.0) > 0.25 + 1e-9
    print(f"\nPrediction 1, W = 0, |w - 4| <= 1 ({w0[band].tolist()}): mean TR {np.round(m0[band], 2).tolist()}, "
          f"all > 1.5: {bool((m0[band] > 1.5).all())}")
    print(f"Prediction 2, W = 10, |w - 4| > 0.25 ({w10[far].tolist()}): mean TR {np.round(m10[far], 2).tolist()}, "
          f"all < 1.2: {bool((m10[far] < 1.2).all())}")
    out["checks"] = {"p1_points": w0[band].tolist(), "p1_mean": m0[band].tolist(), "p1_err": e0[band].tolist(),
                     "p1_pass": bool((m0[band] > 1.5).all()), "p2_points": w10[far].tolist(), "p2_mean": m10[far].tolist(),
                     "p2_err": e10[far].tolist(), "p2_pass": bool((m10[far] < 1.2).all())}
    with open(os.path.join(REPO, "autoresearch", "reports", "E044_numbers.json"), "w") as fh:
        json.dump({str(k): v for k, v in out.items()}, fh, indent=1)

    use_style()
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.6), sharey=True, squeeze=False)
    for ax, W in zip(axes[0], (0, 5, 10)):
        d = out[W]
        wd = np.array(d["wd"])
        TR = np.array([[np.nan if v is None else v for v in row] for row in d["TR"]])
        ax.axhline(1, **GUIDE)
        ax.axvline(4.0, color="0.75", lw=0.6, ls=":")
        for row in TR:
            ax.plot(wd, row, "-", lw=0.35, color=SKY, alpha=0.35, zorder=1)
        ax.plot([], [], "-", lw=0.6, color=SKY, label="single realization")
        ax.errorbar(wd, d["mean"], yerr=d["err"], fmt="-o", ms=5, lw=1.0, color=CRIMSON, mec=edge(CRIMSON), mew=0.6,
                    elinewidth=0.8, zorder=4, label="mean over realizations")
        ax.plot(wd, d["median"], "--", lw=0.9, color=NAVY, zorder=3, label="median")
        ax.set_yscale("log")
        ax.set_ylim(0.5, 8)
        ax.set_yticks([0.5, 1, 2, 4, 8])
        ax.set_yticklabels(["0.5", "1", "2", "4", "8"])
        ax.minorticks_off()
        ax.set_title(f"$W$ = {W}  ({d['n_real']} × {d['n_init'][0]})")
        ax.set_xlabel(r"probe frequency $\sqrt{2}\Omega_d$ (MHz)")
    axes[0, 0].set_ylabel(r"tail ratio $\kappa_+/\kappa_-$")
    axes[0, 0].legend(loc="upper right", fontsize=7)
    fig.suptitle("One cycle at 4.0 MHz, then ±X probe (July runs); realizations with an undefined tail rate left out")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "N2_tail_ratio_width.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
