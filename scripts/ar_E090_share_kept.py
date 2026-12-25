#!/usr/bin/env python3
"""E090 (tier A): error bars for the share of the narrow cooling mark kept after the wait, per W (E088 data).

Share kept f(W, wc, tw) = narrow excess at tw / narrow excess at tw = 0, narrow excess = tail ratio kappa+/kappa- at
wd = wc minus its mean at wc -+ OFF (OFF = 0.25 MHz; item 5 repeats with 0.5). Disorder average = curves averaged over
the realizations first (as notebook 04). Errors: jackknife over the 10 realizations, the same realization deleted from
numerator and denominator, and from both W in a difference. Pooled over wc: F(W) = mean_wc f(W, wc), jackknife on F.
Per seed: f from that seed's init-averaged curves; zero-wait excess error = jackknife over its 50 initial states.
Spectral share: E089's P = sum X(tw) / sum X(0) over the weak five (309, 310, 312, 315, 317), from
scripts/ar_E088_vs_E089.py; per-seed X(0) error from the initial states.

Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E090_share_kept.py   (numbers + JSON)
Figure: notebook 04, last section (calls these functions).
"""

import glob
import json
import os
import re
import sys

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "notebooks", "analysis", "master_data_analysis"))
import mda  # noqa: E402
import ar_E088_vs_E089 as e89  # noqa: E402

SEEDS = list(range(309, 319))
WS, WCS, TWS = [0, 5, 10], [3.0, 4.0, 5.0], [100, 200]
PAIRS = [(10, 0), (10, 5), (5, 0)]
P = mda.load_hr_probes()
t, probes = P["t"], P["probes"]
tail = lambda Ep, Em: mda.tail_ratio(t, Ep, Em)


def jk_err(v) -> float:
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    n = len(v)
    return float(np.sqrt((n - 1) / n * ((v - v.mean()) ** 2).sum())) if n > 2 else np.nan


def narrow(W: int, wc: float, tw: int, seeds: list[int], off: float = 0.25) -> float:
    """Narrow excess of the tail ratio, curves averaged over `seeds`."""
    vals = {}
    for wd in (wc, mda.snap(wc - off), mda.snap(wc + off)):
        _, Ep, Em = mda.restrict(probes[W, wc, wd, tw], seeds)
        vals[wd] = tail(Ep.mean(0), Em.mean(0))
    return vals[wc] - 0.5 * (vals[mda.snap(wc - off)] + vals[mda.snap(wc + off)])


def share(W, wc, tw, seeds, off=0.25) -> float:
    return narrow(W, wc, tw, seeds, off) / narrow(W, wc, 0, seeds, off)


def drop(k):
    return [r for r in SEEDS if r != k]


def item1_2(off: float = 0.25) -> dict:
    """f with paired jackknife errors; differences between W per wc and pooled over wc."""
    out = {"f": {}, "diff": {}, "pooled_F": {}, "pooled_diff": {}}
    fj = {}
    for W in WS:
        for wc in WCS:
            for tw in TWS:
                f = share(W, wc, tw, SEEDS, off)
                fj[W, wc, tw] = np.array([share(W, wc, tw, drop(k), off) for k in SEEDS])
                out["f"][f"W{W}_wc{wc}_tw{tw}"] = (f, jk_err(fj[W, wc, tw]))
    for tw in TWS:
        for W in WS:
            F = np.mean([out["f"][f"W{W}_wc{wc}_tw{tw}"][0] for wc in WCS])
            Fj = np.mean([fj[W, wc, tw] for wc in WCS], axis=0)
            out["pooled_F"][f"W{W}_tw{tw}"] = (F, jk_err(Fj))
        for a, b in PAIRS:
            for wc in WCS:
                d = out["f"][f"W{a}_wc{wc}_tw{tw}"][0] - out["f"][f"W{b}_wc{wc}_tw{tw}"][0]
                out["diff"][f"W{a}-W{b}_wc{wc}_tw{tw}"] = (d, jk_err(fj[a, wc, tw] - fj[b, wc, tw]))
            d = out["pooled_F"][f"W{a}_tw{tw}"][0] - out["pooled_F"][f"W{b}_tw{tw}"][0]
            dj = np.mean([fj[a, wc, tw] - fj[b, wc, tw] for wc in WCS], axis=0)
            out["pooled_diff"][f"W{a}-W{b}_tw{tw}"] = (d, jk_err(dj))
    return out


