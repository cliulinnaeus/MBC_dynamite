#!/usr/bin/env python3
"""Autoresearch E058: band-summed on-off test in the tilted seeds (the Theorist's E056 test A) on the D2 spectra.

Committed before its first run. Everything below is fixed here; any later change is listed in the report
autoresearch/reports/E058_dynamite.md.

Data (read only): as scripts/ar_E038_d2_on_off.py.
    S0          December results/nv_field_autocorr_L17_W{W}_Omega2.828_n1, snapshot 0 (Haar)
    S1, 4.0     same files, snapshot 1
    S1, other   results/nv_field_autocorr_L17_W{W}_Oc{label}_s1 (D1 and D2)
    W = 0, 5, 10; r309-318; i14-63; conjugated C, Hann window, T = 200 us; omega grid step 0.005 MHz.

Statistic: E038's, with the window replaced by a band.
    R(+-B)   = band sum of <S1>_init / band sum of <S0>_init over omega in +-[lo, hi]
    beta     = ln[R(+B) / R(-B)] / w_B, w_B = (lo + hi) / 2
    D(B; c)  = beta(B; c) - 1/2 [beta(B; c1) + beta(B; c2)], (c1, c2) = E038's off runs of c (unchanged)
    err      = std over 2000 bootstrap resamples of the 50 initial states (rng 38, as E038), paired across runs
On bands (E056 test A): run c = 2.0 -> [2.4, 3.9]; 4.5 -> [4.9, 5.9]; 6.0 -> [6.3, 7.2]; 8.0 -> [8.3, 9.0] MHz.
Null bands, per seed and run c, all evaluated with the off runs of c:
    (a) the on band of c shifted up by its own width: 2.0 -> [3.9, 5.4]; 4.5 -> [5.9, 6.9]; 6.0 -> [7.2, 8.1];
        8.0 -> [9.0, 9.7];
    (b) the on bands of the other three cooling frequencies, evaluated on run c;
    dropped where a slice can sit for that run: a null band that contains the omega_c of one of c's off runs, or
    that is the on band of one of c's off runs. This leaves 2.0: (a), 4.5, 6.0, 8.0 bands; 4.5: (a), 2.0, 6.0,
    8.0 bands; 6.0: 2.0 band; 8.0: (a), 2.0 band. 11 null values per seed and W.
Measurable (E038's rule on the band): S0 weight in the band >= 0.005 % of the seed's total S0 (band sum over
    [-25, 25] MHz, init-averaged December S0) at both +B and -B, err <= 0.05 MHz^-1, D finite. Same for nulls.
Pass rule: z = D / sqrt(err^2 + rms_null^2) > 3, rms_null = rms of that seed's measurable null D at that W.
Prediction (E056 test A, on file): in 311 and 314 at W = 10, D > 0 in at least 6 of the 8 values (three
    quarters of the measurable ones if a band has no weight); "zero" in the same bands of 313 and 316, read here
    as |z| <= 3. Wrong if half or fewer of the measurable 311 + 314 values are positive.
Contrast, not part of the rule: 309, 310, 312, 315, 317 through the same bands; all W.
Secondary, not part of the rule, fixed here: the on bands of 2.0 and 4.5 contain the cooling frequency of one of
    their E038 off runs (3.0 in [2.4, 3.9]; 5.0 in [4.9, 5.9]). D is also given with that off run dropped
    (2.0 -> off 1.0 only; 4.5 -> off 4.0 only).

Outputs: autoresearch/reports/E058_numbers.json, autoresearch/figures/E058_band_on_off.png, table on stdout.
Run: OMP_NUM_THREADS=4 env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E058_band_on_off.py
"""

import json
import math
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from plot_style import GRAY, GUIDE, edge, sequential, use_style  # noqa: E402
from sweep_D1_first_look import read_dir, spectra  # noqa: E402

RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
TILT = [311, 314, 313, 316]
WEAK = [309, 310, 312, 315, 317]
LABEL = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.5: "3.182", 5.0: "3.536", 6.0: "4.243", 8.0: "5.657"}
RUNS = [2.0, 4.5, 6.0, 8.0]
OFF = {1.0: (2.0, 3.0), 2.0: (1.0, 3.0), 3.5: (3.0, 4.0), 4.5: (4.0, 5.0), 6.0: (5.0, 8.0), 8.0: (5.0, 6.0)}
OFF2 = {2.0: (1.0,), 4.5: (4.0,), 6.0: (5.0, 8.0), 8.0: (5.0, 6.0)}       # secondary
BAND = {2.0: (2.4, 3.9), 4.5: (4.9, 5.9), 6.0: (6.3, 7.2), 8.0: (8.3, 9.0)}
SHIFT = {c: (hi, 2 * hi - lo) for c, (lo, hi) in BAND.items()}
CUT = 3.0
WEIGHT_MIN = 0.005e-2
ERR_MAX = 0.05
N_BOOT = 2000
STEP = 0.005


def null_bands(c: float) -> list[tuple[str, tuple[float, float]]]:
    """Null bands of run c after the drop rule; list of (name, (lo, hi))."""
    cand = [("shift", SHIFT[c])] + [(f"band{b:g}", BAND[b]) for b in RUNS if b != c]
    keep = []
    for name, (lo, hi) in cand:
        if any(lo <= o <= hi for o in OFF[c]):
            continue
        if any(o in BAND and BAND[o] == (lo, hi) for o in OFF[c]):
            continue
        keep.append((name, (lo, hi)))
    return keep


