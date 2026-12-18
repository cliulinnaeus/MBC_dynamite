#!/usr/bin/env python3
"""Autoresearch E053b: E053 run unchanged on sweep block E (W = 5 and 10). Only the data source, the job list, the
colours, the figure width and the output names differ from scripts/ar_E053_bond_energy_vs_weight.py.
Block E: results/cool1_pairwise_L17_W{5,10}_Oc2.828/r{309..318}_i{14..63}.h5, CPU, cycle 1 at 4.0 MHz from |-X> x
Haar, pairwise on, dt = 2. Per realization the 50 inits are averaged first (bond energies are linear in the state
average), which gives the same per-realization quantity as July's batched files (150 inits there). The per-file
realization_seed check is replaced by the file name. Outputs: autoresearch/reports/E053b_numbers.json,
autoresearch/figures/K3_bond_energy_vs_weight_blockE.png. Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python
scripts/ar_E053b_bond_energy_blockE.py

E053 docstring follows.
Autoresearch E053: is the bath energy change after one cycle carried by the bonds next to the NV?

Data (read only): ../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W0.1,_W1.0}/r{309..458}.h5, July GPU,
cycle 1 at sqrt2*Omega = 4.0 MHz from |-X> x Haar, 150 inits (batched, init-averaged), pairwise on, dt = 2, t = 0..200.
W = 5 and 10 pairwise (results/cool1_pairwise_L17_W{5,10}_Oc2.828) are sweep block E and stay closed until F10.
Per P1-P1 bond ij (120 per realization; pairs from the h5 attrs):
    dE_ij = [ZZ_ij + pm_ij](200 us) - [ZZ_ij + pm_ij](0)     (energy change over the cycle, MHz; < 0 = gave energy)
    weight, fixed before computing (E027 sum rule, first moment of S_1 = -(1/8) sum (J0i - J0j)^2 <h_ij>):
        w_ij = (J0i - J0j)^2 |Jpm_ij|,  J in MHz, J0 = Jzz[0, i] (NV-P1).
    Bath change dE_bath = sum over bonds (checked against the collective "P1-P1 energy" change; W = 0 has no onsite term).
Per realization: shares of dE_bath carried by the top 1, 3, 10 bonds by weight and by the bonds containing either of the
    two P1 most strongly coupled to the NV (|J0i|, 29 bonds); Spearman rho(-dE_ij, w_ij) over the 120 bonds.
Local temperature: beta_S = -sum_S dE / sum_S Var_ij, Var_ij = Jzz^2/16 + Jpm^2/2 (infinite-T variance of the bond
    terms, sector constraint ignored), for S = top-3 by weight and S = bonds of the two strongest P1; asymmetry
    R(+w)/R(-w) = exp(beta w) at w = 4.0 MHz (E027 convention). Whole bath: beta from all 120 bonds, same formula.
Outputs: autoresearch/reports/E053_numbers.json, autoresearch/figures/K3_bond_energy_vs_weight.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E053_bond_energy_vs_weight.py
"""

import json
import os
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

GPU = os.path.join(REPO, "results")                                       # E053b: block E is local
SEEDS = list(range(309, 319))                                             # E053b: block E seeds
JOBS = {5: "cool1_pairwise_L17_W5_Oc2.828", 10: "cool1_pairwise_L17_W10_Oc2.828"}  # E053b
COL = {5: NAVY, 10: CRIMSON}                                              # E053b
OMEGA = 4.0
rng = np.random.default_rng(0)


def couplings(seed: int) -> tuple[np.ndarray, np.ndarray]:
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    Jpm, Jzz = MakeInteractionMatrices(pts, box)
    return Jpm * 1e-6, Jzz * 1e-6                                              # (17, 17) MHz


def med_ci(x: np.ndarray) -> list:
    x = x[np.isfinite(x)]
    bs = [np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(2000)]
    return [float(np.median(x)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), int(len(x))]


