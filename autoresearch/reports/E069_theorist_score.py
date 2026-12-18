#!/usr/bin/env python3
"""E069 (Theorist): score of the lines of sections 1.4 and 4.2 of E069_theorist.md against E068 (L = 12, seeds
324-336) and E070 (L = 17). Reads printed tables and the numbers json of the two arms; computes nothing new.

Run: python autoresearch/reports/E069_theorist_score.py
"""
from __future__ import annotations

import json

import numpy as np


def spearman(a: list[float], b: list[float]) -> float:
    """Rank correlation (no ties expected)."""
    ra, rb = np.argsort(np.argsort(a)), np.argsort(np.argsort(b))
    return float(np.corrcoef(ra, rb)[0, 1])


if __name__ == "__main__":
    here = __file__.rsplit("/", 1)[0]
    # --- my numbers (L = 12 block, then L = 17 blocks) ---
    blocks = open(f"{here}/E069_theorist_tilt_output.txt").read().split("L = ")[1:]
    tab = {}
    for blk in blocks:
        head, _, *rows = blk.strip().split("\n")
        tab[head] = {int(r.split()[0]): [float(x) for x in r.split()[1:]] for r in rows}
    q12 = tab["12, w = 4.0 MHz"]                                   # seed -> fbar, V_avg, V_frz, Q0, Q10
    # --- E068: seeds 324-336, m = 10 ---
    c = {}
    lines = open(f"{here}/E068_density_matrix_output.txt").read().split("\n")
    for l in lines:
        p = l.split()
        if len(p) >= 7 and p[0].isdigit() and p[2] == "10" and (int(p[0]), int(p[1])) not in c:
            c[(int(p[0]), int(p[1]))] = (float(p[3]), float(p[4]), float(p[7]))   # p+, C1, C4
    seeds = sorted(q12)
    for W, col, name in ((10, 4, "Q10"), (0, 3, "Q0"), (10, 0, "fbar"), (0, 0, "fbar"), (10, 3, "Q0"), (0, 4, "Q10")):
        print(f"E068 Spearman({name}, C(1;10) at W = {W}) = {spearman([q12[s][col] for s in seeds], [c[(s, W)][1] for s in seeds]):+.2f}")
    print("E068 Spearman(p+, C1) W=10:", round(spearman([c[(s, 10)][0] for s in seeds], [c[(s, 10)][1] for s in seeds]), 2))
    print("seed  Q0     Q10    C1(W0)  C1(W10)  C1(W10)/C1(W0)   C1(W0)/Cavg  C1(W10)/Cavg  C1(W10)/Cfrz")
    for s in seeds:
        f, va, vf, q0, q10 = q12[s]
        (p0, c0, _), (p1, c1, _) = c[(s, 0)], c[(s, 10)]
        print(f"{s}  {q0:.3f}  {q10:.3f}  {c0:.3f}   {c1:.3f}    {c1 / c0:5.2f}         "
              f"{c0 / (va / (p0 * (1 - p0)) + 1e-12):6.2f}      {c1 / (va / (p1 * (1 - p1)) + 1e-12):6.2f}      {c1 / (vf / (p1 * (1 - p1))):5.2f}")
    # --- E070 ---
    d = json.load(open(f"{here}/E070_numbers.json"))["cells"]
    k0 = next(iter(d["10"]["309"]))
    print("\nE070 cell keys:", list(d["10"]["309"]), "| fields:", list(d["10"]["309"][k0]))
    q17 = {w: tab[f"17, w = {w} MHz"] for w in ("2.0", "3.5", "4.5", "6.0")}
    weak, tilt, dom = (309, 310, 312, 315, 317), (311, 314, 318), (313, 316)
    cc = lambda W, s, w: d[str(W)][str(s)][w]["C"] if d[str(W)][str(s)][w]["usable"] else float("nan")
    m34 = lambda W, s: (cc(W, s, "3.5") + cc(W, s, "4.5")) / 2
    print("\nE070, C(1;1), mean of 3.5 and 4.5 MHz; p+ = sum_p / n at 3.5 MHz")
    print("seed   W=0      W=5      W=10    C(2)/C(6) W=10   Q10(3.5)  Q10 ratio 2/6   p+(W10)  C10/Cavg  C10/Cfrz (3.5 MHz)")
    for s in weak + tilt + dom:
        c35 = d["10"][str(s)]["3.5"]
        p = c35["sum_p"] / (c35["n_plus"] + c35["n_minus"])
        f, va, vf, q0, q10 = q17["3.5"][s]
        print(f"{s}  {m34(0, s):+.4f}  {m34(5, s):+.4f}  {m34(10, s):+.4f}     {cc(10, s, '2.0') / cc(10, s, '6.0'):6.2f}        {q10:.3f}     "
              f"{q17['2.0'][s][4] / q17['6.0'][s][4]:5.2f}        {p:.3f}   {cc(10, s, '3.5') / (va / (p * (1 - p))):7.2f}   {cc(10, s, '3.5') / (vf / (p * (1 - p))):6.2f}")
    print("median weak five W=10:", round(float(np.median([m34(10, s) for s in weak])), 4), " W=0:", round(float(np.median([m34(0, s) for s in weak])), 4))
    al = weak + tilt + dom
    for w in ("3.5", "4.5"):
        print(f"E070 Spearman over 10 seeds at {w} MHz, W=10: Q10 {spearman([q17[w][s][4] for s in al], [cc(10, s, w) for s in al]):+.2f}, "
              f"fbar {spearman([q17[w][s][0] for s in al], [cc(10, s, w) for s in al]):+.2f}; W=0: Q0 {spearman([q17[w][s][3] for s in al], [cc(0, s, w) for s in al]):+.2f}")
    # post hoc: definite-phase scale alone
    qf = lambda t, s: t[s][2] / (t[s][0] * (1 - t[s][0]))
    print("post hoc, E068: Spearman(V_frz/(f(1-f)), C1) W=10:", round(spearman([qf(q12, s) for s in seeds], [c[(s, 10)][1] for s in seeds]), 2),
          " W=0:", round(spearman([qf(q12, s) for s in seeds], [c[(s, 0)][1] for s in seeds]), 2))
    r10 = [c[(s, 10)][1] / (q12[s][2] / (c[(s, 10)][0] * (1 - c[(s, 10)][0]))) for s in seeds]
    r0 = [c[(s, 0)][1] / (q12[s][2] / (c[(s, 0)][0] * (1 - c[(s, 0)][0]))) for s in seeds]
    print("post hoc, E068: C1 / [V_frz/(p+(1-p+))]: W=10 median", round(float(np.median(r10)), 2), "quartiles", np.round(np.percentile(r10, [25, 75]), 2),
          "| W=0 median", round(float(np.median(r0)), 2), np.round(np.percentile(r0, [25, 75]), 2))
    print("E068 C4/C1 for 330: W=0", round(c[(330, 0)][2] / c[(330, 0)][1], 2), " W=10", round(c[(330, 10)][2] / c[(330, 10)][1], 2))
