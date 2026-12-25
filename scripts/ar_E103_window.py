#!/usr/bin/env python3
"""E103 (tier A): does the share kept after the detached wait depend on the tail window of the probe's rates?

E090 statistic with a variable window: kappa = -ln[x(t2)/x(t1)]/(t2 - t1), tail ratio kappa+/kappa-.
Narrow excess = tail ratio at wd = wc minus the mean at wc -+ 0.25 MHz; share kept f = excess(t_w)/excess(0).
Curves averaged over the 10 realizations first (as E090 / notebook 04); errors: jackknife over the realizations, the
same realization deleted from numerator and denominator, and from both W in a difference.
Windows: (t1, t2) = (4, 50), (4, 100), (4, 150), (4, 200) us, and (20, 200) as a check of the start.
Data: mda.load_hr_probes() (E088 hole-relaxation probes, t_w = 100, 200; t_w = 0 from the sweep / December / July scans).
Output: autoresearch/reports/E103_numbers.json.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E103_window.py
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "notebooks", "analysis", "master_data_analysis"))
import mda  # noqa: E402

SEEDS = list(range(309, 319))
WS, WCS, TWS = [0, 5, 10], [3.0, 4.0, 5.0], [100, 200]
WINDOWS = [(4.0, 50.0), (4.0, 100.0), (4.0, 150.0), (4.0, 200.0), (20.0, 200.0)]
PAIRS = [(10, 0), (10, 5)]
OFF = 0.25
P = mda.load_hr_probes()
t, probes = P["t"], P["probes"]


def jk_err(v) -> float:
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    n = len(v)
    return float(np.sqrt((n - 1) / n * ((v - v.mean()) ** 2).sum())) if n > 2 else np.nan


def parts(W: int, wc: float, tw: int, seeds: list[int], win: tuple[float, float]) -> tuple[float, float, float]:
    """(narrow excess, tail ratio on resonance, background = mean tail ratio at wc -+ OFF), curves averaged over seeds."""
    v = {}
    for wd in (wc, mda.snap(wc - OFF), mda.snap(wc + OFF)):
        _, Ep, Em = mda.restrict(probes[W, wc, wd, tw], seeds)
        v[wd] = mda.tail_ratio(t, Ep.mean(0), Em.mean(0), t1=win[0], t2=win[1])
    bg = 0.5 * (v[mda.snap(wc - OFF)] + v[mda.snap(wc + OFF)])
    return v[wc] - bg, v[wc], bg


def drop(k: int) -> list[int]:
    return [r for r in SEEDS if r != k]


def lab(win: tuple[float, float]) -> str:
    return f"{win[0]:g}-{win[1]:g}"


def main() -> None:
    for a, b in WINDOWS:
        assert np.min(abs(t - a)) < 1e-9 and np.min(abs(t - b)) < 1e-9, (a, b)
    out = {"f": {}, "diff": {}, "pooled_F": {}, "pooled_diff": {}, "excess0": {}, "per_seed_W10": {}, "windows":
           [lab(w) for w in WINDOWS]}
    for win in WINDOWS:
        L = lab(win)
        fj = {}
        for W in WS:
            for wc in WCS:
                ex0, on0, bg0 = parts(W, wc, 0, SEEDS, win)
                ex0j = np.array([parts(W, wc, 0, drop(k), win)[0] for k in SEEDS])
                bg0j = np.array([parts(W, wc, 0, drop(k), win)[2] for k in SEEDS])
                out["excess0"][f"{L}_W{W}_wc{wc}"] = dict(excess=(ex0, jk_err(ex0j)), background=(bg0, jk_err(bg0j)),
                                                         on_resonance=on0)
                for tw in TWS:
                    ex, on, bg = parts(W, wc, tw, SEEDS, win)
                    exj = np.array([parts(W, wc, tw, drop(k), win)[0] for k in SEEDS])
                    fj[W, wc, tw] = exj / ex0j
                    out["f"][f"{L}_W{W}_wc{wc}_tw{tw}"] = dict(
                        f=(ex / ex0, jk_err(fj[W, wc, tw])), excess=(ex, jk_err(exj)), background=bg)
        for tw in TWS:
            for W in WS:
                F = np.mean([out["f"][f"{L}_W{W}_wc{wc}_tw{tw}"]["f"][0] for wc in WCS])
                out["pooled_F"][f"{L}_W{W}_tw{tw}"] = (F, jk_err(np.mean([fj[W, wc, tw] for wc in WCS], axis=0)))
            for a, b in PAIRS:
                for wc in WCS:
                    d = out["f"][f"{L}_W{a}_wc{wc}_tw{tw}"]["f"][0] - out["f"][f"{L}_W{b}_wc{wc}_tw{tw}"]["f"][0]
                    out["diff"][f"{L}_W{a}-W{b}_wc{wc}_tw{tw}"] = (d, jk_err(fj[a, wc, tw] - fj[b, wc, tw]))
                dF = np.mean([fj[a, wc, tw] - fj[b, wc, tw] for wc in WCS], axis=0)
                F = out["pooled_F"][f"{L}_W{a}_tw{tw}"][0] - out["pooled_F"][f"{L}_W{b}_tw{tw}"][0]
                out["pooled_diff"][f"{L}_W{a}-W{b}_tw{tw}"] = (F, jk_err(dF))
        # per seed, W = 10, at t2 = 100 and 200 (start 4 us)
        if win in [(4.0, 100.0), (4.0, 200.0)]:
            for wc in WCS:
                for tw in TWS:
                    row = {}
                    for r in SEEDS:
                        ex0 = parts(10, wc, 0, [r], win)[0]
                        row[str(r)] = parts(10, wc, tw, [r], win)[0] / ex0 if np.isfinite(ex0) and ex0 > 0 else np.nan
                    out["per_seed_W10"][f"{L}_wc{wc}_tw{tw}"] = row
    # paired change of f with the window, against (4, 50): same realizations deleted in both windows
    out["dwin"] = {}
    ref = WINDOWS[0]
    for win in WINDOWS[1:]:
        for W in WS:
            for wc in WCS:
                for tw in TWS:
                    fA = parts(W, wc, tw, SEEDS, win)[0] / parts(W, wc, 0, SEEDS, win)[0]
                    fB = parts(W, wc, tw, SEEDS, ref)[0] / parts(W, wc, 0, SEEDS, ref)[0]
                    dj = [parts(W, wc, tw, drop(k), win)[0] / parts(W, wc, 0, drop(k), win)[0]
                          - parts(W, wc, tw, drop(k), ref)[0] / parts(W, wc, 0, drop(k), ref)[0] for k in SEEDS]
                    out["dwin"][f"{lab(win)}_minus_{lab(ref)}_W{W}_wc{wc}_tw{tw}"] = (fA - fB, jk_err(dj))
    with open(os.path.join(HERE, "..", "autoresearch", "reports", "E103_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    # summary
    for wc in [4.0, 3.0, 5.0]:
        print(f"=== wc = {wc} MHz ===")
        for tw in TWS:
            for win in WINDOWS:
                L = lab(win)
                s = "  ".join(f"W{W} {out['f'][f'{L}_W{W}_wc{wc}_tw{tw}']['f'][0]:.3f}±{out['f'][f'{L}_W{W}_wc{wc}_tw{tw}']['f'][1]:.3f}"
                              for W in WS)
                d = "  ".join(f"{a}-{b} {out['diff'][f'{L}_W{a}-W{b}_wc{wc}_tw{tw}'][0]:+.3f}±{out['diff'][f'{L}_W{a}-W{b}_wc{wc}_tw{tw}'][1]:.3f}"
                              for a, b in PAIRS)
                print(f" tw{tw} win {L:7s} f: {s} | diff {d}")
        for win in WINDOWS:
            L = lab(win)
            print(f"  excess0/background win {L:7s}: " + "  ".join(
                f"W{W} {out['excess0'][f'{L}_W{W}_wc{wc}']['excess'][0]:.3f}±{out['excess0'][f'{L}_W{W}_wc{wc}']['excess'][1]:.3f}"
                f" / {out['excess0'][f'{L}_W{W}_wc{wc}']['background'][0]:.3f}" for W in WS))
            print(f"  excess(100)  win {L:7s}: " + "  ".join(
                f"W{W} {out['f'][f'{L}_W{W}_wc{wc}_tw100']['excess'][0]:.3f}" for W in WS))
    print("=== pooled over wc ===")
    for tw in TWS:
        for win in WINDOWS:
            L = lab(win)
            print(f" tw{tw} {L:7s} " + "  ".join(f"W{W} {out['pooled_F'][f'{L}_W{W}_tw{tw}'][0]:.3f}±{out['pooled_F'][f'{L}_W{W}_tw{tw}'][1]:.3f}" for W in WS)
                  + " | " + "  ".join(f"{a}-{b} {out['pooled_diff'][f'{L}_W{a}-W{b}_tw{tw}'][0]:+.3f}±{out['pooled_diff'][f'{L}_W{a}-W{b}_tw{tw}'][1]:.3f}" for a, b in PAIRS))
    print("=== f(window) - f(4-50), paired ===")
    for wc in WCS:
        for tw in TWS:
            print(f" wc{wc} tw{tw}: " + " | ".join(
                f"{lab(win)}: " + " ".join(f"W{W} {out['dwin'][f'{lab(win)}_minus_4-50_W{W}_wc{wc}_tw{tw}'][0]:+.3f}±{out['dwin'][f'{lab(win)}_minus_4-50_W{W}_wc{wc}_tw{tw}'][1]:.3f}" for W in WS)
                for win in WINDOWS[1:]))
    print("=== per seed W10 ===")
    for k, row in out["per_seed_W10"].items():
        v = np.array(list(row.values()), float)
        print(f" {k}: " + " ".join(f"{x:.2f}" for x in v) + f"  | mean {np.nanmean(v):.2f} std {np.nanstd(v):.2f} n {np.isfinite(v).sum()}")


if __name__ == "__main__":
    main()
