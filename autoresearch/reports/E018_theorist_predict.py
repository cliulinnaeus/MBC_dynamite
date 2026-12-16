"""E018 (Theorist): tilt-model quantities for the answer to E008 and for the echo against the reset period.

Not a simulation: formulas over the 64 P1 z-configurations of each L = 7 seed, from the couplings only.
No evolution of any state, no reset. Measured numbers typed in below are copied from E008_density_matrix.md.

    b = sum_i (J0i/4) s_i,  w_b = sqrt(w^2 + 4 b^2),  sin^2(theta) = 4 b^2 / w_b^2
    A(w)   = < (w/2) sin^2(theta) >                      tilt amplitude (kHz)
    A1     = the same with the nearest P1 only
    C(d)   = < sin^4(theta) exp(i w_b d) > / < sin^4(theta) >   static packet around t = T, |C| = envelope
    sig1   = (w/2) sqrt( sum_k a_k^2 / 2 ),  a_k = weight of the k-th distinct w_b in < sin^2(theta) >
             rms of the undamped tilt oscillation in one run = upper bound for the scatter of one period

Usage: python autoresearch/reports/E018_theorist_predict.py   (host conda python, numpy only)
"""
from __future__ import annotations

import json
import os

import numpy as np

import E006_theorist_predict as P   # couplings(), S (64, 6), REPO

W_NV = 4.0
# E008 table, m = 100, kHz: seed -> (sharp W=10, background W=10, sharp W=0, background W=0)
E008 = {309: (-5.2, 1.4, -16.4, 1.8), 310: (-7.1, 2.3, -21.8, 3.7), 311: (-140.3, 27.6, -115.5, 24.7),
        312: (-54.8, 6.4, -46.5, 6.8), 313: (-64.0, 14.1, -123.9, 34.8), 314: (-4.4, 0.7, -6.0, 1.5),
        315: (-14.9, 5.9, -24.9, 4.5), 316: (-14.6, 2.5, -30.9, 8.2), 317: (-17.8, 5.5, -53.0, 12.4),
        318: (-69.4, 41.5, -93.6, 15.9), 319: (-32.9, 8.0, -25.3, 15.3), 320: (-127.3, 30.6, -141.8, 30.1),
        321: (-84.9, 19.9, -148.7, 44.8), 322: (-3.8, 0.6, -6.0, 1.3), 323: (-12.5, 2.3, -10.5, 1.5)}


def model(J0: np.ndarray, w: float) -> tuple[np.ndarray, np.ndarray]:
    """sin^2(theta) and w_b for the 64 configurations, each shape (64,)."""
    b = P.S[:, : J0.size] @ (J0 / 4)
    wb = np.sqrt(w ** 2 + 4 * b ** 2)
    return 4 * b ** 2 / wb ** 2, wb


def amp(J0: np.ndarray, w: float) -> float:
    """Tilt amplitude in kHz."""
    return 1e3 * (w / 2) * model(J0, w)[0].mean()