def bsum(S: np.ndarray, om: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """S (10, 50, n_om) -> per-init band sum over [lo, hi] (10, 50)."""
    m = (om >= lo - 1e-9) & (om <= hi + 1e-9)
    return S[..., m].sum(-1)


def main() -> None:
    pos = np.round(np.arange(2.3, 9.8 + STEP / 2, STEP), 4)
    om = np.concatenate([-pos[::-1], pos])
    om_full = np.round(np.arange(-25.0, 25.0 + STEP / 2, STEP), 4)
    rng = np.random.default_rng(38)
    idx = np.vstack([np.arange(50), rng.integers(0, 50, (N_BOOT, 50))])       # row 0 = identity
    bands = sorted({BAND[c] for c in RUNS} | {SHIFT[c] for c in RUNS})
    NB = {c: null_bands(c) for c in RUNS}
    out = {"settings": {"band": {f"{c:g}": BAND[c] for c in RUNS}, "null": {f"{c:g}": NB[c] for c in RUNS},
                        "off": {f"{c:g}": OFF[c] for c in RUNS}, "off_secondary": {f"{c:g}": OFF2[c] for c in RUNS},
                        "cut": CUT, "weight_min": WEIGHT_MIN, "err_max": ERR_MAX, "n_boot": N_BOOT}}
    print("null bands:", {c: [n for n, _ in NB[c]] for c in RUNS})
    for W in WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        Sd = spectra(Cd, tau, om)
        S = {"S0": Sd[:, :, 0], 4.0: Sd[:, :, 1]}
        tot = spectra(Cd[:, :, 0].mean(1), tau, om_full).sum(-1)                  # (10,)
        for c, lab in LABEL.items():
            t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{lab}_s1"), [0])
            assert np.array_equal(tau, t2)
            S[c] = spectra(C1, tau, om)[:, :, 0]
        needed = sorted(set(RUNS) | {x for c in RUNS for x in OFF[c]})
        b0 = {(B, s): bsum(S["S0"], om, *(sorted((s * B[0], s * B[1])))) for B in bands for s in (-1, 1)}
        beta = {}                                                               # (c, B) -> (n_res, 10)
        for c in needed:
            for B in bands:
                b1 = {s: bsum(S[c], om, *(sorted((s * B[0], s * B[1])))) for s in (-1, 1)}
                R = {s: b1[s][:, idx].mean(-1) / b0[B, s][:, idx].mean(-1) for s in (-1, 1)}   # (10, n_res)
                with np.errstate(invalid="ignore", divide="ignore"):
                    beta[c, B] = (np.log(R[1] / R[-1]) / (0.5 * (B[0] + B[1]))).T
        wt = {B: np.minimum(b0[B, 1].mean(-1), b0[B, -1].mean(-1)) / tot for B in bands}  # (10,)

        def dval(c: float, B: tuple, off: tuple, k: int) -> tuple[float, float, bool]:
            D = beta[c, B][:, k] - np.mean([beta[o, B][:, k] for o in off], 0)
            e = float(np.nanstd(D[1:]))
            meas = bool(wt[B][k] >= WEIGHT_MIN and np.isfinite(e) and e <= ERR_MAX and np.isfinite(D[0]))
            return float(D[0]), e, meas

        Wres = {"total_S0": tot.tolist(), "seeds": {}}
        for k, r in enumerate(SEEDS):
            q = {"on": {}, "null": {}}
            for c in RUNS:
                for name, B in NB[c]:
                    D, e, m = dval(c, B, OFF[c], k)
                    q["null"][f"{name}@{c:g}"] = {"D": D, "err": e, "measurable": m, "weight": float(wt[B][k])}
            nd = np.array([v["D"] for v in q["null"].values() if v["measurable"]])
            rms = float(np.sqrt(np.mean(nd ** 2))) if nd.size else float("nan")
            q["rms_null"], q["n_null"] = rms, int(nd.size)
            for v in q["null"].values():
                v["z"] = v["D"] / math.sqrt(v["err"] ** 2 + rms ** 2)
            for c in RUNS:
                D, e, m = dval(c, BAND[c], OFF[c], k)
                D2_, e2, _ = dval(c, BAND[c], OFF2[c], k)
                q["on"][f"{c:g}"] = {"D": D, "err": e, "measurable": m, "weight": float(wt[BAND[c]][k]),
                                     "z": D / math.sqrt(e ** 2 + rms ** 2), "D_secondary": D2_, "err_secondary": e2,
                                     "z_secondary": D2_ / math.sqrt(e2 ** 2 + rms ** 2)}
            Wres["seeds"][str(r)] = q
        out[f"W{W}"] = Wres

        print(f"\nW = {W}")
        print("   seed |" + "|".join(f"  {c:g} [{BAND[c][0]}, {BAND[c][1]}]: D ± err (z) | sec D (z)  " for c in RUNS)
              + "| rms_null (n) | n pos | n pass")
        for r in TILT + WEAK:
            q = Wres["seeds"][str(r)]
            cells, npos, npass, nm = [], 0, 0, 0
            for c in RUNS:
                o = q["on"][f"{c:g}"]
                if not o["measurable"]:
                    cells.append(f" unmeas. (wt {100 * o['weight']:.4f} %)".ljust(42))
                    continue
                nm += 1
                npos += o["D"] > 0
                npass += o["z"] > CUT
                cells.append(f" {o['D']:+.3f} ± {o['err']:.3f} ({o['z']:+5.1f}) | {o['D_secondary']:+.3f} "
                             f"({o['z_secondary']:+5.1f})")
            print(f"   r{r} |" + "|".join(cells) + f"| {q['rms_null']:.3f} ({q['n_null']}) | {npos}/{nm} | {npass}/{nm}")
        print("   null z beyond +-3 (all seeds): "
              + f"{sum(abs(v['z']) > CUT for q in Wres['seeds'].values() for v in q['null'].values() if v['measurable'])}"
              + f" of {sum(v['measurable'] for q in Wres['seeds'].values() for v in q['null'].values())}")

    # verdict lines (W = 10)
    W10 = out["W10"]["seeds"]
    vals = [W10[str(r)]["on"][f"{c:g}"] for r in (311, 314) for c in RUNS]
    meas = [v for v in vals if v["measurable"]]
    npos = sum(v["D"] > 0 for v in meas)
    zero = {r: sum(abs(W10[str(r)]["on"][f"{c:g}"]["z"]) <= CUT for c in RUNS if W10[str(r)]["on"][f"{c:g}"]["measurable"])
            for r in (313, 316)}
    nm = {r: sum(W10[str(r)]["on"][f"{c:g}"]["measurable"] for c in RUNS) for r in (313, 316)}
    need = max(6 if len(meas) == 8 else math.ceil(0.75 * len(meas)), 1)
    v = ("holds" if npos >= need else ("wrong" if npos <= len(meas) / 2 else "between"))
    out["verdict"] = {"n_meas_311_314": len(meas), "n_pos": int(npos), "need": need, "zero_313_316": zero,
                      "n_meas_313_316": nm, "verdict": v}
    print(f"\nW = 10 verdict: 311 + 314 positive {npos} of {len(meas)} measurable (need {need}; wrong if <= "
          f"{len(meas) / 2:g}) -> {v}; |z| <= 3 in 313: {zero[313]}/{nm[313]}, 316: {zero[316]}/{nm[316]}")
    with open(os.path.join(REP, "E058_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # figure: rows W; x = seeds (tilted four, then the weak five); four colours = cooling runs; grey dots: nulls
    use_style()
    from matplotlib.lines import Line2D
    cols = dict(zip(RUNS, sequential(len(RUNS))))
    order = TILT + WEAK
    fig, axes = plt.subplots(3, 1, figsize=(9.0, 7.6), sharex=True, squeeze=False)
    for ax, W in zip(axes[:, 0], WS):
        ax.axhline(0, **GUIDE)
        ax.axvline(3.5, color="0.7", lw=0.6, zorder=0)
        for i, r in enumerate(order):
            q = out[f"W{W}"]["seeds"][str(r)]
            nd = [v["D"] for v in q["null"].values() if v["measurable"]]
            ax.plot(i + np.linspace(-0.3, 0.3, len(nd)), nd, "o", ms=3, color=GRAY, alpha=0.6, mew=0, zorder=1)
            for j, c in enumerate(RUNS):
                o = q["on"][f"{c:g}"]
                x = i + (j - 1.5) * 0.15
                if not o["measurable"]:
                    ax.plot(x, 0, "x", ms=4, color=cols[c], mew=0.9, zorder=3)
                    continue
                ax.errorbar(x, o["D"], yerr=math.sqrt(o["err"] ** 2 + q["rms_null"] ** 2), fmt="none",
                            ecolor=cols[c], elinewidth=0.8, zorder=2)
                filled = o["z"] > CUT
                ax.plot(x, o["D"], "o", ms=5, color=cols[c] if filled else "white",
                        mec=edge(cols[c]) if filled else cols[c], mew=0.8, zorder=3)
        ax.text(1.01, 0.5, f"$W$ = {W}", transform=ax.transAxes, rotation=270, va="center", ha="left")
    hd = [Line2D([], [], ls="", marker="o", ms=5, color=cols[c], mec=edge(cols[c]),
                 label=f"{c:g} MHz: [{BAND[c][0]}, {BAND[c][1]}]") for c in RUNS]
    hd += [Line2D([], [], ls="", marker="o", ms=5, mfc="white", mec="0.3", label="open: $z$ ≤ 3"),
           Line2D([], [], ls="", marker="o", ms=3, color=GRAY, mew=0, label="null bands")]
    axes[0, 0].legend(handles=hd, loc="lower center", fontsize=7, ncols=6, bbox_to_anchor=(0.5, 1.04))
    axes[-1, 0].set_xticks(range(len(order)))
    axes[-1, 0].set_xticklabels([f"r{r}" for r in order])
    axes[-1, 0].set_xlim(-0.6, len(order) - 0.4)
    axes[1, 0].set_ylabel(r"band on − off, $D$ (MHz$^{-1}$)")
    fig.tight_layout(h_pad=1.0, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "E058_band_on_off.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
