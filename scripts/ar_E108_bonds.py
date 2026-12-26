#!/usr/bin/env python3
"""E108 (tier A): bond energies after one cooling cycle at every cooling frequency, one tidy table.

Per seed (309-318), W (0, 5, 10), cooling frequency omega_c (MHz), averaged over the saved states of the seed
(inits 14-63, all 50; a cell still being measured holds fewer, counted in `n_states`), at t = 200 us (end of cycle 1):
    P1-P1 bond (i, j), 120 pairs:  E_zz = Jzz_ij/4 <sz_i sz_j>,  E_ff = Jpm_ij <(sx_i sx_j + sy_i sy_j)/2>,  E_sum
    NV-P1 bond (0, j), 16:         E_nv = Jzz_0j/4 <sz_0 sz_j>
    P1 site j, 16:                 E_on = h_j/2 <sz_j>   (h = onsite field, zero at W = 0)
exactly as dynamite_simulation.build_energy_ops defines the pairwise h5 entries.

Sources (flag `source[W, wc]`: 1 = measured on saved states, 2 = stored pairwise run):
    measured: scripts/ar_E108_measure_bonds.py on final_state/<job>/r{seed}_i{init}.psi -> cache/e108/<job>_<tag>.npz
        job = cool1_L17_W{W}_Oc{Oc} (1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz), cycle1_state_L17_W0_Omega2.828 (W = 0, 4 MHz),
        cool1_pairwise_L17_W{5,10}_Oc2.828 (W = 5, 10, 4 MHz). At 3.0 and 5.0 MHz the exchange correlator of inits
        14-33 is E100's (cache/e100_cij_<job>_{a,b}.npz).
    stored: results/prod_L17_pairwise_t200_Omega{Oc} (W = 0; 1, 2, 4, 6, 10 MHz; t = 200 entry),
        results/cool1_pairwise_L17_W{5,10}_Oc2.828 (4 MHz; t = 200 entry). 50 inits each.
    Main arrays: the measured value when all 50 states of every seed are measured; else the stored run if there is
    one; else the measured states so far. The stored values are also kept separately (E_*_st) for the comparison.
Noise floor: the initial states (t = 0 entries of the stored 4 MHz files; the Haar initial states depend only on the
init seed, checked equal across runs): per seed and bond, sd0 = std over the 50 states, floor = sd0 / sqrt(50).
The NV-P1 floor is exactly 0 (the NV starts in |-X>, so <sz_0 sz_j> = 0 on every initial state).

Output: notebooks/analysis/master_data_analysis/cache/e108_bond_table.npz (loader mda.load_bond_table), the
cross-check numbers in autoresearch/reports/E108_numbers.json; with --w0-all-seeds also
cache/e108_w0_stored_allseeds.npz (stored W = 0 runs, all 200 seeds x 50 states; loader mda.load_w0_allseeds).
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E108_bonds.py [--w0-all-seeds]
"""

import argparse
import glob
import json
import os
import re
import sys
import warnings

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MDA_DIR = os.path.join(REPO, "notebooks", "analysis", "master_data_analysis")
sys.path.insert(0, MDA_DIR)
import mda  # noqa: E402

CACHE = os.path.join(MDA_DIR, "cache")
SEEDS = list(range(309, 319))
INITS = list(range(14, 64))                       # all 50 saved states per seed
PAIRS = [(i, j) for i in range(1, 17) for j in range(i + 1, 17)]
WS = [0, 5, 10]
WCS = [1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 8.0, 10.0]
OC = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.0: "2.828", 4.5: "3.182", 5.0: "3.536",
      6.0: "4.243", 8.0: "5.657", 10.0: "7.071"}
E100_PM = {3.0, 5.0}
W0_STORED_WCS = [1.0, 2.0, 4.0, 6.0, 10.0]


def measured_job(W: int, wc: float) -> str | None:
    if wc == 10.0:
        return None
    if wc == 4.0:
        return "cycle1_state_L17_W0_Omega2.828" if W == 0 else f"cool1_pairwise_L17_W{W}_Oc2.828"
    return f"cool1_L17_W{W}_Oc{OC[wc]}"


