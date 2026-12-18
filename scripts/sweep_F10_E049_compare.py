#!/usr/bin/env python3
"""F10 step d: measured tail and plateau ratios (F10_E049_numbers.json, committed e57e802 before the prediction was
opened) against the Theorist's E049 prediction (E049_theorist_numbers.json), line by line as in E049_theorist.md.

Choices made here, after opening the prediction (listed in the report):
    seeds with a tail     = the eight 309-312, 314, 315, 317, 318 (E049's set), minus any without a measured decaying
                            tail (kappa_+ > 0 and kappa_- > 0 at delta = 0) at that W and frequency
    GR0                   = the Theorist's R at the same delta
    share of the peak at d = mean over +-d of (TR(d) - TR_off) / (TR(0) - TR_off), TR_off = median of the 4 off points
    measured plateau      = (c_+ + c_-) / 2 on resonance
Output: autoresearch/reports/F10_E049_compare.md (stdout too)
"""

import json
import os

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REP = os.path.join(REPO, "autoresearch", "reports")
M = json.load(open(os.path.join(REP, "F10_E049_numbers.json")))
P = json.load(open(os.path.join(REP, "E049_theorist_numbers.json")))
SEEDS = M["seeds"]
EIGHT = [309, 310, 311, 312, 314, 315, 317, 318]
FIVE = [309, 310, 312, 315, 317]
TILT = [311, 314, 318]
DEL = np.array(M["delta_3_5"])
ON, OFF = 4, [0, 1, 7, 8]
assert np.allclose(DEL, P["delta"])


def m(W: int, c: float) -> dict:
    return M[f"W{W}_c{c}"]


def p(W: int, c: float) -> dict:
    return P[f"wc{int(c)}_W{W}"]


def has_tail(W: int, c: float, r: int) -> bool:
    return bool(m(W, c)["decaying"][SEEDS.index(r)])


def share(W: int, c: float, r: int, d: float) -> float:
    TR = np.array(m(W, c)["TR"])[SEEDS.index(r)]
    off = np.median(TR[OFF])
    j = [int(np.argmin(np.abs(DEL - s * d))) for s in (-1, 1)]
    return float(np.mean([(TR[i] - off) / (TR[ON] - off) for i in j]))


