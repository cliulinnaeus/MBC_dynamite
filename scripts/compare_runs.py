"""
Compare two batch-mode result directories observable by observable.
==================================================================

Built for GPU-validation runs: re-run a config on different hardware and check
that the physics is unchanged. Works for any pair of batch-init-states result
trees that share realization seeds.

Both runs must start from identical inputs for the comparison to mean anything.
That holds when the config uses ``input.use_saved_state: true`` (init states are
read from disk via ``_load_state``) and the same ``sampling.point_seed``, since
positions and the disorder field come from host-side numpy RNG.

Interpretation: identical inputs and Hamiltonian mean agreement is bounded by
Krylov/SLEPc convergence tolerance and floating-point summation order, not
machine epsilon. Relative deviations around 1e-8 are expected and harmless.
A deviation that is large, structured, or grows with time indicates the two
runs are computing genuinely different dynamics.

Usage:
    python scripts/compare_runs.py <baseline_dir> <candidate_dir> [--tol 1e-6]
"""

import argparse
import os
import sys

import h5py
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from process_results import _load_hdf5_data  # noqa: E402


def load_run(results_dir: str) -> dict[int, dict[str, np.ndarray]]:
    """Load every r{seed}.h5 in a batch-mode results directory, keyed by seed."""
    runs: dict[int, dict[str, np.ndarray]] = {}
    for name in sorted(os.listdir(results_dir)):
        if not name.endswith(".h5") or ".ckpt." in name or not name.startswith("r"):
            continue
        seed = int(name[1:-3])
        with h5py.File(os.path.join(results_dir, name), "r") as f:
            runs[seed] = _load_hdf5_data(f)
    return runs


def deviation(a: np.ndarray, b: np.ndarray) -> tuple[float, float, int]:
    """Return (max_abs_dev, max_rel_dev, argmax_index).

    Relative deviation is normalized by the peak magnitude of the baseline
    observable rather than pointwise, so a value that legitimately crosses zero
    does not manufacture an enormous relative error.
    """
    diff = np.abs(a - b)
    idx = int(np.argmax(diff))
    scale = np.max(np.abs(a))
    rel = diff[idx] / scale if scale > 0 else 0.0
    return float(diff[idx]), float(rel), idx


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    p.add_argument("baseline", help="reference results directory")
    p.add_argument("candidate", help="results directory to check against it")
    p.add_argument(
        "--tol",
        type=float,
        default=1e-6,
        help="relative-deviation threshold for the verdict (default 1e-6)",
    )
    args = p.parse_args()

    base = load_run(args.baseline)
    cand = load_run(args.candidate)

    print("=" * 72)
    print("Run comparison")
    print("=" * 72)
    print(f"Baseline : {args.baseline}  ({len(base)} realizations)")
    print(f"Candidate: {args.candidate}  ({len(cand)} realizations)")

    shared = sorted(set(base) & set(cand))
    only_base = sorted(set(base) - set(cand))
    only_cand = sorted(set(cand) - set(base))
    if only_base:
        print(f"\nWARNING: {len(only_base)} seed(s) only in baseline: {only_base[:10]}")
    if only_cand:
        print(f"WARNING: {len(only_cand)} seed(s) only in candidate: {only_cand[:10]}")
    if not shared:
        print("\nNo shared realization seeds — nothing to compare.")
        return 1
    print(f"Comparing {len(shared)} shared realization(s)\n")

    obs_keys = [k for k in base[shared[0]] if k != "times"]

    # Per-realization worst case, and the disorder-averaged curve, per observable.
    print("-" * 72)
    print(f"{'observable':<22}{'worst |Δ|':>12}{'worst relΔ':>13}{'seed':>7}{'step':>6}"
          f"{'avg relΔ':>12}")
    print("-" * 72)

    worst_overall = 0.0
    rows = []
    for key in obs_keys:
        worst_abs = worst_rel = 0.0
        worst_seed = worst_step = -1
        for seed in shared:
            if key not in cand[seed]:
                print(f"{key:<22}  MISSING in candidate r{seed}")
                continue
            a, b = base[seed][key], cand[seed][key]
            if a.shape != b.shape:
                print(f"{key:<22}  SHAPE MISMATCH r{seed}: {a.shape} vs {b.shape}")
                continue
            d_abs, d_rel, idx = deviation(a, b)
            if d_rel > worst_rel:
                worst_abs, worst_rel, worst_seed, worst_step = d_abs, d_rel, seed, idx

        # Disorder-averaged curve: the quantity that actually enters the physics.
        avg_base = np.mean([base[s][key] for s in shared], axis=0)
        avg_cand = np.mean([cand[s][key] for s in shared if key in cand[s]], axis=0)
        _, avg_rel, _ = deviation(avg_base, avg_cand)

        worst_overall = max(worst_overall, worst_rel, avg_rel)
        rows.append((key, worst_rel, avg_rel))
        print(f"{key:<22}{worst_abs:>12.3e}{worst_rel:>13.3e}"
              f"{worst_seed:>7}{worst_step:>6}{avg_rel:>12.3e}")

    print("-" * 72)

    # Bitwise check — informative, not required. Identical hardware and library
    # versions would give this; different GPUs reordering FP arithmetic will not.
    identical = sum(
        1 for s in shared
        if all(np.array_equal(base[s][k], cand[s].get(k)) for k in obs_keys)
    )
    print(f"\nBitwise-identical realizations: {identical}/{len(shared)}")

    print(f"Worst relative deviation anywhere: {worst_overall:.3e}  (tol {args.tol:.0e})")
    if worst_overall <= args.tol:
        print("\nVERDICT: PASS — runs agree within tolerance. Differences are at the")
        print("         level expected from floating-point reordering / solver tolerance.")
        return 0

    print("\nVERDICT: FAIL — deviation exceeds tolerance. Worst observables:")
    for key, worst_rel, avg_rel in sorted(rows, key=lambda r: -max(r[1], r[2]))[:5]:
        print(f"         {key:<22} per-realization {worst_rel:.3e}  averaged {avg_rel:.3e}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
