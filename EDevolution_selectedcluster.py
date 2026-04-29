import numpy as np
import numpy.linalg as npl
import scipy.sparse as sps
import scipy.sparse.linalg as spla
import numpy.random as npr
from functools import reduce
from scipy.sparse.csgraph import connected_components

hbar = 1.055e-34
density_conversion =  1.76 * 1e29 * 1e-6 # Number density of carbon atoms (per m^3) times 1e-6 to make it [P1] in ppm.
J_eff = 52e6 * 1e-27

def target_to_index_spin(target):
    """
    Function which takes a list of 0 and 1 of length N and maps it onto an index in the state vector.
    """
    N = len(target)
    ind = sum(2**i for i in range(N) if target[N-i-1] == 0)
    return ind

def index_to_target_spin(ind, N=3):
    """
    Function which takes an index in the state vector and returns the state it corresponds to in the Z-basis.
    """
    target = []
    for i in range(N):
        bit_pos = N - 1 - i
        if ind >= 2**bit_pos:
            target.append(0)
            ind -= 2**bit_pos
        else:
            target.append(1)
    return target


def place_points(N, box_size, d_min=0, seed=None):
    """
    Place N points in a 3D box with side box_size. Ensure that the point-point distance is always >d_min.
    """
    if seed is not None:
        np.random.seed(seed)
    else:
        np.random.seed()
        
    Points = np.array([[0.5, 0.5, 0.5]]) #*box_size
    
    d_min /= box_size
    
    while Points.shape[0] < N:
        point = np.random.rand(3)
        
        if np.min(np.sum((Points - point)**2, axis=1)) > d_min**2:
            Points = np.vstack([Points, point])
            
    return Points * box_size


def place_points_M_samples(N, box_size, d_min=0., M=1, seed=None):
    """
    Place N points in a 3D box with side box_size. Ensure that the point-point distance is always >d_min.
    Generate M independent random samples.
    
    Parameters
    ----------
    N : int
        Number of P1 centers per sample (total points = N+1 including NV at center)
    box_size : float
        Size of the box
    d_min : float
        Minimum distance between points
    M : int
        Number of random samples to generate
    seed : int, optional
        Random seed for reproducibility

    Returns
    -------
    list of arrays
        List of M point arrays, each of shape (N+1, 3)
    """
    if seed is not None:
        np.random.seed(seed)
    else:
        np.random.seed()
        
    points_list = []
    d_min_normalized = d_min / box_size
    
    for _ in range(M):
        Points = np.array([[0.5, 0.5, 0.5]])
        
        while Points.shape[0] <= N:
            point = np.random.rand(3)
            
            if np.min(np.sum((Points - point)**2, axis=1)) > d_min_normalized**2:
                Points = np.vstack([Points, point])
        
        points_list.append(Points * box_size)
    
    return points_list
    


def min_image_displacements(coords, L):
    """
    Minimum-image displacement vectors between all pairs.
    
    Parameters
    ----------
    coords : (N, 3) array_like
        Particle coordinates (x,y,z) in a periodic box.
    L : float or array_like
        Box length. If scalar -> cubic box of size L.
        If array_like of shape (3,) -> rectangular box [Lx, Ly, Lz].
    
    Returns
    -------
    dR : (N, N, 3) ndarray
        Minimum-image displacement vectors r_i - r_j (wrapped to [-L/2, L/2)).
    """
    R = np.asarray(coords, dtype=float)
    if R.ndim != 2 or R.shape[1] != 3:
        raise ValueError("coords must have shape (N, 3)")
        
    L_arr = np.asarray(L, dtype=float)
    if L_arr.ndim == 0:
        L_arr = np.array([L_arr, L_arr, L_arr], dtype=float)
    if L_arr.shape != (3,):
        raise ValueError("L must be a scalar or a length-3 array [Lx, Ly, Lz].")

    # pairwise displacements
    dR = R[:, None, :] - R[None, :, :]
    # minimum-image wrap to [-L/2, L/2)
    dR -= L_arr * np.round(dR / L_arr)
    return dR