def _per_init_nv(d: str, per_init: bool, r: int) -> np.ndarray | None:
    """(n_init, n_t) NV energy of seed r, or None if the files are init-averaged."""
    if not per_init:
        return None
    fs = sorted(glob.glob(os.path.join(d, f"r{r}_i*.h5")), key=lambda f: int(re.search(r"_i(\d+)", f)[1]))
    return np.array([h5py.File(f, "r")["NV energy"][()] for f in fs])


def seed_zero_excess(W, wc, r, off=0.25) -> tuple[float, float]:
    """Zero-wait narrow excess of seed r and its jackknife error over the initial states (nan if not per init)."""
    curves = {}
    for wd in (wc, mda.snap(wc - off), mda.snap(wc + off)):
        e = probes[W, wc, wd, 0]
        cp, cm = _per_init_nv(e["dir_p"], e["per_init"], r), _per_init_nv(e["dir_m"], e["per_init"], r)
        if cp is None or cm is None:
            s, Ep, Em = mda.restrict(e, [r])
            return narrow(W, wc, 0, [r], off), np.nan
        curves[wd] = (cp, cm)
    n = len(curves[wc][0])
    def ex(idx):
        v = {wd: tail(cp[idx].mean(0), cm[idx].mean(0)) for wd, (cp, cm) in curves.items()}
        return v[wc] - 0.5 * (v[mda.snap(wc - off)] + v[mda.snap(wc + off)])
    full = ex(np.arange(n))
    jk = [ex(np.delete(np.arange(n), k)) for k in range(n)]
    return full, jk_err(jk)


def item3(tw: int = 100, off: float = 0.25) -> dict:
    out = {}
    for wc in WCS:
        rows = {}
        for r in SEEDS:
            row = {}
            for W in WS:
                n0, e0 = seed_zero_excess(W, wc, r, off)
                n1 = narrow(W, wc, tw, [r], off)
                row[W] = dict(excess0=n0, excess0_err=e0, f=n1 / n0 if n0 else np.nan)
            rows[r] = row
        out[wc] = rows
    return out


def count_seeds(rows: dict, a: int = 10, b: int = 0) -> tuple[int, int, list]:
    """Seeds with zero-wait excess > 2 errors at both W: (n defined, n with f(a) > f(b), list)."""
    ok = [r for r, row in rows.items() if all(np.isfinite(row[W]["excess0_err"]) and row[W]["excess0"] > 2 * row[W]["excess0_err"]
                                             for W in (a, b))]
    return len(ok), sum(rows[r][a]["f"] > rows[r][b]["f"] for r in ok), ok


# ---- spectral share (E089 statistic) ----
def spectral_P(W, wc, tw, seeds) -> float:
    B1 = e89.bandsums(W, wc, tw, seeds)
    B0 = e89.bandsums(W, wc, 0, seeds)
    X = lambda B, r: (lambda m: (m[1] - m[0]) / wc)(e89.marks(*B, [r], wc))
    return sum(X(B1, r) for r in seeds) / sum(X(B0, r) for r in seeds), sum(X(B0, r) for r in seeds)


