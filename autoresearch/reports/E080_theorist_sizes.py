#!/usr/bin/env python3
"""E080 (Theorist): NV-P1 couplings of seeds 313 and 312 against the number n of P1 kept (n = 7 ... 16).

The n-spin system is the first n P1 draws of the L = 17 geometry in a box scaled to the same density, so every
coupling is the L = 17 value times 16 / n (the density of P1 is fixed, so the box volume goes as n). Checked here against the realization files of the density-matrix
repo where they exist. Tilt numbers as in E069_theorist_tilt.py. Arithmetic on couplings; illustration grade.

Run: python autoresearch/reports/E080_theorist_sizes.py
"""
from __future__ import annotations

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import E011_theorist_predict as P11  # noqa: E402
import E069_theorist_tilt as TILT  # noqa: E402

W_DRIVE, T = 4.0, 200.0


def file_j0(seed: int, n: int) -> np.ndarray | None:
    """NV row of the Jzz block of the n-P1 realization file, or None if the file does not exist."""
    path = f"{TILT.DM}/R{seed}_N{n}_W10.txt"
    if not os.path.exists(path):
        return None
    lines = open(path).read().split("\n")
    i = next(k for k, l in enumerate(lines) if l.startswith("Jzz"))
    return np.array(lines[i + 1].split(), float)[1:]


def phase_mean(j0: np.ndarray) -> float:
    """Mean over configurations of sin^2(theta) sin^2(w_b T / 2): tilt clicks with the phase kept, T = 200 us."""
    n = len(j0)
    s = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1) * 2.0 - 1.0      # (2^n, n)
    b = s @ (j0 / 4.0)
    wb = np.sqrt(W_DRIVE ** 2 + 4 * b ** 2)
    return float(np.mean(4 * b ** 2 / wb ** 2 * np.sin(wb * T / 2) ** 2))


if __name__ == "__main__":
    for seed in (313, 312):
        j17 = np.asarray(P11.geometry(seed)["J0"]).ravel()                  # (16,), MHz, L = 17
        print(f"\nseed {seed}: L = 17 couplings J_0i/4 (MHz), i = 1..16:\n ", np.round(j17 / 4, 3))
        print("  n   L  max|J0i|/4  index  2nd|J0i|/4  index   rms field   fbar   phase-kept mean   Q0      Q10    file check")
        for n in range(7, 17):
            j0 = j17[:n] * 16.0 / n
            f = file_j0(seed, n)
            chk = "no file" if f is None else f"{np.max(np.abs(f - j0)):.1e}"
            o = np.argsort(-np.abs(j0))
            fbar, va, vf, q0, q10 = TILT.numbers(j0, W_DRIVE)
            print(f" {n:2d}  {n + 1:2d}   {abs(j0[o[0]]) / 4:6.3f}     {o[0] + 1:2d}     {abs(j0[o[1]]) / 4:6.3f}     {o[1] + 1:2d}     "
                  f"{np.sqrt(np.sum((j0 / 4) ** 2)):6.3f}    {fbar:.3f}      {phase_mean(j0):.3f}       {q0:.4f}  {q10:.4f}   {chk}")
    print("\nother seeds of the proposed run: largest |J0i|/4 (index) and fbar against n")
    for seed in (316, 311, 318, 309):
        j17 = np.asarray(P11.geometry(seed)["J0"]).ravel()
        row = []
        for n in range(7, 17):
            j0 = j17[:n] * 16.0 / n
            o = np.argsort(-np.abs(j0))
            row.append(f"n={n}: {abs(j0[o[0]]) / 4:.2f}({o[0] + 1}) f={TILT.numbers(j0, W_DRIVE)[0]:.3f}")
        print(seed, " | ".join(row))
