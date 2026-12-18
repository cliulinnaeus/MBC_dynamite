#!/usr/bin/env python3
"""E027 add-on: does the broad (off-resonance) odd part rank with the spread of the NV dressed-state weight
cos(theta) = w_c / w_b over bath configurations? Post hoc correlate, numbers from E027_theorist_numbers.json.
Run: python autoresearch/reports/E027_theorist_varcos.py   (host conda python)"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402

d = json.load(open(os.path.join(HERE, "E027_theorist_numbers.json")))
rank = lambda v: np.argsort(np.argsort(v))
S = P11.S.astype(float)
res = {}
for wc in (3.0, 4.0, 5.0):
    sd = []
    for s in range(309, 319):
        b = S @ (P11.geometry(s)["J0"] / 4)                    # (65536,)
        sd.append(float(np.std(wc / np.sqrt(wc ** 2 + 4 * b ** 2))))
    res[f"std_cos_theta_wc{wc}"] = sd
sd4 = res["std_cos_theta_wc4.0"]
print("std cos(theta) at 4.0:", " ".join(f"{v:.3f}" for v in sd4))
for W in (0, 5, 10):
    off = np.array(d[f"W{W}_per_seed"]["off_res"])
    res[f"W{W}_spearman_off_vs_std_cos"] = float(np.corrcoef(rank(off), rank(sd4))[0, 1])
    print(f"W={W}: off-resonance odd part", " ".join(f"{v:+.3f}" for v in off), "| spearman with std cos(theta):",
          f"{res[f'W{W}_spearman_off_vs_std_cos']:+.2f}")
json.dump(res, open(os.path.join(HERE, "E027_theorist_varcos.json"), "w"), indent=1)
