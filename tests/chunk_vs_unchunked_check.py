"""Chunk mode must produce byte-identical results to unchunked default mode.

This is the end-to-end proof that chunking changed only the scheduling: same
Hamiltonians, same initial states, same trajectories. Also checks that each
file's seed attrs match its filename (guards an off-by-one in the chunk math)
and that total energy is conserved (guards an observable list built against
another pair's onsite disorder).

Usage:
    python tests/chunk_vs_unchunked_check.py <chunked_dir> <unchunked_dir>
"""

import os
import sys

import h5py
import numpy as np

if len(sys.argv) != 3:
    sys.exit(__doc__)

chunked_dir, unchunked_dir = sys.argv[1], sys.argv[2]


def _dataset_paths(f: h5py.File) -> list[str]:
    """Sorted paths of every dataset in the file, at any group depth."""
    paths: list[str] = []
    f.visititems(lambda p, obj: paths.append(p) if isinstance(obj, h5py.Dataset) else None)
    return sorted(paths)


files = sorted(f for f in os.listdir(chunked_dir) if f.endswith(".h5"))
if not files:
    sys.exit(f"no .h5 files in {chunked_dir}")

print(f"Comparing {len(files)} files")
n_datasets = 0
for name in files:
    a_path = os.path.join(chunked_dir, name)
    b_path = os.path.join(unchunked_dir, name)
    if not os.path.exists(b_path):
        sys.exit(f"FAIL missing counterpart: {b_path}")

    with h5py.File(a_path) as a, h5py.File(b_path) as b:
        # 1. seed attrs must match the filename
        stem = name[:-3]
        r_str, i_str = stem.split("_i")
        assert int(r_str[1:]) == a.attrs["realization_seed"], (
            f"{name}: realization_seed attr {a.attrs['realization_seed']} "
            f"!= filename {r_str[1:]}"
        )
        assert int(i_str) == a.attrs["init_state_seed"], (
            f"{name}: init_state_seed attr {a.attrs['init_state_seed']} "
            f"!= filename {i_str}"
        )

        # 2. same dataset set -- every dataset at any depth, so grouped outputs
        #    (/pairwise/..., /autocorr/...) are compared too, not just root keys
        keys_a, keys_b = _dataset_paths(a), _dataset_paths(b)
        assert keys_a == keys_b, f"{name}: dataset mismatch {keys_a} vs {keys_b}"

        # 3. bit-identical values
        for key in keys_a:
            da, db = np.asarray(a[key]), np.asarray(b[key])
            if not np.array_equal(da, db):
                worst = np.max(np.abs(da - db))
                sys.exit(
                    f"FAIL {name}:{key} differs, max abs diff {worst:.3e} "
                    f"(chunking must not change results)"
                )
            n_datasets += 1

        # 4. reset-seed provenance is recorded
        assert "reset_seed_policy" in a.attrs, f"{name}: reset_seed_policy attr missing"
        policy = a.attrs["reset_seed_policy"]
        n_keys = len(keys_a)

        # 5. <H> is conserved (H is time-independent)
        if "total energy" in a:
            tot = np.asarray(a["total energy"])
            ptp = float(np.ptp(tot))
            scale = max(1.0, float(np.max(np.abs(tot))))
            assert ptp / scale < 1e-10, (
                f"{name}: total energy drifts by {ptp:.3e} (rel {ptp / scale:.3e}) "
                f"-- observables may not match this pair's H"
            )

    print(f"  ok  {name}: {n_keys} datasets identical, attrs match, "
          f"<H> conserved, policy={policy}")

print(f"\nPASS: {len(files)} files, {n_datasets} datasets bit-identical "
      f"between chunked and unchunked runs.")
