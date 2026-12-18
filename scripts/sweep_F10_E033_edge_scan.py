#!/usr/bin/env python3
"""Frequency sweep F10 step e (E033): blind scan of the E028 edge statistic in the D1 spectra (cooled at 3.0 and
5.0 MHz), beside the December 4.0 MHz run, for r318, r311, r314; with E028's controls.

Edge statistic (E028, unchanged): R(a, b) = band sum S1 / band sum S0 of the init-averaged spectra over [a, b];
    step(c) = 1 - R(c, c + w) / R(c - w, c) at a centre c < 0 (inside band towards -omega_c);
    err = bootstrap over the 50 inits (2000) (+) spread over w = 0.4, 0.6, 0.8 MHz; main w = 0.6; z = step / err.
    Measurable if err < 0.1.
Scan (blind, no centre assumed): c from -10.0 to -1.5 MHz in steps of 0.05 MHz for every seed, W and cooling run.
    Per seed and run: the centre of the largest z and its step. The nine other seeds' scans are the look-elsewhere
    null for the largest z over the scan.
Fixed centres (E028): -7.35 (r318), -4.63 (r311), -4.57 (r314), and E028's controls: c +- 1, +- 2 MHz for the same
    seeds; -7.35 in the nine other seeds.
Data (read only): S0 = December snapshot 0 (results/nv_field_autocorr_L17_W{W}_Omega2.828_n1); S1 = December
    snapshot 1 (4.0 MHz) and D1 results/nv_field_autocorr_L17_W{W}_Oc{2.121,3.536}_s1 (3.0, 5.0 MHz).
Outputs: autoresearch/reports/F10_E033_numbers.json, F10_E033_table.md, autoresearch/figures/F10_E033_edge_scan.png
Run: OMP_NUM_THREADS=4 env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_F10_E033_edge_scan.py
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
from ar_E028_edge_statistic import MAIN, OM, PRED, WIDTHS, spectra2d  # noqa: E402
from plot_style import CRIMSON, GUIDE, NAVY, SKY, use_style  # noqa: E402
from sweep_D1_first_look import read_dir  # noqa: E402

RES = os.path.join(REPO, "results")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
TEST = [318, 311, 314]
RUNS = [3.0, 4.0, 5.0]
OC = {3.0: "2.121", 5.0: "3.536"}
DW = OM[1] - OM[0]
SCAN = np.round(np.arange(-10.0, -1.5 + 1e-9, 0.05), 4)
N_BOOT = 2000


def steps(m0: np.ndarray, m1: np.ndarray, centres: np.ndarray, w: int) -> np.ndarray:
    """m0, m1 (..., n_om) -> step (..., n_centres) with cumulative sums; band [i, i + w] and [i - w, i]."""
    c0 = np.concatenate([np.zeros(m0.shape[:-1] + (1,)), np.cumsum(m0, -1)], -1)
    c1 = np.concatenate([np.zeros(m1.shape[:-1] + (1,)), np.cumsum(m1, -1)], -1)
    i = np.array([int(round((c - OM[0]) / DW)) for c in centres])

    def R(lo, hi):
        return (c1[..., hi + 1] - c1[..., lo]) / (c0[..., hi + 1] - c0[..., lo])
    return 1.0 - R(i, i + w) / R(i - w, i)


def stat(s0: np.ndarray, s1: np.ndarray, centres: np.ndarray, cnt: np.ndarray) -> dict:
    """s0, s1 (50, n_om) of one seed and run. Returns arrays over centres."""
    m0, m1 = s0.mean(0), s1.mean(0)
    st = steps(m0, m1, centres, MAIN)
    ew = np.std([steps(m0, m1, centres, w) for w in WIDTHS], 0)
    eb = steps(cnt @ s0 / 50, cnt @ s1 / 50, centres, MAIN).std(0)
    et = np.hypot(eb, ew)
    return {"step": st, "err": et, "z": st / et}


def main() -> None:
    rng = np.random.default_rng(33)
    cnt = rng.multinomial(50, np.full(50, 1 / 50), size=N_BOOT)
    out, curves = {}, {}
    for W in WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        Sd = spectra2d(Cd, tau)                                            # (10, 50, 2, n_om)
        S1 = {4.0: Sd[:, :, 1]}
        for c in (3.0, 5.0):
            t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{OC[c]}_s1"), [0])
            assert np.array_equal(tau, t2)
            S1[c] = spectra2d(C1, tau)[:, :, 0]
        for k, r in enumerate(SEEDS):
            s0 = Sd[k, :, 0]
            for run in RUNS:
                s1 = S1[run][k]
                q = stat(s0, s1, SCAN, cnt)
                meas = q["err"] < 0.1
                zm = np.where(meas, q["z"], -np.inf)
                j = int(np.argmax(zm))
                rec = {"scan_z": q["z"].tolist(), "scan_step": q["step"].tolist(), "scan_err": q["err"].tolist(),
                       "best_centre": float(SCAN[j]) if np.isfinite(zm[j]) else None,
                       "best_z": float(zm[j]) if np.isfinite(zm[j]) else None, "best_step": float(q["step"][j])}
                fixed = []
                if r in PRED and r in TEST:
                    c0 = -PRED[r]
                    fixed = [("test", c0)] + [(f"shift{d:+.0f}", round(c0 + d, 4)) for d in (-2.0, -1.0, 1.0, 2.0)]
                elif r != 318:
                    fixed = [("ctl735", -7.35)]
                for lab, c in fixed:
                    f = stat(s0, s1, np.array([c]), cnt)
                    rec[lab] = {"centre": c, "step": float(f["step"][0]), "err": float(f["err"][0]), "z": float(f["z"][0])}
                out[f"W{W}_r{r}_c{run}"] = rec
                curves[W, r, run] = (s1.mean(0) / s0.mean(0), q)
        print(f"W = {W} done", flush=True)
    with open(os.path.join(REPO, "autoresearch", "reports", "F10_E033_numbers.json"), "w") as fh:
        json.dump({"scan": SCAN.tolist(), "pred": {str(k): v for k, v in PRED.items()}, "results": out}, fh)

    L = ["# F10 step e (E033): E028 edge statistic in D1, blind scan", "",
         "step = 1 − R(c, c + 0.6) / R(c − 0.6, c); err = bootstrap ⊕ width spread; measurable if err < 0.1. "
         "Scan c ∈ [−10, −1.5] MHz in steps of 0.05. The 4.0 MHz run is the December run of E028.", ""]
    ctl = {}
    for run in RUNS:
        z = [v[lab]["z"] for key, v in out.items() if key.endswith(f"c{run}") for lab in v
             if (lab.startswith("shift") or lab == "ctl735") and v[lab]["err"] < 0.1]
        ctl[run] = np.array(z)
    L += ["## Controls (E028's: c ± 1, ± 2 MHz in the test seeds; −7.35 in the nine others), measurable only", "",
          "| Run | n | mean z | std z | z > 3 | max z |", "|---|---|---|---|---|---|"]
    for run in RUNS:
        z = ctl[run]
        L.append(f"| {run} MHz | {len(z)} | {z.mean():+.2f} | {z.std():.2f} | {int((z > 3).sum())} | {z.max():+.1f} |")
    L += ["", "## Look-elsewhere null: largest z over the scan in the seven non-test seeds", "",
          "| Run | W = 0 | W = 5 | W = 10 |", "|---|---|---|---|"]
    for run in RUNS:
        L.append(f"| {run} MHz | " + " | ".join(", ".join(
            f"{out[f'W{W}_r{r}_c{run}']['best_z']:.1f}" for r in SEEDS if r not in TEST) for W in WS) + " |")
    L += ["", "## Test seeds", "",
          "| Seed | W | Run | at the E028 centre: step ± err (z) | shifts ±1, ±2 (z) | scan: best centre, step, z |",
          "|---|---|---|---|---|---|"]
    for r in TEST:
        for W in WS:
            for run in RUNS:
                v = out[f"W{W}_r{r}_c{run}"]
                t = v["test"]
                sh = " ".join(f"{v[f'shift{d:+.0f}']['z']:+.1f}" for d in (-2.0, -1.0, 1.0, 2.0))
                m = "" if t["err"] < 0.1 else " (unmeasurable)"
                bc = f"{v['best_centre']:+.2f}, {v['best_step']:+.3f}, {v['best_z']:.1f}" if v["best_z"] is not None else "—"
                L.append(f"| r{r} | {W} | {run} | {t['step']:+.3f} ± {t['err']:.3f} ({t['z']:+.1f}){m} | {sh} | {bc} |")
    txt = "\n".join(L)
    open(os.path.join(REPO, "autoresearch", "reports", "F10_E033_table.md"), "w").write(txt)
    print(txt)

    # figure: rows = test seeds, columns = W; top: S1/S0, three runs; the E028 centre dotted
    use_style()
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    fig, axes = plt.subplots(6, 3, figsize=(10, 11), sharex=True, squeeze=False,
                             gridspec_kw={"height_ratios": [1.4, 1] * 3})
    k = int(round(0.05 / DW))
    for a, r in enumerate(TEST):
        for b, W in enumerate(WS):
            ax, az = axes[2 * a, b], axes[2 * a + 1, b]
            ax.axhline(1, **GUIDE)
            az.axhline(0, **GUIDE)
            for y in (-3, 3):
                az.axhline(y, color="0.6", lw=0.6, ls=":")
            for run in RUNS:
                ratio, q = curves[W, r, run]
                ax.plot(OM, np.convolve(ratio, np.ones(k) / k, mode="same"), lw=0.8, color=col[run],
                        label=f"cooled at {run:.1f} MHz")
                z = np.where(np.array(q["err"]) < 0.1, q["z"], np.nan)
                az.plot(SCAN, z, lw=0.8, color=col[run])
            for x in (ax, az):
                x.axvline(-PRED[r], color="0.3", lw=0.7, ls="--")
            ax.set_ylim(0.4, 1.4)
            ax.set_xlim(-10, -1.5)
            if a == 0:
                ax.set_title(f"$W$ = {W}")
            if b == 0:
                ax.set_ylabel(r"$\langle S_1\rangle/\langle S_0\rangle$")
                az.set_ylabel("edge $z$")
            if b == 2:
                ax.text(1.05, 0.0, f"r{r}", transform=ax.transAxes, rotation=270, va="center", ha="left")
    for b in range(3):
        axes[-1, b].set_xlabel(r"$\omega$ / centre $c$ (MHz)")
    axes[0, 0].legend(loc="lower left", fontsize=6.5)
    fig.suptitle("Edge statistic, blind scan; dashed: E028 centre (E010 prediction at 4.0 MHz)")
    fig.tight_layout(h_pad=0.4, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "F10_E033_edge_scan.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
