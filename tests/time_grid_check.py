"""Time-grid construction, validation, and log-grid e2e checks.

Grid math (no dynamite, runs locally in a second):

    python tests/time_grid_check.py

End-to-end log grid (needs dynamite, so run it in the container):

    docker run --rm -v "$PWD":/home/dnm gdmeyer/dynamite \
        python /home/dnm/tests/time_grid_check.py --e2e

Covers, cheapest-first:
  1. legacy dt path is bit-identical to the historical linspace expression
  2. legacy evolve steps are the literal dt, not np.diff(times)
  3. linear n_time_points reproduces the equivalent dt grid
  4. log grid endpoints, monotonicity, the tau=1 closed form, tau -> linear
  5. validation raises for every malformed key combination
  6. n_time_steps agrees with build_time_grid and with the submit-side estimate
  7. autocorr snapshot mapping == the old round(t/dt) on a uniform grid
  8. process_results rejects a mismatched grid instead of averaging silently
  9. (--e2e) a log-grid run records the grid it was given, stamps the new attrs,
     and conserves <H>
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from time_grid import (  # noqa: E402
    DEFAULT_DT,
    DEFAULT_TOTAL_TIME,
    build_evolve_times,
    build_time_grid,
    describe_time_grid,
    n_time_steps,
    resolve_time_grid,
)

PASS: list[str] = []


def ok(msg: str) -> None:
    PASS.append(msg)
    print(f"  ok  {msg}")


def sim(**kwargs) -> dict:
    return {"simulation": kwargs}


# dt values actually used by the checked-in configs, plus a non-divisible one.
DT_CASES = [
    (20.0, 0.02),
    (20.0, 0.2),
    (50.0, 1.0),
    (200.0, 2.0),
    (2000.0, 20.0),
    (4.0, 2.0),
    (50.0, 0.3),  # not a divisor: int() truncates
]


# --- 1. legacy dt path is bit-identical ---------------------------------------
print("1. legacy dt grid == historical linspace expression")
for total_time, dt in DT_CASES:
    grid = build_time_grid(sim(total_time=total_time, dt=dt))
    n_steps = int(total_time / dt)
    expected = np.linspace(0, total_time, n_steps + 1)
    assert np.array_equal(grid, expected), f"T={total_time} dt={dt}"
ok(f"{len(DT_CASES)} (total_time, dt) pairs reproduce linspace exactly")

# No keys at all -> the historical defaults.
grid = build_time_grid({})
assert np.array_equal(
    grid, np.linspace(0, DEFAULT_TOTAL_TIME, int(DEFAULT_TOTAL_TIME / DEFAULT_DT) + 1)
)
ok(f"empty config -> the old defaults (total_time={DEFAULT_TOTAL_TIME}, dt={DEFAULT_DT})")


# --- 2. legacy evolve steps are the literal dt --------------------------------
# np.diff(linspace) is NOT the literal dt for dt = 0.02 / 0.2 (up to 12 distinct
# values over 1000 steps), so _resolve_times must keep feeding evolve() the
# literal dt or every legacy result shifts in the last bits.
print("2. legacy evolve step lengths are the literal dt")
wobbly = [
    (total_time, dt)
    for total_time, dt in DT_CASES
    if not np.all(np.diff(np.linspace(0, total_time, int(total_time / dt) + 1)) == dt)
]
assert wobbly, "expected at least one dt whose linspace diffs wobble"
ok(f"np.diff(linspace) != dt for {len(wobbly)} of the in-use pairs: {wobbly}")

try:
    from dynamite_simulation import _resolve_times

    for total_time, dt in DT_CASES:
        times, n_steps, dts = _resolve_times(total_time, dt, None)
        assert np.all(dts == dt), f"T={total_time} dt={dt}: dts != dt"
        assert n_steps == int(total_time / dt)
        assert len(dts) == n_steps
    ok("_resolve_times(times=None) hands evolve() the literal dt at every step")

    # Explicit grid: steps are the gaps, and the array is passed through.
    t = build_time_grid(sim(total_time=20.0, n_time_points=8, time_scale="log"))
    times, n_steps, dts = _resolve_times(None, None, t)
    assert np.array_equal(times, t) and n_steps == 7
    assert np.allclose(np.cumsum(dts), t[1:])
    ok("_resolve_times(times=grid) steps by the gaps and sums back to the grid")
except ImportError:
    print("  --  _resolve_times skipped (dynamite not importable here)")

# The gap that mattered: _resolve_times has a literal-dt branch, but the caller
# decides whether it is ever reached. run_single_job used to pass the grid
# unconditionally, so the branch was dead and every wobbling-dt config drifted.
# Assert the *caller's* decision, not just the branch.
for total_time, dt in DT_CASES:
    assert build_evolve_times(sim(total_time=total_time, dt=dt)) is None, (
        f"legacy dt config (T={total_time}, dt={dt}) must hand evolve None, "
        "not a derived grid"
    )
ok("build_evolve_times returns None for every legacy dt config")

for keys in [
    dict(total_time=200.0, n_time_points=101),
    dict(total_time=20.0, n_time_points=8, time_scale="log"),
]:
    et = build_evolve_times(sim(**keys))
    assert et is not None and np.array_equal(et, build_time_grid(sim(**keys)))
ok("build_evolve_times passes the grid through for n_time_points configs")


# --- 3. linear n_time_points == the equivalent dt grid ------------------------
print("3. linear n_time_points reproduces the equivalent dt grid")
for total_time, dt in DT_CASES:
    n_steps = int(total_time / dt)
    a = build_time_grid(sim(total_time=total_time, dt=dt))
    b = build_time_grid(sim(total_time=total_time, n_time_points=n_steps + 1))
    assert np.array_equal(a, b), f"T={total_time} dt={dt}"
ok("linear grid with n_time_points = n_steps+1 is identical to the dt grid")

assert resolve_time_grid(sim(total_time=200.0, n_time_points=101))["time_scale"] == "linear"
ok("time_scale defaults to linear")


# --- 4. log grid --------------------------------------------------------------
print("4. log grid")
for total_time, n in [(20.0, 8), (100.0, 50), (200.0, 101), (1.0, 3)]:
    t = build_time_grid(sim(total_time=total_time, n_time_points=n, time_scale="log"))
    assert len(t) == n, f"{len(t)} != {n}"
    assert t[0] == 0.0, f"t[0]={t[0]!r}"
    assert t[-1] == total_time, f"t[-1]={t[-1]!r} != {total_time}"
    assert np.all(np.diff(t) > 0), "not strictly increasing"
    # dense early, coarse late — that is the whole point of the log grid
    assert np.all(np.diff(np.diff(t)) > 0), "step lengths not monotonically growing"
ok("endpoints exact, strictly increasing, step lengths grow monotonically")

# tau = 1.0 is the plain expm1/log1p form, exactly, apart from the pinned
# endpoint (the closed form overshoots total_time by ~3e-14).
t = build_time_grid(sim(total_time=100.0, n_time_points=50, time_scale="log"))
ref = np.expm1(np.linspace(0.0, np.log1p(100.0), 50))
assert np.array_equal(t[:-1], ref[:-1]), "tau=1 does not match the closed form"
assert t[-1] == 100.0 and ref[-1] != 100.0
ok("tau=1.0 == expm1(linspace(0, log1p(T), n)), with the endpoint pinned to T")

t_big_tau = build_time_grid(
    sim(total_time=100.0, n_time_points=50, time_scale="log", time_scale_tau=1e6)
)
assert np.allclose(t_big_tau, np.linspace(0.0, 100.0, 50), rtol=1e-4)
ok("tau >> total_time tends to the linear grid")

t_small_tau = build_time_grid(
    sim(total_time=100.0, n_time_points=50, time_scale="log", time_scale_tau=0.01)
)
assert t_small_tau[1] < t[1], "smaller tau should be denser at early times"
ok("smaller tau is denser at early times")

# Extreme density still resolves in float64 — the monotonicity guard is
# defensive, not a routine failure mode.
t_dense = build_time_grid(
    sim(total_time=1e-6, n_time_points=5000, time_scale="log")
)
assert np.all(np.diff(t_dense) > 0)
ok("5000 points over 1e-6 μs is still strictly increasing")


# --- 5. validation ------------------------------------------------------------
print("5. validation raises")
BAD = [
    ("dt and n_time_points together", dict(total_time=10.0, dt=1.0, n_time_points=5)),
    ("time_scale with dt", dict(total_time=10.0, dt=1.0, time_scale="log")),
    ("time_scale_tau with dt", dict(total_time=10.0, dt=1.0, time_scale_tau=2.0)),
    ("unknown scale", dict(total_time=10.0, n_time_points=5, time_scale="loglog")),
    ("n_time_points = 1", dict(total_time=10.0, n_time_points=1)),
    ("n_time_points = 0", dict(total_time=10.0, n_time_points=0)),
    ("n_time_points float", dict(total_time=10.0, n_time_points=1.5)),
    ("n_time_points bool", dict(total_time=10.0, n_time_points=True)),
    ("n_time_points str", dict(total_time=10.0, n_time_points="5")),
    ("tau = 0", dict(total_time=10.0, n_time_points=5, time_scale="log", time_scale_tau=0)),
    ("tau < 0", dict(total_time=10.0, n_time_points=5, time_scale="log", time_scale_tau=-1.0)),
    ("total_time = 0", dict(total_time=0.0, n_time_points=5)),
    ("total_time < 0", dict(total_time=-1.0, dt=0.1)),
    ("total_time bool", dict(total_time=True, dt=0.1)),
    ("dt = 0", dict(total_time=10.0, dt=0.0)),
    ("dt > total_time", dict(total_time=10.0, dt=20.0)),
]
for label, keys in BAD:
    try:
        resolve_time_grid(sim(**keys))
    except ValueError:
        continue
    raise AssertionError(f"expected ValueError for: {label} ({keys})")
ok(f"{len(BAD)} malformed key combinations all raise ValueError")

# Every message names the offending yaml key, so the failure is actionable.
try:
    resolve_time_grid(sim(total_time=10.0, n_time_points=1))
except ValueError as exc:
    assert "simulation.n_time_points" in str(exc), str(exc)
ok("messages name the fully-qualified yaml key")

# The non-divisible dt case is reported, not rejected: it is pre-existing
# behaviour that a config may be relying on.
spec = resolve_time_grid(sim(total_time=50.0, dt=0.3))
assert spec["n_steps"] == 166 and not spec["dt_divides_total_time"]
assert resolve_time_grid(sim(total_time=200.0, dt=2.0))["dt_divides_total_time"]
ok("dt_divides_total_time flags the int() truncation without rejecting it")


# --- 6. n_time_steps agrees everywhere ----------------------------------------
print("6. n_time_steps agrees with the grid and with the submit-side estimate")
CASES = [
    sim(total_time=t, dt=d) for t, d in DT_CASES
] + [
    sim(total_time=200.0, n_time_points=101),
    sim(total_time=20.0, n_time_points=8, time_scale="log"),
    sim(total_time=20.0, n_time_points=8, time_scale="log", time_scale_tau=5.0),
    {},
]
for config in CASES:
    assert n_time_steps(config) == len(build_time_grid(config)) - 1, config
ok(f"n_time_steps == len(times) - 1 for {len(CASES)} configs")

try:
    from submit_jobs import estimate_pair_seconds

    for config in CASES:
        config = dict(config)
        config["hpc"] = {"est_s_per_step": 11.0, "est_setup_s": 3.0}
        expected = 3.0 + n_time_steps(config) * 11.0
        assert estimate_pair_seconds(config) == expected, config
    ok("estimate_pair_seconds uses exactly n_time_steps steps")
except ImportError:
    print("  --  estimate_pair_seconds skipped (pyyaml not importable here)")


# --- 7. autocorr snapshot mapping ---------------------------------------------
print("7. autocorr snapshot mapping")


def nearest_steps(times: np.ndarray, snaps) -> set:
    """The mapping used by run_single_job._build_autocorr_inputs."""
    return {int(np.abs(times - float(t)).argmin()) for t in snaps}


for total_time, dt in [(50.0, 1.0), (200.0, 2.0), (20.0, 0.2)]:
    n_steps = int(total_time / dt)
    times = build_time_grid(sim(total_time=total_time, dt=dt))
    snaps = [0.0, total_time / 4, total_time / 2, total_time]
    old = {min(max(int(round(t / dt)), 0), n_steps) for t in snaps}
    assert nearest_steps(times, snaps) == old, (total_time, dt)
ok("nearest-index == the old round(t/dt) on a uniform grid")

# Out-of-range requests clamp to the ends, as the old min/max did.
times = build_time_grid(sim(total_time=50.0, dt=1.0))
assert nearest_steps(times, [-10.0, 1e6]) == {0, 50}
ok("times outside the grid clamp to the first/last step")

# On a log grid the mapping picks the genuinely nearest point.
times = build_time_grid(sim(total_time=20.0, n_time_points=8, time_scale="log"))
for want in [0.0, 2.687, 20.0]:
    idx = nearest_steps(times, [want]).pop()
    assert abs(times[idx] - want) == np.min(np.abs(times - want))
ok("log grid: mapping returns the genuinely nearest grid point")


# --- 8. process_results rejects a mismatched grid -----------------------------
print("8. process_results grid consistency")
try:
    from process_results import _assert_same_time_grid

    t = np.linspace(0.0, 20.0, 11)
    _assert_same_time_grid(t, {14: t.copy(), 15: None}, donor="r1_i13", label="init state")
    _assert_same_time_grid(None, {14: t}, donor="r1_i13", label="init state")
    ok("identical grids (and missing axes) pass")

    for label, other in [
        ("different length", np.linspace(0.0, 20.0, 21)),
        ("same length, different total_time", np.linspace(0.0, 50.0, 11)),
        ("same endpoints, log vs linear", build_time_grid(
            sim(total_time=20.0, n_time_points=11, time_scale="log")
        )),
    ]:
        try:
            _assert_same_time_grid(
                t, {14: other}, donor="r1_i13", label="init state"
            )
        except ValueError:
            continue
        raise AssertionError(f"expected ValueError for: {label}")
    ok("length, total_time and scale mismatches all raise")
except ImportError:
    print("  --  process_results skipped (h5py not importable here)")


# --- 9. e2e (needs dynamite) --------------------------------------------------
def run_e2e() -> None:
    """Run one pair on a log grid and check what lands in the h5 file."""
    import subprocess
    import tempfile

    import h5py
    import yaml

    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(repo, "sim_configs", "local_log_grid_smoke_W10.yaml")
    with open(config_path) as fh:
        config = yaml.safe_load(fh)

    print("9. e2e log-grid run")
    with tempfile.TemporaryDirectory() as tmp:
        config["output"]["output_dir"] = tmp
        config["hpc"]["job_name"] = "time_grid_e2e"
        run_config = os.path.join(tmp, "config.yaml")
        with open(run_config, "w") as fh:
            yaml.safe_dump(config, fh)

        subprocess.run(
            [sys.executable, os.path.join(repo, "run_single_job.py"),
             run_config, "0"],
            check=True, cwd=repo,
        )

        out = os.path.join(tmp, "time_grid_e2e", "r312_i14.h5")
        assert os.path.exists(out), f"no result file at {out}"
        expected = build_time_grid(config)
        with h5py.File(out, "r") as f:
            assert np.array_equal(f["times"][:], expected), "times != build_time_grid"
            ok("h5 times dataset == build_time_grid(config)")

            assert f.attrs["n_time_points"] == len(expected)
            assert f.attrs["n_steps"] == len(expected) - 1
            assert f.attrs["total_time"] == expected[-1]
            assert f.attrs["time_scale"] == "log"
            assert f.attrs["time_scale_tau"] == 1.0
            assert "dt" not in f.attrs, "dt stamped for an n_time_points config"
            ok("grid attrs stamped (n_time_points, n_steps, total_time, time_scale, tau)")

            energy = f["total energy"][:]
            assert len(energy) == len(expected)
            ok(f"observables have {len(expected)} samples, aligned to times")

            # H is time-independent, so <H> is conserved whatever the grid.
            drift = float(np.max(np.abs(energy - energy[0])))
            scale = max(abs(float(energy[0])), 1.0)
            assert drift / scale < 1e-8, f"<H> drifted by {drift} (rel {drift / scale})"
            ok(f"<H> conserved across the log grid (max drift {drift:.3e})")


if __name__ == "__main__":
    if "--e2e" in sys.argv:
        run_e2e()
    else:
        print(
            "\nGrid summaries:\n"
            f"  {describe_time_grid(resolve_time_grid(sim(total_time=200.0, dt=2.0)))}\n"
            f"  {describe_time_grid(resolve_time_grid(sim(total_time=200.0, n_time_points=101)))}\n"
            f"  {describe_time_grid(resolve_time_grid(sim(total_time=20.0, n_time_points=8, time_scale='log')))}"
        )
        print("\n(pass --e2e, inside the dynamite container, for the end-to-end run)")
    print(f"\nAll {len(PASS)} checks passed.")
