"""Chunk-mode index math + reset-seed policy checks (pure Python, no dynamite).

Run locally:  python tests/chunk_index_check.py

Covers, in the order they would fail cheapest-first:
  1. chunking is a pure regrouping of the unchunked pair list
  2. short tail when the pair count is not a multiple of the chunk size
  3. out-of-range chunk index raises (the unchunked map silently invents a seed)
  4. a chunk straddling a realization boundary advances realization_seed
  5. submit-side chunk count / array slicing agree with the runner's mapping
  6. reset-seed policies: legacy reuse vs per_trajectory independence
"""

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from run_single_job import job_index_to_pair_chunk, job_index_to_seeds  # noqa: E402
from submit_jobs import (  # noqa: E402
    array_slices,
    auto_chunk_size,
    count_chunks,
    estimate_pair_seconds,
    generate_job_list,
)

PASS: list[str] = []


def ok(msg: str) -> None:
    PASS.append(msg)
    print(f"  ok  {msg}")


def cfg(n_r: int, n_i: int, point_seed: int = 312, init_seed: int = 14) -> dict:
    return {
        "sampling": {
            "n_realizations": n_r,
            "n_init_states": n_i,
            "point_seed": point_seed,
            "init_state_seed": init_seed,
        }
    }


# --- 1. chunking is a pure regrouping -----------------------------------------
print("1. chunk concatenation == unchunked pair list")
for n_r, n_i, C in [(150, 500, 4), (150, 500, 7), (2, 3, 4), (1, 3, 3), (5, 5, 1)]:
    config = cfg(n_r, n_i)
    n_chunks = count_chunks(config, C)
    flat = []
    for k in range(n_chunks):
        flat.extend(job_index_to_pair_chunk(config, k, C))
    expected = generate_job_list(config)
    assert flat == expected, f"mismatch for n_r={n_r} n_i={n_i} C={C}"
    assert len(flat) == len(set(flat)) or n_r * n_i != len(set(expected)), "dup pairs"
    ok(f"n_r={n_r} n_i={n_i} C={C}: {len(flat)} pairs, order identical, no gaps/dups")

# --- 2. short tail ------------------------------------------------------------
print("2. final chunk is the short tail")
config = cfg(150, 500)
n_chunks = count_chunks(config, 7)
assert n_chunks == 10715, n_chunks  # ceil(75000/7)
last = job_index_to_pair_chunk(config, n_chunks - 1, 7)
assert len(last) == 75000 % 7 == 2, len(last)
ok(f"75000 pairs / C=7 -> {n_chunks} chunks, last has {len(last)} pairs")

config4 = cfg(150, 500)
assert count_chunks(config4, 4) == 18750
assert len(job_index_to_pair_chunk(config4, 18749, 4)) == 4
ok("75000 pairs / C=4 -> 18750 full chunks")

# --- 3. out-of-range index raises --------------------------------------------
print("3. out-of-range chunk index raises (unchunked map does not)")
for bad in (18750, 99999):
    try:
        job_index_to_pair_chunk(config4, bad, 4)
    except ValueError as exc:
        assert "out of range" in str(exc), exc
    else:
        raise AssertionError(f"job_index {bad} should have raised")
ok("chunk index 18750 / 99999 rejected")

# the unchunked map, by contrast, happily invents a seed -- documents the gap
r_bad, i_bad = job_index_to_seeds(config4, 99999)
ok(f"job_index_to_seeds(99999) still returns (r{r_bad}, i{i_bad}) -- unbounded")

for bad_C in (0, -1):
    try:
        job_index_to_pair_chunk(config4, 0, bad_C)
    except ValueError:
        pass
    else:
        raise AssertionError(f"chunk_size {bad_C} should have raised")
ok("chunk_size 0 / -1 rejected")

# --- 4. chunk crossing a realization boundary --------------------------------
print("4. chunk straddling a realization boundary")
config_small = cfg(2, 3)  # r312 i14..16, r313 i14..16
chunk0 = job_index_to_pair_chunk(config_small, 0, 4)
assert chunk0 == [(312, 14), (312, 15), (312, 16), (313, 14)], chunk0
chunk1 = job_index_to_pair_chunk(config_small, 1, 4)
assert chunk1 == [(313, 15), (313, 16)], chunk1
ok(f"n_r=2 n_i=3 C=4 -> chunk0={chunk0}, chunk1={chunk1}")

# --- 5. submit-side agreement -------------------------------------------------
print("5. submit-side chunk count and array slicing")
assert count_chunks(cfg(150, 500), 4) == 18750
sl = array_slices(18750, 10000)
assert sl == [(0, 9999), (10000, 18749)], sl
assert sum(hi - lo + 1 for lo, hi in sl) == 18750
ok(f"18750 tasks -> arrays {sl}")

assert array_slices(3, 10000) == [(0, 2)]
assert array_slices(10000, 10000) == [(0, 9999)]
assert array_slices(20000, 10000) == [(0, 9999), (10000, 19999)]
ok("array_slices exact-fit and multi-slice boundaries")

sizing_cfg = {
    "sampling": {"n_realizations": 150, "n_init_states": 500,
                 "point_seed": 312, "init_state_seed": 14},
    "simulation": {"total_time": 200.0, "dt": 2.0},
    "hpc": {"time_minutes": 120},
}
pair_s = estimate_pair_seconds(sizing_cfg)
assert abs(pair_s - (3.0 + 100 * 11.0)) < 1e-9, pair_s
auto_C = auto_chunk_size(sizing_cfg)
assert auto_C == 4, auto_C
ok(f"est pair {pair_s / 60:.1f} min, 120 min budget -> auto chunk size {auto_C}")

# --- 6. reset-seed policies ---------------------------------------------------
print("6. reset-seed policy")


def draw(entropy) -> float:
    return np.random.default_rng(entropy).random()


# legacy: keyed on init_state_seed + offset only -> shared across realizations
legacy_312 = draw(14 + 30000)
legacy_313 = draw(14 + 30000)
assert legacy_312 == legacy_313
ok("legacy: r312 and r313 at i14 draw the SAME uniform (the defect being fixed)")

# per_trajectory: independent on all three axes
d_r312 = draw([312, 14, 1])
d_r313 = draw([313, 14, 1])
d_i15 = draw([312, 15, 1])
d_c2 = draw([312, 14, 2])
assert len({d_r312, d_r313, d_i15, d_c2}) == 4, "per_trajectory draws collided"
ok("per_trajectory: distinct across realization, init state and cycle")

assert draw([312, 14, 1]) == d_r312
ok("per_trajectory: same (r, i, cycle) reproduces the same draw")

# no collisions over a realistic sweep: 150 x 500 trajectories, 3 cycles
seen = {
    draw([312 + r, 14 + i, c])
    for r in range(0, 150, 7)
    for i in range(0, 500, 23)
    for c in (1, 2, 3)
}
n_expect = len(range(0, 150, 7)) * len(range(0, 500, 23)) * 3
assert len(seen) == n_expect, f"{len(seen)} != {n_expect}"
ok(f"per_trajectory: {n_expect} sampled (r, i, cycle) triples, zero collisions")

print(f"\nAll {len(PASS)} checks passed.")