def item4() -> dict:
    out = {"P": {}, "diff": {}, "pooled_diff": {}, "pooled_P": {}}
    W5 = e89.WEAK
    cache = {}
    for W in WS:
        for wc in WCS:
            B = {tw: e89.bandsums(W, wc, tw, W5) for tw in [0] + TWS}
            Xs = {tw: {r: (lambda m: (m[1] - m[0]) / wc)(e89.marks(*B[tw], [r], wc)) for r in W5} for tw in B}
            cache[W, wc] = Xs
    for tw in TWS:
        Pj = {}
        for W in WS:
            for wc in WCS:
                X = cache[W, wc]
                Pv = sum(X[tw].values()) / sum(X[0].values())
                Pj[W, wc] = np.array([sum(X[tw][r] for r in W5 if r != k) / sum(X[0][r] for r in W5 if r != k) for k in W5])
                out["P"][f"W{W}_wc{wc}_tw{tw}"] = (Pv, jk_err(Pj[W, wc]), sum(X[0].values()))
            out["pooled_P"][f"W{W}_tw{tw}"] = (np.mean([out["P"][f"W{W}_wc{wc}_tw{tw}"][0] for wc in WCS]),
                                               jk_err(np.mean([Pj[W, wc] for wc in WCS], axis=0)))
        for a, b in PAIRS:
            for wc in WCS:
                out["diff"][f"W{a}-W{b}_wc{wc}_tw{tw}"] = (out["P"][f"W{a}_wc{wc}_tw{tw}"][0] - out["P"][f"W{b}_wc{wc}_tw{tw}"][0],
                                                          jk_err(Pj[a, wc] - Pj[b, wc]))
            out["pooled_diff"][f"W{a}-W{b}_tw{tw}"] = (out["pooled_P"][f"W{a}_tw{tw}"][0] - out["pooled_P"][f"W{b}_tw{tw}"][0],
                                                       jk_err(np.mean([Pj[a, wc] - Pj[b, wc] for wc in WCS], axis=0)))
    out["X_seed"] = {f"W{W}_wc{wc}": {r: dict(X0=cache[W, wc][0][r], ratio100=cache[W, wc][100][r] / cache[W, wc][0][r])
                                      for r in W5} for W in WS for wc in WCS}
    return out


def X0_init_err(W: int, wc: float, r: int) -> float:
    """Jackknife error of seed r's X(0) over its initial states (same init deleted from S1 and S0)."""
    cat = mda.spec_catalogue()
    d1, s1 = cat["cooled"][W, wc]
    d0, s0 = cat["haar"][W]
    def per_init(d, snap):
        fs = sorted(glob.glob(os.path.join(d, f"r{r}_i*.h5")), key=lambda f: int(re.search(r"_i(\d+)", f)[1]))
        return np.conj(np.array([h5py.File(f, "r")["autocorr/default/C"][snap] for f in fs]))
    C1, C0 = per_init(d1, s1), per_init(d0, s0)
    tau = mda.load_autocorr()["tau"]
    ws = [s * x for s in (-1, 1) for x in (wc, wc - 1, wc + 1)]
    om = np.concatenate([e89.OM[mda.band_mask(e89.OM, w, e89.HALF)] for w in ws])
    S1, S0 = mda.spectrum(C1, tau, om), mda.spectrum(C0, tau, om)
    idx = {w: mda.band_mask(om, w, e89.HALF) for w in ws}
    def X(keep):
        R = lambda w: S1[keep][:, idx[w]].sum() / S0[keep][:, idx[w]].sum()
        nm = R(-wc) - 0.5 * (R(-wc - 1) + R(-wc + 1))
        npl = R(wc) - 0.5 * (R(wc - 1) + R(wc + 1))
        return (npl - nm) / wc
    n = len(C1)
    return jk_err([X(np.delete(np.arange(n), k)) for k in range(n)])