def main() -> None:
    L = ["# F10 step d: E049 prediction against the measured tail and plateau ratios", "",
         "Measured table committed as e57e802 (`F10_E049_table.md`) before `E049_theorist.*` was opened.", ""]
    v = []

    # (i) tail / GR0 on resonance
    L += ["## (i) Tail ratio on resonance over GR0, median over seeds with a tail", "",
          "| W | 3.0 MHz: median (n) | 5.0 MHz | expected | wrong if outside | per seed within ±30 % (W = 10) |",
          "|---|---|---|---|---|---|"]
    med_on = {}
    for W in (0, 5, 10):
        cells, within = [], []
        for c in (3.0, 5.0):
            rs = [r for r in EIGHT if has_tail(W, c, r)]
            ratio = [m(W, c)["TR_on"][SEEDS.index(r)] / np.array(p(W, c)["R"])[SEEDS.index(r)][ON] for r in rs]
            med_on[W, c] = float(np.median([m(W, c)["TR_on"][SEEDS.index(r)] for r in rs]))
            cells.append(f"{np.median(ratio):.2f} ({len(rs)})")
            within.append(sum(abs(x - 1) <= 0.3 for x in ratio))
            v.append((W, c, float(np.median(ratio))))
        exp, rng = {10: ("1.04", "0.85–1.25"), 5: ("1.06", "0.85–1.30"), 0: ("1.34 (iv)", "< 1.10 at both or > 1.8")}[W]
        L.append(f"| {W} | {cells[0]} | {cells[1]} | {exp} | {rng} | " + (f"{within[0]} / {within[1]} of n" if W == 10 else "") + " |")
    L += ["", "Seed median of the measured tail ratio on resonance (3.0 / 5.0 MHz): " + "; ".join(
        f"W = {W}: {med_on[W, 3.0]:.2f} / {med_on[W, 5.0]:.2f}" for W in (0, 5, 10))
        + ". Wrong if at W = 10 the 5.0 value is below the 3.0 value by more than 0.1.", ""]

    # (ii) weak five peak, W = 10
    L += ["## (ii) Weak five at W = 10", "", "| | 3.0 MHz | 5.0 MHz | expected | wrong if |", "|---|---|---|---|---|"]
    k5 = {c: float(np.median([m(10, c)["K"][SEEDS.index(r)] for r in FIVE])) for c in (3.0, 5.0)}
    off5 = {c: float(np.median([m(10, c)["TR_off_median"][SEEDS.index(r)] for r in FIVE])) for c in (3.0, 5.0)}
    L.append(f"| tail K, median | {k5[3.0]:.2f} | {k5[5.0]:.2f} | 1.3–1.6 | < 1.2 or > 1.8 at either |")
    L.append(f"| tail ratio off resonance, median | {off5[3.0]:.2f} | {off5[5.0]:.2f} | 1.00–1.15 | > 1.25 |")
    L.append("")

    # (iii) tilted seeds, W = 10
    L += ["## (iii) Tilted seeds 311, 314, 318 at W = 10: tail K", "", "| Seed | 3.0 MHz | 5.0 MHz | GR2 on res. (3.0 / 5.0) | TR on res. (3.0 / 5.0) |",
          "|---|---|---|---|---|"]
    low = {3.0: 0, 5.0: 0}
    for r in TILT:
        k = SEEDS.index(r)
        row = [f"r{r}"]
        for c in (3.0, 5.0):
            if has_tail(10, c, r):
                K = m(10, c)["K"][k]
                low[c] += K < 1.10
                row.append(f"{K:.2f}")
            else:
                row.append("no tail")
        row.append(f"{np.array(p(10, 3.0)['GR2'])[k][ON]:.2f} / {np.array(p(10, 5.0)['GR2'])[k][ON]:.2f}")
        row.append(f"{m(10, 3.0)['TR_on'][k]:.2f} / {m(10, 5.0)['TR_on'][k]:.2f}")
        L.append("| " + " | ".join(row) + " |")
    L += ["", f"K < 1.10: {low[3.0]} of 3 at 3.0 MHz, {low[5.0]} of 3 at 5.0 MHz (wrong if 2 of 3 at either). "
          "Expected 1.2–1.5.", ""]

    # (iv) W = 0 extra lines
    L += ["## (iv) W = 0", ""]
    offW0 = {c: [m(0, c)["TR_off_median"][SEEDS.index(r)] for r in FIVE] for c in (3.0, 5.0)}
    L.append("Weak five, tail ratio off resonance (expected 1.2–1.45 at 3.0, 1.3–1.7 at 5.0; none within 0.05 of 1): "
             + "; ".join(f"{c} MHz " + ", ".join(f"{x:.2f}" for x in offW0[c]) for c in (3.0, 5.0)))
    kw0 = {c: {r: m(0, c)["K"][SEEDS.index(r)] for r in (309, 310, 312, 317)} for c in (3.0, 5.0)}
    L.append("Tail K at W = 0 (expected 1.15–1.4 in 309, 310; below 1.15 in 312, 317): " + "; ".join(
        f"{c} MHz " + ", ".join(f"r{r} {x:.2f}" for r, x in kw0[c].items()) for c in (3.0, 5.0)))
    L.append("")

    # 3. width
    L += ["## 3. Peak width at W = 10: share of the peak height left at ±0.0125 and ±0.0375 MHz", "",
          "| Seed | 3.0: ±0.0125 / ±0.0375 | predicted | 5.0: ±0.0125 / ±0.0375 | predicted |", "|---|---|---|---|---|"]
    sh = {}
    for r in FIVE + TILT:
        k = SEEDS.index(r)
        row = [f"r{r}"]
        for c in (3.0, 5.0):
            if has_tail(10, c, r):
                a, b = share(10, c, r, 0.0125), share(10, c, r, 0.0375)
                sh[r, c] = b
                row.append(f"{a:.2f} / {b:.2f}")
            else:
                row.append("no tail")
            q = p(10, c)
            row.append(f"{q['share_0125'][k]:.2f} / {q['share_0375'][k]:.2f}")
        L.append("| " + " | ".join(row) + " |")
    w5 = {c: float(np.median([sh[r, c] for r in FIVE])) for c in (3.0, 5.0)}
    wider = sum(sh.get((r, 3.0), -9) > w5[3.0] for r in TILT)
    L += ["", f"Weak-five median share at ±0.0375: {w5[3.0]:.2f} (3.0), {w5[5.0]:.2f} (5.0). Wrong if outside 0.12–0.45, "
          f"or if they differ by more than 0.12. Tilted seeds wider than that at 3.0 MHz: {wider} of 3 (wrong if fewer than 2).", ""]

    # 4. no decaying tail
    L += ["## 4. Seeds without a decaying tail at δ = 0", ""]
    for c in (3.0, 5.0):
        L.append(f"- {c} MHz: " + "; ".join(f"W = {W}: {[r for r in SEEDS if not has_tail(W, c, r)]}" for W in (0, 5, 10)))
    km = {(W, c): np.array(m(W, c)["k_m"]) for W in (0, 5, 10) for c in (3.0, 5.0)}
    weak_neg = [(r, W, c) for W in (0, 5, 10) for c in (3.0, 5.0) for r in FIVE if (km[W, c][SEEDS.index(r)] <= 0).any()]
    t313 = [(W, c, round(m(W, c)["TR_on"][SEEDS.index(313)], 2), bool(km[W, c][SEEDS.index(313)][ON] > 0))
            for W in (0, 5, 10) for c in (3.0, 5.0)]
    L += [f"- Weak-tilt seed with κ₋ ≤ 0 at any probe frequency: {weak_neg if weak_neg else 'none'}.",
          f"- r313 (W, frequency, TR on, κ₋ > 0): {t313}. Wrong if TR in 1–2 with κ₋ > 0 at both frequencies.", ""]

    # 5. plateau
    L += ["## 5. Plateau and plateau ratio on resonance", "",
          "| Seed | W | 3.0: plateau meas. / pred., c₋/c₊ | 5.0: plateau meas. / pred., c₋/c₊ |", "|---|---|---|---|"]
    bad_plateau = 0
    for r in TILT + FIVE:
        k = SEEDS.index(r)
        for W in (0, 5, 10):
            row = [f"r{r}", str(W)]
            for c in (3.0, 5.0):
                q = m(W, c)
                pl = 0.5 * (q["c_p"][k][ON] + q["c_m"][k][ON])
                pp = np.atleast_1d(np.array(p(W, c)["c_pred"])[k])
                pp = float(pp[ON] if pp.size > 1 else pp[0])
                if r in FIVE and abs(pl - pp) > 0.10:
                    bad_plateau += 1
                row.append(f"{pl:.2f} / {pp:.2f}, {q['PR_on'][k]:.3f}")
            L.append("| " + " | ".join(row) + " |")
    pr311 = min(min(m(W, c)["PR"][SEEDS.index(311)]) for W in (0, 5, 10) for c in (3.0, 5.0))
    weak_hi = sorted({r for r in FIVE for W in (0, 5, 10) for c in (3.0, 5.0) if m(W, c)["PR_on"][SEEDS.index(r)] > 1.02})
    k314 = SEEDS.index(314)
    ok314 = all(m(0, c)["PR_on"][k314] > max(m(5, c)["PR_on"][k314], m(10, c)["PR_on"][k314]) for c in (3.0, 5.0))
    L += ["", f"- 311 minimum c₋/c₊ over all W, frequencies and δ: {pr311:.3f} (wrong if below 1.05).",
          f"- 314 at W = 0 above its W = 5 and 10 values at both frequencies: {ok314}.",
          f"- Weak five with c₋/c₊ > 1.02 on resonance anywhere: {weak_hi} (wrong if 2 or more).",
          f"- Weak-five (seed, W, frequency) cells with |plateau − predicted| > 0.10: {bad_plateau} of 30.", ""]
    txt = "\n".join(L)
    open(os.path.join(REP, "F10_E049_compare.md"), "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
