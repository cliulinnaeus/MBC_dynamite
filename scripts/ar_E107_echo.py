#!/usr/bin/env python3
"""E107 (tier A): is the step of the share kept between tail windows ending at 150 and 200 us (E103) a narrow feature of
the probe curves at t = T = 200 us (the cycle length), and in which curve?

x+-(t) = E_NV(t)/E_NV(0) of the +X / -X probe (L = 17), curves averaged over the realizations (as E090 / E103).
1. Fit ln x = a + b t on FIT = [100, 180] us, extrapolate to 182..200 us; deviation d(t) = ln x(t) - fit(t), in units
   of the jackknife error over realizations (fit redone in each jackknife sample). Cooling 4.0 MHz; probe 3.75, 4.0,
   4.25 MHz; W = 0, 5, 10; waits 0 and 100 us (mda.load_hr_probes).
2. Split of the change between the windows 4-150 and 4-200 us: d ln kappa+, d ln kappa-, d ln(kappa+/kappa-); and of the
   narrow excess (TR(4.0) - mean TR(3.75, 4.25)) into a kappa- part (kappa- from 4-200, kappa+ from 4-150), a kappa+
   part (the reverse) and the remainder.
3. Per seed at W = 10, zero wait (July init-averaged files: no per-seed error), x- deviation at 200 us in units of the
   rms residual of that seed's fit.
4. K9 / K13 / N3 probe data (mda.load_probes, full curves stored): tail ratio and narrow excess with windows 4-150 and
   4-200 us.
5. Probe curve past T: ../MBC_dynamite_gpu/results/cool_cycle15_t400_W10_Omega2.828 (-X, drive 4.0 MHz, 400 us after
   cycle 14 of 200 us; 150 realizations, init-averaged): the same fit-and-deviation around 200 us and 400 us.
Output: autoresearch/reports/E107_numbers.json.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E107_echo.py
"""

import glob
import json
import os
import sys

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, "notebooks", "analysis", "master_data_analysis"))
import mda  # noqa: E402

SEEDS = list(range(309, 319))
WS, WDS, TWS = [0, 5, 10], [3.75, 4.0, 4.25], [0, 100]
FIT = (100.0, 180.0)            # fit range of ln x (us)
T_EXT = 200.0                   # extrapolation point = cycle length
WIN_A, WIN_B = (4.0, 150.0), (4.0, 200.0)
HR = mda.load_hr_probes()
t = HR["t"]                     # (101,) 0..200 us, step 2


def jk_err(v) -> float:
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    n = len(v)
    return float(np.sqrt((n - 1) / n * ((v - v.mean()) ** 2).sum())) if n > 2 else np.nan


def curves(entry: dict, seeds: list[int] | None) -> tuple[np.ndarray, np.ndarray]:
    """x+(t), x-(t) of the curves averaged over `seeds` (shape (n_t,) each)."""
    _, Ep, Em = mda.restrict(entry, seeds)
    ep, em = Ep.mean(0), Em.mean(0)
    return ep / ep[0], em / em[0]


def deviation(tt: np.ndarray, x: np.ndarray, fit=FIT) -> np.ndarray:
    """ln x minus the straight line fitted to ln x on `fit`, on the whole grid."""
    m = (tt >= fit[0] - 1e-9) & (tt <= fit[1] + 1e-9)
    b, a = np.polyfit(tt[m], np.log(x[m]), 1)
    return np.log(x) - (a + b * tt)


def kappa(x: np.ndarray, win) -> float:
    i1, i2 = int(np.argmin(abs(t - win[0]))), int(np.argmin(abs(t - win[1])))
    return float(-np.log(x[i2] / x[i1]) / (t[i2] - t[i1]))


def drop(k: int) -> list[int]:
    return [r for r in SEEDS if r != k]


