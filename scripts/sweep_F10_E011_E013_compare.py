#!/usr/bin/env python3
"""F10 step f: the Theorist's E013 (hole, replaces E011 item 1) and E011 item 2 (probe) predictions against the data.

My own tables were committed first: F10_hole_table.md (f084a5e) and F10_E049_table.md (e57e802). E011 and E013
were opened after f084a5e.

E013's lines are scored with E013's own statistic, imported unchanged from autoresearch/reports/
E010_theorist_holes.py (window +-0.2, flanks 0.6-1.0 MHz, D = R(flanks) - R(window), bootstrap 400) and E013's
classes (dip: D >= 0.05, D >= 3 sigma, D > 90th pct of the controls; absent: D < 2 sigma or D < 75th pct;
unmeasurable: sigma > 0.1). Controls: centres 2.0, 2.5, ..., 11.0 on the same spectrum, leaving out those within
1.2 MHz of the test centre and, as E013 added, within 1.2 MHz of that spectrum's cooling frequency.
S1 at 3.0 / 5.0 MHz: D1; at 4.0: December. S0: December snapshot 0.

E011 item 2 is scored from F10_E049_numbers.json (blocks B + C, fit-free tail ratio TR = kappa_+/kappa_-).
Output: autoresearch/reports/F10_E011_E013_compare.md (and stdout).
"""

import json
import os
import sys

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
sys.path.insert(0, os.path.join(REPO, "autoresearch", "reports"))
import E010_theorist_holes as E  # noqa: E402
from sweep_D1_first_look import read_dir  # noqa: E402

RES = os.path.join(REPO, "results")
WEAK = [309, 310, 312, 315, 317]
SEEDS = list(range(309, 319))
OC = {3.0: "2.121", 5.0: "3.536"}


