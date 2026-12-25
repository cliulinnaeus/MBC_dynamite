#!/usr/bin/env python3
"""E088 vs E089: the Theorist's lines computed on the hole-relaxation data, with the Theorist's own statistics.

Definitions (E089 "Words", E038, E041):
  R(w)   band sum of S(t_w) over band sum of S0 in w +- 0.10 MHz (per seed, or pooled = sums over seeds).
  n-     R(-wc) minus the mean of R at -wc -+ 1 MHz;  n+ the same at +wc.   X = (n+ - n-)/wc.
  P      sum X(t_w) / sum X(0) over the weak five (309, 310, 312, 315, 317).
  A      broad tilt: odd part of the pooled R (ten seeds), (R(w) - R(-w))/2, mean over w = wc - 1, wc + 1.
  K      tail ratio at wd = wc over the median tail ratio at |wd - wc| >= 0.06 MHz (weak five pooled curves).
  level  that median (off-resonance level), ten seeds pooled (W = 0 without 313, 316).
  c      plateau x(2 us); plateau ratio c-/c+ of the strongly coupled five (311, 313, 314, 316, 318), seed mean.
Errors: jackknife over seeds (paired across t_w: the same seed is deleted from both).
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E088_vs_E089.py
"""

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "notebooks", "analysis", "master_data_analysis"))
import mda  # noqa: E402

WEAK = [309, 310, 312, 315, 317]
STRONG = [311, 313, 314, 316, 318]
ALL = list(range(309, 319))
WS, WCS, TWS = [0, 5, 10], [3.0, 4.0, 5.0], [0, 100, 200]
OM = np.round(np.arange(-9.0, 9.0 + 1e-9, 0.01), 4)
HALF = 0.10

A = mda.load_hr_autocorr()
P = mda.load_hr_probes()
tau, t, probes = A["tau"], P["t"], P["probes"]


def jk(vals: np.ndarray) -> float:
    vals = np.asarray(vals, float)
    vals = vals[np.isfinite(vals)]
    n = len(vals)
    return float(np.sqrt((n - 1) / n * ((vals - vals.mean()) ** 2).sum())) if n > 2 else np.nan


def bandsums(W: int, wc: float, tw: int, seeds: list[int]) -> tuple[dict, dict]:
    """{seed: {w: band sum of S}} for S(t_w) and S0, at w in -+wc and the control windows."""
    ws = [s * x for s in (-1, 1) for x in (wc, wc - 1, wc + 1)]
    s0, C0, _ = A["haar"][W]
    s1, C1, _ = A["cooled"][W, wc, tw]
    S0, S1 = mda.spectrum(C0, tau, OM), mda.spectrum(C1, tau, OM)
    b1, b0 = {}, {}
    for r in seeds:
        i0, i1 = list(s0).index(r), list(s1).index(r)
        b1[r] = {w: S1[i1][mda.band_mask(OM, w, HALF)].sum() for w in ws}
        b0[r] = {w: S0[i0][mda.band_mask(OM, w, HALF)].sum() for w in ws}
    return b1, b0


def marks(b1: dict, b0: dict, seeds: list[int], wc: float) -> tuple[float, float]:
    """n-, n+ of the pooled band sums over `seeds`."""
    R = lambda w: sum(b1[r][w] for r in seeds) / sum(b0[r][w] for r in seeds)
    nm = R(-wc) - 0.5 * (R(-wc - 1) + R(-wc + 1))
    npl = R(wc) - 0.5 * (R(wc - 1) + R(wc + 1))
    return nm, npl


def tilt(b1: dict, b0: dict, seeds: list[int], wc: float) -> float:
    R = lambda w: sum(b1[r][w] for r in seeds) / sum(b0[r][w] for r in seeds)
    return float(np.mean([(R(w) - R(-w)) / 2 for w in (wc - 1, wc + 1)]))


def spectral() -> dict:
    out = {}
    for W in WS:
        for wc in WCS:
            B = {tw: bandsums(W, wc, tw, ALL) for tw in TWS}
            X = {tw: {r: (lambda m: (m[1] - m[0]) / wc)(marks(*B[tw], [r], wc)) for r in WEAK} for tw in TWS}
            n0 = marks(*B[0], WEAK, wc)
            for tw in TWS[1:]:
                Pv = sum(X[tw].values()) / sum(X[0].values())
                Pj = [sum(X[tw][r] for r in WEAK if r != k) / sum(X[0][r] for r in WEAK if r != k) for k in WEAK]
                n1 = marks(*B[tw], WEAK, wc)
                nmj = [marks(*B[tw], [r for r in WEAK if r != k], wc)[0] / marks(*B[0], [r for r in WEAK if r != k], wc)[0] for k in WEAK]
                npj = [marks(*B[tw], [r for r in WEAK if r != k], wc)[1] / marks(*B[0], [r for r in WEAK if r != k], wc)[1] for k in WEAK]
                T0, T1 = tilt(*B[0], ALL, wc), tilt(*B[tw], ALL, wc)
                Tj = [tilt(*B[tw], [r for r in ALL if r != k], wc) / tilt(*B[0], [r for r in ALL if r != k], wc) for k in ALL]
                out[f"W{W}_wc{wc}_tw{tw}"] = dict(
                    P=Pv, P_err=jk(Pj), sumX0=sum(X[0].values()),
                    nm_ratio=n1[0] / n0[0], nm_err=jk(nmj), np_ratio=n1[1] / n0[1], np_err=jk(npj),
                    nm0=n0[0], np0=n0[1], nm=n1[0], npl=n1[1],
                    tilt_ratio=T1 / T0, tilt_err=jk(Tj), tilt0=T0,
                    X_seed={r: X[tw][r] / X[0][r] for r in WEAK}, X0_seed=X[0])
                out[f"W{W}_wc{wc}_tw{tw}"]["_Pj"] = Pj
    return out


