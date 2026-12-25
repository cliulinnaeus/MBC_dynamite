#!/usr/bin/env python3
"""E093 (tier A): three checks on the E088 hole-relaxation data.

1. Per seed: probe share ln K(t_w)/ln K(0) (K = tail ratio at wd = wc over the median at |wd - wc| >= 0.06 MHz) next to
   the spectral share X(t_w)/X(0) (E089 statistic, controls at -+1 MHz).
2. Spectral share P = sum X(t_w)/sum X(0) over the weak five with the control windows at -+0.3, 0.5, 1.0 MHz.
3. Energies across the wait: change of the P1 flip-flop, P1 Ising (ZZ) and onsite energy from t_w = 0 -> 100 -> 200 us,
   seed mean (init-averaged per seed) with jackknife over seeds, next to the change of that term during cycle 1.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E093_checks.py ; figure: notebook 04 section 10.
"""

import json
import os
import sys

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "notebooks", "analysis", "master_data_analysis"))
import mda  # noqa: E402
import ar_E088_vs_E089 as e89  # noqa: E402

RES = mda.RES
SEEDS, INITS = list(range(309, 319)), list(range(14, 64))
WEAK = e89.WEAK
WS, WCS, TWS = [0, 5, 10], [3.0, 4.0, 5.0], [100, 200]
TERMS = {"flip-flop": "P1-P1 flip-flop", "Ising": "P1-P1 ZZ", "onsite": "P1 onsite energy"}
# cycle-1 result dirs (energies at t = 0 and 200 us); W = 0 at 4.0: the pairwise production run on the same
# trajectories (its t = 200 energies equal the start of the wait to 1e-9).
CYCLE = {(0, 3.0): "cool1_L17_W0_Oc2.121", (5, 3.0): "cool1_L17_W5_Oc2.121", (10, 3.0): "cool1_L17_W10_Oc2.121",
         (0, 4.0): "prod_L17_pairwise_t200_Omega2.828", (5, 4.0): "cool1_pairwise_L17_W5_Oc2.828",
         (10, 4.0): "cool1_pairwise_L17_W10_Oc2.828",
         (0, 5.0): "cool1_L17_W0_Oc3.536", (5, 5.0): "cool1_L17_W5_Oc3.536", (10, 5.0): "cool1_L17_W10_Oc3.536"}


def jk_err(v) -> float:
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    n = len(v)
    return float(np.sqrt((n - 1) / n * ((v - v.mean()) ** 2).sum())) if n > 2 else np.nan


# ---------------- item 1 ----------------
def item1() -> dict:
    out = {}
    for W in WS:
        for wc in WCS:
            B = {tw: e89.bandsums(W, wc, tw, WEAK) for tw in [0] + TWS}
            X = {tw: {r: (lambda m: (m[1] - m[0]) / wc)(e89.marks(*B[tw], [r], wc)) for r in WEAK} for tw in B}
            for r in SEEDS:
                K0 = e89.K_and_level(W, wc, 0, [r])[0]
                for tw in TWS:
                    K1 = e89.K_and_level(W, wc, tw, [r])[0]
                    ok = np.isfinite(K0) and np.isfinite(K1) and K0 > 0 and K1 > 0
                    out[f"W{W}_wc{wc}_tw{tw}_r{r}"] = dict(
                        probe=float(np.log(K1) / np.log(K0)) if ok else np.nan, lnK0=float(np.log(K0)) if ok else np.nan,
                        spec=float(X[tw][r] / X[0][r]) if r in WEAK else np.nan,
                        X0=float(X[0][r]) if r in WEAK else np.nan)
    return out


# ---------------- item 2 ----------------
def P_controls(W: int, wc: float, tw: int, d: float) -> tuple[float, float]:
    """P over the weak five with control windows at -+d MHz from -+wc; jackknife over the five."""
    tau = e89.tau
    ws = [s * wc + c for s in (-1, 1) for c in (0.0, -d, d)]
    def bs(key, W, wc=None, tw=None):
        s, C, _ = e89.A["haar"][W] if key == "haar" else e89.A["cooled"][W, wc, tw]
        S = mda.spectrum(C, tau, e89.OM)
        return {r: {w: S[list(s).index(r)][mda.band_mask(e89.OM, w, e89.HALF)].sum() for w in ws} for r in WEAK}
    b0 = bs("haar", W)
    b = {t: bs("cooled", W, wc, t) for t in (0, tw)}
    def X(t, r):
        R = lambda w: b[t][r][w] / b0[r][w]
        nm = R(-wc) - 0.5 * (R(-wc - d) + R(-wc + d))
        npl = R(wc) - 0.5 * (R(wc - d) + R(wc + d))
        return (npl - nm) / wc
    x1 = {r: X(tw, r) for r in WEAK}
    x0 = {r: X(0, r) for r in WEAK}
    P = sum(x1.values()) / sum(x0.values())
    Pj = [sum(x1[r] for r in WEAK if r != k) / sum(x0[r] for r in WEAK if r != k) for k in WEAK]
    return float(P), jk_err(Pj)


