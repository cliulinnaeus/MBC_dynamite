"""Check for hamiltonian.zero_couplings (apply_zero_couplings).

1. No key → J returned unchanged (same objects).
2. zero_couplings=[(i, j)] → Jzz, Jpm zeroed in both orders; nothing else changes;
   caller's matrices are not modified.
3. BatchSimulation end-to-end (L=4): get_interaction_matrices() returns the zeroed J,
   H equals build_H on hand-zeroed J, without the key H is unchanged.
4. Observables use the new coupling: NV-P1 pair (0,2) energy ≡ 0, total energy (of the new H)
   is conserved, result file carries the zero_couplings attr.
5. Invalid pair (i == j, out of range) → ValueError.

Run: docker run --rm -v $PWD:/home/dnm gdmeyer/dynamite python tests/zero_couplings_check.py
"""
import copy
import os
import sys
import tempfile

import h5py
import numpy as np

from dynamite import config
config.initialize()
config.L = 4

sys.path.insert(0, "/home/dnm")
from dynamite_simulation import BatchSimulation, apply_zero_couplings, build_H, build_energy_ops  # noqa
from EDevolution_selectedcluster import (  # noqa
    MakeInteractionMatrices, density_conversion, place_points_M_samples,
)


def dense(H) -> np.ndarray:
    """Dense matrix of a dynamite operator, shape (2^L, 2^L)."""
    return H.to_numpy(sparse=False)


def zc_cfg(pairs) -> dict:
    return {"hamiltonian": {"type": "full_H", "zero_couplings": pairs}}


def main() -> int:
    failures = 0
    rng = np.random.default_rng(0)
    A = rng.normal(size=(4, 4))
    Jzz = A + A.T  # (4, 4)
    B = rng.normal(size=(4, 4))
    Jpm = B + B.T  # (4, 4)

    print("--- 1. no zero_couplings -> unchanged ---")
    ok = all(apply_zero_couplings(Jpm, Jzz, c) == (Jpm, Jzz) for c in
             [{}, {"hamiltonian": {"type": "full_H"}}, zc_cfg([])])
    print(f"  same objects returned: {ok}")
    if not ok: failures += 1

    for pair in [(0, 2), (2, 0), (1, 3)]:
        print(f"\n--- 2. zero_couplings=[{pair}] ---")
        Jzz_c, Jpm_c = Jzz.copy(), Jpm.copy()
        Jpm_z, Jzz_z = apply_zero_couplings(Jpm_c, Jzz_c, zc_cfg([list(pair)]))
        mask = np.zeros((4, 4), bool)
        mask[pair] = mask[pair[::-1]] = True
        ok = (np.all(Jzz_z[mask] == 0) and np.all(Jpm_z[mask] == 0)
              and np.array_equal(Jzz_z[~mask], Jzz[~mask]) and np.array_equal(Jpm_z[~mask], Jpm[~mask]))
        print(f"  pair zeroed both orders, rest unchanged: {ok}")
        if not ok: failures += 1
        ok = np.array_equal(Jzz_c, Jzz) and np.array_equal(Jpm_c, Jpm)
        print(f"  caller's Jzz/Jpm unchanged: {ok}")
        if not ok: failures += 1

    print("\n--- 3. BatchSimulation end-to-end (L=4) ---")
    cfg = {
        "physical": {"N_p1": 3, "Omega": 1.41421356, "number_density_ppm": 100, "d_min": 1.0e-9},
        "prunning": {"dimer_cutoff_ratio": 1.33, "include_single_cutoff": None,
                     "truncate_ensemble": None},
        "sampling": {"n_realizations": 1, "n_init_states": 1, "point_seed": 313,
                     "init_state_seed": 14, "use_Haar": True},
        "simulation": {"total_time": 1.0, "dt": 0.5},
        "observables": {"pairwise": True},
        "hamiltonian": {"type": "full_H", "zero_couplings": [[0, 2]]},
        "output": {"output_dir": "./results", "output_filename": "x.h5"},
    }
    Omega = cfg["physical"]["Omega"]
    sim = BatchSimulation()
    sim.build_single(cfg, realization_seed=313, init_state_seed=14, use_shell=False)
    Jpm_s, Jzz_s = sim.get_interaction_matrices()

    box = (3 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(3, box, d_min=1e-9, M=1, seed=313)[0]
    Jpm_o, Jzz_o = (m * 1e-6 for m in MakeInteractionMatrices(pts, box))
    Jzz_r = Jzz_o.copy(); Jzz_r[0, 2] = Jzz_r[2, 0] = 0.0
    Jpm_r = Jpm_o.copy(); Jpm_r[0, 2] = Jpm_r[2, 0] = 0.0
    ok = np.array_equal(Jzz_s, Jzz_r) and np.array_equal(Jpm_s, Jpm_r) and Jzz_o[0, 2] != 0
    print(f"  get_interaction_matrices() returns ZEROED J (orig Jzz[0,2]={Jzz_o[0,2]:.4f}): {ok}")
    if not ok: failures += 1

    ok = np.allclose(dense(sim._H), dense(build_H(Jpm_r, Jzz_r, Omega)), atol=1e-14)
    print(f"  sim H has bond (0,2) removed: {ok}")
    if not ok: failures += 1

    cfg_none = copy.deepcopy(cfg); del cfg_none["hamiltonian"]["zero_couplings"]
    sim0 = BatchSimulation()
    sim0.build_single(cfg_none, realization_seed=313, init_state_seed=14, use_shell=False)
    ok = np.array_equal(dense(sim0._H), dense(build_H(Jpm_o, Jzz_o, Omega)))
    print(f"  without key: sim H == original-J H: {ok}")
    if not ok: failures += 1

    print("\n--- 4. observables use the new coupling ---")
    ops, names = build_energy_ops(Omega, Jpm_s, Jzz_s, pairwise=True)
    sim.simulate_single(total_time=1.0, dt=0.5, observables=list(zip(ops, names)))
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "r.h5")
        sim.save_single(path)
        with h5py.File(path, "r") as f:
            zc = f.attrs.get("zero_couplings")
            nv = f["pairwise/NV-P1"]
            row = list(map(tuple, nv.attrs["pairs"])).index((0, 2))
            e02 = nv["ZZ"][row]  # (n_t,)
            E = f["total energy"][:]  # (n_t,)
    ok = zc is not None and np.array_equal(zc, [[0, 2]])
    print(f"  file attr zero_couplings = {zc.tolist() if zc is not None else None}: {ok}")
    if not ok: failures += 1
    ok = np.all(e02 == 0)
    print(f"  NV-P1 pair (0,2) energy = {e02}: {ok}")
    if not ok: failures += 1
    ok = np.ptp(E.real) < 1e-10
    print(f"  total energy conserved (ptp {np.ptp(E.real):.1e}): {ok}")
    if not ok: failures += 1

    print("\n--- 5. invalid pairs ---")
    for bad in [[1, 1], [0, 4]]:
        try:
            apply_zero_couplings(Jpm, Jzz, zc_cfg([bad]))
            print(f"  FAIL: {bad} did not raise"); failures += 1
        except ValueError as e:
            print(f"  {bad}: ValueError ok ({e})")

    print(f"\n{'PASS' if failures == 0 else f'FAIL ({failures})'}")
    return failures


if __name__ == "__main__":
    sys.exit(main())