def find_pairs_in_int_range(J_mat, a, b, include_equal=False):
    """
    Find all pairs of points whose periodic distance lies in (a, b).

    Parameters
    ----------
    coords : (N, 3) array_like
        Particle coordinates.
    L : float or array_like
        Box length (scalar for cubic, or [Lx, Ly, Lz]).
    a, b : float
        Lower and upper distance bounds.
    include_equal : bool, default False
        If True, uses inclusive bounds a <= d <= b. Otherwise strict.

    Returns
    -------
    pairs : (M, 2) ndarray of int
        Array of (i,j) indices with i<j satisfying the distance criterion.
    distances : (M,) ndarray of float
        Corresponding distances for each pair.
    """
    a = np.abs(a)
    b = np.abs(b)
    
     # mask out self-distances
    mask = np.triu(np.ones_like(J_mat, dtype=bool), k=1)

    if include_equal:
        condition = (np.abs(J_mat) >= a) & (np.abs(J_mat) <= b)
    else:
        condition = (np.abs(J_mat) > a) & (np.abs(J_mat) < b)

    # only look at upper triangle to avoid double counting
    valid = mask & condition

    i_idx, j_idx = np.where(valid)
    interactions = J_mat[i_idx, j_idx]

    pairs = np.vstack((i_idx, j_idx)).T
    return pairs, interactions


# TODO: comment this
def MakeInteractionMatrices(Points, Lbox):
    """
    Generate two matrices with all the interactions between the exactly treated spins.
    """
    N = Points.shape[0]
    Jpm = np.zeros((N, N), dtype=float)
    Jzz = np.zeros((N, N), dtype=float)
    
    
    dR = min_image_displacements(Points, Lbox)
    
    # Deal with the NV first
    for jj in range(1, N):
        r = npl.norm(dR[0, jj])
        nz = dR[0, jj, 2] / r
        # TODO: check if there is a factor of 2 in J_eff
        Jzz[0, jj] = -J_eff * (3*nz**2 - 1) / r**3
        
    
    for ii in range(1, N):
        for jj in range(ii+1, N):
            r = npl.norm(dR[ii, jj])
            nz = dR[ii, jj, 2] / r
            Jzz[ii, jj] = -J_eff * (3*nz**2 - 1) / r**3
            Jpm[ii, jj] = -J_eff * (1 - 3*nz**2) / r**3 / 4

    Jpm = Jpm + Jpm.T
    Jzz = Jzz + Jzz.T
    
    return Jpm, Jzz


def _single2x2(hx, hy, hz, use_S=False, NV=False):
    """Return 2x2 for hx*σx + hy*σy + hz*σz."""
    # σx=[[0,1],[1,0]], σy=[[0,-i],[i,0]], σz=[[1,0],[0,-1]]
    if NV:
        return np.array([[ hz / 2,      (hx - 1j*hy) / np.sqrt(2)],
                     [ (hx + 1j*hy) / np.sqrt(2),   -hz / 2   ]], dtype=np.complex128)
    if use_S:
        return np.array([[ hz,      hx - 1j*hy],
                     [ hx + 1j*hy,   -hz   ]], dtype=np.complex128) / 2
    
    return np.array([[ hz,      hx - 1j*hy],
                     [ hx + 1j*hy,   -hz   ]], dtype=np.complex128)

def _apply_one_site(i, M2, psi, out_accum=None):
    """
    Apply a 2x2 one-site operator M2 to site i (0-based) of psi (len 2^N),
    accumulating into out_accum (same shape) if provided.
    """
    N = int(round(np.log2(psi.size)))
    assert psi.size == (1 << N)
    tens = psi.reshape((2,) * N)
    tens_i = np.moveaxis(tens, i, 0)           # (2, 2,2,...)
    cols = tens_i.reshape(2, -1)               # (2, 2^(N-1))
    updated = M2 @ cols                        # (2, 2^(N-1))

    if out_accum is None:
        out_accum = np.zeros_like(psi)
    out_tens = out_accum.reshape((2,) * N)
    out_i = np.moveaxis(out_tens, i, 0)        # (2, …)
    out_i[...] += updated.reshape((2,) + (2,)*(N-1))
    return out_accum


def _pair4x4(Jpm, Jzz, use_S=False, NV=False):
    """
    Build the 4x4 for a single pair (i,j) in {|00>,|01>,|10>,|11>} with your sign convention:
      H_ij = Jpm*(σ+σ- + σ-σ+) + Jzz*(σz⊗σz)
    Matrix (row,col = basis order):
        σ+σ- + σ-σ+   ->  [[0,0,0,0],[0,0,1,0],[0,1,0,0],[0,0,0,0]]
        σz⊗σz         ->  diag([+1,-1,-1,+1])

    This whole code does not consider NV resonant with P1, where there will be a S+P+ terms
    """
    M = np.zeros((4, 4), dtype=np.complex128)
    if Jpm != 0.0:
        if use_S:    
            M[1, 2] = M[2, 1] = Jpm
        else:
            M[1, 2] = M[2, 1] = Jpm * 4
    if Jzz != 0.0:
        if NV:
            diag = np.array([+1.0, -1.0, -1.0, +1.0], dtype=np.complex128) / 4    # divided by 4 for spin 1/2
        elif use_S:
            diag = np.array([+1.0, -1.0, -1.0, +1.0], dtype=np.complex128) / 4    # divided by 4 for spin 1/2
        else:
            diag = np.array([+1.0, -1.0, -1.0, +1.0], dtype=np.complex128)
        M += np.diag(Jzz * diag)
    return M


