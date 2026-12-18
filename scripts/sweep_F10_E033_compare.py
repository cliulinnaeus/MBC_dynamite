#!/usr/bin/env python3
"""F10 step e: the blind edge scan (F10_E033_numbers.json, committed dc288b3 before the prediction was opened) against
C3_band_theorist.md. For each predicted edge position p (MHz) the largest z of the step over centres within p +- 0.15
(tolerance of the prediction) is read from the committed scan, with its step and error. Also the largest z in
[-8.5, -6.5] for r318 (the 'no edge anywhere' line). Output: autoresearch/reports/F10_E033_compare.md.
"""
import json
import os

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(REPO, "autoresearch", "reports", "F10_E033_numbers.json")))
SCAN = np.array(D["scan"])
NV = {318: {3.0: 6.92, 4.0: 7.41, 5.0: 8.00}, 311: {3.0: 4.43, 4.0: 5.16, 5.0: 5.97}, 314: {3.0: 4.41, 4.0: 5.14, 5.0: 5.95}}


def best(W: int, r: int, run: float, lo: float, hi: float) -> tuple:
    v = D["results"][f"W{W}_r{r}_c{run}"]
    z, st, er = (np.array(v[k]) for k in ("scan_z", "scan_step", "scan_err"))
    m = (SCAN >= lo - 1e-9) & (SCAN <= hi + 1e-9)
    j = np.where(m)[0][int(np.argmax(np.where(er[m] < 0.1, z[m], -np.inf)))]
    return float(SCAN[j]), float(st[j]), float(er[j]), float(z[j])


L = ["# F10 step e: E033 / C3_band prediction against the blind edge scan", "",
     "Scan committed as dc288b3 before `C3_band_theorist.md` was opened. Values: largest z within ±0.15 MHz of the "
     "position, as (centre, step ± err, z).", "",
     "| Seed | W | Run | NV-tied position | at NV-tied ±0.15 | bath position 7.35 ±0.15 | largest z in [−8.5, −6.5] |",
     "|---|---|---|---|---|---|---|"]
for r in (318, 311, 314):
    for W in (0, 5, 10):
        for run in (3.0, 4.0, 5.0):
            p = NV[r][run]
            a = best(W, r, run, -p - 0.15, -p + 0.15)
            cells = [f"r{r}", str(W), str(run), f"−{p:.2f}", f"{a[0]:+.2f}, {a[1]:+.3f} ± {a[2]:.3f}, {a[3]:+.1f}"]
            if r == 318:
                b = best(W, r, run, -7.50, -7.20)
                c = best(W, r, run, -8.5, -6.5)
                cells += [f"{b[0]:+.2f}, {b[1]:+.3f} ± {b[2]:.3f}, {b[3]:+.1f}", f"{c[0]:+.2f}, {c[1]:+.3f}, {c[3]:+.1f}"]
            else:
                cells += ["", ""]
            L.append("| " + " | ".join(cells) + " |")
txt = "\n".join(L)
open(os.path.join(REPO, "autoresearch", "reports", "F10_E033_compare.md"), "w").write(txt)
print(txt)
