#!/usr/bin/env python3
"""Frequency sweep F10 step h (task 3): bond-resolved bath energy change after one cooling cycle at 4.0 MHz, W = 0, 5, 10.

Data (read only), r309-318, cycle 1 at sqrt2 Omega = 4.0 MHz from |-X> x Haar, pairwise on, dt = 2, t = 0..200 us:
    W = 0:     ../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828/r{s}.h5 (July GPU, 150 inits, init-averaged)
    W = 5, 10: results/cool1_pairwise_L17_W{W}_Oc2.828/r{s}_i{14..63}.h5 (block E, 50 inits, averaged here)
Quantities, all dE = <term>(200 us) - <term>(0), MHz (< 0: energy left that term):
    terms: NV, NV-P1, P1-P1 ZZ, P1-P1 flip-flop, P1 onsite (absent at W = 0: 0); bath = P1 onsite + P1-P1
    per bond ij (120): dE_ij = dZZ_ij + dpm_ij, and the two parts separately
    per site k (P1-P1 part only; per-site onsite energies are not stored): e_k = 1/2 sum_j dE_kj
    distance of P1 k to the NV: min-image distance in the geometry helper (EDevolution_selectedcluster), nm units of
    the helper; a bond's distance = min of its two sites
    concentration: share of sum_ij dE_ij carried by the k bonds with the largest |dE_ij|
E011 item 4 (Theorist, read before this script was written; scored in F10_task3_compare.md):
    P4a onsite share of the bath change; P4b largest flip-flop drop contains one of the 3 P1 closest to the NV;
    P4c named pair among the top three flip-flop drops; P4d more bath energy leaves at W = 5 than at W = 10;
    distance: Spearman of |e_k| with closeness (- distance), per seed.
Outputs: autoresearch/reports/F10_task3_numbers.json, F10_task3_table.md,
         autoresearch/figures/F10_task3_bath_vs_W.png, F10_task3_bond_vs_distance.png, F10_task3_bond_maps.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_F10_task3_bond_energies.py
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
from EDevolution_selectedcluster import (MakeInteractionMatrices, density_conversion,  # noqa: E402
                                         min_image_displacements, place_points_M_samples)
from plot_style import CRIMSON, GUIDE, NAVY, PALETTE, edge, sequential, use_style  # noqa: E402

GPU = os.path.join(os.path.dirname(REPO), "MBC_dynamite_gpu", "results")
RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
WEAK = [309, 310, 312, 315, 317]
TERMS = ["NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1 onsite energy", "total energy"]
NAMED = {10: {309: (6, 9), 310: (2, 8), 311: (1, 15), 312: (1, 16), 313: (4, 12), 314: (7, 8), 315: (13, 16),
              316: (7, 15), 317: (8, 12), 318: (9, 16)},
         5: {309: (2, 9), 310: (2, 8), 311: (1, 15), 312: (7, 14), 313: (10, 12), 314: (7, 9), 315: (7, 8),
             316: (7, 15), 317: (10, 15), 318: (10, 16)}}


def geometry(seed: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Jpm, Jzz (17, 17) in MHz and the distance of each spin to the NV (17,), as in the simulation."""
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    Jpm, Jzz = MakeInteractionMatrices(pts, box)
    d = np.linalg.norm(min_image_displacements(pts, box)[0], axis=-1)
    return Jpm * 1e-6, Jzz * 1e-6, d


def load(W: int, s: int) -> tuple[dict, np.ndarray, np.ndarray, np.ndarray]:
    """Init-averaged collective terms {name: (101,)}, pairs (120, 2), ZZ (120, 101), pm (120, 101)."""
    if W == 0:
        fs = [os.path.join(GPU, "prod_cooling_L17_Omega2.828", f"r{s}.h5")]
    else:
        fs = [os.path.join(RES, f"cool1_pairwise_L17_W{W}_Oc2.828", f"r{s}_i{i}.h5") for i in range(14, 64)]
    coll, zz, pm, pairs = {t: [] for t in TERMS}, [], [], None
    for f in fs:
        with h5py.File(f, "r") as h:
            assert h["times"][-1] == 200.0 and int(h.attrs["realization_seed"]) == s, f
            for t in TERMS:
                coll[t].append(h[t][()] if t in h else np.zeros(101))
            g = h["pairwise/P1-P1"]
            p = g.attrs["pairs_ZZ"]
            assert pairs is None or np.array_equal(p, pairs)
            pairs = p
            zz.append(g["ZZ"][()])
            pm.append(g["pm"][()])
    return {t: np.mean(v, 0) for t, v in coll.items()}, pairs, np.mean(zz, 0), np.mean(pm, 0)