def item1() -> dict:
    out = {}
    late = t > FIT[1]
    for W in WS:
        for wd in WDS:
            for tw in TWS:
                e = HR["probes"][W, 4.0, wd, tw]
                xp, xm = curves(e, SEEDS)
                dp, dm = deviation(t, xp), deviation(t, xm)
                jp = np.array([deviation(t, curves(e, drop(k))[0]) for k in SEEDS])
                jm = np.array([deviation(t, curves(e, drop(k))[1]) for k in SEEDS])
                ep = np.array([jk_err(jp[:, i]) for i in range(len(t))])
                em = np.array([jk_err(jm[:, i]) for i in range(len(t))])
                i200 = int(np.argmin(abs(t - T_EXT)))
                out[f"W{W}_wd{wd}_tw{tw}"] = dict(
                    t_late=t[late].tolist(), dev_plus=dp[late].tolist(), dev_minus=dm[late].tolist(),
                    err_plus=ep[late].tolist(), err_minus=em[late].tolist(),
                    plus_200=(float(dp[i200]), float(ep[i200])), minus_200=(float(dm[i200]), float(em[i200])),
                    plus_196_200=(float(dp[-3:].mean()), jk_err(jp[:, -3:].mean(1))),
                    minus_196_200=(float(dm[-3:].mean()), jk_err(jm[:, -3:].mean(1))),
                    rms_fit_plus=float(np.sqrt(np.mean(dp[(t >= FIT[0]) & (t <= FIT[1])] ** 2))),
                    rms_fit_minus=float(np.sqrt(np.mean(dm[(t >= FIT[0]) & (t <= FIT[1])] ** 2))))
    return out


def split_parts(W: int, tw: int, seeds: list[int]) -> dict:
    k = {}
    for wd in WDS:
        xp, xm = curves(HR["probes"][W, 4.0, wd, tw], seeds)
        k[wd] = {w: (kappa(xp, w), kappa(xm, w)) for w in (WIN_A, WIN_B)}

    def TR(wd, wp, wm):
        return k[wd][wp][0] / k[wd][wm][1]

    def ex(wp, wm):
        return TR(4.0, wp, wm) - 0.5 * (TR(3.75, wp, wm) + TR(4.25, wp, wm))

    A, B = WIN_A, WIN_B
    return dict(dlnk_plus=np.log(k[4.0][B][0] / k[4.0][A][0]), dlnk_minus=np.log(k[4.0][B][1] / k[4.0][A][1]),
                dlnTR=np.log(TR(4.0, B, B) / TR(4.0, A, A)),
                dex=ex(B, B) - ex(A, A), dex_kminus=ex(A, B) - ex(A, A), dex_kplus=ex(B, A) - ex(A, A),
                ex150=ex(A, A), ex200=ex(B, B))


def item2() -> dict:
    out = {}
    for W in WS:
        for tw in TWS:
            v = split_parts(W, tw, SEEDS)
            j = [split_parts(W, tw, drop(k)) for k in SEEDS]
            out[f"W{W}_tw{tw}"] = {key: (float(v[key]), jk_err([x[key] for x in j])) for key in v}
            out[f"W{W}_tw{tw}"]["dex_remainder"] = float(v["dex"] - v["dex_kminus"] - v["dex_kplus"])
    return out


def item3() -> dict:
    out = {}
    e = HR["probes"][10, 4.0, 4.0, 0]
    m = (t >= FIT[0]) & (t <= FIT[1])
    for r in SEEDS:
        xp, xm = curves(e, [r])
        dm, dp = deviation(t, xm), deviation(t, xp)
        out[str(r)] = dict(minus_200=float(dm[-1]), rms_minus=float(np.sqrt(np.mean(dm[m] ** 2))),
                           plus_200=float(dp[-1]), rms_plus=float(np.sqrt(np.mean(dp[m] ** 2))))
    return out


def tr_pooled(entry, win) -> float:
    xp, xm = curves(entry, None)
    kp, km = kappa(xp, win), kappa(xm, win)
    return kp / km if kp > 0 and km > 0 else np.nan


def item4() -> dict:
    P = mda.load_probes()
    idx = {}
    for en in P["entries"]:
        idx.setdefault((en["W"], en["wc"], en["source"]), {})[en["wd"]] = en
    out = {}
    for (W, wc, src), d in sorted(idx.items()):
        if src == "sweep" and wc not in (3.0, 5.0):
            continue
        row = {}
        for win in (WIN_A, WIN_B):
            tr = {wd: tr_pooled(en, win) for wd, en in d.items()}
            on = tr.get(wc, np.nan)
            nb = [tr[w] for w in (mda.snap(wc - 0.25), mda.snap(wc + 0.25)) if w in tr]
            off = [v for w, v in tr.items() if abs(w - wc) >= 0.06 and np.isfinite(v)]
            far = [v for w, v in tr.items() if abs(w - wc) >= 0.5 and np.isfinite(v)]
            row[f"{win[1]:g}"] = dict(TR_on=on, excess=on - np.mean(nb) if len(nb) == 2 else np.nan,
                                      K=on / np.median(off) if off else np.nan,
                                      TR_far_median=float(np.median(far)) if far else np.nan)
        row["n_seeds"] = int(len(d[wc]["seeds"])) if wc in d else 0
        out[f"W{W}_wc{wc}_{src}"] = row
    return out