def stored_job(W: int, wc: float) -> tuple[str, int] | None:
    """(results dir, time index of t = 200 us) or None."""
    if W == 0 and wc in W0_STORED_WCS:
        return f"prod_L17_pairwise_t200_Omega{OC[wc]}", 2
    if W in (5, 10) and wc == 4.0:
        return f"cool1_pairwise_L17_W{W}_Oc2.828", -1
    return None


def measured_states(job: str, wc: float) -> dict | None:
    """Per-state correlators (seed, init, n) for zz, pm, nvzz, z over SEEDS x INITS, NaN where not (yet) measured.

    Pieces: cache/e108/<job>_<tag>.npz from ar_E108_measure_bonds.py (any seeds / inits; some without pm), and at
    3.0 and 5.0 MHz the exchange correlator of E100 (cache/e100_cij_<job>_{a,b}.npz, inits 14-33) where E108 has none.
    """
    files = sorted(glob.glob(f"{CACHE}/e108/{job}_*.npz"))
    if not files:
        return None
    nS, nI = len(SEEDS), len(INITS)
    out = {k: np.full((nS, nI, n), np.nan) for k, n in (("zz", 120), ("pm", 120), ("nvzz", 16), ("z", 16))}
    secs = 0.0
    for fpath in files:
        d = np.load(fpath)
        assert [tuple(p) for p in d["pairs"]] == PAIRS
        sa = [SEEDS.index(int(r)) for r in d["seeds"]]
        ib = [INITS.index(int(k)) for k in d["inits"]]
        for k in out:
            if k in d.files:
                out[k][np.ix_(sa, ib)] = d[k]
        secs += float(d["seconds"].sum())
    if wc in E100_PM:
        for fpath in sorted(glob.glob(f"{CACHE}/e100_cij_{job}_[ab].npz")):
            d = np.load(fpath)
            sa = [SEEDS.index(int(r)) for r in d["seeds"]]
            ib = [INITS.index(int(k)) for k in d["inits"]]
            blk = out["pm"][np.ix_(sa, ib)]
            out["pm"][np.ix_(sa, ib)] = np.where(np.isnan(blk), d["c"], blk)
    out["seconds"] = secs
    out["ok"] = np.isfinite(out["zz"]).all(-1) & np.isfinite(out["pm"]).all(-1) & np.isfinite(out["nvzz"]).all(-1)
    return out


def read_pairwise(path: str, ti: int) -> dict:
    """Bond energies of one stored h5 file at index ti and at t = 0."""
    with h5py.File(path, "r") as f:
        g = f["pairwise"]
        assert [tuple(p) for p in g["P1-P1"].attrs["pairs_ZZ"]] == PAIRS
        assert [tuple(p) for p in g["P1-P1"].attrs["pairs_pm"]] == PAIRS
        assert abs(f["times"][ti] - 200) < 1e-9 and f["times"][0] == 0
        out = {}
        for name, ds in (("zz", "P1-P1/ZZ"), ("pm", "P1-P1/pm"), ("nv", "NV-P1/ZZ")):
            a = g[ds][()]                                                       # (n_bonds, n_t)
            out[name], out[name + "0"] = a[:, ti], a[:, 0]
        on = f["P1 onsite energy"][()] if "P1 onsite energy" in f else np.zeros(len(f["times"]))
        out["on_tot"], out["on_tot0"] = on[ti], on[0]
    return out


def load_stored(job: str, ti: int, seeds: list[int] = SEEDS, inits: list[int] = INITS) -> dict:
    """Per-state bond energies (seed, init, ...) at index ti and at t = 0: zz, pm, nv, on_tot (+ '0' suffix)."""
    rows = [[read_pairwise(f"{REPO}/results/{job}/r{r}_i{k}.h5", ti) for k in inits] for r in seeds]
    return {key: np.array([[x[key] for x in row] for row in rows]) for key in rows[0][0]}


