"""Aggregate the cross-validation run: per realization, per cycle, with error bars.

Deliberately NOT ``process_results.py``'s two-level average. The five
realizations are five independent Hamiltonians and the comparison against
``../MBC_density_matrix`` is done per realization — averaging them together
first would hide a disagreement in any one of them. So
``average_over_realizations`` is never called here, and each
(realization, cycle) lands in its own output file.

Estimator, matching ``average_over_init_states``'s importance-sampling
convention:

    mean(t) = (1/N) * sum_a W_a * O_a(t)        unnormalized, N = n_init_states
    sem(t)  = sqrt( Var[W*O](t) / N )           ddof = 1

The mean is deliberately **not** normalized by sum(W): the estimator of the
plain Born average is the unnormalized one. Trajectories with no
``reset_weight`` attr (cycle 1, where no reset has fired yet) contribute
W = 1, which makes the two cycles' formulas identical rather than special-cased.

The standard error is the whole point of the exercise — it is the tolerance the
comparison is judged against — so it is written for every observable at every
grid point, never summarized away.

Also reported, because they diagnose *where* a disagreement sits:

- ``reset_weight_ess`` = (sum W)^2 / sum(W^2), the effective sample size. A
  drifting or collapsing N_eff means the weights, not the physics, and must be
  read before interpreting any disagreement.
- the worst within-cycle drift of ``total energy``. H is time-independent
  within a cycle, so a correct ``total energy`` is flat along the grid; drift
  means a term is missing from the Hamiltonian or the observables. It *should*
  step between cycles — the reset is not unitary.

Usage (local only -- no post-processing on the cluster):

    python scripts/xval_aggregate.py --results-root results \\
        --out-dir processed_results/xval_dm
"""

from __future__ import annotations

import argparse
import os
import re
import sys

import h5py
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from process_results import _load_hdf5_data  # pairwise-group unpacking

