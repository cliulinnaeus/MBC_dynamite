"""Autoresearch E066: bath energy taken out by the second cooling cycle against the first, L = 17.

r2 = dE(2) / dE(1), dE(m) = <H_bath>(200 us) - <H_bath>(0) over cycle m, H_bath = P1 onsite + P1-P1 ZZ + P1-P1 flip-flop.
Only the 1 -> 2 boundary is used (N6: the reused reset draw biases cycles >= 3; the first reset is clean).

Data (all on disk; nothing simulated):
    S  (sweep, paired per trajectory): cycle 1 = results/cool1_L17_W{W}_Oc{o}/r{s}_i{i}.h5 (block A),
       cycle 2 = results/detect_W{W}_Oc{o}_Od{o}_resetmX/r{s}_i{i}.h5 (block B: loads the block A final state, NV reset
       to -X by X-measurement, same drive). W = 0, 5, 10; omega_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; seeds 309-318; 50 inits.
    J  (July, 4.0 MHz, init-averaged per seed): cycle 1 = ../MBC_dynamite_gpu/results/prod_cooling_L17_Omega2.828{,_W5,_W10},
       cycle 2 = prod_cooling_L17_Omega2.828_resetmX (W = 0), prod_reset_L17_Omega2.828_W{5,10}_resetmX; cross-check at W = 10:
       cool_cycle2_W10_Omega2.828. 150 seeds x 50 inits. No onsite dataset: onsite = total - NV - NV-P1 - P1-P1.
    T  (traj_conv, 4.0 MHz, W = 10, paired per trajectory): traj_conv_cycle{1,2}_W10_Omega2.828{,_initseed514},
       seeds 312, 313, 1000 trajectories each.

Errors: per seed, delta method on the paired means (cov of dE1, dE2 over trajectories). Seed usable if dE(1) < -3 err.
Per-seed r2 in S is pooled over the 8 omega_c: sum_w dE2 / sum_w dE1 (omega_c runs independent).
Median over usable seeds; pooled = sum_s dE2 / sum_s dE1 over all seeds, error by bootstrap over seeds (2000).

Outputs: autoresearch/reports/E066_numbers.json, E066_table.md, autoresearch/figures/E066_r2_L17.png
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
TERMS = ["bath", "P1 onsite energy", "P1-P1 ZZ", "P1-P1 flip-flop", "NV energy", "NV-P1 energy"]
N_BOOT = 2000
RNG = np.random.default_rng(66)


def endpoints(f: str) -> dict[str, float]:
    """dE over the file's run (t = 200 minus t = 0) for each term; onsite from the total if absent."""
    with h5py.File(f, "r") as h:
        t = h["times"][()]
        assert abs(t[0]) < 1e-9 and abs(t[-1] - 200.0) < 1e-6, (f, t[0], t[-1])
        d = {k: h[k][()] for k in ("NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1-P1 energy", "total energy")}
        if "P1 onsite energy" in h:
            d["P1 onsite energy"] = h["P1 onsite energy"][()]
        else:
            d["P1 onsite energy"] = d["total energy"] - d["NV energy"] - d["NV-P1 energy"] - d["P1-P1 energy"]
    d["bath"] = d["P1 onsite energy"] + d["P1-P1 ZZ"] + d["P1-P1 flip-flop"]
    out = {k: float(d[k][-1] - d[k][0]) for k in TERMS}
    out["bath_t0"] = float(d["bath"][0])
    out["bath_t200"] = float(d["bath"][-1])
    return out


def load_traj(dirs: list[str]) -> dict[tuple[int, int], dict[str, float]]:
    """{(seed, init): endpoints} from r{s}_i{i}.h5 files."""
    out = {}
    for d in dirs:
        for f in glob.glob(os.path.join(d, "r*_i*.h5")):
            m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(f))
            if m:
                out[(int(m.group(1)), int(m.group(2)))] = endpoints(f)
    return out


