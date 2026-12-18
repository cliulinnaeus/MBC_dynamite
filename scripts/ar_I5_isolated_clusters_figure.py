#!/usr/bin/env python3
"""Autoresearch I5 figure: do isolated bonds (eta >~ 2-3) stay away from their thermal value?

Data (existing, read only): processed_results/prod_L17_pairwise_t200_Omega2.828_stacked.h5, L = 17, W = 0,
sqrt2 Omega = 4.0 MHz, 200 seeds (309-508) x 50 Haar inits, bond energies at t = 0, 100, 200 us.
Per bond (NV-P1: 16, P1-P1: 120 per seed), at t = 200 us:
    C = init-mean bond energy (NV-P1: ZZ term; P1-P1: ZZ + flip-flop), SEM over inits
    C_th = first-order, Sz-sector-resolved thermal value of that bond: -slope * |J_zz|, slope from
           thermal_slopes() copied from notebooks/analysis/thermalization_and_isolated_spins.ipynb (cell 5)
    f = C / C_th: 1 = thermal, 0 = the bond kept its infinite-temperature (Haar) value
    eta_ij = |Jzz_ij| / sqrt(sum_{k != i,j} (Jzz_ik^2 + Jzz_jk^2)), over all 17 spins (NV included)
Cut fixed before plotting: keep bonds with |C_th| >= 3 SEM(C) (f measurable).
Output: autoresearch/figures/I5_isolated_clusters.png, autoresearch/reports/I5_numbers.json.
"""

import json
import os
import sys
from math import comb

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, edge, use_style  # noqa: E402

OMEGA = "2.828"
N_P1 = 16
T_IDX = 2                                                         # t = 200 us


def z_corr(n_up: int, r: int) -> float:
    return sum(comb(n_up, u) * comb(N_P1 - n_up, r - u) * (-1) ** (r - u) for u in range(r + 1)) / comb(N_P1, r)


N_UP = np.arange(N_P1 + 1)
P_SEC = np.array([comb(N_P1, n) for n in N_UP]) / 2 ** N_P1
C2 = np.array([z_corr(n, 2) for n in N_UP])
C4 = np.array([z_corr(n, 4) for n in N_UP])


def thermal_slopes(jzz_nv, jzz_p1, jpm_p1, symdiff, e_tot) -> tuple[float, float]:
    """Copy of the notebook's thermal_slopes (cell 5)."""
    h = float(OMEGA) / np.sqrt(2)
    a, b, f = jzz_nv / 4, jzz_p1 / 4, jpm_p1 / 2
    s_nv = s_p1 = 0.0
    for p, c2, c4 in zip(P_SEC, C2, C4):
        c_s = np.select([symdiff == 0, symdiff == 2], [1.0, c2], c4)
        var = (h ** 2 + a @ a + c2 * (a.sum() ** 2 - a @ a) + b @ (c_s @ b) - (c2 * b.sum()) ** 2
               + 2 * np.sum(f ** 2) * (1 - c2))
        beta = -e_tot / var
        s_nv += p * beta / 16
        s_p1 += p * beta * ((1 - c2 ** 2) / 16 + (1 - c2) / 32)
    return s_nv, s_p1


