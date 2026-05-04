"""Patch 1 validation: simulation.NV_state.

For both Haar and non-Haar branches at L=4, build a fresh init state
with NV_state="+X" and "-X" and check <sigma_x(0)> = +1, -1 respectively.
Then assert _nv_bit("foo") and _nv_bit("same") raise ValueError.

Run inside the gdmeyer/dynamite Docker image:

    docker run --rm -v "$PWD":/home/dnm gdmeyer/dynamite \
        python /home/dnm/tests/nv_state_check.py

Exits non-zero on any check failure.
"""

import sys
import numpy as np

from dynamite import config

config.initialize()
config.L = 4

from dynamite.operators import sigmax  # noqa: E402

# Make repo importable
sys.path.insert(0, "/home/dnm")
from dynamite_simulation import build_rand_states, _nv_bit  # noqa: E402


def measure_sigma_x_NV(state):
    return float(sigmax(0).expectation(state).real)


def main() -> int:
    failures = 0

    print("--- helper: _nv_bit ---")
    print(f"  _nv_bit('+X') = {_nv_bit('+X')!r}  (want '0')")
    print(f"  _nv_bit('-X') = {_nv_bit('-X')!r}  (want '1')")
    if _nv_bit("+X") != "0":
        failures += 1
    if _nv_bit("-X") != "1":
        failures += 1
    for bad in ("foo", "same", "+x", "-x", "", "+X "):
        try:
            _nv_bit(bad)
            print(f"  FAIL: _nv_bit({bad!r}) did not raise")
            failures += 1
        except ValueError:
            print(f"  ok: _nv_bit({bad!r}) raised ValueError")

    print("\n--- non-Haar branch ---")
    for nv, expect in [("+X", +1.0), ("-X", -1.0)]:
        s = build_rand_states(M=1, seed=42, use_Haar=False, NV_state=nv)[0]
        x = measure_sigma_x_NV(s)
        ok = abs(x - expect) < 1e-12
        print(f"  NV_state={nv!s}  <σ_x(0)> = {x:+.6f}   expect {expect:+.1f}   {'OK' if ok else 'FAIL'}")
        if not ok:
            failures += 1

    print("\n--- Haar branch ---")
    for nv, expect in [("+X", +1.0), ("-X", -1.0)]:
        s = build_rand_states(M=1, seed=42, use_Haar=True, NV_state=nv)[0]
        x = measure_sigma_x_NV(s)
        ok = abs(x - expect) < 1e-12
        print(f"  NV_state={nv!s}  <σ_x(0)> = {x:+.6f}   expect {expect:+.1f}   {'OK' if ok else 'FAIL'}")
        if not ok:
            failures += 1

    print(f"\n=== failures: {failures} ===")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
