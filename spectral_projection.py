"""Energy spectral density of a state onto the P1 (bath) energy eigenbasis.

Given a full NV+P1 state |psi> (NV = site 0, the least-significant / inner factor)
and the eigenstates {|E_i>} of the P1-only Hamiltonian H_pp, the spectral density is

    P(E_i) = <psi| (|E_i><E_i| ⊗ I_NV) |psi>
           = || (<E_i| ⊗ I_NV) |psi> ||^2
           = sum_nv | <E_i | M[:, nv]> |^2 ,     where  M[p, nv] = psi[2p + nv].

This avoids ever materializing the dense (2^L x 2^L) projectors |E_i><E_i| ⊗ I: only the
(dim_P1 x dim_P1) eigenvector matrix is needed. Verified equivalent to the dense-projector
result to ~1e-18 (see notebooks/spectrum_analysis/spectrum_L9_projector.ipynb).

The eigenbasis is built from the *same* (Jpm, Jzz) coupling matrices used to evolve the
realization, so it matches the exact disorder instance being simulated.

Feasibility: build_p1_eigsystem dense-diagonalizes H_pp (2^(L-1) x 2^(L-1)). This is a
small-L analysis tool; it is guarded to L-1 <= SPECTRAL_MAX_L.
"""

from itertools import combinations
from typing import Tuple

import numpy as np
from dynamite import config
from dynamite.operators import sigmax, sigmay, sigmaz, op_sum

# Supported projection methods (extension point for e.g. KPM in the future).
SPECTRAL_METHODS = ("eigenvalue_projection",)

# Guard: dense eigh of H_pp is 2^(L-1) square. 2^14 = 16384 (~4 GB dense) is already heavy.
SPECTRAL_MAX_L = 14


def build_p1_eigsystem(
    Jzz: np.ndarray,
    Jpm: np.ndarray,
    L: int,
    method: str = "eigenvalue_projection",
    use_shell: bool = False,
) -> Tuple[np.ndarray, np.ndarray]:
    """Diagonalize the P1-only Hamiltonian H_pp and return its eigensystem.

    Parameters
    ----------
    Jzz, Jpm : np.ndarray
        Full (L, L) coupling matrices for the realization (index 0 = NV).
        The NV row/column are dropped to obtain the (L-1)-spin P1-P1 block.
    L : int
        Total number of spins (NV + P1). The P1 subspace has L-1 spins.
    method : str
        Projection method. Only "eigenvalue_projection" is implemented.
    use_shell : bool
        Unused (dense diagonalization); accepted for signature symmetry.

    Returns
    -------
    eigvals : np.ndarray, shape (2**(L-1),), ascending
    eigvecs : np.ndarray, shape (2**(L-1), 2**(L-1))
        Columns are |E_i> on the P1 subspace.

    Notes
    -----
    Temporarily sets config.L = L-1 to build H_pp, then restores config.L = L so the
    caller's full-space evolution Hamiltonian remains valid.
    """
    if method not in SPECTRAL_METHODS:
        raise NotImplementedError(
            f"spectral density method {method!r} not supported; have {SPECTRAL_METHODS}"
        )
    if L - 1 > SPECTRAL_MAX_L:
        raise ValueError(
            f"build_p1_eigsystem: P1 subspace L-1={L - 1} exceeds SPECTRAL_MAX_L="
            f"{SPECTRAL_MAX_L}; dense diagonalization of a 2^{L - 1} x 2^{L - 1} matrix "
            f"is infeasible. Spectral density is a small-L tool."
        )
    if L < 2:
        raise ValueError(f"build_p1_eigsystem needs L >= 2 (at least one P1); got L={L}")

    # P1-P1 block: drop the NV (index 0) row/col.
    Jzz_pp = Jzz[1:, 1:]
    Jpm_pp = Jpm[1:, 1:]

    config.L = L - 1  # build H_pp on the P1 subspace
    try:
        zz_terms = [
            Jzz_pp[i, j] * sigmaz(i) * sigmaz(j) / 4
            for i, j in combinations(range(L - 1), 2)
        ]
        pm_terms = [
            Jpm_pp[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
            for i, j in combinations(range(L - 1), 2)
        ]
        H_pp = op_sum(zz_terms) + op_sum(pm_terms)
        eigvals, eigvecs = np.linalg.eigh(H_pp.to_numpy(sparse=False))  # ascending
    finally:
        config.L = L  # restore full space for the evolution Hamiltonian

    return eigvals, eigvecs


def spectral_density(psi_full: np.ndarray, eigvecs: np.ndarray) -> np.ndarray:
    """P(E_i) = |<E_i|psi>|^2 for every P1 eigenstate, identity on the NV.

    Parameters
    ----------
    psi_full : np.ndarray, shape (2**L,)
        Full NV+P1 state vector. NV = site 0 = inner/least-significant factor, so the
        flat index is (p1_index * 2 + nv_bit).
    eigvecs : np.ndarray, shape (2**(L-1), 2**(L-1))
        P1 eigenvector columns from build_p1_eigsystem.

    Returns
    -------
    np.ndarray, shape (2**(L-1),)
        Overlap probabilities P(E_i). Sums to <psi|psi>.
    """
    M = psi_full.reshape(eigvecs.shape[0], 2)   # [P1, NV], NV inner
    ov = eigvecs.conj().T @ M                    # (dim_P1, 2) = <E_i | M[:, nv]>
    return np.sum(np.abs(ov) ** 2, axis=1)
