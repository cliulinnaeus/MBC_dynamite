"""Check that "total energy" is the true <H> once the onsite term is included.

H is time-independent, so <H> is exactly conserved along an evolution. Before
`build_energy_ops` took an `omegas` argument, "total energy" omitted the onsite
disorder term that `build_H` puts into the P1 sector, so for any run with W > 0
it drifted through the evolution. That drift was the unmeasured onsite energy.

Checks, at L=4 with W > 0:
1. "P1 onsite energy" is present and equals sum_i omega_i <sigma_z(i)>/2.
2. "total energy" equals the sum of its component observables.
3. "total energy" is conserved along an evolution (the sharp test).
4. Without the onsite term, "total energy" visibly drifts — i.e. the test above
   is actually sensitive to the bug it is guarding against.
5. omegas=None reproduces the previous operator list exactly, and with disorder
   genuinely disabled "total energy" is conserved then too.

Run:
    docker run --rm -v "$PWD":/home/dnm gdmeyer/dynamite \
        python /home/dnm/tests/total_energy_conservation_check.py
"""
import sys

import numpy as np

from dynamite import config

config.initialize()
config.L = 4

sys.path.insert(0, "/home/dnm")
from dynamite_simulation import (  # noqa: E402
    build_energy_ops,
    build_H,
    generate_onsite_disorders,
)
from dynamite.operators import sigmaz  # noqa: E402
from dynamite.states import State  # noqa: E402

L = 4
N_P1 = L - 1
OMEGA = 2.8284271247461903
W = 10.0
SEED = 42
TOL = 1e-9


def make_couplings(rng):
    """Symmetric coupling matrices with zero diagonal, in MHz."""
    Jpm = rng.normal(size=(L, L)) * 0.1
    Jzz = rng.normal(size=(L, L)) * 0.1
    Jpm = (Jpm + Jpm.T) / 2
    Jzz = (Jzz + Jzz.T) / 2
    np.fill_diagonal(Jpm, 0.0)
    np.fill_diagonal(Jzz, 0.0)
    return Jpm, Jzz


def evolve_and_track(H, ops_names, ops, psi0, times):
    """Return {name: array over times} of expectation values."""
    out = {name: [] for name in ops_names}
    for t in times:
        psi = psi0 if t == 0.0 else H.evolve(psi0, t=t)
        for op, name in zip(ops, ops_names):
            out[name].append(float(np.real(op.expectation(psi))))
    return {k: np.array(v) for k, v in out.items()}


def main() -> int:
    failures = 0
    rng = np.random.default_rng(SEED)
    Jpm, Jzz = make_couplings(rng)
    omegas = generate_onsite_disorders(seed=SEED, W=W, n_p1=N_P1)
    times = np.linspace(0.0, 20.0, 11)

    H = build_H(Jpm, Jzz, OMEGA, omegas=omegas)

    # A random state, NOT a polarized product state. |UU..U> annihilates every
    # flip-flop term, which freezes the P1 sector entirely: <H_onsite> is then
    # trivially constant and the conservation check below passes even with the
    # onsite term missing. Check 4 exists to catch exactly that failure mode.
    psi0 = State(state="random", seed=SEED)

    ops, names = build_energy_ops(OMEGA, Jpm, Jzz, omegas=omegas)
    print(f"observables ({len(names)}): {names}\n")

    # --- 1. the new observable exists and is what it claims to be ---
    print("--- 1. P1 onsite energy == sum_i omega_i <sigma_z(i)>/2 ---")
    if "P1 onsite energy" not in names:
        print("  FAIL: 'P1 onsite energy' missing from observables")
        return 1
    onsite_op = ops[names.index("P1 onsite energy")]
    got = float(np.real(onsite_op.expectation(psi0)))
    want = sum(
        omegas[i - 1] * float(np.real(sigmaz(i).expectation(psi0))) / 2
        for i in range(1, L)
    )
    ok = abs(got - want) < TOL
    print(f"  observable={got:+.12f}  independent={want:+.12f}  ok={ok}")
    failures += not ok

    # --- 2. total energy == sum of components ---
    print("\n--- 2. total energy == sum of component observables ---")
    parts = [n for n in names if n not in ("total energy", "P1-P1 energy")]
    tot = float(np.real(ops[names.index("total energy")].expectation(psi0)))
    comp = sum(
        float(np.real(ops[names.index(n)].expectation(psi0))) for n in parts
    )
    ok = abs(tot - comp) < TOL
    print(f"  components {parts}")
    print(f"  total={tot:+.12f}  sum={comp:+.12f}  ok={ok}")
    failures += not ok

    # --- 3. conservation: the sharp test ---
    print("\n--- 3. total energy conserved along evolution (W>0) ---")
    tracked = evolve_and_track(H, names, ops, psi0, times)
    te = tracked["total energy"]
    drift = float(np.max(np.abs(te - te[0])))
    ok = drift < 1e-8
    print(f"  t=0 {te[0]:+.10f}   t=end {te[-1]:+.10f}   max drift {drift:.3e}  ok={ok}")
    failures += not ok

    # --- 4. sensitivity: without the onsite term it must NOT be conserved ---
    # Guards against the test passing for the wrong reason (e.g. an onsite term
    # that is accidentally ~zero would make check 3 pass trivially).
    print("\n--- 4. omitting onsite -> drift is visible (test is sensitive) ---")
    ops_old, names_old = build_energy_ops(OMEGA, Jpm, Jzz, omegas=None)
    tracked_old = evolve_and_track(H, names_old, ops_old, psi0, times)
    te_old = tracked_old["total energy"]
    drift_old = float(np.max(np.abs(te_old - te_old[0])))
    ok = drift_old > 1e-6
    print(f"  max drift without onsite {drift_old:.3e}  (want >1e-6)  ok={ok}")
    failures += not ok

    # --- 5. omegas=None is byte-identical to the old behaviour ---
    print("\n--- 5. omegas=None reproduces previous observable set ---")
    expected_old = [
        "NV energy", "NV-P1 energy", "P1-P1 ZZ",
        "P1-P1 flip-flop", "P1-P1 energy", "total energy",
    ]
    ok = names_old == expected_old
    print(f"  names={names_old}")
    print(f"  matches pre-change set: {ok}")
    failures += not ok

    # ...and with disorder genuinely off, total energy is conserved without it
    H_nodis = build_H(Jpm, Jzz, OMEGA, omegas=None)
    te_nodis = evolve_and_track(H_nodis, names_old, ops_old, psi0, times)["total energy"]
    drift_nodis = float(np.max(np.abs(te_nodis - te_nodis[0])))
    ok = drift_nodis < 1e-8
    print(f"  W=0 path: max drift {drift_nodis:.3e}  ok={ok}")
    failures += not ok

    print(f"\n{'ALL CHECKS PASSED' if failures == 0 else f'{failures} CHECK(S) FAILED'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
