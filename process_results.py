"""
Post-processing utilities for NV-P1 simulation results.
=======================================================

This module provides functions for loading and aggregating HDF5 output files
from batch simulations. Supports two input formats:

1. Default mode files: r{seed}_i{seed}.h5 (one per realization+init_state)
   - Requires two-level averaging: init states, then realizations.

2. Batch-init-states mode files: r{seed}.h5 (one per realization, pre-averaged)
   - Requires only realization averaging.

The format is auto-detected based on filenames.

Usage:
    from process_results import process_batch_results

    init_avg, full_avg = process_batch_results(
        "results/MBC_batch_check",
        save_dir="processed_results"
    )
"""

import os
import re
from collections import defaultdict
from typing import Optional

import h5py
import numpy as np


def detect_result_format(results_dir: str) -> str:
    """
    Detect whether results are from default or batch-init-states mode.

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files.

    Returns
    -------
    str
        "default" if files match r{seed}_i{seed}.h5 pattern,
        "batched" if files match r{seed}.h5 pattern.

    Raises
    ------
    FileNotFoundError
        If results_dir does not exist.
    ValueError
        If no valid HDF5 files are found or formats are mixed.
    """
    if not os.path.isdir(results_dir):
        raise FileNotFoundError(f"Directory not found: {results_dir}")

    default_pattern = re.compile(r"r\d+_i\d+\.h5$")
    batched_pattern = re.compile(r"r\d+\.h5$")

    has_default = False
    has_batched = False

    for filename in os.listdir(results_dir):
        if default_pattern.match(filename):
            has_default = True
        elif batched_pattern.match(filename):
            has_batched = True

    if has_default and has_batched:
        raise ValueError(
            f"Mixed file formats in {results_dir}: found both "
            "r{{seed}}_i{{seed}}.h5 and r{{seed}}.h5 files"
        )
    if has_default:
        return "default"
    if has_batched:
        return "batched"
    raise ValueError(f"No valid HDF5 files found in {results_dir}")


def _assert_same_time_grid(
    donor_times: Optional[np.ndarray],
    others: dict,
    donor: str,
    label: str,
) -> None:
    """Fail if any file's time axis differs from the donor's.

    The averaging below is positional and copies ``times`` from whichever file
    happened to come first out of ``os.listdir``. Two runs with the same number
    of time points but a different ``total_time`` or ``time_scale`` used to be
    averaged together silently under the wrong axis; ``np.stack`` only catches a
    length mismatch, and then only with an opaque numpy error.

    Parameters
    ----------
    donor_times : np.ndarray or None
        The axis that will be copied into the output. ``None`` skips the check
        (nothing to compare against).
    others : dict
        ``{key: times_or_None}`` for every other file in the average; the key is
        used in the error message.
    donor, label : str
        Identifier of the donor file and of the axis being averaged over, for
        the error message.
    """
    if donor_times is None:
        return
    donor_times = np.asarray(donor_times, dtype=float)
    for key, other in others.items():
        if other is None:
            continue
        other = np.asarray(other, dtype=float)
        if other.shape == donor_times.shape and np.allclose(
            other, donor_times, rtol=1e-9, atol=0.0
        ):
            continue
        raise ValueError(
            f"time grid mismatch across {label}s: {donor} has "
            f"{len(donor_times)} points ending at {donor_times[-1]:.6g} μs, but "
            f"{label} {key} has {len(other)} points ending at "
            f"{other[-1]:.6g} μs. Averaging these would label one run's data "
            "with the other's time axis — separate the runs by directory."
        )


# Autocorrelation keys produced by _load_hdf5_data from the /autocorr/ group.
#   data:  "autocorr default C"  (n_snap, n_t') complex
#          "autocorr pairwise C" (n_snap, n_comp, n_pairs, n_t') complex
#   axes:  identical across files; copied (after an equality check), never averaged.
AUTOCORR_DEFAULT_KEY = "autocorr default C"
AUTOCORR_PAIRWISE_KEY = "autocorr pairwise C"
AUTOCORR_AXIS_KEYS = (
    "autocorr tprime",                # (n_t',) us
    "autocorr snapshot_times",        # (n_snap,) us
    "autocorr pairwise components",   # (n_comp,) S2
    "autocorr pairwise pairs",        # (n_pairs, 2) int
)
# Every key that is an axis rather than an observable.
AXIS_KEYS = ("times",) + AUTOCORR_AXIS_KEYS


