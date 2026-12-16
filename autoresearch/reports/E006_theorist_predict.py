"""E006 (Theorist), part 1: sharp-echo predictions for L = 7 seeds 314-323 from the couplings alone.

Not a simulation. For each seed it builds the NV-P1 couplings with the repo's geometry helpers (the same
ones the density-matrix exporter calls), checks them against the exported files of seeds 309-313, and
evaluates the tilt model over the 64 P1 z-configurations:

    b = sum_i (J0i/4) s_i,  w_b = sqrt(w^2 + 4 b^2),  sin^2(theta) = 4 b^2 / w_b^2,  w = sqrt2 * Omega = 4 MHz
    tilt amplitude A = < (w/2) sin^2(theta) >            (kHz)
    fast frequency f = < sin^2(theta) w_b > / < sin^2(theta) > / 2 pi   (cycles/us)

The size of the echo is NOT derived. It is calibrated on the five seeds already measured (D2, L = 7, m = 100):
    W = 10:  |S| = 0.00983 * A^1.288   (log-log least squares on 309-313; scatter factor 1.7)
    W = 0:   |S| = 0.10 * A            (read by eye from the D2 figure at m = 1000; 0.07-0.13 per seed)

Usage: python autoresearch/reports/E006_theorist_predict.py     (host conda python, numpy only)
"""
from __future__ import annotations

import itertools
import json
import os
import sys
import types

import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
REAL = "/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations"
sys.path.insert(0, REPO)
# The host conda python has no scipy; the two geometry helpers need numpy only. Stub scipy for this import.
for _n in ("scipy", "scipy.sparse", "scipy.sparse.linalg", "scipy.sparse.csgraph"):
    sys.modules.setdefault(_n, types.ModuleType(_n))
sys.modules["scipy.sparse.csgraph"].connected_components = None
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402

N_P1, PPM, D_MIN, W_NV = 6, 100.0, 1.0e-9, 4.0
S = np.array(list(itertools.product([1, -1], repeat=N_P1)), dtype=float)    # (64, 6)


def couplings(seed: int) -> np.ndarray:
    """NV-P1 Ising couplings J0i in MHz, shape (6,), built as the exporter does."""
    box = (N_P1 / (PPM * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(N_P1, box, d_min=D_MIN, M=1, seed=int(seed))[0]
    _, Jzz = MakeInteractionMatrices(pts, box)
    return Jzz[0, 1:] * 1e-6


def exported(seed: int) -> np.ndarray:
    """J0i from the density-matrix arm's exported realization file."""
    lines = open(os.path.join(REAL, f"R{seed}_N6_W10.txt")).read().split("\n")
    k = next(i for i, l in enumerate(lines) if l.startswith("Jzz"))
    return np.array([float(x) for x in lines[k + 1].split()])[1:]


def tilt(J0: np.ndarray, w: float = W_NV) -> tuple[float, float]:
    """Tilt amplitude in kHz and amplitude-weighted fast frequency in cycles/us."""
    b = S @ (J0 / 4)
    wb = np.sqrt(w ** 2 + 4 * b ** 2)
    s2 = 4 * b ** 2 / wb ** 2
    return 1e3 * (w / 2) * s2.mean(), (s2 * wb).sum() / s2.sum() / (2 * np.pi)


if __name__ == "__main__":
    for seed in range(309, 314):
        d = np.abs(couplings(seed) - exported(seed)).max()
        assert d < 1e-9, f"seed {seed}: couplings differ from the exported file by {d}"
    print("couplings of seeds 309-313 reproduce the exported files (max diff < 1e-9 MHz)\n")

    measured_W10 = {309: -5.2, 310: -7.1, 311: -140.3, 312: -54.8, 313: -64.0}     # D2, L = 7, m = 100, kHz
    rows = []
    print(f"{'seed':>5} {'max|J0i|':>9} {'A (kHz)':>8} {'f (c/us)':>9} {'S W=10':>8} {'range':>14} {'S W=0':>7} {'range':>13}  measured W=10")
    for seed in range(309, 324):
        J0 = couplings(seed)
        A, f = tilt(J0)
        s10, s0 = -0.00983 * A ** 1.288, -0.10 * A
        rows.append(dict(seed=seed, maxJ=float(abs(J0).max()), A_kHz=float(A), f_cyc_per_us=float(f),
                         S_W10=float(s10), S_W10_range=[float(s10 * 2.5), float(s10 / 2.5)],
                         S_W0=float(s0), S_W0_range=[float(s0 * 1.6), float(s0 / 1.6)]))
        print(f"{seed:>5} {abs(J0).max():9.2f} {A:8.0f} {f:9.2f} {s10:8.0f} {s10 * 2.5:7.0f}..{s10 / 2.5:<5.0f} {s0:7.0f} "
              f"{s0 * 1.6:6.0f}..{s0 / 1.6:<5.0f}  {measured_W10.get(seed, '')}")
    new = [r for r in rows if r["seed"] >= 314]
    order = [r["seed"] for r in sorted(new, key=lambda r: -r["A_kHz"])]
    print("\npredicted order of |S|, largest first, seeds 314-323:", order)
    print("predicted mean over 314-323: W = 10: %.0f kHz, W = 0: %.0f kHz; median: %.0f, %.0f"
          % (np.mean([r["S_W10"] for r in new]), np.mean([r["S_W0"] for r in new]),
             np.median([r["S_W10"] for r in new]), np.median([r["S_W0"] for r in new])))
    json.dump(rows, open(os.path.join(REPO, "autoresearch/reports/E006_theorist_numbers.json"), "w"), indent=1)
