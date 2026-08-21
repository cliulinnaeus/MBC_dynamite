"""Reset importance sampling: eps=0 bit-identity, unbiasedness, edge cases,
sidecar weight carry across chained cycles, weighted post-processing.

Sections:
  1. eps=0 bit-identity  -- new sampler vs a verbatim copy of the legacy
                            function body: same branch, bit-identical state,
                            weight_factor exactly 1.0.
  2. unbiasedness        -- MC mean of W*O over many seeds at eps in
                            {0.05, 0.2} matches the deterministic both-branch
                            Born-weighted reference (same construction as
                            reset_average_test.project_nv_branches) within
                            4 standard errors; mean(W) -> 1.
  3. edge cases          -- p_m == 0.0 branch: weight_factor exactly 0.0,
                            used_zero_weight_fallback, normalized output;
                            tiny-but-nonzero p_m keeps its true weight;
                            resolver rejects bad epsilon / chain_start types.
  4. e2e sidecar chain   -- 3 chained mini-cycles through run_single_job.py:
                            weights multiply across cycles, missing sidecar
                            raises for IS-aware configs unless
                            reset_sampling_chain_start, eps-key-absent vs
                            eps: 0.0 produce identical datasets, and
                            process_results emits the unnormalized weighted
                            estimator + diagnostics.

Run under Docker from the repo root:
    docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite \
        sh -c "pip install -q pyyaml h5py tqdm && \
               python tests/reset_importance_sampling_check.py"
"""

import json
import os
import shutil
import subprocess
import sys

import h5py
import numpy as np
import yaml

from dynamite import config

config.initialize()
config.L = 4

from dynamite.operators import sigmax, sigmaz, identity  # noqa: E402
from dynamite.states import State  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from dynamite_simulation import (  # noqa: E402
    build_rand_states,
    resolve_reset_epsilon,
    resolve_reset_chain_start,
    _nv_reset_on_loaded,
)

failures = 0


def check(ok: bool, label: str) -> None:
    global failures
    print(f"  {'ok ' if ok else 'FAIL'} {label}")
    if not ok:
        failures += 1


def random_state(seed: int) -> State:
    s = State(L=config.L)
    s.set_random(seed=seed)
    return s


def legacy_reset(state, NV_state, reset_seed):
    """Verbatim copy of the pre-IS _nv_reset_on_loaded body (Born sampler)."""
    proj_X = (sigmax(0) + identity()) / 2
    proj_mX = (-sigmax(0) + identity()) / 2
    prob_X = float(proj_X.expectation(state))
    rng = np.random.default_rng(seed=reset_seed)
    is_X = rng.random() < prob_X
    post = (proj_X * state) if is_X else (proj_mX * state)
    post.normalize()
    if (is_X and NV_state == "-X") or ((not is_X) and NV_state == "+X"):
        post = sigmaz(0) * post
    return post


# --- 1. eps=0 bit-identity ----------------------------------------------------
print("--- 1. eps=0 bit-identity vs legacy sampler ---")
n_ident = 0
n_total = 0
for state_seed in (7, 8, 9):
    for reset_seed in range(30):
        for target in ("+X", "-X"):
            src = random_state(state_seed)
            ref = legacy_reset(src.copy(), target, reset_seed)
            out, info = _nv_reset_on_loaded(
                src.copy(), target, reset_seed=reset_seed, epsilon=0.0
            )
            n_total += 1
            if (
                info.weight_factor == 1.0  # exact
                and not info.used_zero_weight_fallback
                and np.array_equal(out.to_numpy(), ref.to_numpy())
            ):
                n_ident += 1
check(n_ident == n_total, f"bit-identical at eps=0: {n_ident}/{n_total}")

# --- 2. unbiasedness vs both-branch Born-weighted reference --------------------
print("--- 2. unbiasedness of the IS estimator ---")
psi0 = random_state(7)
obs = sigmaz(1)
target = "-X"

# Deterministic reference: keep BOTH branches, Born-weighted (the same
# construction as reset_average_test.project_nv_branches).
proj_X = (sigmax(0) + identity()) / 2
proj_mX = (-sigmax(0) + identity()) / 2
prob_X = float(proj_X.expectation(psi0))
ref = 0.0
for proj, prob, is_target in (
    (proj_X, prob_X, target == "+X"),
    (proj_mX, 1.0 - prob_X, target == "-X"),
):
    if prob == 0.0:
        continue
    branch = proj * psi0.copy()
    branch.normalize()
    if not is_target:
        branch = sigmaz(0) * branch
    ref += prob * float(obs.expectation(branch).real)