def item5() -> dict:
    out = {}
    base = os.path.join(REPO, "..", "MBC_dynamite_gpu", "results")
    for job in ("cool_cycle15_t400_W10_Omega2.828", "cool_cycle15_t600_W10_Omega2.828"):
        fs = sorted(glob.glob(os.path.join(base, job, "r*.h5")))
        X = []
        for f in fs:
            with h5py.File(f) as h:
                tt = h["times"][:]
                X.append(h["NV energy"][:])
        X = np.array(X)                                                 # (n_real, n_t)
        x = X.mean(0) / X.mean(0)[0]
        res = {"n_real": len(fs), "t_max": float(tt[-1]), "sign_E0": float(np.sign(X.mean(0)[0]))}
        for fit, Tc in [((100.0, 180.0), 200.0), ((300.0, 380.0), 400.0)]:
            if tt[-1] < Tc:
                continue
            d = deviation(tt, x, fit)
            n = len(fs)
            jd = []
            for k in range(n):
                xk = np.delete(X, k, 0).mean(0)
                jd.append(deviation(tt, xk / xk[0], fit))
            jd = np.array(jd)
            sel = (tt > fit[1]) & (tt <= Tc + 40)
            res[f"around_{Tc:g}"] = dict(t=tt[sel].tolist(), dev=d[sel].tolist(),
                                          err=[jk_err(jd[:, i]) for i in np.where(sel)[0]])
        out[job] = res
    return out


def item6() -> dict:
    """The last-point step: tail ratio, narrow excess and share kept with the window ending at 196, 198, 200 us
    (start 4 us), hr probes at 4.0 MHz, and the K9 / K13 / N3 data at 198 vs 200 us."""
    out = {}
    ends = (196.0, 198.0, 200.0)

    def ex(W, tw, seeds, te):
        tr = {}
        for wd in WDS:
            xp, xm = curves(HR["probes"][W, 4.0, wd, tw], seeds)
            tr[wd] = kappa(xp, (4.0, te)) / kappa(xm, (4.0, te))
        return tr[4.0] - 0.5 * (tr[3.75] + tr[4.25]), tr[4.0]

    for W in WS:
        for te in ends:
            e0, tr0 = ex(W, 0, SEEDS, te)
            e1, tr1 = ex(W, 100, SEEDS, te)
            fj = [ex(W, 100, drop(k), te)[0] / ex(W, 0, drop(k), te)[0] for k in SEEDS]
            e0j = [ex(W, 0, drop(k), te)[0] for k in SEEDS]
            out[f"W{W}_te{te:g}"] = dict(excess0=(e0, jk_err(e0j)), TR_on0=tr0, excess100=e1, f=(e1 / e0, jk_err(fj)))
        # paired change 198 -> 200 of the zero-wait excess and of f
        d0 = [ex(W, 0, drop(k), 200.0)[0] - ex(W, 0, drop(k), 198.0)[0] for k in SEEDS]
        df = [ex(W, 100, drop(k), 200.0)[0] / ex(W, 0, drop(k), 200.0)[0]
              - ex(W, 100, drop(k), 198.0)[0] / ex(W, 0, drop(k), 198.0)[0] for k in SEEDS]
        out[f"W{W}_step198_200"] = dict(dexcess0=(out[f"W{W}_te200"]["excess0"][0] - out[f"W{W}_te198"]["excess0"][0], jk_err(d0)),
                                        df=(out[f"W{W}_te200"]["f"][0] - out[f"W{W}_te198"]["f"][0], jk_err(df)))
    # K9 / K13 / N3 data: on-resonance TR and narrow excess at 198 vs 200
    P = mda.load_probes()
    idx = {}
    for en in P["entries"]:
        idx.setdefault((en["W"], en["wc"], en["source"]), {})[en["wd"]] = en
    for (W, wc, src), d in sorted(idx.items()):
        if (src == "sweep" and wc not in (3.0, 5.0)) or wc not in d:
            continue
        row = {}
        for te in (198.0, 200.0):
            tr = {wd: tr_pooled(en, (4.0, te)) for wd, en in d.items()}
            nb = [tr[w] for w in (mda.snap(wc - 0.25), mda.snap(wc + 0.25)) if w in tr]
            row[f"{te:g}"] = dict(TR_on=tr[wc], excess=tr[wc] - np.mean(nb) if len(nb) == 2 else np.nan)
        out[f"data_W{W}_wc{wc}_{src}"] = row
    return out


