"""Autocorrelation C(t') of an observable for a frozen state (FFT left to the caller).

The autocorrelation of an observable A at measurement time t, evolved under the P1-only
Hamiltonian H_P1 (the "spectral hole" probe -- the NV is frozen), is

    C(t') = <psi(t)| A e^{i H_P1 t'} A e^{-i H_P1 t'} |psi(t)> = <A(0) A(t')>
          = conj( <A(t') A(0)> ).

SIGN CONVENTION (verified 2026-12-03 against dense numpy at L=5, tests/autocorr_sign_convention_check.py):
the stored C is the complex CONJUGATE of the usual <A(t') A(0)>. dynamite's ``State.dot(x)``
conjugates its argument (returns <x|self>), not ``self``, so ``b.dot(A.dot(ph))`` below evaluates
<A ph|b>. Re C is unaffected; Im C has the opposite sign. Downstream, take ``np.conj(C)`` to get
<A(t') A(0)>, whose spectrum S(omega) = int dt' <A(t')A(0)> e^{+i omega t'} has omega > 0 = the bath
absorbs energy omega. The stored convention is kept (not changed in code) so all runs share one
convention.

The pipeline records C(t') at a set of snapshot times t; the Fourier transform to a spectrum is
done by the user downstream (after the data returns), so this module intentionally does NOT
compute the FFT.

Averaged over M Haar-random states, C approximates the thermal <.>_t (see
notebooks/spectrum_analysis/noise_spectrum_L9.ipynb for the derivation). In the pipeline that Haar
average is done by averaging C over the init_state_seed axis (batch mode averages inline).

The default field observable is B_loc (:func:`build_Bloc`) -- the field b_z the P1 bath exerts
on the NV, i.e. the NV-P1 coupling written as b_z * sigma_z^NV.

Measuring "after an NV reset": B_loc and H_P1 act trivially on the NV, so C depends only on the
P1 reduced state rho_P1. The X-basis NV reset is a non-selective measurement on the NV, which
leaves rho_P1 unchanged, so averaged over Born-sampled reset outcomes the autocorrelation after a
reset equals the autocorrelation of the pre-reset state exactly:
sum_m p_m C(psi_m) = C(psi). A snapshot at t = T (end of a cycle) is therefore "C after the
reset" with strictly lower variance than sampling the reset first (checked in
tests/nv_field_autocorr_check.py). The evolution Hamiltonian H_P1 is the
P1 sector of :func:`dynamite_simulation.build_H` (same terms incl. onsite disorder); the pipeline
reuses the cached H_P1 from build_H, while :func:`build_H_P1` here is kept for notebook/standalone
use and is numerically equal to that P1 sector (parity-checked).
"""

from itertools import combinations
from typing import Optional

import numpy as np
from dynamite import config
from dynamite.operators import Operator, op_sum, sigmax, sigmay, sigmaz

# Single-spin Pauli operator factory by component letter (bare sigma^a, NO 1/2 factor).
SPIN_OPS = {"X": sigmax, "Y": sigmay, "Z": sigmaz}

# Supported (i,j) pair-set selectors over the P1 sites 1..L-1.
PAIR_KINDS = ("all_ordered", "offdiag", "upper", "upper_incl_diag")

# Named single observables usable as autocorr.observable.default.
NAMED_OBSERVABLES = ("B_loc",)


