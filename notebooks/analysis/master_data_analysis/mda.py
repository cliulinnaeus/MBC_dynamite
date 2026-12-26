"""Helpers for the master data analysis notebooks (01 cooling ratio and spectral hole, 02 bonds, 03 fit quality,
04 hole relaxation).

One place for: where the data lives, the W colours, the loaders (with an on-disk cache of the numbers), and the
fit that turns a +-X probe curve into a time T, so notebooks 01 and 03 use exactly the same fit.

Frequencies are omega = sqrt(2) * Omega in MHz (repo convention, no 2 pi). Directory names carry Omega rounded to
3 decimals; `snap` puts omega back on the 1/80 MHz grid the runs were designed on.
"""

from __future__ import annotations

import glob
import os
import re
import warnings

import h5py
import numpy as np
from scipy.optimize import curve_fit

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
RES = os.path.join(REPO, "results")
GPU = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
CACHE = os.path.join(HERE, "cache")

WS = [0, 5, 10]
SWEEP_SEEDS = list(range(309, 319))          # realizations of the December / sweep runs
SWEEP_INITS = list(range(14, 64))            # 50 Haar initial states


def w_colors() -> dict[int, str]:
    """Fixed W colours shared by all three notebooks."""
    from plot_style import CRIMSON, GREEN, NAVY
    return {0: NAVY, 5: GREEN, 10: CRIMSON}


def snap(omega: float) -> float:
    """Put sqrt2 * Omega (rounded in the dir name) back on the 1/80 MHz design grid."""
    return round(round(omega * 80) / 80, 4)


def om_of(label: str) -> float:
    return snap(np.sqrt(2) * float(label))


# --------------------------------------------------------------------------------------------------------------
# The fit (used by notebook 01 for the ratio and by notebook 03 to show it)
# --------------------------------------------------------------------------------------------------------------

def stretched(t: np.ndarray, T: float, n: float) -> np.ndarray:
    """Model x(t) = exp(-(t/T)^n), t measured from the reset."""
    return np.exp(-(np.clip(t, 0, None) / T) ** n)


def fit_T(t: np.ndarray, e: np.ndarray, rel_err_max: float = 0.5) -> dict:
    """Fit E_NV(t)/E_NV(0) = exp(-(t/T)^n), as in E002 / the autocorr notebook (p0 T = 50, n = 0.5).

    Parameters
    ----------
    t : (n_t,) times (us), e : (n_t,) NV energy (any normalisation; divided by e[0] here).
    rel_err_max : a fit with sigma_T > rel_err_max * T is marked not usable (E002 rule: 0.5).

    Returns
    -------
    dict with T, sT, n, sn, rms (RMS residual of x), r2, ok (converged), usable (ok and sigma_T rule), why.
    """
    x = e / e[0]
    tt = t - t[0]
    out = {"T": np.nan, "sT": np.nan, "n": np.nan, "sn": np.nan, "rms": np.nan, "r2": np.nan,
           "ok": False, "usable": False, "why": ""}
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            p, c = curve_fit(stretched, tt, x, p0=[50.0, 0.5], bounds=([1e-3, 0.05], [1e6, 10.0]), maxfev=20000)
    except Exception as exc:  # noqa: BLE001
        out["why"] = f"fit failed: {type(exc).__name__}"
        return out
    res = x - stretched(tt, *p)
    sT, sn = (float(np.sqrt(c[k, k])) if np.isfinite(c[k, k]) else np.inf for k in (0, 1))
    out.update(T=float(p[0]), sT=sT, n=float(p[1]), sn=sn, rms=float(np.sqrt(np.mean(res ** 2))),
               r2=float(1 - np.sum(res ** 2) / np.sum((x - x.mean()) ** 2)), ok=True)
    out["usable"] = bool(sT < rel_err_max * p[0])
    if not out["usable"]:
        out["why"] = f"sigma_T/T = {sT / p[0]:.2f} > {rel_err_max}"
    return out


T_LOWER_BOUND = 1e-3      # lower bound of T in fit_T (us)

