"""
Measurement time grid resolution
================================
Single source of truth for the simulation's measurement times, replacing the
``n_steps = int(total_time / dt); times = np.linspace(0, total_time, n_steps + 1)``
idiom that used to be repeated at every evolve site.

Two ways to specify the grid under ``simulation:``, mutually exclusive:

  Option A (legacy, uniform) — reproduces the old expression exactly:

      simulation:
        total_time: 200.0
        dt: 2.0

  Option B (new) — fix the number of points and the spacing law:

      simulation:
        total_time: 200.0
        n_time_points: 101        # total points, INCLUDING t=0 -> 100 steps
        time_scale: linear        # linear | log   (default: linear)
        time_scale_tau: 1.0       # log only, optional, default 1.0

Grids:

  legacy dt   n_steps = int(total_time/dt); linspace(0, total_time, n_steps+1)
  linear      linspace(0, total_time, n_time_points)
  log         tau * expm1(linspace(0, log1p(total_time/tau), n_time_points))

The log form hits t = 0 and t = total_time exactly (no ``t_min`` knob needed) and
is dense at early times, where the post-reset dynamics actually move. ``tau``
sets the curvature: ``tau = 1.0`` is the plain ``expm1(linspace(0, log1p(T), n))``
form, and ``tau >> total_time`` tends to a linear grid.

This module is imported by ``submit_jobs.py``, which runs on the cluster **login
node** with no dynamite and no guaranteed numpy — so numpy is imported inside
``build_time_grid`` only. ``resolve_time_grid`` / ``n_time_steps`` are stdlib-only
and give the step count the SLURM sizing model needs.
"""

from typing import Any, Optional

TIME_SCALES = ("linear", "log")

# Historical defaults, preserved for configs that predate the new keys. These
# used to be re-spelled independently in run_single_job.py (twice) and
# submit_jobs.py (twice); they now live here only.
DEFAULT_TOTAL_TIME = 20.0
DEFAULT_DT = 0.02
DEFAULT_TIME_SCALE = "linear"
DEFAULT_TIME_SCALE_TAU = 1.0


