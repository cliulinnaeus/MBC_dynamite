"""Chunk-mode runtime behaviour: resume, deadline guard, reset-seed policy e2e.

Complements tests/chunk_index_check.py (pure index math) and
tests/chunk_vs_unchunked_check.py (bit-identity) with the parts that need a real
run:

  A. resume       -- deleting one pair's h5 and re-running the chunk recomputes
                     only that pair; the others report "already exists".
  B. deadline     -- a chunk whose budget is already spent stops after the first
                     pair, exits 0, and names the remaining pairs.
  C. reset policy -- a chunked reload run under reset_seed_policy:
                     per_trajectory stamps entropy [r, i, cycle] into each h5,
                     and legacy stamps the shared init-state-only seed.
  D. autocorr     -- per-pair C, per-pair STEP TIMING call counts, H_P1 pruned
                     per pair, resume bit-identity, chunked == unchunked.

Run under Docker from the repo root:
    docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite \
        sh -c "pip install -q pyyaml h5py tqdm && \
               python tests/chunk_runtime_behaviour_check.py"
"""

import os
import shutil
import subprocess
import sys

import h5py
import numpy as np
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_CFG = os.path.join(ROOT, "sim_configs", "local_chunk_smoke_W10.yaml")
RUNNER = os.path.join(ROOT, "run_single_job.py")


def write_cfg(name: str, **overrides) -> str:
    """Clone the smoke config with nested overrides applied, into /tmp."""
    with open(BASE_CFG) as f:
        cfg = yaml.safe_load(f)
    for section, values in overrides.items():
        cfg.setdefault(section, {})
        cfg[section].update(values)
    cfg["hpc"]["job_name"] = name
    path = f"/tmp/{name}.yaml"
    with open(path, "w") as f:
        yaml.safe_dump(cfg, f)
    return path


def run_chunk(cfg_path: str, job_index: int, chunk_size: int) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, RUNNER, cfg_path, str(job_index),
         "--chunk-size", str(chunk_size)],
        cwd=ROOT, capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def results_dir(name: str) -> str:
    return os.path.join(ROOT, "results", name)


def fresh(name: str) -> None:
    shutil.rmtree(results_dir(name), ignore_errors=True)
    shutil.rmtree(os.path.join(ROOT, "final_state", name), ignore_errors=True)


# --- A. resume ---------------------------------------------------------------
print("A. resume: only the missing pair is recomputed")
name_a = "chk_resume"
fresh(name_a)
cfg_a = write_cfg(name_a)

rc, out = run_chunk(cfg_a, 0, 4)
assert rc == 0, out[-2000:]
assert out.count("PAIR DONE") == 4, out[-2000:]
files = sorted(os.listdir(results_dir(name_a)))
assert files == ["r312_i14.h5", "r312_i15.h5", "r312_i16.h5", "r313_i14.h5"], files
print(f"  ok  first run produced {files}")

os.remove(os.path.join(results_dir(name_a), "r312_i15.h5"))
rc, out = run_chunk(cfg_a, 0, 4)
assert rc == 0, out[-2000:]
n_skipped = out.count("Output already exists, skipping")
assert n_skipped == 3, f"expected 3 skips, got {n_skipped}\n{out[-2000:]}"
assert "3 skipped" in out and "1 ran" in out, out[-1500:]
assert os.path.exists(os.path.join(results_dir(name_a), "r312_i15.h5"))
print("  ok  re-run: 1 ran, 3 skipped, deleted pair restored")

# --- A2. per-pair STEP TIMING must not accumulate ---------------------------
# The timing accumulators are module-level. Before build_single reset them, a
# 4-pair chunk reported SETUP TOTAL and "per step" as running totals (1x, 2x,
# 3x, 4x) while the real per-step cost was flat -- a slowdown that was not
# there. Guard: each pair's reported "per step" must match that pair's evolve
# mean, and SETUP TOTAL must not grow across pairs.
print("A2. STEP TIMING report is per pair, not cumulative")
fresh("chk_timing")  # leftover outputs from an earlier run would make every pair skip
rc, out = run_chunk(write_cfg("chk_timing"), 0, 4)
assert rc == 0, out[-2000:]

setups = [float(l.split()[-1]) for l in out.splitlines() if "SETUP TOTAL" in l]
per_steps = [float(l.split()[-2]) for l in out.splitlines() if "per step" in l]
means = [float(l.split()[2]) for l in out.splitlines()
         if l.strip().startswith("evolve")]
assert len(setups) == len(per_steps) == len(means) == 4, (setups, per_steps, means)