def load_seed(d: str) -> dict[int, dict[str, float]]:
    out = {}
    for f in glob.glob(os.path.join(d, "r*.h5")):
        m = re.match(r"r(\d+)\.h5$", os.path.basename(f))
        if m:
            out[int(m.group(1))] = endpoints(f)
    return out


def paired(c1: dict, c2: dict, seed: int, term: str) -> tuple[np.ndarray, np.ndarray]:
    keys = sorted(k for k in c1 if k[0] == seed and k in c2)
    return np.array([c1[k][term] for k in keys]), np.array([c2[k][term] for k in keys])


def ratio(a1: np.ndarray, a2: np.ndarray) -> dict:
    """Paired ratio of means with delta-method error. a1, a2: (n,) per-trajectory dE (or stacked sums)."""
    n = len(a1)
    m1, m2 = a1.mean(), a2.mean()
    v = np.cov(np.vstack([a1, a2])) / n
    r = m2 / m1
    err = abs(r) * np.sqrt(max(v[1, 1] / m2**2 + v[0, 0] / m1**2 - 2 * v[0, 1] / (m1 * m2), 0.0)) if m1 and m2 else np.nan
    return {"dE1": m1, "e1": float(np.sqrt(v[0, 0])), "dE2": m2, "e2": float(np.sqrt(v[1, 1])), "r2": float(r),
            "err": float(err), "n": n, "usable": bool(m1 < -3 * np.sqrt(v[0, 0]))}


def summary(rows: dict[int, dict]) -> dict:
    """Median over usable seeds, pooled sum ratio over all seeds with bootstrap error."""
    s = sorted(rows)
    use = [rows[k]["r2"] for k in s if rows[k]["usable"]]
    d1 = np.array([rows[k]["dE1"] for k in s]); d2 = np.array([rows[k]["dE2"] for k in s])
    pooled = d2.sum() / d1.sum()
    idx = RNG.integers(0, len(s), size=(N_BOOT, len(s)))
    bp = d2[idx].sum(1) / d1[idx].sum(1)
    bm = [np.median(np.array(use)[RNG.integers(0, len(use), len(use))]) for _ in range(N_BOOT)] if use else [np.nan]
    return {"median": float(np.median(use)) if use else None, "median_err": float(np.std(bm)) if use else None,
            "n_usable": len(use), "n": len(s), "pooled": float(pooled), "pooled_err": float(np.std(bp)),
            "sum_dE1": float(d1.sum()), "sum_dE2": float(d2.sum())}


