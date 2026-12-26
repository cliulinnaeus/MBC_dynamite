#!/usr/bin/env python3
"""E108 (tier A): E100's bond-exchange statistics recomputed on all 50 states per seed.

Runs scripts/ar_E100_bonds.main unchanged except for
    INITS / N_INIT   14-63 (50) instead of 14-33 (20)
    c_measured       the exchange correlator at 3.0 and 5.0 MHz from the E108 measurement (inits 34-63) joined with
                     E100's (inits 14-33), via ar_E108_bonds.measured_states
    output           autoresearch/reports/E108_e100_refresh_{n}.json (E100_numbers.json is not touched)
With --n 20 it reproduces E100_numbers.json from the same code path (check).
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E108_e100_refresh.py [--n 20|50]
"""

import argparse
import builtins
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ar_E100_bonds as bonds  # noqa: E402
import ar_E108_bonds as tbl  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=50, help="states per seed: 20 (E100's) or 50")
    n = ap.parse_args().n
    bonds.N_INIT = n
    bonds.INITS = list(range(14, 14 + n))
    cache = {}

    def c_measured(W: int, wc: float) -> np.ndarray:
        job = f"cool1_L17_W{W}_Oc{bonds.OC[wc]}"
        if job not in cache:
            cache[job] = tbl.measured_states(job, wc)["pm"]                    # (seed, 50, 120)
        c = cache[job][:, :n]
        assert np.isfinite(c).all(), f"{job}: exchange correlator missing for some of the first {n} states"
        return c

    bonds.c_measured = c_measured
    out_name = f"E108_e100_refresh_{n}.json"

    def redirect_open(path, *a, **k):
        if str(path).endswith("E100_numbers.json"):
            path = os.path.join(os.path.dirname(path), out_name)
        return builtins.open(path, *a, **k)

    bonds.open = redirect_open                                               # main() writes through this
    bonds.main()
    print(f"wrote autoresearch/reports/{out_name}")


if __name__ == "__main__":
    main()