def _apply_two_site(i, j, M4, psi, out_accum=None):
    """
    Apply a single two-site 4x4 operator 'M4' to sites (i,j) of the N-spin statevector 'psi' (shape 2^N),
    accumulating into 'out_accum' (same shape). If out_accum is None, returns a fresh vector.

    Implementation: reshape psi to tensor (2,)*N, move axes (i,j) to front -> shape (2,2, 2^(N-2)),
    flatten the first two axes -> shape (4, 2^(N-2)), do batched matmul: M4 @ blocks, then undo reshape.
    """
    N = int(round(np.log2(psi.size)))
    assert psi.size == (1 << N)
    if i == j:
        return out_accum if out_accum is not None else np.zeros_like(psi)

    tens = psi.reshape((2,) * N)
    tens_ij = np.moveaxis(tens, (i, j), (0, 1))     # (2,2, 2,2,...,2)

    rest = tens_ij.reshape(4, -1)                   # (4, 2^(N-2))
    updated = M4 @ rest                              # (4, 2^(N-2))

    if out_accum is None:
        out_accum = np.zeros_like(psi)

    out_tens = out_accum.reshape((2,) * N)
    out_ij = np.moveaxis(out_tens, (i, j), (0, 1))  # (2,2, 2,2,...,2)

    # *** key fix: reshape updated back to rank-N (2,2,2,...,2) ***
    out_ij[...] += updated.reshape((2, 2) + (2,) * (N - 2))
    return out_accum


# TODO: read this
# ------------------------------------------------------------
# Hamiltonian apply: H @ psi using coupling matrices
# ------------------------------------------------------------
def make_H_apply(Jpm, Jzz, tol=0.0, Omega=None, hz=None, use_S=False):
    """
    Matrix-free H @ psi with:
      pairs:  sxy*Jpm*(σ+σ-+σ-σ+) + sz*Jzz*(σzσz)
      one-site: hx*σx + hy*σy + hz*σz
    hx,hy,hz: arrays of length N (Pauli units). Use None or 0 for absent terms.
    """
    Jpm = np.asarray(Jpm); Jzz = np.asarray(Jzz)
    assert Jpm.shape == Jzz.shape and Jpm.ndim == 2 and Jpm.shape[0] == Jpm.shape[1]
    N = Jpm.shape[0]

    # ----- precompute active pairs -----
    pairs = []
    for i in range(N):
        for j in range(i+1, N):
            Jxy = Jpm[i, j]; Jz = Jzz[i, j]
            if (abs(Jxy) > tol) or (abs(Jz) > tol):
                if i == 0 or j == 0:
                    M4 = _pair4x4(Jxy, Jz, NV=use_S)    # if NV participates in two body interaction
                else:
                    M4 = _pair4x4(Jxy, Jz, use_S=use_S)   # if only P1 participates

                if np.any(M4):
                    pairs.append((i, j, M4))

    # ----- precompute one-site terms (if any) -----
    one_site = []
    # longitudinal fields from other spins
    if hz is not None:
        hz = np.asarray(hz, dtype=float)
        assert len(hx) == len(hy) == len(hz) == N
        for i in range(N):
            if hz[i]:
                if i == 0:    # if NV
                    M2 = _single2x2(0, 0, hz[i], NV=use_S)
                else:
                    M2 = _single2x2(0, 0, hz[i], use_S=use_S)
                one_site.append((i, M2))
                
    if Omega is not None:  # Apply x-field only to NV
        M2 = _single2x2(Omega, 0, 0, NV=use_S)
        one_site.append((0, M2))


    def H_apply(psi):
        out = np.zeros_like(psi)
        # one-site
        for i, M2 in one_site:
            _apply_one_site(i, M2, psi, out_accum=out)
        # two-site
        for i, j, M4 in pairs:
            _apply_two_site(i, j, M4, psi, out_accum=out)
        return out

    H_apply.N = N
    H_apply.num_pairs = len(pairs)
    H_apply.num_onesite = len(one_site)
    return H_apply