FIT_RULES = """Three marks on a fit (the same rules in notebooks 01 and 03):
  not usable (red):  sigma_T > 0.5 T (E002 rule); the ratio is left out.
  fast (orange):     usable, but T is shorter than the sampling step (2 us) or at the lower bound T = 0.001 us:
                     T is then fixed by x(0) = 1 and the first sample alone (the fast drop), not by the tail.
  beyond (purple):   usable, but T is longer than the fitted window (200 us): the ratio is an extrapolation.
A ratio is "suspect" if either of its two fits is fast or beyond."""


def fit_flag(f: dict, t: np.ndarray) -> str:
    """'failed', 'not usable', 'fast', 'beyond' or 'ok' for one fit_T result on the time grid t."""
    if not f["ok"]:
        return "failed"
    if not f["usable"]:
        return "not usable"
    if f["T"] < (t[1] - t[0]) or f["T"] <= 1.001 * T_LOWER_BOUND:
        return "fast"
    if f["T"] > t[-1] - t[0]:
        return "beyond"
    return "ok"


def ratio_suspect(fp: dict, fm: dict, t: np.ndarray) -> bool:
    """True if the ratio of these two (usable) fits rests on a fast or beyond fit."""
    return any(fit_flag(f, t) in ("fast", "beyond") for f in (fp, fm))


def fit_ratio(t: np.ndarray, e_p: np.ndarray, e_m: np.ndarray, rel_err_max: float = 0.5) -> tuple[float, dict, dict]:
    """Fitted cooling ratio T-/T+ of one pair of probe curves; NaN if either fit is not usable."""
    fp, fm = fit_T(t, e_p, rel_err_max), fit_T(t, e_m, rel_err_max)
    r = fm["T"] / fp["T"] if (fp["usable"] and fm["usable"]) else np.nan
    return r, fp, fm


def tail_ratio(t: np.ndarray, e_p: np.ndarray, e_m: np.ndarray, t1: float = 4.0, t2: float = 200.0) -> float:
    """Fit-free tail ratio kappa+/kappa- (E041): kappa = -ln[x(t2)/x(t1)]/(t2 - t1). NaN if undefined."""
    i1, i2 = int(np.argmin(abs(t - t1))), int(np.argmin(abs(t - t2)))
    with np.errstate(invalid="ignore", divide="ignore"):
        kp = -np.log((e_p[i2] / e_p[0]) / (e_p[i1] / e_p[0])) / (t[i2] - t[i1])
        km = -np.log((e_m[i2] / e_m[0]) / (e_m[i1] / e_m[0])) / (t[i2] - t[i1])
    return float(kp / km) if (kp > 0 and km > 0) else np.nan


# --------------------------------------------------------------------------------------------------------------
# Catalogue of +-X probe runs on disk
# --------------------------------------------------------------------------------------------------------------

