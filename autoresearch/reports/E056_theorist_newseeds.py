#!/usr/bin/env python3
"""E056 (Theorist): F(0.5) and the largest NV-P1 coupling for seeds 319-458 (couplings only), to find seeds in
which the two candidate sorters disagree: a large coupling (J/2 > 2 MHz) with F(0.5) >= 0.10, or all couplings
small with a low F. No result data is read.

Run: python autoresearch/reports/E056_theorist_newseeds.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402

if __name__ == "__main__":
    S = P11.S.astype(float)
    rows = []
    for s in range(309, 459):
        J = np.abs(P11.geometry(s)["J0"]) / 2
        b2 = np.abs(2 * (S @ (P11.geometry(s)["J0"] / 4)))
        rows.append((s, float(J.max()), float(np.sort(J)[-2]), float((b2 < 0.5).mean()), float(np.sqrt((b2 ** 2).mean()))))
    a = np.array(rows)
    F, Jm = a[:, 3], a[:, 1]
    print(f"150 seeds: F(0.5) >= 0.20 in {int((F >= 0.20).sum())}, 0.05 to 0.20 in {int(((F >= 0.05) & (F < 0.20)).sum())}, "
          f"< 0.05 in {int((F < 0.05).sum())}; largest J/2 < 2 MHz in {int((Jm < 2).sum())}")
    print(f"agree (J/2 < 2 and F >= 0.10, or J/2 >= 2 and F < 0.10): {int((((Jm < 2) & (F >= 0.10)) | ((Jm >= 2) & (F < 0.10))).sum())} of 150")
    print("\nlarge coupling but F(0.5) >= 0.10 (seed, J/2 largest, second, F, rms 2b):")
    for r in sorted((r for r in rows if r[1] >= 2 and r[3] >= 0.10), key=lambda r: -r[3]):
        print(f"   r{r[0]}  {r[1]:6.2f} {r[2]:6.2f}  {r[3]:.3f}  {r[4]:.2f}")
    print("\nall couplings small (J/2 < 2) but F(0.5) < 0.10:")
    for r in sorted((r for r in rows if r[1] < 2 and r[3] < 0.10), key=lambda r: r[3]):
        print(f"   r{r[0]}  {r[1]:6.2f} {r[2]:6.2f}  {r[3]:.3f}  {r[4]:.2f}")
    json.dump(dict(columns=["seed", "J_max_half", "J_second_half", "F05", "rms_2b"], rows=rows),
              open(os.path.join(HERE, "E056_theorist_newseeds.json"), "w"), indent=1)
