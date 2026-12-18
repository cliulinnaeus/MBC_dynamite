#!/usr/bin/env python3
"""Autoresearch E030: the end-of-cycle echo when nobody reads the reset outcome (Born-weighted over outcomes).

Same data, statistic and outcome rebuild as scripts/ar_E029_echo_by_reset_outcome.py (traj_conv, r312 and r313,
W = 10, omega_c = 4.0 MHz; s(t) = 1e3 (E(t) - 2E(t-2) + E(t-4)) kHz of the NV energy).

Net s at time t of cycle k:
    cycle 2 (one reset):  sum_sigma2 P(sigma2) m(sigma2)                       minus the cycle 1 level
    cycle 3 fresh draws:  sum_{sigma2, sigma3} P(sigma2) P(sigma3 | sigma2) m(sigma2, sigma3)  minus the cycle 1 level
    P(+ at reset 2)            = mean over all trajectories of prob_X(reset 2)
    P(+ at reset 3 | sigma2)   = mean over the trajectories of group sigma2 of prob_X(reset 3)   (ratio estimator:
                                 group sigma2 is drawn with probability prob_X(reset 2), so its mean is Born-weighted)
    m(...)                     = mean s over the trajectories of that outcome group
Errors: (a) within-group sem with weights fixed; (b) weights: std over 2000 bootstrap resamples of the trajectories
with the group means fixed; (c) sem of the cycle 1 level. Total = (a) (+) (b) (+) (c).
Times: T = 200 us, and controls 160, 170, 180, 190 us (same groups).

Outputs: autoresearch/reports/E030_numbers.json, autoresearch/figures/I4_unread_echo_net.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E030_unread_echo.py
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
from ar_E029_echo_by_reset_outcome import H_X, read_block  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, edge, use_style  # noqa: E402

SEEDS = (312, 313)
BLOCKS = {"1": "", "2": "_initseed514"}
TIMES = (200.0, 160.0, 170.0, 180.0, 190.0)
N_BOOT = 2000
rng = np.random.default_rng(0)


def s_at(E: np.ndarray, times: np.ndarray, t: float) -> np.ndarray:
    """E (n, n_t) NV energy -> s(t) (n,) in kHz."""
    j = int(np.argmin(abs(times - t)))
    assert abs(times[j] - t) < 1e-9 and j >= 2
    return 1e3 * (E[:, j] - 2 * E[:, j - 1] + E[:, j - 2])


def load(seed: int, sufs: list[str]) -> dict:
    """Arrays over trajectories (blocks concatenated): E1, E2, E3 (n, n_t); p2, p3 (n,); o2, o3 (n,) bool (+X)."""
    acc = {k: [] for k in ("E1", "E2", "E3", "p2", "p3", "o2", "o3")}
    times = None
    for suf in sufs:
        c1, times = read_block("cycle1", suf, seed)
        c2, _ = read_block("cycle2", suf, seed)
        c3, _ = read_block("cycle3_seedfix", suf, seed)
        I = sorted(c3)
        assert sorted(c1) == sorted(c2) == I and len(I) == 500
        p2 = np.clip((1 + np.array([c1[i][-1] for i in I]) / H_X) / 2, 0, 1)
        p3 = np.clip((1 + np.array([c2[i][-1] for i in I]) / H_X) / 2, 0, 1)
        acc["o2"].append(np.array([np.random.default_rng(i).random() for i in I]) < p2)
        acc["o3"].append(np.array([np.random.default_rng(i + 30000).random() for i in I]) < p3)
        acc["p2"].append(p2)
        acc["p3"].append(p3)
        for k, c in (("E1", c1), ("E2", c2), ("E3", c3)):
            acc[k].append(np.array([c[i] for i in I]))
    d = {k: np.concatenate(v) for k, v in acc.items()}
    d["times"] = times
    return d


def weights(p2: np.ndarray, p3: np.ndarray, o2: np.ndarray) -> tuple[dict, dict]:
    """Born weights: one reset {sigma2: P}, two resets {(sigma2, sigma3): P}."""
    P2 = p2.mean()
    w1 = {True: P2, False: 1 - P2}
    w2 = {}
    for a in (True, False):
        q = p3[o2 == a].mean()
        w2[a, True], w2[a, False] = w1[a] * q, w1[a] * (1 - q)
    return w1, w2


def net(d: dict, t: float) -> dict:
    s1, s2, s3 = (s_at(d[k], d["times"], t) for k in ("E1", "E2", "E3"))
    o2, o3 = d["o2"], d["o3"]
    n = len(s1)
    c1, c1e = s1.mean(), s1.std(ddof=1) / np.sqrt(n)
    w1, w2 = weights(d["p2"], d["p3"], o2)
    m1 = {a: s2[o2 == a].mean() for a in w1}
    e1 = {a: s2[o2 == a].std(ddof=1) / np.sqrt((o2 == a).sum()) for a in w1}
    g = {(a, b): (o2 == a) & (o3 == b) for (a, b) in w2}
    m2 = {k: s3[m].mean() for k, m in g.items()}
    e2 = {k: s3[m].std(ddof=1) / np.sqrt(m.sum()) for k, m in g.items()}
    v1 = sum(w1[a] * m1[a] for a in w1)
    v2 = sum(w2[k] * m2[k] for k in w2)
    a1 = np.sqrt(sum((w1[a] * e1[a]) ** 2 for a in w1))
    a2 = np.sqrt(sum((w2[k] * e2[k]) ** 2 for k in w2))
    b1, b2 = [], []
    for _ in range(N_BOOT):
        ix = rng.integers(0, n, n)
        bw1, bw2 = weights(d["p2"][ix], d["p3"][ix], o2[ix])
        b1.append(sum(bw1[a] * m1[a] for a in bw1))
        b2.append(sum(bw2[k] * m2[k] for k in bw2))
    b1, b2 = float(np.std(b1)), float(np.std(b2))
    split1 = m1[True] - m1[False]
    return {"c1": float(c1), "c1_sem": float(c1e),
            "one": {"net": float(v1 - c1), "err_groups": float(a1), "err_weights": b1,
                    "err_total": float(np.sqrt(a1 ** 2 + b1 ** 2 + c1e ** 2)), "split": float(split1),
                    "P_plus": float(w1[True]), "frac_plus": float(o2.mean())},
            "two": {"net": float(v2 - c1), "err_groups": float(a2), "err_weights": b2,
                    "err_total": float(np.sqrt(a2 ** 2 + b2 ** 2 + c1e ** 2)),
                    "weights": {f"{'+' if a else '-'}{'+' if b else '-'}": float(w2[a, b]) for (a, b) in w2},
                    "means": {f"{'+' if a else '-'}{'+' if b else '-'}": float(m2[a, b]) for (a, b) in m2}}}


def main() -> None:
    out = {}
    for seed in SEEDS:
        for lab, sufs in (("block 1", [""]), ("block 2", ["_initseed514"]), ("pooled", ["", "_initseed514"])):
            d = load(seed, sufs)
            out[f"r{seed} {lab}"] = {f"t{t:g}": net(d, t) for t in TIMES}
    with open(os.path.join(REPO, "autoresearch", "reports", "E030_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    for key, row in out.items():
        q = row["t200"]
        o, w = q["one"], q["two"]
        print(f"{key:<16} cycle1 level {q['c1']:+.2f} ± {q['c1_sem']:.2f} | one reset: net {o['net']:+.2f} ± {o['err_total']:.2f}"
              f" (groups {o['err_groups']:.2f}, weights {o['err_weights']:.2f}); P+ {o['P_plus']:.3f} (sampled {o['frac_plus']:.3f});"
              f" split {o['split']:+.1f}; |net|/split {abs(o['net']) / abs(o['split']) * 100:.2f} %"
              f" | two resets: net {w['net']:+.2f} ± {w['err_total']:.2f} (groups {w['err_groups']:.2f}, weights {w['err_weights']:.2f})")
        ctl = [(row[f't{t:g}']['one']['net'], row[f't{t:g}']['two']['net']) for t in TIMES[1:]]
        print("                 controls 160-190, one / two: " + "  ".join(f"{a:+.2f}/{b:+.2f}" for a, b in ctl))

    use_style()
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 3.4), squeeze=False)
    for ax, seed in zip(axes[0], SEEDS):
        ax.axhline(0, **GUIDE)
        pooled = out[f"r{seed} pooled"]
        for nres, kk in ((1, "one"), (2, "two")):
            c = [pooled[f"t{t:g}"][kk]["net"] for t in TIMES[1:]]
            ax.fill_between([nres - 0.25, nres + 0.25], min(c), max(c), color=GRAY, alpha=0.25, lw=0,
                            label="control times 160–190 μs" if nres == 1 else None)
        q = pooled["t200"]
        ax.errorbar([0], [0], yerr=[q["c1_sem"]], fmt="o", ms=6, color=GRAY, mec=edge(GRAY), mew=0.6, elinewidth=0.8)
        for off, lab, col in ((-0.12, "block 1", NAVY), (0.0, "pooled", CRIMSON), (0.12, "block 2", NAVY)):
            q = out[f"r{seed} {lab}"]["t200"]
            x = [1 + off, 2 + off]
            y = [q["one"]["net"], q["two"]["net"]]
            e = [q["one"]["err_total"], q["two"]["err_total"]]
            ax.errorbar(x, y, yerr=e, fmt="o", ms=7 if lab == "pooled" else 5, color=col, mec=edge(col), mew=0.6,
                        elinewidth=0.8, mfc=col if lab == "pooled" else "white", zorder=4 if lab == "pooled" else 3,
                        label={"block 1": "block 1 and block 2", "pooled": "pooled", "block 2": None}[lab])
        ax.set_xticks([0, 1, 2])
        ax.set_xlim(-0.5, 2.5)
        ax.set_xlabel("resets before the cycle")
        ax.set_title(f"r{seed}")
    axes[0, 0].set_ylabel(r"net $s(T)$ (kHz)")
    axes[0, 0].legend(loc="lower left", fontsize=6.5)
    fig.suptitle(r"$L$ = 17, $W$ = 10, $\sqrt{2}\Omega_c$ = 4.0 MHz; Born-weighted over outcomes, minus cycle 1")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    path = os.path.join(REPO, "autoresearch", "figures", "I4_unread_echo_net.png")
    assert not os.path.exists(path)
    fig.savefig(path)
    print("wrote", path)


if __name__ == "__main__":
    main()
