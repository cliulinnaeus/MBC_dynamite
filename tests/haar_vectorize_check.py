"""
Local Docker validation harness for the proposed Haar-state vectorization.

Compares the existing build_rand_states Haar branch (65k-iter loop over
basis states) against a vectorized variant (single numpy buffer +
state.vec.setArray) for L=17 with seeds 14, 15, 16.

For each seed:
  - generate state with old impl, snapshot via .to_numpy()
  - generate state with new impl, snapshot via .to_numpy()
  - assert np.allclose(atol=1e-12, rtol=1e-12)
  - record per-seed wall time for both impls

At end: print mean per-seed wall + speedup ratio + extrapolation to 150 seeds.

Run inside the Docker dynamite image:
    docker run --rm -v $PWD:/home/dnm gdmeyer/dynamite \
        python /home/dnm/tests/haar_vectorize_check.py

Exits 1 on any equivalence failure.
"""

from __future__ import annotations

import sys
import time
from itertools import product
from typing import Optional

import numpy as np
import numpy.random as npr

from dynamite import config

# Force CPU mode (this harness runs in the Docker CPU image)
config.initialize()

from dynamite.operators import Operator, sigmax, sigmaz   # noqa: E402
from dynamite.states import State                           # noqa: E402

L = 17
config.L = L
SEEDS = [14, 15, 16]


# ---------- shared helper (matches production code) ------------------------

def _binary_strings(N: int):
    for combo in product("01", repeat=N):
        yield "1" + "".join(combo)


def _complex_normal_gen(N: int):
    for _ in range(N):
        yield npr.normal(0, np.sqrt(0.5)) + 1j * npr.normal(0, np.sqrt(0.5))


HADAMARD_NV: Operator = (sigmaz(0) + sigmax(0)) / np.sqrt(2)


# ---------- old impl (verbatim from dynamite_simulation.py:193-205) --------

def old_haar(seed: int) -> State:
    npr.seed(seed)
    binary_s = _binary_strings(L - 1)
    coeff_c = _complex_normal_gen(2 ** (L - 1))

    init_state = State(next(binary_s)) * next(coeff_c)
    for s, coeff in zip(binary_s, coeff_c):
        init_state += State(s) * coeff

    init_state = HADAMARD_NV * init_state
    init_state.normalize()
    return init_state


# ---------- new impl (vectorized) ------------------------------------------

# Probe basis-string -> Vec index convention once.
def _str_to_vec_idx_factory():
    convention = {"msb_first": None}

    def _resolve():
        s = "1" + "0" * (L - 1)        # known string
        idx_msb = int(s, 2)
        idx_lsb = int(s[::-1], 2)
        nz = int(np.nonzero(State(state=s).to_numpy())[0][0])
        if nz == idx_msb:
            convention["msb_first"] = True
        elif nz == idx_lsb:
            convention["msb_first"] = False
        else:
            raise RuntimeError(
                f"unexpected dynamite Vec convention: '{s}' -> idx {nz}, "
                f"expected MSB({idx_msb}) or LSB({idx_lsb})"
            )

    def _str_to_vec_idx(s: str) -> int:
        if convention["msb_first"] is None:
            _resolve()
        return int(s, 2) if convention["msb_first"] else int(s[::-1], 2)

    return _str_to_vec_idx


_str_to_vec_idx = _str_to_vec_idx_factory()


def prod_haar(seed: int) -> State:
    """Call build_rand_states from the production module — verifies the
    in-tree change matches the inline new_haar."""
    sys.path.insert(0, "/home/dnm")
    from dynamite_simulation import build_rand_states
    return build_rand_states(M=1, seed=seed, use_Haar=True)[0]


def new_haar(seed: int) -> State:
    npr.seed(seed)
    n_amp = 2 ** (L - 1)

    # Match the existing draw order: each iter of _complex_normal_gen drew
    # (real, imag), so the flat real-Gaussian sequence is
    # [r_0, i_0, r_1, i_1, ...]. Vectorized equivalent:
    flat = npr.normal(0, np.sqrt(0.5), size=2 * n_amp)
    coeffs = flat[0::2] + 1j * flat[1::2]

    full = np.zeros(2 ** L, dtype=complex)
    for j in range(n_amp):
        s = "1" + format(j, f"0{L - 1}b")
        full[_str_to_vec_idx(s)] = coeffs[j]

    # Init via a known basis state so dynamite's _initialized flag is True,
    # then overwrite the underlying Vec contents in one bulk assignment.
    init_state = State(state="0" * L)
    init_state.vec.setArray(full)
    init_state.vec.assemble()

    init_state = HADAMARD_NV * init_state
    init_state.normalize()
    return init_state


# ---------- harness --------------------------------------------------------

def main() -> int:
    print(f"L={L}, seeds={SEEDS}")
    print(f"basis-string convention probed: msb_first=...", flush=True)

    # Warm up convention probe before timing
    _ = _str_to_vec_idx("1" + "0" * (L - 1))

    failures = 0
    old_total = 0.0
    new_total = 0.0

    for seed in SEEDS:
        print(f"\n--- seed {seed} ---", flush=True)

        t0 = time.perf_counter()
        s_old = old_haar(seed)
        old_arr = s_old.to_numpy()
        t_old = time.perf_counter() - t0
        old_total += t_old
        print(f"  old impl: {t_old:.2f}s   norm={np.linalg.norm(old_arr):.6f}", flush=True)

        t0 = time.perf_counter()
        s_new = new_haar(seed)
        new_arr = s_new.to_numpy()
        t_new = time.perf_counter() - t0
        new_total += t_new
        print(f"  new impl: {t_new:.2f}s   norm={np.linalg.norm(new_arr):.6f}", flush=True)

        if old_arr.shape != new_arr.shape:
            print(f"  FAIL: shape mismatch {old_arr.shape} vs {new_arr.shape}", flush=True)
            failures += 1
            continue

        max_abs = float(np.max(np.abs(old_arr - new_arr)))
        ok = np.allclose(old_arr, new_arr, atol=1e-12, rtol=1e-12)
        print(f"  max |Δ|: {max_abs:.3e}   allclose(1e-12): {ok}", flush=True)
        if not ok:
            failures += 1

    n = len(SEEDS)
    print(f"\n=== summary (L={L}, {n} seeds) ===")
    print(f"  old total: {old_total:.2f}s  ({old_total/n:.2f}s/seed)")
    print(f"  new total: {new_total:.2f}s  ({new_total/n:.2f}s/seed)")
    speedup = old_total / new_total if new_total > 0 else float("inf")
    print(f"  speedup:   {speedup:.1f}x")
    print(f"  150-seed extrapolation: old={150 * old_total/n:.1f}s, new={150 * new_total/n:.1f}s")
    print(f"  equivalence failures: {failures}/{n}")

    return 0 if failures == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