# n_steps = total_time/dt = 2 for the smoke config, so per-step = step total / 2
# and evolve is ~98% of a step; compare per_step against the evolve mean with a
# generous factor-1.5 band, which still catches a 2x/3x/4x accumulation.
for k, (ps, mean) in enumerate(zip(per_steps, means)):
    assert ps < 1.5 * mean * (1 + 0.05), (
        f"pair {k}: reported per step {ps:.4f} s vs evolve mean {mean:.4f} s "
        f"-- timing accumulators leaked across pairs"
    )
print(f"  ok  per-step reports {[round(p, 3) for p in per_steps]} track the "
      f"evolve means {[round(m, 3) for m in means]}")

# Accumulation makes every report larger than the last (r_k = r_{k-1} + t_k) and the last at
# least ~1.5x the first. A one-off first-pair warm-up (CHUNK_MODE.md: first-touch H_build_mat,
# e.g. [0.70, 0.15, 0.15, 0.15] under Docker emulation) is neither, so it must not trip this --
# the previous max < 2*min form did, on the unchanged code.
grows = all(b > a for a, b in zip(setups, setups[1:])) and setups[-1] >= 1.5 * setups[0]
assert not grows, (
    f"SETUP TOTAL grows across pairs: {setups} -- accumulators not reset"
)
print(f"  ok  SETUP TOTAL flat across pairs: {[round(s, 3) for s in setups]}")

# --- B. deadline guard -------------------------------------------------------
print("B. deadline guard stops the chunk early and exits 0")
name_b = "chk_deadline"
fresh(name_b)
# Budget = 30 min * 1e-5 = 18 ms, so any first pair blows it -> stop at k=1.
cfg_b = write_cfg(name_b, hpc={"chunk_deadline_frac": 1e-5})

rc, out = run_chunk(cfg_b, 0, 4)
assert rc == 0, f"deadline stop must exit 0, got {rc}\n{out[-2000:]}"
assert "DEADLINE: stopping after 1/4 pairs" in out, out[-2500:]
assert "r312_i15, r312_i16, r313_i14" in out, out[-2500:]
files = os.listdir(results_dir(name_b))
assert files == ["r312_i14.h5"], files
print("  ok  stopped after 1/4 pairs, named the remaining 3, wrote 1 file")

# the sweeper's next round finishes the rest
cfg_b2 = write_cfg(name_b)  # same job_name, normal deadline fraction
rc, out = run_chunk(cfg_b2, 0, 4)
assert rc == 0, out[-2000:]
assert "1 skipped" in out and "3 ran" in out, out[-1500:]
assert len(os.listdir(results_dir(name_b))) == 4
print("  ok  resubmit completes the remaining 3 pairs")

# --- C. reset-seed policy end to end ----------------------------------------
print("C. reset-seed policy on a chunked reload run")
name_src = "chk_reset_src"
fresh(name_src)
cfg_src = write_cfg(
    name_src,
    output={"save_final_state": True, "state_output_dir": "./final_state"},
)
rc, out = run_chunk(cfg_src, 0, 4)
assert rc == 0, out[-2000:]
state_dir = os.path.join(ROOT, "final_state", name_src)
vecs = sorted(f for f in os.listdir(state_dir) if f.endswith(".psi.vec"))
assert len(vecs) == 4, vecs
print(f"  ok  source run saved {len(vecs)} final states")

for policy, extra in [
    ("legacy", {"reset_seed_policy": "legacy", "reset_seed_offset": 30000}),
    ("per_trajectory", {"reset_seed_policy": "per_trajectory", "cycle_index": 2}),
]:
    name_c = f"chk_reset_{policy}"
    fresh(name_c)
    cfg_c = write_cfg(
        name_c,
        simulation=extra,
        input={"use_saved_state": True,
               "state_input_dir": f"./final_state/{name_src}"},
    )
    rc, out = run_chunk(cfg_c, 0, 4)
    assert rc == 0, out[-3000:]
    assert f"Reset-seed policy: {policy}" in out, out[:2000]

    entropies = {}
    for fn in sorted(os.listdir(results_dir(name_c))):
        with h5py.File(os.path.join(results_dir(name_c), fn)) as f:
            assert f.attrs["reset_seed_policy"] == policy
            ent = np.asarray(f.attrs["reset_seed_entropy"]).tolist()
            entropies[fn] = ent
            if policy == "legacy":
                assert ent == [int(f.attrs["init_state_seed"]) + 30000], ent
            else:
                assert ent == [int(f.attrs["realization_seed"]),
                               int(f.attrs["init_state_seed"]), 2], ent
    print(f"  ok  {policy}: entropy stamped per pair -> {entropies}")

    if policy == "legacy":
        # r312_i14 and r313_i14 share the same draw: the defect per_trajectory fixes.
        assert entropies["r312_i14.h5"] == entropies["r313_i14.h5"]
        print("  ok  legacy: r312_i14 and r313_i14 reuse the same entropy (as documented)")
    else:
        assert entropies["r312_i14.h5"] != entropies["r313_i14.h5"]
        print("  ok  per_trajectory: r312_i14 and r313_i14 have distinct entropy")

