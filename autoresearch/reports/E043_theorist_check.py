#!/usr/bin/env python3
"""E043 (Theorist): the fit-free tail ratio of E041 against the golden rule from the bare-bath spectrum.

Existing numbers only: E041_numbers.json (tail ratio TR = kappa+/kappa-, plateaus c+, c-, 10 seeds x 13 probe
frequencies x 3 W) and the stored field autocorrelators after one cooling cycle at 4.0 MHz
(results/nv_field_autocorr_L17_W{W}_Omega2.828_n1, snapshot 0 = Haar, 1 = after the cycle). Nothing is evolved.

Golden rule for the tail, two-level NV in its dressed basis (splitting ~ probe frequency w):
    rates down / up ~ S1(+w) / S1(-w) = R,   steady polarization a = (R - 1) / (R + 1).
  Reset to +-X in a configuration with tilt theta: dressed polarization starts at -+cos(theta), relaxes to a;
  the NV energy is its projection, factor cos(theta). With x = E(t)/E(0), c = <cos^2>, m = <cos>:
    x+(t) = c - (c + a m)(1 - G),    x-(t) = c - (c - a m)(1 - G),    G = exp(-Gamma t)
    =>  TR = kappa+/kappa- = (c + a m)/(c - a m) for a slow tail;   TR = R only if there is no tilt (c = m = 1).
  Three versions, none with a free parameter:
    GR0 : TR = R                                   (what C2 and N4 compared with)
    GR1 : TR = (sqrt(c) + a)/(sqrt(c) - a)         c = measured plateau, m = sqrt(c) (one tilt angle)
    GR2 : TR = (c_s + a m_s)/(c_s - a m_s)         c_s, m_s from the couplings (static tilt, uniform configurations)
Inverse (fit-free): the R the NV reports, R_NV = (1 + a_NV)/(1 - a_NV) with a_NV = sqrt(c) (TR - 1)/(TR + 1).

Run: OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python autoresearch/reports/E043_theorist_check.py
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import h5py
import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
HERE = os.path.join(REPO, "autoresearch", "reports")
sys.path.insert(0, REPO)
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402  (geometry loader, spin table S (65536, 16))

SEEDS = list(range(309, 319))
WEAK = [309, 310, 312, 315, 317]
FORECAST = np.arange(1.0, 8.01, 0.5)                   # probe frequencies of E044 (my grid, MHz)


def read_C(W: int) -> tuple[np.ndarray, np.ndarray]:
    """tau (n_tau,), C (10 seeds, 50 inits, 2 snapshots, n_tau), conjugated as in the D1 script."""
    d = os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1")
    C, tau = {}, None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            C[r, i] = h["autocorr/default/C"][()][[0, 1]]
            tau = h["autocorr/tprime"][()]
    inits = sorted({k[1] for k in C})
    assert len(C) == 500
    return tau, np.conj(np.array([[C[r, i] for i in inits] for r in SEEDS]))


def spectra(C: np.ndarray, tau: np.ndarray, om: np.ndarray) -> np.ndarray:
    """Hann-windowed spectrum at the frequencies om, same estimator as E027."""
    dt = np.full(len(tau), tau[1] - tau[0]); dt[[0, -1]] /= 2
    w = dt * np.cos(np.pi * tau / (2 * tau[-1])) ** 2
    return 2 * (C @ (np.exp(1j * np.outer(tau, om)) * w[:, None])).real


def spearman(a: np.ndarray, b: np.ndarray) -> float:
    rk = lambda v: np.argsort(np.argsort(v)).astype(float)
    return float(np.corrcoef(rk(np.asarray(a)), rk(np.asarray(b)))[0, 1])


def tilt(seed: int, w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """<cos^2 theta> and <cos theta> over the 65536 configurations at each probe frequency w, shapes (n_w,)."""
    b = P11.S.astype(float) @ (P11.geometry(seed)["J0"] / 4)
    cos = w[None, :] / np.sqrt(w[None, :] ** 2 + 4 * b[:, None] ** 2)
    return (cos ** 2).mean(0), cos.mean(0)


if __name__ == "__main__":
    e41 = json.load(open(os.path.join(HERE, "E041_numbers.json")))
    wd = np.array(e41["wd"]); i0 = int(np.argmin(np.abs(wd - 4.0)))
    far = [0, len(wd) - 1]                                   # 3.5 and 4.5 MHz
    near = [i0 - 2, i0 + 2]                                  # 4.0 -+ 0.0375 MHz
    out: dict = {"wd": wd.tolist(), "seeds": SEEDS, "forecast_w": FORECAST.tolist()}
    cs13 = np.array([tilt(s, wd) for s in SEEDS])            # (10, 2, 13)
    csF = np.array([tilt(s, FORECAST) for s in SEEDS])       # (10, 2, n_f)
    sin2 = 1 - cs13[:, 0, i0]
    for W in (0, 5, 10):
        p = e41["per_W"][str(W)]
        TR = np.array(p["TR"], float); cp = np.array(p["c_p"], float); cm = np.array(p["c_m"], float)
        cbar = 0.5 * (cp + cm)
        tau, C = read_C(W)
        Cm = C.mean(1)                                       # (10, 2, n_tau) init average
        S_p, S_m = spectra(Cm, tau, wd), spectra(Cm, tau, -wd)           # (10, 2, 13)
        R = S_p[:, 1] / S_m[:, 1]                            # after the cycle: S1(+w)/S1(-w)
        R0 = S_p[:, 0] / S_m[:, 0]                           # Haar control, should be 1
        frozen = (Cm[:, 0, -1] / Cm[:, 0, 0]).real           # C0(200 us)/C0(0)
        a = (R - 1) / (R + 1)
        GR1 = (np.sqrt(cbar) + a) / (np.sqrt(cbar) - a)
        GR2 = (cs13[:, 0] + a * cs13[:, 1]) / (cs13[:, 0] - a * cs13[:, 1])
        aNV = np.sqrt(cbar) * (TR - 1) / (TR + 1)
        RNV = (1 + aNV) / (1 - aNV)
        ok = np.array([(TR[k] > 0).all() and s not in (313, 316) for k, s in enumerate(SEEDS)])
        sharp = TR[:, i0] / TR[:, near].mean(1)              # narrow part of the peak
        wing = (TR[:, near].mean(1) - TR[:, far].mean(1)) / (TR[:, i0] - TR[:, far].mean(1))
        K = np.array(p["K"], float)
        # forecast for 1..8 MHz from the spectrum and the static tilt
        RF = spectra(Cm, tau, FORECAST)[:, 1] / spectra(Cm, tau, -FORECAST)[:, 1]
        aF = (RF - 1) / (RF + 1)
        TRF = (csF[:, 0] + aF * csF[:, 1]) / (csF[:, 0] - aF * csF[:, 1])
        out[f"W{W}"] = dict(R=R.tolist(), R_haar=R0.tolist(), frozen=frozen.tolist(), GR1=GR1.tolist(), GR2=GR2.tolist(),
                            R_NV=RNV.tolist(), sharp=sharp.tolist(), wing=wing.tolist(), R_forecast=RF.tolist(),
                            TR_forecast=TRF.tolist(), c_static=cs13[:, 0].tolist(), c_measured=cbar.tolist())
        print(f"\n===== W = {W} =====   Haar control |R0 - 1| max {np.abs(R0 - 1).max():.3f}")
        print("seed  sin2  frozen | c meas  c static | on res: TR   R    GR1   GR2  R_NV | 3.5: TR   R   GR1  GR2 | 4.5: TR   R   GR1  GR2 | K  sharp  wing  PR")
        for k, s in enumerate(SEEDS):
            f = lambda arr, j: f"{arr[k, j]:5.2f}"
            print(f"{s}  {sin2[k]:.2f}  {frozen[k]:5.2f}  | {cbar[k, i0]:.3f}   {cs13[k, 0, i0]:.3f}   | {f(TR, i0)} {f(R, i0)} {f(GR1, i0)} {f(GR2, i0)} {f(RNV, i0)} "
                  f"| {f(TR, 0)} {f(R, 0)} {f(GR1, 0)} {f(GR2, 0)} | {f(TR, -1)} {f(R, -1)} {f(GR1, -1)} {f(GR2, -1)} "
                  f"| {K[k]:.2f} {sharp[k]:.2f} {wing[k]:5.2f} {cm[k, i0] / cp[k, i0]:.3f}")
        for name, idx in (("on resonance (4.0)", [i0]), ("off (3.5, 4.5)", far)):
            for lab, pred in (("GR0 = R", R), ("GR1", GR1), ("GR2", GR2)):
                q = (TR[:, idx] / pred[:, idx])[ok].mean(1)
                print(f"  TR / {lab:8s} {name:20s}: median {np.median(q):.2f}, range {q.min():.2f} to {q.max():.2f}  (8 seeds)"
                      f" | weak five: median {np.median((TR[:, idx] / pred[:, idx])[[SEEDS.index(s) for s in WEAK]].mean(1)):.2f}")
        print(f"  seed means (8 seeds) on res: TR {TR[ok, i0].mean():.2f}  R {R[ok, i0].mean():.2f}  GR1 {GR1[ok, i0].mean():.2f}  GR2 {GR2[ok, i0].mean():.2f}"
              f" | off: TR {TR[ok][:, far].mean():.2f}  R {R[ok][:, far].mean():.2f}  GR1 {GR1[ok][:, far].mean():.2f}  GR2 {GR2[ok][:, far].mean():.2f}")
        print(f"  contrast of R itself, R(4.0)/mean R(3.5, 4.5): " + " ".join(f"{v:.2f}" for v in R[:, i0] / R[:, far].mean(1)))
        print(f"  contrast of R_NV:                              " + " ".join(f"{v:.2f}" for v in RNV[:, i0] / RNV[:, far].mean(1)))
        print(f"  Spearman over the 8 seeds: K vs frozen {spearman(K[ok], frozen[ok]):+.2f}; sharp vs frozen {spearman(sharp[ok], frozen[ok]):+.2f}; "
              f"wing vs sin2 {spearman(wing[ok], sin2[ok]):+.2f}; sharp vs sin2 {spearman(sharp[ok], sin2[ok]):+.2f}; "
              f"PR-1 vs sin2 (10 seeds) {spearman(cm[:, i0] / cp[:, i0] - 1, sin2):+.2f}; c meas vs c static (10) {spearman(cbar[:, i0], cs13[:, 0, i0]):+.2f}")
        print("  forecast TR (GR2) at " + " ".join(f"{w:g}" for w in FORECAST))
        for k, s in enumerate(SEEDS):
            print(f"   {s}: " + " ".join(f"{v:6.2f}" for v in TRF[k]) + "   | R: " + " ".join(f"{v:5.2f}" for v in RF[k]))
        # extra checks: noise of R (Haar control), the old disorder-averaged band ratio, plateau ratio from the plateau deficit
        om = np.round(np.arange(-8.0, 8.0025, 0.005), 6)
        Sb = spectra(Cm[:, 1], tau, om)                                            # (10, n_om)
        band = lambda c: Sb[:, (om >= c - 0.1 - 1e-9) & (om <= c + 0.1 + 1e-9)].sum(-1)
        R_band_avg = float(band(4.0).sum() / band(-4.0).sum())
        g = np.clip(1 - cbar[:, i0] / cs13[:, 0, i0], 0, None)                     # fraction relaxed in the first 2 us
        am = a[:, i0] * cs13[:, 1, i0]
        PR_pred = (cs13[:, 0, i0] - (cs13[:, 0, i0] - am) * g) / (cs13[:, 0, i0] - (cs13[:, 0, i0] + am) * g)
        PR = cm[:, i0] / cp[:, i0]
        Rc = R[:, i0] / R[:, far].mean(1)
        out[f"W{W}"].update(R_band_avg=R_band_avg, haar_rms=float(np.sqrt(((R0 - 1) ** 2).mean())), g=g.tolist(),
                            PR_pred=PR_pred.tolist(), PR=PR.tolist(), R_contrast=Rc.tolist(), K=K.tolist(), ok=ok.tolist())
        print(f"  Haar control: rms of R0 - 1 over seeds and frequencies {np.sqrt(((R0 - 1) ** 2).mean()):.3f}, median |R0 - 1| {np.median(np.abs(R0 - 1)):.3f}; "
              f"weak five rms {np.sqrt(((R0[[SEEDS.index(s) for s in WEAK]] - 1) ** 2).mean()):.3f}")
        print(f"  old-style ratio, +-0.10 MHz band, spectra summed over seeds: {R_band_avg:.2f}; per-seed band ratio: " + " ".join(f"{v:.2f}" for v in band(4.0) / band(-4.0)))
        print(f"  Spearman K vs contrast of R (8 seeds): {spearman(K[ok], Rc[ok]):+.2f}")
        print("  plateau ratio: g = " + " ".join(f"{v:.2f}" for v in g) + " | PR pred " + " ".join(f"{v:.3f}" for v in PR_pred) + " | PR meas " + " ".join(f"{v:.3f}" for v in PR))
        med = np.median(TRF[[SEEDS.index(s) for s in WEAK]], 0)
        print("   median of the weak five: " + " ".join(f"{v:6.2f}" for v in med))
        out[f"W{W}"]["forecast_median_weak5"] = med.tolist()
    Kall = np.concatenate([np.array(out[f"W{W}"]["K"])[np.array(out[f"W{W}"]["ok"])] for W in (0, 5, 10)])
    Fall = np.concatenate([np.array(out[f"W{W}"]["frozen"])[np.array(out[f"W{W}"]["ok"])] for W in (0, 5, 10)])
    Rall = np.concatenate([np.array(out[f"W{W}"]["R_contrast"])[np.array(out[f"W{W}"]["ok"])] for W in (0, 5, 10)])
    out["pooled"] = dict(spearman_K_frozen=spearman(Kall, Fall), spearman_K_Rcontrast=spearman(Kall, Rall))
    print(f"\npooled over W (24 points): Spearman K vs frozen {spearman(Kall, Fall):+.2f}; K vs contrast of R {spearman(Kall, Rall):+.2f}")
    print("K at frozen < 0.3: " + " ".join(f"{k:.2f}" for k, f in zip(Kall, Fall) if f < 0.3) + " | K at frozen > 0.65: " + " ".join(f"{k:.2f}" for k, f in zip(Kall, Fall) if f > 0.65))
    json.dump(out, open(os.path.join(HERE, "E043_theorist_numbers.json"), "w"), indent=1)