def mean_sem(x: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """NaN-aware mean, SEM and count over the init axis (axis 1) of (seed, init, ...)."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        n = np.isfinite(x).sum(1)
        return np.nanmean(x, 1), np.nanstd(x, 1, ddof=1) / np.sqrt(np.maximum(n, 1)), n


def build_table() -> dict:
    nS, nW, nF, nB = len(SEEDS), len(WS), len(WCS), len(PAIRS)
    geo = {r: mda.geometry(r) for r in SEEDS}
    Jzz = np.array([[geo[r][1][i, j] for i, j in PAIRS] for r in SEEDS])          # (seed, 120) MHz
    Jpm = np.array([[geo[r][2][i, j] for i, j in PAIRS] for r in SEEDS])
    Jnv = np.array([geo[r][1][0, 1:] for r in SEEDS])                             # (seed, 16)
    h = np.array([[mda.onsite_fields(r, W) for W in WS] for r in SEEDS])         # (seed, W, 16)

    shape_b, shape_n, shape_c = (nS, nW, nF, nB), (nS, nW, nF, 16), (nS, nW, nF)
    T = {k: np.full(shape_b, np.nan) for k in ("E_zz", "E_ff", "E_sum", "sem_zz", "sem_ff", "sem_sum",
                                                 "E_zz_st", "E_ff_st")}
    T.update({k: np.full(shape_n, np.nan) for k in ("E_nv", "sem_nv", "E_on", "sem_on", "E_nv_st")})
    T["E_on_tot_st"] = np.full(shape_c, np.nan)
    for k, n in (("zz", nB), ("ff", nB), ("nv", 16)):          # measured mean, and stored mean on the same states
        T[f"E_{k}_m"], T[f"E_{k}_stc"] = np.full(shape_b[:3] + (n,), np.nan), np.full(shape_b[:3] + (n,), np.nan)
    T["n_states"] = np.zeros(shape_c, dtype=int)          # states behind the main value, per seed and cell
    T["n_meas"] = np.zeros(shape_c, dtype=int)            # states measured on saved states so far
    source = np.zeros((nW, nF), dtype=int)
    has_st = np.zeros((nW, nF), dtype=bool)
    seconds = {}
    numbers: dict = {"seeds": SEEDS, "inits": [INITS[0], INITS[-1]], "cross_check": {}}
    meas_states, st_states = {}, {}

    for a, W in enumerate(WS):
        for b, wc in enumerate(WCS):
            st = stored_job(W, wc)
            if st is not None:
                d = load_stored(*st)
                st_states[(W, wc)] = d
                T["E_zz_st"][:, a, b], T["E_ff_st"][:, a, b] = d["zz"].mean(1), d["pm"].mean(1)
                T["E_nv_st"][:, a, b], T["E_on_tot_st"][:, a, b] = d["nv"].mean(1), d["on_tot"].mean(1)
                has_st[a, b] = True
            job = measured_job(W, wc)
            m = measured_states(job, wc) if job else None
            E = None
            if m is not None:
                ok = m["ok"][..., None]
                Em = dict(zz=np.where(ok, Jzz[:, None] / 4 * m["zz"], np.nan),     # (seed, init, 120)
                          pm=np.where(ok, Jpm[:, None] * m["pm"], np.nan),
                          nv=np.where(ok, Jnv[:, None] / 4 * m["nvzz"], np.nan),
                          on=np.where(ok, h[:, a][:, None] / 2 * m["z"], np.nan))
                meas_states[(W, wc)] = Em
                for k, key in (("zz", "zz"), ("ff", "pm"), ("nv", "nv")):
                    T[f"E_{k}_m"][:, a, b] = mean_sem(Em[key])[0]
                    if st is not None:
                        T[f"E_{k}_stc"][:, a, b] = mean_sem(np.where(ok, d[key], np.nan))[0]
                T["n_meas"][:, a, b] = m["ok"].sum(1)
                seconds[f"W{W}_{wc}"] = m["seconds"]
                complete = bool(m["ok"].all())
                if complete or st is None:
                    E, source[a, b] = Em, 1
            if E is None and st is not None:
                E = dict(zz=d["zz"], pm=d["pm"], nv=d["nv"], on=None)
                source[a, b] = 2
            if E is None:
                continue
            T["E_zz"][:, a, b], T["sem_zz"][:, a, b], n = mean_sem(E["zz"])
            T["n_states"][:, a, b] = n[:, 0]
            T["E_ff"][:, a, b], T["sem_ff"][:, a, b], _ = mean_sem(E["pm"])
            T["E_sum"][:, a, b], T["sem_sum"][:, a, b], _ = mean_sem(E["zz"] + E["pm"])
            T["E_nv"][:, a, b], T["sem_nv"][:, a, b], _ = mean_sem(E["nv"])
            if E["on"] is not None:
                T["E_on"][:, a, b], T["sem_on"][:, a, b], _ = mean_sem(E["on"])
            elif W == 0:
                T["E_on"][:, a, b], T["sem_on"][:, a, b] = 0.0, 0.0

    # ---- noise floor from the initial states (t = 0) -------------------------------------------------------------
    d0 = st_states[(0, 4.0)]
    for W in (5, 10):                    # same Haar initial states in every run: check against the W = 5, 10 files
        dd = st_states[(W, 4.0)]
        numbers["cross_check"][f"t0_W0_vs_W{W}_max_abs"] = float(max(np.abs(dd[k + "0"] - d0[k + "0"]).max()
                                                                     for k in ("zz", "pm", "nv")))
    nI = len(INITS)
    E0 = {"zz": d0["zz0"], "ff": d0["pm0"], "sum": d0["zz0"] + d0["pm0"], "nv": d0["nv0"]}
    for k, v in E0.items():
        T[f"E0_{k}"], T[f"sd0_{k}"] = v.mean(1), v.std(1, ddof=1)                # (seed, n)
        T[f"floor_{k}"] = T[f"sd0_{k}"] / np.sqrt(nI)
    tot0 = {"zz": d0["zz0"].sum(-1), "ff": d0["pm0"].sum(-1), "nv": d0["nv0"].sum(-1)}
    for k, v in tot0.items():
        T[f"E0_tot_{k}"], T[f"sd0_tot_{k}"] = v.mean(1), v.std(1, ddof=1)        # (seed,)
        T[f"floor_tot_{k}"] = T[f"sd0_tot_{k}"] / np.sqrt(nI)
    on0 = [st_states[(W, 4.0)]["on_tot0"] if W else np.zeros((len(SEEDS), nI)) for W in WS]
    T["E0_on_tot"] = np.array([x.mean(1) for x in on0]).T                         # (seed, W)
    T["sd0_on_tot"] = np.array([x.std(1, ddof=1) for x in on0]).T
    T["floor_on_tot"] = T["sd0_on_tot"] / np.sqrt(nI)

    # ---- cross-checks on the states measured both ways ------------------------------------------------------------
    cc = numbers["cross_check"]
    for (W, wc), ms in meas_states.items():
        if (W, wc) not in st_states:
            continue
        ss = st_states[(W, wc)]
        ok = np.isfinite(ms["zz"][..., 0])                                       # (seed, init)
        if not ok.any():
            continue
        r = {"n_states_compared": int(ok.sum())}
        for k in ("zz", "pm", "nv"):
            x, y = np.where(ok[..., None], ms[k], np.nan), np.where(ok[..., None], ss[k], np.nan)
            mx, sx, n = mean_sem(x)
            my, sy, _ = mean_sem(y)
            dm, se = mx - my, np.sqrt(sx ** 2 + sy ** 2)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                r[k] = dict(max_abs_per_state=float(np.nanmax(np.abs(x - y))),
                            max_abs_seed_mean=float(np.nanmax(np.abs(dm))),
                            max_abs_over_sem=float(np.nanmax(np.abs(dm) / np.where(se > 0, se, np.nan))),
                            max_abs_seed_mean_energy=float(np.nanmax(np.abs(my))))
        if W in (5, 10):
            r["onsite_total_max_abs_per_state"] = float(np.nanmax(np.abs(np.nansum(ms["on"], -1)[ok]
                                                                         - ss["on_tot"][ok])))
        cc[f"W{W}_{wc}MHz_measured_vs_stored"] = r

    numbers["source"] = {f"W{W}": {str(wc): int(source[a, b]) for b, wc in enumerate(WCS)} for a, W in enumerate(WS)}
    numbers["n_meas_total"] = {f"W{W}": {str(wc): int(T["n_meas"][:, a, b].sum()) for b, wc in enumerate(WCS)}
                               for a, W in enumerate(WS)}
    numbers["stored_exists"] = {f"W{W}": [wc for b, wc in enumerate(WCS) if has_st[a, b]] for a, W in enumerate(WS)}
    numbers["measure_seconds_core"] = seconds
    numbers["floor_median_per_bond_MHz"] = {k: float(np.median(T[f"floor_{k}"])) for k in E0}
    numbers["floor_median_total_MHz"] = {k: float(np.median(T[f"floor_tot_{k}"])) for k in tot0}

    pos = np.array([geo[r][0] for r in SEEDS])                                   # (seed, 17, 3)
    np.savez(os.path.join(CACHE, "e108_bond_table.npz"), seeds=np.array(SEEDS), inits=np.array(INITS),
             Ws=np.array(WS), wcs=np.array(WCS), pairs=np.array(PAIRS), source=source, has_stored=has_st,
             Jzz=Jzz, Jpm=Jpm, Jzz_nv=Jnv, b=Jnv / 4, h=h, positions=pos, **T)
    with open(os.path.join(REPO, "autoresearch", "reports", "E108_numbers.json"), "w") as f:
        json.dump(numbers, f, indent=1)
    return numbers


def build_w0_allseeds() -> None:
    """Stored W = 0 runs at 1, 2, 4, 6, 10 MHz, every seed on disk x 50 states -> cache/e108_w0_stored_allseeds.npz."""
    dirs = {wc: f"{REPO}/results/prod_L17_pairwise_t200_Omega{OC[wc]}" for wc in W0_STORED_WCS}
    seed_sets = []
    for d in dirs.values():
        have = {}
        for fpath in glob.glob(f"{d}/r*_i*.h5"):
            m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(fpath))
            have.setdefault(int(m[1]), set()).add(int(m[2]))
        seed_sets.append({r for r, ks in have.items() if set(INITS) <= ks})
    seeds = sorted(set.intersection(*seed_sets))
    nS, nF = len(seeds), len(W0_STORED_WCS)
    out = {k: np.full((nS, nF, n), np.nan) for k, n in (("E_zz", 120), ("E_ff", 120), ("E_nv", 16),
                                                         ("sem_zz", 120), ("sem_ff", 120), ("sem_nv", 16))}
    E0 = {}
    for b, wc in enumerate(W0_STORED_WCS):
        d = load_stored(f"prod_L17_pairwise_t200_Omega{OC[wc]}", 2, seeds=seeds)
        for k, key in (("zz", "zz"), ("ff", "pm"), ("nv", "nv")):
            out[f"E_{k}"][:, b], out[f"sem_{k}"][:, b], _ = mean_sem(d[key])
        if wc == 4.0:
            E0 = {"zz": d["zz0"], "ff": d["pm0"], "nv": d["nv0"]}
        print(f"W0 all seeds: {wc} MHz read ({nS} seeds)", flush=True)
    geo = {r: mda.geometry(r) for r in seeds}
    extra = dict(Jzz=np.array([[geo[r][1][i, j] for i, j in PAIRS] for r in seeds]),
                 Jpm=np.array([[geo[r][2][i, j] for i, j in PAIRS] for r in seeds]),
                 Jzz_nv=np.array([geo[r][1][0, 1:] for r in seeds]))
    for k, v in E0.items():
        extra[f"E0_{k}"], extra[f"sd0_{k}"] = v.mean(1), v.std(1, ddof=1)
        extra[f"E0_tot_{k}"], extra[f"sd0_tot_{k}"] = v.sum(-1).mean(1), v.sum(-1).std(1, ddof=1)
    np.savez(os.path.join(CACHE, "e108_w0_stored_allseeds.npz"), seeds=np.array(seeds),
             wcs=np.array(W0_STORED_WCS), pairs=np.array(PAIRS), n_inits=len(INITS), **out, **extra)
    print(f"wrote cache/e108_w0_stored_allseeds.npz: {nS} seeds x {len(INITS)} states x {nF} frequencies")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--w0-all-seeds", action="store_true", help="also build the 200-seed W = 0 stored table")
    args = ap.parse_args()
    numbers = build_table()
    print(json.dumps({k: numbers[k] for k in ("cross_check", "n_meas_total", "source")}, indent=1))
    if args.w0_all_seeds:
        build_w0_allseeds()


if __name__ == "__main__":
    main()
