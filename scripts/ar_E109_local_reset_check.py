#!/usr/bin/env python3
"""E109 R2 (tier A, Docker): does each local probe start from its waited state?

For the L = 9 local runs (r309-310 x i14-15, W = 10), with dynamite, no time evolution:
  a. load final_state/local_hrf_wait{tw}_L9_W10/r{r}_i{i}.psi and measure E_P1 = <H_P1P1> + <H_onsite>;
     compare with the wait's last recorded point (validates the couplings and fields rebuilt here);
  b. apply the projector of the probe's recorded reset outcome, P = (1 + s sigma^x_0)/2 (s = +1 for '+X', -1 for
     '-X'), normalise, and measure E_P1 again; compare with the probe's first point. The flip of the NV to the
     target state that follows the measurement acts on the NV only and does not change E_P1.
Couplings and fields are rebuilt as BatchSimulation does: place_points_M_samples(N_p1, box, M = 1,
seed = realization seed) (run_single_job runs one realization per pair), MakeInteractionMatrices x 1e-6, generate_onsite_disorders(realization_seed, W, N_p1).
Run inside the dynamite image from the repo root:
    docker run --rm -v $PWD:/home/dnm -w /home/dnm gdmeyer/dynamite python scripts/ar_E109_local_reset_check.py
"""

import os
import sys
from itertools import combinations

import h5py
import numpy as np
from dynamite import config
from dynamite.operators import op_sum, sigmax, sigmay, sigmaz
from dynamite.states import State

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from dynamite_simulation import (MakeInteractionMatrices, density_conversion, generate_onsite_disorders,
                                 place_points_M_samples)

L, N_P1, W, SEEDS, INITS = 9, 8, 10.0, [309, 310], [14, 15]
WAITS = ["0.391", "50"]


def p1_energy_op(Jzz: np.ndarray, Jpm: np.ndarray, h: np.ndarray):
    """H_P1P1 + H_onsite, term for term as dynamite_simulation.build_energy_ops."""
    terms = [Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4 for i, j in combinations(range(1, L), 2)]
    terms += [Jpm[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2 for i, j in combinations(range(1, L), 2)]
    terms += [h[i - 1] * sigmaz(i) / 2 for i in range(1, L)]
    op = op_sum(terms)
    op.L = L
    return op


def main() -> None:
    config.L = L
    box = (N_P1 / (100 * density_conversion)) ** (1 / 3)
    da, db = 0.0, 0.0
    for k, r in enumerate(SEEDS):
        pts = place_points_M_samples(N_P1, box, d_min=1e-9, M=1, seed=r)[0]   # one realization per pair
        Jpm, Jzz = MakeInteractionMatrices(pts, box)
        H = p1_energy_op(Jzz * 1e-6, Jpm * 1e-6, generate_onsite_disorders(seed=r, W=W, n_p1=N_P1))
        sx0 = sigmax(0)
        sx0.L = L
        for i in INITS:
            for tw in WAITS:
                psi = State.from_file(f"final_state/local_hrf_wait{tw}_L9_W10/r{r}_i{i}.psi")
                with h5py.File(f"results/local_hrf_wait{tw}_L9_W10/r{r}_i{i}.h5", "r") as f:
                    e_wait = f["P1-P1 energy"][-1] + f["P1 onsite energy"][-1]
                da = max(da, abs(H.expectation(psi).real - e_wait))
                for sg in "pm":
                    with h5py.File(f"results/local_hrf_detect_t{tw}_L9_W10_reset{sg}X/r{r}_i{i}.h5", "r") as f:
                        out = f.attrs["reset_outcome"]
                        out = out.decode() if isinstance(out, bytes) else str(out)
                        e_probe = f["P1-P1 energy"][0] + f["P1 onsite energy"][0]
                    s = 1.0 if out == "+X" else -1.0
                    phi = (psi + s * (sx0 * psi)) * 0.5
                    phi.normalize()
                    e_proj = H.expectation(phi).real
                    db = max(db, abs(e_proj - e_probe))
                    if r == 309 and i == 14:
                        print(f"t_w {tw:>5} reset{sg}X outcome {out}: E_P1 wait end {e_wait:+.6f}, "
                              f"projected {e_proj:+.6f}, probe t=0 {e_probe:+.6f}")
    print(f"a. max |<H_P1>(loaded wait state) - wait last point| = {da:.2e}  {'PASS' if da < 1e-9 else 'FAIL'}")
    print(f"b. max |<H_P1>(projected) - probe first point|       = {db:.2e}  {'PASS' if db < 1e-9 else 'FAIL'}")


if __name__ == "__main__":
    main()