def _assert_same_axes(first: dict, others: dict, donor: str, label: str) -> None:
    """Check the time axis and every autocorr axis agree across files before averaging.

    ``times`` uses :func:`_assert_same_time_grid` (float tolerance, μs message); the
    autocorr axes are compared exactly for non-float dtypes and with the same rtol for
    floats, so a t' grid or snapshot-time mismatch can never be averaged under one label.
    """
    _assert_same_time_grid(
        first.get("times"), {k: v.get("times") for k, v in others.items()},
        donor=donor, label=label,
    )
    for key in AUTOCORR_AXIS_KEYS:
        ref = first.get(key)
        for other_key, other in others.items():
            val = other.get(key)
            if ref is None and val is None:
                continue
            if ref is None or val is None:
                raise ValueError(
                    f"'{key}' present in only some {label}s ({donor} vs {other_key}); "
                    "autocorr and non-autocorr runs cannot be averaged together."
                )
            ref_a, val_a = np.asarray(ref), np.asarray(val)
            if ref_a.dtype.kind == "f":
                same = ref_a.shape == val_a.shape and np.allclose(
                    ref_a, val_a, rtol=1e-9, atol=0.0)
            else:
                same = np.array_equal(ref_a, val_a)
            if not same:
                raise ValueError(
                    f"'{key}' differs across {label}s: {donor} vs {other_key}. "
                    "Separate the runs by directory."
                )


def _load_hdf5_data(f: h5py.File) -> dict[str, np.ndarray]:
    """Load all datasets from an HDF5 file, including pairwise and autocorr groups.

    Flat root-level datasets are loaded as-is. Pairwise groups under
    /pairwise/NV-P1/ and /pairwise/P1-P1/ are unpacked into individual
    keyed arrays (e.g., 'NV-P1 pair (0,1)', 'P1-P1 ZZ pair (1,2)').
    The /autocorr/ group is unpacked into the AUTOCORR_* keys above.
    """
    data: dict[str, np.ndarray] = {}

    for key in f.keys():
        if key == "pairwise":
            continue
        item = f[key]
        if isinstance(item, h5py.Dataset):
            data[key] = item[:]

    if "pairwise" in f:
        pw = f["pairwise"]
        if "NV-P1" in pw:
            grp = pw["NV-P1"]
            pairs = grp.attrs["pairs"]
            zz_matrix = grp["ZZ"][:]
            for row_idx, (i, j) in enumerate(pairs):
                data[f"NV-P1 pair ({i},{j})"] = zz_matrix[row_idx]

        if "P1-P1" in pw:
            grp = pw["P1-P1"]
            if "ZZ" in grp:
                pairs_zz = grp.attrs["pairs_ZZ"]
                zz_matrix = grp["ZZ"][:]
                for row_idx, (i, j) in enumerate(pairs_zz):
                    data[f"P1-P1 ZZ pair ({i},{j})"] = zz_matrix[row_idx]
            if "pm" in grp:
                pairs_pm = grp.attrs["pairs_pm"]
                pm_matrix = grp["pm"][:]
                for row_idx, (i, j) in enumerate(pairs_pm):
                    data[f"P1-P1 pm pair ({i},{j})"] = pm_matrix[row_idx]

    if "autocorr" in f:
        ac = f["autocorr"]
        data["autocorr tprime"] = ac["tprime"][:]
        data["autocorr snapshot_times"] = ac["snapshot_times"][:]
        if "default" in ac:
            data[AUTOCORR_DEFAULT_KEY] = ac["default"]["C"][:]
        if "pairwise" in ac:
            pw = ac["pairwise"]
            data[AUTOCORR_PAIRWISE_KEY] = pw["C"][:]
            data["autocorr pairwise components"] = pw["components"][:]
            data["autocorr pairwise pairs"] = pw["pairs"][:]

    return data