if __name__ == "__main__":
    d = np.arange(0, 40.0001, 0.02)                       # us, shape (2001,)
    rows = []
    print("seed  maxJ     A    A1  A1/A | A(2)/A(4) A(8)/A(4) | d_half(us) min|C| in 3us  n_eff | sig1  sig1/sqrt41  bkg10 bkg0 | S10/A  S0/A")
    for seed in range(309, 324):
        J0 = P.couplings(seed)
        k = np.argmax(abs(J0))
        A, A1 = amp(J0, W_NV), amp(J0[[k]], W_NV)
        s2, wb = model(J0, W_NV)
        C = np.abs((s2 ** 2)[None, :] * np.exp(1j * np.outer(d, wb))).sum(1) if False else np.abs(np.exp(1j * np.outer(d, wb)) @ s2 ** 2) / (s2 ** 2).sum()
        below = np.nonzero(C < 0.5)[0]
        d_half = float(d[below[0]]) if below.size else float("inf")
        # distinct frequencies: b and -b share w_b
        wr = np.round(wb, 9)
        a = np.array([s2[wr == u].sum() / 64 for u in np.unique(wr)])
        sig1 = 1e3 * (W_NV / 2) * np.sqrt((a ** 2).sum() / 2)
        s10, b10, s0, b0 = E008[seed]
        rows.append(dict(seed=seed, maxJ=float(abs(J0).max()), A=A, A1=A1, A_w2=amp(J0, 2.0), A_w8=amp(J0, 8.0),
                         d_half_us=d_half, minC_3us=float(C[d <= 3].min()), n_eff=float(a.sum() ** 2 / (a ** 2).sum()),
                         sig1_kHz=float(sig1), S10_over_A=-s10 / A, S0_over_A=-s0 / A))
        r = rows[-1]
        print(f"{seed}  {r['maxJ']:5.2f} {A:5.0f} {A1:5.0f} {A1 / A:5.2f} | {r['A_w2'] / A:8.2f} {r['A_w8'] / A:9.2f} | "
              f"{d_half:9.2f} {r['minC_3us']:10.2f} {r['n_eff']:9.1f} | {sig1:5.0f} {sig1 / np.sqrt(41):8.1f} {b10:9.1f} {b0:5.1f} | "
              f"{r['S10_over_A']:5.3f} {r['S0_over_A']:5.3f}")
    R = {k: np.array([r[k] for r in rows]) for k in rows[0]}
    keep = R["A"] >= 50                                    # 322, 323: the sample is the broad part
    for k in ("S10_over_A", "S0_over_A"):
        v = R[k][keep]
        print(f"{k}: median {np.median(v):.3f}, quartiles {np.percentile(v, 25):.3f} to {np.percentile(v, 75):.3f}, "
              f"range {v.min():.3f} to {v.max():.3f}  (13 seeds with A >= 50)")
    bk = np.array([[E008[s][1], E008[s][3]] for s in R["seed"].astype(int)])
    ratio = bk / (R["sig1_kHz"] / np.sqrt(41))[:, None]
    print("background(E008) / (sig1/sqrt41): W=10 median %.2f, range %.2f..%.2f; W=0 median %.2f, range %.2f..%.2f"
          % (np.median(ratio[:, 0]), ratio[:, 0].min(), ratio[:, 0].max(), np.median(ratio[:, 1]), ratio[:, 1].min(), ratio[:, 1].max()))
    sn1 = np.abs(np.array([[E008[s][0], E008[s][2]] for s in R["seed"].astype(int)])) / (bk * np.sqrt(41))
    print("echo / (background*sqrt41) = signal over scatter of ONE period: W=10 median %.2f, W=0 median %.2f; per seed W=10:" %
          (np.median(sn1[:, 0]), np.median(sn1[:, 1])), np.round(sn1[:, 0], 2), "W=0:", np.round(sn1[:, 1], 2))
    json.dump(dict(rows=rows, sn_single_period=dict(seed=R["seed"].tolist(), W10=sn1[:, 0].tolist(), W0=sn1[:, 1].tolist())),
              open(os.path.join(P.REPO, "autoresearch/reports/E018_theorist_numbers.json"), "w"), indent=1)

    # Which P1 could erase the comb between T = 120 and 280 us?  dw_i = rms change of w_b when P1 i flips (rad/us);
    # the comb (period 2 pi / T in w_b) is touched when dw_i * T is of order 1, and only if that spin flips about
    # once per period: its largest flip-flop coupling g_i = max_j |Jzz_ij| / 4 times T of order 1 or less.
    import itertools
    from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples
    print("\nseed: per P1 (dw_i*200, g_i*200); marked * if 0.3 < dw_i*200 < 6")
    marg = {}
    for seed in range(309, 324):
        box = (P.N_P1 / (P.PPM * density_conversion)) ** (1 / 3)
        pts = place_points_M_samples(P.N_P1, box, d_min=P.D_MIN, M=1, seed=seed)[0]
        Jzz = MakeInteractionMatrices(pts, box)[1] * 1e-6
        J0 = Jzz[0, 1:]
        out = []
        for i in range(6):
            s_f = P.S.copy(); s_f[:, i] *= -1
            wb0 = np.sqrt(W_NV ** 2 + 4 * (P.S @ (J0 / 4)) ** 2); wb1 = np.sqrt(W_NV ** 2 + 4 * (s_f @ (J0 / 4)) ** 2)
            dw = float(np.sqrt(((wb1 - wb0) ** 2).mean()))
            g = float(np.abs(np.delete(Jzz[i + 1, 1:], i)).max() / 4)
            out.append((dw * 200, g * 200))
        marg[seed] = out
        print(seed, "  ".join(f"({a:7.2f},{b:6.1f}){'*' if 0.3 < a < 6 else ' '}" for a, b in out))
    json.dump({str(k): v for k, v in marg.items()}, open(os.path.join(P.REPO, "autoresearch/reports/E018_theorist_slow_spins.json"), "w"), indent=1)