# ------------------------------------------------------------
# Time evolution: exp(-i H dt) @ psi via expm_multiply and LinearOperator
# ------------------------------------------------------------

# TODO: read this
def make_linop_from_Happly(H_apply, dtype=np.complex128):
    """
    Wrap matrix-free H_apply into a LinearOperator with matvec, rmatvec,
    and matmat/rmatmat so SciPy's expm_multiply/onenormest are happy.
    """
    N = H_apply.N
    dim = 1 << N
    dtp = np.dtype(dtype)

    def mv(x):
        # mat-vec: x shape (dim,) or (dim,1) -> returns (dim,)
        x = np.asarray(x, dtype=dtp).reshape(-1)
        return H_apply(x)

    def rmv(x):
        # adjoint mat-vec: (H† @ x) = conj( H @ conj(x) )
        x = np.asarray(x, dtype=dtp).reshape(-1)
        y = H_apply(x.conj())
        return y.conj()

    def mm(X):
        # mat-mat: apply column-wise
        X = np.asarray(X, dtype=dtp)
        return np.column_stack([mv(col) for col in X.T])

    def rmm(X):
        # adjoint mat-mat
        X = np.asarray(X, dtype=dtp)
        return np.column_stack([rmv(col) for col in X.T])

    return spla.LinearOperator(
        shape=(dim, dim),
        matvec=mv,
        rmatvec=rmv,
        matmat=mm,
        rmatmat=rmm,
        dtype=dtp,
    )

# TODO: read this
def evolve_expm_krylov(psi0, H_apply, dt, krylov_tol=1e-10):
    """
    Evolve statevector 'psi0' forward by 'num_steps' of size 'dt' using SciPy's expm_multiply
    with a LinearOperator (Krylov). Returns psi_T.

    Notes:
      * Uses expm_multiply(A, v) with A = (-1j)*H.
      * expm_multiply reuses workspaces internally; calling it in a loop is typically fine.
      * For a time series, you can also request intermediate outputs; see SciPy docs.
    """
    A = make_linop_from_Happly(H_apply, dtype=psi0.dtype)
    psi = psi0.copy()

    psi = spla.expm_multiply(A * (-1j * dt), psi, traceA=0.0)  # <- add traceA=0.0
    return psi


def _pauli4(comp):
    """
    Return the 4x4 matrix for σ^α ⊗ σ^α in the {|00>,|01>,|10>,|11>} basis.
    """
    comp = comp.lower()
    if comp == 'xx':
        # σx ⊗ σx swaps 00<->11 and 01<->10
        M = np.array([[0,0,0,1],
                      [0,0,1,0],
                      [0,1,0,0],
                      [1,0,0,0]], dtype=np.complex128)
    elif comp == 'yy':
        # σy = [[0,-i],[i,0]] -> σy⊗σy yields - on 00/11 and + on 01/10 swaps
        M = np.array([[0, 0, 0, -1],
                      [0, 0, 1,  0],
                      [0, 1, 0,  0],
                      [-1,0, 0,  0]], dtype=np.complex128)
    elif comp == 'zz':
        # diag(+1,-1,-1,+1)
        M = np.diag([1, -1, -1, 1]).astype(np.complex128)
    else:
        raise ValueError("comp must be one of {'xx','yy','zz'}")
    return M

# ---------- fast two-site apply using reshape/moveaxis ----------
def _apply_two_site_general(i, j, M4, psi, out=None):
    """
    Apply a 4x4 two-site operator M4 to sites (i,j) (0-based) of statevector psi (len 2^N).
    Accumulate into 'out' if provided, otherwise return a fresh vector.
    """
    N = int(round(np.log2(psi.size)))
    assert psi.size == (1 << N), "psi length must be 2^N"
    if i == j:
        return out if out is not None else np.zeros_like(psi)

    tens = psi.reshape((2,) * N)
    tens_ij = np.moveaxis(tens, (i, j), (0, 1))     # shape: (2,2, 2,2,...)
    rest2d = tens_ij.reshape(4, -1)                 # (4, 2^(N-2))
    updated = M4 @ rest2d                            # (4, 2^(N-2))

    if out is None:
        out = np.zeros_like(psi)
    out_tens = out.reshape((2,) * N)
    out_ij = np.moveaxis(out_tens, (i, j), (0, 1))  # (2,2, …)
    out_ij[...] += updated.reshape((2, 2) + (2,) * (N - 2))
    return out