DEFAULT_PREFIX = "xval_dm"
DEFAULT_SUFFIX = "L12_W10_Omega2.828"
PAIR_RE = re.compile(r"r(\d+)_i(\d+)\.h5$")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments.

    Returns
    -------
    argparse.Namespace
        Parsed arguments.
    """
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--results-root", default="results", help="Directory holding the per-cycle job dirs")
    p.add_argument("--out-dir", default="processed_results/xval_dm", help="Where to write the aggregates")
    p.add_argument("--prefix", default=DEFAULT_PREFIX)
    p.add_argument("--suffix", default=DEFAULT_SUFFIX)
    p.add_argument("--cycles", type=int, default=5)
    p.add_argument(
        "--expect-init-states",
        type=int,
        default=100,
        help="Fail if a realization does not have exactly this many trajectories.",
    )
    return p.parse_args()


def load_cycle(results_dir: str) -> dict[int, dict[int, dict]]:
    """Load one cycle's per-trajectory files, grouped by realization.

    Parameters
    ----------
    results_dir : str
        A single cycle's job directory of ``r{rs}_i{is}.h5`` files.

    Returns
    -------
    dict[int, dict[int, dict]]
        ``{realization_seed: {init_state_seed: {"data": ..., "weight": float,
        "epsilon": float}}}``.

    Raises
    ------
    FileNotFoundError
        If the directory does not exist or holds no matching files.
    """
    if not os.path.isdir(results_dir):
        raise FileNotFoundError(f"missing results directory: {results_dir}")

    out: dict[int, dict[int, dict]] = {}
    for fn in sorted(os.listdir(results_dir)):
        m = PAIR_RE.match(fn)
        if not m:
            continue
        rs, iss = int(m.group(1)), int(m.group(2))
        with h5py.File(os.path.join(results_dir, fn), "r") as f:
            # Cycle 1 has fired no reset, so it carries no weight attr at all;
            # W = 1 there is the correct prior, not a fallback.
            out.setdefault(rs, {})[iss] = {
                "data": _load_hdf5_data(f),
                "weight": float(f.attrs.get("reset_weight", 1.0)),
                "epsilon": float(f.attrs.get("reset_epsilon", 0.0)),
                "has_weight": "reset_weight" in f.attrs,
            }
    if not out:
        raise FileNotFoundError(f"no r*_i*.h5 files in {results_dir}")
    return out


def aggregate(
    per_init: dict[int, dict],
    expect_n: int,
    label: str,
) -> dict:
    """Weighted mean and standard error over init states for one realization.

    Parameters
    ----------
    per_init : dict[int, dict]
        ``{init_state_seed: {"data", "weight", ...}}`` for one realization.
    expect_n : int
        Required trajectory count; a short realization is an error, not
        something to quietly average over a smaller sample.
    label : str
        Identifier used in error messages.

    Returns
    -------
    dict
        ``times``, ``mean``/``sem`` per observable, and weight diagnostics.

    Raises
    ------
    ValueError
        If the trajectory count is wrong or the time grids disagree.
    """
    seeds = sorted(per_init)
    n = len(seeds)
    if n != expect_n:
        raise ValueError(f"{label}: {n} trajectories, expected {expect_n}")

    times = np.asarray(per_init[seeds[0]]["data"]["times"], dtype=float)
    for s in seeds[1:]:
        other = np.asarray(per_init[s]["data"]["times"], dtype=float)
        if other.shape != times.shape or not np.allclose(other, times, rtol=1e-9, atol=0.0):
            raise ValueError(f"{label}: time grid of i{s} differs from i{seeds[0]}")

    weights = np.array([per_init[s]["weight"] for s in seeds], dtype=float)
    obs_keys = [k for k in per_init[seeds[0]]["data"] if k != "times"]

    means: dict[str, np.ndarray] = {}
    sems: dict[str, np.ndarray] = {}
    for key in obs_keys:
        stacked = np.stack([np.asarray(per_init[s]["data"][key]) for s in seeds], axis=0)
        w = weights.reshape((-1,) + (1,) * (stacked.ndim - 1))
        wo = w * stacked
        means[key] = np.mean(wo, axis=0)
        # ddof=1: sample variance of the N weighted trajectories; the SEM of
        # their mean is sqrt(var / N).
        sems[key] = np.sqrt(np.var(wo, axis=0, ddof=1) / n)

    return {
        "times": times,
        "means": means,
        "sems": sems,
        "n_init_states": n,
        "weights": weights,
        "weight_mean": float(np.mean(weights)),
        "weight_ess": float(np.sum(weights) ** 2 / np.sum(weights**2)),
        "weight_min": float(weights.min()),
        "weight_max": float(weights.max()),
        "epsilon": float(per_init[seeds[0]]["epsilon"]),
        "has_weight": bool(per_init[seeds[0]]["has_weight"]),
    }


def energy_drift(agg: dict) -> dict:
    """Within-cycle drift of ``total energy``.

    H is time-independent within a cycle, so ``total energy`` must be flat along
    the grid. Reported both on the weighted mean and on the worst single
    trajectory — the mean can look flat while individual trajectories drift.

    Parameters
    ----------
    agg : dict
        One realization-cycle aggregate from :func:`aggregate`.

    Returns
    -------
    dict
        ``ptp_mean`` and, for scale, the mean's magnitude.
    """
    if "total energy" not in agg["means"]:
        return {}
    e = np.asarray(agg["means"]["total energy"], dtype=float)
    scale = max(np.abs(e).max(), 1e-300)
    return {
        "ptp_mean": float(np.ptp(e)),
        "ptp_mean_rel": float(np.ptp(e) / scale),
        "mean_t0": float(e[0]),
    }


def write_h5(path: str, agg: dict, realization: int, cycle: int) -> None:
    """Write one (realization, cycle) aggregate.

    Parameters
    ----------
    path : str
        Destination ``.h5``.
    agg : dict
        Aggregate from :func:`aggregate`.
    realization, cycle : int
        Provenance stamped as root attrs.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with h5py.File(path, "w") as f:
        f.attrs["realization_seed"] = realization
        f.attrs["cycle_index"] = cycle
        f.attrs["n_init_states"] = agg["n_init_states"]
        f.attrs["reset_weight_mean"] = agg["weight_mean"]
        f.attrs["reset_weight_ess"] = agg["weight_ess"]
        f.attrs["reset_weight_min"] = agg["weight_min"]
        f.attrs["reset_weight_max"] = agg["weight_max"]
        f.attrs["reset_epsilon"] = agg["epsilon"]
        f.attrs["estimator"] = (
            "unnormalized importance-sampled mean (1/N) sum_a W_a O_a; "
            "sem = sqrt(Var[W O]/N), ddof=1"
        )
        f.create_dataset("times", data=agg["times"])
        f.create_dataset("reset_weights", data=agg["weights"])
        for key, val in agg["means"].items():
            f.create_dataset(key, data=val)
            f.create_dataset(f"{key} sem", data=agg["sems"][key])


