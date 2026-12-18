#!/usr/bin/env python3
"""E056 (Theorist), section 4: the null values of E038 against the pattern of a slice that sits at the tilted
NV splitting. The prediction (E056_theorist.md section 4) was on file before this script read the null values.

Pattern(w; c) = { p_c(w) - (p_c1(w) + p_c2(w)) / 2 } / w, p_c(w) = <cos^2 theta * [|w_b - w| < 0.10]> over the
65536 configurations, w_b = sqrt(c^2 + 4 b^2). Off runs c1, c2 and the windows from E038_numbers.json settings.

Run: python autoresearch/reports/E056_theorist_nulltest.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402

SEEDS = list(range(309, 319))
HALF = 0.10
rng = np.random.default_rng(56)


def p_window(b2: np.ndarray, c: float, w: float) -> float:
    wb = np.sqrt(c ** 2 + b2 ** 2)
    return float(((c / wb) ** 2 * (np.abs(wb - w) < HALF)).mean())


def rank(v: np.ndarray) -> np.ndarray:
    return np.argsort(np.argsort(v)).astype(float)


if __name__ == "__main__":
    e38 = json.load(open(os.path.join(HERE, "E038_numbers.json")))
    off = {float(k): v for k, v in e38["settings"]["off"].items()}
    S = P11.S.astype(float)
    out: dict = {}
    for W in (10, 5, 0):
        print(f"\nW = {W}: seed  n   Pearson  Spearman | sum of D where pattern > 0 / < 0 (n) | largest pattern entries: window@run pattern D z")
        pool = {}
        for s in SEEDS:
            b2 = 2 * (S @ (P11.geometry(s)["J0"] / 4))
            pat, D, err, lab = [], [], [], []
            for key, v in e38[f"W{W}"]["seeds"][str(s)]["null"].items():
                w, c = map(float, key.split("@"))
                if v["D"] is None or not np.isfinite(v["D"]):
                    continue
                pat.append((p_window(b2, c, w) - 0.5 * sum(p_window(b2, cc, w) for cc in off[c])) / w)
                D.append(v["D"]); err.append(v["err"]); lab.append(key)
            pat, D = np.array(pat), np.array(D)
            pool[s] = (pat, D)
            if np.ptp(pat) < 1e-9:
                print(f"   r{s}  {len(D)}  pattern identically zero; rms D {D.std():.3f}"); continue
            pe, sp = np.corrcoef(pat, D)[0, 1], np.corrcoef(rank(pat), rank(D))[0, 1]
            o = np.argsort(-np.abs(pat))[:4]
            out[f"W{W}_r{s}"] = dict(pearson=float(pe), spearman=float(sp), n=len(D))
            print(f"   r{s}  {len(D)}  {pe:+.2f}    {sp:+.2f}   | {D[pat > 1e-4].sum():+.3f} ({int((pat > 1e-4).sum())}) / "
                  f"{D[pat < -1e-4].sum():+.3f} ({int((pat < -1e-4).sum())}) | "
                  + "  ".join(f"{lab[i]} {pat[i]:+.4f} {D[i]:+.3f}" for i in o))
        for name, grp in (("311 + 314", [311, 314]), ("311 + 314 + 318", [311, 314, 318]), ("309 310 312 315 317", [309, 310, 312, 315, 317])):
            pat = np.concatenate([pool[s][0] for s in grp]); D = np.concatenate([pool[s][1] for s in grp])
            pe = np.corrcoef(pat, D)[0, 1]
            perm = np.array([np.corrcoef(pat, rng.permutation(D))[0, 1] for _ in range(20000)])
            sl = float(np.linalg.lstsq(pat[:, None], D, rcond=None)[0][0])
            out[f"W{W}_{name}"] = dict(pearson=float(pe), p_perm=float((perm >= pe).mean()), n=len(D), slope=sl)
            print(f"   pooled {name}: n {len(D)}, Pearson {pe:+.2f}, Spearman {np.corrcoef(rank(pat), rank(D))[0, 1]:+.2f}, "
                  f"permutation p (one-sided) {(perm >= pe).mean():.3f}, slope D/pattern {sl:+.2f}")
    json.dump(out, open(os.path.join(HERE, "E056_theorist_nulltest.json"), "w"), indent=1)
