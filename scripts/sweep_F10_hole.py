#!/usr/bin/env python3
"""Frequency sweep F10 step f (E011 / E013): the hole statistic at the cooling frequency, with the review items 1-4
and the null fixed in plan.md (F10 step f) before any null value was computed.

Hole statistic (fixed 2026-12-16, E005 with the centre moved): at a centre x,
    depth(x) = 1 - R(x +- 0.10) / mean[R(x - fo, x - fi), R(x + fi, x + fo)], R = band sum <S1> / band sum <S0>
    (init means), main flanks fi = 0.30, fo = 0.60 MHz.
Error (review item 1): err = bootstrap over the 50 inits (2000, paired) (+) std of depth over the 9 flank choices
    fi in {0.25, 0.30, 0.35} x fo in {0.50, 0.60, 0.70}. z = depth / err. A hole counts at z > 3.
Null (plan F10 f, fixed 2026-12-18 before computing): the same depth and error at the never-cooled centres
    +-1.5, +-2.5, +-5.5, +-7.0 MHz in each cooled spectrum. False-positive rate = fraction of null z > 3;
    k_W = std of the null z; a hole is also reported at z / k_W > 3.
    Secondary (added here, not in the plan): the same null without the centres whose flanks overlap the
    spectrum's own cooled window (|x| +- 0.7 touches omega_c +- 0.1), which the fixed null does not exclude.
Controls (item 1): each spectrum at -c' for the cooling frequencies c' it was not cooled at.
Cross-window control (item 2): disorder-averaged <S1>/<S0> (sum over seeds and inits) in the +-0.10 windows at
    +-c' of every cooling frequency c', for every cooled spectrum; and the depth of the disorder-averaged spectrum.
Mirror, two-sided (item 3): depth(+c) and the antisymmetric part A = [depth(-c) - depth(+c)] / 2 (dip at -c with a
    peak at +c gives A > depth(-c)), same error model.
Per-seed figure (item 4): hole seeds r309, r310, r312, r315, r317, three cooling frequencies overlaid.
Main set: cooling at 3.0, 4.0, 5.0 MHz (December + D1), as fixed. Secondary: all nine cooling frequencies (+ D2).

Outputs: autoresearch/reports/F10_hole_numbers.json, F10_hole_table.md, autoresearch/figures/F10_hole_seeds.png,
    F10_hole_summary.png
Run: OMP_NUM_THREADS=4 env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/sweep_F10_hole.py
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
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, sequential, use_style  # noqa: E402
from sweep_D1_first_look import read_dir, spectra  # noqa: E402

RES = os.path.join(REPO, "results")
REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
WS = [0, 5, 10]
SEEDS = list(range(309, 319))
HOLE_SEEDS = [309, 310, 312, 315, 317]
LABEL = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.5: "3.182", 5.0: "3.536", 6.0: "4.243", 8.0: "5.657"}
RUNS = [1.0, 2.0, 3.0, 3.5, 4.0, 4.5, 5.0, 6.0, 8.0]
MAIN = [3.0, 4.0, 5.0]
NULL = [1.5, 2.5, 5.5, 7.0]
H = 0.10
FI, FO = (0.25, 0.30, 0.35), (0.50, 0.60, 0.70)
N_BOOT = 2000
STEP = 0.005
CUT = 3.0


def bsums(S: np.ndarray, om: np.ndarray, x: float) -> dict:
    """Per-init band sums (..., 50) for the dip and the 9 flank pairs at centre x."""
    def b(lo, hi):
        m = (om >= lo - 1e-9) & (om <= hi + 1e-9)
        return S[..., m].sum(-1)
    out = {"dip": b(x - H, x + H)}
    for fi in FI:
        for fo in FO:
            out[fi, fo] = (b(x - fo, x - fi), b(x + fi, x + fo))
    return out


def depth_from(b0: dict, b1: dict, sel: np.ndarray, fi: float, fo: float) -> np.ndarray:
    """b0, b1 band sums (10, 50); sel (n_res, 50) init indices -> depth (n_res, 10)."""
    def R(a1, a0):
        return a1[:, sel].mean(-1) / a0[:, sel].mean(-1)              # (10, n_res)
    lo1, hi1 = b1[fi, fo]
    lo0, hi0 = b0[fi, fo]
    d = 1 - R(b1["dip"], b0["dip"]) / (0.5 * (R(lo1, lo0) + R(hi1, hi0)))
    return d.T


def measure(b0: dict, b1: dict, idx: np.ndarray) -> dict:
    """depth, err_boot, err_flank, err, z per seed (10,), and the bootstrap/flank samples for the mirror."""
    boot = depth_from(b0, b1, idx, 0.30, 0.60)                          # (n_res + 1, 10), row 0 = identity
    fl = np.array([depth_from(b0, b1, idx[:1], fi, fo)[0] for fi in FI for fo in FO])   # (9, 10)
    d = boot[0]
    eb, ef = boot[1:].std(0), fl.std(0)
    e = np.hypot(eb, ef)
    return {"depth": d, "err_boot": eb, "err_flank": ef, "err": e, "z": d / e, "boot": boot, "flank": fl}


def main() -> None:
    rng = np.random.default_rng(11)
    idx = np.vstack([np.arange(50), rng.integers(0, 50, (N_BOOT, 50))])
    om = np.round(np.arange(-9.0, 9.0 + STEP / 2, STEP), 4)
    centres = sorted({s * x for x in RUNS + NULL for s in (-1, 1)})
    res, avg, curves = {}, {}, {}
    for W in WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        Sd = spectra(Cd, tau, om)
        S0 = Sd[:, :, 0]
        S1 = {4.0: Sd[:, :, 1]}
        for c, lab in LABEL.items():
            t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{lab}_s1"), [0])
            assert np.array_equal(tau, t2)
            S1[c] = spectra(C1, tau, om)[:, :, 0]
        B0 = {x: bsums(S0, om, x) for x in centres}
        m0 = S0.mean((0, 1))
        for c in RUNS:
            B1 = {x: bsums(S1[c], om, x) for x in centres}
            for x in centres:
                q = measure(B0[x], B1[x], idx)
                res[W, c, x] = q
            # disorder average (item 2): window ratio and depth of the disorder-averaged spectrum, seed bootstrap
            m1 = S1[c].mean((0, 1))
            row = {}
            for x in centres:
                mk = (om >= x - H - 1e-9) & (om <= x + H + 1e-9)
                ratio = float(m1[mk].sum() / m0[mk].sum())
                seed_res = rng.integers(0, 10, (500, 10))
                b0s = {k: (v if k == "dip" else v) for k, v in B0[x].items()}
                d_all = 1 - (B1[x]["dip"].mean(1).sum() / B0[x]["dip"].mean(1).sum()) / (0.5 * (
                    B1[x][0.30, 0.60][0].mean(1).sum() / B0[x][0.30, 0.60][0].mean(1).sum()
                    + B1[x][0.30, 0.60][1].mean(1).sum() / B0[x][0.30, 0.60][1].mean(1).sum()))
                db = []
                for sr in seed_res:
                    def Rs(a1, a0):
                        return a1.mean(1)[sr].sum() / a0.mean(1)[sr].sum()
                    db.append(1 - Rs(B1[x]["dip"], b0s["dip"]) / (0.5 * (
                        Rs(B1[x][0.30, 0.60][0], B0[x][0.30, 0.60][0]) + Rs(B1[x][0.30, 0.60][1], B0[x][0.30, 0.60][1]))))
                row[x] = {"ratio": ratio, "depth": float(d_all), "depth_err_seeds": float(np.std(db))}
            avg[W, c] = row
            if c in MAIN:
                curves[W, c] = S1[c].mean(1) / S0.mean(1)                   # (10, n_om)
        print(f"W = {W} done", flush=True)

    # ---- tables ----
    out = {"settings": {"H": H, "FI": FI, "FO": FO, "null": NULL, "n_boot": N_BOOT, "cut": CUT}, "per_W": {}}
    L = ["# F10 step f (E011 / E013): hole statistic at the cooling frequency, review items 1–4", "",
         "depth = 1 − R(dip)/mean R(flanks) at a centre x; err = bootstrap ⊕ flank spread (item 1); z = depth/err. "
         "Null (fixed in plan.md before computing): never-cooled centres ±1.5, ±2.5, ±5.5, ±7.0 in each cooled "
         "spectrum. k_W = std of the null z.", ""]
    summ = {}
    for W in WS:
        nz, nz2 = [], []
        for c in RUNS:
            for x in [s * n for n in NULL for s in (-1, 1)]:
                z = res[W, c, x]["z"]
                nz.append(z)
                overlap = abs(abs(x) - c) < 0.7 + H
                if not overlap:
                    nz2.append(z)
        nz_main = np.concatenate([res[W, c, s * n]["z"] for c in MAIN for n in NULL for s in (-1, 1)])
        nz_all, nz_clean = np.concatenate(nz), np.concatenate(nz2)
        kW = float(nz_main.std())
        ctl = np.concatenate([res[W, c, -cp]["z"] for c in MAIN for cp in MAIN if cp != c])
        ctl_all = np.concatenate([res[W, c, -cp]["z"] for c in RUNS for cp in RUNS if cp != c])
        Wd = {"k_W": kW, "k_W_all9": float(nz_all.std()), "k_W_clean": float(nz_clean.std()),
              "null_fp_main": [int((nz_main > CUT).sum()), int(len(nz_main))],
              "null_fp_all9": [int((nz_all > CUT).sum()), int(len(nz_all))],
              "null_fp_clean": [int((nz_clean > CUT).sum()), int(len(nz_clean))],
              "ctl_fp_main": [int((ctl > CUT).sum()), int(len(ctl))], "ctl_fp_all9": [int((ctl_all > CUT).sum()), int(len(ctl_all))],
              "ctl_fp_main_cal": [int((ctl / kW > CUT).sum()), int(len(ctl))], "runs": {}}
        for c in RUNS:
            h, m = res[W, c, -c], res[W, c, c]
            A_boot = 0.5 * (h["boot"] - m["boot"])
            A_fl = 0.5 * (h["flank"] - m["flank"])
            A = A_boot[0]
            A_err = np.hypot(A_boot[1:].std(0), A_fl.std(0))
            Wd["runs"][f"{c:g}"] = {
                "hole_depth": h["depth"].tolist(), "hole_err": h["err"].tolist(), "hole_z": h["z"].tolist(),
                "hole_err_boot": h["err_boot"].tolist(), "hole_err_flank": h["err_flank"].tolist(),
                "mirror_depth": m["depth"].tolist(), "mirror_z": m["z"].tolist(),
                "A": A.tolist(), "A_err": A_err.tolist(), "A_z": (A / A_err).tolist(),
                "n_hole": int((h["z"] > CUT).sum()), "n_hole_cal": int((h["z"] / kW > CUT).sum()),
                "hole_seeds": [r for r, z in zip(SEEDS, h["z"]) if z > CUT],
                "hole_seeds_cal": [r for r, z in zip(SEEDS, h["z"]) if z / kW > CUT],
                "n_A": int((A / A_err > CUT).sum()),
                "ctl": {f"{cp:g}": {"depth": res[W, c, -cp]["depth"].tolist(), "z": res[W, c, -cp]["z"].tolist()}
                        for cp in RUNS if cp != c},
                "avg": {f"{x:+g}": v for x, v in avg[W, c].items() if abs(abs(x) - 0) > 0 and abs(x) in RUNS}}
        out["per_W"][str(W)] = Wd
        summ[W] = Wd
        L += [f"## W = {W}", "",
              f"- Null (main runs 3/4/5, {Wd['null_fp_main'][1]} values): z > 3 in {Wd['null_fp_main'][0]}; k_W = {kW:.2f}. "
              f"All nine runs: {Wd['null_fp_all9'][0]}/{Wd['null_fp_all9'][1]} (k {Wd['k_W_all9']:.2f}); without flank "
              f"overlap: {Wd['null_fp_clean'][0]}/{Wd['null_fp_clean'][1]} (k {Wd['k_W_clean']:.2f}).",
              f"- Controls (spectrum at the other −c′), main: z > 3 in {Wd['ctl_fp_main'][0]}/{Wd['ctl_fp_main'][1]}, "
              f"z/k > 3 in {Wd['ctl_fp_main_cal'][0]}; all nine: {Wd['ctl_fp_all9'][0]}/{Wd['ctl_fp_all9'][1]}.", "",
              "| Run | holes z > 3 | z/k > 3 | antisym. A z > 3 | " + " | ".join(f"r{r}" for r in SEEDS) + " |",
              "|---|---|---|---|" + "---|" * 10]
        for c in RUNS:
            q = Wd["runs"][f"{c:g}"]
            cells = []
            for k in range(10):
                z = q["hole_z"][k]
                mark = "**" if z / kW > CUT else ("*" if z > CUT else "")
                cells.append(f"{mark}{q['hole_depth'][k]:+.2f} ({z:+.1f}){mark}")
            tag = "" if c in MAIN else " (D2)"
            L.append(f"| {c:g}{tag} | {q['n_hole']} | {q['n_hole_cal']} | {q['n_A']} | " + " | ".join(cells) + " |")
        L += ["", "Cells: hole depth at −ω_c (z); * z > 3, ** z/k_W > 3.", "",
              "Mirror and antisymmetric part, main runs (depth at +ω_c; A ± err):", ""]
        for c in MAIN:
            q = Wd["runs"][f"{c:g}"]
            L.append(f"- {c:g} MHz: " + "; ".join(f"r{r} {q['mirror_depth'][k]:+.2f}, A {q['A'][k]:+.2f}±{q['A_err'][k]:.2f}"
                                                  for k, r in enumerate(SEEDS)))
        L += ["", "Cross-window control (item 2), disorder average ⟨S₁⟩/⟨S₀⟩ in the ±0.10 window at −c′ / +c′ "
              "(rows: run cooled at c; columns: window c′):", "",
              "| Run \\ window | " + " | ".join(f"{cp:g}" for cp in RUNS) + " |", "|---|" + "---|" * len(RUNS)]
        for c in RUNS:
            L.append(f"| {c:g} | " + " | ".join(
                ("**" if cp == c else "") + f"{avg[W, c][-cp]['ratio']:.2f}/{avg[W, c][cp]['ratio']:.2f}" + ("**" if cp == c else "")
                for cp in RUNS) + " |")
        L.append("")
    json.dump(out, open(os.path.join(REP, "F10_hole_numbers.json"), "w"), indent=1)
    txt = "\n".join(L)
    open(os.path.join(REP, "F10_hole_table.md"), "w").write(txt)
    print(txt)

    # ---- figures ----
    use_style()
    col = {3.0: NAVY, 4.0: CRIMSON, 5.0: SKY}
    kbox = int(round(0.05 / STEP))
    fig, axes = plt.subplots(3, 5, figsize=(15, 7.5), sharex=True, sharey=True, squeeze=False)
    for a, W in enumerate(WS):
        for b, r in enumerate(HOLE_SEEDS):
            ax = axes[a, b]
            ax.axhline(1, **GUIDE)
            k = SEEDS.index(r)
            for c in MAIN:
                y = np.convolve(curves[W, c][k], np.ones(kbox) / kbox, mode="same")
                ax.plot(om, y, lw=0.8, color=col[c], label=f"cooled at {c:.1f} MHz")
                for s in (-1, 1):
                    ax.axvline(s * c, color=col[c], lw=0.6, ls=":", zorder=1)
                z = summ[W]["runs"][f"{c:g}"]["hole_z"][k]
                ax.text(0.03, 0.95 - 0.08 * MAIN.index(c), f"{c:.0f}: z {z:+.1f}", transform=ax.transAxes,
                        fontsize=6.5, color=col[c], va="top")
            ax.set_xlim(-6.5, 6.5)
            ax.set_ylim(0.4, 1.6)
            if a == 0:
                ax.set_title(f"r{r}")
            if b == 4:
                ax.text(1.06, 0.5, f"$W$ = {W}", transform=ax.transAxes, rotation=270, va="center", ha="left")
            if a == 2:
                ax.set_xlabel(r"$\omega$ (MHz)")
        axes[a, 0].set_ylabel(r"$\langle S_1\rangle/\langle S_0\rangle$")
    axes[0, 4].legend(loc="lower right", fontsize=6.5)
    fig.suptitle("Hole seeds, one cycle at 3.0 / 4.0 / 5.0 MHz; 0.05 MHz boxcar for display; hole z at −ω$_c$")
    fig.tight_layout(h_pad=0.4, w_pad=0.3)
    fig.savefig(os.path.join(FIG, "F10_hole_seeds.png"))

    fig, axes = plt.subplots(1, 3, figsize=(10, 3.2), sharey=True, squeeze=False)
    for ax, W in zip(axes[0], WS):
        q = summ[W]["runs"]
        x = np.array(RUNS)
        ax.plot(x, [q[f"{c:g}"]["n_hole"] for c in RUNS], "-o", color=NAVY, mec=edge(NAVY), ms=5, label="hole, z > 3")
        ax.plot(x, [q[f"{c:g}"]["n_hole_cal"] for c in RUNS], "-o", color=CRIMSON, mec=edge(CRIMSON), ms=5,
                label=r"hole, $z/k_W$ > 3")
        ax.plot(x, [q[f"{c:g}"]["n_A"] for c in RUNS], "--o", color=SKY, mfc="white", ms=5, label="antisym. $A$, z > 3")
        fp = summ[W]["null_fp_main"]
        ax.axhline(10 * fp[0] / fp[1], **GUIDE)
        ax.set_title(f"$W$ = {W}  ($k_W$ = {summ[W]['k_W']:.1f})")
        ax.set_xlabel(r"$\sqrt{2}\Omega_c$ (MHz)")
        ax.set_xticks([1, 2, 3, 4, 5, 6, 8])
    axes[0, 0].set_ylabel("seeds of 10")
    axes[0, 0].legend(loc="upper right", fontsize=6.5)
    fig.suptitle("Number of seeds with a hole at −ω$_c$; dashed: expected from the null false-positive rate")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(FIG, "F10_hole_summary.png"))
    print("wrote figures")


if __name__ == "__main__":
    main()
