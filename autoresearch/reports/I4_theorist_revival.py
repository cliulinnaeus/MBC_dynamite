"""I4 (Theorist): end-of-cycle revival statistic of the NV energy, with two controls. Existing data only.

Data: traj_conv runs (L = 17, W = 10, omega_c = 4.0 MHz, dt = 2 us, T = 200 us, 500 trajectories per seed and
cycle), read-only from the sibling repo MBC_dynamite_gpu/results. Statistic: s(t) = E(t) - [2 E(t-2) - E(t-4)],
E = NV energy, i.e. the departure of the last point from the straight line through the two before it.
Controls: (1) s(T) of cycle 1, where no reset precedes; (2) s(t) at the other times of the same cycle.

Usage:  MPLBACKEND=Agg ~/anaconda3/envs/py312/bin/python autoresearch/reports/I4_theorist_revival.py
"""
from __future__ import annotations

import glob
import json
import os
import sys

import h5py
import numpy as np

REPO = "/Users/cheliu/Documents/Code/MBC_dynamite"
ROOT = "/Users/cheliu/Documents/Code/MBC_dynamite_gpu/results"
sys.path.insert(0, REPO)
import matplotlib.pyplot as plt  # noqa: E402
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, SKY, edge, style_context  # noqa: E402

JOBS = [("1", "traj_conv_cycle1_W10_Omega2.828"), ("2", "traj_conv_cycle2_W10_Omega2.828"),
        ("3, reused draw", "traj_conv_cycle3_W10_Omega2.828"), ("3, fresh draw", "traj_conv_cycle3_seedfix_W10_Omega2.828")]
JOBS2 = [("1", "traj_conv_cycle1_W10_Omega2.828_initseed514"), ("2", "traj_conv_cycle2_W10_Omega2.828_initseed514"),
         ("3, fresh draw", "traj_conv_cycle3_seedfix_W10_Omega2.828_initseed514")]   # disjoint block, inits 514-1013
T0, T1 = 100.0, 198.0                                    # "other times" control range, us