def deviation_quad(tt: np.ndarray, x: np.ndarray, fit=(100.0, 198.0)) -> np.ndarray:
    """ln x minus a parabola fitted to ln x on `fit` (absorbs the smooth curvature; isolates the last point)."""
    m = (tt >= fit[0] - 1e-9) & (tt <= fit[1] + 1e-9)
    c = np.polyfit(tt[m], np.log(x[m]), 2)
    return np.log(x) - np.polyval(c, tt)


def item7() -> dict:
    """One-point step at t = T: deviation at 200 us from a parabola fitted on 100-198 us, jackknife error."""
    out = {}
    for W in WS:
        for wd in WDS:
            for tw in TWS:
                e = HR["probes"][W, 4.0, wd, tw]
                row = {}
                for i, c in ((1, "minus"), (0, "plus")):
                    d = deviation_quad(t, curves(e, SEEDS)[i])[-1]
                    dj = [deviation_quad(t, curves(e, drop(k))[i])[-1] for k in SEEDS]
                    row[c] = (float(d), jk_err(dj))
                out[f"W{W}_wd{wd}_tw{tw}"] = row
    return out


def item8() -> dict:
    """Added after opening E106p (Theorist's line on kappa-): split of the last-point step, windows 4-198 -> 4-200 us,
    at 4.0 MHz: d ln kappa+, d ln kappa-, d ln(kappa+/kappa-), share of the latter from kappa- (= -d ln kappa- / d ln TR)."""
    out = {}
    A, B = (4.0, 198.0), (4.0, 200.0)

    def parts(W, tw, seeds):
        xp, xm = curves(HR["probes"][W, 4.0, 4.0, tw], seeds)
        dp = np.log(kappa(xp, B) / kappa(xp, A))
        dm = np.log(kappa(xm, B) / kappa(xm, A))
        return dp, dm, dp - dm

    for W in WS:
        for tw in TWS:
            dp, dm, dtr = parts(W, tw, SEEDS)
            j = np.array([parts(W, tw, drop(k)) for k in SEEDS])
            out[f"W{W}_tw{tw}"] = dict(dlnk_plus=(float(dp), jk_err(j[:, 0])), dlnk_minus=(float(dm), jk_err(j[:, 1])),
                                       dlnTR=(float(dtr), jk_err(j[:, 2])), share_kminus=float(-dm / dtr))
    return out