def probe_catalogue() -> list[dict]:
    """Every +-X probe pair on disk after one cooling cycle from |-X> (x) Haar, L = 17.

    Each entry: W, wc (cooling omega, MHz), wd (probe omega, MHz), source, dir_p, dir_m, per_init (bool).
    Sources:
      sweep    results/detect_W{W}_Oc{c}_Od{d}_reset{p,m}X        (blocks B and C; r309-318 x i14-63, per init)
      dec_fine results/detect_cycle1_W{W}_Omega{d}_reset{p,m}X     (W = 0, 5; cooled at 4.0; r309-318 x i14-63)
      jul_fine GPU detect_cycle1_W10_Omega{d}_reset{p,m}X          (W = 10; cooled at 4.0; 150 real., init-avg;
                                                                    -X at 4.0 from prod_reset ..._W10_resetmX)
      jul_coarse GPU prod_reset_L17_Omega{d}[_W5|_W10]_reset{p,m}X (cooled at 4.0; 150 real., init-avg; W = 0 has
                                                                    150 inits, W = 0 at 4.0 from prod_cooling)
    """
    cat = []
    for dp in sorted(glob.glob(os.path.join(RES, "detect_W*_Oc*_Od*_resetpX"))):
        m = re.match(r"detect_W(\d+)_Oc([\d.]+)_Od([\d.]+)_resetpX$", os.path.basename(dp))
        dm = dp[:-2] + "mX"
        if m and os.path.isdir(dm):
            cat.append(dict(W=int(m[1]), wc=om_of(m[2]), wd=om_of(m[3]), source="sweep", dir_p=dp, dir_m=dm,
                            per_init=True))
    for dp in sorted(glob.glob(os.path.join(RES, "detect_cycle1_W*_Omega*_resetpX"))):
        m = re.match(r"detect_cycle1_W(\d+)_Omega([\d.]+)_resetpX$", os.path.basename(dp))
        dm = dp[:-2] + "mX"
        if m and os.path.isdir(dm):
            cat.append(dict(W=int(m[1]), wc=4.0, wd=om_of(m[2]), source="dec_fine", dir_p=dp, dir_m=dm,
                            per_init=True))
    for dp in sorted(glob.glob(os.path.join(GPU, "detect_cycle1_W10_Omega*_resetpX"))):
        m = re.match(r"detect_cycle1_W10_Omega([\d.]+)_resetpX$", os.path.basename(dp))
        dm = dp[:-2] + "mX"
        if m and not os.path.isdir(dm) and m[1] == "2.828":
            dm = os.path.join(GPU, "prod_reset_L17_Omega2.828_W10_resetmX")
        if m and os.path.isdir(dm):
            cat.append(dict(W=10, wc=4.0, wd=om_of(m[1]), source="jul_fine", dir_p=dp, dir_m=dm, per_init=False))
    for dp in sorted(glob.glob(os.path.join(GPU, "prod_reset_L17_Omega*_resetpX"))):
        m = re.match(r"prod_reset_L17_Omega([\d.]+)(?:_W(\d+))?_resetpX$", os.path.basename(dp))
        dm = dp[:-2] + "mX"
        if m and os.path.isdir(dm):
            cat.append(dict(W=int(m[2] or 0), wc=4.0, wd=om_of(m[1]), source="jul_coarse", dir_p=dp, dir_m=dm,
                            per_init=False))
    p0 = os.path.join(GPU, "prod_cooling_L17_Omega2.828_resetpX")
    if os.path.isdir(p0) and os.path.isdir(p0[:-2] + "mX"):
        cat.append(dict(W=0, wc=4.0, wd=4.0, source="jul_coarse", dir_p=p0, dir_m=p0[:-2] + "mX", per_init=False))
    return cat


def _read_nv(d: str, per_init: bool) -> tuple[np.ndarray, dict[int, np.ndarray], dict[int, int]]:
    """Init-mean NV energy per realization: t (n_t,), {seed: (n_t,)}, {seed: n_init}."""
    acc, cnt, t = {}, {}, None
    pat = "r*_i*.h5" if per_init else "r*.h5"
    for f in glob.glob(os.path.join(d, pat)):
        b = os.path.basename(f)
        m = re.match(r"r(\d+)_i(\d+)\.h5$", b) if per_init else re.match(r"r(\d+)\.h5$", b)
        if not m:
            continue
        r = int(m[1])
        with h5py.File(f, "r") as h:
            e = h["NV energy"][()]
            tt = h["times"][()]
        assert t is None or np.array_equal(tt, t), f
        t = tt
        acc[r] = acc.get(r, 0) + e
        cnt[r] = cnt.get(r, 0) + 1
    return t, {r: acc[r] / cnt[r] for r in acc}, cnt


def load_probes(recompute: bool = False) -> dict:
    """NV energy of every catalogue entry, init-averaged per realization, cached in cache/probes.npz.

    Returns {"t": (n_t,), "entries": list of catalogue dicts each with seeds (n_s,), Ep (n_s, n_t), Em (n_s, n_t),
    n_init (n_s,)}. Only realizations present in both probe signs are kept.
    """
    path = os.path.join(CACHE, "probes.npz")
    if os.path.exists(path) and not recompute:
        z = np.load(path, allow_pickle=True)
        return {"t": z["t"], "entries": list(z["entries"])}
    os.makedirs(CACHE, exist_ok=True)
    entries, t0 = [], None
    for e in probe_catalogue():
        tp, P, nP = _read_nv(e["dir_p"], e["per_init"])
        tm, M, nM = _read_nv(e["dir_m"], e["per_init"])
        assert np.array_equal(tp, tm)
        t0 = tp if t0 is None else t0
        assert np.array_equal(tp, t0), e["dir_p"]
        seeds = np.array(sorted(set(P) & set(M)))
        e = dict(e, seeds=seeds, Ep=np.array([P[r] for r in seeds]), Em=np.array([M[r] for r in seeds]),
                 n_init=np.array([min(nP[r], nM[r]) for r in seeds]))
        entries.append(e)
    np.savez(path, t=t0, entries=np.array(entries, dtype=object))
    return {"t": t0, "entries": entries}