def _require_positive_number(value: Any, key: str) -> float:
    """Reject bools/strings/non-positives with a message naming the yaml key."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"simulation.{key} must be a number; got {value!r}")
    out = float(value)
    if not out > 0:
        raise ValueError(f"simulation.{key} must be > 0; got {out}")
    return out


def resolve_time_grid(config: dict) -> dict:
    """Validate the time-grid keys and return the resolved specification.

    Parameters
    ----------
    config : dict
        The **whole** config dict (not the ``simulation:`` sub-dict), matching
        the convention of ``resolve_reset_seed`` / ``resolve_reset_epsilon`` in
        ``dynamite_simulation.py``.

    Returns
    -------
    dict
        Keys: ``mode`` (``"dt"`` or ``"n_points"``), ``total_time``, ``dt``
        (``None`` in ``n_points`` mode), ``n_time_points``, ``n_steps``,
        ``time_scale``, ``time_scale_tau``, ``uniform`` (bool).

    Raises
    ------
    ValueError
        On any malformed or mutually exclusive combination of keys.
    """
    sim = config.get("simulation", {}) or {}

    total_time = _require_positive_number(
        sim.get("total_time", DEFAULT_TOTAL_TIME), "total_time"
    )

    has_dt = "dt" in sim
    has_n_points = "n_time_points" in sim
    if has_dt and has_n_points:
        raise ValueError(
            "simulation.dt and simulation.n_time_points are mutually exclusive: "
            "dt is the legacy uniform spec, n_time_points (+ time_scale) the new "
            "one. Pick one."
        )

    scale_keys = [k for k in ("time_scale", "time_scale_tau") if k in sim]
    if scale_keys and not has_n_points:
        raise ValueError(
            f"simulation.{scale_keys[0]} requires simulation.n_time_points; it has "
            "no effect on the legacy simulation.dt grid (which is always uniform)."
        )

    time_scale = sim.get("time_scale", DEFAULT_TIME_SCALE)
    if time_scale not in TIME_SCALES:
        raise ValueError(
            f"simulation.time_scale must be one of {TIME_SCALES}; got {time_scale!r}"
        )

    tau = _require_positive_number(
        sim.get("time_scale_tau", DEFAULT_TIME_SCALE_TAU), "time_scale_tau"
    )

    if has_n_points:
        n_time_points = sim["n_time_points"]
        if isinstance(n_time_points, bool) or not isinstance(n_time_points, int):
            raise ValueError(
                f"simulation.n_time_points must be an int; got {n_time_points!r}"
            )
        if n_time_points < 2:
            raise ValueError(
                "simulation.n_time_points must be >= 2 (it counts t=0 plus at "
                f"least one evolved point); got {n_time_points}"
            )
        return {
            "mode": "n_points",
            "total_time": total_time,
            "dt": None,
            "n_time_points": n_time_points,
            "n_steps": n_time_points - 1,
            "time_scale": time_scale,
            "time_scale_tau": tau,
            "uniform": time_scale == "linear",
            "dt_divides_total_time": True,  # not applicable; kept for a uniform key set
        }

    dt = _require_positive_number(sim.get("dt", DEFAULT_DT), "dt")
    # int() truncation is load-bearing: it is what the pre-existing grid did, and
    # every checked-in config's step count was derived from it.
    n_steps = int(total_time / dt)
    if n_steps < 1:
        raise ValueError(
            f"simulation.dt ({dt}) is larger than simulation.total_time "
            f"({total_time}): int(total_time/dt) = 0, so nothing would be evolved."
        )
    return {
        "mode": "dt",
        "total_time": total_time,
        "dt": dt,
        "n_time_points": n_steps + 1,
        "n_steps": n_steps,
        "time_scale": "linear",
        "time_scale_tau": DEFAULT_TIME_SCALE_TAU,
        "uniform": True,
        # False means the truncation above dropped a partial tail step, so the
        # evolution stops at n_steps*dt while the times axis is labelled up to
        # total_time. Pre-existing behaviour; callers surface it as a warning.
        "dt_divides_total_time": abs(total_time - n_steps * dt) <= 1e-9 * total_time,
    }


def n_time_steps(config: dict) -> int:
    """Number of evolution steps, i.e. ``len(build_time_grid(config)) - 1``.

    Stdlib-only, so ``submit_jobs.py`` can size chunks on the login node without
    numpy or dynamite.
    """
    return resolve_time_grid(config)["n_steps"]


def build_time_grid(config: dict, spec: Optional[dict] = None):
    """Build the measurement time array.

    Parameters
    ----------
    config : dict
        Whole config dict.
    spec : dict, optional
        A previously resolved spec from ``resolve_time_grid``, to avoid
        re-validating. Resolved from ``config`` when omitted.

    Returns
    -------
    np.ndarray
        Shape ``(n_steps + 1,)``, strictly increasing, ``times[0] == 0.0`` and
        ``times[-1] == total_time``.

    Raises
    ------
    ValueError
        If the resulting grid is not strictly increasing. Reachable with a log
        grid whose ``n_time_points`` is large enough that neighbouring points
        collide in float64 — that would hand ``evolve()`` a zero-length step.
    """
    import numpy as np

    if spec is None:
        spec = resolve_time_grid(config)

    total_time = spec["total_time"]

    if spec["mode"] == "dt":
        # Byte-for-byte the historical expression -> legacy configs are
        # bit-identical.
        times = np.linspace(0, total_time, spec["n_steps"] + 1)
    elif spec["time_scale"] == "linear":
        times = np.linspace(0.0, total_time, spec["n_time_points"])
    else:
        tau = spec["time_scale_tau"]
        times = tau * np.expm1(
            np.linspace(0.0, np.log1p(total_time / tau), spec["n_time_points"])
        )
        # expm1/log1p are exact at 0 but the round trip through the multiply can
        # miss total_time in the last bits; pin the endpoint so downstream
        # cycle-stitching stays exact.
        times[-1] = total_time

    if not np.all(np.diff(times) > 0):
        n_dup = int(np.sum(np.diff(times) <= 0))
        raise ValueError(
            f"time grid is not strictly increasing: {n_dup} of "
            f"{len(times) - 1} steps have length <= 0. The requested "
            f"n_time_points ({spec['n_time_points']}) is too dense for "
            f"total_time={total_time} on the {spec['time_scale']} scale "
            f"(tau={spec['time_scale_tau']}). Lower n_time_points or raise "
            "time_scale_tau."
        )

    return times


def build_evolve_times(config: dict, spec: Optional[dict] = None):
    """The grid to hand the simulate methods, or ``None`` to use the legacy path.

    Returns ``None`` for a legacy ``dt`` config, so ``_resolve_times`` in
    ``dynamite_simulation`` takes its historical branch and steps by the
    **literal** ``dt``.

    This is not a cosmetic distinction. ``np.diff(np.linspace(0, T, n+1))`` does
    not reproduce ``dt``: for ``dt = 0.2`` over 100 steps it takes 8 distinct
    values in the last bits, and for ``dt = 0.02`` over 1000 steps, 12. Handing
    the grid to ``evolve()`` on a legacy config would therefore perturb every
    existing result. Only an ``n_time_points`` config, whose grid is the
    definition rather than a derived array, passes its times through.
    """
    if spec is None:
        spec = resolve_time_grid(config)
    if spec["mode"] == "dt":
        return None
    return build_time_grid(config, spec)


def describe_time_grid(spec: dict) -> str:
    """One-line human-readable summary of a resolved spec, for logs and reports."""
    if spec["mode"] == "dt":
        return (
            f"{spec['n_steps']} steps, dt={spec['dt']} μs (uniform), "
            f"total={spec['total_time']} μs"
        )
    tail = f", tau={spec['time_scale_tau']}" if spec["time_scale"] == "log" else ""
    return (
        f"{spec['n_steps']} steps, {spec['n_time_points']} time points, "
        f"{spec['time_scale']} scale{tail}, total={spec['total_time']} μs"
    )
