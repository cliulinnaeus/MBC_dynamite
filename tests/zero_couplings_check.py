"""Check for hamiltonian.zero_couplings (build_H zero_couplings argument).

1. No key / None → H bit-identical to the unmodified build_H.
2. zero_couplings=[(0, 2)] → H equals build_H on hand-zeroed J (Jzz, Jpm, both orders).
3. Caller's Jpm/Jzz are not modified (observables keep original couplings).
4. BatchSimulation end-to-end (L=4): H has the bond removed, get_interaction_matrices()
   still returns the original J, and the result file carries the zero_couplings attr.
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
from dynamite_simulation import BatchSimulation, build_H, _resolve_zero_couplings  # noqa
from EDevolution_selectedcluster import MakeInteractionMatrices, place_points_M_samples  # noqa


def dense(H) -> np.ndarray:
    """Dense matrix of a dynamite operator, shape (2^L, 2^L)."""
    return H.to_numpy(sparse=False)


def main() -> int:
    failures = 0
    rng = np.random.default_rng(0)
    A = rng.normal(size=(4, 4))
    Jzz = A + A.T  # (4, 4)
    B = rng.normal(size=(4, 4))
    Jpm = B + B.T  # (4, 4)
    Omega = 1.3

    print("--- 1. no zero_couplings -> unchanged ---")
    H0 = dense(build_H(Jpm, Jzz, Omega))
    H1 = dense(build_H(Jpm, Jzz, Omega, zero_couplings=None))
    ok = np.array_equal(H0, H1) and _resolve_zero_couplings({}) is None \
        and _resolve_zero_couplings({"hamiltonian": {"type": "full_H"}}) is None
    print(f"  bit-identical: {ok}")
    if not ok: failures += 1

    for pair in [(0, 2), (2, 0), (1, 3)]:
        print(f"\n--- 2. zero_couplings=[{pair}] == hand-zeroed J ---")
        Jzz_c, Jpm_c = Jzz.copy(), Jpm.copy()
        i, j = pair
        Jzz_ref, Jpm_ref = Jzz.copy(), Jpm.copy()
        Jzz_ref[i, j] = Jzz_ref[j, i] = 0.0
        Jpm_ref[i, j] = Jpm_ref[j, i] = 0.0
        Hz = dense(build_H(Jpm_c, Jzz_c, Omega, zero_couplings=[pair]))
        Href = dense(build_H(Jpm_ref, Jzz_ref, Omega))
        ok = np.allclose(Hz, Href, atol=1e-14) and not np.allclose(Hz, H0)
        print(f"  matches hand-zeroed, differs from original: {ok}")
        if not ok: failures += 1

        print("--- 3. caller's matrices untouched ---")
        ok = np.array_equal(Jzz_c, Jzz) and np.array_equal(Jpm_c, Jpm)
        print(f"  Jzz/Jpm unchanged: {ok}")
        if not ok: failures += 1

    print("\n--- 4. BatchSimulation end-to-end (L=4) ---")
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
    sim = BatchSimulation()
    sim.build_single(cfg, realization_seed=313, init_state_seed=14, use_shell=False)
    Jpm_s, Jzz_s = sim.get_interaction_matrices()

    from EDevolution_selectedcluster import density_conversion
    box = (3 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(3, box, d_min=1e-9, M=1, seed=313)[0]
    Jpm_o, Jzz_o = (m * 1e-6 for m in MakeInteractionMatrices(pts, box))
    ok = np.array_equal(Jzz_s, Jzz_o) and np.array_equal(Jpm_s, Jpm_o) and Jzz_s[0, 2] != 0
    print(f"  get_interaction_matrices() returns ORIGINAL J (Jzz[0,2]={Jzz_s[0,2]:.4f}): {ok}")
    if not ok: failures += 1

    Jzz_r = Jzz_o.copy(); Jzz_r[0, 2] = Jzz_r[2, 0] = 0.0
    Jpm_r = Jpm_o.copy(); Jpm_r[0, 2] = Jpm_r[2, 0] = 0.0
    Href = dense(build_H(Jpm_r, Jzz_r, cfg["physical"]["Omega"]))
    ok = np.allclose(dense(sim._H), Href, atol=1e-14)
    print(f"  sim H has bond (0,2) removed: {ok}")
    if not ok: failures += 1

    cfg_none = copy.deepcopy(cfg); del cfg_none["hamiltonian"]["zero_couplings"]
    sim0 = BatchSimulation()
    sim0.build_single(cfg_none, realization_seed=313, init_state_seed=14, use_shell=False)
    ok = np.array_equal(dense(sim0._H), dense(build_H(Jpm_o, Jzz_o, cfg["physical"]["Omega"])))
    print(f"  without key: sim H == original-J H: {ok}")
    if not ok: failures += 1

    from dynamite_simulation import build_energy_ops
    ops, names = build_energy_ops(cfg["physical"]["Omega"], Jpm_s, Jzz_s, pairwise=True)
    sim.simulate_single(total_time=1.0, dt=0.5, observables=list(zip(ops, names)))
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "r.h5")
        sim.save_single(path)
        with h5py.File(path, "r") as f:
            zc = f.attrs.get("zero_couplings")
            nv = f["pairwise/NV-P1"]
            row = list(map(tuple, nv.attrs["pairs"])).index((0, 2))
            e02 = nv["ZZ"][row]  # (n_t,)
        ok = zc is not None and np.array_equal(zc, [[0, 2]])
        print(f"  file attr zero_couplings = {zc}: {ok}")
        if not ok: failures += 1
        print(f"  NV-P1 pair (0,2) energy (original Jzz x <ZZ>/4) = {e02}")

    print("\n--- 5. invalid pairs ---")
    for bad in [(1, 1), (0, 4)]:
        try:
            build_H(Jpm, Jzz, Omega, zero_couplings=[bad])
            print(f"  FAIL: {bad} did not raise"); failures += 1
        except ValueError as e:
            print(f"  {bad}: ValueError ok ({e})")

    print(f"\n{'PASS' if failures == 0 else f'FAIL ({failures})'}")
    return failures


if __name__ == "__main__":
    sys.exit(main())
