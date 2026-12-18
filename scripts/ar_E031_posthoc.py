#!/usr/bin/env python3
"""Autoresearch E031, post hoc (NOT pre-registered): why the pre-registered k_W is large, and two other nulls.

Written after the pre-registered run (scripts/ar_E031_on_off_calibrated.py, commit 2f842fb) had printed the on
values and the null spread. Reads autoresearch/reports/E031_numbers.json only.

    (a) robust k: 1.4826 x median absolute deviation of the 90 null z of that W, cut z / k_rob > 3.
    (b) additive floor: sigma_W such that the 90 null D / sqrt(err^2 + sigma_W^2) have standard deviation 1,
        cut D / sqrt(err^2 + sigma_W^2) > 3. Models the null spread as a systematic of fixed size in MHz^-1
        (the broad tilt differs between cooling runs) instead of a multiple of the bootstrap error.
    (c) raw: D above the largest |null D| of that W over all ten seeds (90 values).
Each: a seed counts if >= 2 of its 3 on values pass; false passes are counted on the null values themselves
(in-sample, so (b) is near its nominal rate by construction).
Output: autoresearch/reports/E031_posthoc.json, table on stdout.
"""

import json
import os

import numpy as np
from scipy.optimize import brentq

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP = os.path.join(REPO, "autoresearch", "reports")
SEEDS = list(range(309, 319))
NW = 3


def main() -> None:
    d = json.load(open(os.path.join(REP, "E031_numbers.json")))
    out = {}
    for W in (0, 5, 10):
        Dn, En, Don, Eon = [], [], {}, {}
        for r in SEEDS:
            q = d["per_seed"][f"W{W}_r{r}"]["H0.10"]
            D, E = np.array(q["D"]), np.array(q["D_err"])
            Dn += list(D[NW:].ravel()); En += list(E[NW:].ravel())
            Don[r] = np.array([D[j, j] for j in range(NW)]); Eon[r] = np.array([E[j, j] for j in range(NW)])
        Dn, En = np.array(Dn), np.array(En)
        zn = Dn / En
        k_rob = 1.4826 * np.median(np.abs(zn - np.median(zn)))
        sig = brentq(lambda s: (Dn / np.hypot(En, s)).std() - 1, 0.0, 1.0) if zn.std() > 1 else 0.0
        mx = np.abs(Dn).max()
        res = {"k_std": float(zn.std()), "k_rob": float(k_rob), "sigma_floor": float(sig), "max_null_D": float(mx),
               "rms_null_D": float(np.sqrt((Dn ** 2).mean())),
               "false_a": [int((zn / k_rob > 3).sum()), int((zn / k_rob < -3).sum())],
               "false_b": [int((Dn / np.hypot(En, sig) > 3).sum()), int((Dn / np.hypot(En, sig) < -3).sum())],
               "n_null": len(Dn), "seeds": {}}
        for r in SEEDS:
            za = Don[r] / Eon[r] / k_rob
            zb = Don[r] / np.hypot(Eon[r], sig)
            pc = Don[r] > mx
            res["seeds"][str(r)] = {"z_a": za.tolist(), "z_b": zb.tolist(), "above_max_null": pc.tolist(),
                                    "pass_a": int((za > 3).sum()), "pass_b": int((zb > 3).sum()), "pass_c": int(pc.sum())}
        for m in "abc":
            res[f"count_{m}"] = [r for r in SEEDS if res["seeds"][str(r)][f"pass_{m}"] >= 2]
            res[f"count_{m}_all3"] = [r for r in SEEDS if res["seeds"][str(r)][f"pass_{m}"] == 3]
        out[f"W{W}"] = res
        print(f"\nW = {W}: k std {res['k_std']:.2f}, k robust {k_rob:.2f}, floor sigma {sig:.4f} MHz^-1, "
              f"null |D| max {mx:.3f}, rms {res['rms_null_D']:.3f}")
        print(f"  false passes (> 3 / < -3) of {len(Dn)}: (a) {res['false_a']}, (b) {res['false_b']}")
        for m, name in zip("abc", ("robust k", "floor", "above max null")):
            print(f"  ({m}) {name:<15} >= 2 of 3: {res[f'count_{m}']}; all 3: {res[f'count_{m}_all3']}")
        for r in SEEDS:
            s = res["seeds"][str(r)]
            print(f"   r{r}: D on {np.round(Don[r], 3).tolist()}  z_b {np.round(s['z_b'], 1).tolist()}  z_a {np.round(s['z_a'], 1).tolist()}")
    json.dump(out, open(os.path.join(REP, "E031_posthoc.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
