#!/usr/bin/env python3
"""E100 (tier A): which P1 bonds does one cooling cycle mark at L = 17, and how does that change with omega_c?

Per P1 bond (i, j), 1 <= i < j <= 16, on the state after cycle 1 (t = 200 us), averaged over the saved states of a seed:
    c_ij = <(sigma_x^i sigma_x^j + sigma_y^i sigma_y^j)/2>
    coupling 2|Jpm_ij| (MHz; H holds (Jpm/2)(sx sx + sy sy), so the exchange splitting of a pair is 2|Jpm|)
    b_i = Jzz[0, i]/4 (field of P1 i on the NV, MHz)
Sources:
    omega_c = 3.0, 5.0 MHz: c_ij measured with dynamite on final_state/cool1_L17_W{W}_Oc{2.121,3.536}/r{seed}_i{init}.psi
        (scripts/ar_E100_measure_cij.py, cache/e100_cij_<job>_{a,b}.npz)
    omega_c = 4.0 MHz: c_ij = pm_ij / Jpm_ij from the stored pairwise flip-flop bond energy at t = 200 us,
        results/cool1_pairwise_L17_W{5,10}_Oc2.828 (W = 5, 10), results/prod_L17_pairwise_t200_Omega2.828 (W = 0, seeds 309-318)
    noise floor: the same quantities on the initial states, from the t = 0 entries of the 4.0 MHz pairwise files
        (the Haar initial states are the same for every omega_c: same init seeds).
Statistics, pooled over seeds (sums over seeds of per-seed sums):
    S(group) = sum (b_i - b_j)^2 |c_ij|,  S_signed = sum (b_i - b_j)^2 c_ij,  A = sum |c_ij|
    groups by 2|Jpm|: < 2.5, 2.5-3, 3-5, > 5 MHz. Ratio S(5.0)/S(3.0) with a jackknife over seeds.
Output: autoresearch/reports/E100_numbers.json.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E100_bonds.py
"""

import glob
import json
import os
import sys

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402

CACHE = os.path.join(REPO, "notebooks", "analysis", "master_data_analysis", "cache")
SEEDS = list(range(309, 319))
N_INIT = 20                                          # inits 14-33 (what was measured at 3.0 and 5.0)
INITS = list(range(14, 14 + N_INIT))
PAIRS = [(i, j) for i in range(1, 17) for j in range(i + 1, 17)]
WS, WCS = [0, 5, 10], [3.0, 4.0, 5.0]
OC = {3.0: "2.121", 5.0: "3.536"}
PW4 = {0: ("prod_L17_pairwise_t200_Omega2.828", 2), 5: ("cool1_pairwise_L17_W5_Oc2.828", -1),
       10: ("cool1_pairwise_L17_W10_Oc2.828", -1)}  # (job, index of t=200)
GROUPS = [("<2.5", 0.0, 2.5), ("2.5-3", 2.5, 3.0), ("3-5", 3.0, 5.0), (">5", 5.0, np.inf)]


