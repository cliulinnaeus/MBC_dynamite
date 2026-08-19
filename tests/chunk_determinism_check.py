"""In-process determinism check for chunk mode.

Chunk mode runs many (realization, init_state) pairs in ONE interpreter, which
is the one thing default mode never did. This asserts that a pair built after
other pairs is bit-identical to the same pair built first -- i.e. no RNG state,
no operator cache and no dynamite global leaks between pairs.

Sequence: (312, 14) -> (313, 14) -> (312, 14) again, plus (312, 15) to confirm
the init-state axis actually moves. Compared: points, Jpm, Jzz, onsite
disorders, the full H matrix and the initial state vector.

Run under Docker (small L, seconds):
    docker run --rm -v "$PWD":/home/dnm gdmeyer/dynamite \
        sh -c "pip install -q pyyaml h5py tqdm && \
               python /home/dnm/tests/chunk_determinism_check.py"
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dynamite_simulation import BatchSimulation, set_config_L  # noqa: E402

CONFIG = {
    "physical": {
        "N_p1": 8,
        "Omega": 2.8284271247461903,
        "number_density_ppm": 100,
        "d_min": 1.0e-9,
    },
    "prunning": {
        "dimer_cutoff_ratio": 1.33,
        "include_single_cutoff": None,
        "truncate_ensemble": None,
    },
    "sampling": {
        "n_realizations": 2,
        "n_init_states": 2,
        "point_seed": 312,
        "init_state_seed": 14,
        "use_Haar": True,
    },
    "simulation": {"NV_state": "-X", "total_time": 4.0, "dt": 2.0},
    "disorder": {"onsite_enabled": True, "W": 10.0},
    "hpc": {"use_shell": False, "prune_zeros": True},
}


def fingerprint(realization_seed: int, init_state_seed: int) -> dict:
    """Build one pair and return everything that must depend only on the seeds."""
    sim = BatchSimulation()
    sim.build_single(
        sim_config=CONFIG,
        realization_seed=realization_seed,
        init_state_seed=init_state_seed,
        use_shell=CONFIG["hpc"]["use_shell"],
        NV_state="-X",
    )
    set_config_L(len(sim.get_points()))
    Jpm, Jzz = sim.get_interaction_matrices()
    return {
        "points": np.array(sim.get_points()),
        "Jpm": np.array(Jpm),
        "Jzz": np.array(Jzz),
        "omegas": np.array(sim.get_onsite_disorders()),
        "H": sim.get_H().to_numpy().toarray(),
        "psi": sim._init_state.to_numpy(),
    }


def compare(a: dict, b: dict, label: str, expect_equal: bool) -> None:
    for key in a:
        same = np.array_equal(a[key], b[key])
        if expect_equal and not same:
            worst = np.max(np.abs(np.asarray(a[key]) - np.asarray(b[key])))
            raise AssertionError(
                f"{label}: {key} differs (max abs diff {worst:.3e}) -- state "
                f"leaked between pairs in the same process"
            )
        if not expect_equal and key in ("psi",) and same:
            raise AssertionError(f"{label}: {key} identical but should differ")
    verb = "identical" if expect_equal else "checked"
    print(f"  ok  {label}: {verb} ({', '.join(a)})")


print("Building (312, 14) ...")
first = fingerprint(312, 14)
print("Building (313, 14) -- different realization, same init seed ...")
other_r = fingerprint(313, 14)
print("Building (312, 15) -- same realization, different init seed ...")
other_i = fingerprint(312, 15)
print("Rebuilding (312, 14) after the others ...")
again = fingerprint(312, 14)

print("\nChecks:")
compare(first, again, "(312,14) rebuilt third == built first", expect_equal=True)

# H must track realization_seed, and the state must track init_state_seed.
assert not np.array_equal(first["points"], other_r["points"]), \
    "r313 produced the same points as r312"
assert not np.array_equal(first["omegas"], other_r["omegas"]), \
    "r313 produced the same onsite disorder as r312"
print("  ok  r313 gives different points and omegas (H tracks realization_seed)")

assert np.array_equal(first["H"], other_i["H"]), \
    "changing only the init-state seed changed H"
assert not np.array_equal(first["psi"], other_i["psi"]), \
    "i15 produced the same state as i14"
print("  ok  i15 leaves H untouched but changes psi (state tracks init_state_seed)")

# The rebuilt-third H is byte-identical, which is the property chunk mode needs:
# rebuilding H per pair from the seed can never drift.
assert np.array_equal(first["H"], again["H"])
assert np.array_equal(first["psi"], again["psi"])
print("  ok  H and psi are pure functions of their seeds across 4 in-process builds")

print("\nAll determinism checks passed.")