def main() -> None:
    res: dict = {"S": {}, "S_by_wc": {}, "J": {}, "T": {}, "boundary": {}}
    # ---- S: sweep blocks A + B, paired, pooled over omega_c per seed
    for W in WS:
        per_wc = {}
        for wc, o in OC.items():
            c1 = load_traj([os.path.join(RES, f"cool1_L17_W{W}_Oc{o}")])
            c2 = load_traj([os.path.join(RES, f"detect_W{W}_Oc{o}_Od{o}_resetmX")])
            per_wc[wc] = (c1, c2)
            bnd = [np.mean([c1[k]["bath_t200"] for k in c1 if k in c2]), np.mean([c2[k]["bath_t0"] for k in c1 if k in c2])]
            res["boundary"][f"S_W{W}_{wc}"] = bnd
        res["S"][W] = {}
        for term in TERMS:
            rows = {}
            for s in SEEDS:
                # stack omega_c: per-trajectory sums over the 8 runs (independent runs, same init label)
                a1 = sum(paired(*per_wc[wc], s, term)[0] for wc in OC)
                a2 = sum(paired(*per_wc[wc], s, term)[1] for wc in OC)
                rows[s] = ratio(a1, a2)
            res["S"][W][term] = {"seeds": rows, "summary": summary(rows)}
        res["S_by_wc"][W] = {}
        for wc in OC:
            rows = {s: ratio(*paired(*per_wc[wc], s, "bath")) for s in SEEDS}
            rows_nv = {s: ratio(*paired(*per_wc[wc], s, "NV energy")) for s in SEEDS}
            res["S_by_wc"][W][wc] = {"seeds": rows, "summary": summary(rows), "nv_summary": summary(rows_nv)}
        print(f"S W={W} done", flush=True)
    # ---- J: July 4.0 MHz, init-averaged per seed (no per-seed error)
    c1n = {0: "prod_cooling_L17_Omega2.828", 5: "prod_cooling_L17_Omega2.828_W5", 10: "prod_cooling_L17_Omega2.828_W10"}
    c2n = {0: "prod_cooling_L17_Omega2.828_resetmX", 5: "prod_reset_L17_Omega2.828_W5_resetmX",
           10: "prod_reset_L17_Omega2.828_W10_resetmX"}
    for W in WS:
        c1 = load_seed(os.path.join(GPU, c1n[W])); c2 = load_seed(os.path.join(GPU, c2n[W]))
        s = sorted(set(c1) & set(c2))
        res["boundary"][f"J_W{W}"] = [float(np.mean([c1[k]["bath_t200"] for k in s])), float(np.mean([c2[k]["bath_t0"] for k in s]))]
        res["J"][W] = {}
        for term in TERMS:
            rows = {k: {"dE1": c1[k][term], "dE2": c2[k][term], "r2": c2[k][term] / c1[k][term], "usable": c1[k][term] < 0}
                    for k in s}
            res["J"][W][term] = {"seeds": rows, "summary": summary(rows)}
    cc = load_seed(os.path.join(GPU, "cool_cycle2_W10_Omega2.828"))
    pr = load_seed(os.path.join(GPU, c2n[10]))
    res["J_check_cool_cycle2_vs_prod_reset_W10_maxdiff"] = max(abs(cc[k]["bath"] - pr[k]["bath"]) for k in set(cc) & set(pr))
    # ---- T: traj_conv W = 10, 4.0 MHz, paired per trajectory
    c1 = load_traj([os.path.join(GPU, "traj_conv_cycle1_W10_Omega2.828"), os.path.join(GPU, "traj_conv_cycle1_W10_Omega2.828_initseed514")])
    c2 = load_traj([os.path.join(GPU, "traj_conv_cycle2_W10_Omega2.828"), os.path.join(GPU, "traj_conv_cycle2_W10_Omega2.828_initseed514")])
    for term in TERMS:
        res["T"][term] = {s: ratio(*paired(c1, c2, s, term)) for s in (312, 313)}
    res["boundary"]["T"] = {s: [float(np.mean([c1[k]["bath_t200"] for k in c1 if k[0] == s and k in c2])),
                                float(np.mean([c2[k]["bath_t0"] for k in c1 if k[0] == s and k in c2]))] for s in (312, 313)}

    def js(o):
        if isinstance(o, dict):
            return {str(k): js(v) for k, v in o.items()}
        if isinstance(o, (np.floating, np.integer, np.bool_)):
            return o.item()
        return o
    with open(os.path.join(OUT_R, "E066_numbers.json"), "w") as f:
        json.dump(js(res), f, indent=1)
    write_table(res)
    plot(res)


def mark(s: int) -> str:
    return f"**{s}**" if s in WEAK else (f"*{s}*" if s in MID else str(s))