def select_probes(entries: list[dict], prefer: tuple[str, ...] = ("sweep", "dec_fine", "jul_fine", "jul_coarse"),
                  sources: tuple[str, ...] | None = None) -> dict[tuple[int, float, float], dict]:
    """One entry per (W, wc, wd): the first source in `prefer` that has it; `sources` restricts the set."""
    out = {}
    for src in prefer:
        if sources is not None and src not in sources:
            continue
        for e in entries:
            if e["source"] == src:
                out.setdefault((e["W"], e["wc"], e["wd"]), e)
    return out


def restrict(e: dict, seeds: list[int] | None) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(seeds, Ep, Em) of an entry restricted to `seeds` (None: all)."""
    k = np.ones(len(e["seeds"]), bool) if seeds is None else np.isin(e["seeds"], seeds)
    return e["seeds"][k], e["Ep"][k], e["Em"][k]


def disorder_ratio(t: np.ndarray, Ep: np.ndarray, Em: np.ndarray, mode: str = "ratio_of_means",
                   rel_err_max: float = 0.5, drop_suspect: bool = False) -> dict:
    """Disorder-averaged fitted ratio T-/T+ over the realizations in Ep, Em (n_s, n_t).

    mode "ratio_of_means": fit the realization-averaged curves, error by jackknife over realizations.
    mode "mean_of_ratios": mean of the per-realization ratios (usable fits only), error std/sqrt(n);
        drop_suspect=True also leaves out ratios resting on a fast or beyond fit (see FIT_RULES).
    Returns dict(r, err, n_used, n, suspect, n_suspect): suspect = the averaged-curve ratio is suspect
    (ratio_of_means) or n_suspect > 0 of the realization ratios are (mean_of_ratios).
    """
    n = len(Ep)
    if n == 0:
        return dict(r=np.nan, err=np.nan, n_used=0, n=0, suspect=False, n_suspect=0)
    if mode == "ratio_of_means":
        r, fp, fm = fit_ratio(t, Ep.mean(0), Em.mean(0), rel_err_max)
        sus = bool(np.isfinite(r) and ratio_suspect(fp, fm, t))
        if n < 3:
            return dict(r=r, err=np.nan, n_used=n, n=n, suspect=sus, n_suspect=int(sus))
        jk = np.array([fit_ratio(t, np.delete(Ep, k, 0).mean(0), np.delete(Em, k, 0).mean(0), rel_err_max)[0]
                       for k in range(n)])
        jk = jk[np.isfinite(jk)]
        err = np.sqrt((len(jk) - 1) / len(jk) * np.sum((jk - jk.mean()) ** 2)) if len(jk) > 2 else np.nan
        return dict(r=r, err=err, n_used=n, n=n, suspect=sus, n_suspect=int(sus))
    if mode == "mean_of_ratios":
        res = [fit_ratio(t, Ep[k], Em[k], rel_err_max) for k in range(n)]
        rs = np.array([q[0] for q in res])
        sus = np.array([np.isfinite(q[0]) and ratio_suspect(q[1], q[2], t) for q in res])
        ok = np.isfinite(rs) & ~(sus & drop_suspect)
        m = int(ok.sum())
        return dict(r=float(rs[ok].mean()) if m else np.nan,
                    err=float(rs[ok].std(ddof=1) / np.sqrt(m)) if m > 1 else np.nan, n_used=m, n=n,
                    suspect=bool(sus.any()), n_suspect=int(sus.sum()))
    raise ValueError(mode)


# --------------------------------------------------------------------------------------------------------------
# NV-field autocorrelation spectra
# --------------------------------------------------------------------------------------------------------------

def spec_catalogue() -> dict:
    """Cooled-state autocorrelation runs: {(W, wc): (dir, snapshot)}, and the Haar reference {W: (dir, 0)}."""
    cooled, haar = {}, {}
    for W in WS:
        dec = os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1")
        if os.path.isdir(dec):
            haar[W] = (dec, 0)
            cooled[W, 4.0] = (dec, 1)
        for d in sorted(glob.glob(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc*_s1"))):
            m = re.match(rf"nv_field_autocorr_L17_W{W}_Oc([\d.]+)_s1$", os.path.basename(d))
            if m:
                cooled[W, om_of(m[1])] = (d, 0)
    return {"cooled": cooled, "haar": haar}


def _read_C(d: str, snap_i: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """tau (n_tau,), seeds (n_s,), init-mean C per realization (n_s, n_tau) (conjugated as stored), n_init."""
    acc, cnt, tau = {}, {}, None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(f))
        if not m:
            continue
        with h5py.File(f, "r") as h:
            c = h["autocorr/default/C"][snap_i]
            tt = h["autocorr/tprime"][()]
        assert tau is None or np.array_equal(tt, tau), f
        tau = tt
        r = int(m[1])
        acc[r] = acc.get(r, 0) + c
        cnt[r] = cnt.get(r, 0) + 1
    seeds = np.array(sorted(acc))
    return tau, seeds, np.conj(np.array([acc[r] / cnt[r] for r in seeds])), np.array([cnt[r] for r in seeds])


def load_autocorr(recompute: bool = False) -> dict:
    """Init-averaged C(tau) per realization for the Haar state and every cooled state, cached in cache/autocorr.npz.

    Returns {"tau": (n_tau,), "haar": {W: (seeds, C, n_init)}, "cooled": {(W, wc): (seeds, C, n_init)}}.
    """
    path = os.path.join(CACHE, "autocorr.npz")
    if os.path.exists(path) and not recompute:
        z = np.load(path, allow_pickle=True)
        return z["data"].item()
    os.makedirs(CACHE, exist_ok=True)
    cat = spec_catalogue()
    out, tau0 = {"haar": {}, "cooled": {}}, None
    for key, group in (("haar", cat["haar"]), ("cooled", cat["cooled"])):
        for k, (d, s) in group.items():
            tau, seeds, C, n = _read_C(d, s)
            tau0 = tau if tau0 is None else tau0
            assert np.array_equal(tau, tau0), d
            out[key][k] = (seeds, C, n)
    out["tau"] = tau0
    np.savez(path, data=np.array(out, dtype=object))
    return out


def spectrum(C: np.ndarray, tau: np.ndarray, omega: np.ndarray, t_window: float = 200.0) -> np.ndarray:
    """S(omega) = 2 Re sum_tau w dtau e^{i omega tau} C(tau), Hann window cos^2(pi tau / (2 t_window)).

    Same transform as scripts/sweep_D1_first_look.spectra (t_window = 200 us). C (..., n_tau) -> (..., n_omega).
    """
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    w = dt * np.cos(np.pi * tau / (2 * t_window)) ** 2
    return 2 * (C @ (np.exp(1j * np.outer(tau, omega)) * w[:, None])).real


def band_mask(om: np.ndarray, centre: float, half: float) -> np.ndarray:
    return (om >= centre - half - 1e-9) & (om <= centre + half + 1e-9)


# --------------------------------------------------------------------------------------------------------------
# Bond-resolved energies after one cycle at 4.0 MHz (notebook 02)
# --------------------------------------------------------------------------------------------------------------

BOND_DIRS = {0: os.path.join(RES, "prod_L17_pairwise_t200_Omega2.828"),        # times 0, 100, 200 us
             5: os.path.join(RES, "cool1_pairwise_L17_W5_Oc2.828"),            # times every 2 us
             10: os.path.join(RES, "cool1_pairwise_L17_W10_Oc2.828")}


def load_bonds(seeds: list[int] = SWEEP_SEEDS, recompute: bool = False) -> dict:
    """Init-averaged bond energies per realization, cached in cache/bonds.npz.

    Returns {W: dict(times (n_t,), seeds (n_s,), n_init (n_s,), nv_pairs (16, 2), p1_pairs (120, 2),
    nv_zz (n_s, 16, n_t), p1_zz (n_s, 120, n_t), p1_pm (n_s, 120, n_t))} for W in BOND_DIRS.
    """
    path = os.path.join(CACHE, "bonds.npz")
    if os.path.exists(path) and not recompute:
        out = np.load(path, allow_pickle=True)["data"].item()
        if all(set(seeds) <= set(out[W]["seeds"].tolist()) for W in out):
            return out
    os.makedirs(CACHE, exist_ok=True)
    out = {}
    for W, d in BOND_DIRS.items():
        acc, cnt, t, pairs = {}, {}, None, None
        for f in glob.glob(os.path.join(d, "r*_i*.h5")):
            m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(f))
            if not m or int(m[1]) not in seeds:
                continue
            r = int(m[1])
            with h5py.File(f, "r") as h:
                g = h["pairwise"]
                v = np.stack([np.concatenate([g["NV-P1/ZZ"][()], np.zeros_like(g["P1-P1/ZZ"][()])]),
                              np.concatenate([np.zeros_like(g["NV-P1/ZZ"][()]), g["P1-P1/ZZ"][()]]),
                              np.concatenate([np.zeros_like(g["NV-P1/ZZ"][()]), g["P1-P1/pm"][()]])])
                tt = h["times"][()]
                pp = (g["NV-P1"].attrs["pairs"], g["P1-P1"].attrs["pairs_ZZ"], g["P1-P1"].attrs["pairs_pm"])
            assert np.array_equal(pp[1], pp[2])
            assert t is None or np.array_equal(tt, t), f
            assert pairs is None or all(np.array_equal(a, b) for a, b in zip(pp, pairs)), f
            t, pairs = tt, pp
            acc[r] = acc.get(r, 0) + v
            cnt[r] = cnt.get(r, 0) + 1
        s = np.array(sorted(acc))
        V = np.array([acc[r] / cnt[r] for r in s])                     # (n_s, 3, 136, n_t)
        n_nv = len(pairs[0])
        out[W] = dict(times=t, seeds=s, n_init=np.array([cnt[r] for r in s]), nv_pairs=pairs[0], p1_pairs=pairs[1],
                      nv_zz=V[:, 0, :n_nv], p1_zz=V[:, 1, n_nv:], p1_pm=V[:, 2, n_nv:])
    np.savez(path, data=np.array(out, dtype=object))
    return out


def geometry(seed: int, n_p1: int = 16, density_ppm: float = 100.0, d_min: float = 1.0e-9):
    """Positions (L, 3), Jzz and Jpm (L, L) in MHz, box size; same construction as the simulation and as
    notebooks/analysis/thermalization_and_isolated_spins.ipynb (spin 0 = NV)."""
    import sys
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples
    box = (n_p1 / (density_ppm * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(n_p1, box, d_min=d_min, M=1, seed=int(seed))[0]
    Jpm, Jzz = MakeInteractionMatrices(pts, box)
    return pts, Jzz * 1e-6, Jpm * 1e-6, box


def onsite_fields(seed: int, W: float, n_p1: int = 16) -> np.ndarray:
    """P1 onsite fields h_i (MHz), H_onsite = sum_i h_i sigma^z_i / 2; copy of
    dynamite_simulation.generate_onsite_disorders (that module needs dynamite to import)."""
    return np.random.default_rng(seed=seed).uniform(-W, W, size=n_p1)


def spin_layout(seed: int, n_iter: int = 300) -> np.ndarray:
    """2D positions (L, 2) whose distances best match the real minimum-image 3D distances (weighted SMACOF from
    classical MDS, weights 1/r^2). Copied from spin_layout in thermalization_and_isolated_spins.ipynb."""
    import sys
    if REPO not in sys.path:
        sys.path.insert(0, REPO)
    from EDevolution_selectedcluster import min_image_displacements
    pts, _, _, box = geometry(seed)
    r = np.linalg.norm(min_image_displacements(pts, box), axis=-1)
    r = r / r[r > 0].mean()
    L = len(r)
    J = np.eye(L) - 1.0 / L
    vals, vecs = np.linalg.eigh(-0.5 * J @ (r ** 2) @ J)
    X = vecs[:, -2:] * np.sqrt(np.maximum(vals[-2:], 0))
    Wt = np.zeros_like(r)
    off = ~np.eye(L, dtype=bool)
    Wt[off] = r[off] ** -2
    V = -Wt.copy()
    V[np.diag_indices(L)] = Wt.sum(axis=1)
    V_pinv = np.linalg.pinv(V)
    for _ in range(n_iter):
        D = np.linalg.norm(X[:, None] - X[None], axis=-1)
        B = np.zeros_like(r)
        B[off] = -Wt[off] * r[off] / np.maximum(D[off], 1e-12)
        B[np.diag_indices(L)] = -B.sum(axis=1)
        X = V_pinv @ B @ X
    return X - X[0]


def load_bond_table() -> dict:
    """Bond energies after cooling cycle 1 at every cooling frequency (notebook 06, AR E108), built by
    scripts/ar_E108_bonds.py into cache/e108_bond_table.npz. Init-averaged over inits 14-63 (all 50 states per
    seed); a cell still being measured holds fewer: check n_states.

    Axes: seeds (10,) x Ws (3,) [0, 5, 10] x wcs (10,) [1, 2, 3, 3.5, 4, 4.5, 5, 6, 8, 10 MHz] x bond.
      E_zz, E_ff, E_sum, sem_* (seed, W, wc, 120)   P1-P1 ZZ / flip-flop / sum energy (MHz), SEM over inits
      E_nv, sem_nv (seed, W, wc, 16)                NV-P1 ZZ energy;  E_on, sem_on (seed, W, wc, 16) onsite energy
      n_states (seed, W, wc)                        states behind the main value; n_meas: measured on saved states
      E_zz_st, E_ff_st, E_nv_st, E_on_tot_st        same from the stored pairwise runs only (NaN where none)
      E_{zz,ff,nv}_m, E_{zz,ff,nv}_stc              measured mean, and stored mean over the same states (cross-check)
      source (W, wc)                                1 = measured on saved states, 2 = stored run, 0 = none
      E0_*, sd0_*, floor_* (seed, n)                initial-state (t = 0) mean, std over states, std/sqrt(50)
      E0_tot_*, sd0_tot_*, floor_tot_* (seed,), E0_on_tot, sd0_on_tot, floor_on_tot (seed, W)   same for the sums
      pairs (120, 2), Jzz, Jpm (seed, 120), Jzz_nv, b (seed, 16), h (seed, W, 16), positions (seed, 17, 3)
    """
    with np.load(os.path.join(CACHE, "e108_bond_table.npz")) as f:
        return {k: f[k] for k in f.files}


def load_w0_allseeds() -> dict:
    """Stored W = 0 bond energies at t = 200 us, every seed with 50 states on disk (r309-508), cooling at
    wcs = 1, 2, 4, 6, 10 MHz (results/prod_L17_pairwise_t200_Omega*), built by scripts/ar_E108_bonds.py --w0-all-seeds
    into cache/e108_w0_stored_allseeds.npz. E_zz, E_ff, sem_* (seed, wc, 120), E_nv (seed, wc, 16); E0_*, sd0_*
    (seed, n) and E0_tot_*, sd0_tot_* (seed,) from the t = 0 entries; Jzz, Jpm (seed, 120), Jzz_nv (seed, 16)."""
    with np.load(os.path.join(CACHE, "e108_w0_stored_allseeds.npz")) as f:
        return {k: f[k] for k in f.files}


# --------------------------------------------------------------------------------------------------------------
# Hole relaxation (notebook 04, plan.md H1-H8, AR E088): bath-only wait t_w after cycle 1, then probe / spectrum
# --------------------------------------------------------------------------------------------------------------

HR_TW = [0, 100, 200]          # wait after the end of cycle 1 (us); t_w = 0 is the data of notebook 01
HR_WC = [3.0, 4.0, 5.0]        # cooling frequencies of the run (MHz)


def hr_probe_catalogue() -> list[dict]:
    """+-X probes after a wait: results/hr_detect_t{tw}_W{W}_Oc{c}_Od{d}_reset{p,m}X (r309-318 x i14-63, per init).

    Each entry: W, wc, wd, tw, source "hr", dir_p, dir_m, per_init True.
    """
    cat = []
    for dp in sorted(glob.glob(os.path.join(RES, "hr_detect_t*_W*_Oc*_Od*_resetpX"))):
        m = re.match(r"hr_detect_t(\d+)_W(\d+)_Oc([\d.]+)_Od([\d.]+)_resetpX$", os.path.basename(dp))
        dm = dp[:-2] + "mX"
        if m and os.path.isdir(dm):
            cat.append(dict(W=int(m[2]), wc=om_of(m[3]), wd=om_of(m[4]), tw=int(m[1]), source="hr", dir_p=dp,
                            dir_m=dm, per_init=True))
    return cat


def load_hr_probes(recompute: bool = False) -> dict:
    """NV energy of every waited probe, init-averaged per realization, cached in cache/hr_probes.npz.

    Returns {"t": (n_t,), "probes": {(W, wc, wd, tw): entry}} for tw = 0, 100, 200. tw = 0 entries are the
    notebook-01 data (`select_probes`, sources sweep / dec_fine / jul_fine) restricted to the probe points of the
    waited runs; entries carry seeds (n_s,), Ep, Em (n_s, n_t), n_init (n_s,), source.
    """
    path = os.path.join(CACHE, "hr_probes.npz")
    if os.path.exists(path) and not recompute:
        z = np.load(path, allow_pickle=True)
        return z["data"].item()
    os.makedirs(CACHE, exist_ok=True)
    out, t0 = {}, None
    for e in hr_probe_catalogue():
        tp, P, nP = _read_nv(e["dir_p"], True)
        tm, M, nM = _read_nv(e["dir_m"], True)
        assert np.array_equal(tp, tm)
        t0 = tp if t0 is None else t0
        assert np.array_equal(tp, t0), e["dir_p"]
        seeds = np.array(sorted(set(P) & set(M)))
        out[e["W"], e["wc"], e["wd"], e["tw"]] = dict(e, seeds=seeds, Ep=np.array([P[r] for r in seeds]),
                                                      Em=np.array([M[r] for r in seeds]),
                                                      n_init=np.array([min(nP[r], nM[r]) for r in seeds]))
    base = load_probes()
    assert np.array_equal(base["t"], t0)
    zero = select_probes(base["entries"], sources=("sweep", "dec_fine", "jul_fine"))
    for (W, wc, wd, tw) in list(out):
        if tw == 100 and (W, wc, wd) in zero:
            out[W, wc, wd, 0] = dict(zero[W, wc, wd], tw=0)
    data = {"t": t0, "probes": out}
    np.savez(path, data=np.array(data, dtype=object))
    return data


def load_hr_autocorr(recompute: bool = False) -> dict:
    """Init-averaged C(tau) per realization of the waited states, cached in cache/hr_autocorr.npz.

    Returns {"tau": (n_tau,), "haar": {W: ...}, "cooled": {(W, wc, tw): (seeds, C, n_init)}}; tw = 0 and the Haar
    reference come from `load_autocorr` (notebook 01), tw = 100, 200 from results/hr_spec_t{tw}_L17_W{W}_Oc{c}.
    """
    path = os.path.join(CACHE, "hr_autocorr.npz")
    if os.path.exists(path) and not recompute:
        z = np.load(path, allow_pickle=True)
        return z["data"].item()
    os.makedirs(CACHE, exist_ok=True)
    base = load_autocorr()
    out = {"tau": base["tau"], "haar": base["haar"], "cooled": {}}
    for d in sorted(glob.glob(os.path.join(RES, "hr_spec_t*_L17_W*_Oc*"))):
        m = re.match(r"hr_spec_t(\d+)_L17_W(\d+)_Oc([\d.]+)$", os.path.basename(d))
        if not m:
            continue
        tau, seeds, C, n = _read_C(d, 0)
        assert np.array_equal(tau, base["tau"]), d
        W, wc, tw = int(m[2]), om_of(m[3]), int(m[1])
        out["cooled"][W, wc, tw] = (seeds, C, n)
        if (W, wc) in base["cooled"]:
            out["cooled"][W, wc, 0] = base["cooled"][W, wc]
    np.savez(path, data=np.array(out, dtype=object))
    return out
