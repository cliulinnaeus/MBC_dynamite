#!/usr/bin/env python3
"""E108 (tier A): bond observables on saved cycle-1 states, dynamite, no time evolution.

For every saved state final_state/<job>/r{seed}_i{init}.psi (L = 17, NV = site 0, written at the end of
cycle 1, t = 200 us) measure

    zz[p]   = <sigma_z^i sigma_z^j>                         for the 120 P1 pairs (i < j), h5 attr order
    pm[p]   = <(sigma_x^i sigma_x^j + sigma_y^i sigma_y^j)/2>   same pairs (skipped with --no-pm)
    nvzz[j] = <sigma_z^0 sigma_z^j>                         j = 1..16
    z[j]    = <sigma_z^j>                                   j = 1..16

Bond energies follow exactly as dynamite_simulation.build_energy_ops defines them:
    ZZ pair = Jzz[i,j]/4 * zz,  pm pair = Jpm[i,j] * pm,  NV-P1 pair = Jzz[0,j]/4 * nvzz,  onsite = omega_j/2 * z.

Run inside the dynamite Docker image from the repo root:

    docker run --rm -v $PWD:/home/dnm -w /home/dnm gdmeyer/dynamite \
        python scripts/ar_E108_measure_bonds.py --jobs cool1_L17_W0_Oc2.475 --seeds 309 310 --tag _a

Output: notebooks/analysis/master_data_analysis/cache/e108/<job><tag>.npz with
    zz (n_seeds, n_init, 120), pm (same, absent with --no-pm), nvzz (n_seeds, n_init, 16), z (same),
    seeds, inits, pairs (120, 2), seconds (per-state wall time)
"""

import argparse
import os
import time

import numpy as np
from dynamite import config
from dynamite.operators import sigmax, sigmay, sigmaz
from dynamite.states import State

L = 17
SEEDS = list(range(309, 319))
PAIRS = [(i, j) for i in range(1, L) for j in range(i + 1, L)]  # 120 P1-P1 pairs, h5 attr order
OUT = "notebooks/analysis/master_data_analysis/cache/e108"


def build_ops(with_pm: bool, shell: bool = False) -> dict:
    """Dynamite operators, full space, L = 17. Returns {name: list of operators}.
    shell=True: matrix-free operators (no stored matrices, ~10x less memory per process)."""
    ops = {
        "zz": [sigmaz(i) * sigmaz(j) for i, j in PAIRS],
        "nvzz": [sigmaz(0) * sigmaz(j) for j in range(1, L)],
        "z": [sigmaz(j) for j in range(1, L)],
    }
    if with_pm:
        ops["pm"] = [(sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2 for i, j in PAIRS]
    for lst in ops.values():
        for op in lst:
            op.L = L
            op.shell = shell
    return ops


def measure_state(psi: State, ops: dict) -> dict:
    """Expectation values of every operator list on one state; real parts."""
    return {k: np.array([op.expectation(psi).real for op in lst]) for k, lst in ops.items()}


def measure(job: str, inits: list[int], ops: dict, seeds: list[int], tag: str) -> None:
    out = {k: np.full((len(seeds), len(inits), len(v)), np.nan) for k, v in ops.items()}  # (seed, init, n)
    secs = []
    for a, r in enumerate(seeds):
        for b, k in enumerate(inits):
            t0 = time.time()
            psi = State.from_file(f"final_state/{job}/r{r}_i{k}.psi")
            for name, vals in measure_state(psi, ops).items():
                out[name][a, b] = vals
            secs.append(time.time() - t0)
        print(f"{job} seed {r}: {np.mean(secs[-len(inits):]):.2f} s/state", flush=True)
    os.makedirs(OUT, exist_ok=True)
    np.savez(f"{OUT}/{job}{tag}.npz", seeds=np.array(seeds), inits=np.array(inits),
             pairs=np.array(PAIRS), seconds=np.array(secs), **out)
    print(f"wrote {OUT}/{job}{tag}.npz, total {sum(secs):.0f} s", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", nargs="+", required=True)
    ap.add_argument("--init0", type=int, default=14)
    ap.add_argument("--n-init", type=int, default=20)
    ap.add_argument("--seeds", type=int, nargs="+", default=SEEDS)
    ap.add_argument("--tag", default="", help="suffix of the output file (for split runs)")
    ap.add_argument("--no-pm", action="store_true", help="skip the exchange correlator (exists from E100)")
    ap.add_argument("--shell", action="store_true", help="matrix-free operators (low memory)")
    ap.add_argument("--time-one", action="store_true", help="time one state and exit")
    args = ap.parse_args()
    config.L = L
    ops = build_ops(with_pm=not args.no_pm, shell=args.shell)
    inits = list(range(args.init0, args.init0 + args.n_init))
    if args.time_one:
        t0 = time.time()
        psi = State.from_file(f"final_state/{args.jobs[0]}/r309_i14.psi")
        t1 = time.time()
        res = {}
        for name, lst in ops.items():
            ta = time.time()
            res[name] = np.array([op.expectation(psi).real for op in lst])
            print(f"{name}: {len(lst)} ops {time.time() - ta:.2f} s", flush=True)
        print(f"load {t1 - t0:.2f} s, total {time.time() - t0:.2f} s; norm {psi.norm():.12f}")
        os.makedirs(OUT, exist_ok=True)
        np.savez(f"{OUT}/timeone_{args.jobs[0]}{args.tag}.npz", **res)
        return
    for job in args.jobs:
        measure(job, inits, ops, args.seeds, args.tag)


if __name__ == "__main__":
    main()
