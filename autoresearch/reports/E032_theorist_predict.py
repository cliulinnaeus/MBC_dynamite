#!/usr/bin/env python3
"""E032 (Theorist): echo at t = T at L = 17 as a function of the history of reset outcomes, stored-comb picture.

Model (classical label, illustration, numpy only):
  each bath label is "slow" with probability q, else "fast".
  fast label : outcome probability P+ every cycle, no sharp signal at t = T.
  slow label : carries a phase phi; outcome probability at the end of a cycle p+ = P+ (1 - cos phi), p- = 1 - p+;
               sharp NV signal at the end of a cycle  -Z cos phi;  between two consecutive cycles the phase is kept
               with probability r and redrawn (uniform) otherwise.
  s(history) = base + E[signal * prod_k p_{sigma_k}] / E[prod_k p_{sigma_k}]       (posterior mean, products of weights)
Inputs per seed: P+ (mean Born probability) and the cycle-1 level `base`, both from E029. q, r, Z are fitted to the
six numbers of E029 (cycle 2: +, -; fresh cycle 3: ++, +-, -+, --; first sign = older reset). Everything for three
or more resets is a prediction. Written before any chain with 4 or more cycles was sorted by history and without
reading reports/E030_*.
Run: OMP_NUM_THREADS=4 python autoresearch/reports/E032_theorist_predict.py
"""
import itertools
import json
import os

import numpy as np

PHI = (np.arange(4096) + 0.5) * 2 * np.pi / 4096
C = np.cos(PHI)
DATA = {  # kHz, E029 (blocks averaged); order of history: oldest reset first
    "r312": dict(Pp=0.14, base=-2.3, one={"+": 40.0, "-": -9.6},
                 two={"++": 68.5, "+-": 27.0, "-+": 44.5, "--": -16.0}),
    "r313": dict(Pp=0.46, base=0.5, one={"+": 291.5, "-": -260.5},
                 two={"++": 488.5, "+-": 9.0, "-+": 57.5, "--": -451.0}),
}


def model(hist: str, Pp: float, q: float, r: float) -> tuple[float, float]:
    """Returns (N / Z, D): numerator per unit Z and probability of the history. hist: oldest reset first."""
    m = len(hist)
    f = [Pp * (1 - C) if h == "+" else 1 - Pp * (1 - C) for h in hist]        # outcome factors, cycles 1..m
    N = D = 0.0
    for keep in itertools.product([True, False], repeat=m):                   # keep[k]: phase kept between cycle k+1 and k+2
        w = np.prod([r if k else 1 - r for k in keep])
        blocks, cur = [], [0]
        for k in range(m):
            if keep[k]:
                cur.append(k + 1)
            else:
                blocks.append(cur); cur = [k + 1]
        blocks.append(cur)
        num = den = 1.0
        for bl in blocks:
            g = np.ones_like(C)
            for cyc in bl:
                if cyc < m:
                    g = g * f[cyc]
            den *= g.mean()
            num *= (g * (-C)).mean() if m in bl else g.mean()
        N += w * num; D += w * den
    pf = np.prod([Pp if h == "+" else 1 - Pp for h in hist])
    return q * N, q * D + (1 - q) * pf


def fit(d: dict) -> tuple[float, float, float, float]:
    keys = [("+",), ("-",)] + [tuple(k) for k in d["two"]]
    y = np.array([d["one"]["+"], d["one"]["-"]] + list(d["two"].values())) - d["base"]
    best = (np.inf, 0, 0, 0)
    for q in np.arange(0.02, 1.001, 0.01):
        for r in np.arange(0.30, 1.001, 0.01):
            x = np.array([(lambda nd: nd[0] / nd[1])(model("".join(k), d["Pp"], q, r)) for k in keys])
            Z = float(x @ y / (x @ x))
            chi = float(((Z * x - y) ** 2).sum())
            if chi < best[0]:
                best = (chi, q, r, Z)
    return best


out = {}
for seed, d in DATA.items():
    chi, q, r, Z = fit(d)
    s = lambda h: d["base"] + Z * (lambda nd: nd[0] / nd[1])(model(h, d["Pp"], q, r))
    P = lambda h: model(h, d["Pp"], q, r)[1]
    res = dict(q=q, r=r, Z=Z, rms_fit=float(np.sqrt(chi / 6)), Pp=d["Pp"], base=d["base"])
    print(f"{seed}: q = {q:.2f}, r = {r:.2f}, Z = {Z:.0f} kHz, rms of the fit {np.sqrt(chi / 6):.1f} kHz")
    print("   fitted:   " + "  ".join(f"{h}: {s(h):+.0f} ({v:+.0f})" for h, v in list(d['one'].items()) + list(d['two'].items())))
    for m in (3, 4):
        hs = ["".join(h) for h in itertools.product("+-", repeat=m)]
        res[f"m{m}"] = {h: dict(s=s(h), P=P(h)) for h in hs}
        print(f"   {m} resets: " + "  ".join(f"{h}: {s(h):+.0f}" for h in hs))
        print(f"      probabilities: " + "  ".join(f"{h}: {P(h):.3f}" for h in hs)
              + f" | Born-weighted mean - base: {sum((s(h) - d['base']) * P(h) for h in hs):+.2e}")
    res["all_plus"] = [s("+" * m) for m in range(1, 11)]
    res["all_minus"] = [s("-" * m) for m in range(1, 11)]
    res["P_all_plus"] = [P("+" * m) for m in range(1, 11)]
    print("   all + , m = 1..10: " + " ".join(f"{v:+.0f}" for v in res["all_plus"]))
    print("   all - , m = 1..10: " + " ".join(f"{v:+.0f}" for v in res["all_minus"]))
    # sensitivity: r lower and higher by 0.1 at fixed q, Z
    for dr in (-0.1, 0.1):
        rr = min(1.0, r + dr)
        ss = lambda h: d["base"] + Z * (lambda nd: nd[0] / nd[1])(model(h, d["Pp"], q, rr))
        res[f"all_plus_r{rr:.2f}"] = [ss("+" * m) for m in range(1, 11)]
        print(f"   all + with r = {rr:.2f}: " + " ".join(f"{v:+.0f}" for v in res[f"all_plus_r{rr:.2f}"]))
    out[seed] = res
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "E032_theorist_numbers.json"), "w"), indent=1)