def load_results_from_directory(
    results_dir: str,
) -> dict[int, dict[int, dict[str, np.ndarray]]]:
    """
    Load all HDF5 result files from a directory (default mode).

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files (e.g., "results/MBC_batch_check").
        Files are expected to follow naming convention: r{realization_seed}_i{init_state_seed}.h5

    Returns
    -------
    dict[int, dict[int, dict[str, np.ndarray]]]
        Nested dictionary structure:
        {realization_seed: {init_state_seed: {"times": array, "obs1": array, ...}}}

    Raises
    ------
    FileNotFoundError
        If results_dir does not exist.
    ValueError
        If no valid HDF5 files are found.
    """
    if not os.path.isdir(results_dir):
        raise FileNotFoundError(f"Directory not found: {results_dir}")

    # Pattern to match filenames like r309_i14.h5
    pattern = re.compile(r"r(\d+)_i(\d+)\.h5$")

    results: dict[int, dict[int, dict[str, np.ndarray]]] = defaultdict(dict)
    file_count = 0

    for filename in os.listdir(results_dir):
        match = pattern.match(filename)
        if match:
            realization_seed = int(match.group(1))
            init_state_seed = int(match.group(2))

            filepath = os.path.join(results_dir, filename)

            with h5py.File(filepath, "r") as f:
                data = _load_hdf5_data(f)
                # Importance-sampling provenance. Reserved "_reset*" keys
                # (never valid observable names) — consumed and stripped by
                # average_over_init_states. Absent attr = legacy file, W = 1.
                if "reset_weight" in f.attrs:
                    data["_reset_weight"] = float(f.attrs["reset_weight"])
                    data["_reset_epsilon"] = float(f.attrs.get("reset_epsilon", 0.0))
                results[realization_seed][init_state_seed] = data

            file_count += 1

    if file_count == 0:
        raise ValueError(f"No valid HDF5 files found in {results_dir}")

    print(f"Loaded {file_count} files from {results_dir}")
    print(f"  Realizations: {len(results)}")
    print(f"  Init states per realization: {len(next(iter(results.values())))}")

    return dict(results)


def load_batched_results_from_directory(
    results_dir: str,
) -> dict[int, dict[str, np.ndarray]]:
    """
    Load HDF5 result files from batch-init-states mode.

    These files are already averaged over init states at simulation time.

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files.
        Files follow naming convention: r{realization_seed}.h5

    Returns
    -------
    dict[int, dict[str, np.ndarray]]
        Dictionary keyed by realization_seed:
        {realization_seed: {"times": array, "obs1": array, ...}}

    Raises
    ------
    FileNotFoundError
        If results_dir does not exist.
    ValueError
        If no valid HDF5 files are found.
    """
    if not os.path.isdir(results_dir):
        raise FileNotFoundError(f"Directory not found: {results_dir}")

    pattern = re.compile(r"r(\d+)\.h5$")

    results: dict[int, dict[str, np.ndarray]] = {}
    file_count = 0

    for filename in os.listdir(results_dir):
        match = pattern.match(filename)
        if match:
            realization_seed = int(match.group(1))
            filepath = os.path.join(results_dir, filename)

            with h5py.File(filepath, "r") as f:
                results[realization_seed] = _load_hdf5_data(f)

            file_count += 1

    if file_count == 0:
        raise ValueError(f"No valid HDF5 files found in {results_dir}")

    print(f"Loaded {file_count} batched files from {results_dir}")
    print(f"  Realizations: {len(results)}")

    return results