def main() -> None:
    res = {}
    for off in (0.25, 0.5):
        res[f"off{off}"] = item1_2(off)
    r12 = res["off0.25"]
    print("ITEM 1  share kept f (narrow excess, background at wc -+ 0.25), paired jackknife over 10 seeds")
    for tw in TWS:
        for W in WS:
            print(f"  tw {tw} W {W:2d}: " + "  ".join(f"wc{wc}: {r12['f'][f'W{W}_wc{wc}_tw{tw}'][0]:.3f} ± {r12['f'][f'W{W}_wc{wc}_tw{tw}'][1]:.3f}" for wc in WCS)
                  + f"   pooled F = {r12['pooled_F'][f'W{W}_tw{tw}'][0]:.3f} ± {r12['pooled_F'][f'W{W}_tw{tw}'][1]:.3f}")
    for off in (0.25, 0.5):
        r = res[f"off{off}"]
        print(f"ITEM 2{' ' if off == 0.25 else ' / ITEM 5'} differences, background at -+{off} (paired across W)")
        for tw in TWS:
            for a, b in PAIRS:
                k = f"W{a}-W{b}"
                per = "  ".join(f"wc{wc}: {r['diff'][f'{k}_wc{wc}_tw{tw}'][0]:+.3f} ± {r['diff'][f'{k}_wc{wc}_tw{tw}'][1]:.3f}" for wc in WCS)
                pd = r["pooled_diff"][f"{k}_tw{tw}"]
                print(f"  tw {tw} {k:>7}: {per}   POOLED {pd[0]:+.3f} ± {pd[1]:.3f} ({pd[0] / pd[1]:+.1f} sigma)")
    print("ITEM 3  per seed, tw = 100: f at W = 0 / 5 / 10, zero-wait excess ± init error")
    r3 = item3(100)
    res["item3"] = {str(wc): {str(r): {str(W): v for W, v in row.items()} for r, row in rows.items()} for wc, rows in r3.items()}
    tot_def, tot_gt = 0, 0
    for wc in WCS:
        print(f"  wc {wc}")
        for r in SEEDS:
            row = r3[wc][r]
            print(f"    {r}: " + "  ".join(f"W{W}: f {row[W]['f']:6.2f}  ex0 {row[W]['excess0']:6.3f} ± {row[W]['excess0_err']:.3f}" for W in WS))
        nd, ng, ok = count_seeds(r3[wc])
        tot_def += nd; tot_gt += ng
        print(f"    defined at W = 0 and 10 (ex0 > 2 err at both): {nd} seeds {ok}; f(W10) > f(W0) in {ng}")
    print(f"  all wc: {tot_gt} of {tot_def} seed-frequency cases have f(W10) > f(W0)")
    res["item3_count"] = (tot_def, tot_gt)
    print("ITEM 4  spectral share P (E089: weak five), paired jackknife over the five")
    r4 = item4()
    res["item4"] = r4
    for tw in TWS:
        for W in WS:
            print(f"  tw {tw} W {W:2d}: " + "  ".join(f"wc{wc}: {r4['P'][f'W{W}_wc{wc}_tw{tw}'][0]:.2f} ± {r4['P'][f'W{W}_wc{wc}_tw{tw}'][1]:.2f} (sumX0 {r4['P'][f'W{W}_wc{wc}_tw{tw}'][2]:.3f})" for wc in WCS)
                  + f"   pooled {r4['pooled_P'][f'W{W}_tw{tw}'][0]:.2f} ± {r4['pooled_P'][f'W{W}_tw{tw}'][1]:.2f}")
        for a, b in PAIRS:
            k = f"W{a}-W{b}"
            pd = r4["pooled_diff"][f"{k}_tw{tw}"]
            print(f"  tw {tw} {k:>7}: " + "  ".join(f"wc{wc}: {r4['diff'][f'{k}_wc{wc}_tw{tw}'][0]:+.2f} ± {r4['diff'][f'{k}_wc{wc}_tw{tw}'][1]:.2f}" for wc in WCS)
                  + f"   POOLED {pd[0]:+.2f} ± {pd[1]:.2f}")
    print("  per seed X(0) ± init error and X(100)/X(0)")
    xerr = {}
    for W in WS:
        for wc in WCS:
            row = []
            for r in e89.WEAK:
                e = X0_init_err(W, wc, r)
                x = r4["X_seed"][f"W{W}_wc{wc}"][r]
                xerr[f"W{W}_wc{wc}_{r}"] = e
                row.append(f"{r}: {x['X0']:+.3f}±{e:.3f} -> {x['ratio100']:.2f}")
            print(f"    W{W:2d} wc{wc}: " + "  ".join(row))
    res["X0_init_err"] = xerr
    ndef = {W: sum(1 for wc in WCS for r in e89.WEAK if r4["X_seed"][f"W{W}_wc{wc}"][r]["X0"] > 2 * xerr[f"W{W}_wc{wc}_{r}"]) for W in WS}
    print(f"  seed-frequency cases with X(0) > 2 init errors, of 15: {ndef}")
    res["X0_defined"] = ndef
    path = os.path.join(HERE, "..", "autoresearch", "reports", "E090_numbers.json")
    with open(path, "w") as f:
        json.dump(res, f, indent=1, default=lambda o: float(o) if np.isscalar(o) else str(o))
    print("wrote", os.path.relpath(path))


if __name__ == "__main__":
    main()
