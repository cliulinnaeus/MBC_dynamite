"""Patch 3 validation: _load_state round-trip + _nv_reset_on_loaded stub.

1. Build a Haar state at L=4, save via _save_state, then load via
   _load_state and confirm np.allclose round-trip.
2. Confirm missing-pair detection: deleting <path>.metadata raises
   FileNotFoundError.
3. Confirm _nv_reset_on_loaded raises NotImplementedError for both
   "+X" and "-X" (Patch-4 stub).

Run: docker exec <container> python /home/dnm/load_state_check.py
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
from dynamite_simulation import (  # noqa: E402
    build_rand_states,
    _save_state,
    _load_state,
    _nv_reset_on_loaded,
)


def main() -> int:
    failures = 0

    # 1) Round-trip via _save_state -> _load_state.
    psi = build_rand_states(M=1, seed=21, use_Haar=True, NV_state="-X")[0]
    arr = psi.to_numpy().copy()

    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "loadcheck", "psi")
        _save_state(psi, path)

        loaded = _load_state(path)
        loaded_arr = loaded.to_numpy()
        max_diff = float(np.max(np.abs(arr - loaded_arr)))
        ok = np.allclose(arr, loaded_arr, atol=1e-12, rtol=1e-12)
        print(f"  round-trip max|Δ|: {max_diff:.3e}   allclose: {ok}")
        if not ok:
            failures += 1

        # 2) Remove .metadata to simulate a partial save -> _load_state must raise.
        os.remove(path + ".metadata")
        try:
            _load_state(path)
            print("  FAIL: _load_state did not raise on missing .metadata")
            failures += 1
        except FileNotFoundError as e:
            print(f"  ok: missing-pair raised FileNotFoundError ({e})")

    # 3) NV-reset stub: must raise NotImplementedError.
    psi2 = build_rand_states(M=1, seed=22, use_Haar=False, NV_state="-X")[0]
    for nv in ("+X", "-X"):
        try:
            _nv_reset_on_loaded(psi2, nv)
            print(f"  FAIL: _nv_reset_on_loaded({nv!r}) did not raise NotImplementedError")
            failures += 1
        except NotImplementedError:
            print(f"  ok: _nv_reset_on_loaded({nv!r}) raised NotImplementedError")

    print(f"\n=== failures: {failures} ===")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