VERDICT = """## Verdicts (written after reading the numbers above)

| Line | Rule | Measured | Verdict |
|---|---|---|---|
| E013 A1, five weak seeds at ω_c, W = 5 + 10 | ≥ 4 dip, ≤ 3 absent, ≥ 8 positive; wrong if ≤ 2 dip or < 6 positive | 3.0: 6 dip, 1 absent, 10 positive; 5.0: 5 dip, 3 absent, 9 positive | **holds** at both |
| A1, 309 + 310 | D 0.10–0.25, dip in ≥ 3 of 4 | 3 of 4 dip at both; D 0.116–0.258 (3.0), 0.085–0.206 (5.0) | holds (two D values just outside the range) |
| A1, 312 + 315 + 317 | ≥ 5 of 6 positive, ≥ 4 of 6 dip or inconclusive | 3.0: 6, 5; 5.0: 5, **3** | holds at 3.0, misses at 5.0 by one case |
| A1, W = 0, 309 + 310 | D 0.05–0.17, not absent in ≥ 3 of 4 | 0.056–0.116, 3 of 4 not absent | holds |
| A2, hole only where cooled | ≤ 1 dip of 10 each way; wrong if ≥ 3 | 0 and 1 | **holds** |
| A3, D(ω_c)/D_ref(4.0), 309 + 310 | 0.5–1.6 | 6 of 8 (r309 W10 3.0: 1.81; r310 W5 5.0: 0.45) | mostly holds |
| A3, W = 0 mean / W = 10 mean | 0.3–0.7 | 0.38 (3.0), 0.32 (5.0) | holds |
| A3, W = 5 and W = 10 within 30 % | ratio 0.7–1.3 | 0.42, 0.45 | **fails**: W = 5 sits with W = 0, not with W = 10 |
| **A4, r314 at W = 10, the separating test** | Drive: not dip at 3.71; both 3.71 and 5.47 dip ⇒ "my prediction is wrong and Shift holds for r314" | 3.71: dip (+0.142 ± 0.023); 5.47: dip (+0.286 ± 0.037); minimum at 3.86 and 5.64, both within 0.25 of the Shift positions; 4.70 in the 3.0 spectrum is a bump (−0.230) | **Drive prediction wrong for r314; Shift holds by the rule on file** |
| A4, r314 at ω_c | wrong if ≥ 2 of 6 dip | 0 of 6 | holds |
| A5, 311/313/316/318 at ω_c | wrong if ≥ 2 of 24 dip | 1 (r311, W = 0, 5.0) | holds |
| A6, r318 at 7.95 (cooled 5.0) | Drive: no dip at any W | absent, absent, inconclusive | holds (Drive) |
| E011 P2a, peak at zero offset | wrong if non-zero in ≥ 3 of 5 | 0 of 5 at every W and ω_c | **holds** |
| P2b, Fourier-limited width | wrong if share at ±0.0375 > 0.25 or at ±0.0125 < 0.3 | ±0.0375: median 0.29 (3.0), 0.24 (5.0); 4 of 5 above 0.25 at 3.0 | **fails at 3.0** (line about 10× wider at ±0.0375 than sinc², predicted 0.02) |
| P2c, r311 + r314 contrast at 5.0 | wrong if > 3 | K 1.12–1.36 | holds |
| P2d, contrast 5.0 ≥ 4.0 ≥ 3.0 per seed | direction | 2 of 5 at W = 5 and at W = 10; at W = 5 K is flat in ω_c to 3 %; at W = 10, 5.0 is highest in 4 of 5 | direction not supported (K, the fit-free contrast, not the fitted T₋/T₊) |
| P2e, plateau table | wrong if > 2 of 10 miss by > 0.1 at any frequency | 3 or 4 of 10 miss in four of six (W, ω_c) cells; the misses are 311, 316, 314 (W = 0), and 315 at 5.0 (0.76–0.83 against 0.94); +X and −X differ by > 2 % in 4–5 seeds | **fails** |
| P2f, tail ratio | W = 5, 10: on 1.4–1.9, 5.0 ≥ 3.0, wings 1.1–1.3; W = 0: on 1.2–1.5 | W = 10: 1.55/1.70, wings 1.12/1.07; W = 5: 1.46/1.57, wings 1.30/1.27; W = 0: 1.80/1.80, wings 1.69/1.60 | holds at W = 5, 10; W = 0 on-resonance above range and close to its wings (low-confidence part) |

Not scored here: E011 item 3 (diagonal against off-diagonal) goes to F10 step g; item 4 (bond energies) to step h.

**Reading.** Drive holds for the five weakly coupled seeds: the hole follows ω_c, sits at ω_c, and appears only
where the bath was cooled. My own statistic says the same (F10_hole_table.md: A/9 = 9, 7, 8, 9, 9 for
309/310/312/315/317 at W = 10, zero for the rest). r314 at W = 10 is the exception: its dip moves with ω_c at a
displaced position (3.86, about 4.5, 5.64 MHz for ω_c = 3, 4, 5). That is what Shift predicted (3.71, 4.57, 5.47),
so by E013's own rule Shift holds for this seed. My statistic, centred at −ω_c, cannot see it, and my edge scan
(F10_E033) saw r314's structure near 4.3–6 MHz as an edge. The probe resonance is pinned to Ω_d = Ω_c (P2a) but
is wider than Fourier-limited at 3.0 MHz, and the plateau formula misses the strongly coupled seeds.
"""


def verdict(D: float, sig: float, p75: float, p90: float) -> str:
    if sig > 0.1:
        return "unmeasurable"
    if D >= 0.05 and D >= 3 * sig and D > p90:
        return "dip"
    if D < 2 * sig or D < p75:
        return "absent"
    return "inconclusive"


def evaluate(s0: np.ndarray, s1: np.ndarray, centre: float, wc: float) -> dict:
    D, sig = E.depth(s0, s1, centre, boot=400)
    xs = [x for x in np.arange(2.0, 11.01, 0.5) if abs(x - centre) >= 1.2 and abs(x - wc) >= 1.2]
    Dc = np.array([E.depth(s0, s1, x)[0] for x in xs])
    p75, p90 = np.percentile(Dc, [75, 90])
    return {"D": D, "sigma": sig, "p75": float(p75), "p90": float(p90), "verdict": verdict(D, sig, p75, p90)}


