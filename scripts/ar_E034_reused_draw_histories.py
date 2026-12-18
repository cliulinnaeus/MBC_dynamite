#!/usr/bin/env python3
"""Autoresearch E034, the part existing data can answer: which reset-outcome histories exist when the reset
draw is reused (N6), and how far their frequencies are from the Born weights.

Why only this part: the cool_cycle chains (cycles 2-15, ../MBC_dynamite_gpu/results/cool_cycle*_W10_Omega2.828)
store the NV energy averaged over the 50 initial states of each realization (attribute batched_init_states), so
no per-trajectory outcome or s(T) can be rebuilt for cycles 4 and 5. Per-trajectory data exist only in traj_conv
(cycles 1-3, r312/r313), used here; outcomes rebuilt exactly as in scripts/ar_E029_echo_by_reset_outcome.py.

Cycle 3 with the reused draw (offset 0, the same uniform u as cycle 2) against cycle 3 with a fresh draw
(offset 30000), block 1 (inits 14-513):
    observed fraction of each history (s2, s3),
    Born fraction = mean over trajectories of 1[s2 observed] * P(s3 | that trajectory), P from prob_X of reset 3.
Output: autoresearch/reports/E034_numbers.json, table on stdout.
"""

import json
import os
import sys

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from ar_E029_echo_by_reset_outcome import H_X, read_block  # noqa: E402


def main() -> None:
    out = {}
    for seed in (312, 313):
        E1, _ = read_block("cycle1", "", seed)
        E2, _ = read_block("cycle2", "", seed)
        inits = sorted(E1)
        assert sorted(E2) == inits and len(inits) == 500
        p2 = np.clip((1 + np.array([E1[i][-1] for i in inits]) / H_X) / 2, 0, 1)
        p3 = np.clip((1 + np.array([E2[i][-1] for i in inits]) / H_X) / 2, 0, 1)
        u2 = np.array([np.random.default_rng(i).random() for i in inits])
        u3f = np.array([np.random.default_rng(i + 30000).random() for i in inits])
        s2 = u2 < p2
        row = {"p2_mean": float(p2.mean()), "p2_sd": float(p2.std()),
               "p3_mean_given_s2": {"+": float(p3[s2].mean()), "-": float(p3[~s2].mean())},
               "p3_sd_given_s2": {"+": float(p3[s2].std()), "-": float(p3[~s2].std())}}
        for lab, u3 in (("reused", u2), ("fresh", u3f)):
            s3 = u3 < p3
            h = {}
            for a in (True, False):
                for b in (True, False):
                    m = s2 == a
                    obs = float(((s2 == a) & (s3 == b)).mean())
                    born = float((m * (p3 if b else 1 - p3)).mean())
                    h[("+" if a else "-") + ("+" if b else "-")] = {"observed": obs, "n": int(((s2 == a) & (s3 == b)).sum()),
                                                                   "born": born}
            row[lab] = h
        out[f"r{seed}"] = row
        print(f"\nr{seed}: prob_X reset 2 {row['p2_mean']:.4f} (sd {row['p2_sd']:.4f}); reset 3 given s2 = +: "
              f"{row['p3_mean_given_s2']['+']:.4f} (sd {row['p3_sd_given_s2']['+']:.4f}), given -: "
              f"{row['p3_mean_given_s2']['-']:.4f} (sd {row['p3_sd_given_s2']['-']:.4f})")
        for lab in ("reused", "fresh"):
            print(f"  {lab:<6} " + "  ".join(f"({k[0]},{k[1]}): n {v['n']:3d}, obs {v['observed']:.3f}, Born {v['born']:.3f}"
                                             for k, v in row[lab].items()))
    with open(os.path.join(REPO, "autoresearch", "reports", "E034_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