def item2() -> dict:
    return {f"W{W}_wc{wc}_tw{tw}_d{d}": P_controls(W, wc, tw, d)
            for W in WS for wc in WCS for tw in TWS for d in (0.3, 0.5, 1.0)}


# ---------------- item 3 ----------------
def seed_means(d: str, key: str, idx: int) -> np.ndarray | None:
    """init-mean of dataset `key` at time index `idx` per seed (n_seeds,), or None if absent."""
    out = []
    for r in SEEDS:
        acc = 0.0
        for i in INITS:
            with h5py.File(os.path.join(RES, d, f"r{r}_i{i}.h5"), "r") as h:
                if key not in h:
                    return None
                acc += h[key][idx]
        out.append(acc / len(INITS))
    return np.array(out)


def item3() -> dict:
    out = {}
    for W in WS:
        for wc in WCS:
            tag = f"W{W}_Oc{wc / 2 ** 0.5:.3f}"
            for name, key in TERMS.items():
                if key == "P1 onsite energy" and W == 0:
                    continue
                e_c0 = seed_means(CYCLE[W, wc], key, 0)
                e_c1 = seed_means(CYCLE[W, wc], key, -1)
                e0 = seed_means(f"hr_wait100_L17_{tag}", key, 0)
                e1 = seed_means(f"hr_wait100_L17_{tag}", key, -1)
                e2 = seed_means(f"hr_wait200_L17_{tag}", key, -1)
                row = {}
                for lab, a, b in (("cycle", e_c0, e_c1), ("wait 0-100", e0, e1), ("wait 100-200", e1, e2), ("wait 0-200", e0, e2)):
                    if a is None or b is None:
                        row[lab] = (np.nan, np.nan)
                        continue
                    d = b - a
                    row[lab] = (float(d.mean()), jk_err([np.delete(d, k).mean() for k in range(len(d))]))
                row["start = cycle end, max |diff|"] = float(np.max(np.abs(e0 - e_c1))) if e_c1 is not None else np.nan
                out[f"W{W}_wc{wc}_{name}"] = row
    return out


def main() -> None:
    res = {"item1": item1()}
    i1 = res["item1"]
    print("ITEM 1  per seed, W = 10: probe share ln K(tw)/ln K(0) | spectral share X(tw)/X(0)")
    for tw in TWS:
        for wc in WCS:
            p = [i1[f"W10_wc{wc}_tw{tw}_r{r}"]["probe"] for r in WEAK]
            s = [i1[f"W10_wc{wc}_tw{tw}_r{r}"]["spec"] for r in WEAK]
            print(f"  tw {tw} wc {wc}: " + "  ".join(f"{r}: {a:.2f}|{b:.2f}" for r, a, b in zip(WEAK, p, s))
                  + f"   spread (std) probe {np.std(p, ddof=1):.3f}, spec {np.std(s, ddof=1):.3f};"
                  + f" corr {np.corrcoef(p, s)[0, 1]:+.2f}")
    print("  other W, all seeds with a defined tail ratio (probe share), tw = 100:")
    for W in (0, 5):
        for wc in WCS:
            vals = {r: i1[f"W{W}_wc{wc}_tw100_r{r}"]["probe"] for r in SEEDS}
            print(f"    W{W} wc{wc}: " + "  ".join(f"{r}: {v:.2f}" for r, v in vals.items() if np.isfinite(v)))
    res["item2"] = item2()
    print("ITEM 2  P with control windows at -+0.3 / 0.5 / 1.0 MHz (weak five, jackknife)")
    for tw in TWS:
        for W in WS:
            print(f"  tw {tw} W {W:2d}: " + "   ".join(
                f"wc{wc}: " + " / ".join(f"{res['item2'][f'W{W}_wc{wc}_tw{tw}_d{d}'][0]:.2f}±{res['item2'][f'W{W}_wc{wc}_tw{tw}_d{d}'][1]:.2f}"
                                         for d in (0.3, 0.5, 1.0)) for wc in WCS))
    res["item3"] = item3()
    print("ITEM 3  energy change per term (seed mean of init means, jackknife over 10 seeds), MHz")
    for k, row in res["item3"].items():
        print(f"  {k:<22} " + "  ".join(f"{lab}: {v[0]:+.4f}±{v[1]:.4f}" for lab, v in row.items() if isinstance(v, tuple))
              + f"  (start=cycle end {row['start = cycle end, max |diff|']:.1e})")
    path = os.path.join(HERE, "..", "autoresearch", "reports", "E093_numbers.json")
    with open(path, "w") as f:
        json.dump(res, f, indent=1, default=float)
    print("wrote", os.path.relpath(path))


if __name__ == "__main__":
    main()
