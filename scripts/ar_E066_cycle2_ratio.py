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

Reset draw: the reset outcome per trajectory is one uniform from default_rng(init seed). Sweep and July share the same 50
draws (inits 14-63) across all seeds and runs, so their sampling fluctuation is common to every run. Three estimators of dE(2):
    a  = E2(200) - E2(0)   (cycle 2 from its own measured start)
    b  = E2(200) - E1(200) (from the end of cycle 1; b - a = J, the reset jump, whose mean is exactly 0 for Born sampling)
    cv = b - beta J, beta = cov(b, J)/var(J) fitted per W and term over all trajectories (control variate; primary).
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
TERMS = ["bath", "P1-P1", "P1 onsite energy", "P1-P1 ZZ", "P1-P1 flip-flop", "NV energy", "NV-P1 energy"]
EST = ["cv", "a", "b"]
N_BOOT = 2000
RNG = np.random.default_rng(66)


def endpoints(f: str, W: int) -> dict[str, tuple[float, float]]:
    """dE over the file's run (t = 200 minus t = 0) for each term; onsite from the total if absent."""
    with h5py.File(f, "r") as h:
        t = h["times"][()]
        assert abs(t[0]) < 1e-9 and abs(t[-1] - 200.0) < 1e-6, (f, t[0], t[-1])
        d = {k: h[k][()] for k in ("NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1-P1 energy", "total energy")}
        # July files have no onsite dataset and their total energy has no onsite term either (checked: total - rest = 0)
        if "P1 onsite energy" in h:
            d["P1 onsite energy"] = h["P1 onsite energy"][()]
        else:  # W = 0: onsite disabled (zero); July W > 0: not recorded (NaN)
            d["P1 onsite energy"] = np.zeros_like(t) if W == 0 else np.full_like(t, np.nan)
    d["P1-P1"] = d["P1-P1 ZZ"] + d["P1-P1 flip-flop"]
    d["bath"] = d["P1 onsite energy"] + d["P1-P1"]
    return {k: (float(d[k][0]), float(d[k][-1])) for k in TERMS}


def load_traj(dirs: list[str], W: int) -> dict[tuple[int, int], dict[str, float]]:
    """{(seed, init): endpoints} from r{s}_i{i}.h5 files."""
    out = {}
    for d in dirs:
        for f in glob.glob(os.path.join(d, "r*_i*.h5")):
            m = re.match(r"r(\d+)_i(\d+)\.h5$", os.path.basename(f))
            if m:
                out[(int(m.group(1)), int(m.group(2)))] = endpoints(f, W)
    return out


def load_seed(d: str, W: int) -> dict[int, dict[str, float]]:
    out = {}
    for f in glob.glob(os.path.join(d, "r*.h5")):
        m = re.match(r"r(\d+)\.h5$", os.path.basename(f))
        if m:
            out[int(m.group(1))] = endpoints(f, W)
    return out