def main() -> None:
    h = h5py.File(os.path.join(REPO, "processed_results", f"prod_L17_pairwise_t200_Omega{OMEGA}_stacked.h5"), "r")
    seeds = h["real_seeds"][()]
    nvp, p1p = h["nv_pairs"][()], h["p1_pairs"][()]
    nv = h["nv_p1_zz"][:, :, :, T_IDX]                                        # (200, 50, 16)
    p1 = h["p1_p1_zz"][:, :, :, T_IDX] + h["p1_p1_pm"][:, :, :, T_IDX]        # (200, 50, 120)
    etot = h["total energy"][:, :, T_IDX].mean(1)                            # (200,)
    sets = [set(map(int, p)) for p in p1p]
    symdiff = np.array([[len(x ^ y) for y in sets] for x in sets])
    box = (N_P1 / (100 * density_conversion)) ** (1 / 3)
    rows = {"nv": [], "p1": []}
    for a, s in enumerate(seeds):
        pts = place_points_M_samples(N_P1, box, d_min=1.0e-9, M=1, seed=int(s))[0]
        Jpm, Jzz = MakeInteractionMatrices(pts, box)
        Jpm, Jzz = Jpm * 1e-6, Jzz * 1e-6
        J = np.abs(Jzz).copy()
        np.fill_diagonal(J, 0.0)
        rowsq = (J ** 2).sum(1)
        s_nv, s_p1 = thermal_slopes(Jzz[nvp[:, 0], nvp[:, 1]], Jzz[p1p[:, 0], p1p[:, 1]], Jpm[p1p[:, 0], p1p[:, 1]],
                                    symdiff, etot[a])
        for key, pairs, d, slope in (("nv", nvp, nv[a], s_nv), ("p1", p1p, p1[a], s_p1)):
            i, j = pairs[:, 0], pairs[:, 1]
            jz = J[i, j]
            eta = jz / np.sqrt(rowsq[i] + rowsq[j] - 2 * jz ** 2)
            c, sem = d.mean(0), d.std(0, ddof=1) / np.sqrt(d.shape[0])
            cth = -slope * jz
            for k in range(len(i)):
                rows[key].append((int(s), int(i[k]), int(j[k]), float(jz[k]), float(eta[k]), float(c[k]), float(sem[k]), float(cth[k])))
    out = {}
    for key in rows:
        arr = np.array([r[3:] for r in rows[key]])                            # jz, eta, c, sem, cth
        keep = np.abs(arr[:, 4]) >= 3 * arr[:, 3]
        f = arr[:, 2] / arr[:, 4]
        out[key] = {"rows": rows[key], "keep": keep.tolist(), "f": f.tolist()}
        e, ff = arr[keep, 1], f[keep]
        print(f"{key}: {keep.sum()} of {len(keep)} bonds kept")
        for lo, hi in ((0, 0.5), (0.5, 1), (1, 2), (2, 3), (3, 100)):
            m = (e >= lo) & (e < hi)
            if m.any():
                print(f"   eta [{lo}, {hi}): n {m.sum():4d}, median f {np.median(ff[m]):+.2f}, quartiles "
                      f"{np.percentile(ff[m], [25, 75]).round(2).tolist()}")
    json.dump(out, open(os.path.join(REPO, "autoresearch", "reports", "I5_numbers.json"), "w"))

    use_style()
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.6), sharey=True, squeeze=False)
    bins = np.logspace(-3, np.log10(30), 15)
    for ax, key, col, title in ((axes[0, 0], "p1", NAVY, "P1–P1 bonds"), (axes[0, 1], "nv", CRIMSON, "NV–P1 bonds")):
        arr = np.array([r[3:] for r in out[key]["rows"]])
        keep = np.array(out[key]["keep"])
        f = np.array(out[key]["f"])
        e = arr[:, 1]
        ax.axhline(1, **GUIDE)
        ax.axhline(0, color="0.6", lw=0.6)
        ax.axvspan(2, 3, color="0.9", lw=0, zorder=0)
        ax.plot(e[keep], f[keep], "o", ms=2.2, color=col, alpha=0.25, mew=0, zorder=1)
        mid, med, q1, q3 = [], [], [], []
        for lo, hi in zip(bins[:-1], bins[1:]):
            m = keep & (e >= lo) & (e < hi)
            if m.sum() >= 5:
                mid.append(np.sqrt(lo * hi)); med.append(np.median(f[m])); q1.append(np.percentile(f[m], 25)); q3.append(np.percentile(f[m], 75))
        mid, med = np.array(mid), np.array(med)
        ax.errorbar(mid, med, yerr=[med - np.array(q1), np.array(q3) - med], fmt="-o", ms=5, color=col, mec=edge(col),
                    mew=0.6, elinewidth=0.8, zorder=3, label="median, quartiles")
        ax.set_xscale("log")
        ax.set_xlim(1e-3, 30)
        ax.set_xticks([1e-3, 1e-2, 0.1, 1, 10])
        ax.set_xticklabels(["0.001", "0.01", "0.1", "1", "10"])
        ax.minorticks_off()
        ax.set_xlabel(r"isolation $\eta_{ij}$")
        ax.set_title(f"{title} (n = {keep.sum()})")
        ax.set_yscale("symlog", linthresh=1, linscale=1.0)
        ax.set_ylim(-3, 300)
        ax.set_yticks([-1, 0, 1, 10, 100])
        ax.set_yticklabels(["−1", "0", "1", "10", "100"])
    axes[0, 0].set_ylabel(r"$C^{ij}(t)\,/\,C^{ij}_\mathrm{th}$")
    axes[0, 0].legend(loc="upper left", fontsize=7)
    fig.suptitle(r"$L$ = 17, $W$ = 0, $\sqrt{2}\Omega$ = 4.0 MHz, $t$ = 200 μs, 200 seeds")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "I5_isolated_clusters.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