# missing cycle_index must fail fast, before any dynamite work
name_d = "chk_reset_nocycle"
fresh(name_d)
cfg_d = write_cfg(
    name_d,
    simulation={"reset_seed_policy": "per_trajectory"},
    input={"use_saved_state": True, "state_input_dir": f"./final_state/{name_src}"},
)
rc, out = run_chunk(cfg_d, 0, 4)
assert rc != 0, "missing cycle_index must fail"
assert "requires simulation.cycle_index" in out, out[-2000:]
assert not os.path.exists(results_dir(name_d)) or not os.listdir(results_dir(name_d))
print("  ok  per_trajectory without cycle_index fails fast, no results written")

# --- D. autocorrelation in chunk mode ----------------------------------------
# Autocorr runs are not checkpointed mid-pair, so chunk mode is their only
# multi-pair path on CPU. Each pair must carry its own C, its own STEP TIMING
# call count (reset per pair), and its own pruned H_P1; resume must recompute a
# deleted pair bit-identically; and chunked output must equal unchunked.
print("D. autocorrelation in chunk mode")
AC = {"enabled": True, "observable": {"default": "B_loc"}, "tprime_max": 4.0,
      "n_tprime": 21, "snapshot_times": [0.0, 4.0]}
HPC_AC = {"est_s_per_tprime_call": 0.01}
name_ac = "chk_autocorr"
fresh(name_ac)
cfg_ac = write_cfg(name_ac, autocorr=AC, hpc=HPC_AC)
rc, out = run_chunk(cfg_ac, 0, 4)
assert rc == 0, out[-3000:]
assert out.count("PAIR DONE") == 4, out[-2000:]
assert out.count("H_P1 (autocorr t' evolution):") == 4, "H_P1 must be pruned once per pair"

# STEP TIMING: 2 snapshots x 2 trajectories x (21 - 1) = 80 calls, every pair
calls = [int(l.split()[4]) for l in out.splitlines() if l.strip().startswith("default ")
         and len(l.split()) == 6]
assert calls == [80, 80, 80, 80], f"autocorr call counts per pair: {calls}"
print(f"  ok  4 pairs, H_P1 pruned per pair, autocorr calls per pair {calls}")

C_first = {}
for fn in sorted(os.listdir(results_dir(name_ac))):
    with h5py.File(os.path.join(results_dir(name_ac), fn)) as f:
        C = f["autocorr/default/C"][:]
        assert C.shape == (2, 21) and C.dtype == np.complex128, (fn, C.shape, C.dtype)
        assert np.array_equal(f["autocorr/snapshot_times"][:], [0.0, 4.0])
        assert np.max(np.abs(C[:, 0].imag)) < 1e-12 and np.all(C[:, 0].real > 0)
        C_first[fn] = C
print("  ok  every pair has /autocorr/default/C (2, 21), C(0) real and > 0")

os.remove(os.path.join(results_dir(name_ac), "r312_i15.h5"))
rc, out = run_chunk(cfg_ac, 0, 4)
assert rc == 0 and "3 skipped" in out and "1 ran" in out, out[-1500:]
with h5py.File(os.path.join(results_dir(name_ac), "r312_i15.h5")) as f:
    assert np.array_equal(f["autocorr/default/C"][:], C_first["r312_i15.h5"])
print("  ok  resume recomputed the deleted pair, C bit-identical")

name_un = "chk_autocorr_unchunked"
fresh(name_un)
cfg_un = write_cfg(name_un, autocorr=AC, hpc=HPC_AC)
for j in range(4):
    proc = subprocess.run([sys.executable, RUNNER, cfg_un, str(j)],
                          cwd=ROOT, capture_output=True, text=True)
    assert proc.returncode == 0, (proc.stdout + proc.stderr)[-2000:]
proc = subprocess.run(
    [sys.executable, os.path.join(ROOT, "tests", "chunk_vs_unchunked_check.py"),
     results_dir(name_ac), results_dir(name_un)],
    cwd=ROOT, capture_output=True, text=True,
)
assert proc.returncode == 0, (proc.stdout + proc.stderr)[-2000:]
print("  ok  chunked == unchunked, incl. /autocorr datasets")

print("\nAll runtime behaviour checks passed.")
