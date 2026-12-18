#!/usr/bin/env python3
"""E054 (Theorist): score of the prediction in E054_theorist.md section 4 against the additive fit printed in
E042_density_matrix_output.txt (opened only after the prediction was on file). Reads text and json only.

Run: python autoresearch/reports/E054_theorist_score.py
"""
from __future__ import annotations

import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def fit_table() -> dict:
    """{(W, seed): (b1, b2, b3, b4, mean_err)} from the printed output."""
    lines = open(os.path.join(HERE, "E042_density_matrix_output.txt")).read().splitlines()
    i0 = next(i for i, l in enumerate(lines) if "additive fit over the 16 histories" in l)
    out = {}
    for l in lines[i0 + 2:]:
        f = l.split()
        if len(f) < 9:
            break
        out[(int(f[0]), int(f[1]))] = tuple(float(v) for v in f[3:7]) + (float(f[8]),)
    return out


def spearman(a, b) -> float:
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


if __name__ == "__main__":
    fit = fit_table()
    num = json.load(open(os.path.join(HERE, "E054_theorist_numbers.json")))
    pred = lambda W, s: (num[f"W{W}_r{s}"]["branch_overlap"] - 0.04) ** 3
    res = {}
    for W in (10, 0):
        print(f"\nW = {W}: seed  b2/b1 b3/b2 b4/b3 | b4/b1 measured (err)  predicted  diff")
        for s in range(309, 324):
            b = fit[(W, s)]
            if abs(b[0]) < 3 * b[4] / 4:            # b1 below 3 errors of a fit coefficient (err/4): no ratio
                print(f"   r{s}  b1 = {b[0]:.1f} kHz: too small"); continue
            m = b[3] / b[0]
            e = (b[4] / 4) / abs(b[0]) * np.sqrt(1 + m ** 2)
            res[(W, s)] = (m, pred(W, s), e)
            print(f"   r{s}  {b[1]/b[0]:.2f}  {b[2]/b[1]:.2f}  {b[3]/b[2]:.2f} | {m:.3f} ({e:.2f})   {pred(W, s):.3f}   {m - pred(W, s):+.3f}")
    blind = list(range(314, 322))
    for W in (10, 0):
        m = np.array([res[(W, s)][0] for s in blind]); p = np.array([res[(W, s)][1] for s in blind])
        print(f"\nW = {W}, 314-321: Spearman {spearman(p, m):+.2f}, Pearson {np.corrcoef(p, m)[0,1]:+.2f}, within 0.20: "
              f"{int((abs(m - p) <= 0.20).sum())} of 8, median measured {np.median(m):.3f}, predicted {np.median(p):.3f}, "
              f"rms diff {np.sqrt(((m - p) ** 2).mean()):.3f}; constant = seen median 0.79: rms {np.sqrt(((m - 0.79) ** 2).mean()):.3f}; "
              f"constant = own median: rms {m.std():.3f}")
    print("\nW = 0 against W = 10 (measured b4/b1):")
    for grp in (range(309, 314), blind):
        d = [(s, res[(0, s)][0] - res[(10, s)][0], res[(0, s)][1] - res[(10, s)][1]) for s in grp]
        print("  ", "  ".join(f"r{s} {a:+.2f} (pred {b:+.2f})" for s, a, b in d), f"| less at W = 0: {sum(a < 0 for _, a, _ in d)} of {len(d)}")
    # after the fact: other candidates against all 13 usable seeds at each W
    print("\nAfter the fact, Spearman of measured per-step factor with each candidate (seeds 309-321):")
    for W in (10, 0):
        ss = [s for s in range(309, 322) if (W, s) in res]
        m = np.array([res[(W, s)][0] for s in ss]) ** (1 / 3)
        row = "  ".join(f"{k} {spearman(np.array([num[f'W{W}_r{s}'][k] for s in ss]), m):+.2f}"
                        for k in ("branch_overlap", "r_BO", "r", "r_x", "r_plus", "sin2", "ipr"))
        print(f"   W = {W}: {row}")
    ss = [(W, s) for W in (10, 0) for s in range(309, 322)]
    m = np.array([res[k][0] for k in ss]) ** (1 / 3)
    for k in ("branch_overlap", "r_BO", "r", "r_plus", "sin2"):
        v = np.array([num[f"W{W}_r{s}"][k] for W, s in ss])
        print(f"   both W pooled (26): {k} Spearman {spearman(v, m):+.2f}")
