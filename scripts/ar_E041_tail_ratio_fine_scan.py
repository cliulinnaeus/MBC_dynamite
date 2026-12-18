#!/usr/bin/env python3
"""Autoresearch E041: the sharp +-X probe resonance of N3, fit-free, split into plateau and tail.

Definitions (E007, fixed here before any per-frequency value was computed)
    x(t)   = <E_NV(t)> / <E_NV(0)>, mean over the 50 initial states, per realization and probe (+X / -X)
    plateau c = x(2 us) (E007 main); c_alt = mean of x over 2-10 us (E007 second definition)
    tail   kappa = -ln[x(200) / x(4)] / 196 us (E007); tail ratio TR = kappa_+ / kappa_- (analogue of T-/T+)
    plateau ratio PR = c_- / c_+
    contrast K = TR(4.0 MHz) / median TR over the off-resonance points |omega_d - 4.0| >= 0.06 MHz
                 (3.5, 3.75, 3.875, 3.9375, 4.0625, 4.125, 4.25, 4.5: 8 points; the N3 FWHM is <= 0.04 MHz)
Null: each off-resonance point j as pseudo-resonance, K_j = TR(j) / median TR of the 7 others; sigma_null(W) =
    std of ln K_j over seeds x 8 (finite values). z = ln K / sigma_null.
Errors: W = 0, 5 per-init files -> bootstrap over the 50 initial states (1000 resamples, paired over probes and
    frequencies); W = 10 (July, init-averaged files) has no bootstrap: null spread only.
Data (read only):
    W = 0, 5: results/detect_cycle1_W{W}_Omega{Od}_reset{p,m}X/r{309..318}_i{14..63}.h5 (December fine scan)
    W = 10:   ../MBC_dynamite_gpu/results/detect_cycle1_W10_Omega{Od}_reset{p,m}X/r{seed}.h5 (July fine scan);
              -X at 4.0 MHz is missing there and is taken from prod_reset_L17_Omega2.828_W10_resetmX (the July
              coarse probe of the same protocol: its +X run equals the fine-scan +X to 7.5e-15).
Outputs: autoresearch/reports/E041_numbers.json, autoresearch/figures/N3_tail_ratio_fine_scan.png.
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

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import CRIMSON, GUIDE, NAVY, edge, use_style  # noqa: E402

RES = os.path.join(REPO, "results")
GPU = os.path.join(os.path.dirname(REPO), "MBC_dynamite_gpu", "results")
OMD = ["2.475", "2.652", "2.740", "2.784", "2.802", "2.820", "2.828", "2.837", "2.855", "2.873", "2.917", "3.005", "3.182"]
WD = np.array([3.5, 3.75, 3.875, 3.9375, 3.9625, 3.9875, 4.0, 4.0125, 4.0375, 4.0625, 4.125, 4.25, 4.5])
ON = int(np.where(WD == 4.0)[0][0])
OFF = np.where(np.abs(WD - 4.0) >= 0.06 - 1e-9)[0]
SEEDS = list(range(309, 319))
WS = [0, 5, 10]
N_BOOT = 1000


def load_per_init(d: str) -> np.ndarray:
    """(10 seeds, 50 inits, 101) NV energy."""
    raw = {}
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            raw[r, i] = h["NV energy"][()]
    inits = sorted({k[1] for k in raw})
    assert sorted({k[0] for k in raw}) == SEEDS and inits == list(range(14, 64)) and len(raw) == 500, d
    return np.array([[raw[r, i] for i in inits] for r in SEEDS])


def load_avg(d: str) -> np.ndarray:
    """(10 seeds, 1, 101) init-averaged NV energy."""
    return np.array([[h5py.File(os.path.join(d, f"r{r}.h5"), "r")["NV energy"][()]] for r in SEEDS])


def stats(Ep: np.ndarray, Em: np.ndarray) -> dict:
    """Ep, Em (..., n_t): init-averaged E for +X and -X. Returns c, c_alt, kappa per probe and the ratios."""
    out = {}
    for lab, E in (("p", Ep), ("m", Em)):
        x = E / E[..., :1]
        out[f"c_{lab}"] = x[..., 1]
        out[f"calt_{lab}"] = x[..., 1:6].mean(-1)
        with np.errstate(invalid="ignore", divide="ignore"):
            out[f"k_{lab}"] = -np.log(x[..., 100] / x[..., 2]) / 196.0
    out["TR"] = out["k_p"] / out["k_m"]
    out["PR"] = out["c_m"] / out["c_p"]
    out["PRalt"] = out["calt_m"] / out["calt_p"]
    return out


def contrast(TR: np.ndarray) -> np.ndarray:
    """TR (..., n_wd) -> K (...)."""
    return TR[..., ON] / np.median(TR[..., OFF], axis=-1)


def null_lnK(TR: np.ndarray) -> np.ndarray:
    """TR (n_seed, n_wd) -> ln pseudo-contrasts (n_seed, 8)."""
    out = np.empty((TR.shape[0], len(OFF)))
    for a, j in enumerate(OFF):
        others = [k for k in OFF if k != j]
        out[:, a] = np.log(TR[:, j] / np.median(TR[:, others], axis=-1))
    return out


def main() -> None:
    rng = np.random.default_rng(41)
    res = {}
    for W in WS:
        if W < 10:
            Ep = np.array([load_per_init(os.path.join(RES, f"detect_cycle1_W{W}_Omega{o}_resetpX")) for o in OMD])
            Em = np.array([load_per_init(os.path.join(RES, f"detect_cycle1_W{W}_Omega{o}_resetmX")) for o in OMD])
        else:
            Ep = np.array([load_avg(os.path.join(GPU, f"detect_cycle1_W10_Omega{o}_resetpX")) for o in OMD])
            Em = np.array([load_avg(os.path.join(GPU, f"detect_cycle1_W10_Omega{o}_resetmX") if o != "2.828"
                                    else os.path.join(GPU, "prod_reset_L17_Omega2.828_W10_resetmX")) for o in OMD])
        # (n_wd, 10, n_init, 101) -> init mean (10, n_wd, 101)
        st = stats(Ep.mean(2).transpose(1, 0, 2), Em.mean(2).transpose(1, 0, 2))
        TR, PR = st["TR"], st["PR"]                                       # (10, 13)
        K = contrast(TR)
        nl = null_lnK(TR)
        fin = np.isfinite(nl)
        sig = float(nl[fin].std())
        sig_rob = float(1.4826 * np.median(np.abs(nl[fin] - np.median(nl[fin]))))
        boot = None
        if W < 10:
            idx = rng.integers(0, 50, (N_BOOT, 50))
            lnK_b, nl_b, PR_b = [], [], []
            for ix in idx:
                sb = stats(Ep[:, :, ix].mean(2).transpose(1, 0, 2), Em[:, :, ix].mean(2).transpose(1, 0, 2))
                lnK_b.append(np.log(contrast(sb["TR"])))
                nl_b.append(null_lnK(sb["TR"]))
                PR_b.append(sb["PR"])
            lnK_b, nl_b, PR_b = np.array(lnK_b), np.array(nl_b), np.array(PR_b)
            with np.errstate(invalid="ignore"):
                e_lnK = np.nanstd(lnK_b, 0)                                # (10,)
                e_null = np.nanstd(nl_b, 0)                                # (10, 8)
                e_PR = np.nanstd(PR_b, 0)                                  # (10, 13)
            zb = nl / e_null
            k_cal = float(np.nanstd(zb[np.isfinite(zb)]))
            boot = {"err_lnK": e_lnK.tolist(), "err_PR": e_PR.tolist(), "k_cal": k_cal,
                    "median_err_null_lnK": float(np.nanmedian(e_null))}
        res[W] = {"TR": TR.tolist(), "PR": PR.tolist(), "PRalt": st["PRalt"].tolist(), "K": K.tolist(),
                  "c_p": st["c_p"].tolist(), "c_m": st["c_m"].tolist(), "k_p": st["k_p"].tolist(), "k_m": st["k_m"].tolist(),
                  "x200_over_x4_p": (st["k_p"] * -196).tolist(), "null_lnK": nl.tolist(), "sigma_null": sig,
                  "sigma_null_robust": sig_rob, "n_null_finite": int(fin.sum()), "boot": boot}
        print(f"\nW = {W}: sigma_null(ln K) {sig:.3f} (robust {sig_rob:.3f}, {fin.sum()}/80 finite)"
              + (f"; bootstrap: median err of null ln K {boot['median_err_null_lnK']:.3f}, null z spread k = {boot['k_cal']:.2f}" if boot else ""))
        for k, r in enumerate(SEEDS):
            e = f" (boot err ln K {boot['err_lnK'][k]:.3f})" if boot else ""
            offPR = PR[k, OFF]
            print(f"  r{r}: K {K[k]:7.2f}  z {np.log(K[k]) / sig:+6.1f}{e} | TR on {TR[k, ON]:7.2f}, off median {np.median(TR[k, OFF]):6.2f} | "
                  f"c-/c+ on {PR[k, ON]:.3f}, off {offPR.mean():.3f} +- {offPR.std():.3f}; c+ {st['c_p'][k, ON]:.3f} c- {st['c_m'][k, ON]:.3f}; "
                  f"x200/x4 + {np.exp(-196 * st['k_p'][k, ON]):.3f} - {np.exp(-196 * st['k_m'][k, ON]):.3f}")
    # N2 tail-only
    n2 = {}
    for W in WS:
        TR = np.array(res[W]["TR"])
        n2[W] = {f"{WD[j]:g}": [float(np.nanmean(TR[:, j])), float(np.nanstd(TR[:, j]) / np.sqrt(np.isfinite(TR[:, j]).sum()))]
                 for j in (0, ON, len(WD) - 1)}
    print("\nN2 tail-only, mean TR over 10 seeds (3.5 / 4.0 / 4.5 MHz): " + "; ".join(
        f"W{W} " + " / ".join(f"{v[0]:.2f} +- {v[1]:.2f}" for v in n2[W].values()) for W in WS))
    with open(os.path.join(REPO, "autoresearch", "reports", "E041_numbers.json"), "w") as fh:
        json.dump({"per_W": {str(W): v for W, v in res.items()}, "N2_tail": {str(W): v for W, v in n2.items()},
                   "wd": WD.tolist(), "seeds": SEEDS}, fh, indent=1)

    use_style()
    fig, axes = plt.subplots(3, 10, figsize=(17, 6.4), sharex=True, sharey=True, squeeze=False)
    for a, W in enumerate(WS):
        for k, r in enumerate(SEEDS):
            ax = axes[a, k]
            ax.axhline(1, **GUIDE)
            ax.axvline(4.0, color="0.75", lw=0.6, ls=":")
            TR, PR = np.array(res[W]["TR"])[k], np.array(res[W]["PR"])[k]
            m = np.isfinite(TR) & (TR > 0)
            ax.plot(WD[m], TR[m], "-o", ms=3, lw=0.8, color=CRIMSON, mec=edge(CRIMSON), mew=0.4,
                    label=r"tail $\kappa_+/\kappa_-$")
            ax.plot(WD, PR, "-o", ms=3, lw=0.8, color=NAVY, mec=edge(NAVY), mew=0.4, label=r"plateau $c_-/c_+$")
            if (~m).any():
                ax.plot(WD[~m], np.full((~m).sum(), 0.43), "x", ms=4, color=CRIMSON, mew=0.8)
            ax.set_yscale("log")
            ax.set_ylim(0.4, 12)
            if a == 0:
                ax.set_title(f"r{r}")
            if k == 9:
                ax.text(1.06, 0.5, f"$W$ = {W}", transform=ax.transAxes, rotation=270, va="center", ha="left")
            if a == 2:
                ax.set_xticks([3.5, 4.0, 4.5])
            if a == 2 and k == 4:
                ax.set_xlabel(r"probe frequency $\sqrt{2}\Omega_d$ (MHz)")
    axes[1, 0].set_ylabel("ratio")
    axes[0, 0].legend(loc="upper left", fontsize=6)
    fig.suptitle(r"One cycle at 4.0 MHz, then ±X probe; × at the bottom: tail rate undefined (log of a non-positive ratio)")
    fig.tight_layout(h_pad=0.4, w_pad=0.2)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "N3_tail_ratio_fine_scan.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