def write_table(res: dict) -> None:
    L = ["# E066: second cooling cycle against the first, L = 17 (dynamite)", "",
         "r2 = dE(2)/dE(1); dE(m) = bath energy change over cycle m (MHz), bath = P1 onsite + P1–P1 ZZ + P1–P1 flip-flop. "
         "Only the 1 → 2 boundary (first reset, clean under N6). **Bold**: seeds 309, 310, 312, 315, 317; *italic*: 311, 314.", "",
         "## 1. Sweep, blocks A + B (paired per trajectory)", "",
         "Cycle 1: `cool1_L17_W{W}_Oc{o}` (NV −X, drive ω_c); cycle 2: `detect_W{W}_Oc{o}_Od{o}_resetmX` (loads the cycle-1 final "
         "state, NV X-measured and reset to −X, same drive ω_c, 200 μs). ω_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; seeds 309–318; "
         "50 Haar inits (14–63). Per seed, dE summed over the 8 ω_c runs; error from the paired spread over the 50 inits.", ""]
    L += ["| seed | " + " | ".join(f"W={W}: dE(1) | dE(2) | r2" for W in WS) + " |", "|---|" + "---|---|---|" * 3]
    for s in SEEDS:
        cells = []
        for W in WS:
            q = res["S"][W]["bath"]["seeds"][s]
            u = "" if q["usable"] else " (n.u.)"
            cells.append(f"{q['dE1']:+.3f} | {q['dE2']:+.3f} | {q['r2']:.3f} ± {q['err']:.3f}{u}")
        L.append(f"| {mark(s)} | " + " | ".join(cells) + " |")
    L += ["", "dE summed over 8 runs (MHz). n.u. = dE(1) not negative by 3 errors.", "",
          "| W | median r2 (usable seeds) | pooled ΣdE(2)/ΣdE(1) | n usable / n |", "|---|---|---|---|"]
    for W in WS:
        m = res["S"][W]["bath"]["summary"]
        L.append(f"| {W} | {m['median']:.3f} ± {m['median_err']:.3f} | {m['pooled']:.3f} ± {m['pooled_err']:.3f} | {m['n_usable']}/{m['n']} |")
    L += ["", "### Per term (pooled ΣdE(2)/ΣdE(1) over seeds; ΣdE in MHz, summed over seeds and 8 runs)", "",
          "| W | term | ΣdE(1) | ΣdE(2) | pooled ratio |", "|---|---|---|---|---|"]
    for W in WS:
        for term in TERMS:
            m = res["S"][W][term]["summary"]
            L.append(f"| {W} | {term} | {m['sum_dE1']:+.3f} | {m['sum_dE2']:+.3f} | {m['pooled']:.3f} ± {m['pooled_err']:.3f} |")
    L += ["", "NV energy: dE = E_NV(200) − E_NV(0) > 0 is the NV polarisation lost (energy taken up by the NV) in the cycle.", "",
          "### By ω_c (bath; pooled over seeds; median over usable seeds; NV pooled ratio for comparison)", "",
          "| ω_c (MHz) | " + " | ".join(f"W={W}: pooled | median (n) | NV pooled" for W in WS) + " |", "|---|" + "---|---|---|" * 3]
    for wc in OC:
        cells = []
        for W in WS:
            m = res["S_by_wc"][W][wc]["summary"]; nv = res["S_by_wc"][W][wc]["nv_summary"]
            med = f"{m['median']:.2f} ({m['n_usable']})" if m["median"] is not None else f"– (0)"
            cells.append(f"{m['pooled']:.2f} ± {m['pooled_err']:.2f} | {med} | {nv['pooled']:.2f}")
        L.append(f"| {wc} | " + " | ".join(cells) + " |")
    L += ["", "## 2. July, 4.0 MHz (init-averaged files, 150 seeds × 50 inits)", "",
          "Cycle 1: `prod_cooling_L17_Omega2.828{,_W5,_W10}`; cycle 2: `prod_cooling_L17_Omega2.828_resetmX` (W = 0), "
          "`prod_reset_L17_Omega2.828_W{5,10}_resetmX` (load the cycle-1 state, reset to −X, same drive). Onsite = total − NV − "
          "NV–P1 − P1–P1 (no onsite dataset in July files). Init-averaged files: no per-seed error; median over seeds with dE(1) < 0. "
          f"Cross-check: `cool_cycle2_W10_Omega2.828` agrees with `prod_reset_..._W10_resetmX` to "
          f"{res['J_check_cool_cycle2_vs_prod_reset_W10_maxdiff']:.1e} MHz in dE_bath.", "",
          "| W | term | median r2 (n) | pooled | ΣdE(1) | ΣdE(2) |", "|---|---|---|---|---|---|"]
    for W in WS:
        for term in TERMS:
            m = res["J"][W][term]["summary"]
            med = f"{m['median']:.3f} ({m['n_usable']})" if m["median"] is not None else "–"
            L.append(f"| {W} | {term} | {med} | {m['pooled']:.3f} ± {m['pooled_err']:.3f} | {m['sum_dE1']:+.2f} | {m['sum_dE2']:+.2f} |")
    L += ["", "July seeds 309–318 (bath; r2 without error):", "", "| seed | " + " | ".join(f"W={W} r2" for W in WS) + " |",
          "|---|---|---|---|"]
    for s in SEEDS:
        L.append(f"| {mark(s)} | " + " | ".join(f"{res['J'][W]['bath']['seeds'][s]['r2']:.3f}" for W in WS) + " |")
    L += ["", "## 3. traj_conv, 4.0 MHz, W = 10 (paired per trajectory, 1000 trajectories per seed)", "",
          "| seed | term | dE(1) | dE(2) | r2 |", "|---|---|---|---|---|"]
    for s in (312, 313):
        for term in TERMS:
            q = res["T"][term][s]
            L.append(f"| {mark(s)} | {term} | {q['dE1']:+.4f} ± {q['e1']:.4f} | {q['dE2']:+.4f} ± {q['e2']:.4f} | {q['r2']:.3f} ± {q['err']:.3f} |")
    L += ["", "## Boundary check (mean bath energy at end of cycle 1 vs start of cycle 2, MHz)", ""]
    for k, v in res["boundary"].items():
        L.append(f"- {k}: {v}")
    with open(os.path.join(OUT_R, "E066_table.md"), "w") as f:
        f.write("\n".join(L) + "\n")


