"""Pin the complex-conjugation convention of the stored autocorrelators.

dynamite's ``State.dot(x)`` returns <x|self> (it conjugates its ARGUMENT), so

    compute_autocorr          stores  C(t')         = conj <A(t') A(0)>      = <A(0) A(t')>
    compute_pairwise_autocorr stores  C^{ab}_{ij}(t') = conj <s_i^a(t') s_j^b(0)>

(see the auto_corr module docstring). This check compares both against dense numpy at L = 5 and
fails if the convention ever changes (e.g. a dynamite upgrade or a code edit), since every
sign-sensitive analysis (S(+omega) vs S(-omega), Im C) depends on it. Re C is unaffected either way.

Run under Docker from the repo root:
    docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite python tests/autocorr_sign_convention_check.py
"""

import os
import sys

import numpy as np
import scipy.linalg as sla

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

from dynamite import config  # noqa: E402

config.L = 5

from dynamite.operators import op_sum, sigmax, sigmay, sigmaz  # noqa: E402
from dynamite.states import State  # noqa: E402

from auto_corr import compute_autocorr, compute_pairwise_autocorr  # noqa: E402

TOL = 1e-10


def heis(Hm: np.ndarray, Om: np.ndarray, t: float) -> np.ndarray:
    """Heisenberg-picture operator e^{iHt} O e^{-iHt}, dense (2^L, 2^L)."""
    return sla.expm(1j * Hm * t) @ Om @ sla.expm(-1j * Hm * t)


def main() -> None:
    rng = np.random.default_rng(1)
    H = op_sum(
        [rng.normal() * sigmaz(i) * sigmaz(i + 1) for i in range(4)]
        + [rng.normal() * sigmax(i) for i in range(5)]
        + [rng.normal() * sigmaz(i) for i in range(5)]
    )
    psi = State(state="random", seed=3)
    tp = np.linspace(0.0, 2.0, 11)
    Hm = H.to_numpy(sparse=False)
    v = psi.to_numpy()  # (2^L,)
    ok = True

    # 1) compute_autocorr: C == conj <A(t) A(0)>
    A = op_sum([rng.normal() * sigmaz(i) for i in range(5)])
    Am = A.to_numpy(sparse=False)
    C = compute_autocorr(psi, A, H, tp)
    ref = np.array([v.conj() @ heis(Hm, Am, t) @ Am @ v for t in tp])  # <A(t) A(0)>
    d_conj, d_plain = np.abs(C - ref.conj()).max(), np.abs(C - ref).max()
    print(f"compute_autocorr: |C - conj<A(t)A>| = {d_conj:.1e}, |C - <A(t)A>| = {d_plain:.1e}")
    ok &= d_conj < TOL and d_plain > 1e-3  # the second guards against a trivially real C

    # 2) compute_pairwise_autocorr: C^{ab}_{ij} == conj <s_i^a(t) s_j^b(0)>
    pairs, comps = [(1, 2), (2, 2)], [("Z", "Z"), ("Y", "X")]
    Cp = compute_pairwise_autocorr(psi, H, tp, pairs, comps)  # (n_comp, n_pair, n_t)
    ops = {"X": sigmax, "Y": sigmay, "Z": sigmaz}
    for ci, (a, b) in enumerate(comps):
        for pi, (i, j) in enumerate(pairs):
            Ai, Bj = ops[a](i).to_numpy(sparse=False), ops[b](j).to_numpy(sparse=False)
            ref = np.array([v.conj() @ heis(Hm, Ai, t) @ Bj @ v for t in tp])
            d_conj, d_plain = np.abs(Cp[ci, pi] - ref.conj()).max(), np.abs(Cp[ci, pi] - ref).max()
            print(f"pairwise {a}{b} {(i, j)}: |C - conj ref| = {d_conj:.1e}, |C - ref| = {d_plain:.1e}")
            ok &= d_conj < TOL and d_plain > 1e-3

    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
