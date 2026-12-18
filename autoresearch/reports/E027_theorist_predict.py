#!/usr/bin/env python3
"""E027 (Theorist): is the broad tilt of S_1/S_0 after one cycle what uniform cooling gives? Consistency check,
not a blind prediction (the measured ratios were on file before this was written).

Uniform cooling: rho_bath = (1 - beta (H_bath - <H_bath>_sector)) / D. Then, to first order,
    S_1(omega) / S_0(omega) = 1 + beta omega / 2 + (even in omega),      R(+w) / R(-w) = exp(beta w) to all orders,
with the repo's convention S(omega) = 2 Re sum_tau w(tau) e^{+i omega tau} C(tau), C(tau) = <B(tau) B(0)>:
omega > 0 is the side where the bath absorbs, omega < 0 the side where it gives energy (the cooling side).
beta is fixed with no free parameter by the recorded bath energy removed in the cycle:
    beta_E = -Delta E_bath / V,   V = sum_m (D_m / D) Var_m(H_bath)   (variance inside the conserved P1 S_z sectors).
Term-resolved: beta_ff = -Delta E_ff / (sum Jpm^2 / 2), beta_diag = -Delta(E_onsite + E_zz) / V_diag.

Data (read only): results/nv_field_autocorr_L17_W{W}_Omega2.828_n1 (index 0 = Haar bath, last = after one cycle
at 4.0 MHz) and results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1 (index 0 = state after one cycle at 3.0, 5.0).
Couplings rebuilt from the seeds (illustration-grade loader of E011, checked here against the Haar-state variance
of the recorded energies).

Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python autoresearch/reports/E027_theorist_predict.py
Outputs: autoresearch/reports/E027_theorist_numbers.json, autoresearch/figures/E027_uniform_cooling_vs_tilt.png
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "autoresearch", "reports"))
import E011_theorist_predict as P11  # noqa: E402  (geometry loader, spin table S (65536, 16))
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

RES = os.path.join(REPO, "results")
WS, WCS, SEEDS, N = [0, 5, 10], [3.0, 4.0, 5.0], list(range(309, 319)), 16
OMC = {3.0: "2.121", 5.0: "3.536"}
TERMS = ["P1 onsite energy", "P1-P1 ZZ", "P1-P1 flip-flop"]
FREQS = [-5.0, -4.0, -3.0, 3.0, 4.0, 5.0]
HALF = 0.10                                         # band half width (MHz), as in the D1 first look
EDGES = np.arange(0.5, 7.01, 0.5)                   # coarse bands for beta_eff(omega)
N_BOOT = 400
rng = np.random.default_rng(27)


def variances(seed: int, W: float) -> dict:
    """Infinite-temperature variances of the bath Hamiltonian terms (MHz^2), total and inside S_z sectors."""
    g = P11.geometry(seed)
    S = P11.S.astype(float)                                           # (65536, 16)
    wi = np.random.default_rng(seed=seed).uniform(-W, W, size=N) if W > 0 else np.zeros(N)
    iu = np.triu_indices(N, 1)
    d_on = S @ (wi / 2)                                               # (65536,)
    d_zz = 0.25 * np.einsum("ki,ij,kj->k", S, np.triu(g["Jzz"], 1), S)
    m = S.sum(1)
    v_sec = 0.0
    for mm in np.unique(m):
        x = (d_on + d_zz)[m == mm]
        v_sec += x.size / S.shape[0] * x.var()
    a = g["J0"] / 4
    da2 = (a[:, None] - a[None, :]) ** 2
    return dict(V_on=float((wi ** 2).sum() / 4), V_zz=float((g["Jzz"][iu] ** 2).sum() / 16),
                V_ff=float((g["Jpm"][iu] ** 2).sum() / 2), V_diag_sec=float(v_sec),
                B2=float((a ** 2).sum()),                              # <B^2> at infinite temperature
                TrB2H=float(2 * (np.outer(a, a) * g["Jzz"] / 4)[iu].sum()),   # Tr(B^2 H)/D, sets the even term
                M2=float(2 * (da2 * g["Jpm"] ** 2)[iu].sum()))         # second moment of S_0, sum rule


def read_dir(d: str, snaps: list[int], e_idx: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """tau (n_tau,), C (10, 50, len(snaps), n_tau) conjugated as in the D1 script, E (10, 50, 3 terms) at e_idx."""
    C, E, tau = {}, {}, None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, i = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            C[r, i] = h["autocorr/default/C"][()][snaps]
            E[r, i] = [h[t][()][e_idx] if t in h else 0.0 for t in TERMS]     # W = 0 has no onsite dataset
            tau = h["autocorr/tprime"][()]
    inits = sorted({k[1] for k in C})
    assert len(C) == 500 and sorted({k[0] for k in C}) == SEEDS, d
    return (tau, np.conj(np.array([[C[r, i] for i in inits] for r in SEEDS])),
            np.array([[E[r, i] for i in inits] for r in SEEDS]))


def spectra(C: np.ndarray, tau: np.ndarray, om: np.ndarray) -> np.ndarray:
    dt = np.full(len(tau), tau[1] - tau[0]); dt[[0, -1]] /= 2
    w = dt * np.cos(np.pi * tau / (2 * tau[-1])) ** 2
    return 2 * (C @ (np.exp(1j * np.outer(tau, om)) * w[:, None])).real


def bands(S: np.ndarray, om: np.ndarray) -> np.ndarray:
    """(..., n_om) -> (..., 6 + 2 * n_coarse): narrow bands at FREQS, then coarse bands at -|w| and +|w|."""
    out = [S[..., (om >= c - HALF - 1e-9) & (om <= c + HALF + 1e-9)].sum(-1) for c in FREQS]
    for sgn in (-1, 1):
        for lo, hi in zip(EDGES[:-1], EDGES[1:]):
            out.append(S[..., (sgn * om >= lo - 1e-9) & (sgn * om < hi - 1e-9)].sum(-1))
    return np.stack(out, -1)


def ratio_of_means(b0: np.ndarray, b1: np.ndarray) -> np.ndarray:
    """b0, b1 (10, 50, nb) -> disorder-averaged ratio (nb,), as Ravg in F8_D1_numbers.json."""
    return b1.mean((0, 1)) / b0.mean((0, 1))


def boot(b0: np.ndarray, b1: np.ndarray, fn) -> np.ndarray:
    """Paired bootstrap over the initial states, independently per realization. Returns the std of fn."""
    vals = []
    k = np.arange(10)[:, None]
    for _ in range(N_BOOT):
        ix = rng.integers(0, 50, (10, 50))
        vals.append(fn(b0[k, ix], b1[k, ix]))
    return np.std(vals, 0)


def main() -> None:
    om = np.round(np.arange(-8.0, 8.0 + 0.0025, 0.005), 6)
    nc = EDGES.size - 1
    wmid = 0.5 * (EDGES[1:] + EDGES[:-1])
    out: dict = {"freqs": FREQS, "coarse_centres": wmid.tolist()}
    fig_data, seed_data = {}, {}
    haar_check = {t: [] for t in TERMS}
    for W in WS:
        var = [variances(s, W) for s in SEEDS]
        V = np.array([v["V_diag_sec"] + v["V_ff"] for v in var])                       # (10,)
        V_tot = np.array([v["V_on"] + v["V_zz"] + v["V_ff"] for v in var])
        tau, Cd, E0 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1], 0)
        _, _, E4 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0], -1)
        Sd = spectra(Cd, tau, om)
        b0 = bands(Sd[:, :, 0], om)                                                    # (10, 50, nb)
        B1, E1 = {4.0: bands(Sd[:, :, 1], om)}, {4.0: E4}
        for wc in (3.0, 5.0):
            _, C1, E1[wc] = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{OMC[wc]}_s1"), [0], 0)
            B1[wc] = bands(spectra(C1, tau, om)[:, :, 0], om)
        # loader check: variance over Haar bath states of each recorded term = Tr(H_term^2)/D / (2^16 + 1)
        for t, key in zip(range(3), ("V_on", "V_zz", "V_ff")):
            for k in range(10):
                if var[k][key] > 0:
                    haar_check[TERMS[t]].append(E0[k, :, t].var(ddof=1) * (2 ** 16 + 1) / var[k][key])
        s0w = b0.mean(1)                                                               # (10, nb) per-seed S_0 bands
        for wc in WCS:
            dE = (E1[wc] - E0)                                                         # (10, 50, 3)
            dEb = dE.sum(2)
            beta_E = -dEb.mean(1) / V                                                  # (10,)
            beta_E_err = dEb.std(1, ddof=1) / np.sqrt(50) / V
            beta_ff = -dE[:, :, 2].mean(1) / np.array([v["V_ff"] for v in var])
            beta_diag = -dE[:, :, :2].sum(2).mean(1) / np.array([v["V_diag_sec"] for v in var])
            # predicted disorder-averaged ratio at the six frequencies, weighted as the measured ratio of means
            fr = np.array(FREQS)
            pred = {}
            for name, b in (("E", beta_E), ("ff", beta_ff)):
                pred[name] = (s0w[:, :6] * (1 + 0.5 * b[:, None] * fr[None, :])).sum(0) / s0w[:, :6].sum(0)
            pred_err = np.abs((s0w[:, :6] * 0.5 * beta_E_err[:, None] * fr[None, :])).sum(0) / s0w[:, :6].sum(0)
            meas = ratio_of_means(b0, B1[wc])
            meas_err = boot(b0, B1[wc], ratio_of_means)
            # effective inverse temperature from the odd part, coarse bands: ln[R(+w)/R(-w)] / w
            def beff(x0, x1):
                r = ratio_of_means(x0, x1)
                return np.log(r[6 + nc:] / r[6:6 + nc]) / wmid
            be, be_err = beff(b0, B1[wc]), boot(b0, B1[wc], beff)
            # same at the three narrow bands
            def bnar(x0, x1):
                r = ratio_of_means(x0, x1)
                return np.array([np.log(r[5 - j] / r[j]) / (-FREQS[j]) for j in (2, 1, 0)])   # at 3, 4, 5
            bn, bn_err = bnar(b0, B1[wc]), boot(b0, B1[wc], bnar)
            # per seed: odd part at the cooled frequency and at the two others
            rk = B1[wc].mean(1) / b0.mean(1)                                           # (10, nb)
            odd_k = np.array([(rk[:, 5 - j] - rk[:, j]) / (-FREQS[j]) for j in (2, 1, 0)]).T   # (10, 3) beta-like
            beta_bar = float((beta_E * V).sum() / V.sum())
            out[f"W{W}_wc{wc}"] = dict(
                dE_bath_mean=float(dEb.mean()), dE_terms_mean=dE.mean((0, 1)).tolist(),
                dE_bath_per_seed=dEb.mean(1).tolist(), V_sector=V.tolist(), V_total=V_tot.tolist(),
                V_ff=[v["V_ff"] for v in var], beta_E=beta_E.tolist(), beta_E_err=beta_E_err.tolist(),
                beta_ff=beta_ff.tolist(), beta_diag=beta_diag.tolist(), beta_E_pooled=beta_bar,
                R_measured=meas[:6].tolist(), R_measured_err=meas_err[:6].tolist(),
                R_pred_betaE=pred["E"].tolist(), R_pred_betaE_err=pred_err.tolist(), R_pred_betaff=pred["ff"].tolist(),
                beta_eff_coarse=be.tolist(), beta_eff_coarse_err=be_err.tolist(),
                beta_eff_at_3_4_5=bn.tolist(), beta_eff_at_3_4_5_err=bn_err.tolist(),
                beta_like_per_seed_at_3_4_5=odd_k.tolist(),
                even_term_first_order=[-float(b) * v["TrB2H"] / v["B2"] for b, v in zip(beta_E, var)])
            fig_data[W, wc] = (meas[:6], meas_err[:6], pred["E"], pred["ff"], be, be_err, beta_E, beta_ff, V)
            print(f"W={W:<2} wc={wc}: dE_bath={dEb.mean():+.3f} (on {dE.mean((0,1))[0]:+.3f} zz {dE.mean((0,1))[1]:+.3f} "
                  f"ff {dE.mean((0,1))[2]:+.3f}) MHz | V median {np.median(V):.1f} | beta_E median {np.median(beta_E):.4f} "
                  f"pooled {beta_bar:.4f} | beta_ff median {np.median(beta_ff):.4f} | beta_eff at 3,4,5: "
                  + " ".join(f"{x:.3f}±{e:.3f}" for x, e in zip(bn, bn_err)))
            print("      R meas  " + " ".join(f"{x:.3f}±{e:.3f}" for x, e in zip(meas[:6], meas_err[:6])))
            print("      R pred  " + " ".join(f"{x:.3f}" for x in pred["E"]) + "   (beta_ff: "
                  + " ".join(f"{x:.3f}" for x in pred["ff"]) + ")")
        # per seed: odd part D(wc, c) = [R(+c) - R(-c)] / c for cooling at wc read at c = 3, 4, 5; the off-diagonal
        # entries (same seed, same window, other cooling frequency) are the control. Paired bootstrap over inits.
        def odd_matrix(x0: np.ndarray, x1: dict) -> np.ndarray:
            r = np.stack([x1[wc].mean(-2) / x0.mean(-2) for wc in WCS], -2)            # (..., 3 wc, nb)
            return np.stack([(r[..., 5 - j] - r[..., j]) / (-FREQS[j]) for j in (2, 1, 0)], -1)   # (..., 3 wc, 3 c)
        D = odd_matrix(b0, B1)                                                         # (10, 3, 3)
        ix = rng.integers(0, 50, (N_BOOT, 10, 50))
        kk = np.arange(10)[None, :, None]
        Db = odd_matrix(b0[kk, ix], {wc: B1[wc][kk, ix] for wc in WCS})                # (N_BOOT, 10, 3, 3)
        eye = np.eye(3, dtype=bool)
        contrast = lambda d: d[..., eye].mean(-1) - d[..., ~eye].mean(-1)              # on minus off resonance
        X, Xe = contrast(D), contrast(Db).std(0)
        out[f"W{W}_per_seed"] = dict(odd_matrix=D.tolist(), odd_matrix_err=Db.std(0).tolist(),
                                     on_res=D[:, eye].mean(1).tolist(), off_res=D[:, ~eye].mean(1).tolist(),
                                     off_res_err=Db[..., ~eye].mean(-1).std(0).tolist(),
                                     contrast=X.tolist(), contrast_err=Xe.tolist())
        seed_data[W] = (D, Db.std(0))
        print(f"W={W:<2} per seed, on-resonance / off-resonance odd part (1/MHz), contrast z:")
        for k, s in enumerate(SEEDS):
            print(f"      r{s}: on {D[k][eye].mean():+.3f}  off {D[k][~eye].mean():+.3f} ± "
                  f"{Db[:, k][..., ~eye].mean(-1).std():.3f}  z = {X[k] / Xe[k]:+.1f}   beta_E {np.mean([out[f'W{W}_wc{wc}']['beta_E'][k] for wc in WCS]):.4f}")
    # correlate of the broad (off-resonance) tilt: static tilt strength of the NV, <sin^2 theta> at w_c = 4.0
    s2 = []
    for s_ in SEEDS:
        b = P11.S.astype(float) @ (P11.geometry(s_)["J0"] / 4)
        s2.append(float((4 * b ** 2 / (16.0 + 4 * b ** 2)).mean()))
    rank = lambda v: np.argsort(np.argsort(v))
    out["sin2theta_wc4"] = s2
    out["J0_max_abs"] = [float(np.abs(P11.geometry(s_)["J0"]).max()) for s_ in SEEDS]
    for W in WS:
        off = np.array(out[f"W{W}_per_seed"]["off_res"])
        bE = np.mean([out[f"W{W}_wc{wc}"]["beta_E"] for wc in WCS], 0)
        out[f"W{W}_per_seed"]["spearman_off_vs_sin2theta"] = float(np.corrcoef(rank(off), rank(s2))[0, 1])
        out[f"W{W}_per_seed"]["spearman_off_vs_J0max"] = float(np.corrcoef(rank(off), rank(out["J0_max_abs"]))[0, 1])
        out[f"W{W}_per_seed"]["spearman_off_vs_betaE"] = float(np.corrcoef(rank(off), rank(bE))[0, 1])
        out[f"W{W}_per_seed"]["beta_E_mean_over_wc"] = bE.tolist()
        print(f"W={W}: spearman(off-resonance tilt, <sin^2 theta>) {out[f'W{W}_per_seed']['spearman_off_vs_sin2theta']:+.2f}, "
              f"(|J0|max) {out[f'W{W}_per_seed']['spearman_off_vs_J0max']:+.2f}, (beta_E) {out[f'W{W}_per_seed']['spearman_off_vs_betaE']:+.2f}")
        for wc in WCS:
            x = out[f"W{W}_wc{wc}"]; m, pr = np.array(x["R_measured"]), np.array(x["R_pred_betaE"])
            print(f"   wc={wc}: measured/predicted odd part at 3, 4, 5: "
                  + " ".join(f"{(m[5 - j] - m[j]) / (pr[5 - j] - pr[j]):.1f}" for j in (2, 1, 0))
                  + "   even part measured at 3, 4, 5: " + " ".join(f"{(m[5 - j] + m[j]) / 2 - 1:+.3f}" for j in (2, 1, 0)))
    print("sin2theta", [f"{v:.2f}" for v in s2], "J0max", [f"{v:.1f}" for v in out["J0_max_abs"]])
    out["haar_variance_check"] = {t: [float(np.mean(v)), float(np.std(v) / np.sqrt(len(v)))] for t, v in haar_check.items() if v}
    print("loader check, Haar variance / Tr(H_term^2): ", out["haar_variance_check"])
    with open(os.path.join(REPO, "autoresearch", "reports", "E027_theorist_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    use_style()
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    fig, axes = plt.subplots(3, 3, figsize=(9.5, 7.6), sharey="row", squeeze=False)
    fr = np.array(FREQS)
    for c, W in enumerate(WS):
        ax = axes[0, c]
        ax.axhline(1, **GUIDE)
        for wc in WCS:
            meas, err, pE, pff, be, be_err, bE, bff, V = fig_data[W, wc]
            off = (wc - 4.0) * 0.12
            ax.errorbar(fr + off, meas, yerr=err, fmt="o", ms=5, color=col[wc], mec=edge(col[wc]), mew=0.6,
                        elinewidth=0.8, label=rf"$\sqrt{{2}}\Omega_c$ = {wc:.1f} MHz", zorder=3)
            for half in (fr < 0, fr > 0):
                ax.plot(fr[half] + off, pE[half], "-", lw=1.0, color=col[wc], zorder=2)
        ax.set_title(f"$W$ = {W}")
        ax.set_xlabel(r"$\omega$ (MHz)")
        ax.set_ylim(0.78, 1.22)
        ax = axes[1, c]
        ax.axhline(0, **GUIDE)
        for wc in WCS:
            meas, err, pE, pff, be, be_err, bE, bff, V = fig_data[W, wc]
            ax.errorbar(wmid + (wc - 4.0) * 0.06, be, yerr=be_err, fmt="o", ms=4.5, color=col[wc], mec=edge(col[wc]),
                        mew=0.6, elinewidth=0.8, zorder=3)
            ax.axhline(float((bE * V).sum() / V.sum()), color=col[wc], lw=1.0, zorder=2)
            ax.axvline(wc, color=col[wc], lw=0.6, ls=":", zorder=1)
        ax.set_xlabel(r"$|\omega|$ (MHz)")
        ax.set_ylim(-0.02, 0.09)
        ax = axes[2, c]                                    # per seed: cooled window (colour) against the other windows (grey)
        ax.axhline(0, **GUIDE)
        D, De = seed_data[W]
        x = np.arange(10)
        for a_, wc in enumerate(WCS):
            for b_ in range(3):
                if a_ != b_:
                    ax.plot(x + (a_ - 1) * 0.2, D[:, a_, b_], "o", ms=3, color=GRAY, mec="none", alpha=0.8, zorder=2,
                            label="other windows" if (a_, b_) == (0, 1) else None)
            ax.errorbar(x + (a_ - 1) * 0.2, D[:, a_, a_], yerr=De[:, a_, a_], fmt="o", ms=4.5, color=col[wc],
                        mec=edge(col[wc]), mew=0.6, elinewidth=0.8, zorder=3)
        ax.set_xticks(x)
        ax.set_xticklabels([str(s) for s in SEEDS], rotation=90, fontsize=7)
        ax.set_xlabel("realization")
        ax.set_ylim(-0.07, 0.26)
    axes[0, 0].set_ylabel(r"$\langle S_1\rangle / \langle S_0\rangle$")
    axes[1, 0].set_ylabel(r"$\beta_{\mathrm{eff}}(\omega)$ (MHz$^{-1}$)")
    axes[2, 0].set_ylabel(r"odd part / $\omega$ (MHz$^{-1}$)")
    axes[0, 0].legend(loc="upper left", fontsize=6.5)
    axes[2, 0].legend(loc="upper right", fontsize=6.5)
    fig.suptitle("One cooling cycle, points measured, lines uniform cooling")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "E027_uniform_cooling_vs_tilt.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
