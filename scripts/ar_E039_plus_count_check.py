#!/usr/bin/env python3
"""Autoresearch E039 parts 1-2: + counts of the rebuilt reset outcomes against the sum of prob_X, a per-trajectory
check of the labels through the s(T) split, and the N6 figure.

Data: traj_conv (../MBC_dynamite_gpu/results), r312/r313, block 1 (inits 14-513) and block 2 (514-1013).
Resets: reset 2 (offset 0, prob_X from cycle 1 E_NV(T)); reset 3 fresh (offset 30000, from cycle 2); reset 3 reused
(offset 0, block 1 only). Rebuild as scripts/ar_E029_echo_by_reset_outcome.py (code 92dbfbf: prob_X
dynamite_simulation.py:501, draw :509-510, seed init_state_seed + offset :1932, NV energy (Omega/sqrt2) sigma_x :703).
Counts: n+ against sum prob_X, binomial error sqrt(sum p(1-p)). The same uniforms u serve both seeds (they depend
on the init seed and offset only), so the two seeds of one (block, offset) are not independent; the u-set itself is
tested (KS against uniform, and the count u < 0.15 / u < 0.47 for any p).
Label check: s(T) = 1e3 (E(T) - 2E(T-2) + E(T-4)) of the cycle that follows the reset; a trajectory is a misfit if
its s(T) is nearer the mean of the other outcome group.
Outputs: autoresearch/reports/E039_numbers.json, autoresearch/figures/N6_reused_draw_histories.png.
"""

import json
import os
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import kstest  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "scripts"))
from ar_E029_echo_by_reset_outcome import H_X, read_block  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

BLOCKS = {1: "", 2: "_initseed514"}
# (label, cycle whose E(T) gives prob_X, cycle that follows the reset, offset, blocks)
RESETS = (("reset 2", "cycle1", "cycle2", 0, (1, 2)), ("reset 3 fresh", "cycle2", "cycle3_seedfix", 30000, (1, 2)),
          ("reset 3 reused", "cycle2", "cycle3", 0, (1,)))


def sT(E: dict, inits: list) -> np.ndarray:
    Em = np.array([E[i] for i in inits])
    return 1e3 * (Em[:, -1] - 2 * Em[:, -2] + Em[:, -3])


