"""NV-field autocorrelation C(t') = <b_z(t') b_z(0)> -- physics and plumbing checks.

T1  reset identity: C depends only on rho_P1, so averaging over the NV X-reset branches
    reproduces the pre-reset value exactly, sum_m p_m C(psi_m) = C(psi). This is why a
    snapshot at the end of a cycle is "C after the reset" (plan D1).
T2  b_z is the field on the NV: build_H(Jzz) - build_H(Jzz with NV row/col zeroed)
    == sigma_z(0) * b_z, as dense matrices; and C(0) = <b_z^2> is real and > 0.
T4  0-cycle reference config (total_time = dt, snapshot_times: [0]) run through
    run_single_job.py gives C equal to compute_autocorr on the Haar init state.
T5  hpc.prune_zeros on H_P1 leaves C bit-identical.

(T3 = tests/chunk_runtime_behaviour_check.py section D; T6 = tests/chunk_index_check.py.)

Run under Docker from the repo root:
    docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite \\
        sh -c "pip install -q pyyaml h5py tqdm && python tests/nv_field_autocorr_check.py"
"""

import copy
import os
import subprocess
import sys

import h5py
import numpy as np
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from dynamite import config as dcfg  # noqa: E402

dcfg.initialize()

from dynamite.operators import identity, sigmax, sigmaz  # noqa: E402

from auto_corr import build_Bloc, compute_autocorr  # noqa: E402
from dynamite_simulation import (  # noqa: E402
    BatchSimulation,
    _nv_reset_on_loaded,
    build_H,
    set_config_L,
)
from run_single_job import _build_autocorr_inputs  # noqa: E402

TOL = 1e-12
BASE = {
    "physical": {"N_p1": 5, "Omega": 2.8284271247461903, "number_density_ppm": 100,
                 "d_min": 1e-9},
    "prunning": {"dimer_cutoff_ratio": 1.33, "include_single_cutoff": None,
                 "truncate_ensemble": None},
    "sampling": {"n_realizations": 1, "n_init_states": 1, "point_seed": 309,
                 "init_state_seed": 14, "use_Haar": True},
    "simulation": {"NV_state": "-X", "total_time": 2.0, "dt": 2.0},
    "observables": {"pairwise": False},
    "disorder": {"onsite_enabled": True, "W": 10.0},
    "autocorr": {"enabled": True, "observable": {"default": "B_loc"}, "tprime_max": 10.0,
                 "n_tprime": 51, "snapshot_times": [0.0]},
    "output": {"output_dir": "./results", "output_filename": "simulation_results.h5",
               "save_final_state": False},
    "hpc": {"job_name": "chk_nv_field_ref", "gpu": False, "use_shell": False,
            "prune_zeros": False, "est_s_per_tprime_call": 0.01},
}


def build(cfg: dict, rs: int = 309, is_: int = 14) -> BatchSimulation:
    bs = BatchSimulation()
    bs.build_single(sim_config=cfg, realization_seed=rs, init_state_seed=is_,
                    use_shell=False, NV_state="-X")
    set_config_L(len(bs.get_points()))
    return bs


def inputs(bs: BatchSimulation, cfg: dict):
    A, H, tp, _, _ = _build_autocorr_inputs(bs, cfg, 309, np.array([0.0, 2.0]), False)
    return A, H, tp


failures = 0


def check(cond: bool, msg: str) -> None:
    global failures
    print(("  ok  " if cond else "  FAIL ") + msg)
    failures += 0 if cond else 1


# --- T1. reset identity ------------------------------------------------------
print("T1. sum_m p_m C(psi_m) == C(psi) over the NV X-reset branches")
cfg = copy.deepcopy(BASE)
bs = build(cfg)
A, H_P1, tp = inputs(bs, cfg)
psi = bs.get_H().evolve(bs.get_init_state(), t=20.0)    # end of a 20 us "cycle"
C_pre = compute_autocorr(psi, A, H_P1, tp)

proj = {"+X": (sigmax(0) + identity()) / 2, "-X": (-sigmax(0) + identity()) / 2}
C_mix = np.zeros_like(C_pre)
p_tot = 0.0
branch_states = {}
for m, P in proj.items():
    p_m = float(P.expectation(psi).real)
    phi = P * psi
    phi.normalize()
    if m == "+X":                       # wrong branch for an NV -> -X reset: flip
        phi = sigmaz(0) * phi
    branch_states[m] = phi
    C_mix += p_m * compute_autocorr(phi, A, H_P1, tp)
    p_tot += p_m
    print(f"      p({m}) = {p_m:.6f}")
check(abs(p_tot - 1.0) < TOL, f"branch probabilities sum to 1 ({p_tot:.15f})")
d1 = float(np.max(np.abs(C_mix - C_pre)))
check(d1 < TOL, f"max |sum_m p_m C_m - C_pre| = {d1:.2e} (< {TOL})")
d_branch = float(np.max(np.abs(compute_autocorr(branch_states['+X'], A, H_P1, tp) - C_pre)))
check(d_branch > 1e-6, f"a single branch does differ from C_pre ({d_branch:.2e}) -- test is not vacuous")