def paired(c1: dict, c2: dict, seed: int, term: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Per trajectory: dE1, a = dE2 from cycle-2 start, J = reset jump E2(0) - E1(200)."""
    keys = sorted(k for k in c1 if k[0] == seed and k in c2)
    e1 = np.array([c1[k][term] for k in keys]); e2 = np.array([c2[k][term] for k in keys])  # (n, 2): t0, t200
    return e1[:, 1] - e1[:, 0], e2[:, 1] - e2[:, 0], e2[:, 0] - e1[:, 1]


def beta_fit(a: np.ndarray, J: np.ndarray) -> float:
    """Control-variate coefficient for b = a + J against J (pooled trajectories)."""
    b = a + J
    return float(np.cov(b, J)[0, 1] / np.var(J, ddof=1)) if np.var(J) > 0 else 0.0


NV_TERMS = ("NV energy", "NV-P1 energy")  # changed by the reset by design: J has no zero mean, only estimator a is valid


def est(a: np.ndarray, J: np.ndarray, kind: str, beta: float, term: str = "bath") -> np.ndarray:
    if term in NV_TERMS:
        return a
    return {"a": a, "b": a + J, "cv": a + J - beta * J}[kind]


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
    res: dict = {"S": {}, "S_by_wc": {}, "J": {}, "T": {}}
    # ---- S: sweep blocks A + B, paired, pooled over omega_c per seed
    res["beta"] = {}
    for W in WS:
        per_wc = {}
        for wc, o in OC.items():
            per_wc[wc] = (load_traj([os.path.join(RES, f"cool1_L17_W{W}_Oc{o}")], W),
                          load_traj([os.path.join(RES, f"detect_W{W}_Oc{o}_Od{o}_resetmX")], W))
        P = {(wc, s, term): paired(*per_wc[wc], s, term) for wc in OC for s in SEEDS for term in TERMS}
        res["S"][W] = {k: {} for k in EST}
        res["beta"][f"S_W{W}"] = {}
        for term in TERMS:
            A = np.concatenate([P[(wc, s, term)][1] for wc in OC for s in SEEDS])
            J = np.concatenate([P[(wc, s, term)][2] for wc in OC for s in SEEDS])
            beta = beta_fit(A, J)
            res["beta"][f"S_W{W}"][term] = {"beta": beta, "mean_J": float(J.mean()), "sd_J": float(J.std()),
                                             "mean_J_over_mean_dE1": float(J.mean() / np.concatenate([P[(wc, s, term)][0] for wc in OC for s in SEEDS]).mean())}
            for kind in EST:
                rows = {}
                for s in SEEDS:
                    a1 = sum(P[(wc, s, term)][0] for wc in OC)
                    a2 = sum(est(P[(wc, s, term)][1], P[(wc, s, term)][2], kind, beta, term) for wc in OC)
                    rows[s] = ratio(a1, a2)
                res["S"][W][kind][term] = {"seeds": rows, "summary": summary(rows)}
        res["S_by_wc"][W] = {}
        for wc in OC:
            out = {}
            for term in ("bath", "NV energy"):
                beta = res["beta"][f"S_W{W}"][term]["beta"]
                for kind in EST:
                    rows = {s: ratio(P[(wc, s, term)][0], est(P[(wc, s, term)][1], P[(wc, s, term)][2], kind, beta, term)) for s in SEEDS}
                    out[f"{term}|{kind}"] = summary(rows)
            res["S_by_wc"][W][wc] = out
        print(f"S W={W} done", flush=True)
    # ---- J: July 4.0 MHz, init-averaged per seed (no per-seed error)
    c1n = {0: "prod_cooling_L17_Omega2.828", 5: "prod_cooling_L17_Omega2.828_W5", 10: "prod_cooling_L17_Omega2.828_W10"}
    c2n = {0: "prod_cooling_L17_Omega2.828_resetmX", 5: "prod_reset_L17_Omega2.828_W5_resetmX",
           10: "prod_reset_L17_Omega2.828_W10_resetmX"}
    for W in WS:
        c1 = load_seed(os.path.join(GPU, c1n[W]), W); c2 = load_seed(os.path.join(GPU, c2n[W]), W)
        sd = sorted(set(c1) & set(c2))
        res["J"][W] = {"a": {}, "b": {}}
        res["beta"][f"J_W{W}"] = {}
        for term in TERMS:
            d1 = np.array([c1[k][term][1] - c1[k][term][0] for k in sd])
            a = np.array([c2[k][term][1] - c2[k][term][0] for k in sd])
            J = np.array([c2[k][term][0] - c1[k][term][1] for k in sd])
            if np.isnan(d1).any():
                continue
            # no cv for July: the 50 draws are shared by all seeds, so a fit of b on J across seeds measures seed heterogeneity
            res["beta"][f"J_W{W}"][term] = {"mean_J": float(J.mean()), "mean_J_over_mean_dE1": float(J.mean() / d1.mean())}
            for kind in ("a", "b"):
                e2 = est(a, J, kind, 0.0, term)
                rows = {k: {"dE1": d1[i], "dE2": e2[i], "r2": e2[i] / d1[i], "usable": d1[i] < 0} for i, k in enumerate(sd)}
                res["J"][W][kind][term] = {"seeds": rows, "summary": summary(rows)}
    cc = load_seed(os.path.join(GPU, "cool_cycle2_W10_Omega2.828"), 10)
    pr = load_seed(os.path.join(GPU, c2n[10]), 10)
    res["J_check_cool_cycle2_vs_prod_reset_W10_maxdiff"] = max(abs(cc[k]["P1-P1"][1] - pr[k]["P1-P1"][1]) for k in set(cc) & set(pr))
    # ---- T: traj_conv W = 10, 4.0 MHz, paired per trajectory
    c1 = load_traj([os.path.join(GPU, "traj_conv_cycle1_W10_Omega2.828"), os.path.join(GPU, "traj_conv_cycle1_W10_Omega2.828_initseed514")], 10)
    c2 = load_traj([os.path.join(GPU, "traj_conv_cycle2_W10_Omega2.828"), os.path.join(GPU, "traj_conv_cycle2_W10_Omega2.828_initseed514")], 10)
    res["T"] = {k: {} for k in EST}
    for term in TERMS:
        A = np.concatenate([paired(c1, c2, s, term)[1] for s in (312, 313)])
        J = np.concatenate([paired(c1, c2, s, term)[2] for s in (312, 313)])
        beta = beta_fit(A, J)
        res["beta"][f"T_{term}"] = {"beta": beta, "mean_J": float(J.mean()), "sd_J": float(J.std()), "se_J": float(J.std() / np.sqrt(len(J)))}
        for kind in EST:
            res["T"][kind][term] = {s: ratio(paired(c1, c2, s, term)[0], est(*paired(c1, c2, s, term)[1:], kind, beta, term)) for s in (312, 313)}
    res["reset_draws_mean_u"] = {"inits_14_63": float(np.mean([np.random.default_rng(i).random() for i in range(14, 64)])),
                                 "inits_14_1013": float(np.mean([np.random.default_rng(i).random() for i in range(14, 1014)]))}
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


def fm(m: dict, k: str = "pooled") -> str:
    return f"{m[k]:.3f} ± {m[k + '_err']:.3f}" if m.get(k) is not None else "–"


def write_table(res: dict) -> None:
    L = ["# E066: second cooling cycle against the first, L = 17 (dynamite)", "",
         "r2 = dE(2)/dE(1); dE(m) = bath energy change over cycle m (MHz), bath = P1 onsite + P1–P1 ZZ + P1–P1 flip-flop. "
         "Only the 1 → 2 boundary (first reset; N6: the reused draw biases cycles ≥ 3). **Bold**: seeds 309, 310, 312, 315, 317; "
         "*italic*: 311, 314. Script `scripts/ar_E066_cycle2_ratio.py`.", "",
         "## 0. The reset draw and three estimators of dE(2)", "",
         "The reset outcome of each trajectory is one uniform from `default_rng(init seed)`. The sweep and July batches use the same 50 "
         "init seeds (14–63) for every H seed and every run, so the 50 draws are shared: their fluctuation is common to all runs "
         f"(mean u = {res['reset_draws_mean_u']['inits_14_63']:.3f} for inits 14–63; {res['reset_draws_mean_u']['inits_14_1013']:.3f} for "
         "traj_conv's 1000). Born sampling conserves the mean bath energy across the reset exactly (bath operators commute with the NV "
         "projectors), so the reset jump J = E2(0) − E1(200) has mean 0 in expectation, but the 50-draw sample does not:", "",
         "| set | mean J (bath) / mean dE(1) | β (cv) |", "|---|---|---|"]
    for k, v in res["beta"].items():
        if "bath" in v and k.startswith("S"):
            L.append(f"| sweep {k[2:]} | {v['bath']['mean_J_over_mean_dE1']:+.3f} | {v['bath']['beta']:.2f} |")
        elif k.startswith("J") and "P1-P1" in v:
            L.append(f"| July {k[2:]} (P1–P1) | {v['P1-P1']['mean_J_over_mean_dE1']:+.3f} | – |")
        elif k == "T_bath":
            L.append(f"| traj_conv W10 | mean J = {v['mean_J']:+.4f} ± {v['se_J']:.4f} MHz | {v['beta']:.2f} |")
    L += ["", "Estimators: **a** = E2(200) − E2(0) (from the measured cycle-2 start); **b** = E2(200) − E1(200) (from the end of "
          "cycle 1); **cv** = b − β J with β = cov(b, J)/var(J) over all trajectories of that W (control variate; J has known mean 0). "
          "All three have the same expectation. In the sweep and traj_conv β ≈ 1: the cycle-2 end energy follows the measured cycle-2 "
          "start one for one, so cv ≈ a and b carries the whole jump J. With the shared 50 draws, mean J is −5 to −9 % of dE(1) and b "
          "comes out 0.05–0.09 lower than a; with 1000 independent draws (traj_conv) mean J is consistent with 0. Primary: cv (sweep, "
          "traj_conv) and a (July, where no valid β exists).", "",
          "## 1. Sweep, blocks A + B (paired per trajectory)", "",
          "Cycle 1: `cool1_L17_W{W}_Oc{o}` (NV −X, drive ω_c, 200 μs, Haar bath); cycle 2: `detect_W{W}_Oc{o}_Od{o}_resetmX` (loads the "
          "cycle-1 final state per trajectory, NV X-measured and reset to −X, same drive ω_c, 200 μs) — a proper second cooling cycle, "
          "first reset only. ω_c = 1, 2, 3, 3.5, 4.5, 5, 6, 8 MHz; W = 0, 5, 10; seeds 309–318; 50 Haar inits (14–63); 24 000 "
          "trajectory pairs. Per seed, dE summed over the 8 ω_c runs (per-seed r2 is the ω_c-pooled ratio); error from the paired "
          "spread over the 50 inits (cv).", "",
          "| seed | " + " | ".join(f"W={W}: dE(1) | dE(2) | r2" for W in WS) + " |", "|---|" + "---|---|---|" * 3]
    for s in SEEDS:
        cells = []
        for W in WS:
            q = res["S"][W]["cv"]["bath"]["seeds"][s]
            u = "" if q["usable"] else " (n.u.)"
            cells.append(f"{q['dE1']:+.3f} | {q['dE2']:+.3f} | {q['r2']:.3f} ± {q['err']:.3f}{u}")
        L.append(f"| {mark(s)} | " + " | ".join(cells) + " |")
    L += ["", "dE in MHz, summed over the 8 runs (per run: divide by 8). n.u. = dE(1) not negative by 3 errors.", "",
          "| W | median r2 cv (usable) | pooled cv | pooled a | pooled b | n usable / n |", "|---|---|---|---|---|---|"]
    for W in WS:
        m = res["S"][W]["cv"]["bath"]["summary"]
        L.append(f"| {W} | {fm(m, 'median')} | {fm(m)} | {fm(res['S'][W]['a']['bath']['summary'])} | "
                 f"{fm(res['S'][W]['b']['bath']['summary'])} | {m['n_usable']}/{m['n']} |")
    L += ["", "Pooled errors: bootstrap over the 10 seeds; they do not include the shared-draw fluctuation (spread a ↔ b shows it).", "",
          "### Per term (cv; pooled ΣdE(2)/ΣdE(1) over seeds, ΣdE summed over seeds and 8 runs, MHz)", "",
          "| W | term | ΣdE(1) | ΣdE(2) | pooled cv | pooled a | pooled b |", "|---|---|---|---|---|---|---|"]
    for W in WS:
        for term in TERMS:
            if W == 0 and term == "P1 onsite energy":
                continue
            m = res["S"][W]["cv"][term]["summary"]
            L.append(f"| {W} | {term} | {m['sum_dE1']:+.2f} | {m['sum_dE2']:+.2f} | {fm(m)} | "
                     f"{fm(res['S'][W]['a'][term]['summary'])} | {fm(res['S'][W]['b'][term]['summary'])} |")
    L += ["", "NV energy: dE = E_NV(200) − E_NV(0) > 0 is the NV polarisation lost in the cycle. NV and NV–P1 terms are changed by the reset by design, so only estimator a is valid for them (a = b = cv shown).", "",
          "### By ω_c (bath, pooled over seeds; cv, with a and b; NV pooled ratio for comparison)", "",
          "| ω_c (MHz) | " + " | ".join(f"W={W}: cv | a / b | NV" for W in WS) + " |", "|---|" + "---|---|---|" * 3]
    for wc in OC:
        cells = []
        for W in WS:
            o = res["S_by_wc"][W][wc]
            cells.append(f"{o['bath|cv']['pooled']:.2f} ± {o['bath|cv']['pooled_err']:.2f} | {o['bath|a']['pooled']:.2f} / "
                         f"{o['bath|b']['pooled']:.2f} | {o['NV energy|a']['pooled']:.2f}")
        L.append(f"| {wc} | " + " | ".join(cells) + " |")
    L += ["", "## 2. July, 4.0 MHz (init-averaged files, 150 seeds × 50 inits; P1–P1 only)", "",
          "Cycle 1: `prod_cooling_L17_Omega2.828{,_W5,_W10}` (NV −X, Haar bath); cycle 2: `prod_cooling_L17_Omega2.828_resetmX` (W = 0), "
          "`prod_reset_L17_Omega2.828_W{5,10}_resetmX` (load the cycle-1 state, reset to −X, same drive, first reset). "
          "**No onsite term**: July files have no onsite dataset and their total energy excludes it, so the full bath is not available "
          "at W = 5, 10; P1–P1 = ZZ + flip-flop is shown (at W = 0 it is the full bath). Init-averaged files: no per-seed error; median "
          "over seeds with dE(1) < 0. No cv: the 50 draws are shared by all 150 seeds, so a fit of b on J across seeds would measure seed differences, not draw noise; a and b only. Cross-check: `cool_cycle2_W10_Omega2.828` equals "
          f"`prod_reset_..._W10_resetmX` to {res['J_check_cool_cycle2_vs_prod_reset_W10_maxdiff']:.1e} MHz.", "",
          "| W | term | median r2 a (n) | pooled a | pooled b | ΣdE(1) | ΣdE(2) a |", "|---|---|---|---|---|---|---|"]
    for W in WS:
        for term in ("P1-P1", "P1-P1 ZZ", "P1-P1 flip-flop", "NV energy", "NV-P1 energy"):
            m = res["J"][W]["a"][term]["summary"]
            med = f"{m['median']:.3f} ({m['n_usable']})" if term != "NV energy" else "–"
            b = fm(res['J'][W]['b'][term]['summary']) if term not in NV_TERMS else "–"
            L.append(f"| {W} | {term} | {med} | {fm(m)} | {b} | {m['sum_dE1']:+.2f} | {m['sum_dE2']:+.2f} |")
    L += ["", "July seeds 309–318 (P1–P1, a; no per-seed error):", "", "| seed | " + " | ".join(f"W={W} r2" for W in WS) + " |",
          "|---|---|---|---|"]
    for s in SEEDS:
        L.append(f"| {mark(s)} | " + " | ".join(f"{res['J'][W]['a']['P1-P1']['seeds'][s]['r2']:.3f}" for W in WS) + " |")
    L += ["", "## 3. traj_conv, 4.0 MHz, W = 10 (paired per trajectory, 1000 independent draws per seed)", "",
          "`traj_conv_cycle{1,2}_W10_Omega2.828` + `_initseed514`: seeds 312, 313, inits 14–1013; cycle 2 loads the cycle-1 state, "
          "reset to −X with reset_seed = init seed (first reset, clean).", "",
          "| seed | term | dE(1) | dE(2) cv | r2 cv | r2 a | r2 b |", "|---|---|---|---|---|---|---|"]
    for s in (312, 313):
        for term in TERMS:
            q = res["T"]["cv"][term][s]
            L.append(f"| {mark(s)} | {term} | {q['dE1']:+.4f} ± {q['e1']:.4f} | {q['dE2']:+.4f} ± {q['e2']:.4f} | "
                     f"{q['r2']:.4f} ± {q['err']:.4f} | {res['T']['a'][term][s]['r2']:.4f} | {res['T']['b'][term][s]['r2']:.4f} |")
    with open(os.path.join(OUT_R, "E066_table.md"), "w") as f:
        f.write("\n".join(L) + "\n")


def plot(res: dict) -> None:
    import matplotlib.pyplot as plt
    from plot_style import use_style, NAVY, CRIMSON, SKY, GRAY, GUIDE, edge
    use_style()
    fig, axes = plt.subplots(1, 3, figsize=(9.5, 3.2), sharey=True)
    for ax, W in zip(axes, WS):
        S = res["S"][W]["cv"]["bath"]
        m = S["summary"]
        ax.axhspan(m["pooled"] - m["pooled_err"], m["pooled"] + m["pooled_err"], color=GRAY, alpha=0.3, lw=0,
                   label="pooled, sweep (8 $\\omega_c$)")
        ax.axhline(m["pooled"], color=GRAY, lw=0.8)
        j = res["J"][W]["a"]["P1-P1"]["summary"]
        ax.axhline(j["pooled"], color=SKY, ls="--", lw=1.0, label="pooled, July 4.0 MHz, P1–P1")
        for s in SEEDS:
            q = S["seeds"][s]
            c = CRIMSON if s in WEAK else (SKY if s in MID else NAVY)
            ax.errorbar(s, q["r2"], yerr=q["err"], fmt="o", ms=6, color=c, mec=edge(c), mew=0.6, elinewidth=0.8,
                        mfc=c if q["usable"] else "white", zorder=3)
        if W == 10:
            for s in (312, 313):
                q = res["T"]["cv"]["bath"][s]
                ax.errorbar(s + 0.35, q["r2"], yerr=q["err"], fmt="D", ms=5, color=GRAY, mec=edge(GRAY), mew=0.6,
                            elinewidth=0.8, zorder=4, label="traj_conv 4.0 MHz" if s == 312 else None)
        ax.set_title(f"$W$ = {W} MHz")
        ax.set_xticks(SEEDS); ax.set_xticklabels([str(s) for s in SEEDS], rotation=90)
        ax.set_xlabel("seed")
    axes[0].set_ylabel(r"$r_2 = \Delta E_\mathrm{bath}(2)\,/\,\Delta E_\mathrm{bath}(1)$")
    axes[0].set_ylim(0.3, 1.0)
    axes[2].legend(loc="lower left", fontsize=7)
    fig.suptitle(r"$L$ = 17, second cycle / first; red: 309, 310, 312, 315, 317; light blue: 311, 314")
    fig.tight_layout(w_pad=0.4)
    fig.savefig(os.path.join(OUT_F, "E066_r2_L17.png"))


if __name__ == "__main__":
    main()