def main() -> None:
    out, cache = {"counts": [], "useset": []}, {}
    for b, suf in BLOCKS.items():
        for lab, prev, nxt, off, bl in RESETS:
            if b not in bl:
                continue
            u = None
            for seed in (312, 313):
                Ep, _ = read_block(prev, suf, seed)
                En, _ = read_block(nxt, suf, seed)
                inits = sorted(Ep)
                assert sorted(En) == inits and len(inits) == 500
                p = np.clip((1 + np.array([Ep[i][-1] for i in inits]) / H_X) / 2, 0, 1)
                u = np.array([np.random.default_rng(i + off).random() for i in inits])
                plus = u < p
                n, mu, sd = int(plus.sum()), float(p.sum()), float(np.sqrt((p * (1 - p)).sum()))
                s = sT(En, inits)
                mp, mm = s[plus].mean(), s[~plus].mean()
                mis = int((np.abs(s[plus] - mp) > np.abs(s[plus] - mm)).sum() + (np.abs(s[~plus] - mm) > np.abs(s[~plus] - mp)).sum())
                gap = float(min(s[plus].min() - s[~plus].max(), 0) if mp > mm else min(s[~plus].min() - s[plus].max(), 0))
                row = {"block": b, "reset": lab, "seed": seed, "n_plus": n, "sum_p": mu, "err": sd, "z": (n - mu) / sd,
                       "s_mean_plus": float(mp), "s_mean_minus": float(mm), "s_sd_plus": float(s[plus].std()),
                       "s_sd_minus": float(s[~plus].std()), "misfits": mis,
                       "groups_overlap": gap < 0, "min_gap_kHz": float(s[plus].min() - s[~plus].max()) if mp > mm else float(s[~plus].min() - s[plus].max())}
                out["counts"].append(row)
                cache[b, lab, seed] = (u, p, plus)
                print(f"block {b} {lab:<14} r{seed}: n+ {n:3d} vs {mu:6.1f} +- {sd:4.1f} (z {row['z']:+.2f}); s(T) + {mp:+8.1f} (sd {row['s_sd_plus']:.1f}), "
                      f"- {mm:+8.1f} (sd {row['s_sd_minus']:.1f}); misfits {mis}; separation {row['min_gap_kHz']:+.1f} kHz")
            if lab != "reset 3 reused":
                ks = kstest(u, "uniform")
                out["useset"].append({"block": b, "offset": off, "ks_p": float(ks.pvalue), "n_u_lt_0.15": int((u < 0.15).sum()),
                                      "n_u_lt_0.47": int((u < 0.47).sum()), "mean_u": float(u.mean())})
                print(f"   u-set block {b}, offset {off}: KS p {ks.pvalue:.3f}; u < 0.15: {(u < 0.15).sum()} (exp 75.0 +- 8.0); "
                      f"u < 0.47: {(u < 0.47).sum()} (exp 235 +- 11.2); mean u {u.mean():.4f}")
    # reset 3 fresh: s(T) of cycle 3 carries both outcomes (E029), so test the labels against the 4 joint groups
    out["joint"] = []
    for b, suf in BLOCKS.items():
        for seed in (312, 313):
            _, _, s2 = cache[b, "reset 2", seed]
            _, _, s3 = cache[b, "reset 3 fresh", seed]
            En, _ = read_block("cycle3_seedfix", suf, seed)
            s = sT(En, sorted(En))
            g = 2 * s2.astype(int) + s3.astype(int)
            means = {k: s[g == k].mean() for k in range(4) if (g == k).any()}
            near = np.array([min(means, key=lambda k: abs(x - means[k])) for x in s])
            mis = int((near != g).sum())
            out["joint"].append({"block": b, "seed": seed, "misfits": mis,
                                 "means": {str(k): float(v) for k, v in means.items()},
                                 "sds": {str(k): float(s[g == k].std()) for k in means}, "n": {str(k): int((g == k).sum()) for k in means}})
            print(f"joint (s2, s3) block {b} r{seed}: misfits {mis}/500; means (--, -+, +-, ++) "
                  + " ".join(f"{means.get(k, np.nan):+.1f}(sd {s[g == k].std() if (g == k).any() else np.nan:.1f}, n {(g == k).sum()})" for k in range(4)))
    c = out["counts"]
    zs = np.array([r["z"] for r in c])
    tot_n = sum(r["n_plus"] for r in c); tot_mu = sum(r["sum_p"] for r in c); tot_sd = np.sqrt(sum(r["err"] ** 2 for r in c))
    fresh = [r for r in c if r["reset"] != "reset 3 reused"]
    fn = sum(r["n_plus"] for r in fresh); fmu = sum(r["sum_p"] for r in fresh); fsd = np.sqrt(sum(r["err"] ** 2 for r in fresh))
    out["pooled_all_naive"] = {"n": tot_n, "mu": tot_mu, "sd": float(tot_sd), "z": float((tot_n - tot_mu) / tot_sd)}
    out["pooled_independent_draws_naive"] = {"n": fn, "mu": fmu, "sd": float(fsd), "z": float((fn - fmu) / fsd)}
    print(f"\npooled, all {len(c)} entries (seeds share u, reused shares u with reset 2): n+ {tot_n} vs {tot_mu:.1f} +- {tot_sd:.1f}, z {(tot_n - tot_mu) / tot_sd:+.2f}")
    print(f"pooled, reset 2 and reset 3 fresh, both blocks and seeds: n+ {fn} vs {fmu:.1f} +- {fsd:.1f}, z {(fn - fmu) / fsd:+.2f}")
    print(f"total misfits over all entries: {sum(r['misfits'] for r in c)} of {500 * len(c)}")
    with open(os.path.join(REPO, "autoresearch", "reports", "E039_numbers.json"), "w") as fh:
        json.dump(out, fh, indent=1)

    # figure
    e34 = json.load(open(os.path.join(REPO, "autoresearch", "reports", "E034_numbers.json")))
    use_style()
    fig, axes = plt.subplots(2, 2, figsize=(8.4, 6.2), squeeze=False)
    hist = ["++", "+-", "-+", "--"]
    hlab = ["(+, +)", "(+, −)", "(−, +)", "(−, −)"]
    for j, seed in enumerate((312, 313)):
        ax = axes[0, j]
        d = e34[f"r{seed}"]
        x = np.arange(4)
        for k, (key, col, name) in enumerate((("reused", CRIMSON, "reused draw"), ("fresh", NAVY, "fresh draw"))):
            ax.bar(x + (k - 1) * 0.27, [d[key][h]["observed"] for h in hist], width=0.27, color=col, label=name)
        ax.bar(x + 0.27, [d["fresh"][h]["born"] for h in hist], width=0.27, color=GRAY, label="Born")
        ax.set_xticks(x)
        ax.set_xticklabels(hlab)
        ax.set_title(f"r{seed}")
        ax.set_xlabel("outcomes of resets 2 and 3")
        if j == 0:
            ax.set_ylabel("fraction of 500 trajectories")
            ax.legend(loc="upper left", fontsize=7)
        # bottom: prob_X of reset 3 against u
        ax = axes[1, j]
        u, p2, s2 = cache[1, "reset 2", seed]
        _, p3, _ = cache[1, "reset 3 reused", seed]
        lo, hi = p2.mean() - 0.12, p2.mean() + 0.12
        m = (u > lo) & (u < hi)
        ax.plot([lo, hi], [lo, hi], **GUIDE)
        ax.axvline(p2.mean(), color=GRAY, lw=0.7, ls=":")
        ax.plot(u[m & s2], p3[m & s2], "o", ms=4, color=CRIMSON, mec=edge(CRIMSON), mew=0.4, label="reset 2: +")
        ax.plot(u[m & ~s2], p3[m & ~s2], "o", ms=4, color=SKY, mec=edge(SKY), mew=0.4, label="reset 2: −")
        ax.set_xlim(lo, hi)
        ax.set_xlabel("draw $u$ of reset 2 = of reset 3")
        if j == 0:
            ax.set_ylabel(r"prob$_X$ at reset 3")
            ax.legend(loc="upper left", fontsize=7)
        ax.text(0.97, 0.05, "above the diagonal: + again", transform=ax.transAxes, ha="right", va="bottom", fontsize=7)
    fig.suptitle(r"traj_conv, $L$ = 17, $W$ = 10, block 1; dotted: mean prob$_X$ at reset 2")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "N6_reused_draw_histories.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