def main() -> None:
    assert abs(t[1] - t[0] - 2.0) < 1e-9
    out = dict(grid_step_us=float(t[1] - t[0]), fit=FIT, item1=item1(), item2=item2(), item3=item3(), item4=item4(),
               item5=item5(), item6=item6(), item7=item7(), item8=item8())
    with open(os.path.join(REPO, "autoresearch", "reports", "E107_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=float)
    print(f"grid step {out['grid_step_us']} us, fit {FIT}")
    print("ITEM 1: deviation of ln x from the 100-180 us line, at 200 us and mean of 196-200 us (value, jk err, n sigma)")
    for k, v in out["item1"].items():
        s = []
        for c in ("minus", "plus"):
            a, e = v[f"{c}_200"]
            b, f = v[f"{c}_196_200"]
            s.append(f"x{'-' if c == 'minus' else '+'}: 200 {a:+.4f}±{e:.4f} ({a / e:+.1f}σ), 196-200 {b:+.4f}±{f:.4f} ({b / f:+.1f}σ)")
        print(f"  {k:18s} " + " | ".join(s))
    print("ITEM 2: change 4-150 -> 4-200 at 4.0 MHz")
    for k, v in out["item2"].items():
        print(f"  {k:9s} dln k+ {v['dlnk_plus'][0]:+.4f}±{v['dlnk_plus'][1]:.4f}  dln k- {v['dlnk_minus'][0]:+.4f}±{v['dlnk_minus'][1]:.4f}"
              f"  dln TR {v['dlnTR'][0]:+.4f}±{v['dlnTR'][1]:.4f} | excess {v['ex150'][0]:.3f} -> {v['ex200'][0]:.3f}:"
              f" d {v['dex'][0]:+.4f}±{v['dex'][1]:.4f} = k- part {v['dex_kminus'][0]:+.4f}±{v['dex_kminus'][1]:.4f}"
              f" + k+ part {v['dex_kplus'][0]:+.4f}±{v['dex_kplus'][1]:.4f} + rem {v['dex_remainder']:+.4f}")
    print("ITEM 3: W10 zero wait, per seed, x- (and x+) deviation at 200 us / rms residual of the fit")
    for r, v in out["item3"].items():
        print(f"  {r}: x- {v['minus_200']:+.4f} ({v['minus_200'] / v['rms_minus']:+.1f} rms)   x+ {v['plus_200']:+.4f} ({v['plus_200'] / v['rms_plus']:+.1f} rms)")
    print("ITEM 4: window 4-150 vs 4-200 (pooled curves)")
    for k, v in out["item4"].items():
        a, b = v["150"], v["200"]
        print(f"  {k:24s} n={v['n_seeds']:3d}  TR_on {a['TR_on']:.3f}->{b['TR_on']:.3f}  excess {a['excess']:.3f}->{b['excess']:.3f}"
              f"  K {a['K']:.3f}->{b['K']:.3f}  far-median {a['TR_far_median']:.3f}->{b['TR_far_median']:.3f}")
    print("ITEM 6: windows ending at 196 / 198 / 200 us (4.0 MHz hr probes)")
    for W in WS:
        r = [out["item6"][f"W{W}_te{te}"] for te in ("196", "198", "200")]
        st = out["item6"][f"W{W}_step198_200"]
        print(f"  W{W}: excess0 " + " / ".join(f"{x['excess0'][0]:.3f}" for x in r) + "  TR_on0 " + " / ".join(f"{x['TR_on0']:.3f}" for x in r)
              + "  f " + " / ".join(f"{x['f'][0]:.3f}" for x in r)
              + f" | step 198->200: d excess0 {st['dexcess0'][0]:+.4f}±{st['dexcess0'][1]:.4f}, d f {st['df'][0]:+.4f}±{st['df'][1]:.4f}")
    for k, v in out["item6"].items():
        if k.startswith("data_"):
            a, b = v["198"], v["200"]
            print(f"  {k:28s} TR_on {a['TR_on']:.3f}->{b['TR_on']:.3f}  excess {a['excess']:.3f}->{b['excess']:.3f}")
    print("ITEM 7: one-point step at 200 us, deviation from a parabola fitted on 100-198 us (value, jk err, n sigma)")
    for k, v in out["item7"].items():
        print(f"  {k:18s} x- {v['minus'][0]:+.4f}±{v['minus'][1]:.4f} ({v['minus'][0] / v['minus'][1]:+.1f}σ)"
              f" | x+ {v['plus'][0]:+.4f}±{v['plus'][1]:.4f} ({v['plus'][0] / v['plus'][1]:+.1f}σ)")
    print("ITEM 8 (after opening E106p): step 4-198 -> 4-200 us at 4.0 MHz")
    for k, v in out["item8"].items():
        print(f"  {k:9s} dln k+ {v['dlnk_plus'][0]:+.4f}±{v['dlnk_plus'][1]:.4f}  dln k- {v['dlnk_minus'][0]:+.4f}±{v['dlnk_minus'][1]:.4f}"
              f"  dln TR {v['dlnTR'][0]:+.4f}±{v['dlnTR'][1]:.4f}  share from k- {v['share_kminus']:.2f}")
    print("ITEM 5:")
    for job, v in out["item5"].items():
        print(f"  {job}: n {v['n_real']}, t_max {v['t_max']}")
        for key in [k for k in v if k.startswith("around")]:
            tt, d, e = v[key]["t"], v[key]["dev"], v[key]["err"]
            print(f"    {key}: " + " ".join(f"{a:g}:{b:+.4f}({b / c:+.1f}σ)" for a, b, c in zip(tt, d, e) if int(a) % 4 == 0))


if __name__ == "__main__":
    main()
