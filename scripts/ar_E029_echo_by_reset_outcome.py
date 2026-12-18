#!/usr/bin/env python3
"""Autoresearch E029: the end-of-cycle statistic s(T) of the traj_conv run, sorted by the outcome of the reset
that started the cycle.

Data (read only): ../MBC_dynamite_gpu/results/traj_conv_cycle{1,2,3,3_seedfix}_W10_Omega2.828[_initseed514],
L = 17, W = 10, omega_c = 4.0 MHz, dt = 2 us, T = 200 us; seeds r312, r313; block 1 = inits 14-513, block 2 =
inits 514-1013 (no reused-draw cycle 3 in block 2).

s(t) = 1e3 * (E(t) - 2 E(t-2) + E(t-4)) in kHz, E = NV energy: the definition of
autoresearch/reports/I4_theorist_revival.py (second_diff), unchanged.

Reset outcomes are not stored in these August files; they are rebuilt from the sampler of that code
(MBC_dynamite_gpu at 92dbfbf, _nv_reset_on_loaded):
    prob_X = <(sigma_x(0) + 1)/2> on the loaded state = (1 + E_NV(T of the previous cycle) / (Omega/sqrt2)) / 2
    outcome = +X  if  default_rng(seed).random() < prob_X,   seed = init_state_seed + reset_seed_offset
offsets (configs in ../MBC_dynamite_gpu/sim_configs/traj_conv): cycle 2: 0; cycle 3 (reused): 0, the same uniform
as cycle 2 (N6); cycle 3 seedfix: 30000. The loaded state is the saved state at T of the previous cycle, on which
E_NV(T) was measured (E028 part 2), so prob_X is exact up to float64 rounding; draws within 1e-9 of prob_X are
counted and reported.

Controls: cycle 1 (no reset before it, no split), and s at five other times of the same cycle (160, 170, 180, 190,
198 us).
Outputs: autoresearch/reports/E029_numbers.json, autoresearch/figures/I4_echo_by_reset_outcome.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E029_echo_by_reset_outcome.py
"""

import glob
import json
import os
import re
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, use_style  # noqa: E402

ROOT = os.path.join(os.path.dirname(REPO), "MBC_dynamite_gpu", "results")
H_X = 2.8284271247461903 / np.sqrt(2)                                # Omega/sqrt2 = 2 MHz
CTRL_T = (160.0, 170.0, 180.0, 190.0, 198.0)
SEEDS = (312, 313)
# (label, job suffix, previous-cycle job, reset_seed_offset); block suffix appended below
CYCLES = (("1", "cycle1", None, None), ("2", "cycle2", "cycle1", 0),
          ("3 fresh", "cycle3_seedfix", "cycle2", 30000), ("3 reused", "cycle3", "cycle2", 0))
BLOCKS = {1: "", 2: "_initseed514"}


