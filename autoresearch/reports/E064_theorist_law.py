#!/usr/bin/env python3
"""E064 (Theorist): energy per cycle of independent, saturated two-level lines with uniformly spread detuning.

One line (coupling g, detuning d) hands over per cycle, time-averaged over the cycle length, the fraction
eps = g^2 / (2 (g^2 + d^2)) of what its upper level still holds (rotating-wave, NV reset each cycle). Then
    dE(m) / dE(1) = int eps (1 - eps)^(m-1) dd / int eps dd,     x = d / g,  eps = 1 / (2 (1 + x^2)).
g drops out, so the result has no parameter. Large m: sqrt(2 / (pi m)).

Run: python autoresearch/reports/E064_theorist_law.py
"""
from __future__ import annotations

import numpy as np

trapz = getattr(np, "trapezoid", None) or np.trapz

if __name__ == "__main__":
    x = np.linspace(0, 4000, 4_000_001)
    eps = 1 / (2 * (1 + x ** 2))
    norm = trapz(eps, x) + 1 / (2 * x[-1])                        # + int_X^inf eps dx = 1/(2X)
    print("m   exact   sqrt(2/(pi m))   E061 pooled W=10 (T=20/50/200)   E061 pooled W=0")
    seen10 = {2: "0.727/0.700/0.701", 5: "0.501/0.472/0.466", 10: "0.377/0.355/0.349", 30: "0.222/0.206/0.203", 100: "0.101/0.091/0.089"}
    seen0 = {2: "0.744/0.714/0.680", 5: "0.431/0.382/0.353", 10: "0.248/0.214/0.198", 30: "0.105/0.089/0.081", 100: "0.038/0.029/0.025"}
    for m in (2, 5, 10, 30, 100):
        f = eps * (1 - eps) ** (m - 1)
        r = (trapz(f, x) + 1 / (2 * x[-1])) / norm               # tail: (1-eps)^(m-1) -> 1
        print(f"{m:3d}  {r:.3f}   {np.sqrt(2 / (np.pi * m)):.3f}            {seen10[m]}            {seen0[m]}")
    # uniform cooling of an ergodic bath, for contrast: S1(-w)/S0 = 1 - beta w / 2, beta = cumulative energy / V
    for V, dE1 in ((158.0, 1.04), (86.0, 1.04)):
        print(f"ergodic contrast, V = {V:.0f} MHz^2, {dE1} MHz per cycle: r2 = {1 - (dE1 / V) * 4 / 2:.3f}, r10 = {1 - (9 * dE1 / V) * 4 / 2:.3f}")