def average_over_init_states(
    results: dict[int, dict[int, dict[str, np.ndarray]]],
) -> dict[int, dict[str, np.ndarray]]:
    """
    Average observables over initial state seeds for each realization.

    Parameters
    ----------
    results : dict[int, dict[int, dict[str, np.ndarray]]]
        Nested dictionary from load_results_from_directory().

    Returns
    -------
    dict[int, dict[str, np.ndarray]]
        Dictionary keyed by realization_seed, where each value contains:
        {"times": array, "obs1": array, "obs2": array, ...}
        All observable arrays are averaged over init_state_seeds.

    Notes
    -----
    - "times" array is not averaged (assumed identical across init states).
    - All other datasets are averaged element-wise.
    - Importance sampling: when any file carries a "_reset_weight" key
      (from the h5 attr of the same name), the average becomes the
      unnormalized IS estimator (1/N) * sum_a W_a * O_a — deliberately NOT
      normalized by sum(W). Files without the key contribute W = 1.
      Per-realization diagnostics are added: "reset_weight_mean" (should
      approach 1), "reset_weight_ess" = (sum W)^2 / sum(W^2), and
      "reset_weight_n", plus per-observable sample variance of W*O under
      "var_WO <name>". Weightless directories produce byte-identical output
      to the pre-IS code path with none of these keys.
    """
    init_averaged: dict[int, dict[str, np.ndarray]] = {}

    for realization_seed, init_states_data in results.items():
        # Get list of all init state results for this realization
        init_state_seeds = list(init_states_data.keys())
        n_init_states = len(init_state_seeds)

        # Importance-sampling weights (reserved "_reset*" keys from the
        # loader). Missing key = legacy trajectory, W = 1.
        has_weights = any(
            "_reset_weight" in init_states_data[s] for s in init_state_seeds
        )
        weights = np.array(
            [init_states_data[s].get("_reset_weight", 1.0) for s in init_state_seeds]
        )

        # Get observable keys from first init state
        first_data = init_states_data[init_state_seeds[0]]
        obs_keys = list(first_data.keys())

        averaged_data: dict[str, np.ndarray] = {}

        _assert_same_axes(
            first_data,
            {s: init_states_data[s] for s in init_state_seeds[1:]},
            donor=f"r{realization_seed}_i{init_state_seeds[0]}",
            label="init state",
        )

        for key in obs_keys:
            if key in AXIS_KEYS:
                # Axes are identical (checked just above), just copy
                averaged_data[key] = first_data[key].copy()
            elif key.startswith("_reset"):
                continue  # provenance, not an observable
            else:
                # Stack and average over init states
                stacked = np.stack(
                    [init_states_data[s][key] for s in init_state_seeds],
                    axis=0,
                )
                if has_weights:
                    # Unnormalized IS estimator: (1/N) sum_a W_a * O_a.
                    w = weights.reshape((-1,) + (1,) * (stacked.ndim - 1))
                    wo = w * stacked
                    averaged_data[key] = np.mean(wo, axis=0)
                    averaged_data[f"var_WO {key}"] = np.var(wo, axis=0, ddof=1)
                else:
                    averaged_data[key] = np.mean(stacked, axis=0)

        if has_weights:
            averaged_data["reset_weight_mean"] = np.asarray(np.mean(weights))
            averaged_data["reset_weight_ess"] = np.asarray(
                np.sum(weights) ** 2 / np.sum(weights**2)
            )
            averaged_data["reset_weight_n"] = np.asarray(float(len(weights)))

        init_averaged[realization_seed] = averaged_data

    print(f"Averaged over init states: {n_init_states} states per realization")

    return init_averaged