def second_diff(job: str, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """s per trajectory and time, in kHz, shape (n_traj, n_t - 2); and the times t of each column."""
    E = []
    for f in sorted(glob.glob(f"{ROOT}/{job}/r{seed}_i*.h5")):
        with h5py.File(f, "r") as h:
            E.append(h["NV energy"][()]); t = h["times"][()]
    E = np.array(E)                                      # (n_traj, n_t), MHz
    return 1e3 * (E[:, 2:] - 2 * E[:, 1:-1] + E[:, :-2]), t[2:]


if __name__ == "__main__":
    res, curves = [], {}
    for seed in (312, 313):
        for lab, job in JOBS + JOBS2:
            blk = 2 if job.endswith("initseed514") else 1
            s, t = second_diff(job, seed)
            sd = s.std(0, ddof=1)                                # per-trajectory spread at each time, (n_t - 2,)
            m, se = s.mean(0), sd / np.sqrt(s.shape[0])
            oth = (t >= T0) & (t <= T1)
            res.append(dict(seed=seed, cycle=lab, block=blk, n=int(s.shape[0]), s_T=float(m[-1]), sem_T=float(se[-1]),
                            other_mean=float(m[oth].mean()), other_sd=float(m[oth].std(ddof=1)),
                            other_min=float(m[oth].min()), other_max=float(m[oth].max()),
                            n_other=int(oth.sum()), n_other_below=int((m[oth] <= m[-1]).sum()),
                            sd_T=float(sd[-1]), sd_other_median=float(np.median(sd[oth])), sd_other_max=float(sd[oth].max()),
                            t_sd_other_max=float(t[oth][np.argmax(sd[oth])]), median_s_T=float(np.median(s[:, -1])),
                            frac_negative_T=float((s[:, -1] < 0).mean())))
            if blk == 1:
                curves[seed, lab] = (t, m, se, sd)
    for x in res:
        print(f"r{x['seed']} block {x['block']} cycle {x['cycle']:<15} n={x['n']}  s(T) = {x['s_T']:+7.2f} ± {x['sem_T']:.2f} kHz   "
              f"other times: {x['other_mean']:+.2f} ± {x['other_sd']:.2f} (min {x['other_min']:+.2f}, max {x['other_max']:+.2f}), "
              f"{x['n_other_below']} of {x['n_other']} at or below s(T) | per-trajectory sd: {x['sd_T']:.1f} at T, "
              f"{x['sd_other_median']:.1f} median elsewhere, max {x['sd_other_max']:.1f} at t = {x['t_sd_other_max']:.0f}; "
              f"median s(T) {x['median_s_T']:+.1f}, fraction negative {x['frac_negative_T']:.2f}")
    json.dump(res, open(os.path.join(REPO, "autoresearch/reports/I4_theorist_numbers.json"), "w"), indent=1)

    col = {"1": "#000000", "2": NAVY, "3, reused draw": SKY, "3, fresh draw": CRIMSON}
    with style_context():
        fig, axes = plt.subplots(2, 2, figsize=(10.0, 7.6))
        ax = axes[0, 0]
        ax.axhline(0, **GUIDE)
        for lab in ("1", "2", "3, fresh draw"):
            t, m, se, _ = curves[312, lab]
            k = t >= 150
            ax.plot(t[k], m[k], color=col[lab], lw=1.0, label=f"cycle {lab}")
            ax.errorbar(t[-1:], m[-1:], yerr=se[-1:], fmt="o", ms=6, color=col[lab], mec=edge(col[lab]), mew=0.8,
                        capsize=2, zorder=4)
        ax.set_xlabel(r"$t$ in cycle ($\mu$s)"); ax.set_ylabel(r"$s(t)$ (kHz)")
        ax.set_title("r312, mean, last 50 $\\mu$s", fontsize=13)
        ax.legend(loc="lower left", fontsize=11)
        ax = axes[0, 1]
        for seed, ls in ((312, "-"), (313, ":")):
            for lab in ("1", "2", "3, fresh draw"):
                t, _, _, sd = curves[seed, lab]
                ax.plot(t, sd, color=col[lab], lw=1.0, ls=ls)
                ax.plot(t[-1:], sd[-1:], "o", ms=6, color=col[lab], mec=edge(col[lab]), mew=0.8, zorder=4)
        ax.set_yscale("log")
        ax.set_xlabel(r"$t$ in cycle ($\mu$s)"); ax.set_ylabel(r"spread of $s(t)$ (kHz)")
        ax.set_title("per trajectory: r312 solid, r313 dotted", fontsize=13)
        for ax, seed in ((axes[1, 0], 312), (axes[1, 1], 313)):
            ax.axhline(0, **GUIDE)
            for k, (lab, _) in enumerate(JOBS):
                x = next(q for q in res if q["seed"] == seed and q["cycle"] == lab and q["block"] == 1)
                y = [q for q in res if q["seed"] == seed and q["cycle"] == lab and q["block"] == 2]
                if y:                                            # second block: open marker, same colour
                    ax.errorbar([k + 0.16], [y[0]["s_T"]], yerr=[y[0]["sem_T"]], fmt="o", ms=7, mfc="white",
                                color=col[lab], mec=col[lab], mew=1.2, capsize=3, zorder=4)
                ax.fill_between([k - 0.3, k + 0.3], x["other_min"], x["other_max"], color=GRAY, alpha=0.25, lw=0)
                ax.plot([k - 0.3, k + 0.3], [x["other_mean"]] * 2, color=GRAY, lw=1.0)
                ax.errorbar([k - 0.16 if y else k], [x["s_T"]], yerr=[x["sem_T"]], fmt="o", ms=7, color=col[lab], mec=edge(col[lab]),
                            mew=0.8, capsize=3, zorder=4)
            ax.set_xticks(range(4)); ax.set_xticklabels(["1", "2", "3\nreused", "3\nfresh"])
            ax.set_xlim(-0.6, 3.6)
            ax.set_xlabel("cycle"); ax.set_ylabel(r"$s(T)$ (kHz)")
            ax.set_title(f"r{seed}, mean at $t = T$; open: second block", fontsize=13)
        fig.tight_layout(h_pad=0.8, w_pad=1.2)
        fig.savefig(os.path.join(REPO, "autoresearch/figures/I4_revival_statistic.png"))