def curves(W: int, wc: float, tw: int, seeds: list[int]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    wds = np.array(sorted(k[2] for k in probes if k[:2] == (W, wc) and k[3] == tw))
    Ep = np.array([mda.restrict(probes[W, wc, wd, tw], seeds)[1].mean(0) for wd in wds])
    Em = np.array([mda.restrict(probes[W, wc, wd, tw], seeds)[2].mean(0) for wd in wds])
    return wds, Ep, Em


def tails(W, wc, tw, seeds):
    wds, Ep, Em = curves(W, wc, tw, seeds)
    return wds, np.array([mda.tail_ratio(t, Ep[i], Em[i]) for i in range(len(wds))])


def K_and_level(W, wc, tw, seeds):
    wds, tr = tails(W, wc, tw, seeds)
    off = np.abs(wds - wc) >= 0.06 - 1e-9
    lev = np.nanmedian(tr[off])
    return tr[list(wds).index(wc)] / lev, lev, wds, tr


def plateau(W, wc, tw, seeds):
    """seed-mean c-/c+ on resonance and median off resonance."""
    wds = np.array(sorted(k[2] for k in probes if k[:2] == (W, wc) and k[3] == tw))
    i2 = int(np.argmin(abs(t - 2.0)))
    def ratio(wd):
        _, Ep, Em = mda.restrict(probes[W, wc, wd, tw], seeds)
        return float(np.mean((Em[:, i2] / Em[:, 0]) / (Ep[:, i2] / Ep[:, 0])))
    on = ratio(wc)
    off = np.median([ratio(wd) for wd in wds if abs(wd - wc) >= 0.06 - 1e-9])
    return on, off


def probe_lines() -> dict:
    out = {}
    for W in WS:
        for wc in WCS:
            K0, L0, wds0, tr0 = K_and_level(W, wc, 0, WEAK)
            allS = [r for r in ALL if not (W == 0 and r in (313, 316))]
            _, Lall0, _, _ = K_and_level(W, wc, 0, allS)
            on0, off0 = plateau(W, wc, 0, STRONG)
            for tw in TWS[1:]:
                K1, L1, wds, tr = K_and_level(W, wc, tw, WEAK)
                _, Lall1, _, _ = K_and_level(W, wc, tw, allS)
                kj = [np.log(K_and_level(W, wc, tw, [r for r in WEAK if r != k])[0])
                      / np.log(K_and_level(W, wc, 0, [r for r in WEAK if r != k])[0]) for k in WEAK]
                lj = [np.log(K_and_level(W, wc, tw, [r for r in allS if r != k])[1])
                      - np.log(K_and_level(W, wc, 0, [r for r in allS if r != k])[1]) for k in allS]
                on1, off1 = plateau(W, wc, tw, STRONG)
                # T5: peak position and width (points whose excess over the level exceeds half the peak excess)
                exc0, exc1 = tr0 / L0 - 1, tr / L1 - 1
                out[f"W{W}_wc{wc}_tw{tw}"] = dict(
                    K0=K0, K=K1, lnK_ratio=np.log(K1) / np.log(K0), lnK_err=jk(kj),
                    lnK=np.log(K1), lnK0=np.log(K0),
                    level0=Lall0, level=Lall1, dln_level=np.log(Lall1 / Lall0), dln_level_err=jk(lj),
                    half_excess_ln=0.5 * np.log(Lall0),
                    peak_at=float(wds[int(np.nanargmax(tr))]), width0=int((exc0 > 0.5 * np.nanmax(exc0)).sum()),
                    width=int((exc1 > 0.5 * np.nanmax(exc1)).sum()),
                    plateau_on0=on0, plateau_off0=off0, plateau_on=on1, plateau_off=off1,
                    plateau_keep=(off1 - 1) / (off0 - 1))
                out[f"W{W}_wc{wc}_tw{tw}"]["_kj"] = kj
                if W == 10:
                    out[f"W{W}_wc{wc}_tw{tw}"]["K_seed318"] = (K_and_level(W, wc, tw, [318])[0],
                                                               K_and_level(W, wc, 0, [318])[0])
    return out


def main() -> None:
    S = spectral()
    T = probe_lines()
    print("SPECTRUM (weak five pooled; tilt ten seeds pooled)")
    print(f"{'case':<18}{'P':>15}{'n- ratio':>15}{'n+ ratio':>15}{'n-0':>8}{'n+0':>8}{'n-':>8}{'n+':>8}{'tilt ratio':>15}")
    for k, v in S.items():
        print(f"{k:<18}{v['P']:7.2f} ± {v['P_err']:4.2f}{v['nm_ratio']:7.2f} ± {v['nm_err']:4.2f}"
              f"{v['np_ratio']:7.2f} ± {v['np_err']:4.2f}{v['nm0']:8.3f}{v['np0']:8.3f}{v['nm']:8.3f}{v['npl']:8.3f}"
              f"{v['tilt_ratio']:7.2f} ± {v['tilt_err']:4.2f}")
    print("\nS4  P(100) - P(200), paired jackknife")
    for W in WS:
        for wc in WCS:
            a, b = S[f"W{W}_wc{wc}_tw100"], S[f"W{W}_wc{wc}_tw200"]
            d = a["P"] - b["P"]
            dj = np.array(a["_Pj"]) - np.array(b["_Pj"])
            print(f"  W{W} wc{wc}: {d:+.3f} ± {jk(dj):.3f}")
    print("\nS5  P(W10) - P(W5)")
    for wc in WCS:
        for tw in TWS[1:]:
            a, b = S[f"W10_wc{wc}_tw{tw}"], S[f"W5_wc{wc}_tw{tw}"]
            print(f"  wc{wc} tw{tw}: {a['P'] - b['P']:+.3f} ± {np.hypot(a['P_err'], b['P_err']):.3f}")
    print("\nPer seed X(t_w)/X(0), W = 10, t_w = 100 (X(0) in brackets)")
    for wc in WCS:
        v = S[f"W10_wc{wc}_tw100"]
        print(f"  wc{wc}: " + "  ".join(f"{r}: {v['X_seed'][r]:.2f} ({v['X0_seed'][r]:.3f})" for r in WEAK))
    print("\nPROBE (K, ln K ratio: weak five pooled; level: ten seeds pooled, W0 without 313/316; plateau: strong five)")
    print(f"{'case':<18}{'K0':>6}{'K':>6}{'lnK ratio':>15}{'level0':>8}{'level':>8}{'dln level':>16}{'half exc':>9}"
          f"{'peak':>7}{'w0':>4}{'w':>4}{'c-/c+ on0,off0':>16}{'on,off':>14}{'keep':>6}")
    for k, v in T.items():
        print(f"{k:<18}{v['K0']:6.2f}{v['K']:6.2f}{v['lnK_ratio']:7.2f} ± {v['lnK_err']:4.2f}{v['level0']:8.3f}{v['level']:8.3f}"
              f"{v['dln_level']:+8.3f} ± {v['dln_level_err']:5.3f}{v['half_excess_ln']:9.3f}{v['peak_at']:7.3f}{v['width0']:4d}{v['width']:4d}"
              f"{v['plateau_on0']:8.3f},{v['plateau_off0']:6.3f}{v['plateau_on']:8.3f},{v['plateau_off']:5.3f}{v['plateau_keep']:6.2f}")
    print("\nT3  [ln K ratio]/P at W = 10;  T6  ln K(100) - ln K(200) at W = 10;  seed 318 K (t_w, 0)")
    for wc in WCS:
        for tw in TWS[1:]:
            a, s = T[f"W10_wc{wc}_tw{tw}"], S[f"W10_wc{wc}_tw{tw}"]
            print(f"  wc{wc} tw{tw}: T3 = {a['lnK_ratio'] / s['P']:.2f} (P = {s['P']:.2f} ± {s['P_err']:.2f}), "
                  f"318 K = {a['K_seed318'][0]:.2f} (zero wait {a['K_seed318'][1]:.2f})")
        a, b = T[f"W10_wc{wc}_tw100"], T[f"W10_wc{wc}_tw200"]
        print(f"  wc{wc}: T6 d lnK(100-200) = {a['lnK'] - b['lnK']:+.3f}")
    clean = lambda d: {k: {kk: (float(vv) if np.isscalar(vv) else vv) for kk, vv in v.items() if not kk.startswith("_")}
                       for k, v in d.items()}
    path = os.path.join(HERE, "..", "autoresearch", "reports", "E088_vs_E089_numbers.json")
    with open(path, "w") as f:
        json.dump({"spectrum": clean(S), "probe": clean(T)}, f, indent=1, default=lambda o: {str(k): float(x) for k, x in o.items()} if isinstance(o, dict) else float(o))
    print("\nwrote", os.path.relpath(path))


if __name__ == "__main__":
    main()