# ---------- LinearOperator builder for S^α_i S^α_j (or σ^α_i σ^α_j) ----------
# def make_corr_operator(i, j, comp, N, use_S=False, dtype=np.complex128):
#     """
#     Build a LinearOperator for O = S_i^α S_j^α  (if use_S=True) or O = σ_i^α σ_j^α (if False),
#     with α in {'x','y','z'} (pass 'xx','yy','zz' as comp).
#     """
#     comp = comp.lower()
#     if comp not in ('xx', 'yy', 'zz'):
#         raise ValueError("comp must be 'xx', 'yy', or 'zz'")
#     scale = 0.25 if use_S else 1.0  # since S = (1/2) σ
#     M4 = scale * _pauli4(comp)
#     dim = 1 << N
#     dtp = np.dtype(dtype)

#     def mv(x):
#         x = np.asarray(x, dtype=dtp).reshape(-1)
#         return _apply_two_site_general(i, j, M4, x, out=None)

#     def rmv(x):
#         # Hermitian, so ⟨x|O = (O|x⟩)†
#         x = np.asarray(x, dtype=dtp).reshape(-1)
#         y = _apply_two_site_general(i, j, M4, x.conj(), out=None)
#         return y.conj()

#     def mm(X):
#         X = np.asarray(X, dtype=dtp)
#         return np.column_stack([mv(c) for c in X.T])

#     def rmm(X):
#         X = np.asarray(X, dtype=dtp)
#         return np.column_stack([rmv(c) for c in X.T])

#     return LinearOperator(shape=(dim, dim),
#                           matvec=mv, rmatvec=rmv,
#                           matmat=mm, rmatmat=rmm,
#                           dtype=dtp)

# ---------- convenience: direct expectation evaluators ----------
def measure_corr(psi, i, j, comp, use_S=False):
    """
    Return ⟨psi| S_i^α S_j^α |psi⟩ (or σ_i^α σ_j^α if use_S=False).
    """
    if comp == 'xx' or comp == 'yy':
        M4 = (1.0 if use_S else 4.0) * _pauli4(comp)
    if comp == 'zz':
        M4 = (0.25 if use_S else 1.0) * _pauli4(comp)
    out = _apply_two_site_general(i, j, M4, psi, out=None)
    return np.vdot(psi, out).real  # complex in general; typically real here

def measure_corr_xyz(psi, i, j, use_S=False):
    """
    Compute all three correlators xx, yy, and zz for a specific spin pair i,j in one pass each and return a dict.
    """
    vals = {}
    for comp in ('xx', 'yy', 'zz'):
        vals[comp] = measure_corr(psi, i, j, comp, use_S=use_S)
    return vals


def measure_all_corrs(psi, use_S=False):
    N = int(round(np.log2(psi.size)))
    
    vals = {'xx':np.zeros((N, N)), 'yy':np.zeros((N, N)), 'zz':np.zeros((N, N))}
    
    for ii in range(N):
        for jj in range(ii+1, N):
            cc = measure_corr_xyz(psi, ii, jj, use_S)
            vals['xx'][ii, jj] = cc['xx']
            vals['yy'][ii, jj] = cc['yy']
            vals['zz'][ii, jj] = cc['zz']
            
            
    vals['xx'] = vals['xx'] + vals['xx'].T
    vals['yy'] = vals['yy'] + vals['yy'].T
    vals['zz'] = vals['zz'] + vals['zz'].T
    
    return vals


def _pauli2(comp):
    """Return 2x2 for Pauli operator."""
    comp = comp.lower()
    if comp == 'x':
        # σx
        M = np.array([[0,1],
                      [1,0]], dtype=np.complex128)
    elif comp == 'y':
        # σy 
        M = np.array([[0, -1j],
                      [1j, 0]], dtype=np.complex128)
    elif comp == 'z':
        M = np.diag([1, -1]).astype(np.complex128)
    else:
        raise ValueError("comp must be one of {'x','y','z'}")
    return M
    