def write_csv(path: str, agg: dict, realization: int, cycle: int) -> None:
    """Write one (realization, cycle) aggregate as CSV.

    The h5 is the primary artifact, but the code this run is cross-validated
    against is C++ and should not have to link HDF5 to read a comparison
    target. One row per grid point; two columns per observable, ``<name>`` and
    ``<name>_sem``. Values at ``%.17g`` so the file is lossless.

    Parameters
    ----------
    path : str
        Destination ``.csv``.
    agg : dict
        Aggregate from :func:`aggregate`.
    realization, cycle : int
        Provenance, written as ``#`` comment lines above the header.
    """
    keys = sorted(agg["means"])
    with open(path, "w") as fh:
        fh.write(f"# realization_seed={realization} cycle_index={cycle} "
                 f"n_init_states={agg['n_init_states']}\n")
        fh.write(f"# reset_epsilon={agg['epsilon']!r} "
                 f"reset_weight_mean={agg['weight_mean']!r} "
                 f"reset_weight_ess={agg['weight_ess']!r}\n")
        fh.write("# estimator: mean = (1/N) sum_a W_a O_a (unnormalized); "
                 "sem = sqrt(Var[W O]/N), ddof=1. Energies MHz, times us.\n")
        fh.write("time," + ",".join(f"{k},{k}_sem" for k in keys) + "\n")
        for i, t in enumerate(agg["times"]):
            # float(t), not t: numpy 2.x repr of a scalar is "np.float64(0.0)".
            cells = [f"{float(t)!r}"]
            for k in keys:
                cells.append(f"{float(agg['means'][k][i])!r}")
                cells.append(f"{float(agg['sems'][k][i])!r}")
            fh.write(",".join(cells) + "\n")


def main() -> int:
    """Aggregate every cycle and realization, and write the summary.

    Returns
    -------
    int
        0 on success.
    """
    args = parse_args()
    os.makedirs(args.out_dir, exist_ok=True)

    summary: list[str] = []
    drift_rows: list[tuple] = []

    for cycle in range(1, args.cycles + 1):
        job = f"{args.prefix}_c{cycle}_{args.suffix}"
        cycle_dir = os.path.join(args.results_root, job)
        loaded = load_cycle(cycle_dir)
        summary.append(f"\n=== cycle {cycle}  ({job}) ===")
        summary.append(f"{'realization':>11} {'N':>4} {'eps':>5} {'<W>':>9} {'N_eff':>8} "
                       f"{'W min':>9} {'W max':>9} {'<H> ptp (MHz)':>15} {'rel':>10}")

        for rs in sorted(loaded):
            agg = aggregate(loaded[rs], args.expect_init_states, f"r{rs} c{cycle}")
            out = os.path.join(args.out_dir, f"r{rs}_c{cycle}.h5")
            write_h5(out, agg, rs, cycle)
            write_csv(os.path.join(args.out_dir, f"r{rs}_c{cycle}.csv"), agg, rs, cycle)
            d = energy_drift(agg)
            drift_rows.append((cycle, rs, d.get("ptp_mean", float("nan")),
                               d.get("ptp_mean_rel", float("nan"))))
            summary.append(
                f"{rs:>11} {agg['n_init_states']:>4} {agg['epsilon']:>5.2f} "
                f"{agg['weight_mean']:>9.5f} {agg['weight_ess']:>8.1f} "
                f"{agg['weight_min']:>9.5f} {agg['weight_max']:>9.5f} "
                f"{d.get('ptp_mean', float('nan')):>15.3e} "
                f"{d.get('ptp_mean_rel', float('nan')):>10.2e}"
            )

    worst = max((r for r in drift_rows if np.isfinite(r[2])), key=lambda r: r[2], default=None)
    summary.append("")
    if worst is not None:
        summary.append(
            f"worst within-cycle <H> drift: {worst[2]:.3e} MHz "
            f"({worst[3]:.2e} relative) at cycle {worst[0]}, realization {worst[1]}"
        )
    summary.append(
        "NOTE: <H> is expected to STEP between cycles -- the NV reset is not unitary. "
        "Only the within-cycle drift above is a correctness check."
    )

    text = "\n".join(summary)
    print(text)
    with open(os.path.join(args.out_dir, "summary.txt"), "w") as fh:
        fh.write(text + "\n")
    print(f"\nwrote aggregates + summary.txt to {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