# Manual branches are what the production reset produces: find a seed per outcome.
seen = {}
for seed in range(200):
    out, info = _nv_reset_on_loaded(psi, "-X", reset_seed=seed)
    if info.outcome not in seen:
        seen[info.outcome] = out
    if len(seen) == 2:
        break
for m, out in seen.items():
    d = float(np.max(np.abs(compute_autocorr(out, A, H_P1, tp)
                            - compute_autocorr(branch_states[m], A, H_P1, tp))))
    check(d < TOL, f"_nv_reset_on_loaded outcome {m} matches the manual branch (C diff {d:.1e})")

# --- T2. b_z is the operator multiplying sigma_z^NV in H ---------------------
print("T2. b_z == coefficient of sigma_z(0) in H; C(0) = <b_z^2>")
Jpm, Jzz = bs.get_interaction_matrices()
omegas = bs.get_onsite_disorders()
Omega = cfg["physical"]["Omega"]
Jzz0 = Jzz.copy()
Jzz0[0, :] = 0.0
Jzz0[:, 0] = 0.0
H_full = build_H(Jpm, Jzz, Omega, omegas=omegas).to_numpy(sparse=False)
H_noNV = build_H(Jpm, Jzz0, Omega, omegas=omegas).to_numpy(sparse=False)
bz = build_Bloc(Jzz)
coupling = (sigmaz(0) * bz).to_numpy(sparse=False)
d2 = float(np.max(np.abs((H_full - H_noNV) - coupling)))
check(d2 < TOL, f"max |(H - H_noNV) - sigma_z(0) b_z| = {d2:.2e}")
check(bool(np.any(Jzz[0, 1:] > 0)) or bool(np.any(Jzz[0, 1:] < 0)),
      f"NV-P1 couplings Jzz[0,1:] signs: {np.sign(Jzz[0, 1:]).astype(int).tolist()}")
bz2 = float((bz * bz).expectation(psi).real)
check(abs(C_pre[0].imag) < TOL, f"Im C(0) = {C_pre[0].imag:.1e}")
check(abs(C_pre[0].real - bz2) < TOL and bz2 > 0,
      f"C(0) = {C_pre[0].real:.10f} == <b_z^2> = {bz2:.10f}")

# --- T5. prune H_P1 -> bit-identical C ----------------------------------------
print("T5. prune_zeros on H_P1 leaves C bit-identical")
cfg_p = copy.deepcopy(BASE)
cfg_p["hpc"]["prune_zeros"] = True
bs_p = build(cfg_p)
A_p, H_P1_p, tp_p = inputs(bs_p, cfg_p)
nnz_p = H_P1_p.get_mat().getInfo()["nz_used"]
bs_u = build(copy.deepcopy(BASE))
A_u, H_P1_u, tp_u = inputs(bs_u, BASE)
nnz_u = H_P1_u.get_mat().getInfo()["nz_used"]
C_p = compute_autocorr(bs_p.get_init_state(), A_p, H_P1_p, tp_p)
C_u = compute_autocorr(bs_u.get_init_state(), A_u, H_P1_u, tp_u)
check(nnz_p < nnz_u, f"H_P1 stored entries pruned {nnz_u:.0f} -> {nnz_p:.0f}")
check(np.array_equal(C_p, C_u), f"C identical (max diff {np.max(np.abs(C_p - C_u)):.1e})")

# --- T4. 0-cycle reference config through the real runner ---------------------
print("T4. reference config (total_time = dt, snapshot_times [0]) via run_single_job.py")
cfg_r = copy.deepcopy(BASE)
cfg_path = "/tmp/chk_nv_field_ref.yaml"
with open(cfg_path, "w") as f:
    yaml.safe_dump(cfg_r, f)
out_path = os.path.join(ROOT, "results", "chk_nv_field_ref", "r309_i14.h5")
if os.path.exists(out_path):
    os.remove(out_path)
proc = subprocess.run([sys.executable, os.path.join(ROOT, "run_single_job.py"), cfg_path, "0"],
                      cwd=ROOT, capture_output=True, text=True)
check(proc.returncode == 0, "runner exit 0" + ("" if proc.returncode == 0
                                               else "\n" + (proc.stdout + proc.stderr)[-2000:]))
with h5py.File(out_path) as f:
    C_file = f["autocorr/default/C"][:]
    snaps = f["autocorr/snapshot_times"][:]
check(C_file.shape == (1, 51) and np.array_equal(snaps, [0.0]),
      f"one snapshot at t=0, C shape {C_file.shape}")
C_ref = compute_autocorr(bs_u.get_init_state(), A_u, H_P1_u, tp_u)  # same seeds, Haar init
d4 = float(np.max(np.abs(C_file[0] - C_ref)))
check(d4 < 1e-13, f"file C == compute_autocorr(Haar init state): max diff {d4:.1e}")

print()
if failures:
    sys.exit(f"{failures} check(s) FAILED")
print("All NV-field autocorrelation checks passed.")
