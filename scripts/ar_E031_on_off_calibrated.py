#!/usr/bin/env python3
"""Autoresearch E031: calibrated two-sided on/off test of the odd part of S_1/S_0 at +-omega_c, per seed.

Question: how many seeds carry a feature at +-omega_c that follows the cooling frequency: 2 (E005) or 5 (E027)?

Pre-registration (this file is committed before it is first run; any later change is listed in the report)
-----------------------------------------------------------------------------------------------------------
Data (read only): December results/nv_field_autocorr_L17_W{W}_Omega2.828_n1 (snapshot 0 = Haar S_0, snapshot 1 =
S_1 after one cycle at sqrt2 Omega_c = 4.0 MHz) and D1 results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1
(S_1 after one cycle at 3.0 and 5.0 MHz). W = 0, 5, 10; r309-318; i14-63 (same initial states in all runs).
Spectra as scripts/sweep_D1_first_look.py (conjugated C, Hann window, T = 200 us), grid step 0.005 MHz.

Statistic, per seed r, cooling run c in {3.0, 4.0, 5.0}, read-out window centre w > 0:
    R(x)      = sum over band x +- H of <S_1>_init / same of <S_0>_init           (ratio of init means, H = 0.10 MHz)
    beta(w;c) = ln[R(+w) / R(-w)] / w                                           (MHz^-1; odd part, E027)
    D(w;c)    = beta(w;c) - mean of beta(w;c') over the two other runs c' != c  ("on minus off")
    err(D)    = std of D over 2000 bootstrap resamples of the 50 initial states, paired across all runs
    z         = D / err(D)
On: w = c (the window that run c cooled). 3 values per seed and W.
Null (never cooled): w in {2.0, 6.0, 7.0}, each run c in turn taken as "on". 9 values per seed and W, 90 per W.
Calibration: k_W = standard deviation of the 90 null z of that W. z_cal = z / k_W.
Cut: z_cal > 3, one-sided (the expected sign is D > 0: cooling lowers R(-omega_c) and raises R(+omega_c)).
    The null false-pass rate is the fraction of the 270 null z_cal above 3 (and below -3, for the two-sided count).
A seed "carries a feature that follows omega_c" if it passes at >= 2 of the 3 cooling frequencies (primary count);
    the count passing at all 3 is also given.
Narrow or broad, per seed: beta_on = mean of beta(c;c) over c; beta_off = mean of beta over the 15 pairs (w, c)
    with w != c (6 at w in {3, 4, 5}, 9 at w in {2, 6, 7}), bootstrap error.
    narrow      passes and beta_off <= 0.25 beta_on
    narrow + broad  passes and beta_off > 0.25 beta_on
    broad only  does not pass and beta_off > 3 bootstrap errors
    neither     otherwise
Next to it, E005 flank test at -omega_c of each run: depth = 1 - R(dip)/mean R(flanks), dip c +- 0.10, flanks
    c +- [0.30, 0.60]; err_total = bootstrap (first 400 of the resamples) (+) std over flanks 0.25/0.30/0.35 x 0.50/0.60/0.70; E005 cut z > 7.1.
Secondary (reported, not used for the count): D and z_cal with H = 0.05 and 0.15 MHz, recalibrated the same way.

Disclosure: before writing this I had read E027 (its on/off table per seed, uncalibrated) and E005 (dip z at -4.0
with flank error). The windows, cut and counting rule above were chosen without computing any on value.

Outputs: autoresearch/reports/E031_numbers.json, autoresearch/figures/C6_on_off_calibrated.png, table on stdout.
Run: OMP_NUM_THREADS=4 env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E031_on_off_calibrated.py
"""

import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402
from sweep_D1_first_look import read_dir, spectra  # noqa: E402

RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
RUNS = [3.0, 4.0, 5.0]                                   # sqrt2 Omega_c (MHz) of the cooling runs
OMC = {3.0: "2.121", 5.0: "3.536"}
ON_W, NULL_W = RUNS, [2.0, 6.0, 7.0]
H_MAIN, H_SEC = 0.10, (0.05, 0.15)
CUT, K_MIN_PASS = 3.0, 2
FL_I, FL_O = (0.25, 0.30, 0.35), (0.50, 0.60, 0.70)
E005_CUT = 7.1
N_BOOT = 2000
STEP = 0.005