print(f"  reference (born-weighted deterministic): {ref:+.6f}  (prob_X={prob_X:.4f})")

N_MC = 2000
for eps in (0.05, 0.2):
    wo = np.empty(N_MC)
    w = np.empty(N_MC)
    for s in range(N_MC):
        out, info = _nv_reset_on_loaded(
            psi0.copy(), target, reset_seed=777000 + s, epsilon=eps
        )
        w[s] = info.weight_factor
        wo[s] = info.weight_factor * float(obs.expectation(out).real)
    se_wo = wo.std(ddof=1) / np.sqrt(N_MC)
    se_w = w.std(ddof=1) / np.sqrt(N_MC)
    check(
        abs(wo.mean() - ref) < 4 * se_wo,
        f"eps={eps}: mean(W*O) = {wo.mean():+.6f} vs ref {ref:+.6f} "
        f"(|diff| = {abs(wo.mean() - ref):.2e} < 4 SE = {4 * se_wo:.2e})",
    )
    check(
        abs(w.mean() - 1.0) < 4 * se_w,
        f"eps={eps}: mean(W) = {w.mean():.6f} -> 1 (4 SE = {4 * se_w:.2e})",
    )

# --- 3. edge cases --------------------------------------------------------------
print("--- 3. edge cases ---")

# 3a. p_m == 0.0 exactly: NV loaded in |-x>, sample the +X branch at eps=0.2
# (q_X = 0.1). Find a seed whose uniform lands below 0.1.
psi_minus = build_rand_states(M=1, seed=12, use_Haar=True, NV_state="-X")[0]
prob_X_minus = float(((sigmax(0) + identity()) / 2).expectation(psi_minus))
print(f"  <proj_X> on |-x> state: {prob_X_minus!r}")
if prob_X_minus == 0.0:
    seed_plus = next(
        s for s in range(500) if np.random.default_rng(seed=s).random() < 0.1
    )
    out, info = _nv_reset_on_loaded(
        psi_minus.copy(), "-X", reset_seed=seed_plus, epsilon=0.2
    )
    vec = out.to_numpy()
    check(
        info.outcome == "+X"
        and info.weight_factor == 0.0  # exact
        and info.used_zero_weight_fallback
        and abs(out.norm() - 1.0) < 1e-10
        and not np.any(np.isnan(vec)),
        f"zero-weight fallback: outcome={info.outcome}, W={info.weight_factor}, "
        f"fallback={info.used_zero_weight_fallback}, norm={out.norm():.6f}",
    )
else:
    # Projector arithmetic left float dust; the exact-zero branch is then
    # unreachable from this construction — flag it rather than skip silently.
    check(False, f"expected exact prob_X == 0.0 on a |-x> product, got {prob_X_minus!r}")

# 3b. tiny-but-nonzero p_m keeps its true weight (NOT zeroed).
psi_plus = build_rand_states(M=1, seed=12, use_Haar=True, NV_state="+X")[0]
psi_tiny = psi_minus.copy()
psi_tiny.vec.axpy(1e-8, psi_plus.vec)   # |-x> + 1e-8 |+x>
psi_tiny.normalize()
prob_X_tiny = float(((sigmax(0) + identity()) / 2).expectation(psi_tiny))
seed_plus = next(
    s for s in range(500)
    if np.random.default_rng(seed=s).random() < (1 - 0.2) * prob_X_tiny + 0.1
)
out, info = _nv_reset_on_loaded(
    psi_tiny.copy(), "-X", reset_seed=seed_plus, epsilon=0.2
)
expected_w = info.p_m / info.q_m
check(
    info.outcome == "+X"
    and 0.0 < info.weight_factor < 1e-6
    and info.weight_factor == expected_w
    and not info.used_zero_weight_fallback,
    f"tiny p_m = {info.p_m:.3e} keeps true weight {info.weight_factor:.3e} (not zeroed)",
)

# 3c. resolver validation.
for bad in (1.0, -0.1, "0.1", True):
    try:
        resolve_reset_epsilon({"simulation": {"reset_sampling_epsilon": bad}})
        check(False, f"epsilon={bad!r} did not raise")
    except ValueError:
        check(True, f"epsilon={bad!r} raised ValueError")