def _apply_one_site_general(i, M2, psi, out=None):
    """
    Apply a 2x2 one-site operator M2 to site i (0-based) of psi (len 2^N),
    accumulating into out_accum (same shape) if provided.
    """
    N = int(round(np.log2(psi.size)))
    assert psi.size == (1 << N)
    tens = psi.reshape((2,) * N)
    tens_i = np.moveaxis(tens, i, 0)           # (2, 2,2,...)
    cols = tens_i.reshape(2, -1)               # (2, 2^(N-1))
    updated = M2 @ cols                        # (2, 2^(N-1))

    if out is None:
        out = np.zeros_like(psi)
    out_tens = out.reshape((2,) * N)
    out_i = np.moveaxis(out_tens, i, 0)        # (2, …)
    out_i[...] += updated.reshape((2,) + (2,)*(N-1))
    return out


# ---------- LinearOperator builder for S^α_i S^α_j (or σ^α_i σ^α_j) ----------
def make_expval_operator(i, comp, N, use_S=False, dtype=np.complex128):
    """
    Build a LinearOperator for O = S_i^α  (if use_S=True) or O = σ_i^α (if False),
    with α in {'x','y','z'} (pass 'x','y','z' as comp).
    """
    scale = 0.5 if use_S else 1.0  # since S = (1/2) σ
    
    comp = comp.lower()
    if comp not in ('x', 'y', 'z'):
        raise ValueError("comp must be 'x', 'y', or 'z'")
    
    M2 = scale * _pauli2(comp)
    
    dim = 1 << N
    dtp = np.dtype(dtype)

    def mv(x):
        x = np.asarray(x, dtype=dtp).reshape(-1)
        return _apply_one_site_general(i, M2, x, out=None)

    def rmv(x):
        # Hermitian, so ⟨x|O = (O|x⟩)†
        x = np.asarray(x, dtype=dtp).reshape(-1)
        y = _apply_one_site_general(i, M2, x.conj(), out=None)
        return y.conj()

    def mm(X):
        X = np.asarray(X, dtype=dtp)
        return np.column_stack([mv(c) for c in X.T])

    def rmm(X):
        X = np.asarray(X, dtype=dtp)
        return np.column_stack([rmv(c) for c in X.T])

    return LinearOperator(shape=(dim, dim),
                          matvec=mv, rmatvec=rmv,
                          matmat=mm, rmatmat=rmm,
                          dtype=dtp)


# ---------- convenience: direct expectation evaluators ----------
def measure_spin(psi, i, comp, use_S=False):
    """
    Return ⟨psi| S_i^α |psi⟩ (or σ_i^α if use_S=False).
    """
    if i == 0 and comp != "z":
        spin_number = 1 / np.sqrt(2)
    else:
        spin_number = 0.5
    M2 = (spin_number if use_S else 1.0) * _pauli2(comp)
    
    out = _apply_one_site_general(i, M2, psi, out=None)
    return np.vdot(psi, out).real  # complex in general; typically real here


def TotalEnergy(corrs, Jpm, Jzz, Omega=0, NVx=None):
    """
    Compute the total energy of the state, split into interactions within the P1 system, 
    interactions between P1s and NV, and the field on the NV. 
    """
    
    N = Jpm.shape[0]
    
    IntEnergy = (Jpm/2) * (corrs['xx'] + corrs['yy']) + Jzz * corrs['zz']
    
    E_P1P1 = np.sum(IntEnergy[1:,1:]) / 2.
    E_NVP1 = np.sum(IntEnergy[0])
    
    # a random field on the single NV
    if Omega != 0:
        # if NVx evolves in time, because the Hamiltonian is Omega * Sx, the energy will evolve in time
        E_NV = Omega*NVx
    else:
        E_NV = 0.
        
    return E_NV, E_NVP1, E_P1P1