def main() -> None:
    sp = {}
    for W in E.WS:
        tau, Cd = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        for wc in (3.0, 4.0, 5.0):
            if wc == 4.0:
                C = Cd
            else:
                t2, C1 = read_dir(os.path.join(RES, f"nv_field_autocorr_L17_W{W}_Oc{OC[wc]}_s1"), [0])
                assert np.array_equal(tau, t2)
                C = np.concatenate([Cd[:, :, :1], C1], axis=2)            # (10, 50, 2, n_tau): [C0, C1]
            for k, r in enumerate(SEEDS):
                sp[W, wc, r] = E.spectra(C[k], tau, -1)                    # cooling side (s0, s1)
    res = {}

    def ev(W, wc, r, c):
        key = (W, wc, r, c)
        if key not in res:
            s0, s1 = sp[W, wc, r]
            res[key] = evaluate(s0, s1, c, wc)
        return res[key]

    def cell(q):
        return f"{q['D']:+.3f}±{q['sigma']:.3f} {q['verdict']}"

    L = ["# F10 step f: E013 (hole) and E011 item 2 (probe) against the data", "",
         "My tables first: `F10_hole_table.md` (f084a5e), `F10_E049_table.md` (e57e802). E011 and E013 were opened "
         "after f084a5e. E013 lines use E013's own statistic and classes (E010 code, unchanged).", ""]

    # A1
    L += ["## A1. Weak seeds at centre ω_c", "", "| Seed | W | 3.0 MHz | 5.0 MHz | 4.0 MHz (reference, same code) |",
          "|---|---|---|---|---|"]
    a1 = {3.0: [], 5.0: []}
    for r in WEAK:
        for W in E.WS:
            q3, q5, q4 = ev(W, 3.0, r, 3.0), ev(W, 5.0, r, 5.0), ev(W, 4.0, r, 4.0)
            L.append(f"| r{r} | {W} | {cell(q3)} | {cell(q5)} | {cell(q4)} |")
            if W > 0:
                a1[3.0].append(q3)
                a1[5.0].append(q5)
    for wc in (3.0, 5.0):
        v = [q["verdict"] for q in a1[wc]]
        npos = sum(q["D"] > 0 for q in a1[wc])
        L.append(f"\n{wc} MHz, W = 5 and 10 (10 cases): dip {v.count('dip')}, absent {v.count('absent')}, "
                 f"inconclusive {v.count('inconclusive')}, D > 0 in {npos}. Predicted ≥ 4 dip, ≤ 3 absent, ≥ 8 positive; "
                 "wrong if ≤ 2 dip or < 6 positive.")
    sub = {wc: [ev(W, wc, r, wc) for r in (309, 310) for W in (5, 10)] for wc in (3.0, 5.0)}
    L.append("309, 310 at W = 5, 10: " + "; ".join(
        f"{wc}: dip {sum(q['verdict'] == 'dip' for q in sub[wc])}/4, D in "
        f"[{min(q['D'] for q in sub[wc]):+.3f}, {max(q['D'] for q in sub[wc]):+.3f}]" for wc in (3.0, 5.0))
        + " (predicted 0.10–0.25, dip in ≥ 3 of 4).")
    sub2 = {wc: [ev(W, wc, r, wc) for r in (312, 315, 317) for W in (5, 10)] for wc in (3.0, 5.0)}
    L.append("312, 315, 317 at W = 5, 10: " + "; ".join(
        f"{wc}: D > 0 in {sum(q['D'] > 0 for q in sub2[wc])}/6, dip or inconclusive in "
        f"{sum(q['verdict'] in ('dip', 'inconclusive') for q in sub2[wc])}/6" for wc in (3.0, 5.0))
        + " (predicted ≥ 5 positive, ≥ 4 dip or inconclusive).")
    w0 = [ev(0, wc, r, wc) for r in (309, 310) for wc in (3.0, 5.0)]
    L.append("W = 0, 309 and 310 (4 cases): D " + ", ".join(f"{q['D']:+.3f} {q['verdict']}" for q in w0)
             + " (predicted 0.05–0.17, not absent in ≥ 3).")

    # A2
    L += ["", "## A2. Hole only where cooled: weak seeds at 5.0 in the 3.0 spectrum and at 3.0 in the 5.0 spectrum", ""]
    for wc, c in ((3.0, 5.0), (5.0, 3.0)):
        qs = [ev(W, wc, r, c) for r in WEAK for W in (5, 10)]
        v = [q["verdict"] for q in qs]
        L.append(f"- cooled {wc}, centre {c}: dip {v.count('dip')} of 10 (predicted ≤ 1; wrong if ≥ 3). D: "
                 + ", ".join(f"{q['D']:+.3f}" for q in qs))

    # A3
    L += ["", "## A3. Depth against frequency and W", ""]
    rat = []
    for r in (309, 310):
        for W in (5, 10):
            ref = ev(W, 4.0, r, 4.0)["D"]
            for wc in (3.0, 5.0):
                rat.append((r, W, wc, ev(W, wc, r, wc)["D"] / ref))
    L.append("- 309, 310, W = 5, 10: D(ω_c)/D_ref(4.0) = " + ", ".join(f"r{r} W{W} {wc}: {x:.2f}" for r, W, wc, x in rat)
             + f". In 0.5–1.6: {sum(0.5 <= x <= 1.6 for *_, x in rat)} of {len(rat)}.")
    for wc in (3.0, 5.0):
        m = {W: np.mean([ev(W, wc, r, wc)["D"] for r in WEAK]) for W in E.WS}
        L.append(f"- mean D of the five at {wc}: W = 0 {m[0]:+.3f}, W = 5 {m[5]:+.3f}, W = 10 {m[10]:+.3f}; "
                 f"W0/W10 = {m[0] / m[10]:.2f} (predicted 0.3–0.7), W5/W10 = {m[5] / m[10]:.2f} (within 30 %).")

    # A4
    L += ["", "## A4. r314: the separating test", ""]
    q371 = {W: ev(W, 3.0, 314, 3.71) for W in E.WS}
    q470 = {W: ev(W, 3.0, 314, 4.70) for W in E.WS}
    q547 = {W: ev(W, 5.0, 314, 5.47) for W in E.WS}
    L.append("| W | cooled 3.0, centre 3.71 | cooled 3.0, centre 4.70 | cooled 5.0, centre 5.47 | at ω_c: 3.0 / 5.0 |")
    L.append("|---|---|---|---|---|")
    for W in E.WS:
        L.append(f"| {W} | {cell(q371[W])} | {cell(q470[W])} | {cell(q547[W])} | "
                 f"{ev(W, 3.0, 314, 3.0)['verdict']} / {ev(W, 5.0, 314, 5.0)['verdict']} |")
    pos = {}
    for wc, lo in ((3.0, 3.2), (5.0, 5.2)):
        s0, s1 = sp[10, wc, 314]
        sm = E.smooth_ratio(s0, s1, 0.2)
        m = (E.OM >= lo) & (E.OM <= wc + 1.3)
        pos[wc] = float(E.OM[m][np.argmin(sm[m])])
    L.append(f"\nPosition check (minimum of S₁/S₀ smoothed over 0.2 MHz, ω_c + 0.2 to ω_c + 1.3), W = 10: "
             f"{pos[3.0]:.2f} (cooled 3.0; Shift needs 3.71 ± 0.25), {pos[5.0]:.2f} (cooled 5.0; Shift needs 5.47 ± 0.25).")
    nd = sum(ev(W, wc, 314, wc)["verdict"] == "dip" for W in E.WS for wc in (3.0, 5.0))
    L.append(f"r314 at centre ω_c: {nd} dip of 6 (wrong if ≥ 2).")

    # A5, A6
    L += ["", "## A5. r311, r313, r316, r318 at centre ω_c (24 cases)", ""]
    qs = [(r, W, wc, ev(W, wc, r, wc)) for r in (311, 313, 316, 318) for W in E.WS for wc in (3.0, 5.0)]
    L.append(f"dip in {sum(q['verdict'] == 'dip' for *_, q in qs)} of 24 (wrong if ≥ 2): " + "; ".join(
        f"r{r} W{W} {wc}: {q['verdict']}" for r, W, wc, q in qs if q["verdict"] != "absent"))
    L += ["", "## A6. r318 at centre 7.95 in the spectrum cooled at 5.0", ""]
    L.append("; ".join(f"W = {W}: {cell(ev(W, 5.0, 318, 7.95))}" for W in E.WS) + " (Drive: no dip; dip in ≥ 2 W counts for Shift).")

    # E011 item 2
    M = json.load(open(os.path.join(REPO, "autoresearch", "reports", "F10_E049_numbers.json")))
    DEL = np.array(M["delta_3_5"])
    L += ["", "## E011 item 2: probe resonance (blocks B + C, fit-free tail ratio)", ""]
    for W in (5, 10):
        for wc in (3.0, 5.0):
            q = M[f"W{W}_c{wc}"]
            TR = np.array(q["TR"])
            arg = [float(DEL[int(np.nanargmax(np.where(np.isfinite(TR[SEEDS.index(r)]), TR[SEEDS.index(r)], -np.inf)))]) for r in WEAK]
            L.append(f"- P2a, W = {W}, {wc} MHz: offset of the maximum of TR in the five sharp seeds: {arg} "
                     f"(wrong if non-zero in ≥ 3).")
    L.append("- P2b line shape: E011 predicts the excess at ±0.0125 / ±0.0375 MHz = 0.58 / 0.02 of the peak (Fourier "
             "limit); wrong if > 0.25 at ±0.0375 or < 0.3 at ±0.0125. Measured (F10_E049_compare.md, W = 10, weak five): "
             "0.72–0.78 / 0.24–0.35 at 3.0 MHz, 0.66–0.72 / 0.23–0.27 at 5.0 MHz.")
    for W in (5, 10):
        k5 = {wc: M[f"W{W}_c{wc}"]["K"] for wc in (3.0, 5.0)}
        L.append(f"- P2c, W = {W}: r311, r314 K at 5.0 MHz = {k5[5.0][2]:.2f}, {k5[5.0][5]:.2f} (wrong if > 3).")
    for W in (0, 5, 10):
        med = {wc: float(np.nanmedian(M[f"W{W}_c{wc}"]["TR_on"])) for wc in (3.0, 5.0)}
        wing = {wc: float(np.nanmedian(M[f"W{W}_c{wc}"]["TR_off_median"])) for wc in (3.0, 5.0)}
        L.append(f"- P2f, W = {W}: median TR on resonance over ten seeds {med[3.0]:.2f} (3.0), {med[5.0]:.2f} (5.0); "
                 f"wing median {wing[3.0]:.2f}, {wing[5.0]:.2f}. Predicted 1.4–1.9 on, 5.0 ≥ 3.0, wings 1.1–1.3 "
                 "(W = 5, 10); 1.2–1.5 on at W = 0.")
    # P2d: contrast order 5.0 >= 4.0 >= 3.0, per seed, measured by K (on-resonance TR over median off-resonance TR)
    for W in (5, 10):
        K = {wc: np.array(M[f"W{W}_c{wc}"]["K"]) for wc in (3.0, 4.0, 5.0)}
        ok = [r for k, r in enumerate(SEEDS) if r in WEAK and K[5.0][k] >= K[4.0][k] >= K[3.0][k]]
        L.append(f"- P2d, W = {W}, K at 3.0 / 4.0 / 5.0 in the five sharp seeds: "
                 + ", ".join(f"r{r} {K[3.0][k]:.2f}/{K[4.0][k]:.2f}/{K[5.0][k]:.2f}" for k, r in enumerate(SEEDS) if r in WEAK)
                 + f". Order 5.0 ≥ 4.0 ≥ 3.0 in {len(ok)} of 5; K(3.0)/K(4.0) = "
                 + ", ".join(f"{K[3.0][k] / K[4.0][k]:.2f}" for k, r in enumerate(SEEDS) if r in WEAK)
                 + "; K(5.0)/K(4.0) = " + ", ".join(f"{K[5.0][k] / K[4.0][k]:.2f}" for k, r in enumerate(SEEDS) if r in WEAK)
                 + " (guess 0.6–1.0 and 1.0–1.5).")
    # P2e: plateau = c_pred - 0.28 c_pred (1 - c_pred), +-0.04, +X and -X equal to 2 %; at delta = 0
    CP = {3.0: [0.937, 0.876, 0.501, 0.869, 0.039, 0.502, 0.892, 0.065, 0.877, 0.255],
          5.0: [0.975, 0.948, 0.704, 0.943, 0.100, 0.708, 0.954, 0.160, 0.946, 0.444]}
    i0 = int(np.where(DEL == 0.0)[0][0])
    L += ["", "P2e plateau at δ = 0 (c = x(2 μs)), predicted c_pred − 0.28·c_pred(1 − c_pred):", "",
          "| W | ω_c | per seed 309…318: measured c₊ (predicted) | misses > 0.1 | c₋/c₊ − 1 > 2 % |", "|---|---|---|---|---|"]
    for W in E.WS:
        for wc in (3.0, 5.0):
            q = M[f"W{W}_c{wc}"]
            cp, cm = np.array(q["c_p"])[:, i0], np.array(q["c_m"])[:, i0]
            pr = np.array([c - 0.28 * c * (1 - c) for c in CP[wc]])
            miss = int(np.sum(np.abs(cp - pr) > 0.1))
            asym = int(np.sum(np.abs(cm / cp - 1) > 0.02))
            L.append(f"| {W} | {wc} | " + ", ".join(f"{a:.2f} ({b:.2f})" for a, b in zip(cp, pr)) + f" | {miss} of 10 | {asym} of 10 |")
    L += ["", VERDICT]
    txt = "\n".join(L)
    open(os.path.join(REPO, "autoresearch", "reports", "F10_E011_E013_compare.md"), "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