eps, present = resolve_reset_epsilon({"simulation": {}})
check(eps == 0.0 and not present, "epsilon default: (0.0, key absent)")
eps, present = resolve_reset_epsilon({"simulation": {"reset_sampling_epsilon": 0.0}})
check(eps == 0.0 and present, "epsilon 0.0 present: (0.0, key present)")
try:
    resolve_reset_chain_start({"simulation": {"reset_sampling_chain_start": "yes"}})
    check(False, "chain_start='yes' did not raise")
except ValueError:
    check(True, "chain_start='yes' raised ValueError")
try:
    _nv_reset_on_loaded(psi_minus.copy(), "-X", reset_seed=1, epsilon=1.0)
    check(False, "epsilon=1.0 did not raise in _nv_reset_on_loaded")
except ValueError:
    check(True, "epsilon=1.0 raised ValueError in _nv_reset_on_loaded")


# --- 4. e2e sidecar chain through run_single_job.py ----------------------------
print("--- 4. e2e: chained cycles, sidecar carry, processing ---")
BASE_CFG = os.path.join(ROOT, "sim_configs", "local_chunk_smoke_W10.yaml")
RUNNER = os.path.join(ROOT, "run_single_job.py")
N_INIT = 2   # r312 x {i14, i15}


def write_cfg(name: str, **overrides) -> str:
    with open(BASE_CFG) as f:
        cfg = yaml.safe_load(f)
    cfg["sampling"]["n_realizations"] = 1
    cfg["sampling"]["n_init_states"] = N_INIT
    cfg["output"]["save_final_state"] = True
    cfg["output"]["state_output_dir"] = "./final_state"
    for section, values in overrides.items():
        cfg.setdefault(section, {})
        cfg[section].update(values)
    cfg["hpc"]["job_name"] = name
    path = f"/tmp/{name}.yaml"
    with open(path, "w") as f:
        yaml.safe_dump(cfg, f)
    return path


def run_pair(cfg_path: str, job_index: int) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, RUNNER, cfg_path, str(job_index)],
        cwd=ROOT, capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def fresh(name: str) -> None:
    shutil.rmtree(os.path.join(ROOT, "results", name), ignore_errors=True)
    shutil.rmtree(os.path.join(ROOT, "final_state", name), ignore_errors=True)


def h5_attrs(name: str, i: int) -> dict:
    with h5py.File(os.path.join(ROOT, "results", name, f"r312_i{i}.h5"), "r") as f:
        return dict(f.attrs)


def sidecar(name: str, i: int) -> dict:
    p = os.path.join(ROOT, "final_state", name, f"r312_i{i}.psi.weight.json")
    with open(p) as f:
        return json.load(f)


names = ["is_c1", "is_c2", "is_c3", "is_c2_noeps", "is_c2_eps00", "is_c3_missing"]
for n in names:
    fresh(n)

# Cycle 1: fresh run (no reset), saves final states + W=1 sidecars.
cfg_c1 = write_cfg("is_c1")
for idx in range(N_INIT):
    rc, out = run_pair(cfg_c1, idx)
    assert rc == 0, out[-3000:]
for i in (14, 15):
    sc = sidecar("is_c1", i)
    check(
        sc["cumulative_weight"] == 1.0 and sc["prior_weight"] is None,
        f"cycle1 i{i}: sidecar W = 1.0 (fresh run)",
    )
    check("reset_weight" not in h5_attrs("is_c1", i), f"cycle1 i{i}: no reset_weight attr")

# Cycle 2: eps=0.1 reset on cycle-1 states.
cfg_c2 = write_cfg(
    "is_c2",
    simulation={"reset_sampling_epsilon": 0.1},
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c1"},
)
for idx in range(N_INIT):
    rc, out = run_pair(cfg_c2, idx)
    assert rc == 0, out[-3000:]
for i in (14, 15):
    a = h5_attrs("is_c2", i)
    sc = sidecar("is_c2", i)
    check(
        a["reset_weight"] == a["reset_weight_factor"] * 1.0
        and a["reset_prior_weight"] == 1.0
        and a["reset_epsilon"] == 0.1
        and a["reset_outcome"] in ("+X", "-X")
        and sc["cumulative_weight"] == a["reset_weight"],
        f"cycle2 i{i}: W = factor ({a['reset_weight']:.6f}), sidecar matches h5",
    )

# Cycle 3: eps=0.1 chained off cycle 2 — weights multiply.
cfg_c3 = write_cfg(
    "is_c3",
    simulation={"reset_sampling_epsilon": 0.1},
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c2"},
)
for idx in range(N_INIT):
    rc, out = run_pair(cfg_c3, idx)
    assert rc == 0, out[-3000:]