def main() -> None:
    J = {s: couplings(s) for s in SEEDS}
    out, scat = {}, {}
    for W, job in JOBS.items():
        rows = []
        allw, alld = [], []
        for s in SEEDS:
            fs = [os.path.join(GPU, job, f"r{s}_i{i}.h5") for i in range(14, 64)]   # E053b: per-init files
            assert all(os.path.exists(f) for f in fs), (job, s)
            es, cs = [], []
            for f in fs:
                with h5py.File(f, "r") as h:
                    g = h["pairwise/P1-P1"]
                    pz, pp = g.attrs["pairs_ZZ"], g.attrs["pairs_pm"]
                    assert np.array_equal(pz, pp)
                    es.append(g["ZZ"][()] + g["pm"][()])                         # (120, 101)
                    cs.append(h["P1-P1 energy"][()])
            e, coll = np.mean(es, 0), np.mean(cs, 0)                             # E053b: init average
            Jpm, Jzz = J[s]
            i, j = pz[:, 0], pz[:, 1]
            dE = e[:, -1] - e[:, 0]                                              # (120,)
            dbath = float(dE.sum())
            check = abs(dbath - (coll[-1] - coll[0]))
            w = (Jzz[0, i] - Jzz[0, j]) ** 2 * np.abs(Jpm[i, j])
            var = Jzz[i, j] ** 2 / 16 + Jpm[i, j] ** 2 / 2
            order = np.argsort(-w)
            top2 = np.argsort(-np.abs(Jzz[0, 1:]))[:2] + 1                      # spin indices
            near = np.isin(i, top2) | np.isin(j, top2)
            rho = spearmanr(-dE, w).statistic
            r = {"seed": s, "dE_bath": dbath, "check": check, "rho": float(rho),
                 "share_top1": float(dE[order[:1]].sum() / dbath), "share_top3": float(dE[order[:3]].sum() / dbath),
                 "share_top10": float(dE[order[:10]].sum() / dbath), "share_near2": float(dE[near].sum() / dbath),
                 "beta_bath": float(-dbath / var.sum()), "beta_top3": float(-dE[order[:3]].sum() / var[order[:3]].sum()),
                 "beta_near2": float(-dE[near].sum() / var[near].sum())}
            rows.append(r)
            allw.append(w)
            alld.append(dE)
        A = {k: np.array([r[k] for r in rows]) for k in rows[0] if k != "seed"}
        res = {"n_real": len(rows), "max_check": float(A["check"].max()),
               "dE_bath_mean": float(A["dE_bath"].mean()), "dE_bath_mean_r309_318": float(A["dE_bath"][:10].mean()),
               "per_real": rows}
        for k in ("share_top1", "share_top3", "share_top10", "share_near2", "rho", "beta_bath", "beta_top3", "beta_near2"):
            res[k] = med_ci(A[k])
        for k in ("beta_bath", "beta_top3", "beta_near2"):
            res["asym_" + k[5:]] = [float(np.exp(OMEGA * v)) if v is not None else None for v in res[k][:3]]
            q = np.exp(OMEGA * A[k])
            res["asym_" + k[5:] + "_quartiles"] = np.percentile(q, [25, 75]).tolist()
        out[str(W)] = res
        scat[W] = (np.concatenate(allw), np.concatenate(alld))
        print(f"W = {W}: n {len(rows)}, sum-of-bonds check max {res['max_check']:.1e}; dE_bath mean {res['dE_bath_mean']:+.3f}"
              f" (r309-318 {res['dE_bath_mean_r309_318']:+.3f})")
        for k in ("share_top1", "share_top3", "share_top10", "share_near2", "rho"):
            v = res[k]
            print(f"   {k:12s} median {v[0]:+.3f} [{v[1]:+.3f}, {v[2]:+.3f}]")
        for k in ("bath", "top3", "near2"):
            print(f"   beta_{k:6s} median {res['beta_' + k][0]:.4f}  -> R(+4)/R(-4) {res['asym_' + k][0]:.3f} "
                  f"(quartiles {res['asym_' + k + '_quartiles'][0]:.3f}-{res['asym_' + k + '_quartiles'][1]:.3f})")
    json.dump(out, open(os.path.join(REPO, "autoresearch", "reports", "E053b_numbers.json"), "w"), indent=1)

    use_style()
    fig, axes = plt.subplots(1, len(JOBS), figsize=(6.6, 3.8), sharey=True, squeeze=False)   # E053b: 2 panels
    bins = np.logspace(-6, 4, 21)
    for c, W in enumerate(JOBS):
        ax = axes[0, c]
        w, d = scat[W]
        ok = w > 0
        ax.axhline(0, **GUIDE)
        ax.plot(w[ok], -d[ok], "o", ms=1.6, color=COL[W], alpha=0.12, mew=0, zorder=1)
        mid, med, lo, hi = [], [], [], []
        for a, b in zip(bins[:-1], bins[1:]):
            m = ok & (w >= a) & (w < b)
            if m.sum() >= 20:
                mid.append(np.sqrt(a * b))
                med.append(np.median(-d[m]))
                lo.append(np.percentile(-d[m], 25))
                hi.append(np.percentile(-d[m], 75))
        med = np.array(med)
        ax.errorbar(mid, med, yerr=[med - np.array(lo), np.array(hi) - med], fmt="-o", ms=4.5, color=COL[W],
                    mec=edge(COL[W]), mew=0.6, elinewidth=0.8, zorder=3, label="median, quartiles")
        ax.set_xscale("log")
        ax.set_yscale("symlog", linthresh=1e-3, linscale=0.5)
        ax.set_xlim(1e-5, 1e4)
        ax.set_xticks([1e-4, 1e-2, 1, 1e2])
        ax.set_xticklabels(["$10^{-4}$", "$10^{-2}$", "1", "$10^{2}$"])
        ax.minorticks_off()
        ax.set_xlabel(r"$w_{ij}$ (MHz$^3$)")
        r = out[str(W)]
        ax.set_title(rf"$W$ = {W:g}: top 3 carry {100 * r['share_top3'][0]:.0f} %")
        if c == 0:
            ax.set_ylabel(r"$-\Delta E_{ij}$, one cycle (MHz)")
            ax.legend(loc="upper left", fontsize=6.5)
    axes[0, 0].set_yticks([-0.01, 0, 0.001, 0.01, 0.1])
    axes[0, 0].set_yticklabels(["−0.01", "0", "0.001", "0.01", "0.1"])
    axes[0, 0].set_ylim(-0.03, 0.5)
    fig.suptitle(r"P1–P1 bonds, one cycle at 4.0 MHz, 10 realizations × 50 inits")                  # E053b
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "K3_bond_energy_vs_weight_blockE.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
