"""Post-assembly exact-zero pruning for dynamite operators (hpc.prune_zeros).

Why this exists
---------------
dynamite derives a matrix's sparsity pattern from Pauli-string flip masks
*before* any value is computed.  The flip-flop term Jpm*(XX + YY) puts both
Pauli strings on the same mask, so every spin pair gets one allocated entry per
row -- and on same-spin configurations the two strings cancel to exactly 0.0.
For the production dipolar Hamiltonian that is ~49% of all stored entries
(L=17: 122 stored/row, 62 genuinely nonzero), and PETSc loads and multiplies
them on every matvec.

Writing the operator with sigma_plus/sigma_minus does NOT avoid this: dynamite
canonicalises those into the same Pauli-string MSC form at definition time
(verified: byte-identical storage).  Operator.truncate()/reduce_msc() operate on
MSC coefficients, which are all legitimately nonzero, so they cannot remove the
cancellation either.  The zeros can only be dropped after assembly.

What it does
------------
prune_operator() extracts the assembled matrix's CSR, drops entries whose stored
value is exactly 0.0, builds a new PETSc AIJ matrix, and swaps it into the
Operator's matrix cache.  Operator.get_mat() returns that cache, so evolve() and
expectation() pick the pruned matrix up transparently.

Measured on the cluster (L=17, seed 309, 20 expokit solves of dt=2 at tol 1e-8,
noshell, node holy8a24101): 16.80 -> 9.72 s/step, a 1.73x speedup, with every
observable trajectory BIT-identical (max |diff| = 0.0) -- pruning removes only
additions of exact zeros and preserves the summation order of surviving entries.
See PRUNE_ZEROS.md for the full derivation and benchmark trail.

Scope
-----
Only stored-matrix (use_shell: false) evolution benefits.  Shell mode and GPU
runs never assemble the matrix, so there is nothing to prune; build_single /
build_realization skip pruning automatically when use_shell is true.

Version coupling
----------------
The swap writes the private attribute Operator._mats (a dict keyed by subspace
pairs, read by get_mat()).  That contract is asserted at runtime: if a dynamite
upgrade renames the cache this raises immediately instead of silently evolving
the unpruned matrix.  Verified against the production CPU image
(gdmeyer/dynamite, PETSc 3.20.5).
"""

from __future__ import annotations

import numpy as np


def prune_operator(operator, subspaces=None) -> tuple[int, int]:
    """Replace an operator's assembled matrix with an exact-zero-pruned copy.

    Numerically exact: only entries whose stored value is exactly 0.0 are
    dropped, so the operator is unchanged and matvec results are bit-identical.
    Idempotent -- pruning an already-pruned matrix is a no-op.

    Parameters
    ----------
    operator : dynamite.operators.Operator
        Operator whose matrix to prune.  Built first if necessary.
    subspaces : tuple(Subspace, Subspace), optional
        Subspace pair identifying which cached matrix to prune.  Defaults to
        (operator.left_subspace, operator.right_subspace), matching get_mat().

    Returns
    -------
    tuple[int, int]
        (stored_entries_before, stored_entries_after).
    """
    from petsc4py import PETSc

    if subspaces is None:
        subspaces = (operator.left_subspace, operator.right_subspace)

    # get_mat builds if needed and returns the cached matrix.
    mat = operator.get_mat(subspaces=subspaces)

    # The swap relies on get_mat() reading Operator._mats; verify that contract
    # so a dynamite upgrade fails loudly here rather than silently un-pruning.
    if not hasattr(operator, "_mats") or subspaces not in operator._mats:
        raise RuntimeError(
            "dynamite's Operator no longer caches matrices in _mats[subspaces]; "
            "prune_operator needs updating for this dynamite version"
        )
    assert operator._mats[subspaces] is mat

    indptr, indices, values = mat.getValuesCSR()
    keep = values != 0.0
    before = len(values)
    after = int(keep.sum())
    if after == before:
        return before, after  # nothing to prune

    # Per-row surviving counts -> new indptr.  np.add.reduceat repeats the
    # previous segment on empty rows, so patch those to zero explicitly.
    per_row = np.add.reduceat(keep.astype(np.int64), indptr[:-1])
    per_row[np.diff(indptr) == 0] = 0
    new_indptr = np.concatenate(([0], np.cumsum(per_row))).astype(indptr.dtype)

    pruned = PETSc.Mat().createAIJ(
        size=mat.getSize(),
        csr=(new_indptr, indices[keep].astype(indices.dtype), values[keep]),
    )
    pruned.assemble()

    operator._mats[subspaces] = pruned
    mat.destroy()
    return before, after


def maybe_prune_hamiltonian(operator, sim_config: dict, use_shell: bool) -> None:
    """Apply prune_operator() to H if the config asks for it and it can help.

    Reads ``sim_config["hpc"]["prune_zeros"]`` (default False, so existing
    configs are unaffected).  Silently skipped in shell mode, where no matrix is
    assembled and the flag cannot apply.  Prints the entry counts so the effect
    is visible in job logs.
    """
    if use_shell:
        return
    if not (sim_config.get("hpc", {}) or {}).get("prune_zeros", False):
        return
    before, after = prune_operator(operator)
    dim = operator.get_mat().getSize()[0]
    print(
        f"prune_zeros: {before:,} -> {after:,} stored entries "
        f"({100.0 * (before - after) / before:.1f}% exact zeros dropped; "
        f"{before / dim:.1f} -> {after / dim:.1f} per row)"
    )