for i in (14, 15):
    a2, a3 = h5_attrs("is_c2", i), h5_attrs("is_c3", i)
    check(
        np.isclose(a3["reset_weight"], a2["reset_weight"] * a3["reset_weight_factor"],
                   rtol=0, atol=1e-15)
        and a3["reset_prior_weight"] == a2["reset_weight"],
        f"cycle3 i{i}: W = W2 * factor3 = {a3['reset_weight']:.6f}",
    )

# eps-key-absent vs eps: 0.0 -> identical datasets (legacy bit-identity, e2e).
cfg_noeps = write_cfg(
    "is_c2_noeps",
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c1"},
)
cfg_eps00 = write_cfg(
    "is_c2_eps00",
    simulation={"reset_sampling_epsilon": 0.0},
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c1"},
)
for cfg in (cfg_noeps, cfg_eps00):
    rc, out = run_pair(cfg, 0)
    assert rc == 0, out[-3000:]
with h5py.File(os.path.join(ROOT, "results", "is_c2_noeps", "r312_i14.h5"), "r") as fa, \
     h5py.File(os.path.join(ROOT, "results", "is_c2_eps00", "r312_i14.h5"), "r") as fb:
    ds_equal = all(
        np.array_equal(fa[k][()], fb[k][()])
        for k in fa.keys() if isinstance(fa[k], h5py.Dataset)
    )
    check(ds_equal, "eps key absent vs eps=0.0: datasets bit-identical")
    check(
        fa.attrs["reset_weight"] == 1.0 and fb.attrs["reset_weight"] == 1.0
        and fa.attrs["reset_weight_factor"] == 1.0,
        "eps=0 chained runs carry W = 1.0 exactly",
    )

# Missing sidecar: IS-aware config must raise; chain_start permits W=1.
os.remove(os.path.join(ROOT, "final_state", "is_c2", "r312_i14.psi.weight.json"))
cfg_missing = write_cfg(
    "is_c3_missing",
    simulation={"reset_sampling_epsilon": 0.1},
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c2"},
)
rc, out = run_pair(cfg_missing, 0)
check(
    rc != 0 and "weight sidecar" in out,
    "missing sidecar + IS-aware config: run fails with sidecar error",
)
cfg_start = write_cfg(
    "is_c3_missing",
    simulation={"reset_sampling_epsilon": 0.1, "reset_sampling_chain_start": True},
    input={"use_saved_state": True, "state_input_dir": "./final_state/is_c2"},
)
rc, out = run_pair(cfg_start, 0)
assert rc == 0, out[-3000:]
check(
    h5_attrs("is_c3_missing", 14)["reset_prior_weight"] == 1.0,
    "chain_start: true permits missing sidecar with prior W = 1.0",
)

# Weighted post-processing: unnormalized estimator + diagnostics vs hand calc.
from process_results import load_results_from_directory, average_over_init_states  # noqa: E402

res = load_results_from_directory(os.path.join(ROOT, "results", "is_c2"))
avg = average_over_init_states(res)[312]
weights = np.array([h5_attrs("is_c2", i)["reset_weight"] for i in (14, 15)])
with h5py.File(os.path.join(ROOT, "results", "is_c2", "r312_i14.h5"), "r") as f:
    obs_name = next(k for k in f.keys() if k not in ("times",) and isinstance(f[k], h5py.Dataset))
raw = np.stack([
    h5py.File(os.path.join(ROOT, "results", "is_c2", f"r312_i{i}.h5"), "r")[obs_name][()]
    for i in (14, 15)
])
wo = weights[:, None] * raw
check(
    np.allclose(avg[obs_name], wo.mean(axis=0), rtol=0, atol=1e-15),
    f"weighted estimator on '{obs_name}': (1/N) sum W*O (unnormalized)",
)
check(
    np.allclose(avg[f"var_WO {obs_name}"], wo.var(axis=0, ddof=1), rtol=0, atol=1e-15),
    "var_WO uses ddof=1 sample variance",
)
check(
    np.isclose(avg["reset_weight_mean"], weights.mean())
    and np.isclose(avg["reset_weight_ess"], weights.sum() ** 2 / (weights ** 2).sum())
    and avg["reset_weight_n"] == 2.0,
    f"diagnostics: mean W = {float(avg['reset_weight_mean']):.6f}, "
    f"ESS = {float(avg['reset_weight_ess']):.4f} / 2",
)

print(f"\n=== failures: {failures} ===")
sys.exit(0 if failures == 0 else 1)