def couplings(seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Return (2|Jpm_ij|, (b_i - b_j)^2) over the 120 P1 pairs, MHz and MHz^2. Same placement as the runs."""
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    Jpm, Jzz = MakeInteractionMatrices(pts, box)
    Jpm, Jzz = Jpm * 1e-6, Jzz * 1e-6                                     # (17, 17) MHz
    b = Jzz[0] / 4
    return (np.array([2 * abs(Jpm[i, j]) for i, j in PAIRS]), np.array([(b[i] - b[j]) ** 2 for i, j in PAIRS]),
            np.array([Jpm[i, j] for i, j in PAIRS]))


def c_from_pairwise(W: int) -> tuple[np.ndarray, np.ndarray]:
    """c_ij per state at t = 0 and t = 200 us from the 4.0 MHz pairwise files: (seed, init, pair) each."""
    job, ti = PW4[W]
    c0 = np.full((len(SEEDS), N_INIT, 120), np.nan)
    c1 = np.full_like(c0, np.nan)
    for a, r in enumerate(SEEDS):
        Jpm = couplings(r)[2]
        for b, k in enumerate(INITS):
            with h5py.File(f"{REPO}/results/{job}/r{r}_i{k}.h5") as f:
                assert [tuple(p) for p in f["pairwise/P1-P1"].attrs["pairs_pm"]] == PAIRS
                assert abs(f["times"][ti] - 200) < 1e-9
                pm = f["pairwise/P1-P1/pm"][:]                                # (120, n_t)
            c0[a, b], c1[a, b] = pm[:, 0] / Jpm, pm[:, ti] / Jpm
    return c0, c1


def c_measured(W: int, wc: float) -> np.ndarray:
    job = f"cool1_L17_W{W}_Oc{OC[wc]}"
    parts = [np.load(p) for p in sorted(glob.glob(f"{CACHE}/e100_cij_{job}_[ab].npz"))]
    seeds = np.concatenate([p["seeds"] for p in parts])
    assert list(seeds) == SEEDS, seeds
    assert list(parts[0]["inits"]) == INITS
    return np.concatenate([p["c"] for p in parts])                         # (seed, init, pair)


def jk_ratio(num: np.ndarray, den: np.ndarray) -> tuple[float, float]:
    """Ratio of pooled sums sum(num)/sum(den) over seeds, jackknife error deleting one seed from both."""
    n = len(num)
    R = num.sum() / den.sum()
    Rj = np.array([(num.sum() - num[k]) / (den.sum() - den[k]) for k in range(n)])
    return float(R), float(np.sqrt((n - 1) / n * ((Rj - Rj.mean()) ** 2).sum()))


def jk_sum(v: np.ndarray) -> tuple[float, float]:
    """Pooled sum over seeds and its jackknife error (n * error of the mean)."""
    n = len(v)
    return float(v.sum()), float(n * np.std(v, ddof=1) / np.sqrt(n))


def main() -> None:
    cpl = {r: couplings(r) for r in SEEDS}
    J2 = np.array([cpl[r][0] for r in SEEDS])                              # (seed, 120) 2|Jpm|
    w = np.array([cpl[r][1] for r in SEEDS])                               # (seed, 120) (b_i - b_j)^2
    gmask = {g: (J2 >= lo) & (J2 < hi) for g, lo, hi in GROUPS}
    out = {"n_init": N_INIT, "inits": INITS, "seeds": SEEDS,
           "count": {g: {str(r): int(m[a].sum()) for a, r in enumerate(SEEDS)} for g, m in gmask.items()},
           "per_bond": {}, "S": {}, "ratio": {}, "floor": {}, "frac4": {}}
    out["empty_3to5"] = [r for a, r in enumerate(SEEDS) if gmask["3-5"][a].sum() == 0]
    cbar = {}
    for W in WS:
        c0, c4 = c_from_pairwise(W)
        cs = {3.0: c_measured(W, 3.0), 4.0: c4, 5.0: c_measured(W, 5.0)}
        # noise floor: initial states. Per-bond: |seed mean of c| on the initial states, and the spread over states / sqrt(N)
        m0 = c0.mean(1)                                                     # (seed, 120)
        se = c0.std(1, ddof=1) / np.sqrt(N_INIT)                            # (seed, 120)
        out["floor"][f"W{W}"] = dict(
            rms_seedmean_c_init=float(np.sqrt((m0 ** 2).mean())), median_se_c=float(np.median(se)),
            se_after={str(wc): float(np.median(cs[wc].std(1, ddof=1) / np.sqrt(N_INIT))) for wc in WCS})
        cbar[W] = {"init": m0, **{wc: cs[wc].mean(1) for wc in WCS}}
        for key, cb in cbar[W].items():
            lab = key if key == "init" else f"{key}"
            out["per_bond"][f"W{W}_{lab}"] = cb.tolist()
            for g, m in gmask.items():
                Sa = (w * np.abs(cb) * m).sum(1)                           # per seed
                Ss = (w * cb * m).sum(1)
                A = (np.abs(cb) * m).sum(1)
                out["S"][f"W{W}_{lab}_{g}"] = dict(S=jk_sum(Sa), S_signed=jk_sum(Ss), A=jk_sum(A),
                                                    S_per_seed=Sa.tolist())
        for g, m in gmask.items():
            S3 = (w * np.abs(cbar[W][3.0]) * m).sum(1)
            S5 = (w * np.abs(cbar[W][5.0]) * m).sum(1)
            Sf = (w * np.abs(cbar[W]["init"]) * m).sum(1)
            A3, A5, Af = [(np.abs(cbar[W][k]) * m).sum(1) for k in (3.0, 5.0, "init")]
            s3 = (w * cbar[W][3.0] * m).sum(1)
            s5 = (w * cbar[W][5.0] * m).sum(1)
            ok = S3.sum() > 2 * Sf.sum() and S5.sum() > 2 * Sf.sum()
            has = m.sum(1) > 0
            per_seed = np.where(has, S5 / np.where(S3 > 0, S3, np.nan), np.nan)   # per-seed S5/S3 (nan: no bond)
            out["ratio"][f"W{W}_{g}"] = dict(
                S=jk_ratio(S5, S3), A=jk_ratio(A5, A3), S_signed=jk_ratio(s5, s3),
                above_2floor=bool(ok), S3_over_floor=float(S3.sum() / Sf.sum()), S5_over_floor=float(S5.sum() / Sf.sum()),
                A3_over_floor=float(A3.sum() / Af.sum()), A5_over_floor=float(A5.sum() / Af.sum()),
                S_ratio_per_seed=per_seed.tolist(), S_ratio_median=float(np.nanmedian(per_seed)),
                n_seeds_up=int(np.nansum(per_seed > 1)), n_seeds=int(has.sum()),
                share_of_S3_from_313_316=float((S3[[4, 7]]).sum() / S3.sum()))
        # item 3 at 4.0 MHz
        S4 = w * np.abs(cbar[W][4.0])                                       # (seed, 120)
        tot = S4.sum(1)
        big = (S4 * gmask[">5"]).sum(1)
        strong = np.array([S4[a, np.argmax(J2[a])] for a in range(len(SEEDS))])
        top = S4.max(1)
        out["frac4"][f"W{W}"] = dict(
            above5=jk_ratio(big, tot), strongest_bond=jk_ratio(strong, tot), largest_contrib_bond=jk_ratio(top, tot),
            strongest_bond_per_seed=(strong / tot).tolist(), above5_per_seed=(big / tot).tolist(),
            median_above5=float(np.median(big / tot)), median_strongest=float(np.median(strong / tot)),
            median_largest_contrib=float(np.median(top / tot)),
            strongest_bond_J2=[float(J2[a].max()) for a in range(len(SEEDS))],
            floor_total_over_total=float((w * np.abs(cbar[W]["init"])).sum() / tot.sum()))
    # same bonds at 3.0 and 5.0? (added for the comparison with E099p, after the table commit e667a7e)
    from scipy.stats import spearmanr
    out["overlap_3_5"] = {}
    for W in WS:
        S3, S5 = w * np.abs(cbar[W][3.0]), w * np.abs(cbar[W][5.0])
        out["overlap_3_5"][f"W{W}"] = dict(
            same_top_bond=int(sum(np.argmax(S3[a]) == np.argmax(S5[a]) for a in range(len(SEEDS)))),
            top5_overlap=[len(set(np.argsort(S3[a])[-5:]) & set(np.argsort(S5[a])[-5:])) for a in range(len(SEEDS))],
            spearman=[float(spearmanr(S3[a], S5[a])[0]) for a in range(len(SEEDS))])
    out["J2"], out["w"] = J2.tolist(), w.tolist()
    with open(os.path.join(REPO, "autoresearch", "reports", "E100_numbers.json"), "w") as f:
        json.dump(out, f, indent=1)
    # print summary
    print("bonds per group per seed:", {g: list(v.values()) for g, v in out["count"].items()})
    print("seeds with no bond at 3-5 MHz:", out["empty_3to5"])
    for W in WS:
        print(f"W{W} floor:", out["floor"][f"W{W}"])
        for g, *_ in GROUPS:
            r = out["ratio"][f"W{W}_{g}"]
            Sv = {k: out["S"][f"W{W}_{k}_{g}"]["S"][0] for k in ["init", "3.0", "4.0", "5.0"]}
            print(f"  W{W} {g:6s} S init/3/4/5 = " + " / ".join(f"{v:.3g}" for v in Sv.values())
                  + f"  S5/S3 = {r['S'][0]:.2f}±{r['S'][1]:.2f}  A5/A3 = {r['A'][0]:.2f}±{r['A'][1]:.2f}"
                  + f"  signed5/3 = {r['S_signed'][0]:.2f}±{r['S_signed'][1]:.2f}  S3/floor {r['S3_over_floor']:.1f}"
                  + f" S5/floor {r['S5_over_floor']:.1f} ok={r['above_2floor']}"
                  + f"\n          per seed S5/S3 median {r['S_ratio_median']:.2f}, up in {r['n_seeds_up']}/{r['n_seeds']};"
                  + f" seeds 313+316 carry {r['share_of_S3_from_313_316']:.2f} of S(3.0)")
        print(f"  W{W} at 4.0:", {k: (np.round(v, 3).tolist() if isinstance(v, list) else v) for k, v in out["frac4"][f"W{W}"].items()})


if __name__ == "__main__":
    main()
