"""
Dynamite-based exact diagonalization simulation for NV-P1 spin systems.

This module provides the core simulation infrastructure using the dynamite library
for GPU-accelerated spin chain dynamics. It models NV center interactions with
P1 centers (substitutional nitrogen defects) in diamond.

Units: Energies in MHz, times in microseconds.
"""

from __future__ import annotations

import dataclasses
import json
import math
import os
import time
from itertools import combinations, product
from time import perf_counter
from typing import Optional
from timeit import timeit
import sys
from tqdm import tqdm

import h5py
import numpy as np
import numpy.random as npr
from numpy.random import Generator
import yaml
from dynamite import config
from dynamite.operators import Operator, op_sum, sigmax, sigmay, sigmaz, identity
from dynamite.states import State
from dynamite.tools import get_memory_usage
from dynamite.subspaces import Auto, Explicit

from time_grid import resolve_time_grid

# Import permitted legacy functions for spatial setup (per CLAUDE.md)
from dynamite_prune import maybe_prune_hamiltonian
from EDevolution_selectedcluster import (
    place_points,
    place_points_M_samples,
    MakeInteractionMatrices,
    PickOutEnsemble,
    density_conversion,
)


def set_config_L(L: int) -> None:
    """
    Set the total number of spins in the dynamite configuration.

    This must be called before constructing any operators or states.
    The system size L = 1 (NV) + N (P1 centers).

    Parameters
    ----------
    L : int
        Total number of spins (NV + P1). Must be positive.

    Examples
    --------
    >>> set_config_L(11)  # 1 NV + 10 P1 centers
    """
    if L <= 0:
        raise ValueError(f"L must be positive, got {L}")
    config.L = L