def average_over_realizations(
    init_averaged: dict[int, dict[str, np.ndarray]],
    save_path: str | None = None,
) -> dict[str, np.ndarray]:
    """
    Average observables over realization seeds.

    Parameters
    ----------
    init_averaged : dict[int, dict[str, np.ndarray]]
        Dictionary from average_over_init_states() or load_batched_results_from_directory().
    save_path : str | None, optional
        If provided, save results to this HDF5 file path.
        Directory will be created if it doesn't exist.
        Default is None (no saving).

    Returns
    -------
    dict[str, np.ndarray]
        Dictionary containing:
        {"times": array, "obs1": array, "obs2": array, ...}
        All observable arrays are averaged over realization_seeds.

    Notes
    -----
    - "times" array is not averaged (assumed identical across realizations).
    - When save_path is provided, saves to HDF5 with flat structure:
      - Datasets: times, obs1, obs2, ...
      - Attributes: n_realizations (metadata)
    - Importance-sampling diagnostics from average_over_init_states
      ("reset_weight_mean", "reset_weight_ess", "reset_weight_n",
      "var_WO <name>") flow through the generic per-key mean below, i.e.
      the output holds the mean-over-realizations of each per-realization
      diagnostic; the output file then carries attrs["importance_sampling"].
    """
    realization_seeds = list(init_averaged.keys())
    n_realizations = len(realization_seeds)

    # Get observable keys from first realization
    first_data = init_averaged[realization_seeds[0]]
    obs_keys = list(first_data.keys())

    fully_averaged: dict[str, np.ndarray] = {}

    _assert_same_axes(
        first_data,
        {r: init_averaged[r] for r in realization_seeds[1:]},
        donor=f"r{realization_seeds[0]}",
        label="realization",
    )

    for key in obs_keys:
        if key in AXIS_KEYS:
            # Axes are identical (checked just above), just copy
            fully_averaged[key] = first_data[key].copy()
        else:
            # Stack and average over realizations
            stacked = np.stack(
                [init_averaged[r][key] for r in realization_seeds],
                axis=0,
            )
            fully_averaged[key] = np.mean(stacked, axis=0)

    # Per-realization (init-averaged) default autocorrelation, kept alongside the mean: each
    # realization is a different NV environment, so realization-resolved spectra and the
    # realization error bar need it. Small (n_real x n_snap x n_t'); pairwise C is NOT kept
    # per realization (n_comp x n_pairs larger).
    if AUTOCORR_DEFAULT_KEY in first_data:
        order = sorted(realization_seeds)
        fully_averaged[f"{AUTOCORR_DEFAULT_KEY} by realization"] = np.stack(
            [init_averaged[r][AUTOCORR_DEFAULT_KEY] for r in order], axis=0
        )                                                   # (n_real, n_snap, n_t') complex
        fully_averaged["autocorr realization_seeds"] = np.asarray(order)  # (n_real,)

    print(f"Averaged over realizations: {n_realizations} realizations")

    # Save if requested
    if save_path is not None:
        save_dir = os.path.dirname(save_path)
        if save_dir:
            os.makedirs(save_dir, exist_ok=True)

        with h5py.File(save_path, "w") as f:
            # Save datasets
            for key, array in fully_averaged.items():
                f.create_dataset(key, data=array)

            # Save metadata
            f.attrs["n_realizations"] = n_realizations
            if "reset_weight_mean" in fully_averaged:
                f.attrs["importance_sampling"] = True

        print(f"Saved averaged results to {save_path}")

    return fully_averaged


def process_batch_results(
    results_dir: str,
    save_dir: str | None = None,
) -> tuple[dict[int, dict[str, np.ndarray]], dict[str, np.ndarray]]:
    """
    Convenience function to run the full processing pipeline.

    Auto-detects whether results are from default or batch-init-states mode
    based on file naming patterns.

    Parameters
    ----------
    results_dir : str
        Path to directory containing HDF5 files.
    save_dir : str | None, optional
        If provided, save final averaged results to {save_dir}/{batch_name}_averaged.h5
        where batch_name is derived from results_dir.
        Default is None (no saving).

    Returns
    -------
    init_averaged : dict[int, dict[str, np.ndarray]]
        Results averaged over initial states (per realization).
        For batched mode, this is the loaded data directly (already averaged).
    fully_averaged : dict[str, np.ndarray]
        Results averaged over both initial states and realizations.
    """
    print("=" * 60)
    print("Processing Batch Results")
    print("=" * 60)
    print(f"Source directory: {results_dir}")

    # Auto-detect format
    result_format = detect_result_format(results_dir)
    print(f"Detected format: {result_format}")
    print("-" * 60)

    if result_format == "batched":
        # Batch-init-states mode: files already averaged over init states
        init_averaged = load_batched_results_from_directory(results_dir)
    else:
        # Default mode: need to average over init states first
        results = load_results_from_directory(results_dir)
        init_averaged = average_over_init_states(results)

    # Determine save path if save_dir provided
    save_path = None
    if save_dir is not None:
        batch_name = os.path.basename(os.path.normpath(results_dir))
        save_path = os.path.join(save_dir, f"{batch_name}_averaged.h5")

    # Average over realizations
    fully_averaged = average_over_realizations(init_averaged, save_path=save_path)

    print("-" * 60)
    print("Processing complete.")
    print(f"  Observables: {[k for k in fully_averaged.keys() if k not in AXIS_KEYS]}")
    print(f"  Time points: {len(fully_averaged['times'])}")
    print("=" * 60)

    return init_averaged, fully_averaged


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python process_results.py <results_dir> [save_dir]")
        sys.exit(1)

    results_dir = sys.argv[1]
    save_dir = sys.argv[2] if len(sys.argv) > 2 else None

    process_batch_results(results_dir, save_dir)