def main() -> None:
    G = {s: geometry(s) for s in SEEDS}
    out = {}
    for W in WS:
        rows = {}
        for s in SEEDS:
            coll, pairs, zz, pm = load(W, s)
            Jpm, Jzz, dist = G[s]
            d = {t: float(v[-1] - v[0]) for t, v in coll.items()}
            dzz, dpm = zz[:, -1] - zz[:, 0], pm[:, -1] - pm[:, 0]                # (120,)
            dE = dzz + dpm
            assert abs(dzz.sum() - d["P1-P1 ZZ"]) < 1e-8 and abs(dpm.sum() - d["P1-P1 flip-flop"]) < 1e-8, (W, s)
            bath = d["P1 onsite energy"] + d["P1-P1 ZZ"] + d["P1-P1 flip-flop"]
            i, j = pairs[:, 0], pairs[:, 1]
            site = np.zeros(17)
            np.add.at(site, i, 0.5 * dE)
            np.add.at(site, j, 0.5 * dE)
            close3 = list(np.argsort(dist[1:])[:3] + 1)
            ff_order = np.argsort(dpm)                                           # most negative first
            top_ff = [tuple(int(x) for x in pairs[k]) for k in ff_order[:3]]
            conc = np.cumsum(np.sort(np.abs(dE))[::-1]) / np.abs(dE).sum()
            rho = spearmanr(np.abs(site[1:]), -dist[1:]).statistic
            rows[str(s)] = {
                "dE": d, "dE_bath": bath, "onsite_share": d["P1 onsite energy"] / bath if bath else None,
                "zz_share": d["P1-P1 ZZ"] / bath, "ff_share": d["P1-P1 flip-flop"] / bath,
                "pairs": pairs.tolist(), "dE_bond": dE.tolist(), "dZZ_bond": dzz.tolist(), "dpm_bond": dpm.tolist(),
                "dist": dist.tolist(), "site_P1P1": site.tolist(), "close3": [int(x) for x in close3],
                "top_ff": top_ff, "topff_has_close3": bool(top_ff[0][0] in close3 or top_ff[0][1] in close3),
                "rho_site_closeness": float(rho), "conc": conc.tolist(),
                "named_in_top3_ff": (bool(tuple(sorted(NAMED[W][s])) in [tuple(sorted(t)) for t in top_ff])
                                     if W in NAMED else None)}
        out[f"W{W}"] = rows

    with open(os.path.join(REP, "F10_task3_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # table
    L = ["# F10 step h (task 3): bath energy change by term and by bond after one cycle at 4.0 MHz", "",
         "Script `scripts/sweep_F10_task3_bond_energies.py`. dE = ⟨term⟩(200 μs) − ⟨term⟩(0) in MHz, negative = "
         "energy left that term. Bath = P1 onsite + P1–P1 (ZZ + flip-flop). W = 0: July, 150 inits; W = 5, 10: block E, "
         "50 inits.", ""]
    for W in WS:
        R = out[f"W{W}"]
        L += [f"## W = {W}", "", "| Seed | ΔE_NV | ΔE_NV–P1 | ΔE_ZZ | ΔE_ff | ΔE_onsite | ΔE_bath | onsite share | "
              "top flip-flop drop (3 closest P1) | ρ(|site|, closeness) | top-3 / top-10 bonds, share of Σ|ΔE| |",
              "|---|---|---|---|---|---|---|---|---|---|---|"]
        for s in SEEDS:
            q = R[str(s)]
            d = q["dE"]
            L.append(f"| r{s} | {d['NV energy']:+.3f} | {d['NV-P1 energy']:+.3f} | {d['P1-P1 ZZ']:+.3f} | "
                     f"{d['P1-P1 flip-flop']:+.3f} | {d['P1 onsite energy']:+.3f} | {q['dE_bath']:+.3f} | "
                     f"{(f'{q['onsite_share']:.2f}' if q['onsite_share'] is not None and W else '—')} | "
                     f"{q['top_ff'][0][0]}–{q['top_ff'][0][1]} ({', '.join(map(str, q['close3']))}) | "
                     f"{q['rho_site_closeness']:+.2f} | {q['conc'][2]:.2f} / {q['conc'][9]:.2f} |")
        b = np.array([R[str(s)]["dE_bath"] for s in SEEDS])
        L += ["", f"Median ΔE_bath {np.median(b):+.3f} (weak five {np.median(b[np.isin(SEEDS, WEAK)]):+.3f}, others "
              f"{np.median(b[~np.isin(SEEDS, WEAK)]):+.3f}); median top-3 / top-10 concentration "
              f"{np.median([R[str(s)]['conc'][2] for s in SEEDS]):.2f} / {np.median([R[str(s)]['conc'][9] for s in SEEDS]):.2f}.", ""]
    with open(os.path.join(REP, "F10_task3_table.md"), "w") as fh:
        fh.write("\n".join(L))
    print("\n".join(L))

    use_style()
    wc = dict(zip(WS, sequential(3)[::-1]))
    # figure 1: bath vs W
    fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.3), squeeze=False)
    ax = axes[0, 0]
    ax.axhline(0, **GUIDE)
    for s in SEEDS:
        col = CRIMSON if s in WEAK else NAVY
        ax.plot(WS, [out[f"W{W}"][str(s)]["dE_bath"] for W in WS], "o-", ms=4, lw=0.8, color=col, mec=edge(col),
                alpha=0.8)
    ax.plot([], [], "o-", color=CRIMSON, ms=4, label="weak five")
    ax.plot([], [], "o-", color=NAVY, ms=4, label="other five")
    ax.legend(loc="lower right", fontsize=7)
    ax.set_xlabel(r"$W$ (MHz)")
    ax.set_ylabel(r"$\Delta E_\mathrm{bath}$ (MHz)")
    ax = axes[0, 1]
    ax.axhline(0, **GUIDE)
    names = [("P1 onsite energy", "onsite"), ("P1-P1 ZZ", "P1–P1 ZZ"), ("P1-P1 flip-flop", "P1–P1 flip-flop"),
             ("NV-P1 energy", "NV–P1"), ("NV energy", "NV")]
    for k, (t, lab) in enumerate(names):
        v = np.array([[out[f"W{W}"][str(s)]["dE"][t] for s in SEEDS] for W in WS])        # (3, 10)
        med = np.median(v, 1)
        lo, hi = np.percentile(v, 25, 1), np.percentile(v, 75, 1)
        x = np.array(WS) + (k - 2) * 0.35
        ax.errorbar(x, med, yerr=[med - lo, hi - med], fmt="o-", ms=5, lw=0.8, color=PALETTE[k],
                    mec=edge(PALETTE[k]), elinewidth=0.8, label=lab)
    ax.legend(loc="lower right", fontsize=7, ncols=1)
    ax.set_xlim(-1.5, 18.5)
    ax.set_xticks(WS)
    ax.set_xlabel(r"$W$ (MHz)")
    ax.set_ylabel(r"$\Delta E$ by term (MHz)")
    ax = axes[0, 2]
    k = np.arange(1, 121)
    for W in WS:
        c = np.array([out[f"W{W}"][str(s)]["conc"] for s in SEEDS])
        ax.plot(k, np.median(c, 0), "-", color=wc[W], lw=1.4, label=f"$W$ = {W}")
        ax.fill_between(k, np.percentile(c, 25, 0), np.percentile(c, 75, 0), color=wc[W], alpha=0.15, lw=0)
    ax.set_xscale("log")
    ax.set_xlabel(r"bonds, largest $|\Delta E_{ij}|$ first")
    ax.set_ylabel(r"share of $\Sigma_{ij}|\Delta E_{ij}|$")
    ax.legend(loc="lower right", fontsize=7)
    fig.tight_layout(w_pad=0.6)
    fig.savefig(os.path.join(FIG, "F10_task3_bath_vs_W.png"))

    # figure 2: top, bond change vs distance of the bond to the NV; bottom, cumulative share of the P1-P1 change
    fig, axes = plt.subplots(2, 3, figsize=(10.5, 5.6), sharex=True, sharey="row", squeeze=False)
    grid = np.linspace(1.0, 7.0, 121)
    for c, W in enumerate(WS):
        ax = axes[0, c]
        ax.axhline(0, **GUIDE)
        cum = {True: [], False: []}
        for s in SEEDS:
            q = out[f"W{W}"][str(s)]
            p = np.array(q["pairs"])
            dist = np.array(q["dist"]) * 1e9                                 # helper units are metres -> nm
            x = np.minimum(dist[p[:, 0]], dist[p[:, 1]])
            y = np.array(q["dE_bond"])
            col = CRIMSON if s in WEAK else NAVY
            ax.plot(x, y, "o", ms=2.2, color=col, alpha=0.4, mew=0, zorder=1)
            o = np.argsort(x)
            cs = np.cumsum(y[o]) / y.sum()
            cum[s in WEAK].append(np.interp(grid, x[o], cs, left=0.0, right=1.0))
        ax.set_yscale("symlog", linthresh=1e-3)
        ax.set_title(f"$W$ = {W}")
        ax = axes[1, c]
        ax.axhline(0, **GUIDE)
        ax.axhline(1, **GUIDE)
        for weak, col, lab in ((True, CRIMSON, "weak five"), (False, NAVY, "other five")):
            a = np.array(cum[weak])
            ax.plot(grid, np.median(a, 0), "-", color=col, lw=1.4, label=lab)
            ax.fill_between(grid, a.min(0), a.max(0), color=col, alpha=0.15, lw=0)
        ax.set_xlabel("bond distance to the NV (nm)")
    axes[0, 0].set_ylabel(r"$\Delta E_{ij}$, ZZ + flip-flop (MHz)")
    axes[1, 0].set_ylabel("cumulative share of\n" + r"$\sum_{ij}\Delta E_{ij}$ within distance")
    axes[0, 0].plot([], [], "o", color=CRIMSON, ms=3, label="weak five")
    axes[0, 0].plot([], [], "o", color=NAVY, ms=3, label="other five")
    axes[0, 0].legend(loc="lower right", fontsize=7)
    axes[1, 0].legend(loc="lower right", fontsize=7)
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "F10_task3_bond_vs_distance.png"))

    # figure 3: bond maps, P1 ordered by distance to the NV; rows W, columns seeds
    fig, axes = plt.subplots(3, 10, figsize=(15.0, 5.6), squeeze=False)
    for rr, W in enumerate(WS):
        for c, s in enumerate(SEEDS):
            q = out[f"W{W}"][str(s)]
            p = np.array(q["pairs"])
            M = np.zeros((17, 17))
            M[p[:, 0], p[:, 1]] = q["dE_bond"]
            M[p[:, 1], p[:, 0]] = q["dE_bond"]
            o = np.argsort(np.array(q["dist"])[1:]) + 1
            M = M[np.ix_(o, o)]
            v = np.abs(M).max() or 1
            ax = axes[rr, c]
            ax.imshow(M, cmap="RdBu_r", vmin=-v, vmax=v, interpolation="nearest")
            ax.set_xticks([])
            ax.set_yticks([])
            if rr == 0:
                ax.set_title(f"r{s}", color=CRIMSON if s in WEAK else "black")
            if c == 0:
                ax.set_ylabel(f"$W$ = {W}")
            ax.set_xlabel(f"±{v:.2g} MHz", fontsize=7, labelpad=1)
    fig.suptitle(r"$\Delta E_{ij}$ (blue: energy left the bond); P1 ordered by distance to the NV, closest top left")
    fig.tight_layout(h_pad=1.4, w_pad=0.2)
    fig.savefig(os.path.join(FIG, "F10_task3_bond_maps.png"))
    print("wrote figures")


if __name__ == "__main__":
    main()