def plot(res: dict) -> None:
    import matplotlib.pyplot as plt
    from plot_style import use_style, NAVY, CRIMSON, SKY, GRAY, GUIDE, edge
    use_style()
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 3.0), sharey=True)
    for ax, W in zip(axes, WS):
        S = res["S"][W]["bath"]
        m = S["summary"]
        ax.axhspan(m["pooled"] - m["pooled_err"], m["pooled"] + m["pooled_err"], color=GRAY, alpha=0.3, lw=0, label="pooled (sweep)")
        ax.axhline(m["pooled"], color=GRAY, lw=0.8)
        j = res["J"][W]["bath"]["summary"]
        ax.axhline(j["pooled"], color=SKY, ls="--", lw=1.0, label="pooled, July 4.0 MHz (150 seeds)")
        ax.axhline(1.0, **GUIDE)
        for i, s in enumerate(SEEDS):
            q = S["seeds"][s]
            c = CRIMSON if s in WEAK else (SKY if s in MID else NAVY)
            ax.errorbar(s, q["r2"], yerr=q["err"], fmt="o", ms=6, color=c, mec=edge(c), mew=0.6, elinewidth=0.8,
                        mfc=c if q["usable"] else "white", zorder=3)
        if W == 10:
            for s in (312, 313):
                q = res["T"]["bath"][s]
                ax.errorbar(s + 0.3, q["r2"], yerr=q["err"], fmt="D", ms=5, color=GRAY, mec=edge(GRAY), mew=0.6,
                            elinewidth=0.8, zorder=4, label="traj_conv 4.0 MHz" if s == 312 else None)
        ax.set_title(f"$W$ = {W} MHz")
        ax.set_xticks(SEEDS); ax.set_xticklabels([str(s - 300) for s in SEEDS])
        ax.set_xlabel("seed − 300")
    axes[0].set_ylabel(r"$r_2 = \Delta E_\mathrm{bath}(2)\,/\,\Delta E_\mathrm{bath}(1)$")
    axes[0].legend(loc="upper left", fontsize=7)
    axes[2].legend(loc="upper left", fontsize=7)
    fig.suptitle(r"$L$ = 17; sweep: Σ over 8 $\omega_c$, red: 309/310/312/315/317, light blue: 311/314; open: dE(1) not < −3σ")
    fig.tight_layout(w_pad=0.4)
    fig.savefig(os.path.join(OUT_F, "E066_r2_L17.png"))


if __name__ == "__main__":
    main()
