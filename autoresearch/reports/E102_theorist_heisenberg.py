"""E102 (Theorist): Heisenberg time of the P1 bath from the couplings. Illustration grade.

Exact diagonalization of H_B in the S_z = 0 sector at n = 12 P1 (924 states), mean level spacing in the
middle half of the spectrum, t_H = 2 pi / spacing (H in the code's units, time in us). For n = 16 the
Gaussian estimate spacing = sigma_E sqrt(2 pi) / N_sector with the L = 17 couplings (E011 geometry),
scaled by the exact/Gaussian factor found at n = 12 for the same seed.
Usage: python E102_theorist_heisenberg.py
"""
from itertools import combinations
from math import comb
from pathlib import Path

import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import E011_theorist_predict as P11  # noqa: E402

DM = Path("/Users/cheliu/Documents/Code/MBC_density_matrix/data/realizations")


def read(seed: int, n: int, w: str) -> dict[str, np.ndarray]:
    """Parse a realization file into named arrays (Jzz, Jpm, onsite ...)."""
    out: dict[str, np.ndarray] = {}
    lines = (DM / f"R{seed}_N{n}_W{w}.txt").read_text().splitlines()
    i = 0
    while i < len(lines):
        t = lines[i].split()
        if len(t) >= 2 and t[0][0].isalpha() and all(x.isdigit() for x in t[1:]) and len(t) in (2, 3):
            rows = int(t[1])
            if len(t) == 3 or t[0].lower().startswith(("omega", "onsite", "h", "w")):
                block = [list(map(float, lines[i + 1 + k].split())) for k in range(rows if len(t) == 3 else 1)]
                try:
                    out[t[0]] = np.array(block)
                    i += len(block)
                except ValueError:
                    pass
        i += 1
    return out


def sector_h(jzz: np.ndarray, jpm: np.ndarray, w: np.ndarray) -> np.ndarray:
    """H_B in the S_z = 0 sector. jzz, jpm: (n, n) P1 blocks; w: (n,) onsite."""
    n = len(w)
    confs = [c for c in combinations(range(n), n // 2)]
    index = {c: k for k, c in enumerate(confs)}
    h = np.zeros((len(confs), len(confs)))
    for k, c in enumerate(confs):
        s = -np.ones(n)
        s[list(c)] = 1.0
        h[k, k] = 0.25 * 0.5 * (s @ jzz @ s) + 0.5 * (w @ s)
        up = set(c)
        for a in c:
            for b in range(n):
                if b not in up:
                    c2 = tuple(sorted((up - {a}) | {b}))
                    h[k, index[c2]] += jpm[a, b]
    return h


def sigma_e(jzz: np.ndarray, jpm: np.ndarray, w: np.ndarray) -> float:
    """Infinite-temperature energy spread of H_B (full space)."""
    iu = np.triu_indices(len(w), 1)
    return float(np.sqrt(np.sum((jzz[iu] / 4) ** 2) + 2.0 * np.sum(jpm[iu] ** 2) + np.sum((w / 2) ** 2)))


def main() -> None:
    for w in ("0", "10"):
        th12, th16, fac = [], [], []
        for seed in range(309, 319):
            d = read(seed, 12, w)
            keys = {k.lower(): k for k in d}
            jzz = d[keys["jzz"]][1:, 1:]
            jpm = d[keys["jpm"]][1:, 1:]
            on = next((d[v].ravel() for k, v in keys.items() if k not in ("jzz", "jpm", "points") and d[v].size >= 12), None)
            wv = on[-12:] if (on is not None and w != "0") else np.zeros(12)
            e = np.linalg.eigvalsh(sector_h(jzz, jpm, wv))
            mid = e[len(e) // 4: 3 * len(e) // 4]
            sp = float(np.mean(np.diff(mid)))
            g = sigma_e(jzz, jpm, wv) * np.sqrt(2 * np.pi) / comb(12, 6)
            th12.append(2 * np.pi / sp)
            fac.append(sp / g)
            # n = 16 (L = 17): couplings of the full draw; Gaussian estimate times the n = 12 factor
            g17 = P11.geometry(seed)
            w2 = np.full(16, np.sqrt(np.mean(wv ** 2)))  # same onsite rms as the n = 12 file
            g16 = sigma_e(g17["Jzz"], g17["Jpm"], w2) * np.sqrt(2 * np.pi) / comb(16, 8)
            th16.append(2 * np.pi / (g16 * fac[-1]))
            print(f"W={w} seed {seed}: n=12 spacing {sp:.4f}, t_H {th12[-1]:8.1f} us, exact/Gauss {fac[-1]:.2f}, onsite rms {np.std(wv):.2f}"
                  + (f", n=16 t_H est {th16[-1]:9.0f} us" if th16 else ""))
        print(f"W={w}: median t_H n=12 {np.median(th12):.0f} us (range {min(th12):.0f}-{max(th12):.0f})"
              + (f"; n=16 est median {np.median(th16):.0f} us (range {min(th16):.0f}-{max(th16):.0f})" if th16 else ""))


if __name__ == "__main__":
    main()
