#!/usr/bin/env python3
"""E049 (Theorist): blind prediction of the fit-free tail ratio for cooling at 3.0 and 5.0 MHz.

Inputs, and nothing else:
  D1 autocorrelators after one cycle at 3.0 / 5.0 MHz : results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1 (snapshot 0)
  Haar null, same seeds and initial states           : results/nv_field_autocorr_L17_W{W}_Omega2.828_n1 (snapshot 0)
  couplings (static tilt)                             : geometry helpers
  probe frequencies                                   : file names in sim_configs/freq_sweep/ (block C)
  calibration (stated in the report)                  : E041_numbers.json, the 4.0 MHz comparison of E043
No file of the probe blocks B or C and no D2 file is opened: the two readers below take explicit folder names.

Prediction (E043, section 1): R = S1(+w)/S1(-w), a = (R - 1)/(R + 1),
    GR0 = R,    GR2 = (c + a m)/(c - a m),  c = <cos^2 theta>, m = <cos theta> from the couplings at the probe frequency.
Rc = R / R0 is the same with the Haar ratio of the same seed divided out (paired null correction).

Run: OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python autoresearch/reports/E049_theorist_predict.py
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
sys.path.insert(0, HERE)
import E043_theorist_check as E43  # noqa: E402  (read_C for the Haar null, spectra, tilt, spearman)

SEEDS = E43.SEEDS
WEAK, TILTED, NOTAIL4 = [309, 310, 312, 315, 317], [311, 314, 318], [313, 316]
OC = {3.0: "2.121", 5.0: "3.536"}
DELTA = np.array([-0.5, -0.25, -0.0375, -0.0125, 0.0, 0.0125, 0.0375, 0.25, 0.5])   # block C, MHz, from the config names
I0, OFF, NEAR = 4, [0, 1, 7, 8], [2, 6]
H0 = 0.020            # HWHM of the tail peak in an untilted seed, MHz: calibrated on E041 (4.0 MHz, W = 10)
# fraction relaxed in the first 2 us, g = 1 - c(measured)/c(couplings) at 4.0 MHz (E043), per W, seeds 309..318
G4 = {0: [0.02, 0.05, 0.44, 0.07, 0.00, 0.27, 0.13, 0.00, 0.06, 0.12],
      5: [0.02, 0.06, 0.42, 0.07, 0.00, 0.02, 0.12, 0.00, 0.07, 0.21],
      10: [0.03, 0.07, 0.35, 0.07, 0.05, 0.01, 0.08, 0.00, 0.06, 0.18]}


def check_grid() -> None:
    """The block C probe frequencies, from the config file names only."""
    for wc, oc in OC.items():
        od = sorted(float(re.findall(r"Od([\d.]+)_", f)[0]) for f in glob.glob(
            os.path.join(REPO, "sim_configs", "freq_sweep", f"detect_W10_Oc{oc}_Od*_resetmX.yaml")))
        assert len(od) == 9 and np.abs(np.sqrt(2) * np.array(od) - (wc + DELTA)).max() < 2e-3, (wc, od)


def read_D1(W: int, wc: float) -> tuple[np.ndarray, np.ndarray]:
    """tau (n_tau,), init-averaged C after the cycle (10 seeds, n_tau), conjugated as in the D1 script."""
    d = os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Oc{OC[wc]}_s1")
    C, tau = {}, None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            C[r, i] = h["autocorr/default/C"][()][0]
            tau = h["autocorr/tprime"][()]
    inits = sorted({k[1] for k in C})
    assert len(C) == 500
    return tau, np.conj(np.array([[C[r, i] for i in inits] for r in SEEDS])).mean(1)


if __name__ == "__main__":
    check_grid()
    e41 = json.load(open(os.path.join(HERE, "E041_numbers.json")))
    wd4 = np.array(e41["wd"])
    out: dict = {"delta": DELTA.tolist(), "seeds": SEEDS, "H0": H0}
    haar = {W: E43.read_C(W) for W in (0, 5, 10)}                       # tau, (10, 50, 2, n_tau)

    # ---- calibration on 4.0 MHz (not blind): does dividing out the Haar ratio help? ----
    print("4.0 MHz, 8 seeds x 13 frequencies: ln(tail / prediction), median and robust spread (1.48 MAD)")
    for W in (0, 5, 10):
        tau, C = haar[W]; Cm = C.mean(1)
        R = E43.spectra(Cm[:, 1], tau, wd4) / E43.spectra(Cm[:, 1], tau, -wd4)
        R0 = E43.spectra(Cm[:, 0], tau, wd4) / E43.spectra(Cm[:, 0], tau, -wd4)
        TR = np.array(e41["per_W"][str(W)]["TR"], float)
        ok = [k for k, s in enumerate(SEEDS) if s not in NOTAIL4]
        for lab, pred in (("R", R), ("R/R0", R / R0)):
            q = np.log(TR[ok] / pred[ok]); q0 = np.log(TR[ok][:, 6] / pred[ok][:, 6])
            mad = lambda v: 1.48 * np.median(np.abs(v - np.median(v)))
            print(f"  W {W:2d} {lab:5s}: all points median {np.exp(np.median(q)):.3f} spread {mad(q.ravel()):.3f} | on resonance median {np.exp(np.median(q0)):.3f} spread {mad(q0):.3f}")
        out[f"calib_W{W}"] = dict(R4=R.tolist(), R04=R0.tolist())

    # ---- prediction ----
    for wc in (3.0, 5.0):
        wd = wc + DELTA
        cs = np.array([E43.tilt(s, wd) for s in SEEDS])                 # (10, 2, 9): <cos^2>, <cos>
        c, m = cs[:, 0], cs[:, 1]
        for W in (0, 5, 10):
            tau, Cm = read_D1(W, wc)
            tauH, CH = haar[W]
            assert np.allclose(tau, tauH)
            R = E43.spectra(Cm, tau, wd) / E43.spectra(Cm, tau, -wd)    # (10, 9)
            CH0 = CH[:, :, 0].mean(1)
            R0 = E43.spectra(CH0, tauH, wd) / E43.spectra(CH0, tauH, -wd)
            Rc = R / R0
            a = (R - 1) / (R + 1)
            GR2 = (c + a * m) / (c - a * m)
            ac = (Rc - 1) / (Rc + 1)
            GR2c = (c + ac * m) / (c - ac * m)
            Kspec = R[:, I0] / np.median(R[:, OFF], 1)
            Kspec_c = Rc[:, I0] / np.median(Rc[:, OFF], 1)
            K2 = GR2[:, I0] / np.median(GR2[:, OFF], 1)
            g = np.array(G4[W])
            am = a[:, I0] * m[:, I0]
            PR = (c[:, I0] - (c[:, I0] - am) * g) / (c[:, I0] - (c[:, I0] + am) * g)
            hwhm = H0 / np.sqrt(c[:, I0] * (1 - g))                     # width grows as 1/cos(theta), plateau as cos^2
            wing = 1 / (1 + (0.0375 / hwhm) ** 2); core = 1 / (1 + (0.0125 / hwhm) ** 2)
            key = f"wc{wc:g}_W{W}"
            out[key] = dict(R=R.tolist(), R0=R0.tolist(), Rc=Rc.tolist(), GR2=GR2.tolist(), GR2c=GR2c.tolist(), c=c.tolist(), m=m.tolist(),
                            K_spec=Kspec.tolist(), K_spec_c=Kspec_c.tolist(), K_GR2=K2.tolist(), PR_est=PR.tolist(),
                            c_pred=(c[:, I0] * (1 - g)).tolist(), hwhm=hwhm.tolist(), share_0375=wing.tolist(), share_0125=core.tolist(),
                            null_rms=float(np.sqrt(((R0 - 1) ** 2).mean())), null_rms_on=float(np.sqrt(((R0[:, I0] - 1) ** 2).mean())))
            print(f"\n===== cooling at {wc:g} MHz, W = {W} =====  null: rms of R0 - 1 {out[key]['null_rms']:.3f} (9 frequencies), on resonance {out[key]['null_rms_on']:.3f}, max {np.abs(R0 - 1).max():.2f}")
            print("seed | c stat  c pred | on res: R    R0   R/R0  GR2  GR2c | off median: R   R/R0  GR2 | K spec  K spec(c)  K GR2 | PR est | HWHM  share@.0125  share@.0375")
            for k, s in enumerate(SEEDS):
                print(f"{s}  | {c[k, I0]:.3f}  {c[k, I0] * (1 - g[k]):.3f}  | {R[k, I0]:6.2f} {R0[k, I0]:5.2f} {Rc[k, I0]:5.2f} {GR2[k, I0]:5.2f} {GR2c[k, I0]:5.2f} "
                      f"| {np.median(R[k, OFF]):5.2f} {np.median(Rc[k, OFF]):5.2f} {np.median(GR2[k, OFF]):5.2f} | {Kspec[k]:5.2f} {Kspec_c[k]:5.2f} {K2[k]:5.2f} "
                      f"| {PR[k]:.3f} | {hwhm[k]:.3f} {core[k]:.2f} {wing[k]:.2f}")
            print("  R at the 9 probe frequencies, per seed:")
            for k, s in enumerate(SEEDS):
                print(f"   {s}: " + " ".join(f"{v:5.2f}" for v in R[k]) + "   | GR2: " + " ".join(f"{v:5.2f}" for v in GR2[k]))
            idx = [SEEDS.index(s) for s in WEAK]; idt = [SEEDS.index(s) for s in TILTED]
            print(f"  weak five on resonance: median R {np.median(R[idx, I0]):.2f}, R/R0 {np.median(Rc[idx, I0]):.2f}, GR2 {np.median(GR2[idx, I0]):.2f}; off median R {np.median(R[idx][:, OFF]):.2f}; "
                  f"K spec median {np.median(Kspec[idx]):.2f} | tilted three: R {np.median(R[idt, I0]):.2f}, GR2 {np.median(GR2[idt, I0]):.2f}, K spec " + " ".join(f"{v:.2f}" for v in Kspec[idt]))
            ok = [k for k, s in enumerate(SEEDS) if s not in NOTAIL4]
            print(f"  8 seeds: mean R on {R[ok, I0].mean():.2f}, mean GR2 on {GR2[ok, I0].mean():.2f}, median R on {np.median(R[ok, I0]):.2f}, median GR2 on {np.median(GR2[ok, I0]):.2f}")
    json.dump(out, open(os.path.join(HERE, "E049_theorist_numbers.json"), "w"), indent=1)
