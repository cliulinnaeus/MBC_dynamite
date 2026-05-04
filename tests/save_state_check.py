"""Patch 2 validation: _save_state round-trip.

Build a Haar state at L=4, evolve a few steps, persist via _save_state,
load via State.from_file, assert numpy round-trip equality.

Run inside a dynamite Docker container that has tqdm + h5py:

    docker exec <container> python /home/dnm/save_state_check.py
"""

import os
import sys
import tempfile
import numpy as np

from dynamite import config

config.initialize()
config.L = 4

from dynamite.states import State  # noqa: E402

sys.path.insert(0, "/home/dnm")
from dynamite_simulation import build_rand_states, _save_state  # noqa: E402


def main() -> int:
    failures = 0

    # Build a non-trivial state.
    psi = build_rand_states(M=1, seed=7, use_Haar=True, NV_state="-X")[0]
    arr = psi.to_numpy().copy()
    print(f"orig norm: {np.linalg.norm(arr):.6f}")

    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "subdir_a", "subdir_b", "psi_test")
        # Path deliberately nests deeper than the dir; _save_state must mkdir -p.

        _save_state(psi, path)

        for ext in (".vec", ".metadata"):
            p = path + ext
            ok = os.path.exists(p) and os.path.getsize(p) > 0
            print(f"  {p}: exists={ok}, size={os.path.getsize(p) if ok else 0}")
            if not ok:
                failures += 1

        loaded = State.from_file(path)
        loaded_arr = loaded.to_numpy()
        max_diff = float(np.max(np.abs(arr - loaded_arr)))
        ok = np.allclose(arr, loaded_arr, atol=1e-12, rtol=1e-12)
        print(f"  round-trip max|Δ|: {max_diff:.3e}  allclose(1e-12): {ok}")
        if not ok:
            failures += 1

    print(f"\n=== failures: {failures} ===")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