def fracture_from_zeroed(J, keep_index=0, atol=0.0, output_details=False):
    """
    Find the connected component containing `keep_index` in an interaction matrix
    where sub-threshold entries have already been set to zero.

    Parameters
    ----------
    J : (N, N) ndarray or sparse matrix
        Interaction matrix after thresholding (small |J| already set to 0).
    keep_index : int, default 0
        Index whose connected component to keep. i.e. keep all components connected to NV
    atol : float, default 0.0
        Tolerance for treating very small entries as zero (useful for roundoff).
        If 0, strictly uses non-zero vs zero.
    symmetrize : bool, default True
        Make adjacency undirected via A <- A | A.T (or A.maximum(A.T) for sparse).

    Returns
    -------
    J_pruned : (M, M) ndarray or sparse matrix
        Submatrix containing only spins connected to `keep_index`.
    keep_indices : (M,) ndarray of int
        Original indices of the kept spins.
    fractured : bool
        True if the graph split into more than one component.
    component_sizes : dict
        Map {component_label: size}.
    """

    N = J.shape[0]
    if not (0 <= keep_index < N):
        raise ValueError("keep_index out of bounds.")


    J = np.asarray(J)
    if J.ndim != 2 or J.shape[0] != J.shape[1]:
        raise ValueError("J must be square.")
    # Nonzero adjacency (optionally with tolerance)
    if atol > 0.0:
        # a boolean array, if element is within tolerance of 0, then that element is False
        A = ~np.isclose(J, 0.0, atol=atol)
    else:
        A = (J != 0)

    # A is a graph representation. If conencted between two nodes, the value is true
    # the diagonal is by default set to false, i.e. no self loop
    np.fill_diagonal(A, False)

    # convert to a compact form of sparce graph representation
    G = sps.csr_matrix(A)

    # get all connected components of the graph
    # n_comp: how many connected components
    # labels: 1D array, index i stores the index of the component it is in
    n_comp, labels = connected_components(G, directed=False, return_labels=True)
    lab0 = labels[keep_index]   # get the index of the component that NV is in (if keep_index is 0)
    keep_mask = (labels == lab0)    # boolean array, if node in same component as keep_index, it's true
    keep_indices = np.where(keep_mask)[0]  # why [0]? because np.where returns (np.array([0, 1, 2]), )
    # keep_indices is 1D array that stores all indices that should be in the component with NV index
    
    if output_details:
        # Summarize component sizes
        unique, counts = np.unique(labels, return_counts=True)
        component_sizes = {int(u): int(c) for u, c in zip(unique, counts)}
        fractured = (n_comp > 1)

        return keep_indices, fractured, component_sizes
    
    else:
        return keep_indices


# TODO: read this
def PickOutEnsemble(Jpm, Jzz, Omega, dimer_cutoff_ratio=1.33, include_single_cutoff=None, truncate_ensemble=None):
    """
    Pick out the ensemble of P1s that will be included in the simulation. 
    Parameters
    ----------
    Jpm : (N, N) array_like
        Interaction matrix for the s^+s^- interactions. NV is at index zero and the first row and 
        column should thus be zero.
    Jzz : (N, N) array_like
        Interaction matrix for the s^zs^z interactions. NV is at index zero.
    Omega : float
        The x-field applied to the NV. Used to determine which dimers to keep. 
    dimer_cutoff_ratio : float 
            The dimers are defined as any pair of P1s that have +- interaction 
            abs(Omega / dimer_cutoff_ratio) < abs(Jpm) < abs(Omega*dimer_cutoff_ratio)
    include_single_cutoff : None or float
        If float, include P1s which are not part of a dimer pair if their interaction with the NV
        is larger than this cutoff. 
    truncate_ensemble : None or float
        If float, do consider interactions within the ensemble that are smaller than this value. 
        Checks if this disconnects any of the spins, and in that case the ensemble is shrunk.
        
    Returns
    ----------
    ensemble : array_like 
        The list of indices which represents that interacting ensemble of length M <= N. 
    Jpm_out : (M, M) array_like
        The Jpm interaction matrix of the reduced interacting ensemble.
    Jzz_out : (M, M) array_like
        The Jzz interaction matrix of the reduced interacting ensemble.
    """
    
    Omega = abs(Omega) # Ensure it is positive.
    
    if include_single_cutoff:
        # close is a 1D list of indices. When spin at that index has a coupling stronger than cutoff, it 
        # is included in the list
        close = np.where(np.abs(Jzz[0]) > abs(include_single_cutoff))[0]
    else:
        close = np.array([])
    
    # Find all the "dimer" pairs. 
    # pairs is a M by 2 matrix, each row stores the index of two spins that forms a dimer. 
    # a dimer is two spins where interaction strength is within certain range around Omega, the splitting of NV
    # inter is the distance between each pair
    pairs, inter = find_pairs_in_int_range(Jpm[1:, 1:], Omega/dimer_cutoff_ratio, Omega*dimer_cutoff_ratio)
    pairs += 1 # Because NV is not included in the pairing, but we want index 0 to be NV index. 
    # add one to all indices because 0 index is NV
    
    # pair is the dimer list, it looks like
    # [[1,2], [3, 4], [4, 6]]
    # np.append makes it [0, 1,2,3,4, 4, 6]
    # the next np.append makes it [0, 1,2,3,4, 4, 6, all indices that has strong coupling to NV]
    # np.unique removes duplicates
    # so ensemble is a 1D list of spin indices. It takes all strongly coupled dimers and all single spins that couple strongly
    # to NV. 
    # equivalently, one can just take the entire Jpm matrix and just look at the upper triangle exclude
    # diagonal. in the 0th row, take out any index that has too small of a value less than single cutoff
    # for the rest, take out any indices that is out of the range around Omega
    ensemble = np.unique(np.append(np.append(np.array([0]), pairs), close)).astype(int)
    # ensemble = np.unique(np.append(np.append(np.array([]), pairs), close)).astype(int)

    # now Jpm and Jzz takes out spins that are not in dimer and not interacting strongly with NV
    # caveate: there can be two dimers (two pairs of spins) and they don't interact with each other very strongly
    # these dimers can be disconnected from all other dimers because the flip flop term is suppressed. However, the zz 
    # term can still matter
    Jpm = Jpm[ensemble][:,ensemble]
    Jzz = Jzz[ensemble][:,ensemble]
    

    ###### Truncation #######
    if truncate_ensemble:
        # if coupling strength is less than hyperparam truncate_ensemble, set it to 0
        # if can set dimer coupling to 0, and can set single spin to NV coupling to 0
        # should Jzz be set on a different truncate_ensemble value since it's -4 times Jpm?
        Jpm[np.abs(Jpm) < truncate_ensemble] = 0
        Jzz[np.abs(Jzz) < truncate_ensemble] = 0
        
        # get subgraph where all spins are connected with each other and disconnected from other parts of the graph
        # subgraph must include spin 0, i.e. the NV
        # frac_ensemble is a list of indices that should be kept

        # TODO: check if the indices of the interactions between 
        frac_ensemble = fracture_from_zeroed(np.abs(Jpm) + np.abs(Jzz), keep_index=0, atol=0.0, output_details=False)
        # print(frac_ensemble)
        # let interaction matrices pass through the mask
        Jpm = Jpm[frac_ensemble][:,frac_ensemble]
        Jzz = Jzz[frac_ensemble][:,frac_ensemble]
        # let 1D array that stores all dimers plus single spins pass through the mask
        ensemble = ensemble[frac_ensemble]
        
    return ensemble, Jpm, Jzz


