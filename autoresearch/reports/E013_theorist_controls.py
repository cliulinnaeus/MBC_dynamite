"""E013 (Theorist): the E010 statistic at the centres of the amended sweep prediction, on the EXISTING 4.0 MHz data.

These are the "not burnt here" controls (centres 3.0, 5.0, r314 and r318 positions) and the 4.0 MHz reference at
centre 4.00. Existing dynamite output only; statistic imported unchanged from E010_theorist_holes.py.

Usage:  MPLBACKEND=Agg ~/anaconda3/envs/py312/bin/python autoresearch/reports/E013_theorist_controls.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import E010_theorist_holes as E  # noqa: E402

WEAK = [309, 310, 312, 315, 317]
CENTRES = {**{r: [3.0, 4.0, 5.0] for r in WEAK}, 314: [3.0, 3.71, 4.0, 4.57, 4.70, 5.0, 5.47],
           311: [3.0, 4.0, 5.0], 318: [3.0, 4.0, 5.0, 6.85, 7.35, 7.95], 313: [3.0, 4.0, 5.0], 316: [3.0, 4.0, 5.0]}


def verdict(D: float, sig: float, p75: float, p90: float) -> str:
    """Verdict classes of E010, unchanged."""
    if sig > 0.1:
        return "unmeasurable"
    if D >= 0.05 and D >= 3 * sig and D > p90:
        return "dip"
    if D < 2 * sig or D < p75:
        return "absent"
    return "inconclusive"


if __name__ == "__main__":
    rows = []
    for W in E.WS:
        C, tau = E.load(W)
        for r, cs in CENTRES.items():
            s0, s1 = E.spectra(C[r], tau, -1)                       # cooling side; each (n_init, n_om)
            for c in cs:
                D, sig = E.depth(s0, s1, c, boot=400)
                Dc = np.array([E.depth(s0, s1, x)[0] for x in np.arange(2.0, 11.01, 0.5) if abs(x - c) >= 1.2])
                p75, p90 = np.percentile(Dc, [75, 90])
                rows.append(dict(seed=r, W=W, centre=c, D=D, sigma=sig, ctrl_p75=float(p75), ctrl_p90=float(p90),
                                 verdict=verdict(D, sig, p75, p90)))
    json.dump(rows, open(os.path.join(E.REPO, "autoresearch/reports/E013_theorist_controls.json"), "w"), indent=1)
    for r, cs in CENTRES.items():
        for c in cs:
            x = [q for q in rows if q["seed"] == r and q["centre"] == c]
            print(f"r{r} centre {c:5.2f}: " + "   ".join(f"W{q['W']:<2} {q['D']:+.3f}±{q['sigma']:.3f} {q['verdict'][:5]}" for q in x))
