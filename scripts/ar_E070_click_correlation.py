"""Autoresearch E070: correlation between successive reset outcomes at L = 17.

Outcome of a reset (rebuilt as E029/E039): p = (1 + E_NV(T)/(Omega/sqrt2))/2 from the NV energy at the end of the cycle
before the reset (E_NV = (Omega/sqrt2) <sigma_x>, reset state -X has E_NV = -Omega/sqrt2, p = 0); outcome + if
default_rng(init_seed + offset).random() < p (legacy policy; the sweep and traj_conv cycle 2 use offset 0,
traj_conv cycle3_seedfix offset 30000).
P_next = (1 + E_NV(T)/(Omega/sqrt2))/2 at the end of the cycle after the reset (probability of + at the next reset).
C = mean P_next over + trajectories - mean over - trajectories; error sqrt(var+/n+ + var-/n-). Cell usable if n+ >= 3 and n- >= 3.

Data:
    sweep: results/cool1_L17_W{W}_Oc{o} (cycle 1) and results/detect_W{W}_Oc{o}_Od{o}_resetmX (cycle 2), W = 0, 5, 10,
           omega_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz, seeds 309-318, inits 14-63 (the same 50 draws in every cell).
    traj_conv: ../MBC_dynamite_gpu/results/traj_conv_cycle{1,2,3_seedfix}_W10_Omega2.828{,_initseed514}, seeds 312, 313,
           inits 14-1013.
Draw bias check: P_next regressed on the outcome and on p (the + probability of the same trajectory at that reset):
    P_next = c0 + C_adj * [outcome = +] + b * (p - mean p); C_adj is the outcome effect at fixed p.
Outputs: autoresearch/reports/E070_numbers.json, E070_table.md, autoresearch/figures/E070_click_L17.png
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import h5py
import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
RES = os.path.join(REPO, "results")
GPU = os.path.join(os.path.dirname(REPO), "MBC_dynamite_gpu", "results")
OUT_R = os.path.join(REPO, "autoresearch", "reports")
OUT_F = os.path.join(REPO, "autoresearch", "figures")

WS = [0, 5, 10]
SEEDS = list(range(309, 319))
OC = {1.0: "0.707", 2.0: "1.414", 3.0: "2.121", 3.5: "2.475", 4.5: "3.182", 5.0: "3.536", 6.0: "4.243", 8.0: "5.657"}
WEAK = [309, 310, 312, 315, 317]
MID = [311, 314]
BATH = ("P1 onsite energy", "P1-P1 ZZ", "P1-P1 flip-flop")


def read_dir(d: str, hx: float) -> dict[tuple[int, int], dict]:
    """{(seed, init): {"P": P(+X) at T, "E_NV0": ..., "bath": (E(0), E(T))}}."""
    out = {}
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(f))
        if not m:
            continue
        with h5py.File(f, "r") as h:
            t = h["times"][()]
            assert abs(t[-1] - 200.0) < 1e-6
            e = h["NV energy"][()]
            bath = sum(h[k][()] for k in BATH if k in h)
        assert abs(e[0] + hx) < 1e-9, (f, e[0], hx)  # every cycle starts at -X
        out[(int(m.group(1)), int(m.group(2)))] = {"P": float((1 + e[-1] / hx) / 2), "bath": (float(bath[0]), float(bath[-1]))}
    return out


def outcome(p: np.ndarray, inits: np.ndarray, offset: int) -> np.ndarray:
    u = np.array([np.random.default_rng(int(i) + offset).random() for i in inits])
    return u < np.clip(p, 0, 1)


def cstat(Pn: np.ndarray, plus: np.ndarray, p: np.ndarray | None = None) -> dict:
    n1, n0 = int(plus.sum()), int((~plus).sum())
    r = {"n_plus": n1, "n_minus": n0, "usable": n1 >= 3 and n0 >= 3}
    if n1 >= 2 and n0 >= 2:
        m1, m0 = Pn[plus].mean(), Pn[~plus].mean()
        r.update(C=float(m1 - m0), err=float(np.sqrt(Pn[plus].var(ddof=1) / n1 + Pn[~plus].var(ddof=1) / n0)),
                 mean_plus=float(m1), mean_minus=float(m0), sd_plus=float(Pn[plus].std(ddof=1)), sd_minus=float(Pn[~plus].std(ddof=1)))
        if p is not None:
            X = np.column_stack([np.ones_like(Pn), plus.astype(float), p - p.mean()])
            coef, *_ = np.linalg.lstsq(X, Pn, rcond=None)
            res = Pn - X @ coef
            cov = np.linalg.inv(X.T @ X) * res.var(ddof=3)
            r.update(C_adj=float(coef[1]), err_adj=float(np.sqrt(cov[1, 1])), slope_p=float(coef[2]),
                     mean_p_plus=float(p[plus].mean()), mean_p_minus=float(p[~plus].mean()))
    return r


def main() -> None:
    res: dict = {"cells": {}, "pooled": {}, "strat": {}, "n_vs_sum_p": {}, "traj_conv": {}}
    # ---- sweep
    for W in WS:
        res["cells"][W], res["pooled"][W], res["strat"][W] = {}, {}, {}
        data = {}
        for wc, o in OC.items():
            hx = wc / 2.0  # Omega/sqrt2 = omega_c/2 exactly (the Oc labels are rounded)
            c1 = read_dir(os.path.join(RES, f"cool1_L17_W{W}_Oc{o}"), hx)
            c2 = read_dir(os.path.join(RES, f"detect_W{W}_Oc{o}_Od{o}_resetmX"), hx)
            data[wc] = (c1, c2)
        for s in SEEDS:
            res["cells"][W][s] = {}
            allP, allplus, strat_num, strat_w = [], [], 0.0, 0.0
            for wc in OC:
                c1, c2 = data[wc]
                inits = np.array(sorted(i for (ss, i) in c1 if ss == s and (ss, i) in c2))
                p = np.array([c1[(s, i)]["P"] for i in inits])
                Pn = np.array([c2[(s, i)]["P"] for i in inits])
                plus = outcome(p, inits, 0)
                cell = cstat(Pn, plus, p)
                cell["sum_p"] = float(p.sum()); cell["sd_p_over_inits"] = float(p.std())
                res["cells"][W][s][wc] = cell
                allP.append(Pn); allplus.append(plus)
                if cell["usable"]:
                    w = 1.0 / cell["err"] ** 2
                    strat_num += w * cell["C"]; strat_w += w
            res["pooled"][W][s] = cstat(np.concatenate(allP), np.concatenate(allplus))
            res["strat"][W][s] = {"C": strat_num / strat_w, "err": 1 / np.sqrt(strat_w)} if strat_w else None
        print(f"W={W} done", flush=True)
    res["draws_inits_14_63"] = {"mean_u": float(np.mean([np.random.default_rng(i).random() for i in range(14, 64)]))}
    # ---- traj_conv
    hx = 2.8284271247461903 / np.sqrt(2)
    cyc = {}
    for c in ("cycle1", "cycle2", "cycle3_seedfix"):
        d = {}
        for suf in ("", "_initseed514"):
            d.update(read_dir(os.path.join(GPU, f"traj_conv_{c}_W10_Omega2.828{suf}"), hx))
        cyc[c] = d
    for s in (312, 313):
        inits = np.array(sorted(i for (ss, i) in cyc["cycle1"] if ss == s and (ss, i) in cyc["cycle2"] and (ss, i) in cyc["cycle3_seedfix"]))
        P1 = np.array([cyc["cycle1"][(s, i)]["P"] for i in inits])
        P2 = np.array([cyc["cycle2"][(s, i)]["P"] for i in inits])
        P3 = np.array([cyc["cycle3_seedfix"][(s, i)]["P"] for i in inits])
        o1 = outcome(P1, inits, 0)
        o2 = outcome(P2, inits, 30000)
        r = {"n": len(inits),
             "C11_reset1_to_P2": cstat(P2, o1, P1),
             "C11_reset2_to_P3": cstat(P3, o2, P2),
             "C21_reset1_to_P3": cstat(P3, o1, P1),
             "C21_reset1_to_P3_given_reset2": {"o2_plus": cstat(P3[o2], o1[o2]), "o2_minus": cstat(P3[~o2], o1[~o2])}}
        r["lag2_ratio"] = r["C21_reset1_to_P3"]["C"] / r["C11_reset1_to_P2"]["C"]
        a, b = r["C21_reset1_to_P3"], r["C11_reset1_to_P2"]
        r["lag2_ratio_err"] = abs(r["lag2_ratio"]) * np.sqrt((a["err"] / a["C"]) ** 2 + (b["err"] / b["C"]) ** 2)
        # bath energy: dE(m) estimators as E066 (a: from the measured start; cv: control variate on the reset jump)
        E = {c: np.array([cyc[c][(s, i)]["bath"] for i in inits]) for c in cyc}
        d1 = E["cycle1"][:, 1] - E["cycle1"][:, 0]
        ests = {}
        for m, prev, c in ((2, "cycle1", "cycle2"), (3, "cycle2", "cycle3_seedfix")):
            a_ = E[c][:, 1] - E[c][:, 0]
            J = E[c][:, 0] - E[prev][:, 1]
            ests[m] = {"a": a_, "J": J}
        r["bath"] = {"dE1": float(d1.mean()), "dE1_err": float(d1.std(ddof=1) / np.sqrt(len(d1)))}
        for m in (2, 3):
            r["bath"][f"meanJ{m}"] = float(ests[m]["J"].mean()); r["bath"][f"seJ{m}"] = float(ests[m]["J"].std(ddof=1) / np.sqrt(len(d1)))
        res["traj_conv"][s] = (r, d1, ests)
    # cv beta pooled over the two seeds per cycle (as E066)
    for m in (2, 3):
        A = np.concatenate([res["traj_conv"][s][2][m]["a"] for s in (312, 313)])
        J = np.concatenate([res["traj_conv"][s][2][m]["J"] for s in (312, 313)])
        beta = float(np.cov(A + J, J)[0, 1] / np.var(J, ddof=1))
        for s in (312, 313):
            r, d1, ests = res["traj_conv"][s]
            r["bath"][f"beta{m}"] = beta
            for kind in ("a", "b", "cv"):
                a_, Jm = ests[m]["a"], ests[m]["J"]
                y = {"a": a_, "b": a_ + Jm, "cv": a_ + Jm - beta * Jm}[kind]
                n = len(d1); m1, m2 = d1.mean(), y.mean(); v = np.cov(np.vstack([d1, y])) / n
                rr = m2 / m1
                err = abs(rr) * np.sqrt(max(v[1, 1] / m2**2 + v[0, 0] / m1**2 - 2 * v[0, 1] / (m1 * m2), 0))
                r["bath"][f"dE{m}_{kind}"] = float(m2)
                r["bath"][f"r{m}_{kind}"] = float(rr); r["bath"][f"r{m}_{kind}_err"] = float(err)
    for s in (312, 313):
        r = res["traj_conv"][s][0]
        for kind in ("a", "b", "cv"):
            r["bath"][f"r3_over_r2_{kind}"] = r["bath"][f"r3_{kind}"] / r["bath"][f"r2_{kind}"]
        res["traj_conv"][s] = r

    def js(o):
        if isinstance(o, dict):
            return {str(k): js(v) for k, v in o.items()}
        if isinstance(o, (np.floating, np.integer, np.bool_)):
            return o.item()
        return o
    res = js(res)
    with open(os.path.join(OUT_R, "E070_numbers.json"), "w") as f:
        json.dump(res, f, indent=1)
    write_table(res)
    plot(res)


def mark(s: int) -> str:
    return f"**{s}**" if s in WEAK else (f"*{s}*" if s in MID else str(s))


def f3(c: dict | None, k: str = "C", e: str = "err") -> str:
    return f"{c[k]:+.4f} ± {c[e]:.4f}" if c and c.get(k) is not None else "–"


def write_table(res: dict) -> None:
    S = [str(s) for s in SEEDS]
    W_ = [str(w) for w in WS]
    WC = [str(w) for w in OC]
    L = ["# E070: correlation between successive reset outcomes, L = 17 (dynamite)", "",
         "C = ⟨P_next⟩(+ at the reset) − ⟨P_next⟩(− at the reset); P_next = (1 + E_NV(T)/(Ω/√2))/2 at the end of the cycle after "
         "the reset (P(+) at the next reset; −X is the reset state, P = 0 at the start of every cycle). Outcome rebuilt as E029/E039: "
         "+ if default_rng(init seed + offset).random() < p, p = P(+) at the end of the cycle before. Error √(var₊/n₊ + var₋/n₋). "
         "Cell usable if n₊ ≥ 3 and n₋ ≥ 3. **Bold**: 309, 310, 312, 315, 317; *italic*: 311, 314. Script `scripts/ar_E070_click_correlation.py`.", "",
         "## 1. Sweep (block A cycle 1 → reset → block B cycle 2 at Od = Oc), pooled over the 8 ω_c", "",
         "Pooled as asked: the + and − class means over all trajectories of the 8 runs (counts as weights), then the difference. "
         "C_strat: inverse-variance mean of the per-ω_c C (removes differences in the P level between ω_c from the pooled C).", "",
         "| seed | " + " | ".join(f"W={w}: C pooled | C_strat | n₊/n" for w in W_) + " |", "|---|" + "---|---|---|" * 3]
    for s in S:
        cells = []
        for w in W_:
            q = res["pooled"][w][s]
            cells.append(f"{f3(q)} | {f3(res['strat'][w][s])} | {q['n_plus']}/{q['n_plus'] + q['n_minus']}")
        L.append(f"| {mark(int(s))} | " + " | ".join(cells) + " |")
    L += ["", "| W | seeds C pooled > 0 | seeds C pooled > 2σ | median C pooled | median C_strat |", "|---|---|---|---|---|"]
    for w in W_:
        C = np.array([res["pooled"][w][s]["C"] for s in S]); E = np.array([res["pooled"][w][s]["err"] for s in S])
        Cs = np.array([res["strat"][w][s]["C"] for s in S])
        L.append(f"| {w} | {(C > 0).sum()}/10 | {(C > 2 * E).sum()}/10 | {np.median(C):+.4f} | {np.median(Cs):+.4f} |")
    C0 = np.array([res["pooled"]["0"][s]["C"] for s in S]); C10 = np.array([res["pooled"]["10"][s]["C"] for s in S])
    L += ["", f"Seeds with C(W = 10) > C(W = 0), pooled: {(C10 > C0).sum()}/10.", "",
          "## 2. Per ω_c (median over seeds of usable cells; counts)", "",
          "| ω_c (MHz) | " + " | ".join(f"W={w}: median C | C>0 | usable | n₊ range" for w in W_) + " | C(W10) > C(W0) |",
          "|---|" + "---|---|---|---|" * 3 + "---|"]
    for wc in WC:
        cells = []
        for w in W_:
            cs = [res["cells"][w][s][wc] for s in S]
            u = [c for c in cs if c["usable"]]
            Cu = np.array([c["C"] for c in u])
            npl = [c["n_plus"] for c in cs]
            cells.append(f"{np.median(Cu):+.4f} | {(Cu > 0).sum()}/{len(u)} | {len(u)}/10 | {min(npl)}–{max(npl)}" if u else f"– | – | 0/10 | {min(npl)}–{max(npl)}")
        both = [s for s in S if res["cells"]["0"][s][wc]["usable"] and res["cells"]["10"][s][wc]["usable"]]
        up = sum(res["cells"]["10"][s][wc]["C"] > res["cells"]["0"][s][wc]["C"] for s in both)
        L.append(f"| {wc} | " + " | ".join(cells) + f" | {up}/{len(both)} |")
    L += ["", "## 3. Does the shared draw bias C? (outcome effect at fixed p)", "",
          "The + class is the set of init labels whose draw u is below p. The 50 draws are the same in every cell, and p varies little "
          "over the 50 Haar states of one cell, so the classes are nearly the same init labels in every cell of a seed. C would be "
          "biased if P_next depended on the initial state through p. Test: within each cell, regress P_next on the outcome and on "
          "p − ⟨p⟩; C_adj is the outcome effect at fixed p. Median over usable cells, and the spread of p over the 50 states:", "",
          "| W | median C | median C_adj | median slope dP_next/dp | median sd of p over inits | median ⟨p⟩₊ − ⟨p⟩₋ |", "|---|---|---|---|---|---|"]
    for w in W_:
        u = [res["cells"][w][s][wc] for s in S for wc in WC if res["cells"][w][s][wc]["usable"]]
        L.append(f"| {w} | {np.median([c['C'] for c in u]):+.4f} | {np.median([c['C_adj'] for c in u]):+.4f} | "
                 f"{np.median([c['slope_p'] for c in u]):+.3f} | {np.median([res['cells'][w][s][wc]['sd_p_over_inits'] for s in S for wc in WC]):.4f} | "
                 f"{np.median([c['mean_p_plus'] - c['mean_p_minus'] for c in u]):+.4f} |")
    L += ["", f"Mean draw over inits 14–63: {res['draws_inits_14_63']['mean_u']:.3f}. Outcome counts against Σp (all cells of a W):", ""]
    for w in W_:
        n1 = sum(res["cells"][w][s][wc]["n_plus"] for s in S for wc in WC)
        sp = sum(res["cells"][w][s][wc]["sum_p"] for s in S for wc in WC)
        L.append(f"- W = {w}: n₊ = {n1}, Σp = {sp:.1f} (binomial sd ≤ {np.sqrt(sp):.1f}; the 50 draws are shared, so cells are not independent)")
    L += ["",
          "## 4. traj_conv, W = 10, 4.0 MHz, 1000 trajectories per seed (independent draws)", "",
          "Reset 1: offset 0, p from cycle 1; reset 2: cycle3_seedfix, offset 30000, p from cycle 2 (clean, N6).", "",
          "| seed | C(reset 1 → P end c2) | C(reset 2 → P end c3) | C(2;1): reset 1 → P end c3 | C(2;1)/C(1;1) | n₊ reset 1, reset 2 |",
          "|---|---|---|---|---|---|"]
    for s in ("312", "313"):
        r = res["traj_conv"][s]
        L.append(f"| {mark(int(s))} | {f3(r['C11_reset1_to_P2'])} | {f3(r['C11_reset2_to_P3'])} | {f3(r['C21_reset1_to_P3'])} | "
                 f"{r['lag2_ratio']:.2f} ± {r['lag2_ratio_err']:.2f} | {r['C11_reset1_to_P2']['n_plus']}, {r['C11_reset2_to_P3']['n_plus']} |")
    L += ["", "Class means (P_next | +, P_next | −), and C_adj at fixed p:", "", "| seed | link | ⟨P⟩₊ | ⟨P⟩₋ | C_adj |", "|---|---|---|---|---|"]
    for s in ("312", "313"):
        r = res["traj_conv"][s]
        for k, lab in (("C11_reset1_to_P2", "reset 1 → c2"), ("C11_reset2_to_P3", "reset 2 → c3"), ("C21_reset1_to_P3", "reset 1 → c3")):
            q = r[k]
            L.append(f"| {s} | {lab} | {q['mean_plus']:.4f} | {q['mean_minus']:.4f} | {f3(q, 'C_adj', 'err_adj')} |")
        q = r["C21_reset1_to_P3_given_reset2"]
        L.append(f"| {s} | reset 1 → c3, within reset 2 = + / − | | | {f3(q['o2_plus'])} / {f3(q['o2_minus'])} (plain C) |")
    L += ["", "Bath energy (full: onsite + ZZ + flip-flop), r_m = dE(m)/dE(1), estimators as E066 (a: from the measured cycle start; "
          "b: from the end of the previous cycle; cv: control variate on the reset jump, β pooled over the two seeds):", "",
          "| seed | dE(1) | r2 cv | r3 cv | r3/r2 cv | r3 a | r3 b | mean jump reset 2 |", "|---|---|---|---|---|---|---|---|"]
    for s in ("312", "313"):
        b = res["traj_conv"][s]["bath"]
        L.append(f"| {mark(int(s))} | {b['dE1']:+.4f} | {b['r2_cv']:.4f} ± {b['r2_cv_err']:.4f} | {b['r3_cv']:.4f} ± {b['r3_cv_err']:.4f} | "
                 f"{b['r3_over_r2_cv']:.3f} | {b['r3_a']:.4f} | {b['r3_b']:.4f} | {b['meanJ3']:+.4f} ± {b['seJ3']:.4f} |")
    with open(os.path.join(OUT_R, "E070_table.md"), "w") as f:
        f.write("\n".join(L) + "\n")


def plot(res: dict) -> None:
    import matplotlib.pyplot as plt
    from plot_style import use_style, GUIDE, edge, sequential
    use_style()
    cols = sequential(3)
    S = [str(s) for s in SEEDS]
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(9.5, 3.4), gridspec_kw={"width_ratios": [1.6, 1]})
    ax.axhline(0, **GUIDE); bx.axhline(0, **GUIDE)
    for k, w in enumerate(["0", "5", "10"]):
        x = np.arange(10) + (k - 1) * 0.25
        C = [res["pooled"][w][s]["C"] for s in S]; E = [res["pooled"][w][s]["err"] for s in S]
        Cs = [res["strat"][w][s]["C"] for s in S]; Es = [res["strat"][w][s]["err"] for s in S]
        ax.errorbar(x, C, yerr=E, fmt="o", ms=4, color=cols[k], mfc="white", mec=cols[k], mew=0.8, elinewidth=0.8,
                    zorder=2)
        ax.errorbar(x, Cs, yerr=Es, fmt="o", ms=5, color=cols[k], mec=edge(cols[k]), mew=0.6, elinewidth=0.8,
                    zorder=3)
        wcs = list(OC)
        med = [np.median([res["cells"][w][s][str(wc)]["C"] for s in S if res["cells"][w][s][str(wc)]["usable"]]) for wc in wcs]
        bx.plot(wcs, med, "o-", ms=5, color=cols[k], mec=edge(cols[k]), mew=0.6, lw=1.0, label=f"$W$ = {w} MHz")
    ax.set_xticks(range(10)); ax.set_xticklabels(S, rotation=90)
    for t, s in zip(ax.get_xticklabels(), SEEDS):
        t.set_color("#C8102E" if s in WEAK else ("#4A90C2" if s in MID else "black"))
    ax.set_xlabel("seed"); ax.set_ylabel(r"$C = \langle P_2\rangle_+ - \langle P_2\rangle_-$")
    ax.set_title("pooled over 8 cooling frequencies")
    from matplotlib.lines import Line2D
    ax.legend(handles=[Line2D([], [], marker="o", ls="", color="gray", mec=edge("gray"), ms=5, label=r"mean of per-$\omega_c$ $C$ (inverse variance)"),
                       Line2D([], [], marker="o", ls="", color="gray", mfc="white", ms=4, label="class means pooled over $\\omega_c$, then difference")],
              loc="upper left", fontsize=7)
    ax.set_ylim(-0.04, 0.27)
    bx.legend(loc="upper right", fontsize=7)
    bx.set_xlabel(r"$\omega_c$ (MHz)"); bx.set_ylabel(r"median $C$ over seeds")
    bx.set_title("per cooling frequency")
    fig.suptitle(r"$L$ = 17, reset 1 → end of cycle 2; red seeds: 309, 310, 312, 315, 317; blue: 311, 314")
    fig.tight_layout(w_pad=0.8)
    fig.savefig(os.path.join(OUT_F, "E070_click_L17.png"))


if __name__ == "__main__":
    main()