def GenerateXState(N):
    """
    Return a state with NV aligned in -x direction and all other spins aligned along x.
    """
    psi0 = np.array([1.0, 1.0], dtype=np.complex128) / np.sqrt(2)
    psi0 = reduce(np.kron, [psi0] * (N-1))  # length 2^(N-1)
    psi0 = np.kron(np.array([1.0, -1.0], dtype=np.complex128) / np.sqrt(2), psi0)
    
    return psi0


def GenerateProductState(phi, theta):
    """
    Build the N-spin product state from arrays of angles in the z-basis.

    Each spin n is in the state:
        |psi_n> = cos(theta[n]/2)|↑> + exp(i phi[n]) sin(theta[n]/2)|↓>

    Parameters
    ----------
    phi : (N,) array_like
        Azimuthal angles (radians).
    theta : (N,) array_like
        Polar angles (radians).

    Returns
    -------
    psi : (2**N,) complex128
        Flattened state vector in the z-basis, normalized.

    Notes
    -----
    - The output is normalized provided each local spinor is normalized (it is).
    """
    phi = np.asarray(phi, dtype=float)
    theta = np.asarray(theta, dtype=float)
    if phi.shape != theta.shape or phi.ndim != 1:
        raise ValueError("phi and theta must be 1D arrays of the same length")
    N = phi.size

    # Local spinors [|↑>, |↓>] for each site
    up_amp = np.cos(theta / 2.0)
    dn_amp = np.exp(1j * phi) * np.sin(theta / 2.0)
    spinors = np.stack([up_amp, dn_amp], axis=1).astype(np.complex128)  # shape (N, 2)

    # Tensor product via iterative Kronecker products
    psi = reduce(np.kron, spinors)  # shape (2**N,)
    # Numerically normalize (should already be ~1)
    norm = np.sqrt(np.vdot(psi, psi))
    if not np.allclose(norm, 1.0):
        psi /= norm
    return psi


def GenerateRandomState(N):
    """
    Return a state with NV aligned in -x direction and all other spins in random state.
    """
    state0 = np.zeros(2**N)
    state0[:2**(N-1)] = npr.uniform(-1, 1, 2**(N-1))
    state0[2**(N-1):] = -state0[:2**(N-1)]

    state0 = (state0 / np.sqrt(np.vdot(state0, state0))).astype(np.complex128)
    return state0