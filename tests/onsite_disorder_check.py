"""Smoke test for generate_onsite_disorders.

1. Reproducibility: same seed → bit-identical output.
2. Scaling: W=2.0 result = 2× W=1.0 result for the same seed.
3. Range: all entries ∈ [-W, W].
4. Length: returns array of exact length n_p1.
5. Error paths: seed=None → ValueError, W<0 → ValueError.
6. Integration: build_H with omegas from this helper builds at L=4.
"""
import sys
import numpy as np

from dynamite import config
config.initialize()
config.L = 4

sys.path.insert(0, "/home/dnm")
from dynamite_simulation import generate_onsite_disorders, build_H  # noqa


def main() -> int:
    failures = 0

    print("--- 1. reproducibility ---")
    a = generate_onsite_disorders(seed=42, W=1.0, n_p1=16)
    b = generate_onsite_disorders(seed=42, W=1.0, n_p1=16)
    ok = np.array_equal(a, b)
    print(f"  same seed produces same output: {ok}")
    if not ok: failures += 1

    print("\n--- 2. scaling ---")
    a1 = generate_onsite_disorders(seed=42, W=1.0, n_p1=16)
    a2 = generate_onsite_disorders(seed=42, W=2.0, n_p1=16)
    ok = np.allclose(a2, 2 * a1, atol=1e-15)
    print(f"  W=2 == 2× W=1 (same seed): {ok}  max|Δ|={np.max(np.abs(a2-2*a1)):.3e}")
    if not ok: failures += 1

    print("\n--- 3. range ---")
    W = 0.5
    arr = generate_onsite_disorders(seed=99, W=W, n_p1=1000)
    ok = (arr.min() >= -W) and (arr.max() <= W)
    print(f"  W={W}: min={arr.min():.4f}, max={arr.max():.4f} in [-{W}, {W}]: {ok}")
    if not ok: failures += 1

    print("\n--- 4. length ---")
    for n in (1, 3, 16, 100):
        a = generate_onsite_disorders(seed=1, W=1.0, n_p1=n)
        if a.shape != (n,):
            print(f"  FAIL: n_p1={n} got shape {a.shape}")
            failures += 1
        else:
            print(f"  n_p1={n}: shape={a.shape}  ok")

    print("\n--- 5. error paths ---")
    for kwargs in ({"seed": None, "W": 1.0, "n_p1": 4},
                   {"seed": 1, "W": -0.5, "n_p1": 4}):
        try:
            generate_onsite_disorders(**kwargs)
            print(f"  FAIL: {kwargs} did not raise")
            failures += 1
        except ValueError as e:
            print(f"  ok: {kwargs} → ValueError ({e})")

    print("\n--- 6. integration with build_H ---")
    L = config.L
    Jpm = np.zeros((L, L))
    Jzz = np.zeros((L, L))
    omegas = generate_onsite_disorders(seed=7, W=1.0, n_p1=L - 1)
    H = build_H(Jpm, Jzz, Omega=0.1, omegas=omegas)
    print(f"  build_H(omegas) returned: {type(H).__name__}  omegas={omegas}")

    # Length mismatch must raise
    try:
        build_H(Jpm, Jzz, Omega=0.1, omegas=np.zeros(L))  # wrong length (should be L-1)
        print("  FAIL: build_H accepted wrong-length omegas")
        failures += 1
    except ValueError as e:
        print(f"  ok: wrong-length omegas raises ValueError ({e})")

    print(f"\n=== failures: {failures} ===")
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