def build_H(
    Jpm: np.ndarray,
    Jzz: np.ndarray,
    Omega: float,
    omegas: Optional[np.ndarray] = None,
    return_p1: bool = False,
    hamiltonian_type: str = "full_H",
):
    """
    Build the full NV-P1 system Hamiltonian using dynamite operators.

    The Hamiltonian in the rotated frame is:
        H = (Omega/sqrt(2)) * sigma_x^{NV}
          + sum_i (omega_i/2) * sigma_z^{P1_i}
          + sum_i (Jzz[0,i]/4) * sigma_z^{NV} * sigma_z^{P1_i}
          + sum_{i<j} (Jzz[i,j]/4) * sigma_z^{P1_i} * sigma_z^{P1_j}
          + sum_{i<j} (Jpm[i,j]/2) * (sigma_x^i sigma_x^j + sigma_y^i sigma_y^j)
    
    NOTE: Jzz and Jpm are computed with negative signs!!!!!!!! 
    
    Parameters
    ----------
    Jpm : np.ndarray
        Flip-flop coupling matrix, shape: (L, L). The element Jpm[i,j] gives
        the sigma_+ sigma_- + h.c. coupling between spins i and j.
        Index 0 is the NV center; indices 1..L-1 are P1 centers.
    Jzz : np.ndarray
        Ising coupling matrix, shape: (L, L). The element Jzz[i,j] gives
        the sigma_z sigma_z coupling between spins i and j.
    Omega : float
        NV driving field strength (MHz). Applied as (Omega/sqrt(2)) * sigma_x.
    omegas : np.ndarray, optional
        On-site disorder for P1 centers, shape: (L-1,). If provided,
        adds sum_i (omegas[i]/2) * sigma_z^{P1_i} terms. Default is None.
    return_p1 : bool, optional
        If True, also return the P1-only sub-Hamiltonian H_p1 (P1-P1 interaction + onsite,
        no NV self-energy, no NV-P1 coupling) so callers can cache it for the autocorrelation
        evolution without rebuilding. Default False.
    hamiltonian_type : str, optional
        Selects which Hamiltonian is returned as the evolution operator ``H``:
        - ``"full_H"`` (default): full system = NV sector (drive + NV-P1) + P1 sector.
        - ``"P1_only"``: only the P1 sector (P1-P1 Ising + flip-flop + onsite), no NV terms.
        - ``"P1+NV-P1_ising"``: P1 sector + NV-P1 Ising coupling, but no NV transverse
          drive (Omega). NV is a static Ising-coupled spin.
        The returned ``H_p1`` (when ``return_p1`` is True) is always the P1 sector,
        regardless of this flag. Any other value raises ValueError.

    Returns
    -------
    Operator
        The selected system Hamiltonian ``H`` (when ``return_p1`` is False).
    tuple[Operator, Operator]
        ``(H, H_p1)`` when ``return_p1`` is True, where ``H_p1`` is the P1-only sector
        (identical to :func:`auto_corr.build_H_P1`). Note that for
        ``hamiltonian_type="P1_only"`` the returned ``H`` *is* ``H_p1``.

    Notes
    -----
    - config.L must be set before calling this function.
    - The NV center is at index 0; P1 centers are at indices 1 to L-1.
    - The factor of 1/sqrt(2) on Omega comes from the frame rotation.
    """
    L = config.L

    # --- P1-only sector: P1-P1 Ising + flip-flop + onsite disorder (sites 1..L-1) ---
    p1_terms = [
        Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4
        for i, j in combinations(range(1, L), 2)
    ]
    p1_terms += [
        Jpm[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
        for i, j in combinations(range(1, L), 2)
    ]
    if omegas is not None:
        if len(omegas) != L - 1:
            raise ValueError(
                f"omegas must have length L-1={L - 1}, got {len(omegas)}"
            )
        p1_terms += [omegas[i - 1] * sigmaz(i) / 2 for i in range(1, L)]

    H_p1: Optional[Operator] = op_sum(p1_terms) if p1_terms else None

    if hamiltonian_type == "P1_only":
        # Evolve under the bath sector only; NV drive + NV-P1 coupling dropped.
        if H_p1 is None:
            raise ValueError(
                "hamiltonian_type='P1_only' but the P1 sector is empty "
                "(no P1-P1 pairs and no onsite terms). Need L>=2 or onsite disorder."
            )
        H = H_p1
    elif hamiltonian_type == "full_H":
        # --- NV sector: self-energy + NV-P1 coupling ---
        H = (Omega / np.sqrt(2)) * sigmax(0)
        nv_p1_terms = [Jzz[0, i] * sigmaz(0) * sigmaz(i) / 4 for i in range(1, L)]
        if nv_p1_terms:
            H = H + op_sum(nv_p1_terms)
        # Full Hamiltonian = NV sector + P1 sector
        if H_p1 is not None:
            H = H + H_p1
    elif hamiltonian_type == "P1+NV-P1_ising":
        # P1 sector + NV-P1 Ising coupling, but NO NV transverse drive.
        nv_p1_terms = [Jzz[0, i] * sigmaz(0) * sigmaz(i) / 4 for i in range(1, L)]
        parts = []
        if H_p1 is not None:
            parts.append(H_p1)
        if nv_p1_terms:
            parts.append(op_sum(nv_p1_terms))
        if not parts:
            raise ValueError(
                "hamiltonian_type='P1+NV-P1_ising' but both the P1 sector and "
                "NV-P1 coupling are empty. Need L>=2."
            )
        H = op_sum(parts)
    else:
        raise ValueError(
            "hamiltonian_type must be 'full_H', 'P1_only', or 'P1+NV-P1_ising', "
            f"got {hamiltonian_type!r}"
        )

    if return_p1:
        return H, H_p1
    return H


# Cache for dynamite's basis-string -> Vec index convention. Probed once
# (per process) the first time a Haar state needs to be assembled.
_BASIS_CONVENTION: dict[str, Optional[bool]] = {"msb_first": None}


def _str_to_vec_idx(s: str) -> int:
    """Map a dynamite basis-state string to its underlying Vec index.

    dynamite's mapping between a basis-state string passed to ``State(state=s)``
    and the integer index of the nonzero amplitude in the underlying PETSc Vec
    is one of two conventions: MSB-first (``int(s, 2)``) or LSB-first
    (``int(s[::-1], 2)``). We probe the convention empirically on first use
    and cache the result.
    """
    if _BASIS_CONVENTION["msb_first"] is None:
        # Probe with a known string. config.L must be set.
        L_probe = config.L
        probe_s = "1" + "0" * (L_probe - 1)
        nz = int(np.nonzero(State(state=probe_s).to_numpy())[0][0])
        if nz == int(probe_s, 2):
            _BASIS_CONVENTION["msb_first"] = True
        elif nz == int(probe_s[::-1], 2):
            _BASIS_CONVENTION["msb_first"] = False
        else:
            raise RuntimeError(
                f"unexpected dynamite Vec convention: '{probe_s}' -> idx {nz}"
            )
    return int(s, 2) if _BASIS_CONVENTION["msb_first"] else int(s[::-1], 2)


def _nv_bit(NV_state: str) -> str:
    """Return the basis-state character for NV before the hadamard rotation.

    "+X" -> "0"  (hadamard maps |0> to (|0> + |1>)/sqrt(2) = |+x>)
    "-X" -> "1"  (hadamard maps |1> to (|0> - |1>)/sqrt(2) = |-x>)

    Raises ValueError on anything else (including "same"). Only called on
    the fresh-init path; "same" is a higher-layer sentinel that routes to
    the loaded-state branch before this function is reached.
    """
    if NV_state == "+X":
        return "0"
    if NV_state == "-X":
        return "1"
    raise ValueError(
        f"NV_state must be '+X' or '-X' on the fresh-init path; got {NV_state!r}"
    )


def _resolve_zero_couplings(sim_config: dict) -> Optional[list[tuple[int, int]]]:
    """
    Read ``sim_config["hamiltonian"]["zero_couplings"]`` as a list of (i, j) spin
    pairs whose couplings are removed (see :func:`apply_zero_couplings`), or None.
    """
    pairs = (sim_config.get("hamiltonian", {}) or {}).get("zero_couplings")
    if not pairs:
        return None
    return [(int(i), int(j)) for i, j in pairs]


def apply_zero_couplings(
    Jpm: np.ndarray, Jzz: np.ndarray, sim_config: dict
) -> tuple[np.ndarray, np.ndarray]:
    """
    Zero the couplings listed in ``sim_config["hamiltonian"]["zero_couplings"]``.

    Applied right after the interaction matrices are built, so the removed bonds
    are absent from both H and every observable built from the same J.

    Parameters
    ----------
    Jpm, Jzz : np.ndarray
        Coupling matrices in MHz, shape (L, L) each. Not modified.
    sim_config : dict
        Simulation config.

    Returns
    -------
    tuple[np.ndarray, np.ndarray]
        ``(Jpm, Jzz)``: the inputs if no pairs are listed, otherwise copies with
        both (i, j) and (j, i) set to 0 for every listed pair.
    """
    pairs = _resolve_zero_couplings(sim_config)
    if not pairs:
        return Jpm, Jzz
    L = Jzz.shape[0]
    Jpm, Jzz = Jpm.copy(), Jzz.copy()  # (L, L) each
    for i, j in pairs:
        if not (0 <= i < L and 0 <= j < L and i != j):
            raise ValueError(f"zero_couplings pair ({i}, {j}) invalid for L={L}")
        Jpm[i, j] = Jpm[j, i] = 0.0
        Jzz[i, j] = Jzz[j, i] = 0.0
    return Jpm, Jzz


def _resolve_onsite_disorder(sim_config: dict, realization_seed: int, n_p1: int) -> Optional[np.ndarray]:
    """Return the per-P1 onsite-disorder array from the sim_config, or None.

    Reads ``sim_config["disorder"]``:
      - ``onsite_enabled: false`` (or missing section) → returns None.
      - ``onsite_enabled: true``  → returns ``generate_onsite_disorders(...)``.

    Validation is strict on the enabled path (missing ``W``, ``W < 0`` raise).
    """
    disorder_cfg = sim_config.get("disorder", {}) or {}
    if not disorder_cfg.get("onsite_enabled", False):
        return None
    if "W" not in disorder_cfg:
        raise ValueError(
            "disorder.onsite_enabled: true requires disorder.W to be set."
        )
    W = float(disorder_cfg["W"])
    if W < 0:
        raise ValueError(
            f"disorder.W must be ≥ 0, got {W}"
        )
    return generate_onsite_disorders(seed=realization_seed, W=W, n_p1=n_p1)


def generate_onsite_disorders(seed: int, W: float, n_p1: int) -> np.ndarray:
    """Draw ``n_p1`` onsite-disorder strengths uniformly from ``[-W, W]``.

    Uses an independent RNG (``np.random.default_rng``) keyed by ``seed``
    so the output does not depend on prior numpy global RNG state. Returns
    a 1D array of length ``n_p1`` suitable for the ``omegas`` kwarg of
    :func:`build_H`.

    Parameters
    ----------
    seed : int
        Disorder seed. Reproducibility is required — None is not accepted.
    W : float
        Half-width of the uniform distribution. Must be ≥ 0. ``W=0``
        yields all-zeros (equivalent to disabled disorder).
    n_p1 : int
        Number of P1 spins (``L − 1``).
    """
    if seed is None:
        raise ValueError("generate_onsite_disorders: seed must be a concrete int")
    if W < 0:
        raise ValueError(f"generate_onsite_disorders: W must be ≥ 0, got {W}")
    rng = np.random.default_rng(seed=seed)
    return rng.uniform(-W, W, size=n_p1)


def build_rand_states(
    M: int = 1,
    seed: Optional[int] = None,
    use_Haar: bool = False,
    NV_state: str = "-X",
) -> list[State]:
    """
    Build M random initial states with NV polarized along the chosen X-axis.

    Each state has the NV center in the +X or -X eigenstate (per NV_state)
    and each P1 center in a random |0> / |1> computational basis state (or
    Haar-distributed, when use_Haar=True).

    Parameters
    ----------
    M : int, optional
        Number of random states to generate. Default is 1.
    seed : int, optional
        Random seed for reproducibility. If None, uses current RNG state.
    use_Haar : bool, optional
        If True, generate Haar-distributed states over the (L-1)-spin
        subspace tensored with the chosen NV branch.
    NV_state : str, optional
        "+X" -> NV in |+x> = (|0> + |1>)/sqrt(2).
        "-X" (default) -> NV in |-x> = (|0> - |1>)/sqrt(2).
        Any other value raises ValueError.

    Returns
    -------
    list[State]
        List of M dynamite State objects.

    Notes
    -----
    - config.L must be set before calling this function.
    - The Hadamard-like rotation (sigmaz + sigmax)/sqrt(2) is applied to
      every generated state. NV_state selects whether the pre-rotation
      basis-state has NV in |0> ("+X") or |1> ("-X").
    """
    if seed is not None:
        npr.seed(seed)

    L = config.L
    init_states: list[State] = []

    nv_bit = _nv_bit(NV_state)

    # Operator: (sigmaz + sigmax)/sqrt(2). Maps |0> -> |+x>, |1> -> |-x>.
    hadamard_nv: Operator = (sigmaz(0) + sigmax(0)) / np.sqrt(2)

    def _binary_strings(N):
        for combo in product('01', repeat=N):
            yield nv_bit + ''.join(combo)

    def _complex_normal_gen(N):
        for _ in range(N):
            yield npr.normal(0, np.sqrt(0.5)) + 1j * npr.normal(0, np.sqrt(0.5))

    for _ in range(M):
        if use_Haar:

            # Vectorized Haar state generation. Produces the same Vec content
            # as the equivalent loop
            #     init_state = State(s_0) * c_0
            #     for s, c in zip(rest_of_strings, rest_of_coeffs):
            #         init_state += State(s) * c
            # with the same numpy seed (the legacy _complex_normal_gen drew
            # one (real, imag) pair per iter, so the flat real-Gaussian
            # sequence is [r_0, i_0, r_1, i_1, ...]). Avoids 2^(L-1)
            # individual PETSc Vec allocations + axpys.
            n_amp = 2 ** (L - 1)
            flat = npr.normal(0, np.sqrt(0.5), size=2 * n_amp)
            coeffs = flat[0::2] + 1j * flat[1::2]

            full = np.zeros(2 ** L, dtype=complex)
            for j in range(n_amp):
                s = nv_bit + format(j, f"0{L - 1}b")
                full[_str_to_vec_idx(s)] = coeffs[j]

            # Init via a known basis state so dynamite marks the State as
            # initialized, then overwrite the underlying Vec in one shot.
            init_state = State(state="0" * L)
            init_state.vec.setArray(full)
            init_state.vec.assemble()

            init_state = hadamard_nv * init_state
            init_state.normalize()
            init_states.append(init_state)

        else:
            # Random bit string for P1 centers (indices 1 to L-1)
            bit_string = npr.randint(0, 2, size=L - 1)
            bit_string_str = "".join(map(str, bit_string))

            # NV starts in |0> or |1> (per NV_state), P1s in random basis states.
            init_state = State(state=nv_bit + bit_string_str)

            # Apply rotation to put NV in +x or -x eigenstate.
            init_state = hadamard_nv * init_state
            init_states.append(init_state)

    return init_states


import re as _re

_PAIRWISE_NV_P1_RE = _re.compile(r"^NV-P1 pair \((\d+),(\d+)\)$")
_PAIRWISE_P1_ZZ_RE = _re.compile(r"^P1-P1 ZZ pair \((\d+),(\d+)\)$")
_PAIRWISE_P1_PM_RE = _re.compile(r"^P1-P1 pm pair \((\d+),(\d+)\)$")


def _atomic_write_progress(
    path: str,
    attrs: dict,
    datasets: dict[str, np.ndarray],
) -> None:
    """Write a progress HDF5 file atomically (.tmp + os.replace).

    Flat layout: each key in `datasets` becomes a top-level dataset; each key
    in `attrs` becomes a root attribute. Used for both mid-evolve checkpoints
    (default mode) and outer-loop checkpoints (batch mode); semantics are
    encoded in `attrs`.
    """
    tmp = path + ".tmp"
    with h5py.File(tmp, "w") as f:
        for k, v in attrs.items():
            f.attrs[k] = v
        for k, arr in datasets.items():
            f.create_dataset(k, data=np.asarray(arr))
    os.replace(tmp, path)


def _load_progress(path: str) -> tuple[dict, dict[str, np.ndarray]]:
    """Read a progress HDF5 file; return (attrs, datasets)."""
    attrs: dict = {}
    datasets: dict[str, np.ndarray] = {}
    with h5py.File(path, "r") as f:
        for k in f.attrs:
            attrs[k] = f.attrs[k]
        for k in f.keys():
            datasets[k] = f[k][:]
    return attrs, datasets


def _cleanup_default_checkpoint(ckpt_dir: str) -> None:
    """Remove psi state files + progress.h5 + the dir itself. Idempotent."""
    if not ckpt_dir or not os.path.isdir(ckpt_dir):
        return
    for fname in os.listdir(ckpt_dir):
        try:
            os.remove(os.path.join(ckpt_dir, fname))
        except OSError:
            pass
    try:
        os.rmdir(ckpt_dir)
    except OSError:
        pass


def _save_state(state: State, path: str) -> None:
    """Persist a dynamite State to disk via state.save(path).

    dynamite writes paired files <path>.vec and <path>.metadata. Ensures
    the parent directory exists; overwrites any prior files at the same
    base path.
    """
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    state.save(path)


def _load_state(path: str) -> State:
    """Load a dynamite State from paired files written by ``_save_state``.

    Verifies both <path>.vec and <path>.metadata exist; raises
    FileNotFoundError naming the missing component otherwise.
    """
    for ext in (".vec", ".metadata"):
        p = path + ext
        if not os.path.exists(p):
            raise FileNotFoundError(
                f"missing dynamite State component: {p} "
                f"(expected pair: {path}.vec + {path}.metadata)"
            )
    return State.from_file(path)


RESET_WEIGHT_SIDECAR_FORMAT = "nv_reset_importance_weight/v1"


def _save_reset_weight_sidecar(state_path: str, payload: dict) -> None:
    """Write the importance-weight sidecar next to a saved State.

    File is ``<state_path>.weight.json``, i.e. it sits beside the
    ``.vec``/``.metadata`` pair produced by ``_save_state``. Overwrites.
    """
    with open(state_path + ".weight.json", "w") as fh:
        json.dump(payload, fh, indent=1)


def _load_reset_weight_sidecar(state_path: str) -> Optional[dict]:
    """Read the importance-weight sidecar for a saved State, if present.

    Returns None when the file does not exist (the caller decides whether
    that is a legal "legacy chain / chain start" case or an error — see
    the missing-sidecar rules in build_single). A file that exists but is
    corrupt or lacks ``cumulative_weight`` raises: a chain must never
    silently continue with a wrong prior weight.
    """
    p = state_path + ".weight.json"
    if not os.path.exists(p):
        return None
    with open(p) as fh:
        d = json.load(fh)  # malformed JSON raises here — fail loudly
    if not isinstance(d, dict) or "cumulative_weight" not in d:
        raise ValueError(f"malformed reset-weight sidecar (no cumulative_weight): {p}")
    return d


RESET_SEED_POLICIES = ("legacy", "per_trajectory")


def resolve_reset_seed(
    sim_config: dict,
    realization_seed: int,
    init_state_seed: int,
) -> int | list[int]:
    """Return the seed entropy for one NV-reset measurement draw.

    Two policies, selected by ``simulation.reset_seed_policy``:

    ``legacy`` (default)
        ``init_state_seed + simulation.reset_seed_offset``. Keyed on the
        init-state axis and the per-cycle salt only — **not** on
        ``realization_seed``, so at a fixed cycle every realization sharing an
        init-state seed decides its measurement outcome from the same uniform.
        Retained so pre-existing configs reproduce their published output
        bit-identically.

    ``per_trajectory``
        ``[realization_seed, init_state_seed, cycle_index]`` fed to
        ``np.random.default_rng`` as ``SeedSequence`` entropy. Independent
        across all three axes with no hand-rolled seed arithmetic, so every
        (trajectory, cycle) gets its own draw. Requires
        ``simulation.cycle_index``. A 4th entropy slot is reserved should a
        cycle ever perform more than one reset.

    Returns
    -------
    int | list[int]
        Value to pass as ``reset_seed``; ``default_rng`` accepts either form.
    """
    policy = sim_config.get("simulation", {}).get("reset_seed_policy", "legacy")
    if policy not in RESET_SEED_POLICIES:
        raise ValueError(
            f"simulation.reset_seed_policy must be one of {RESET_SEED_POLICIES}; "
            f"got {policy!r}"
        )

    if policy == "legacy":
        offset = sim_config.get("simulation", {}).get("reset_seed_offset", 0)
        return init_state_seed + offset

    cycle_index = sim_config.get("simulation", {}).get("cycle_index", None)
    if cycle_index is None:
        raise ValueError(
            "simulation.reset_seed_policy: per_trajectory requires "
            "simulation.cycle_index (distinct per cooling cycle)."
        )
    if not isinstance(cycle_index, int) or isinstance(cycle_index, bool) or cycle_index < 0:
        raise ValueError(
            f"simulation.cycle_index must be a non-negative int; got {cycle_index!r}"
        )
    return [realization_seed, init_state_seed, cycle_index]


def resolve_reset_epsilon(sim_config: dict) -> tuple[float, bool]:
    """Return ``(epsilon, key_present)`` for reset importance sampling.

    ``simulation.reset_sampling_epsilon`` mixes the reset proposal
    Q(m) = (1-eps)*P(m) + eps/2. eps = 0.0 (the default) reproduces the
    legacy Born sampler bit-identically.

    ``key_present`` reports whether the key exists in the config at all
    (even at value 0.0): its presence marks the chain as IS-aware, which
    tightens the missing-sidecar rules in ``build_single``.
    """
    sim = sim_config.get("simulation", {}) or {}
    key_present = "reset_sampling_epsilon" in sim
    eps = sim.get("reset_sampling_epsilon", 0.0)
    if isinstance(eps, bool) or not isinstance(eps, (int, float)):
        raise ValueError(
            f"simulation.reset_sampling_epsilon must be a float; got {eps!r}"
        )
    eps = float(eps)
    if not (0.0 <= eps < 1.0):
        raise ValueError(
            f"simulation.reset_sampling_epsilon must be in [0, 1); got {eps}"
        )
    return eps, key_present


def resolve_reset_chain_start(sim_config: dict) -> bool:
    """Return ``simulation.reset_sampling_chain_start`` (default False).

    True declares this job the genuinely first weighted reset of a chain,
    permitting a missing weight sidecar to mean prior W = 1.0 even though
    the config is IS-aware.
    """
    v = sim_config.get("simulation", {}).get("reset_sampling_chain_start", False)
    if not isinstance(v, bool):
        raise ValueError(
            f"simulation.reset_sampling_chain_start must be a bool; got {v!r}"
        )
    return v


@dataclasses.dataclass(frozen=True)
class ResetSampleInfo:
    """Provenance of one importance-sampled NV-reset draw."""
    outcome: str            # sampled branch: "+X" or "-X"
    prob_X: float           # clamped Born probability of +X
    p_m: float              # Born probability of the sampled branch
    q_m: float              # proposal probability of the sampled branch
    weight_factor: float    # p_m / q_m; exactly 1.0 when epsilon == 0.0
    epsilon: float
    used_zero_weight_fallback: bool  # sampled branch had p_m == 0.0 exactly


def _nv_reset_on_loaded(
    state: State,
    NV_state: str,
    reset_seed: int | list[int],
    epsilon: float = 0.0,
) -> tuple[State, ResetSampleInfo]:
    """X-basis measurement-based NV reset on a loaded state.

    Simulates a real NV X-basis measurement: sample the outcome, project +
    renormalize, then apply ``sigmaz(0)`` if the outcome doesn't match the
    requested ``NV_state``. The P1 part of the loaded state is preserved up
    to measurement back-action and the unitary ``sigmaz ⊗ I_P1``.

    With ``epsilon > 0`` the outcome is drawn from the mixed proposal
    Q(m) = (1-eps)*P(m) + eps/2 instead of the Born distribution P, and the
    returned ``ResetSampleInfo.weight_factor`` carries the importance ratio
    p_m/q_m the trajectory's cumulative weight must be multiplied by. The
    physical projection and normalization are unchanged. At ``epsilon == 0``
    the draw is bit-identical to the legacy Born sampler (same single
    uniform, q == p in IEEE754) and weight_factor is the literal 1.0.

    Zero-weight fallback: if the sampled branch has p_m == 0.0 exactly
    (possible only when epsilon > 0), P_m|psi> cannot be normalized. The
    sampled outcome and weight_factor = 0.0 are recorded as-is, and the
    OTHER (nonzero) branch is propagated solely as a numerical placeholder —
    the trajectory contributes W*O = 0 regardless.

    NV_state must be ``"+X"`` or ``"-X"`` (caller is expected to
    short-circuit ``"same"``). reset_seed must be concrete entropy — an int, or
    a sequence of ints for the ``per_trajectory`` policy (see
    ``resolve_reset_seed``). Reproducibility is non-negotiable; ``None`` raises
    ``ValueError``.
    """
    if NV_state not in ("+X", "-X"):
        raise ValueError(
            f"_nv_reset_on_loaded: NV_state must be '+X' or '-X'; got {NV_state!r}"
        )
    if reset_seed is None:
        raise ValueError(
            "_nv_reset_on_loaded: reset_seed is required for reproducibility"
        )
    if not (0.0 <= epsilon < 1.0):
        raise ValueError(
            f"_nv_reset_on_loaded: epsilon must be in [0, 1); got {epsilon}"
        )

    proj_X = (sigmax(0) + identity()) / 2     # projector onto NV's |+x> eigenspace
    proj_mX = (-sigmax(0) + identity()) / 2   # projector onto NV's |-x> eigenspace

    prob_X_raw = float(proj_X.expectation(state))
    prob_mX_raw = float(proj_mX.expectation(state))
    assert abs(prob_X_raw + prob_mX_raw - 1.0) < 1e-10, (
        f"NV X-basis projector probabilities do not sum to 1 "
        f"(prob_X={prob_X_raw:.6e}, prob_mX={prob_mX_raw:.6e}, "
        f"sum={prob_X_raw + prob_mX_raw:.6e}); loaded state may not be normalized."
    )
    # Only float-precision excursions may be clamped; anything larger is a
    # genuine bug (e.g. p = 1.03) and must fail loudly, never be clamped.
    assert -1e-14 < prob_X_raw < 1.0 + 1e-14, (
        f"NV X-basis probability out of [0,1] beyond float precision: "
        f"prob_X={prob_X_raw!r}"
    )
    p_X = min(max(prob_X_raw, 0.0), 1.0)
    p_mX = 1.0 - p_X

    # Proposal Q(m) = (1-eps)*P(m) + eps/2. At eps=0, q == p exactly in
    # IEEE754, so the draw below is bit-identical to the legacy sampler.
    q_X = (1.0 - epsilon) * p_X + epsilon / 2.0
    q_mX = (1.0 - epsilon) * p_mX + epsilon / 2.0

    rng = np.random.default_rng(seed=reset_seed)
    is_X = rng.random() < q_X    # same single uniform as legacy

    outcome = "+X" if is_X else "-X"
    p_m = p_X if is_X else p_mX
    q_m = q_X if is_X else q_mX

    used_zero_weight_fallback = False
    if epsilon == 0.0:
        weight_factor = 1.0      # exact: legacy path never touches p_m/q_m
    elif p_m == 0.0:
        # Sampled a physically impossible branch (only reachable via the
        # eps/2 mix-in). Record the outcome and zero weight as-is.
        weight_factor = 0.0
        used_zero_weight_fallback = True
    else:
        weight_factor = p_m / q_m    # q_m >= eps/2 > 0: no division by zero

    # Zero-weight fallback: P_m|psi> is a null vector and cannot be
    # normalized, so propagate the other branch purely as a placeholder.
    branch_is_X = is_X if not used_zero_weight_fallback else (not is_X)
    post_proj_state = (proj_X * state) if branch_is_X else (proj_mX * state)
    post_proj_state.normalize()

    # sigma_z(0) swaps |+x> and |-x>: apply iff the propagated branch is the wrong one.
    if (branch_is_X and NV_state == "-X") or ((not branch_is_X) and NV_state == "+X"):
        post_proj_state = sigmaz(0) * post_proj_state

    return post_proj_state, ResetSampleInfo(
        outcome=outcome,
        prob_X=p_X,
        p_m=p_m,
        q_m=q_m,
        weight_factor=weight_factor,
        epsilon=epsilon,
        used_zero_weight_fallback=used_zero_weight_fallback,
    )



def _cleanup_batch_checkpoint(ckpt_path: str) -> None:
    """Remove a single batch-mode checkpoint file. Idempotent."""
    if ckpt_path and os.path.exists(ckpt_path):
        try:
            os.remove(ckpt_path)
        except OSError:
            pass


def _write_time_grid_attrs(
    f: h5py.File, config: Optional[dict], times: Optional[np.ndarray]
) -> None:
    """Stamp the measurement grid onto an open result file.

    The file used to carry only ``dt`` (and only when that key was in the yaml),
    so nothing downstream could tell which grid a file was on — ``total_time``
    never reached the output at all. Written unconditionally, the same way
    ``reset_seed_policy`` makes the reset convention self-describing.

    ``dt`` is deliberately left to the caller: its historical
    "only-if-in-the-yaml" behaviour is preserved so existing readers see no
    change.
    """
    if times is None:
        return
    times = np.asarray(times, dtype=float)
    f.attrs["total_time"] = float(times[-1])
    f.attrs["n_time_points"] = int(len(times))
    f.attrs["n_steps"] = int(len(times) - 1)

    time_scale, tau = "linear", None
    if config is not None:
        # A config that fails to resolve cannot have produced this run, but a
        # half-hand-built config (tests, notebooks) can — fall back to the
        # spacing rather than refusing to stamp anything.
        try:
            spec = resolve_time_grid(config)
        except ValueError:
            spec = None
        if spec is not None:
            time_scale = spec["time_scale"]
            if time_scale == "log":
                tau = spec["time_scale_tau"]
    if not _is_uniform(np.diff(times)) and time_scale == "linear":
        time_scale = "custom"
    f.attrs["time_scale"] = time_scale
    if tau is not None:
        f.attrs["time_scale_tau"] = float(tau)


def _write_reset_seed_attrs(
    f: h5py.File,
    config: Optional[dict],
    reset_seed_entropy: Optional[int | list[int]],
) -> None:
    """Stamp NV-reset seed provenance onto an open result file.

    Written unconditionally so a file's reset convention is self-describing:
    ``reset_seed_policy`` plus, when the policy is ``per_trajectory``,
    ``cycle_index``. ``reset_seed_entropy`` is the literal entropy handed to
    ``default_rng`` and is present only when a reset actually fired (i.e. a
    ``use_saved_state`` run) — its absence means no reset happened.
    """
    if config is None:
        return
    sim_config = config.get("simulation", {})
    policy = sim_config.get("reset_seed_policy", "legacy")
    f.attrs["reset_seed_policy"] = policy
    if policy == "legacy":
        f.attrs["reset_seed_offset"] = sim_config.get("reset_seed_offset", 0)
    else:
        f.attrs["cycle_index"] = sim_config.get("cycle_index", -1)
    if reset_seed_entropy is not None:
        f.attrs["reset_seed_entropy"] = np.atleast_1d(
            np.asarray(reset_seed_entropy, dtype=np.int64)
        )


def _write_reset_weight_attrs(f: h5py.File, sim: "BatchSimulation") -> None:
    """Stamp importance-sampling weight provenance onto an open result file.

    Present only on chained (use_saved_state) runs built with IS-aware code;
    absence of ``reset_weight`` means W = 1 (legacy files). Raw observable
    datasets stay unweighted — W*O is formed at processing time.
    """
    if sim._reset_weight is None:
        return
    f.attrs["reset_weight"] = float(sim._reset_weight)          # cumulative W_n
    f.attrs["reset_prior_weight"] = float(sim._reset_prior_weight)
    f.attrs["reset_epsilon"] = float(
        sim._reset_epsilon if sim._reset_epsilon is not None else 0.0
    )
    if sim._reset_weight_factor is not None:  # absent when NV_state == "same"
        f.attrs["reset_weight_factor"] = float(sim._reset_weight_factor)
        f.attrs["reset_outcome"] = sim._reset_outcome
        f.attrs["reset_prob_X"] = float(sim._reset_prob_X)
        f.attrs["used_zero_weight_fallback"] = bool(sim._reset_zero_weight_fallback)


def _save_results_to_hdf5(f: h5py.File, results: dict[str, np.ndarray]) -> None:
    """Write results dict to an open HDF5 file.

    Collective observables are saved as flat root-level datasets.
    Pairwise observables are grouped under /pairwise/NV-P1/ and /pairwise/P1-P1/
    as 2D matrices with a 'pairs' attribute listing (i, j) indices per row.
    """
    # Separate collective vs pairwise results
    nv_p1_pairs: list[tuple[int, int]] = []
    nv_p1_data: list[np.ndarray] = []
    p1_zz_pairs: list[tuple[int, int]] = []
    p1_zz_data: list[np.ndarray] = []
    p1_pm_pairs: list[tuple[int, int]] = []
    p1_pm_data: list[np.ndarray] = []

    # Reserved keys for the energy spectral density (written as a grouped block below).
    spectral_P = results.get("spectral_density")
    spectral_eigvals = results.get("spectral_eigvals")

    # ==== AUTOCORR: save skip-keys (START) ====
    # Reserved keys for the autocorrelation (written as a grouped /autocorr/ block below).
    _AUTOCORR_KEYS = (
        "autocorr_C", "autocorr_tprime", "autocorr_snapshot_times",
        "autocorr_pw_C", "autocorr_pw_components", "autocorr_pw_pairs",
    )
    # ==== AUTOCORR: save skip-keys (END) ====

    for key, array in results.items():
        if key in ("spectral_density", "spectral_eigvals"):
            continue  # handled as a grouped /spectral_density/ block
        if key in _AUTOCORR_KEYS:
            continue  # handled as a grouped /autocorr/ block  # AUTOCORR
        m = _PAIRWISE_NV_P1_RE.match(key)
        if m:
            nv_p1_pairs.append((int(m.group(1)), int(m.group(2))))
            nv_p1_data.append(array)
            continue
        m = _PAIRWISE_P1_ZZ_RE.match(key)
        if m:
            p1_zz_pairs.append((int(m.group(1)), int(m.group(2))))
            p1_zz_data.append(array)
            continue
        m = _PAIRWISE_P1_PM_RE.match(key)
        if m:
            p1_pm_pairs.append((int(m.group(1)), int(m.group(2))))
            p1_pm_data.append(array)
            continue
        # Collective observable — save flat
        f.create_dataset(key, data=array)

    # Save pairwise as grouped 2D matrices
    if nv_p1_data:
        grp = f.create_group("pairwise/NV-P1")
        grp.create_dataset("ZZ", data=np.stack(nv_p1_data))
        grp.attrs["pairs"] = np.array(nv_p1_pairs, dtype=np.int32)

    if p1_zz_data or p1_pm_data:
        grp = f.create_group("pairwise/P1-P1")
        if p1_zz_data:
            grp.create_dataset("ZZ", data=np.stack(p1_zz_data))
            grp.attrs["pairs_ZZ"] = np.array(p1_zz_pairs, dtype=np.int32)
        if p1_pm_data:
            grp.create_dataset("pm", data=np.stack(p1_pm_data))
            grp.attrs["pairs_pm"] = np.array(p1_pm_pairs, dtype=np.int32)

    # Energy spectral density: P[t, i] = |<E_i|psi(t)>|^2 + the P1 eigenvalues.
    if spectral_P is not None:
        grp = f.create_group("spectral_density")
        grp.create_dataset("P", data=np.asarray(spectral_P))          # (n_steps+1, dim_P1)
        if spectral_eigvals is not None:
            grp.create_dataset("eigvals", data=np.asarray(spectral_eigvals))  # (dim_P1,)

    # ==== AUTOCORR: save group write (START) ====
    # Autocorrelation C(t') at each snapshot time (NO FFT; spectrum computed downstream).
    #   /autocorr/tprime, /autocorr/snapshot_times        -- shared axes
    #   /autocorr/default/C (n_snap, n_t')                -- default single observable
    #   /autocorr/pairwise/{C, components, pairs}         -- P1-P1 cross-correlators
    autocorr_default = results.get("autocorr_C")
    autocorr_pw = results.get("autocorr_pw_C")
    if autocorr_default is not None or autocorr_pw is not None:
        grp = f.create_group("autocorr")
        grp.create_dataset("tprime", data=np.asarray(results["autocorr_tprime"]))         # (n_t',)
        grp.create_dataset("snapshot_times", data=np.asarray(results["autocorr_snapshot_times"]))  # (n_snap,)
        if autocorr_default is not None:
            dgrp = grp.create_group("default")
            dgrp.create_dataset("C", data=np.asarray(autocorr_default))                    # (n_snap, n_t') complex
        if autocorr_pw is not None:
            pgrp = grp.create_group("pairwise")
            pgrp.create_dataset("C", data=np.asarray(autocorr_pw))                         # (n_snap, n_comp, n_pairs, n_t')
            pgrp.create_dataset("components", data=np.asarray(results["autocorr_pw_components"]))  # (n_comp,) S2
            pgrp.create_dataset("pairs", data=np.asarray(results["autocorr_pw_pairs"]))    # (n_pairs, 2) int32
    # ==== AUTOCORR: save group write (END) ====


class _ZeroObservable:
    """
    Stand-in for a pair-energy operator whose coupling is exactly zero.

    Supports the two things the measurement loops use: a settable ``shell``
    attribute and ``expectation(state)``, which returns 0.
    """

    shell: bool = False

    def expectation(self, state: State) -> complex:
        return 0j


def build_energy_ops(
    Omega: float,
    Jpm: np.ndarray,
    Jzz: np.ndarray,
    pairwise: bool = False,
    use_shell: bool = False,
    omegas: Optional[np.ndarray] = None,
) -> tuple[list[Operator], list[str]]:
    """
    Build energy observable operators for measuring system dynamics.

    Constructs operators corresponding to different energy contributions.
    Only includes operators that have non-empty terms (e.g., P1-P1 terms
    are excluded when there is only 1 P1 center).

    Parameters
    ----------
    Omega : float
        NV driving field strength (MHz).
    Jpm : np.ndarray
        Flip-flop coupling matrix, shape: (L, L).
    Jzz : np.ndarray
        Ising coupling matrix, shape: (L, L).
    pairwise : bool
        If True, also include per-pair energy operators:
        - 'NV-P1 pair (0,j)' for each P1 center j
        - 'P1-P1 ZZ pair (i,j)' and 'P1-P1 pm pair (i,j)' for each P1-P1 pair
    use_shell : bool
        If True, set ``op.shell = True`` on every returned Operator so that
        ``op.expectation()`` runs matrix-free (no cached sparse matrix).
        Recommended for GPU runs with many observables to avoid materializing
        large per-op caches.
    omegas : np.ndarray, optional
        Per-P1 onsite-disorder strengths, shape ``(L-1,)`` — the same array
        handed to :func:`build_H`. When provided (and L > 1) an extra
        ``"P1 onsite energy"`` operator is returned and folded into
        ``"total energy"``. Pass ``None`` (the default) to reproduce the
        pre-2026-08 behaviour exactly.

    Returns
    -------
    ops : list[Operator]
        List of energy operators. Always includes:
        - H_nv: NV self-energy
        - H_total: Total system energy
        Conditionally includes (if terms exist):
        - H_nv_p1: NV-P1 interaction energy
        - H_p1_zz: P1-P1 Ising energy
        - H_p1_pm: P1-P1 flip-flop energy
        - H_p1_total: Total P1-P1 energy
        - H_onsite: P1 onsite-disorder energy (only when ``omegas`` is given)
    ops_names : list[str]
        Descriptive names for each operator (same length as ops).

    Notes
    -----
    - config.L must be set before calling this function.
    - These operators can be used with State.expectation() to measure
      energy components during time evolution.
    - The number of returned operators depends on L:
      - L=1: Only NV energy and total energy (2 operators)
      - L=2: NV energy, NV-P1 energy, total energy (3 operators)
      - L>=3: All 6 operators (7 with ``omegas``)
    - **"total energy" is ⟨H⟩ only when ``omegas`` matches what was passed to**
      :func:`build_H`. H is time-independent, so a correct "total energy" is
      conserved along an evolution; drift means a term is missing. Files written
      before this parameter existed carry a "total energy" that excludes the
      onsite term — the presence of a "P1 onsite energy" dataset is the marker
      for which definition an h5 uses.
    """
    L = config.L
    _t_ops = _tic()  # timing

    ops: list[Operator] = []
    ops_names: list[str] = []

    # NV self-energy (always present)
    H_nv: Operator = (Omega / np.sqrt(2)) * sigmax(0)
    ops.append(H_nv)
    ops_names.append("NV energy")

    # Track total Hamiltonian
    H_total = H_nv

    # NV-P1 interaction
    nv_p1_terms = [Jzz[0, i] * sigmaz(0) * sigmaz(i) / 4 for i in range(1, L)]
    if nv_p1_terms:
        H_nv_p1 = op_sum(nv_p1_terms)
        ops.append(H_nv_p1)
        ops_names.append("NV-P1 energy")
        H_total = H_total + H_nv_p1

    # P1-P1 Ising
    p1_zz_terms = [
        Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4
        for i, j in combinations(range(1, L), 2)
    ]
    H_p1_zz = None
    if p1_zz_terms:
        H_p1_zz = op_sum(p1_zz_terms)
        ops.append(H_p1_zz)
        ops_names.append("P1-P1 ZZ")
        H_total = H_total + H_p1_zz

    # P1-P1 flip-flop
    p1_pm_terms = [
        Jpm[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
        for i, j in combinations(range(1, L), 2)
    ]
    H_p1_pm = None
    if p1_pm_terms:
        H_p1_pm = op_sum(p1_pm_terms)
        ops.append(H_p1_pm)
        ops_names.append("P1-P1 flip-flop")
        H_total = H_total + H_p1_pm

    # Total P1-P1 energy (only if both components exist)
    if H_p1_zz is not None and H_p1_pm is not None:
        ops.append(H_p1_zz + H_p1_pm)
        ops_names.append("P1-P1 energy")
    elif H_p1_zz is not None:
        ops.append(H_p1_zz)
        ops_names.append("P1-P1 energy")
    elif H_p1_pm is not None:
        ops.append(H_p1_pm)
        ops_names.append("P1-P1 energy")

    # P1 onsite-disorder energy. Must stay term-for-term identical to the onsite
    # block in build_H, or "total energy" stops measuring the Hamiltonian that is
    # actually being evolved. L > 1 guard: at L=1 range(1, 1) is empty and
    # op_sum([]) raises.
    if omegas is not None and L > 1:
        if len(omegas) != L - 1:
            raise ValueError(
                f"omegas must have length L-1={L - 1}, got {len(omegas)}"
            )
        H_onsite = op_sum([omegas[i - 1] * sigmaz(i) / 2 for i in range(1, L)])
        ops.append(H_onsite)
        ops_names.append("P1 onsite energy")
        H_total = H_total + H_onsite

    # Total energy (always present)
    ops.append(H_total)
    ops_names.append("total energy")

    # Per-pair energy operators (optional). A bond removed via
    # hamiltonian.zero_couplings has an exactly-zero coupling; dynamite drops
    # zero terms and cannot build the resulting empty operator, so that bond is
    # recorded as 0 through _ZeroObservable (keeps the file layout).
    if pairwise:
        # NV-P1 pairs: Jzz[0,j] * σ_z(0)σ_z(j) / 4
        for j in range(1, L):
            ops.append(
                Jzz[0, j] * sigmaz(0) * sigmaz(j) / 4 if Jzz[0, j] != 0 else _ZeroObservable()
            )
            ops_names.append(f"NV-P1 pair (0,{j})")

        # P1-P1 pairs: ZZ and flip-flop separately
        for i, j in combinations(range(1, L), 2):
            ops.append(
                Jzz[i, j] * sigmaz(i) * sigmaz(j) / 4 if Jzz[i, j] != 0 else _ZeroObservable()
            )
            ops_names.append(f"P1-P1 ZZ pair ({i},{j})")

            ops.append(
                Jpm[i, j] * (sigmax(i) * sigmax(j) + sigmay(i) * sigmay(j)) / 2
                if Jpm[i, j] != 0 else _ZeroObservable()
            )
            ops_names.append(f"P1-P1 pm pair ({i},{j})")

    # Apply shell mode uniformly to all ops if requested
    _add("setup:build_energy_ops", _t_ops)  # timing
    _t_ops = _tic()  # timing
    for op in ops:
        op.shell = use_shell
    # shell=True makes every observable matrix-free, so each expectation() recomputes the operator
    # action instead of doing a stored-matrix matvec. Setting it is free; measured cost per step is
    # small (0.8% of a CPU step) — see the STEP TIMING notes below.
    _add(f"setup:obs_shell={use_shell}", _t_ops)  # timing

    return ops, ops_names


def build_energy_ops_batch(
    Jpm_lst: list[np.ndarray],
    Jzz_lst: list[np.ndarray],
    Omega: float,
    pairwise: bool = False,
    use_shell: bool = False,
    omegas_lst: Optional[list[np.ndarray]] = None,
) -> list[list[tuple[Operator, str]]]:
    """
    Build energy observable operators for multiple realizations.

    This function generates realization-specific observable operators required
    by Simulation.simulate() when spatial pruning results in different system
    sizes (L) per realization. Each realization gets its own list of compatible
    dynamite Operators.

    Parameters
    ----------
    Jpm_lst : list[np.ndarray]
        List of flip-flop coupling matrices in MHz, one per realization.
        Each matrix has shape (L_r, L_r) where L_r is the system size for
        that realization.
    Jzz_lst : list[np.ndarray]
        List of Ising coupling matrices in MHz, one per realization.
        Each matrix has shape (L_r, L_r).
    Omega : float
        NV driving field strength (MHz). Same for all realizations.

    Returns
    -------
    observables_batch : list[list[tuple[Operator, str]]]
        List of length n_realizations, where each element is a list of
        (Operator, name) tuples for that realization. Compatible with
        Simulation.simulate(observables_batch=...).

    Raises
    ------
    ValueError
        If len(Jpm_lst) != len(Jzz_lst).

    See Also
    --------
    build_energy_ops : Builds operators for a single realization.
    Simulation.simulate : Consumes the observables_batch for time evolution.

    Examples
    --------
    >>> Jpm_lst, Jzz_lst = sim.get_interaction_matrices_lst()
    >>> obs_batch = build_energy_ops_batch(Jpm_lst, Jzz_lst, Omega=0.1)
    >>> sim.simulate(total_time=20.0, dt=0.02, observables_batch=obs_batch)
    """
    if len(Jpm_lst) != len(Jzz_lst):
        raise ValueError(
            f"len(Jpm_lst)={len(Jpm_lst)} != len(Jzz_lst)={len(Jzz_lst)}. "
            "Interaction matrix lists must have the same length."
        )

    if omegas_lst is not None and len(omegas_lst) != len(Jpm_lst):
        raise ValueError(
            f"len(omegas_lst)={len(omegas_lst)} != len(Jpm_lst)={len(Jpm_lst)}. "
            "Onsite-disorder list must have one entry per realization."
        )

    observables_batch: list[list[tuple[Operator, str]]] = []

    for idx, (Jpm, Jzz) in enumerate(zip(Jpm_lst, Jzz_lst)):
        # Set config.L based on matrix size
        L = Jpm.shape[0]
        set_config_L(L)

        # Build operators for this realization
        ops, ops_names = build_energy_ops(
            Omega, Jpm, Jzz, pairwise=pairwise, use_shell=use_shell,
            omegas=None if omegas_lst is None else omegas_lst[idx],
        )

        # Convert to list of (Operator, name) tuples
        obs_list: list[tuple[Operator, str]] = list(zip(ops, ops_names))
        observables_batch.append(obs_list)

    return observables_batch


# ==== STEP TIMING (START) ====
# Always-on breakdown of where a run's wall time goes, printed at the end of every simulate_*
# call so it lands in the job's .out log. Splits one-time setup from per-step cost, and each step
# into evolve vs measure with a per-observable breakdown.
#
# Overhead is a handful of perf_counter() calls per step: nanoseconds against a step that takes
# 0.18 s on GPU and ~27 s on CPU. Cheap enough to leave on everywhere.
#
# What it established when it was added (L=17, dt=2.0, 7 collective observables, W=10):
#   - The Krylov exponentiation inside evolve() is ~99% of every step on CPU. Measurement of all
#     7 observables is 0.8% (0.21 s against 26.8 s), so shell-mode observables are NOT the reason
#     CPU runs are slow — a natural suspicion that this instrumentation killed.
#   - Turning hpc.use_shell off buys ~11% (27.03 -> 24.04 s/step) for 10x the memory
#     (140 MB -> 1378 MB), because H becomes a stored sparse matrix instead of matrix-free.
#   - Within the 0.8% spent measuring, the three observables carrying flip-flop terms cost ~65x
#     the purely diagonal ones; a sigma_z-only operator needs no matvec.
# See the "Where the CPU time actually goes" section of BENCHMARKS.md.
#
# Reading the report: `step:` rows are the per-step phases and are the ones that matter at scale;
# `setup:` rows are paid once per task; `obs:` rows break the measure phase down by observable.
#
# The accumulators are module-level, so they aggregate over everything a single process runs.
# `build_single` / `build_realization` therefore reset them: each starts a new unit of work whose
# report should cover only itself. Without that reset, chunk mode (several pairs per process) made
# every report after the first a running total — `SETUP TOTAL` and `per step` grew 1x, 2x, 3x, 4x
# across a 4-pair chunk while the true per-step cost was flat, which reads as a slowdown that is
# not there. The `mean s` column was always correct, since its denominator accumulated too.

_TIMING: dict[str, float] = {}      # phase -> accumulated seconds
_TIMING_STEPS: dict[str, list] = {}  # phase -> per-step seconds, for spread not just the mean
_TIMING_CALLS: dict[str, int] = {}   # autocorr phase -> t' evolve calls made (for s/call)


def _tic() -> float:
    return perf_counter()


def _timing_reset() -> None:
    """Clear the accumulators so the next report covers one unit of work only.

    Called at the top of build_single (one pair) and build_realization (one
    realization). In default and batch mode a process does exactly one of
    those, so this changes nothing; in chunk mode it is what keeps each pair's
    report self-contained.
    """
    _TIMING.clear()
    _TIMING_STEPS.clear()
    _TIMING_CALLS.clear()


def _add(key: str, t0: float, per_step: bool = False) -> float:
    """Accumulate elapsed time since t0 under `key`. Returns the elapsed value."""
    dt_ = perf_counter() - t0
    _TIMING[key] = _TIMING.get(key, 0.0) + dt_
    if per_step:
        _TIMING_STEPS.setdefault(key, []).append(dt_)
    return dt_


def _add_autocorr(key: str, t0: float, n_calls: int) -> float:
    """Accumulate one autocorr snapshot under ``autocorr:<key>`` plus its t' evolve-call count.

    The report divides the accumulated time by the call count, giving the per-call cost that
    ``submit_jobs`` charges as ``hpc.est_s_per_tprime_call`` (it includes the cheap per-point
    A.dot / inner products, exactly as the estimate should).
    """
    full = f"autocorr:{key}"
    dt_ = _add(full, t0, per_step=True)
    _TIMING_CALLS[full] = _TIMING_CALLS.get(full, 0) + int(n_calls)
    return dt_


def _autocorr_n_calls(n_tprime: int, n_traj: int) -> int:
    """t' evolve calls in one snapshot: each trajectory advanced n_tprime - 1 times."""
    return n_traj * (int(n_tprime) - 1)


def _timing_report(header: str, n_steps: Optional[int] = None) -> None:
    """Print the accumulated breakdown. Called at the end of a simulate_* method."""
    if not _TIMING:
        return
    setup = {k: v for k, v in _TIMING.items() if k.startswith("setup:")}
    steps = {k: v for k, v in _TIMING.items() if k.startswith("step:")}
    obs = {k: v for k, v in _TIMING.items() if k.startswith("obs:")}
    ac = {k: v for k, v in _TIMING.items() if k.startswith("autocorr:")}

    print("\n" + "=" * 72)
    print(f"STEP TIMING — {header}")
    print("=" * 72)

    if setup:
        print(f"{'one-time setup':<34}{'total s':>12}")
        print("-" * 46)
        for k in sorted(setup, key=setup.get, reverse=True):
            print(f"  {k[6:]:<32}{setup[k]:>12.3f}")
        print(f"  {'SETUP TOTAL':<32}{sum(setup.values()):>12.3f}")

    if steps:
        total = sum(steps.values())
        print(f"\n{'per-step phase':<34}{'total s':>12}{'mean s':>10}"
              f"{'min s':>9}{'max s':>9}{'% of steps':>12}")
        print("-" * 86)
        for k in sorted(steps, key=steps.get, reverse=True):
            per = _TIMING_STEPS.get(k, [])
            mean = (sum(per) / len(per)) if per else float("nan")
            lo = min(per) if per else float("nan")
            hi = max(per) if per else float("nan")
            share = 100.0 * steps[k] / total if total else float("nan")
            print(f"  {k[5:]:<32}{steps[k]:>12.3f}{mean:>10.4f}"
                  f"{lo:>9.4f}{hi:>9.4f}{share:>11.1f}%")
        print(f"  {'STEP TOTAL':<32}{total:>12.3f}")
        if n_steps:
            print(f"  {'per step':<32}{total / n_steps:>12.4f} s")

    if obs:
        tot_obs = sum(obs.values())
        print(f"\n{'per-observable measure':<34}{'total s':>12}{'% of measure':>14}")
        print("-" * 60)
        for k in sorted(obs, key=obs.get, reverse=True):
            share = 100.0 * obs[k] / tot_obs if tot_obs else float("nan")
            print(f"  {k[4:]:<32}{obs[k]:>12.3f}{share:>13.1f}%")

    if ac:
        # Kept out of the step: rows so `per step` stays the main-loop cost. s/call is what
        # submit_jobs' hpc.est_s_per_tprime_call should be set from.
        ac_label = "autocorr (t' loop)"
        print(f"\n{ac_label:<34}{'total s':>12}{'snaps':>7}{'s/snap':>10}"
              f"{'calls':>9}{'s/call':>10}")
        print("-" * 82)
        for k in sorted(ac, key=ac.get, reverse=True):
            n_snap = len(_TIMING_STEPS.get(k, []))
            calls = _TIMING_CALLS.get(k, 0)
            per_snap = ac[k] / n_snap if n_snap else float("nan")
            per_call = ac[k] / calls if calls else float("nan")
            print(f"  {k[9:]:<32}{ac[k]:>12.3f}{n_snap:>7d}{per_snap:>10.2f}"
                  f"{calls:>9d}{per_call:>10.4f}")

    print("\nNote: on GPU the evolve/measure split is only meaningful because expectation()")
    print("returns a value and must synchronise; kernels are otherwise asynchronous. On the")
    print("CPU path these numbers are exact.")
    print("=" * 72 + "\n")
# ==== STEP TIMING (END) ====


def _resolve_times(
    total_time: float, dt: float, times: Optional[np.ndarray]
) -> tuple[np.ndarray, int, np.ndarray]:
    """Resolve the measurement grid for an evolve loop.

    ``times=None`` reproduces the historical uniform grid from ``total_time``
    and ``dt`` byte-for-byte. Otherwise the caller-supplied grid wins (built by
    ``time_grid.build_time_grid`` from the config) and ``dt`` is used only for
    log lines.

    Returns
    -------
    (times, n_steps, dts)
        ``dts[i]`` is the evolution length of step ``i``, i.e. the argument for
        ``H.evolve(psi, t=dts[i])``. Constant on a uniform grid.
    """
    if times is None:
        n_steps = int(total_time / dt)
        times = np.linspace(0, total_time, n_steps + 1)
        # The literal dt, not np.diff(times): for dt = 0.02 / 0.2 the linspace
        # diffs wobble in the last bits (up to 12 distinct values over 1000
        # steps), so reusing them would perturb every legacy result. This
        # reproduces the historical evolve argument exactly.
        return times, n_steps, np.full(n_steps, float(dt))

    times = np.asarray(times, dtype=float)
    if times.ndim != 1 or len(times) < 2:
        raise ValueError(
            f"times must be a 1-D array of at least 2 points; got shape "
            f"{times.shape}"
        )
    return times, len(times) - 1, np.diff(times)


def _is_uniform(dts: np.ndarray) -> bool:
    """Are all step lengths equal to within float wobble?"""
    return bool(len(dts)) and bool(np.ptp(dts) <= 1e-9 * dts.max())


def _checkpoint_grid_matches(
    ckpt_times: Optional[np.ndarray], times: np.ndarray, start_step: int
) -> tuple[bool, str]:
    """Is a checkpoint's time grid the same as the one we are about to run?

    Resume restores by step *index*, so a checkpoint taken on a different grid
    would relabel psi with the wrong physical time — silently, and regardless of
    whether the grid is uniform. The checkpoint's ``times`` prefix has always
    been written; it just was never read back.

    A checkpoint with no ``times`` dataset predates this check and is accepted
    (the old behaviour) as long as its length is consistent.

    Returns
    -------
    (ok, why)
        ``why`` is a human-readable reason when ``ok`` is False, else "".
    """
    if ckpt_times is None:
        return True, ""
    ckpt_times = np.asarray(ckpt_times, dtype=float)
    if len(ckpt_times) != start_step + 1:
        return False, (
            f"checkpoint has {len(ckpt_times)} time points but claims "
            f"step_done={start_step} ({start_step + 1} expected)"
        )
    if start_step + 1 > len(times):
        return False, (
            f"checkpoint holds {start_step + 1} time points, past the end of "
            f"the requested grid ({len(times)} points)"
        )
    if not np.allclose(ckpt_times, times[: start_step + 1], rtol=1e-12, atol=0.0):
        return False, (
            f"time grid changed (checkpoint t[{start_step}]="
            f"{ckpt_times[-1]:.6g}, config t[{start_step}]="
            f"{times[start_step]:.6g})"
        )
    return True, ""


def _grid_label(times: np.ndarray, dt: float) -> str:
    """``dt=...`` for a uniform grid, ``dt range=[min, max]`` otherwise."""
    dts = np.diff(times)
    if _is_uniform(dts):
        return f"dt={dt if dt is not None else dts[0]} μs"
    return f"dt range=[{dts.min():.4g}, {dts.max():.4g}] μs (non-uniform)"


# =============================================================================
# Phase 3: Simulation Class
# =============================================================================


class Simulation:
    """
    Unified wrapper for NV-P1 spin system simulations using dynamite.

    This class manages the complete simulation pipeline: loading configuration,
    building Hamiltonians via legacy spatial functions and dynamite operators,
    running time evolution, and saving results to HDF5.

    Attributes
    ----------
    config : dict or None
        Parsed simulation configuration from YAML file.
    realizations : list or None
        List of realization data, each containing Hamiltonians, interaction
        matrices, initial states, and metadata.
    results : dict or None
        Simulation results keyed by (realization_seed, init_state_seed).
    H_memory_stats : dict or None
        Memory usage statistics for Hamiltonian matrix construction, with keys:
        "average_GB", "max_GB", "min_GB", "total_GB". Populated by build_simulation().

    Examples
    --------
    >>> sim = Simulation()
    >>> config = sim.load_sim_config("sim_configs/config_template.yaml")
    >>> sim.build_simulation(config)
    >>> sim.simulate(total_time=20.0, dt=0.02, observables=my_obs_list)
    >>> sim.save_results()
    """

    def __init__(self) -> None:
        """
        Initialize an empty Simulation object.

        All attributes are set to None and populated by subsequent method calls.
        """
        self.config: Optional[dict] = None
        self.store_var: bool = False
        self.results: Optional[dict] = None
        self.H_memory_stats: Optional[dict] = None

        # Internal storage (populated by build_simulation if store_var=True)
        self._points_lst: Optional[list[np.ndarray]] = None
        self._Jpm_lst: Optional[list[np.ndarray]] = None
        self._Jzz_lst: Optional[list[np.ndarray]] = None
        self._H_lst: Optional[list[Operator]] = None
        self._init_states_lst: Optional[list[list[State]]] = None

        # Seeds and metadata for lazy regeneration
        self._point_seed: Optional[int] = None
        self._init_state_seed: Optional[int] = None
        self._n_realizations: int = 0
        self._n_init_states: int = 0
        self._realization_seeds: list[Optional[int]] = []
        self._box_size: Optional[float] = None
        self._built: bool = False

    def load_sim_config(self, yaml_path: str) -> dict:
        """
        Load and parse a YAML configuration file.

        Parameters
        ----------
        yaml_path : str
            Path to the YAML configuration file (e.g., "sim_configs/config.yaml").

        Returns
        -------
        dict
            Parsed configuration dictionary with keys: "physical", "prunning",
            "sampling", "output".

        Raises
        ------
        FileNotFoundError
            If the specified YAML file does not exist.
        yaml.YAMLError
            If the YAML file is malformed.

        Notes
        -----
        The returned config is also stored in self.config for later use.
        """
        with open(yaml_path, "r") as f:
            sim_config: dict = yaml.safe_load(f)
        self.config = sim_config
        return sim_config

    def build_simulation(self, sim_config: dict, store_var: bool, use_shell: bool) -> None:
        """
        Build all simulation components from a configuration dictionary.

        This method performs the following steps for each realization:
        1. Generate random P1 positions using `place_points_M_realizations`, store the point list if store_var
        2. Compute interaction matrices using `MakeInteractionMatrices`, store the Jpm and Jzz matrices list if store_var
        3. Build the dynamite Hamiltonian using `build_H`, store the hamiltonian list if store_var
        4. Generate random initial states using `build_rand_states`, store the random initial states if store_var

        Performance profiling is performed around H.build_mat() for each realization:
        - Memory usage (before/after) is measured using dynamite.tools.get_memory_usage()
        - Execution time is measured using time.perf_counter()
        - Memory stats are saved to self.H_memory_stats and printed
        - Timing stats are printed but not saved

        Parameters
        ----------
        sim_config : dict
            Configuration dictionary with keys:
            - "physical": N_p1, Omega, number_density_ppm, d_min
            - "prunning": dimer_cutoff_ratio, include_single_cutoff, truncate_ensemble
            - "sampling": n_realizations, n_init_states, point_seed, init_state_seed
        store_var : bool
            If True, store intermediate data (points, interaction matrices,
            Hamiltonians, initial states) in memory for later access via getters.
            If False, only store seeds and regenerate data on-demand to save memory.
        use_shell : bool
            If True, computes H on the fly. This saves more memory but may incurr more 
            computation time 

        Returns
        -------
        None

        Raises
        ------
        ValueError
            If required configuration keys are missing.

        Notes
        -----
        - This method sets dynamite's config.L for each realization based on
          the number of spins.
        - When store_var=False, data is regenerated deterministically using
          stored seeds when accessed via getter methods.
        - After completion, self.H_memory_stats contains {"average_GB", "max_GB",
          "min_GB", "total_GB"} for Hamiltonian matrix memory usage.

        See Also
        --------
        dynamite.tools.get_memory_usage : Memory measurement function.
        """
        # Extract config parameters
        physical = sim_config["physical"]
        prunning = sim_config["prunning"]
        sampling = sim_config["sampling"]

        N_p1 = physical["N_p1"]
        Omega = physical["Omega"]
        number_density_ppm = physical["number_density_ppm"]
        d_min = physical["d_min"]

        n_realizations = sampling["n_realizations"]
        n_init_states = sampling["n_init_states"]
        point_seed = sampling["point_seed"]
        init_state_seed = sampling["init_state_seed"]
        use_Haar = sampling.get("use_Haar", False)

        # Store config for later use
        self.config = sim_config
        self.store_var = store_var
        self._use_Haar = use_Haar

        # Compute box size from density
        P1_density = number_density_ppm * density_conversion
        box_size = (N_p1 / P1_density) ** (1 / 3)
        self._box_size = box_size

        # Generate all point realizations
        points_lst = place_points_M_samples(
            N_p1, box_size, d_min=d_min, M=n_realizations, seed=point_seed
        )

        # Initialize storage
        if store_var:
            self._points_lst = points_lst
            self._Jpm_lst = []
            self._Jzz_lst = []
            self._H_lst = []
            self._init_states_lst = []

        # Profiling accumulators
        build_times = []
        memory_usages_gb = []

        # Store seeds for lazy regeneration
        self._point_seed = point_seed
        self._init_state_seed = init_state_seed
        self._n_realizations = n_realizations
        self._n_init_states = n_init_states
        self._realization_seeds = []

        for i, points in enumerate(points_lst):
            realization_seed = point_seed + i if point_seed is not None else None
            self._realization_seeds.append(realization_seed)

            # Compute interaction matrices (SI units -> MHz)
            Jpm_raw, Jzz_raw = MakeInteractionMatrices(points, box_size)
            Jpm = Jpm_raw * 1e-6
            Jzz = Jzz_raw * 1e-6
            Jpm, Jzz = apply_zero_couplings(Jpm, Jzz, sim_config)

            if store_var:
                self._Jpm_lst.append(Jpm)
                self._Jzz_lst.append(Jzz)

            # Set system size and build Hamiltonian
            L = len(points)
            set_config_L(L)
            omegas = _resolve_onsite_disorder(sim_config, realization_seed, n_p1=L - 1)
            ham_type = sim_config.get("hamiltonian", {}).get("type", "full_H")
            H = build_H(
                Jpm, Jzz, Omega, omegas=omegas, hamiltonian_type=ham_type,
            )
            H.shell = use_shell

            # Profile H.build_mat()
            mem_before = get_memory_usage()
            dur = timeit(H.build_mat, number=1, globals=globals())
            mem_after = get_memory_usage()

            # Record profiling data
            mem_used_gb = mem_after - mem_before
            build_times.append(dur)
            memory_usages_gb.append(mem_used_gb)

            if store_var:
                self._H_lst.append(H)

            # Generate initial states for this realization
            # Note: All realizations use the same set of init_state_seeds
            state_seed = init_state_seed
            init_states = build_rand_states(M=n_init_states, seed=state_seed, use_Haar=use_Haar)

            if store_var:
                self._init_states_lst.append(init_states)

        # Compute and store memory statistics
        self.H_memory_stats = {
            "average_GB": np.mean(memory_usages_gb),
            "max_GB": np.max(memory_usages_gb),
            "min_GB": np.min(memory_usages_gb),
            "total_GB": np.sum(memory_usages_gb),
        }

        # Compute timing statistics (not saved, only printed)
        total_build_time = np.sum(build_times)
        avg_build_time = np.mean(build_times)

        # Print profiling summary
        print("=" * 60)
        print("Build Profiling Summary")
        print("=" * 60)
        print(f"Number of realizations: {n_realizations}")
        print("-" * 60)
        print(f"Number of initial states: {n_init_states}")
        print("-" * 60)
        print("Timing:")
        print(f"  Total build time:   {total_build_time:.4f} s")
        print(f"  Average per matrix: {avg_build_time:.4f} s")
        print("-" * 60)
        print("Memory (H.build_mat()):")
        print(f"  Average: {self.H_memory_stats['average_GB']:.6f} GB")
        print(f"  Max:     {self.H_memory_stats['max_GB']:.6f} GB")
        print(f"  Min:     {self.H_memory_stats['min_GB']:.6f} GB")
        print(f"  Total:   {self.H_memory_stats['total_GB']:.6f} GB")
        print("=" * 60)

        self._built = True

    def get_points_lst(self) -> list[np.ndarray]:
        """
        Get the list of spin position arrays for all realizations.

        Returns stored points if available, otherwise regenerates them
        deterministically using the stored seeds.

        Returns
        -------
        list[np.ndarray]
            List of length n_realizations, where each element is an array
            of shape (L, 3) containing spin coordinates in meters.
            Index 0 is the NV center; indices 1..L-1 are P1 centers.

        Raises
        ------
        RuntimeError
            If build_simulation() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_simulation() must be called before get_points_lst()")

        # Return stored points if available
        if self._points_lst is not None:
            return self._points_lst

        # Regenerate points using stored seeds
        physical = self.config["physical"]
        N_p1 = physical["N_p1"]
        d_min = physical["d_min"]

        points_lst = place_points_M_samples(
            N_p1,
            self._box_size,
            d_min=d_min,
            M=self._n_realizations,
            seed=self._point_seed,
        )
        return points_lst

    def get_interaction_matrices_lst(self) -> tuple[list[np.ndarray], list[np.ndarray]]:
        """
        Get the interaction matrices for all realizations.

        Returns stored matrices if available, otherwise regenerates them
        deterministically using stored seeds (may call get_points_lst internally).

        Returns
        -------
        Jpm_lst : list[np.ndarray]
            List of flip-flop coupling matrices in MHz, each of shape (L, L).
        Jzz_lst : list[np.ndarray]
            List of Ising coupling matrices in MHz, each of shape (L, L).

        Raises
        ------
        RuntimeError
            If build_simulation() has not been called first.
        """
        if not self._built:
            raise RuntimeError(
                "build_simulation() must be called before get_interaction_matrices_lst()"
            )

        # Return stored matrices if available
        if self._Jpm_lst is not None and self._Jzz_lst is not None:
            return self._Jpm_lst, self._Jzz_lst

        # Regenerate matrices from points
        points_lst = self.get_points_lst()

        Jpm_lst: list[np.ndarray] = []
        Jzz_lst: list[np.ndarray] = []

        for points in points_lst:
            Jpm_raw, Jzz_raw = MakeInteractionMatrices(points, self._box_size)
            Jpm, Jzz = apply_zero_couplings(Jpm_raw * 1e-6, Jzz_raw * 1e-6, self.config)  # MHz
            Jpm_lst.append(Jpm)
            Jzz_lst.append(Jzz)

        return Jpm_lst, Jzz_lst

    def get_H_lst(self) -> list[Operator]:
        """
        Get the Hamiltonians for all realizations.

        Returns stored Hamiltonians if available, otherwise regenerates them
        deterministically using stored seeds (may call get_interaction_matrices_lst
        internally).

        Returns
        -------
        list[Operator]
            List of dynamite Operator objects, one per realization.

        Raises
        ------
        RuntimeError
            If build_simulation() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_simulation() must be called before get_H_lst()")

        # Return stored Hamiltonians if available
        if self._H_lst is not None:
            return self._H_lst

        # Regenerate Hamiltonians from interaction matrices
        Jpm_lst, Jzz_lst = self.get_interaction_matrices_lst()
        points_lst = self.get_points_lst()
        Omega = self.config["physical"]["Omega"]

        H_lst: list[Operator] = []

        for idx, (Jpm, Jzz, points) in enumerate(zip(Jpm_lst, Jzz_lst, points_lst)):
            L = len(points)
            set_config_L(L)
            r_seed = self._realization_seeds[idx] if self._realization_seeds else None
            omegas = (
                _resolve_onsite_disorder(self.config, r_seed, n_p1=L - 1)
                if r_seed is not None else None
            )
            ham_type = self.config.get("hamiltonian", {}).get("type", "full_H")
            H = build_H(
                Jpm, Jzz, Omega, omegas=omegas, hamiltonian_type=ham_type,
            )
            H_lst.append(H)

        return H_lst

    def get_init_states_lst(self) -> list[list[State]]:
        """
        Get the initial states for all realizations.

        Returns stored states if available, otherwise regenerates them
        deterministically using stored seeds.

        Returns
        -------
        list[list[State]]
            Nested list of shape (n_realizations, n_init_states), where each
            element is a dynamite State with NV polarized along -x and P1
            centers in random computational basis states.

        Raises
        ------
        RuntimeError
            If build_simulation() has not been called first.
        """
        if not self._built:
            raise RuntimeError(
                "build_simulation() must be called before get_init_states_lst()"
            )

        # Return stored states if available
        if self._init_states_lst is not None:
            return self._init_states_lst

        # Regenerate initial states using stored seeds
        points_lst = self.get_points_lst()

        init_states_lst: list[list[State]] = []

        for i, points in enumerate(points_lst):
            L = len(points)
            set_config_L(L)

            # Note: All realizations use the same set of init_state_seeds
            state_seed = self._init_state_seed
            init_states = build_rand_states(M=self._n_init_states, seed=state_seed, use_Haar=self._use_Haar)
            init_states_lst.append(init_states)

        return init_states_lst

    def simulate(
        self,
        total_time: float,
        dt: float,
        observables_batch: list[list[tuple[Operator, str]]],
        *,
        times: Optional[np.ndarray] = None,
    ) -> None:
        """
        Run time evolution for all realizations and initial states.

        Performs Krylov-based time evolution using dynamite's H.evolve() method,
        measuring the provided observables at each time step.

        Parameters
        ----------
        total_time : float
            Total simulation time in microseconds (μs). Ignored when ``times``
            is given.
        dt : float
            Time step for evolution in microseconds (μs). Ignored when ``times``
            is given, apart from log lines.
        observables_batch : list[list[tuple[Operator, str]]]
            List of lists, where each sub-list corresponds to a specific realization.
            Each sub-list contains (operator, name) tuples specifying which observables
            to measure. This structure is required because spatial pruning may result
            in different system sizes (L) per realization, requiring realization-specific
            dynamite Operators.
        times : np.ndarray, optional
            Explicit measurement grid (from ``time_grid.build_time_grid``). May be
            non-uniform; each step then evolves by ``np.diff(times)[i]``. When
            omitted, the uniform grid from ``total_time``/``dt`` is used.

        Returns
        -------
        None
            Results are stored in self.results with structure:
            {(realization_seed, init_state_seed): {"times": array, "obs_name": array, ...}}

        Raises
        ------
        RuntimeError
            If build_simulation() has not been called first.
        ValueError
            If len(observables_batch) does not match the number of realizations.

        Notes
        -----
        - Time arrays have shape (n_steps + 1,) including t=0.
        - Observable arrays have shape (n_steps + 1,) for each measured quantity.
        """
        if not self._built:
            raise RuntimeError("build_simulation() must be called before simulate()")

        if len(observables_batch) != self._n_realizations:
            raise ValueError(
                f"len(observables_batch)={len(observables_batch)} does not match "
                f"n_realizations={self._n_realizations}. Each realization requires "
                "its own list of observables due to potentially different system sizes."
            )

        # Get data via lazy-loading getters (regenerates if not stored)
        H_lst = self.get_H_lst()
        init_states_lst = self.get_init_states_lst()
        points_lst = self.get_points_lst()

        times, n_steps, dts = _resolve_times(total_time, dt, times)

        # Initialize results storage
        self.results = {}

        total_runs = self._n_realizations * self._n_init_states
        run_count = 0

        print("=" * 60)
        print("Starting Simulation")
        print("=" * 60)
        print(f"Realizations: {self._n_realizations}")
        print(f"Initial states per realization: {self._n_init_states}")
        print(f"Total runs: {total_runs}")
        print(
            f"Time steps: {n_steps} ({_grid_label(times, dt)}, "
            f"total={times[-1]} μs)"
        )
        print("-" * 60)

        sim_start = perf_counter()

        for r_idx, (H, init_states, points) in enumerate(
            zip(H_lst, init_states_lst, points_lst)
        ):
            realization_seed = self._realization_seeds[r_idx]
            L = len(points)
            set_config_L(L)

            # Get observables for this specific realization
            observables = observables_batch[r_idx]

            for s_idx, init_state in enumerate(init_states):
                run_count += 1
                # Note: All realizations use the same set of init_state_seeds
                init_state_seed = (
                    self._init_state_seed + s_idx
                    if self._init_state_seed is not None
                    else None
                )

                # Time this run
                run_start = perf_counter()

                # Initialize observable storage
                obs_data: dict[str, list[float]] = {name: [] for _, name in observables}

                # Measure initial expectation values
                for op, name in observables:
                    obs_data[name].append(op.expectation(init_state).real)

                # Time evolution
                psi = init_state.copy()
                result_state = init_state.copy()

                for step in tqdm(range(n_steps), desc="Evolving", unit="step", file=sys.stdout):
                    H.evolve(psi, t=dts[step], result=result_state)
                    # Measure observables
                    for op, name in observables:
                        obs_data[name].append(op.expectation(result_state).real)
                    # Swap buffers
                    psi, result_state = result_state, psi
                    
                # Store results as numpy arrays
                result_entry: dict[str, np.ndarray] = {"times": times.copy()}
                for name, values in obs_data.items():
                    result_entry[name] = np.array(values)

                self.results[(realization_seed, init_state_seed)] = result_entry

                run_elapsed = perf_counter() - run_start
                print(
                    f"  Run {run_count}/{total_runs}: "
                    f"realization_seed={realization_seed}, "
                    f"init_state_seed={init_state_seed} "
                    f"[{run_elapsed:.2f} s]"
                )

        sim_elapsed = perf_counter() - sim_start

        print("-" * 60)
        print(f"Simulation complete. {total_runs} runs stored in self.results.")
        print(f"Total simulation time: {sim_elapsed:.2f} s")
        print("=" * 60)


    def simulate_batch(self):
        return


    def print_config(self) -> None:
        """
        Print a summary of the current simulation configuration and state.

        Displays the loaded configuration parameters, number of realizations,
        system sizes after pruning, and any stored results.

        Returns
        -------
        None
            Output is printed to stdout.

        Notes
        -----
        - Safe to call at any point; will indicate which components are not yet loaded.
        """
        print("=" * 60)
        print("Simulation Configuration Summary")
        print("=" * 60)

        # Config status
        if self.config is None:
            print("Config: NOT LOADED")
        else:
            print("Config: LOADED")
            print("-" * 60)
            print("Physical Parameters:")
            physical = self.config.get("physical", {})
            print(f"  N_p1:               {physical.get('N_p1', 'N/A')}")
            print(f"  Omega:              {physical.get('Omega', 'N/A')} MHz")
            print(f"  number_density_ppm: {physical.get('number_density_ppm', 'N/A')} ppm")
            print(f"  d_min:              {physical.get('d_min', 'N/A')} m")

            print("-" * 60)
            print("Prunning Parameters:")
            prunning = self.config.get("prunning", {})
            print(f"  dimer_cutoff_ratio:    {prunning.get('dimer_cutoff_ratio', 'N/A')}")
            print(f"  include_single_cutoff: {prunning.get('include_single_cutoff', 'N/A')}")
            print(f"  truncate_ensemble:     {prunning.get('truncate_ensemble', 'N/A')}")

            print("-" * 60)
            print("Sampling Parameters:")
            sampling = self.config.get("sampling", {})
            print(f"  n_realizations:  {sampling.get('n_realizations', 'N/A')}")
            print(f"  n_init_states:   {sampling.get('n_init_states', 'N/A')}")
            print(f"  point_seed:      {sampling.get('point_seed', 'N/A')}")
            print(f"  init_state_seed: {sampling.get('init_state_seed', 'N/A')}")

            print("-" * 60)
            print("Output Parameters:")
            output = self.config.get("output", {})
            print(f"  output_dir:      {output.get('output_dir', 'N/A')}")
            print(f"  output_filename: {output.get('output_filename', 'N/A')}")

        print("-" * 60)
        print("Build Status:")
        if not self._built:
            print("  Simulation: NOT BUILT")
        else:
            print("  Simulation: BUILT")
            print(f"  store_var: {self.store_var}")
            print(f"  box_size: {self._box_size:.6e} m")
            print(f"  n_realizations: {self._n_realizations}")
            print(f"  n_init_states: {self._n_init_states}")
            print(f"  Points stored: {self._points_lst is not None}")
            print(f"  Matrices stored: {self._Jpm_lst is not None}")
            print(f"  Hamiltonians stored: {self._H_lst is not None}")
            print(f"  Init states stored: {self._init_states_lst is not None}")

        if self.H_memory_stats is not None:
            print("-" * 60)
            print("Hamiltonian Memory Stats:")
            print(f"  Average: {self.H_memory_stats['average_GB']:.6f} GB")
            print(f"  Max:     {self.H_memory_stats['max_GB']:.6f} GB")
            print(f"  Min:     {self.H_memory_stats['min_GB']:.6f} GB")
            print(f"  Total:   {self.H_memory_stats['total_GB']:.6f} GB")

        print("-" * 60)
        print("Results Status:")
        if self.results is None:
            print("  Results: NOT AVAILABLE (run simulate() first)")
        else:
            print(f"  Results: {len(self.results)} entries stored")

        print("=" * 60)

    def save_results(self) -> None:
        """
        Save simulation results to an HDF5 file.

        Writes all stored results to the HDF5 file specified in the configuration,
        using the hierarchy:
            /realization_seed_{seed}/init_state_seed_{seed}/
                - times: 1D array of time points
                - {observable_name}: 1D array of expectation values

        Returns
        -------
        None
            Results are written to disk at {output_dir}/{output_filename}.

        Raises
        ------
        RuntimeError
            If simulate() has not been called first.
        OSError
            If the output directory cannot be created or file cannot be written.

        Notes
        -----
        - The output directory is created if it does not exist.
        - Existing files with the same name are overwritten.
        """
        if self.results is None:
            raise RuntimeError("simulate() must be called before save_results()")

        # Get output configuration
        output_config = self.config["output"]
        output_dir = output_config["output_dir"]
        output_filename = output_config["output_filename"]

        # Create output directory if needed
        os.makedirs(output_dir, exist_ok=True)

        output_path = os.path.join(output_dir, output_filename)

        print("=" * 60)
        print("Saving Results to HDF5")
        print("=" * 60)
        print(f"Output path: {output_path}")
        print(f"Number of entries: {len(self.results)}")
        print("-" * 60)

        with h5py.File(output_path, "w") as f:
            # Add metadata at root level
            f.attrs["n_realizations"] = self._n_realizations
            f.attrs["n_init_states"] = self._n_init_states
            if self._point_seed is not None:
                f.attrs["point_seed_base"] = self._point_seed
            if self._init_state_seed is not None:
                f.attrs["init_state_seed_base"] = self._init_state_seed

            for (realization_seed, init_state_seed), data in self.results.items():
                # Create group hierarchy: /realization_seed_{}/init_state_seed_{}/
                r_seed_str = str(realization_seed) if realization_seed is not None else "None"
                i_seed_str = str(init_state_seed) if init_state_seed is not None else "None"

                group_path = f"realization_seed_{r_seed_str}/init_state_seed_{i_seed_str}"
                grp = f.create_group(group_path)

                # Save each dataset
                for key, array in data.items():
                    grp.create_dataset(key, data=array)

                print(f"  Saved: /{group_path}/ ({len(data)} datasets)")

        print("-" * 60)
        print(f"Results saved successfully to {output_path}")
        print("=" * 60)


# =============================================================================
# Phase 4: BatchSimulation Class for HPC Cluster Execution
# =============================================================================


class BatchSimulation:
    """
    Single-job simulation wrapper for HPC cluster execution.

    Unlike the Simulation class which handles multiple realizations and initial
    states, BatchSimulation processes exactly one (realization_seed, init_state_seed)
    pair. This enables embarrassingly parallel execution on SLURM clusters where
    each array task handles one job.

    Attributes
    ----------
    config : dict or None
        Parsed simulation configuration from YAML file.
    _points : np.ndarray or None
        Spin position array for this realization.
    _Jpm : np.ndarray or None
        Flip-flop coupling matrix for this realization.
    _Jzz : np.ndarray or None
        Ising coupling matrix for this realization.
    _H : Operator or None
        Hamiltonian operator for this realization.
    _init_state : State or None
        Single initial state for this job.
    _realization_seed : int or None
        Random seed used for point generation.
    _init_state_seed : int or None
        Random seed used for initial state generation.
    _results : dict or None
        Simulation results with times and observable arrays.

    Examples
    --------
    >>> batch_sim = BatchSimulation()
    >>> config = batch_sim.load_config("sim_configs/config.yaml")
    >>> batch_sim.build_single(config, realization_seed=309, init_state_seed=14)
    >>> obs = [(H, "total energy")]  # Build observables based on system size
    >>> results = batch_sim.simulate_single(total_time=20.0, dt=0.02, observables=obs)
    >>> batch_sim.save_single("results/r309_i14.h5")
    """

    def __init__(self) -> None:
        """Initialize an empty BatchSimulation object."""
        self.config: Optional[dict] = None

        # Internal storage for single realization
        self._points: Optional[np.ndarray] = None
        self._Jpm: Optional[np.ndarray] = None
        self._Jzz: Optional[np.ndarray] = None
        self._omegas: Optional[np.ndarray] = None  # onsite disorder used to build H
        self._H: Optional[Operator] = None
        self._H_P1: Optional[Operator] = None  # cached P1-only sector (for autocorr evolution)
        self._init_state: Optional[State] = None

        # Seeds for this job
        self._realization_seed: Optional[int] = None
        self._init_state_seed: Optional[int] = None

        # NV-reset seed provenance (written into the result h5 attrs). Set only
        # when a reset actually fires, i.e. on a use_saved_state run.
        self._reset_seed_entropy: Optional[int | list[int]] = None

        # Importance-sampling weight provenance. `_reset_weight is not None`
        # iff this is a chained (use_saved_state) run; the weight-factor
        # fields stay None when NV_state == "same" (no reset fired).
        self._reset_epsilon: Optional[float] = None
        self._reset_outcome: Optional[str] = None
        self._reset_prob_X: Optional[float] = None
        self._reset_weight_factor: Optional[float] = None   # this cycle's p_m/q_m
        self._reset_zero_weight_fallback: bool = False
        self._reset_prior_weight: Optional[float] = None    # from sidecar (1.0 if legal absence)
        self._reset_weight: Optional[float] = None          # cumulative W_n

        # Box size for interaction calculations
        self._box_size: Optional[float] = None

        # Build status
        self._built: bool = False

        # Results storage
        self._results: Optional[dict[str, np.ndarray]] = None

    def load_config(self, yaml_path: str) -> dict:
        """
        Load and parse a YAML configuration file.

        Parameters
        ----------
        yaml_path : str
            Path to the YAML configuration file.

        Returns
        -------
        dict
            Parsed configuration dictionary.
        """
        with open(yaml_path, "r") as f:
            sim_config: dict = yaml.safe_load(f)
        self.config = sim_config
        return sim_config

    def build_single(
        self,
        sim_config: dict,
        realization_seed: int,
        init_state_seed: int,
        use_shell: bool = False,
        NV_state: str = "-X",
        use_saved_state: bool = False,
        state_load_path: Optional[str] = None,
    ) -> None:
        """
        Build simulation for a single (realization_seed, init_state_seed) pair.

        This method performs the following steps:
        1. Generate P1 positions using realization_seed
        2. Compute interaction matrices (Jpm, Jzz)
        3. Build the dynamite Hamiltonian H
        4. Generate a single initial state using init_state_seed

        Parameters
        ----------
        sim_config : dict
            Configuration dictionary with keys:
            - "physical": N_p1, Omega, number_density_ppm, d_min
            - "prunning": dimer_cutoff_ratio, include_single_cutoff, truncate_ensemble
        realization_seed : int
            Random seed for point generation.
        init_state_seed : int
            Random seed for initial state generation.
        use_shell : bool, optional
            If True, use shell (on-the-fly) matrix computation in dynamite.
            Default is False.

        Returns
        -------
        None
        """
        # Fresh timing accumulators: this pair's report must not include the
        # previous pair's (chunk mode runs several pairs per process).
        _timing_reset()

        # Extract config parameters
        physical = sim_config["physical"]

        N_p1 = physical["N_p1"]
        Omega = physical["Omega"]
        number_density_ppm = physical["number_density_ppm"]
        d_min = physical["d_min"]

        # Store config and seeds
        self.config = sim_config
        self._realization_seed = realization_seed
        self._init_state_seed = init_state_seed

        # Compute box size from density
        P1_density = number_density_ppm * density_conversion
        box_size = (N_p1 / P1_density) ** (1 / 3)
        self._box_size = box_size

        # Generate points for this single realization
        _t_setup = _tic()  # timing
        points_lst = place_points_M_samples(
            N_p1, box_size, d_min=d_min, M=1, seed=realization_seed
        )
        self._points = points_lst[0]

        # Compute interaction matrices (SI units -> MHz)
        Jpm_raw, Jzz_raw = MakeInteractionMatrices(self._points, box_size)
        self._Jpm = Jpm_raw * 1e-6
        self._Jzz = Jzz_raw * 1e-6
        self._Jpm, self._Jzz = apply_zero_couplings(self._Jpm, self._Jzz, sim_config)
        _add("setup:points+couplings", _t_setup)  # timing

        # Set system size and build Hamiltonian
        _t_setup = _tic()  # timing
        L = len(self._points)
        set_config_L(L)
        omegas = _resolve_onsite_disorder(sim_config, realization_seed, n_p1=L - 1)
        # Retained so observables can be built from the SAME disorder that went
        # into H (see get_onsite_disorders / build_energy_ops).
        self._omegas = omegas
        ham_type = sim_config.get("hamiltonian", {}).get("type", "full_H")
        self._H, self._H_P1 = build_H(
            self._Jpm, self._Jzz, Omega, omegas=omegas, return_p1=True,
            hamiltonian_type=ham_type,
        )
        _add("setup:build_H", _t_setup)  # timing

        _t_setup = _tic()  # timing
        self._H.shell = use_shell
        if self._H_P1 is not None:
            self._H_P1.shell = use_shell  # cached P1 sector for autocorr evolution

        # Build the matrix
        self._H.build_mat()
        _add("setup:H_build_mat", _t_setup)  # timing

        # Optional (hpc.prune_zeros): drop the ~49% stored-but-exactly-zero
        # entries the Pauli-mask pattern allocates for flip-flop terms.
        # Bit-identical trajectories, ~1.7x faster CPU noshell evolution; no-op
        # in shell mode.  See dynamite_prune.py / PRUNE_ZEROS.md.
        _t_setup = _tic()  # timing
        maybe_prune_hamiltonian(self._H, sim_config, use_shell)
        _add("setup:prune_zeros", _t_setup)  # timing

        # Generate or load the initial state.
        _t_setup = _tic()  # timing
        if use_saved_state:
            if state_load_path is None:
                raise ValueError(
                    "build_single: use_saved_state=True requires state_load_path"
                )
            init_state = _load_state(state_load_path)

            # Prior cumulative importance weight from the previous cycle's
            # sidecar. Missing sidecar means W = 1 ONLY for a chain known to
            # be legacy/non-IS (no reset_sampling_epsilon key anywhere in the
            # config) or one explicitly declared as the start of weighting
            # (reset_sampling_chain_start: true). An IS-aware chain missing
            # its sidecar must fail rather than silently reset W to 1.
            epsilon, eps_key_present = resolve_reset_epsilon(sim_config)
            sidecar = _load_reset_weight_sidecar(state_load_path)
            if sidecar is not None:
                prior_w = float(sidecar["cumulative_weight"])
            else:
                if eps_key_present and not resolve_reset_chain_start(sim_config):
                    raise FileNotFoundError(
                        f"reset importance sampling: no weight sidecar at "
                        f"{state_load_path}.weight.json but the config is "
                        f"IS-aware (simulation.reset_sampling_epsilon is set). "
                        f"If this is genuinely the first weighted reset of the "
                        f"chain, set simulation.reset_sampling_chain_start: true."
                    )
                prior_w = 1.0
            self._reset_prior_weight = prior_w

            if NV_state != "same":
                # The reset draw must be unique per (trajectory, cycle). See
                # resolve_reset_seed: the legacy policy keys on init_state_seed +
                # reset_seed_offset only (shared across realizations), the
                # per_trajectory policy keys on (realization, init state, cycle).
                reset_seed = resolve_reset_seed(
                    sim_config, realization_seed, self._init_state_seed
                )
                self._reset_seed_entropy = reset_seed
                init_state, reset_info = _nv_reset_on_loaded(
                    init_state, NV_state, reset_seed=reset_seed, epsilon=epsilon,
                )
                self._reset_epsilon = epsilon
                self._reset_outcome = reset_info.outcome
                self._reset_prob_X = reset_info.prob_X
                self._reset_weight_factor = reset_info.weight_factor
                self._reset_zero_weight_fallback = reset_info.used_zero_weight_fallback
                self._reset_weight = prior_w * reset_info.weight_factor
            else:
                # No reset fired: carry the prior weight through unchanged.
                self._reset_epsilon = epsilon
                self._reset_weight = prior_w
            self._init_state = init_state
        else:
            use_Haar = sim_config.get("sampling", {}).get("use_Haar", False)
            init_states = build_rand_states(
                M=1, seed=init_state_seed, use_Haar=use_Haar, NV_state=NV_state
            )
            self._init_state = init_states[0]
        _add("setup:init_state", _t_setup)  # timing

        self._built = True

        print(f"BatchSimulation built: realization_seed={realization_seed}, "
              f"init_state_seed={init_state_seed}, L={L}")

    def simulate_single(
        self,
        total_time: float,
        dt: float,
        observables: list[tuple[Operator, str]],
        checkpoint_dir: Optional[str] = None,
        checkpoint_every: int = 0,
        save_final_state: bool = False,
        final_state_path: Optional[str] = None,
        spectral_eigvecs: Optional[np.ndarray] = None,
        spectral_eigvals: Optional[np.ndarray] = None,
        # ==== AUTOCORR: params (START) ====
        autocorr_A: Optional[Operator] = None,
        autocorr_H: Optional[Operator] = None,
        autocorr_tprime: Optional[np.ndarray] = None,
        autocorr_snapshot_steps: Optional[set[int]] = None,
        autocorr_pairwise: Optional[dict] = None,  # {"pairs": [(i,j)], "components": [(a,b)]}
        # ==== AUTOCORR: params (END) ====
        *,
        times: Optional[np.ndarray] = None,
    ) -> dict[str, np.ndarray]:
        """
        Run time evolution for the single realization/init_state.

        Performs Krylov-based time evolution using dynamite's H.evolve() method,
        measuring the provided observables at each time step.

        Parameters
        ----------
        total_time : float
            Total simulation time in microseconds. Ignored when ``times`` is given.
        dt : float
            Time step for evolution in microseconds. Ignored when ``times`` is
            given, apart from log lines and the checkpoint attrs.
        observables : list[tuple[Operator, str]]
            List of (operator, name) tuples specifying observables to measure.
        checkpoint_dir : str, optional
            Directory to write/read mid-evolve checkpoints. If a valid
            checkpoint exists at start, evolution resumes from it. Disabled
            when None.
        checkpoint_every : int, optional
            Write a checkpoint every N steps. ``0`` disables periodic writes
            (resume-from-existing is still honored). Default 0.
        times : np.ndarray, optional
            Explicit measurement grid (from ``time_grid.build_time_grid``). May
            be non-uniform; each step then evolves by ``np.diff(times)[i]``.
            When omitted, the uniform grid from ``total_time``/``dt`` is used.

        Returns
        -------
        dict[str, np.ndarray]
            Dictionary with 'times' array and one array per observable name.

        Raises
        ------
        RuntimeError
            If build_single() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_single() must be called before simulate_single()")

        times, n_steps, dts = _resolve_times(total_time, dt, times)

        # Set system size
        L = len(self._points)
        set_config_L(L)

        # Initialize observable storage
        obs_data: dict[str, list[float]] = {name: [] for _, name in observables}

        # Spectral density (optional): P(E_i, t) = |<E_i|psi(t)>|^2 onto the P1 eigenbasis.
        # Not checkpointed in v1 -> a spectral run always evolves fresh (no resume).
        spectral_on = spectral_eigvecs is not None
        spectral_rows: list[np.ndarray] = []
        if spectral_on:
            from spectral_projection import spectral_density
            if checkpoint_every > 0:
                print(
                    "WARNING: spectral density enabled; disabling checkpointing "
                    "(spectral arrays are not checkpointed in v1)."
                )
                checkpoint_every = 0

        # ==== AUTOCORR: setup (START) ====
        # Autocorrelation (optional): C(t') at each snapshot time via an inner-t' evolution under
        # H_P1. Records the default single-observable autocorrelation and/or the pairwise P1-P1
        # cross-correlators. One-shot post-freeze compute at snapshot steps; not checkpointed in
        # default mode -> an autocorr run always evolves fresh (no resume). FFT left to caller.
        autocorr_pw_on = autocorr_pairwise is not None
        autocorr_on = autocorr_A is not None or autocorr_pw_on
        autocorr_rows: list[tuple[int, np.ndarray]] = []      # (step, C_default)
        autocorr_pw_rows: list[tuple[int, np.ndarray]] = []   # (step, C_pairwise)
        if autocorr_on:
            from auto_corr import compute_autocorr, compute_pairwise_autocorr
            if autocorr_snapshot_steps is None:
                autocorr_snapshot_steps = {n_steps}
            # t' evolve calls per snapshot, for the STEP TIMING s/call column.
            ac_calls_default = _autocorr_n_calls(len(autocorr_tprime), 2)
            ac_calls_pw = (
                _autocorr_n_calls(len(autocorr_tprime), 1 + len(
                    {(j, b) for (_, j) in autocorr_pairwise["pairs"]
                     for (_, b) in autocorr_pairwise["components"]}))
                if autocorr_pw_on else 0
            )
            # Extra-evolution warning: per-snapshot inner-evolution counts for this single task.
            n_snap = len(autocorr_snapshot_steps)
            msg = f"Autocorrelation enabled: {n_snap} snapshot(s)"
            if autocorr_A is not None:
                msg += f"; default ~{n_snap * len(autocorr_tprime)} evolutions"
            if autocorr_pw_on:
                n_v = len({(j, b) for (_, j) in autocorr_pairwise["pairs"]
                           for (_, b) in autocorr_pairwise["components"]})
                msg += (f"; pairwise {len(autocorr_pairwise['components'])} comp x "
                        f"{len(autocorr_pairwise['pairs'])} pairs, ~{n_snap * (1 + n_v) * len(autocorr_tprime)} evolutions")
            print(msg + ".")
            if checkpoint_every > 0:
                print(
                    "WARNING: autocorrelation enabled; disabling checkpointing "
                    "(autocorr arrays are not checkpointed in default mode)."
                )
                checkpoint_every = 0
        # ==== AUTOCORR: setup (END) ====

        # Time evolution buffers
        psi = self._init_state.copy()
        result_state = self._init_state.copy()

        # Try to resume from checkpoint
        start_step = 0
        progress_path = (
            os.path.join(checkpoint_dir, "progress.h5") if checkpoint_dir else None
        )
        psi_path = (
            os.path.join(checkpoint_dir, "psi") if checkpoint_dir else None
        )
        if (
            not spectral_on
            and not autocorr_on  # AUTOCORR: resume guard (autocorr runs evolve fresh)
            and progress_path
            and os.path.exists(progress_path)
            and os.path.exists(psi_path + ".vec")
            and os.path.exists(psi_path + ".metadata")
        ):
            attrs, datasets = _load_progress(progress_path)
            start_step = int(attrs.get("step_done", 0))
            # Resume is by bare step index, so the checkpoint is only usable if
            # it was taken on the *same* grid: psi is at physical time
            # ckpt_times[start_step], and we are about to label it
            # times[start_step]. Compare the two before trusting it.
            grid_ok, grid_why = _checkpoint_grid_matches(
                datasets.get("times"), times, start_step
            )
            if start_step > 0 and start_step <= n_steps and grid_ok:
                # Restore state and observable buffer
                loaded = State.from_file(psi_path)
                psi = loaded
                result_state = loaded.copy()
                for name in obs_data.keys():
                    if name in datasets:
                        obs_data[name] = list(datasets[name])
                print(
                    f"Resumed from checkpoint at step {start_step}/{n_steps} "
                    f"({progress_path})"
                )
            else:
                # Stale, out-of-range, or built on another time grid — discard
                if start_step > 0 and not grid_ok:
                    print(
                        f"WARNING: discarding checkpoint {progress_path} — "
                        f"{grid_why}. Re-evolving from t=0."
                    )
                start_step = 0

        # If starting fresh, measure initial expectation values
        if start_step == 0:
            for op, name in observables:
                obs_data[name].append(op.expectation(self._init_state).real)
            if spectral_on:
                spectral_rows.append(
                    spectral_density(self._init_state.to_numpy(), spectral_eigvecs)
                )
            # ==== AUTOCORR: init snapshot hook (t'=0 on init state) (START) ====
            if autocorr_on and 0 in autocorr_snapshot_steps:
                if autocorr_A is not None:
                    _t_ac = _tic()  # timing
                    autocorr_rows.append((0, compute_autocorr(
                        self._init_state, autocorr_A, autocorr_H, autocorr_tprime)))
                    _add_autocorr("default", _t_ac, ac_calls_default)  # timing
                if autocorr_pw_on:
                    _t_ac = _tic()  # timing
                    autocorr_pw_rows.append((0, compute_pairwise_autocorr(
                        self._init_state, autocorr_H, autocorr_tprime,
                        autocorr_pairwise["pairs"], autocorr_pairwise["components"])))
                    _add_autocorr("pairwise", _t_ac, ac_calls_pw)  # timing
            # ==== AUTOCORR: init snapshot hook (END) ====

        print(
            f"Starting time evolution: {n_steps} steps, "
            f"{_grid_label(times, dt)}, total={times[-1]} μs"
        )

        for step in tqdm(
            range(start_step, n_steps),
            desc="Evolving", unit="step", file=sys.stdout,
            initial=start_step, total=n_steps,
        ):
            _t_step = _tic()  # timing
            self._H.evolve(psi, t=dts[step], result=result_state)
            _add("step:evolve", _t_step, per_step=True)  # timing
            # Measure observables
            _t_step = _tic()  # timing
            for op, name in observables:
                _t_obs = _tic()  # timing
                obs_data[name].append(op.expectation(result_state).real)
                _add(f"obs:{name}", _t_obs)  # timing
            _add("step:measure", _t_step, per_step=True)  # timing
            if spectral_on:
                spectral_rows.append(
                    spectral_density(result_state.to_numpy(), spectral_eigvecs)
                )
            # ==== AUTOCORR: loop snapshot hook (per-step on result_state) (START) ====
            if autocorr_on and (step + 1) in autocorr_snapshot_steps:
                if autocorr_A is not None:
                    _t_ac = _tic()  # timing
                    autocorr_rows.append((step + 1, compute_autocorr(
                        result_state, autocorr_A, autocorr_H, autocorr_tprime)))
                    _add_autocorr("default", _t_ac, ac_calls_default)  # timing
                if autocorr_pw_on:
                    _t_ac = _tic()  # timing
                    autocorr_pw_rows.append((step + 1, compute_pairwise_autocorr(
                        result_state, autocorr_H, autocorr_tprime,
                        autocorr_pairwise["pairs"], autocorr_pairwise["components"])))
                    _add_autocorr("pairwise", _t_ac, ac_calls_pw)  # timing
            # ==== AUTOCORR: loop snapshot hook (END) ====
            # Swap buffers
            psi, result_state = result_state, psi

            # Periodic checkpoint
            if (
                checkpoint_dir
                and checkpoint_every > 0
                and (step + 1) % checkpoint_every == 0
                and (step + 1) < n_steps
            ):
                _t_step = _tic()  # timing
                os.makedirs(checkpoint_dir, exist_ok=True)
                psi.save(psi_path)  # writes psi.vec + psi.metadata
                _atomic_write_progress(
                    progress_path,
                    attrs={
                        "step_done": step + 1,
                        "n_steps": n_steps,
                        "realization_seed": self._realization_seed,
                        "init_state_seed": self._init_state_seed,
                        "L": L,
                        # dt is only meaningful on a uniform grid; the "times"
                        # dataset below is the authoritative record either way
                        # and is what _checkpoint_grid_matches validates.
                        "dt": float(dts[0]) if _is_uniform(dts) else -1.0,
                        "total_time": float(times[-1]),
                    },
                    datasets={
                        "times": times[: step + 2],
                        **{name: np.array(vals) for name, vals in obs_data.items()},
                    },
                )
                _add("step:checkpoint", _t_step, per_step=True)  # timing

        # ==== STEP TIMING (START) ====
        _timing_report(
            f"simulate_single (default mode) — L={L}, {_grid_label(times, dt)}, "
            f"{n_steps - start_step} steps, {len(observables)} observables",
            n_steps=n_steps - start_step,
        )
        # ==== STEP TIMING (END) ====

        # Convert to numpy arrays
        self._results = {"times": times}
        for name, values in obs_data.items():
            self._results[name] = np.array(values)

        # Spectral density: (n_steps+1, dim_P1) matrix + the P1 eigenvalues (reserved keys,
        # written under /spectral_density/ by _save_results_to_hdf5).
        if spectral_on:
            self._results["spectral_density"] = np.array(spectral_rows)
            self._results["spectral_eigvals"] = np.asarray(spectral_eigvals)

        # ==== AUTOCORR: store reserved keys (START) ====
        # Autocorrelation: stack snapshots in ascending time order (reserved keys, written under
        # /autocorr/ by _save_results_to_hdf5). No FFT (S/omega dropped). default C (n_snap, n_t');
        # pairwise C (n_snap, n_comp, n_pairs, n_t').
        if autocorr_on and (autocorr_rows or autocorr_pw_rows):
            self._results["autocorr_tprime"] = np.asarray(autocorr_tprime)
            ref_rows = autocorr_rows if autocorr_rows else autocorr_pw_rows
            snap_steps = sorted(r[0] for r in ref_rows)
            self._results["autocorr_snapshot_times"] = times[np.asarray(snap_steps)]
            if autocorr_rows:
                autocorr_rows.sort(key=lambda r: r[0])
                self._results["autocorr_C"] = np.array([r[1] for r in autocorr_rows])
            if autocorr_pw_rows:
                autocorr_pw_rows.sort(key=lambda r: r[0])
                self._results["autocorr_pw_C"] = np.array([r[1] for r in autocorr_pw_rows])
                self._results["autocorr_pw_components"] = np.array(
                    [a + b for (a, b) in autocorr_pairwise["components"]], dtype="S2"
                )
                self._results["autocorr_pw_pairs"] = np.array(
                    autocorr_pairwise["pairs"], dtype=np.int32
                )
        # ==== AUTOCORR: store reserved keys (END) ====

        # Optional: persist the final state (psi after the last evolve+swap)
        if save_final_state and final_state_path is not None:
            _save_state(psi, final_state_path)
            # Weight sidecar is written unconditionally (W = 1.0 for fresh /
            # legacy runs) so any chain continued from this state is
            # self-describing under the strict missing-sidecar rules.
            cum_w = self._reset_weight if self._reset_weight is not None else 1.0
            _save_reset_weight_sidecar(final_state_path, {
                "format": RESET_WEIGHT_SIDECAR_FORMAT,
                "cumulative_weight": cum_w,
                "log_cumulative_weight": math.log(cum_w) if cum_w > 0.0 else None,
                "epsilon": self._reset_epsilon if self._reset_epsilon is not None else 0.0,
                "outcome": self._reset_outcome,
                "prob_X": self._reset_prob_X,
                "weight_factor_this_cycle": self._reset_weight_factor,
                "used_zero_weight_fallback": self._reset_zero_weight_fallback,
                "prior_weight": self._reset_prior_weight,
                "realization_seed": self._realization_seed,
                "init_state_seed": self._init_state_seed,
            })
            print(f"Final state saved to {final_state_path}.{{vec,metadata}} (+ .weight.json)")

        print(f"Simulation complete: {len(self._results) - 1} observables measured")

        return self._results

    def save_single(
        self,
        output_path: str,
        checkpoint_dir: Optional[str] = None,
    ) -> None:
        """
        Save simulation results to an HDF5 file.

        Creates a flat HDF5 structure with times and observable arrays as
        datasets, and realization_seed/init_state_seed as root attributes.

        If ``checkpoint_dir`` is provided, its checkpoint artifacts are
        deleted after the final HDF5 has been successfully written.

        Parameters
        ----------
        output_path : str
            Path to the output HDF5 file.
        checkpoint_dir : str, optional
            Directory containing mid-evolve checkpoint artifacts to clean up
            on success. Idempotent: missing dir is fine.

        Raises
        ------
        RuntimeError
            If simulate_single() has not been called first.
        """
        if self._results is None:
            raise RuntimeError("simulate_single() must be called before save_single()")

        # Ensure output directory exists
        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        # Atomic write (.tmp + os.replace): requeue/resume skip a pair whose output
        # exists, so a preemption mid-write must never leave a truncated file at
        # output_path. A leftover *.h5.tmp is ignored (not *.h5) and overwritten.
        tmp_path = output_path + ".tmp"
        with h5py.File(tmp_path, "w") as f:
            # Store seeds as attributes
            f.attrs["realization_seed"] = self._realization_seed
            f.attrs["init_state_seed"] = self._init_state_seed
            f.attrs["L"] = len(self._points)
            zc = _resolve_zero_couplings(self.config or {})
            if zc:
                f.attrs["zero_couplings"] = np.array(zc, dtype=np.int32)  # (n_zero, 2)

            # Store simulation parameters
            if self.config is not None:
                sim_config = self.config.get("simulation", {})
                if "dt" in sim_config:
                    f.attrs["dt"] = sim_config["dt"]

            _write_time_grid_attrs(f, self.config, self._results.get("times"))
            _write_reset_seed_attrs(f, self.config, self._reset_seed_entropy)
            _write_reset_weight_attrs(f, self)

            # Save results (collective flat, pairwise grouped)
            _save_results_to_hdf5(f, self._results)
        os.replace(tmp_path, output_path)

        print(f"Results saved to {output_path}")

        if checkpoint_dir:
            _cleanup_default_checkpoint(checkpoint_dir)

    def get_points(self) -> np.ndarray:
        """
        Return the spin position array for this realization.

        Returns
        -------
        np.ndarray
            Array of shape (L, 3) containing spin coordinates in meters.

        Raises
        ------
        RuntimeError
            If build_single() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_single() must be called before get_points()")
        return self._points

    def get_interaction_matrices(self) -> tuple[np.ndarray, np.ndarray]:
        """
        Return (Jpm, Jzz) matrices for this realization.

        Returns
        -------
        Jpm : np.ndarray
            Flip-flop coupling matrix in MHz, shape (L, L).
        Jzz : np.ndarray
            Ising coupling matrix in MHz, shape (L, L).

        Raises
        ------
        RuntimeError
            If build_single() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_single() must be called before get_interaction_matrices()")
        return self._Jpm, self._Jzz

    def get_onsite_disorders(self) -> Optional[np.ndarray]:
        """
        Return the per-P1 onsite-disorder array that was used to build H.

        Pass this straight to :func:`build_energy_ops` so the observables measure
        the same Hamiltonian that is being evolved. Re-deriving it at the call
        site would duplicate the seed logic and could silently drift out of sync.

        Returns
        -------
        np.ndarray or None
            Shape (L-1,) onsite strengths in MHz, or None when onsite disorder
            is disabled for this run.

        Raises
        ------
        RuntimeError
            If build_single() / build_realization() has not been called first.
        """
        if not self._built:
            raise RuntimeError(
                "build_single() must be called before get_onsite_disorders()"
            )
        return self._omegas

    def get_H(self) -> Operator:
        """
        Return the Hamiltonian for this realization.

        Returns
        -------
        Operator
            The dynamite Hamiltonian operator.

        Raises
        ------
        RuntimeError
            If build_single() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_single() must be called before get_H()")
        return self._H

    def get_H_P1(self) -> Optional[Operator]:
        """
        Return the cached P1-only sub-Hamiltonian for this realization.

        This is the P1-P1 interaction + onsite-disorder sector of the full Hamiltonian (no NV
        self-energy, no NV-P1 coupling), built alongside ``get_H`` and reused for the
        autocorrelation evolution (no rebuild). ``None`` if there are no P1-P1 terms (L < 2).

        Raises
        ------
        RuntimeError
            If build_single()/build_realization() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_realization()/build_single() must be called before get_H_P1()")
        return self._H_P1





    def get_init_state(self) -> State:
        """
        Return the single initial state.

        Returns
        -------
        State
            The dynamite State object with NV polarized along -x.

        Raises
        ------
        RuntimeError
            If build_single() has not been called first.
        """
        if not self._built:
            raise RuntimeError("build_single() must be called before get_init_state()")
        return self._init_state

    # -----------------------------------------------------------------
    # Batch-init-states mode: one job per realization, loop init states
    # -----------------------------------------------------------------

    def build_realization(
        self,
        sim_config: dict,
        realization_seed: int,
        use_shell: bool = False,
    ) -> None:
        """
        Build Hamiltonian for a single position realization (no init state).

        Performs steps 1-3 of build_single but skips initial state generation,
        so the Hamiltonian can be reused across multiple init states.

        Parameters
        ----------
        sim_config : dict
            Configuration dictionary with keys:
            - "physical": N_p1, Omega, number_density_ppm, d_min
            - "prunning": dimer_cutoff_ratio, include_single_cutoff, truncate_ensemble
        realization_seed : int
            Random seed for point generation.
        use_shell : bool, optional
            If True, use shell (on-the-fly) matrix computation in dynamite.
            Default is False.
        """
        _timing_reset()  # see build_single

        physical = sim_config["physical"]

        N_p1 = physical["N_p1"]
        Omega = physical["Omega"]
        number_density_ppm = physical["number_density_ppm"]
        d_min = physical["d_min"]

        self.config = sim_config
        self._realization_seed = realization_seed

        # Compute box size from density
        P1_density = number_density_ppm * density_conversion
        box_size = (N_p1 / P1_density) ** (1 / 3)
        self._box_size = box_size

        # Generate points for this single realization
        points_lst = place_points_M_samples(
            N_p1, box_size, d_min=d_min, M=1, seed=realization_seed
        )
        self._points = points_lst[0]

        # Compute interaction matrices (SI units -> MHz)
        Jpm_raw, Jzz_raw = MakeInteractionMatrices(self._points, box_size)
        self._Jpm = Jpm_raw * 1e-6
        self._Jzz = Jzz_raw * 1e-6
        self._Jpm, self._Jzz = apply_zero_couplings(self._Jpm, self._Jzz, sim_config)

        # Set system size and build Hamiltonian
        L = len(self._points)
        set_config_L(L)
        omegas = _resolve_onsite_disorder(sim_config, realization_seed, n_p1=L - 1)
        # Retained so observables can be built from the SAME disorder that went
        # into H (see get_onsite_disorders / build_energy_ops).
        self._omegas = omegas
        ham_type = sim_config.get("hamiltonian", {}).get("type", "full_H")
        self._H, self._H_P1 = build_H(
            self._Jpm, self._Jzz, Omega, omegas=omegas, return_p1=True,
            hamiltonian_type=ham_type,
        )
        self._H.shell = use_shell
        if self._H_P1 is not None:
            self._H_P1.shell = use_shell  # cached P1 sector for autocorr evolution

        # Build the matrix
        self._H.build_mat()

        # Optional (hpc.prune_zeros): see the identical call in build_single.
        maybe_prune_hamiltonian(self._H, sim_config, use_shell)

        self._built = True

        print(f"BatchSimulation built realization: realization_seed={realization_seed}, L={L}")

    def simulate_over_init_states(
        self,
        total_time: float,
        dt: float,
        observables: list[tuple[Operator, str]],
        n_init_states: int,
        init_state_seed_base: int,
        use_Haar: bool = False,
        checkpoint_path: Optional[str] = None,
        checkpoint_every_init_states: int = 0,
        NV_state: str = "-X",
        save_final_state: bool = False,
        final_state_path_template: Optional[str] = None,
        use_saved_state: bool = False,
        state_load_path_template: Optional[str] = None,
        save_convergence: bool = False,
        convergence_path: Optional[str] = None,
        # ==== AUTOCORR: params (START) ====
        autocorr_A: Optional[Operator] = None,
        autocorr_H: Optional[Operator] = None,
        autocorr_tprime: Optional[np.ndarray] = None,
        autocorr_snapshot_steps: Optional[set[int]] = None,
        autocorr_pairwise: Optional[dict] = None,  # {"pairs": [(i,j)], "components": [(a,b)]}
        # ==== AUTOCORR: params (END) ====
        *,
        times: Optional[np.ndarray] = None,
    ) -> dict[str, np.ndarray]:
        """
        Loop over init states, evolve each, and return averaged results.

        For each init state seed, generates a random initial state, runs
        time evolution, and accumulates observable measurements. Returns
        the average over all init states.

        Parameters
        ----------
        total_time : float
            Total simulation time in microseconds. Ignored when ``times`` is given.
        dt : float
            Time step for evolution in microseconds. Ignored when ``times`` is
            given, apart from log lines and the checkpoint attrs.
        times : np.ndarray, optional
            Explicit measurement grid (from ``time_grid.build_time_grid``). May
            be non-uniform; each step then evolves by ``np.diff(times)[i]``.
            When omitted, the uniform grid from ``total_time``/``dt`` is used.
        observables : list[tuple[Operator, str]]
            List of (operator, name) tuples specifying observables to measure.
        n_init_states : int
            Number of initial states to average over.
        init_state_seed_base : int
            Base seed for initial state generation. States use seeds
            init_state_seed_base, init_state_seed_base+1, ..., init_state_seed_base+n_init_states-1.

        Returns
        -------
        dict[str, np.ndarray]
            Dictionary with 'times' array and one array per observable name,
            averaged over all init states.

        Raises
        ------
        RuntimeError
            If build_realization() has not been called first.
        """
        if not self._built:
            raise RuntimeError(
                "build_realization() must be called before simulate_over_init_states()"
            )

        times, n_steps, dts = _resolve_times(total_time, dt, times)

        L = len(self._points)
        set_config_L(L)

        # Accumulator for averaging (un-normalized running sum)
        obs_accum: dict[str, np.ndarray] = {
            name: np.zeros(n_steps + 1) for _, name in observables
        }

        # ==== AUTOCORR: setup (accumulate C over init states = Haar average) (START) ====
        autocorr_pw_on = autocorr_pairwise is not None
        autocorr_on = autocorr_A is not None or autocorr_pw_on
        autocorr_accum: Optional[np.ndarray] = None      # default (n_snap, n_t')
        autocorr_pw_accum: Optional[np.ndarray] = None   # pairwise (n_snap, n_comp, n_pairs, n_t')
        snap_steps_sorted: list[int] = []
        snap_row: dict[int, int] = {}
        if autocorr_on:
            from auto_corr import compute_autocorr, compute_pairwise_autocorr
            if autocorr_snapshot_steps is None:
                autocorr_snapshot_steps = {n_steps}
            snap_steps_sorted = sorted(
                s for s in autocorr_snapshot_steps if 0 <= s <= n_steps
            )
            snap_row = {s: r for r, s in enumerate(snap_steps_sorted)}
            n_snap = len(snap_steps_sorted)
            n_tp = len(autocorr_tprime)
            # t' evolve calls per snapshot, for the STEP TIMING s/call column.
            ac_calls_default = _autocorr_n_calls(n_tp, 2)
            ac_calls_pw = (
                _autocorr_n_calls(n_tp, 1 + len(
                    {(j, b) for (_, j) in autocorr_pairwise["pairs"]
                     for (_, b) in autocorr_pairwise["components"]}))
                if autocorr_pw_on else 0
            )
            msg = f"Autocorrelation enabled: {n_snap} snapshot(s) x {n_init_states} init states"
            if autocorr_A is not None:
                autocorr_accum = np.zeros((n_snap, n_tp), dtype=np.complex128)
                msg += f"; default ~{n_snap * n_tp * n_init_states} evolutions"
            if autocorr_pw_on:
                n_comp = len(autocorr_pairwise["components"])
                n_pair = len(autocorr_pairwise["pairs"])
                autocorr_pw_accum = np.zeros((n_snap, n_comp, n_pair, n_tp), dtype=np.complex128)
                n_v = len({(j, b) for (_, j) in autocorr_pairwise["pairs"]
                           for (_, b) in autocorr_pairwise["components"]})
                mb = autocorr_pw_accum.nbytes / 1e6
                msg += (f"; pairwise {n_comp} comp x {n_pair} pairs "
                        f"(~{n_snap * (1 + n_v) * n_tp * n_init_states} evolutions, accum {mb:.0f} MB, checkpointed)")
            print(msg + ".")
        # ==== AUTOCORR: setup (END) ====

        # Per-iter running mean snapshots: (n_init_states, n_steps + 1) per
        # observable. Populated only when save_convergence is True. Resumed
        # iterations cannot reconstruct pre-resume snapshots (cumulative sum
        # is preserved but per-iter history is gone) — we leave those rows as
        # zeros and warn so the consumer knows.
        obs_running_means: Optional[dict[str, np.ndarray]] = None
        if save_convergence:
            obs_running_means = {
                name: np.zeros((n_init_states, n_steps + 1))
                for _, name in observables
            }

        # Try to resume from checkpoint
        s_idx_start = 0
        if checkpoint_path and os.path.exists(checkpoint_path):
            attrs, datasets = _load_progress(checkpoint_path)
            n_done = int(attrs.get("n_init_states_done", 0))
            # The accumulators are indexed positionally by step, so a
            # checkpoint from another time grid must be rejected — rebinding a
            # mis-sized array here used to defer the failure to an IndexError
            # (or worse, silently mis-sized arithmetic) deep in the evolve loop.
            grid_ok, grid_why = _checkpoint_grid_matches(
                datasets.get("times"), times, n_steps
            )
            if not grid_ok:
                print(
                    f"WARNING: discarding checkpoint {checkpoint_path} — "
                    f"{grid_why}. Restarting from init-state 0."
                )
                n_done = 0
            if 0 < n_done < n_init_states:
                for name in obs_accum.keys():
                    if name in datasets:
                        loaded_accum = np.asarray(datasets[name], dtype=float)
                        if loaded_accum.shape != obs_accum[name].shape:
                            raise ValueError(
                                f"checkpoint {checkpoint_path}: observable "
                                f"{name!r} has {loaded_accum.shape} samples but "
                                f"the configured grid needs "
                                f"{obs_accum[name].shape}. Delete the checkpoint "
                                "or restore the original time grid."
                            )
                        obs_accum[name] = loaded_accum
                # AUTOCORR: restore the complex accumulators (summed over first n_done init states)
                if autocorr_accum is not None and "autocorr_accum" in datasets:
                    autocorr_accum = np.asarray(
                        datasets["autocorr_accum"], dtype=np.complex128
                    )
                if autocorr_pw_accum is not None and "autocorr_pw_accum" in datasets:
                    autocorr_pw_accum = np.asarray(
                        datasets["autocorr_pw_accum"], dtype=np.complex128
                    )
                s_idx_start = n_done
                print(
                    f"Resumed from checkpoint at init-state {n_done}/{n_init_states} "
                    f"({checkpoint_path})"
                )

        print(
            f"Batch init-states mode: {n_init_states} init states, "
            f"{n_steps} steps, {_grid_label(times, dt)}, total={times[-1]} μs"
        )

        # Importance sampling is per-trajectory; batch mode averages over
        # init states in-simulation, so weights cannot be applied here.
        if resolve_reset_epsilon(self.config or {})[0] > 0.0:
            raise NotImplementedError(
                "simulation.reset_sampling_epsilon > 0 is not supported in "
                "batch-init-states mode: per-trajectory importance weights "
                "cannot be applied to init-state-summed accumulators. Use "
                "default or chunk mode."
            )

        for s_idx in range(s_idx_start, n_init_states):
            init_state_seed = init_state_seed_base + s_idx
            print(f"\n  Init state {s_idx + 1}/{n_init_states} (seed={init_state_seed})")

            # (a) Haar / random init-state generation, or load from disk.
            _t0 = time.perf_counter()
            if use_saved_state:
                if state_load_path_template is None:
                    raise ValueError(
                        "simulate_over_init_states: use_saved_state=True "
                        "requires state_load_path_template"
                    )
                load_path = state_load_path_template.format(is_seed=init_state_seed)
                init_state = _load_state(load_path)
                if NV_state != "same":
                    # See resolve_reset_seed: legacy keys on the init-state axis
                    # + per-cycle salt, per_trajectory on (realization, init
                    # state, cycle). Same policy as build_single, so default and
                    # batch mode stay in parity.
                    reset_seed = resolve_reset_seed(
                        self.config, self._realization_seed, init_state_seed
                    )
                    self._reset_seed_entropy = reset_seed
                    init_state, _ = _nv_reset_on_loaded(
                        init_state, NV_state, reset_seed=reset_seed, epsilon=0.0,
                    )
            else:
                init_state = build_rand_states(
                    M=1, seed=init_state_seed, use_Haar=use_Haar, NV_state=NV_state
                )[0]
            _t_haar = time.perf_counter() - _t0

            # (b) t=0 observable measurement
            _t0 = time.perf_counter()
            for op, name in observables:
                obs_accum[name][0] += op.expectation(init_state).real
            # AUTOCORR: t'=0 snapshot on the init state (accumulate C over init states)
            if autocorr_on and 0 in snap_row:
                if autocorr_accum is not None:
                    _t_ac = _tic()  # timing
                    autocorr_accum[snap_row[0]] += compute_autocorr(
                        init_state, autocorr_A, autocorr_H, autocorr_tprime)
                    _add_autocorr("default", _t_ac, ac_calls_default)  # timing
                if autocorr_pw_accum is not None:
                    _t_ac = _tic()  # timing
                    autocorr_pw_accum[snap_row[0]] += compute_pairwise_autocorr(
                        init_state, autocorr_H, autocorr_tprime,
                        autocorr_pairwise["pairs"], autocorr_pairwise["components"])
                    _add_autocorr("pairwise", _t_ac, ac_calls_pw)  # timing
            _t_obs0 = time.perf_counter() - _t0

            # (c) state copies
            _t0 = time.perf_counter()
            psi = init_state.copy()
            result_state = init_state.copy()
            _t_copy = time.perf_counter() - _t0

            # (d) evolve loop
            _t0 = time.perf_counter()
            for step in tqdm(
                range(n_steps), desc=f"  Evolving (seed={init_state_seed})",
                unit="step", file=sys.stdout
            ):
                _t_step = _tic()  # timing
                self._H.evolve(psi, t=dts[step], result=result_state)
                _add("step:evolve", _t_step, per_step=True)  # timing
                _t_step = _tic()  # timing
                for op, name in observables:
                    _t_obs = _tic()  # timing
                    obs_accum[name][step + 1] += op.expectation(result_state).real
                    _add(f"obs:{name}", _t_obs)  # timing
                _add("step:measure", _t_step, per_step=True)  # timing
                # AUTOCORR: snapshot on result_state (ψ at step+1) before the buffer swap
                if autocorr_on and (step + 1) in snap_row:
                    if autocorr_accum is not None:
                        _t_ac = _tic()  # timing
                        autocorr_accum[snap_row[step + 1]] += compute_autocorr(
                            result_state, autocorr_A, autocorr_H, autocorr_tprime)
                        _add_autocorr("default", _t_ac, ac_calls_default)  # timing
                    if autocorr_pw_accum is not None:
                        _t_ac = _tic()  # timing
                        autocorr_pw_accum[snap_row[step + 1]] += compute_pairwise_autocorr(
                            result_state, autocorr_H, autocorr_tprime,
                            autocorr_pairwise["pairs"], autocorr_pairwise["components"])
                        _add_autocorr("pairwise", _t_ac, ac_calls_pw)  # timing
                psi, result_state = result_state, psi
            _t_evolve = time.perf_counter() - _t0

            # Snapshot running mean for convergence study (after this init's
            # contribution has been added to obs_accum).
            if obs_running_means is not None:
                divisor = float(s_idx + 1)
                for name in obs_accum:
                    obs_running_means[name][s_idx] = obs_accum[name] / divisor

            # Optional: persist this init state's final psi.
            _t_save = 0.0
            if save_final_state and final_state_path_template is not None:
                _t0 = time.perf_counter()
                _save_state(
                    psi,
                    final_state_path_template.format(is_seed=init_state_seed),
                )
                _t_save = time.perf_counter() - _t0

            # (e) periodic outer-loop checkpoint
            _t_ckpt = 0.0
            if (
                checkpoint_path
                and checkpoint_every_init_states > 0
                and ((s_idx + 1) % checkpoint_every_init_states == 0)
                and ((s_idx + 1) < n_init_states)
            ):
                _t0 = time.perf_counter()
                os.makedirs(os.path.dirname(checkpoint_path) or ".", exist_ok=True)
                _atomic_write_progress(
                    checkpoint_path,
                    attrs={
                        "n_init_states_done": s_idx + 1,
                        "n_init_states": n_init_states,
                        "realization_seed": self._realization_seed,
                        "init_state_seed_base": init_state_seed_base,
                        "L": L,
                        # See the default-mode checkpoint: dt is only meaningful
                        # on a uniform grid, "times" is authoritative.
                        "dt": float(dts[0]) if _is_uniform(dts) else -1.0,
                        "total_time": float(times[-1]),
                    },
                    datasets={
                        "times": times,
                        **obs_accum,
                        # AUTOCORR: checkpoint the complex accumulators so autocorr batch jobs resume.
                        **({"autocorr_accum": autocorr_accum} if autocorr_accum is not None else {}),
                        **({"autocorr_pw_accum": autocorr_pw_accum} if autocorr_pw_accum is not None else {}),
                    },
                )
                _t_ckpt = time.perf_counter() - _t0

            print(
                f"[time] iter {s_idx + 1}/{n_init_states} "
                f"haar={_t_haar:.2f}s obs0={_t_obs0:.2f}s copy={_t_copy:.2f}s "
                f"evolve={_t_evolve:.2f}s save={_t_save:.2f}s ckpt={_t_ckpt:.2f}s "
                f"total={_t_haar + _t_obs0 + _t_copy + _t_evolve + _t_save + _t_ckpt:.2f}s",
                flush=True,
            )

        # Average over init states
        for name in obs_accum:
            obs_accum[name] /= n_init_states

        self._results = {"times": times}
        self._results.update(obs_accum)

        # ==== AUTOCORR: average C over init states (Haar average) + store (START) ====
        if autocorr_on:
            self._results["autocorr_tprime"] = np.asarray(autocorr_tprime)     # (n_t',)
            self._results["autocorr_snapshot_times"] = times[np.asarray(snap_steps_sorted)]  # (n_snap,)
            if autocorr_accum is not None:
                self._results["autocorr_C"] = autocorr_accum / n_init_states   # (n_snap, n_t') complex
            if autocorr_pw_accum is not None:
                self._results["autocorr_pw_C"] = autocorr_pw_accum / n_init_states  # (n_snap,n_comp,n_pair,n_t')
                self._results["autocorr_pw_components"] = np.array(
                    [a + b for (a, b) in autocorr_pairwise["components"]], dtype="S2"
                )
                self._results["autocorr_pw_pairs"] = np.array(
                    autocorr_pairwise["pairs"], dtype=np.int32
                )
        # ==== AUTOCORR: average C over init states (Haar average) + store (END) ====

        # Optional: persist per-init-state running-mean snapshots for a
        # convergence-vs-n_init study. Each dataset has shape
        # (n_init_states, n_steps + 1). Pre-resume rows are zeros (we only
        # have the cumulative sum at resume entry, not the per-iter history)
        # — skip writing if any rows would be zeros AND we want clean data;
        # for now write whatever we have and warn.
        if save_convergence and obs_running_means is not None:
            if convergence_path is None:
                raise ValueError(
                    "simulate_over_init_states: save_convergence=True "
                    "requires convergence_path"
                )
            if s_idx_start > 0:
                print(
                    f"WARNING: convergence record incomplete — resumed at "
                    f"init-state {s_idx_start}, so rows [0:{s_idx_start}] "
                    f"are zeros (pre-resume per-iter snapshots are lost)."
                )
            os.makedirs(os.path.dirname(convergence_path) or ".", exist_ok=True)
            with h5py.File(convergence_path, "w") as f:
                f.attrs["realization_seed"] = self._realization_seed
                f.attrs["n_init_states"] = n_init_states
                f.attrs["init_state_seed_base"] = init_state_seed_base
                f.attrs["L"] = L
                f.attrs["dt"] = float(dts[0]) if _is_uniform(dts) else -1.0
                f.attrs["total_time"] = float(times[-1])
                f.attrs["s_idx_start"] = s_idx_start
                f.create_dataset("times", data=times)
                f.create_dataset(
                    "n_init_done", data=np.arange(1, n_init_states + 1, dtype=np.int32)
                )
                for name, arr_2d in obs_running_means.items():
                    f.create_dataset(name, data=arr_2d)
            print(f"Convergence record saved to {convergence_path}")

        print(f"\nSimulation complete: averaged over {n_init_states} init states")

        # ==== STEP TIMING (START) ====
        _timing_report(
            f"simulate_over_init_states (batch mode) — L={L}, {_grid_label(times, dt)}, "
            f"{n_steps} steps x {n_init_states} init states, {len(observables)} observables",
            n_steps=n_steps * n_init_states,
        )
        # ==== STEP TIMING (END) ====

        return self._results

    def save_realization(
        self,
        output_path: str,
        checkpoint_path: Optional[str] = None,
    ) -> None:
        """
        Save init-state-averaged results to an HDF5 file.

        If ``checkpoint_path`` is provided, the checkpoint file is deleted
        after the final HDF5 has been successfully written.

        Parameters
        ----------
        output_path : str
            Path to the output HDF5 file (e.g., results/job/r309.h5).
        checkpoint_path : str, optional
            Outer-loop checkpoint file to clean up on success. Idempotent.

        Raises
        ------
        RuntimeError
            If simulate_over_init_states() has not been called first.
        """
        if self._results is None:
            raise RuntimeError(
                "simulate_over_init_states() must be called before save_realization()"
            )

        output_dir = os.path.dirname(output_path)
        if output_dir:
            os.makedirs(output_dir, exist_ok=True)

        # Atomic write (.tmp + os.replace): see save_single.
        tmp_path = output_path + ".tmp"
        with h5py.File(tmp_path, "w") as f:
            f.attrs["realization_seed"] = self._realization_seed
            f.attrs["L"] = len(self._points)
            zc = _resolve_zero_couplings(self.config or {})
            if zc:
                f.attrs["zero_couplings"] = np.array(zc, dtype=np.int32)  # (n_zero, 2)
            f.attrs["batched_init_states"] = True

            if self.config is not None:
                sampling = self.config.get("sampling", {})
                f.attrs["n_init_states"] = sampling.get("n_init_states", 0)
                f.attrs["init_state_seed_base"] = sampling.get("init_state_seed", 0)
                sim_config = self.config.get("simulation", {})
                if "dt" in sim_config:
                    f.attrs["dt"] = sim_config["dt"]

            _write_time_grid_attrs(f, self.config, self._results.get("times"))
            _write_reset_seed_attrs(f, self.config, self._reset_seed_entropy)

            # Save results (collective flat, pairwise grouped)
            _save_results_to_hdf5(f, self._results)
        os.replace(tmp_path, output_path)

        print(f"Results saved to {output_path}")

        if checkpoint_path:
            _cleanup_batch_checkpoint(checkpoint_path)
