#!/usr/bin/env python3
"""E100 (tier A): measure the P1-P1 exchange correlator on saved cycle-1 states, dynamite, no time evolution.

    c_ij = <psi| (sigma_x^i sigma_x^j + sigma_y^i sigma_y^j) / 2 |psi>     for every P1 pair 1 <= i < j <= 16

States: final_state/<job>/r{seed}_i{init}.psi (L = 17, NV = site 0, full space), written at the end of cycle 1
(t = 200 us). Run inside the dynamite Docker image from the repo root:

    docker run --rm -v $PWD:/home/dnm -w /home/dnm gdmeyer/dynamite \
        python scripts/ar_E100_measure_cij.py --jobs cool1_L17_W0_Oc2.121 ... --n-init 50

Output: notebooks/analysis/master_data_analysis/cache/e100_cij_<job>.npz with
    c      (n_seeds, n_init, 120)  float  per-state c_ij
    seeds  (n_seeds,), inits (n_init,), pairs (120, 2), seconds (per-state wall time)
"""

import argparse
import os
import time

import numpy as np
from dynamite import config
from dynamite.operators import sigmax, sigmay
from dynamite.states import State

L = 17
SEEDS = list(range(309, 319))
PAIRS = [(i, j) for i in range(1, L) for j in range(i + 1, L)]  # 120 P1-P1 pairs, same order as the h5 attrs
OUT = "notebooks/analysis/master_data_analysis/cache"


def build_ops() -> list:
    """One dynamite operator per P1 pair: (sx_i sx_j + sy_i sy_j)/2, full space, L = 17."""
    ops = []
    for i, j in PAIRS:
        op = (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
        op.L = L
        ops.append(op)
    return ops


def measure(job: str, n_init: int, ops: list, seeds: list[int], tag: str) -> None:
    inits = list(range(14, 14 + n_init))
    c = np.full((len(seeds), n_init, len(PAIRS)), np.nan)  # (seed, init, pair)
    secs = []
    for a, r in enumerate(seeds):
        for b, k in enumerate(inits):
            t0 = time.time()
            psi = State.from_file(f"final_state/{job}/r{r}_i{k}.psi")
            for p, op in enumerate(ops):
                c[a, b, p] = op.expectation(psi).real
            secs.append(time.time() - t0)
        print(f"{job} seed {r}: {np.mean(secs[-n_init:]):.2f} s/state", flush=True)
    os.makedirs(OUT, exist_ok=True)
    np.savez(f"{OUT}/e100_cij_{job}{tag}.npz", c=c, seeds=np.array(seeds), inits=np.array(inits),
             pairs=np.array(PAIRS), seconds=np.array(secs))
    print(f"wrote {OUT}/e100_cij_{job}{tag}.npz, total {sum(secs):.0f} s", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", nargs="+", required=True)
    ap.add_argument("--n-init", type=int, default=50)
    ap.add_argument("--seeds", type=int, nargs="+", default=SEEDS)
    ap.add_argument("--tag", default="", help="suffix of the output file (for split runs)")
    ap.add_argument("--time-one", action="store_true", help="time one state and exit")
    args = ap.parse_args()
    config.L = L
    ops = build_ops()
    if args.time_one:
        t0 = time.time()
        psi = State.from_file(f"final_state/{args.jobs[0]}/r309_i14.psi")
        t1 = time.time()
        v = [op.expectation(psi).real for op in ops]
        t2 = time.time()
        print(f"load {t1 - t0:.2f} s, 120 bonds {t2 - t1:.2f} s; norm check {psi.norm():.12f}; "
              f"max |c| {np.max(np.abs(v)):.4f}")
        return
    for job in args.jobs:
        measure(job, args.n_init, ops, args.seeds, args.tag)


if __name__ == "__main__":
    main()
