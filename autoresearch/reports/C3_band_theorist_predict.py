#!/usr/bin/env python3
"""C3 with the distribution of bath configurations: where does the model put the depleted weight on the cooling
side for r311, r314, r318 at w_c = 3.0, 4.0, 5.0 MHz? Written 2026-12-17 after the r318 edge of E028 (seen at
w_c = 4.0 only) and BEFORE any per-seed D1 spectrum between 5.1 and 8 MHz was read by me (from D1 I have read,
per seed, only the +-0.10 MHz windows at 3, 4, 5 MHz, in E027).

Two distributions per seed and w_c:
  P_cfg : NV splitting w_b = sqrt(w_c^2 + 4 b^2) over the 2^16 P1 z-configurations, equal weights.
  P_pair: hole profile of the E011 pair-rate model (flip-flop pairs weighted with (J0i - J0j)^2 Jpm^2 cos-factors),
          placed at the mean splitting before and after the flip-flop.
Run: python autoresearch/reports/C3_band_theorist_predict.py     (host conda python, numpy only)
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402

QS = (0.05, 0.16, 0.50, 0.84, 0.95)
S = P11.S.astype(float)
x = 0.5 * (P11.GRID[1:] + P11.GRID[:-1])
out = {}
for seed in (311, 314, 318):
    g = P11.geometry(seed)
    J0 = g["J0"]
    order = np.argsort(-np.abs(J0))
    b = S @ (J0 / 4)
    out[str(seed)] = {"J0_sorted_abs": np.abs(J0[order]).round(3).tolist()}
    print(f"r{seed}: |J0| sorted (MHz): " + " ".join(f"{v:.2f}" for v in np.abs(J0[order])[:6]))
    for wc in (3.0, 4.0, 5.0):
        wb = np.sqrt(wc ** 2 + 4 * b ** 2)
        q_cfg = np.quantile(wb, QS)
        h = P11.hole_profile(g, wc)
        c = np.cumsum(h)
        q_pair = [float(np.interp(p, c, x)) for p in QS]
        w1 = float(np.sqrt(wc ** 2 + (J0[order[0]] / 2) ** 2))          # nearest P1 alone
        frac_below = float(h[x < w1].sum())
        out[str(seed)][f"wc{wc}"] = dict(nearest_P1_alone=w1, P_cfg_quantiles=q_cfg.tolist(), P_cfg_min=float(wb.min()),
                                         P_cfg_max=float(wb.max()), P_pair_quantiles=q_pair,
                                         P_pair_peak=float(x[np.argmax(h)]), P_pair_fraction_below_nearest=frac_below,
                                         P_pair_fraction_within_0p2_of_wc=float(h[np.abs(x - wc) <= 0.2].sum()))
        print(f"   w_c={wc}: nearest P1 alone {w1:.2f} | P_cfg 5/16/50/84/95 %: " + " ".join(f"{v:.2f}" for v in q_cfg)
              + f" (min {wb.min():.2f}, max {wb.max():.2f}) | P_pair: " + " ".join(f"{v:.2f}" for v in q_pair)
              + f", peak {x[np.argmax(h)]:.2f}, below nearest-P1 value {frac_below:.2f}, within 0.2 of w_c "
              + f"{h[np.abs(x - wc) <= 0.2].sum():.3f}")
json.dump(out, open(os.path.join(HERE, "C3_band_theorist_numbers.json"), "w"), indent=1)