def grid() -> np.ndarray:
    """Union of +-w +- 0.75 MHz for all windows, step 0.005 MHz (n_om,)."""
    pts = set()
    for w in ON_W + NULL_W:
        for s in (-1, 1):
            for x in np.arange(-0.75, 0.75 + STEP / 2, STEP):
                pts.add(round(s * w + x, 4))
    return np.array(sorted(pts))


def band_sums(S: np.ndarray, om: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """S (..., n_init, n_om) -> per-init band sum (..., n_init)."""
    m = (om >= lo - 1e-9) & (om <= hi + 1e-9)
    return S[..., m].sum(-1)


def load(W: int, om: np.ndarray) -> dict:
    """Spectra {'S0': (10, 50, n_om), 3.0/4.0/5.0: (10, 50, n_om)}."""
    tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
    Sd = spectra(Cd, tau, om)
    out = {"S0": Sd[:, :, 0], 4.0: Sd[:, :, 1]}
    for c in (3.0, 5.0):
        tau2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{OMC[c]}_s1"), [0])
        assert np.array_equal(tau, tau2)
        out[c] = spectra(C1, tau, om)[:, :, 0]
    return out


def beta_table(S: dict, om: np.ndarray, k: int, H: float, idx: np.ndarray) -> np.ndarray:
    """beta(w; c) for seed k, all windows and runs, for every init resample.

    idx (n_res, 50): init indices per resample (row 0 = identity). Returns (n_res, n_windows, n_runs)."""
    wins = ON_W + NULL_W
    b0 = {s: np.array([band_sums(S["S0"][k], om, s * w - H, s * w + H) for w in wins]) for s in (-1, 1)}  # (n_w, 50)
    out = np.empty((len(idx), len(wins), len(RUNS)))
    for j, c in enumerate(RUNS):
        b1 = {s: np.array([band_sums(S[c][k], om, s * w - H, s * w + H) for w in wins]) for s in (-1, 1)}
        R = {s: b1[s][:, idx].mean(-1) / b0[s][:, idx].mean(-1) for s in (-1, 1)}            # (n_w, n_res)
        out[:, :, j] = (np.log(R[1] / R[-1]) / np.array(wins)[:, None]).T
    return out


def on_off(beta: np.ndarray) -> np.ndarray:
    """beta (n_res, n_w, 3 runs) -> D (n_res, n_w, 3): run j as 'on' minus the mean of the other two."""
    tot = beta.sum(-1, keepdims=True)
    return beta - (tot - beta) / 2


def e005(S: dict, om: np.ndarray, k: int, c: float, idx: np.ndarray) -> dict:
    """E005 dip test at -c in run c for seed k."""
    s0, s1 = S["S0"][k], S[c][k]
    cen = -c

    def dep(sub, fi, fo):
        def R(lo, hi):
            return band_sums(s1[sub], om, lo, hi).mean() / band_sums(s0[sub], om, lo, hi).mean()
        return 1 - R(cen - 0.10, cen + 0.10) / (0.5 * (R(cen - fo, cen - fi) + R(cen + fi, cen + fo)))

    d = dep(idx[0], 0.30, 0.60)
    eb = float(np.std([dep(ix, 0.30, 0.60) for ix in idx[1:]]))
    ef = float(np.std([dep(idx[0], fi, fo) for fi in FL_I for fo in FL_O]))
    et = float(np.hypot(eb, ef))
    return {"depth": float(d), "err_boot": eb, "err_flank": ef, "err_total": et, "z": float(d / et)}


def main() -> None:
    rng = np.random.default_rng(31)
    idx = np.vstack([np.arange(50), rng.integers(0, 50, (N_BOOT, 50))])        # same resamples for every seed/run
    om = grid()
    nW = len(ON_W)
    res = {}
    for W in WS:
        S = load(W, om)
        for k, r in enumerate(SEEDS):
            q = {}
            for H in (H_MAIN,) + H_SEC:
                beta = beta_table(S, om, k, H, idx)                              # (n_res, 6, 3)
                D = on_off(beta)
                q[f"H{H:.2f}"] = {"beta": beta[0].tolist(), "beta_err": beta[1:].std(0).tolist(),
                                  "D": D[0].tolist(), "D_err": D[1:].std(0).tolist()}
                if H == H_MAIN:
                    off_mask = np.ones((len(ON_W + NULL_W), 3), bool)
                    for j in range(nW):
                        off_mask[j, j] = False
                    on = np.array([beta[:, j, j] for j in range(nW)]).mean(0)       # (n_res,)
                    off = beta[:, off_mask].mean(-1)
                    q["beta_on"], q["beta_on_err"] = float(on[0]), float(on[1:].std())
                    q["beta_off"], q["beta_off_err"] = float(off[0]), float(off[1:].std())
            q["e005"] = {f"{c:.1f}": e005(S, om, k, c, idx[:401]) for c in RUNS}
            res[f"W{W}_r{r}"] = q
        print(f"W = {W} loaded and computed", flush=True)

    # calibration per W and H
    summary = {}
    for H in (H_MAIN,) + H_SEC:
        key = f"H{H:.2f}"
        for W in WS:
            zn, zon = [], {}
            for r in SEEDS:
                q = res[f"W{W}_r{r}"][key]
                D, E = np.array(q["D"]), np.array(q["D_err"])
                zn += list((D[nW:] / E[nW:]).ravel())
                zon[r] = [D[j, j] / E[j, j] for j in range(nW)]
            zn = np.array(zn)
            n_bad = int((~np.isfinite(zn)).sum())         # fix after first run: NaN when a band ratio is <= 0
            zn = zn[np.isfinite(zn)]
            kW = float(zn.std())
            summary[f"{key}_W{W}"] = {"k": kW, "null_z": zn.tolist(),
                                      "null_pass_pos": int((zn / kW > CUT).sum()), "null_pass_neg": int((zn / kW < -CUT).sum()),
                                      "n_null": len(zn), "n_nonfinite": n_bad, "z_on": {str(r): [float(x) for x in v] for r, v in zon.items()},
                                      "z_cal_on": {str(r): [float(v / kW) for v in zon[r]] for r in SEEDS}}

    # verdict per seed (main H)
    print(f"\nMain statistic, H = {H_MAIN}; cut z_cal > {CUT} one-sided; counted if >= {K_MIN_PASS} of 3 runs pass")
    verdict = {}
    for W in WS:
        s = summary[f"H{H_MAIN:.2f}_W{W}"]
        print(f"\nW = {W}: k = {s['k']:.2f}; null z_cal > 3: {s['null_pass_pos']}/{s['n_null']}, < -3: {s['null_pass_neg']}/{s['n_null']}")
        cnt2, cnt3 = [], []
        for r in SEEDS:
            q = res[f"W{W}_r{r}"]
            zc = s["z_cal_on"][str(r)]
            npass = int(sum(z > CUT for z in zc))
            passes = npass >= K_MIN_PASS
            bo, bf, bfe = q["beta_on"], q["beta_off"], q["beta_off_err"]
            if passes:
                cls = "narrow" if bf <= 0.25 * bo else "narrow + broad"
            else:
                cls = "broad only" if bf > 3 * bfe else "neither"
            verdict[f"W{W}_r{r}"] = {"n_pass": npass, "passes": passes, "class": cls}
            if passes:
                cnt2.append(r)
            if npass == 3:
                cnt3.append(r)
            Dm = np.array(q[f"H{H_MAIN:.2f}"]["D"])
            ez = " ".join(f"{q['e005'][f'{c:.1f}']['z']:+5.1f}" for c in RUNS)
            print(f"  r{r}: D on (3/4/5) {Dm[0, 0]:+.3f} {Dm[1, 1]:+.3f} {Dm[2, 2]:+.3f}; z_cal "
                  f"{zc[0]:+5.1f} {zc[1]:+5.1f} {zc[2]:+5.1f}; beta_on {bo:.3f}, off {bf:.3f} +- {bfe:.3f}; "
                  f"{cls:<15} | E005 z at -3/-4/-5: {ez}")
        summary[f"count_W{W}"] = {"ge2": cnt2, "all3": cnt3}
        print(f"  count >= 2 of 3: {len(cnt2)} {cnt2}; all 3: {len(cnt3)} {cnt3}")
    for H in H_SEC:
        print(f"\nSecondary H = {H}: " + "; ".join(
            f"W{W} k {summary[f'H{H:.2f}_W{W}']['k']:.2f}, seeds >= 2 pass "
            f"{[r for r in SEEDS if sum(z > CUT for z in summary[f'H{H:.2f}_W{W}']['z_cal_on'][str(r)]) >= K_MIN_PASS]}"
            for W in WS))

    with open(os.path.join(REP, "E031_numbers.json"), "w") as fh:
        json.dump({"per_seed": res, "summary": summary, "verdict": verdict,
                   "settings": {"H": H_MAIN, "H_sec": H_SEC, "cut": CUT, "k_min_pass": K_MIN_PASS,
                                "null_windows": NULL_W, "n_boot": N_BOOT}}, fh, indent=1)

    # figure: one row per W, x = seed, D on for the 3 runs, error bars k_W x bootstrap error.
    # Grey: range of the 9 null D of that seed (raw); dashed: +- the largest |null D| of that W over all seeds.
    # (Figure layout changed after the first run; the statistic and the cut are not.)
    use_style()
    from matplotlib.lines import Line2D
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    fig, axes = plt.subplots(3, 1, figsize=(9.0, 7.2), sharex=True, squeeze=False)
    for ax, W in zip(axes[:, 0], WS):
        s = summary[f"H{H_MAIN:.2f}_W{W}"]
        ax.axhline(0, **GUIDE)
        mx = max(np.abs(np.array(res[f"W{W}_r{r}"][f"H{H_MAIN:.2f}"]["D"])[nW:]).max() for r in SEEDS)
        for y in (-mx, mx):
            ax.axhline(y, color="0.55", lw=0.7, ls="--", zorder=1)
        for i, r in enumerate(SEEDS):
            q = res[f"W{W}_r{r}"][f"H{H_MAIN:.2f}"]
            D, E = np.array(q["D"]), np.array(q["D_err"])
            ax.add_patch(plt.Rectangle((i - 0.38, D[nW:].min()), 0.76, np.ptp(D[nW:]), color="0.85", lw=0, zorder=0))
            for j, c in enumerate(RUNS):
                x = i + (j - 1) * 0.22
                filled = D[j, j] / E[j, j] / s["k"] > CUT
                ax.errorbar(x, D[j, j], yerr=s["k"] * E[j, j], fmt="none", ecolor=col[c], elinewidth=0.8, zorder=2)
                ax.plot(x, D[j, j], "o", ms=5.5, color=col[c] if filled else "white", mec=edge(col[c]) if filled else col[c],
                        mew=0.8, zorder=3)
        ax.text(1.01, 0.5, f"$W$ = {W}  ($k$ = {s['k']:.1f})", transform=ax.transAxes, rotation=270, va="center", ha="left")
    hd = [Line2D([], [], ls="", marker="o", ms=5.5, color=col[c], mec=edge(col[c]), label=f"cooled at {c:.1f} MHz") for c in RUNS]
    hd.append(Line2D([], [], ls="", marker="o", ms=5.5, mfc="white", mec="0.3", label="open: below the cut"))
    axes[0, 0].legend(handles=hd, loc="upper right", fontsize=7, ncols=4)
    axes[-1, 0].set_xticks(range(10))
    axes[-1, 0].set_xticklabels([f"r{r}" for r in SEEDS])
    axes[-1, 0].set_xlim(-0.5, 9.5)
    axes[1, 0].set_ylabel(r"on − off, $\Delta\beta_\mathrm{eff}$ (MHz$^{-1}$)")
    fig.suptitle("One cycle; error bars $k$ × bootstrap; grey: null windows of the seed; dashed: largest null of the row")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    out = os.path.join(FIG, "C6_on_off_calibrated.png")
    fig.savefig(out)
    print("\nwrote", out)


if __name__ == "__main__":
    main()