def main() -> None:
    res, curves = {}, {}
    for seed in SEEDS:
        for b, suf in BLOCKS.items():
            for lab, job, prev, off in CYCLES:
                if not os.path.isdir(os.path.join(ROOT, f"traj_conv_{job}_W10_Omega2.828{suf}")):
                    continue
                E, t = read_block(job, suf, seed)
                inits = sorted(E)
                assert len(inits) == 500, (job, suf, seed, len(inits))
                Em = np.array([E[i] for i in inits])                                 # (500, n_t)
                s = 1e3 * (Em[:, 2:] - 2 * Em[:, 1:-1] + Em[:, :-2])                  # (500, n_t - 2)
                ts = t[2:]
                key = f"r{seed}_b{b}_c{lab}"
                if prev is None:
                    sign = np.zeros(500)
                    near = 0
                    pX = np.full(500, np.nan)
                else:
                    Ep, _ = read_block(prev, suf, seed)
                    assert sorted(Ep) == inits
                    pX = np.clip((1 + np.array([Ep[i][-1] for i in inits]) / H_X) / 2, 0, 1)
                    u = np.array([np.random.default_rng(seed=i + off).random() for i in inits])
                    sign = np.where(u < pX, 1.0, -1.0)
                    near = int((np.abs(u - pX) < 1e-9).sum())
                row = {"n": 500, "frac_plusX": float((sign > 0).mean()) if prev else None,
                       "mean_pX": float(np.nanmean(pX)) if prev else None, "n_draw_within_1e-9": near}
                for tt in (200.0,) + CTRL_T:
                    j = int(np.argmin(abs(ts - tt)))
                    assert abs(ts[j] - tt) < 1e-9
                    v = s[:, j]
                    d = {"all": (float(v.mean()), float(v.std(ddof=1) / np.sqrt(len(v))))}
                    if prev:
                        for nm, m in (("+X", sign > 0), ("-X", sign < 0)):
                            d[nm] = (float(v[m].mean()), float(v[m].std(ddof=1) / np.sqrt(m.sum())), int(m.sum()))
                        dp, dm = d["+X"], d["-X"]
                        diff = dp[0] - dm[0]
                        d["diff"] = (diff, float(np.hypot(dp[1], dm[1])))
                    row[f"t{tt:g}"] = d
                res[key] = row
                win = ts >= 150 - 1e-9
                curves[key] = (ts[win], s[:, win], sign)
    with open(os.path.join(REPO, "autoresearch", "reports", "E029_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    for key, row in res.items():
        line = f"{key:<16} "
        if row["frac_plusX"] is not None:
            line += f"f(+X) {row['frac_plusX']:.3f} (mean p_X {row['mean_pX']:.3f}, near-ties {row['n_draw_within_1e-9']}) "
        print(line)
        for tt in (200.0,) + CTRL_T:
            d = row[f"t{tt:g}"]
            s_ = f"   t = {tt:5.0f}: all {d['all'][0]:+7.2f} ± {d['all'][1]:.2f}"
            if "diff" in d:
                s_ += (f" | +X {d['+X'][0]:+7.2f} ± {d['+X'][1]:.2f} (n {d['+X'][2]}) | -X {d['-X'][0]:+7.2f} ± {d['-X'][1]:.2f}"
                       f" | diff {d['diff'][0]:+7.2f} ± {d['diff'][1]:.2f} ({d['diff'][0] / d['diff'][1]:+5.1f} sigma)")
            print(s_)

    # figure: rows = seeds, columns = cycles; mean s(t) over the last 50 us per outcome (both blocks pooled)
    use_style()
    labs = [c[0] for c in CYCLES]
    fig, axes = plt.subplots(2, 4, figsize=(12, 5.4), sharex=True, sharey="row", squeeze=False)
    for r_, seed in enumerate(SEEDS):
        for c_, lab in enumerate(labs):
            ax = axes[r_, c_]
            ax.axhline(0, **GUIDE)
            parts = [curves[k] for k in curves if k.startswith(f"r{seed}_") and k.endswith(f"_c{lab}")]
            ts = parts[0][0]
            S = np.concatenate([p[1] for p in parts])
            sg = np.concatenate([p[2] for p in parts])
            groups = [("all", sg == 0, GRAY)] if lab == "1" else [("+X", sg > 0, CRIMSON), ("−X", sg < 0, NAVY)]
            for nm, m, col in groups:
                mu, se = S[m].mean(0), S[m].std(0, ddof=1) / np.sqrt(m.sum())
                ax.fill_between(ts, mu - se, mu + se, color=col, alpha=0.25, lw=0)
                ax.plot(ts, mu, "o-", ms=3, lw=0.8, color=col, label=f"{nm} (n = {int(m.sum())})")
            if r_ == 0:
                ax.set_title(f"cycle {lab}")
            if r_ == 1:
                ax.set_xlabel(r"$t$ in cycle (μs)")
            if c_ == 0:
                ax.set_ylabel(r"$s(t)$ (kHz)")
            if c_ == 3:
                ax.text(1.06, 0.5, f"r{seed}", transform=ax.transAxes, rotation=270, va="center", ha="left")
            ax.legend(loc="lower left", fontsize=6.5)
    fig.suptitle(r"$L$ = 17, $W$ = 10, $\sqrt{2}\Omega_c$ = 4.0 MHz; sorted by the reset that started the cycle; mean ± sem")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    path = os.path.join(REPO, "autoresearch", "figures", "I4_echo_by_reset_outcome.png")
    assert not os.path.exists(path)
    fig.savefig(path)
    print("wrote", path)


def read_block(job: str, suf: str, seed: int) -> tuple[dict[int, np.ndarray], np.ndarray]:
    out, t = {}, None
    for f in glob.glob(os.path.join(ROOT, f"traj_conv_{job}_W10_Omega2.828{suf}", f"r{seed}_i*.h5")):
        i = int(re.findall(r"_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            out[i] = h["NV energy"][()]
            tt = h["times"][()]
        assert t is None or np.array_equal(t, tt)
        t = tt
    return out, t


if __name__ == "__main__":
    main()