# ==== AUTOCORR: build_H_P1 — P1-only evolution Hamiltonian (notebook/standalone; pipeline reuses build_H's cached H_P1) ====
def build_H_P1(
    Jpm: np.ndarray,
    Jzz: np.ndarray,
    omegas: Optional[np.ndarray] = None,
    use_shell: bool = False,
) -> Operator:
    """P1-only Hamiltonian H_P1 used for the e^{-i H_P1 t'} autocorrelation evolution.

    Includes P1-P1 Ising + flip-flop over sites 1..L-1 and, when ``omegas`` is given, the
    onsite disorder field. Excludes the NV self-energy and the NV-P1 coupling. This is exactly
    the P1 sector of :func:`dynamite_simulation.build_H` (same index/factor convention: sites
    1..L-1, ``Jzz[i,j]/4``, ``Jpm[i,j]/2``, ``omegas[i-1]*sigmaz(i)/2``), so evolving under it
    reproduces the same bath dynamics with the same disorder instance.

    Parameters
    ----------
    Jpm, Jzz : np.ndarray
        Full (L, L) coupling matrices for the realization (index 0 = NV). Only the
        P1-P1 block (indices >= 1) is used here.
    omegas : np.ndarray, optional
        Per-P1 onsite disorder, shape (L-1,). If None, no onsite term (matches the
        disorder-disabled evolution). Must have length L-1 when provided.
    use_shell : bool
        If True, set ``H_p1.shell = True`` so ``evolve`` runs matrix-free.

    Returns
    -------
    Operator
        The P1-only Hamiltonian on the full L-site space (identity on the NV).
    """
    L = config.L

    p1_zz_terms = [
        Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4
        for i, j in combinations(range(1, L), 2)
    ]
    p1_pm_terms = [
        Jpm[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
        for i, j in combinations(range(1, L), 2)
    ]
    terms = p1_zz_terms + p1_pm_terms

    if omegas is not None:
        if len(omegas) != L - 1:
            raise ValueError(
                f"omegas must have length L-1={L - 1}, got {len(omegas)}"
            )
        terms = terms + [omegas[i - 1] * sigmaz(i) / 2 for i in range(1, L)]

    H_p1 = op_sum(terms)
    H_p1.shell = use_shell
    return H_p1


# ==== AUTOCORR: build_Bloc — B_loc field observable (the default autocorr operator A) ====
def build_Bloc(Jzz: np.ndarray, use_shell: bool = False) -> Operator:
    """Local B field seen by the NV from the P1 bath, WITHOUT the NV operator (b_z).

    Equals b_z in ``-sum_i J_zz^i/4 tau_z^i sigma_z = b_z sigma_z``: the minus sign of the physical
    coupling is already in ``Jzz`` (``build_H`` docstring), and the sign of individual
    ``Jzz[0, i]`` varies with the dipolar angle.

    The NV-P1 term in the Hamiltonian is ``Jzz[0,i]/4 * sigmaz(0) sigmaz(i)`` (build_H /
    build_energy_ops, using the already-signed Jzz -- the physical minus is baked into Jzz).
    B_loc is the operator conjugate to the NV sigmaz(0), i.e. dropping the sigmaz(0) factor:

        B_loc = sum_{i=1}^{L-1} Jzz[0,i]/4 * sigmaz(i).

    NO extra minus sign -- Jzz already carries it, matching the Hamiltonian's NV-P1 term. (The
    overall sign of B_loc is anyway immaterial to S(omega), since C(t') is quadratic in B_loc and
    invariant under B_loc -> -B_loc; the fix is for convention consistency.)

    This is the observable A in the autocorrelation (stored as <B_loc(0) B_loc(t')> =
    conj <B_loc(t') B_loc(0)>; see the module docstring).

    Parameters
    ----------
    Jzz : np.ndarray
        Full (L, L) Ising coupling matrix (index 0 = NV). Only row 0 (NV-P1) is used.
    use_shell : bool
        If True, set ``B_loc.shell = True``.

    Returns
    -------
    Operator
        The B_loc field operator on the full L-site space.
    """
    L = config.L
    bloc_terms = [Jzz[0, i] / 4 * sigmaz(i) for i in range(1, L)]
    B_loc = op_sum(bloc_terms)
    B_loc.shell = use_shell
    return B_loc


# ==== AUTOCORR: compute_autocorr — autocorrelation C(t') of an observable (NO FFT) ====

def compute_autocorr(
    psi,
    A: Operator,
    H: Operator,
    tprime: np.ndarray,
) -> np.ndarray:
    """Autocorrelation C(t') of an observable A for a frozen state (NO FFT).

    Computes, over the grid ``tprime``,

        C(t') = <psi| A e^{i H t'} A e^{-i H t'} |psi> = conj( <psi| e^{i H t'} A e^{-i H t'} A |psi> )

    i.e. the CONJUGATE of <A(t') A(0)> (see the module docstring: ``State.dot`` conjugates its
    argument). Re C is the symmetrized correlator either way; take ``np.conj(C)`` before a
    sign-sensitive transform. Returns C only. The Fourier transform to a spectrum S(omega) is left to
    the caller downstream (C is complex in general, so a two-sided complex FFT is the correct transform).

    Parameters
    ----------
    psi : dynamite State
        Frozen state psi(t) at the measurement time (full NV+P1 space).
    A : Operator
        Observable, e.g. :func:`build_Bloc` output.
    H : Operator
        Evolution Hamiltonian for the t' loop (the P1-only H_P1).
    tprime : np.ndarray
        Uniformly spaced t' grid (must have >= 2 points, constant spacing). Assumed to start at
        tprime[0] (a nonzero start is handled by one up-front evolve to tprime[0]).

    Returns
    -------
    C : np.ndarray, shape (len(tprime),), complex
        The autocorrelation C(t').

    Notes
    -----
    The two states are advanced *incrementally* by the grid spacing dt' each step (O(N) total),
    rather than re-evolving 0 -> t' from scratch for every t' (which is O(N^2) because the Krylov
    cost grows with t'). Mathematically identical up to Krylov tolerance.
    """
    N = len(tprime)
    dt = tprime[1] - tprime[0]

    # Running states: b(t') = e^{-iHt'}|psi>,  ph(t') = e^{-iHt'} A|psi>. Both start at tprime[0].
    b = H.evolve(psi, tprime[0]) if tprime[0] != 0 else psi.copy()
    ph = A.dot(psi)                        # A|psi> at t'=0
    if tprime[0] != 0:
        ph = H.evolve(ph, tprime[0])
    b_buf = b.copy()
    ph_buf = ph.copy()

    C = np.empty(N, dtype=np.complex128)
    for k in range(N):
        # State.dot(x) = <x|self>, so this is <A ph(t'_k)| b(t'_k)> = conj <b| A |ph> = <A(0) A(t')>
        C[k] = b.dot(A.dot(ph))
        if k + 1 < N:                      # advance both by dt' (skip after the last sample)
            H.evolve(b, t=dt, result=b_buf); b, b_buf = b_buf, b
            H.evolve(ph, t=dt, result=ph_buf); ph, ph_buf = ph_buf, ph

    return C


# ==== AUTOCORR: pairwise helpers (component parsing, pair-set expansion, named observables) ====
def parse_components(components) -> list:
    """Validate/normalize a list of 2-letter component strings -> list of (a, b) upper-case tuples.

    Each entry ``"ab"`` means: component ``a`` on spin i (evolved to t'), ``b`` on spin j (t'=0).
    Letters must be in {X, Y, Z} (case-insensitive). Raises ValueError on malformed entries.
    """
    out = []
    for s in components:
        t = str(s).upper()
        if len(t) != 2 or t[0] not in SPIN_OPS or t[1] not in SPIN_OPS:
            raise ValueError(
                f"component {s!r} must be 2 letters from {{X,Y,Z}} (e.g. 'ZZ', 'YZ'); got {s!r}"
            )
        out.append((t[0], t[1]))
    return out


def expand_pairs(kind: str, L: int) -> list:
    """Expand a pair-set selector into a list of (i, j) P1 site-index pairs (sites 1..L-1).

    kind: all_ordered (all (i,j) incl i=j) | offdiag (i!=j) | upper (i<j) | upper_incl_diag (i<=j).
    """
    if kind not in PAIR_KINDS:
        raise ValueError(f"pairs {kind!r} not supported; use one of {PAIR_KINDS}")
    sites = range(1, L)
    if kind == "all_ordered":
        return [(i, j) for i in sites for j in sites]
    if kind == "offdiag":
        return [(i, j) for i in sites for j in sites if i != j]
    if kind == "upper":
        return [(i, j) for i in sites for j in sites if i < j]
    # upper_incl_diag
    return [(i, j) for i in sites for j in sites if i <= j]


def build_named_observable(name: str, Jzz: np.ndarray, use_shell: bool = False) -> Operator:
    """Build a named single observable for autocorr.observable.default.

    Registry (extend here to add more): ``"B_loc"`` -> :func:`build_Bloc`.
    """
    if name == "B_loc":
        return build_Bloc(Jzz, use_shell=use_shell)
    raise ValueError(f"unknown observable {name!r}; supported: {NAMED_OBSERVABLES}")


# ==== AUTOCORR: compute_pairwise_autocorr — P1-P1 two-point cross-correlators C^{ab}_{ij}(t') ====
def compute_pairwise_autocorr(
    psi,
    H: Operator,
    tprime: np.ndarray,
    pairs: list,
    components: list,
    use_shell: bool = False,
) -> np.ndarray:
    """Pairwise P1-P1 spin cross-correlators for a frozen state (NO FFT).

    For every component ``(a, b)`` and pair ``(i, j)``, computes over the grid ``tprime``

        C^{ab}_{ij}(t') = <psi| s_j^b e^{i H t'} s_i^a e^{-i H t'} |psi> = <s_j^b(0) s_i^a(t')>
                        = conj( <psi| e^{i H t'} s_i^a e^{-i H t'} s_j^b |psi> )

    with bare Pauli operators ``s^a = sigma^a`` (no 1/2). Same convention as
    :func:`compute_autocorr`: the CONJUGATE of <s_i^a(t') s_j^b(0)>, because ``State.dot``
    conjugates its argument (verified against dense numpy, tests/autocorr_sign_convention_check.py).
    Re C is unaffected. Returns a complex array of shape ``(len(components), len(pairs), len(tprime))``.

    Efficient shared-trajectory evaluation: with s^a Hermitian,
    ``C^{ab}_{ij}(t') = (s_i^a |u(t')>).dot(v_{jb}(t')) = <v_{jb}| s_i^a |u>`` where ``u = e^{-iHt'}|psi>`` and
    ``v_{jb} = e^{-iHt'} s_j^b|psi>``. Only ``u`` and the DISTINCT ``v_{jb}`` are evolved (once each,
    incrementally by dt'), reused across all correlators -> ~1 + 3*N_p1 trajectories rather than one
    evolve-pair per correlator.

    Parameters
    ----------
    psi : dynamite State
        Frozen state psi(t) at the measurement time.
    H : Operator
        Evolution Hamiltonian for the t' loop (the P1-only H_P1).
    tprime : np.ndarray
        Uniformly spaced t' grid (>= 2 points, constant spacing; nonzero start handled).
    pairs : list[tuple[int,int]]
        (i, j) P1 site-index pairs (see :func:`expand_pairs`).
    components : list[tuple[str,str]]
        (a, b) component letter pairs (see :func:`parse_components`).
    use_shell : bool
        Applied to the transiently-built single-spin operators.

    Returns
    -------
    C : np.ndarray, shape (len(components), len(pairs), len(tprime)), complex
    """
    n_comp = len(components)
    n_pair = len(pairs)
    N = len(tprime)
    dt = tprime[1] - tprime[0]
    t0 = tprime[0]

    def _op(letter, site):
        o = SPIN_OPS[letter](site)
        o.shell = use_shell
        return o

    # Distinct static ops (j, b) -> a v-trajectory each; distinct evolved ops (i, a).
    static_keys = sorted({(j, b) for (_, j) in pairs for (_, b) in components})
    evolved_keys = sorted({(i, a) for (i, _) in pairs for (a, _) in components})
    static_ops = {(j, b): _op(b, j) for (j, b) in static_keys}
    evolved_ops = {(i, a): _op(a, i) for (i, a) in evolved_keys}

    # u(t') = e^{-iHt'}|psi>, evolved to t0 to start.
    u = H.evolve(psi, t0) if t0 != 0 else psi.copy()
    u_buf = u.copy()
    # v_{jb}(t') = e^{-iHt'} s_j^b|psi>, evolved to t0 to start.
    v = {key: static_ops[key].dot(psi) for key in static_keys}
    if t0 != 0:
        v = {key: H.evolve(vec, t0) for key, vec in v.items()}
    v_buf = {key: vec.copy() for key, vec in v.items()}

    C = np.empty((n_comp, n_pair, N), dtype=np.complex128)
    for k in range(N):
        # w_{ia} = s_i^a |u(t'_k)>, reused across all pairs/components sharing (i, a).
        w = {key: evolved_ops[key].dot(u) for key in evolved_keys}
        for ci, (a, b) in enumerate(components):
            for pi, (i, j) in enumerate(pairs):
                # State.dot(x) = <x|self>: this is <v_{jb}| s_i^a |u> = conj <u| s_i^a |v_{jb}>
                C[ci, pi, k] = w[(i, a)].dot(v[(j, b)])
        if k + 1 < N:
            H.evolve(u, t=dt, result=u_buf); u, u_buf = u_buf, u
            for key in static_keys:
                H.evolve(v[key], t=dt, result=v_buf[key])
                v[key], v_buf[key] = v_buf[key], v[key]

    return C
