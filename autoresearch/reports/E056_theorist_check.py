#!/usr/bin/env python3
"""E056 (Theorist): what sorts the seeds of K12? Post hoc on ten seeds. Arithmetic on the couplings and on the
Haar (bare) field correlators already on file; nothing is evolved, no D2 result file is opened.

1. Full configuration average <sin^2 theta>(w_c) = <4 b^2 / (w_c^2 + 4 b^2)> over the 65536 P1 configurations,
   b = sum_i (J0i / 4) s_i, against the single-field estimate used in E038 (b^2 from <sin^2> at 4.0 MHz).
2. Distribution of the static field 2b: weight near zero F(d) = fraction of configurations with |2b| < d,
   smallest |2b|, the largest coupling against the sum of the others.
3. Fraction of configurations whose NV splitting w_b = sqrt(w_c^2 + 4 b^2) lies inside the read-out window
   w_c +- 0.10 MHz of E038 (this has w_c in it; it shows what the w_c-free F does at each w_c).
4. Frozen fraction of the field from the bare correlator, C0(200 us) / C0(0) and the mean over 150-200 us
   (snapshot 0 of results/nv_field_autocorr_L17_W{W}_Omega2.828_n1, the Haar state: no w_c in it).
5. Where the NV splitting sits in the tilted seeds: quartiles of w_b weighted with cos^2(theta).

Run: OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 python autoresearch/reports/E056_theorist_check.py
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import E011_theorist_predict as P11  # noqa: E402  (geometry loader, spin table S (65536, 16))
import E043_theorist_check as E43    # noqa: E402  (read_C, spearman)

SEEDS = list(range(309, 319))
NARROW = [309, 310, 312, 315, 317]
WC = np.array([1.0, 2.0, 3.5, 4.0, 4.5, 6.0, 8.0])
HALF = 0.10
FOLLOWS = {10: [309, 310, 312, 315, 317], 5: [309, 310, 312, 315], 0: [309]}      # K12


def wquant(x: np.ndarray, w: np.ndarray, q: list[float]) -> np.ndarray:
    o = np.argsort(x); c = np.cumsum(w[o]) / w.sum()
    return x[o][np.searchsorted(c, q)]


if __name__ == "__main__":
    out: dict = {"wc": WC.tolist(), "seeds": SEEDS}
    S = P11.S.astype(float)
    e38 = json.load(open(os.path.join(HERE, "E038_numbers.json")))
    print("1. <sin^2 theta> full average (single-field estimate of E038 in brackets)")
    print("seed   " + "   ".join(f"{w:>11.1f}" for w in (1.0, 2.0, 4.0, 8.0)))
    B2 = {}
    for s in SEEDS:
        J0 = P11.geometry(s)["J0"]
        b2 = 2 * (S @ (J0 / 4))                                   # 2b (MHz), (65536,)
        B2[s] = b2
        full = np.array([(b2 ** 2 / (w ** 2 + b2 ** 2)).mean() for w in WC])
        s4 = full[list(WC).index(4.0)]
        one = (16 * s4 / (1 - s4)) / (WC ** 2 + 16 * s4 / (1 - s4))
        out[f"r{s}"] = dict(sin2_full=full.tolist(), sin2_single=one.tolist())
        print(f"r{s}   " + "   ".join(f"{full[i]:.2f} ({one[i]:.2f})" for i in (0, 1, 3, 6)))
    print("\n2. static field 2b (MHz), couplings only")
    print("seed  group   J0 sorted/2 (largest 4)        largest - sum of others  min|2b|  rms 2b   F(0.25)  F(0.5)  F(1.0)")
    for s in SEEDS:
        J0 = np.abs(P11.geometry(s)["J0"]) / 2                     # each spin moves 2b by +-J0/2
        o = np.sort(J0)[::-1]
        b2 = np.abs(B2[s])
        F = [float((b2 < d).mean()) for d in (0.25, 0.5, 1.0)]
        out[f"r{s}"].update(J_top=o[:4].tolist(), gap=float(o[0] - o[1:].sum()), min_2b=float(b2.min()),
                            rms_2b=float(np.sqrt((b2 ** 2).mean())), F025=F[0], F05=F[1], F10=F[2])
        print(f"r{s}  {'narrow' if s in NARROW else 'none  '}  " + " ".join(f"{v:6.2f}" for v in o[:4]) +
              f"      {o[0] - o[1:].sum():+7.2f}             {b2.min():.3f}   {np.sqrt((b2 ** 2).mean()):5.2f}    "
              f"{F[0]:.3f}    {F[1]:.3f}   {F[2]:.3f}")
    print("\n3. fraction of configurations with the NV splitting inside w_c +- 0.10 MHz (plain | weighted with cos^2)")
    print("seed   " + "  ".join(f"{w:>11.1f}" for w in WC))
    for s in SEEDS:
        fr, fw = [], []
        for w in WC:
            wb = np.sqrt(w ** 2 + B2[s] ** 2); c2 = w ** 2 / wb ** 2
            inw = wb < w + HALF
            fr.append(float(inw.mean())); fw.append(float((c2 * inw).mean()))
        out[f"r{s}"].update(in_window=fr, in_window_cos2=fw)
        print(f"r{s}   " + "  ".join(f"{a:.3f}|{b:.3f}" for a, b in zip(fr, fw)))
    print("\n4. frozen fraction of the bare field correlator (Haar snapshot), C0(200)/C0(0) | mean 150-200 us | fluctuating rms of 2B (MHz)")
    for W in (0, 5, 10):
        tau, C = E43.read_C(W)
        C0 = C.mean(1)[:, 0].real                                  # (10, n_tau)
        late = tau >= 150
        fz, fz2 = C0[:, -1] / C0[:, 0], C0[:, late].mean(1) / C0[:, 0]
        fl = 2 * np.sqrt(np.maximum(C0[:, 0] - C0[:, late].mean(1), 0))
        out[f"W{W}"] = dict(frozen_end=fz.tolist(), frozen_late=fz2.tolist(), fluct_rms_2B=fl.tolist(), C0=C0[:, 0].tolist())
        print(f"W = {W:2d}: " + "  ".join(f"r{s} {a:.2f}|{b:.2f}|{c:.2f}" for s, a, b, c in zip(SEEDS, fz, fz2, fl)))
    print("\n5. NV splitting in each seed, quartiles (25, 50, 75 %) weighted with cos^2 theta, per cooling frequency")
    print("seed   " + "  ".join(f"{w:>16.1f}" for w in WC))
    for s in SEEDS:
        row = []
        for w in WC:
            wb = np.sqrt(w ** 2 + B2[s] ** 2)
            q = wquant(wb, w ** 2 / wb ** 2, [0.25, 0.5, 0.75]); row.append(q.tolist())
        out[f"r{s}"]["wb_quartiles_cos2"] = row
        print(f"r{s}   " + "  ".join(f"{q[0]:5.2f} {q[1]:5.2f} {q[2]:5.2f}" for q in row))
    # 6. against K12: mean D of the measurable windows (E038 numbers) and the lists
    print("\n6. candidates against the K12 lists")
    for W in (10, 5, 0):
        f05 = np.array([out[f"r{s}"]["F05"] for s in SEEDS]); fz = np.array(out[f"W{W}"]["frozen_late"])
        fl = np.array(out[f"W{W}"]["fluct_rms_2B"])
        yes = np.array([s in FOLLOWS[W] for s in SEEDS])
        print(f"W = {W:2d} follows {FOLLOWS[W]}")
        for name, v in (("F(0.5)", f05), ("frozen", fz), ("F(0.5) x frozen", f05 * fz), ("fluct rms 2B", fl)):
            a, b = v[yes], v[~yes]
            print(f"     {name:16s} followers {a.min():.3f} to {a.max():.3f} | others {b.min():.3f} to {b.max():.3f}   "
                  + " ".join(f"{x:.3f}" for x in v))
    json.dump(out, open(os.path.join(HERE, "E056_theorist_numbers.json"), "w"), indent=1)
