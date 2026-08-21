#!/usr/bin/env python3
"""Epsilon-pilot analysis: pick the NV-reset importance-sampling epsilon.

Consumes the per-trajectory h5 files of the pilot arms
    results/eps_pilot_e{TAG}_c{K}_W10_Omega2.828/r{rs}_i{is}.h5
(TAG in {002,005,010,020} = 100*eps, K in {2..5}, reset n = K-1) and the
existing non-IS chain as the eps = 0 baseline (dt = 2 data subsampled every
10th point onto the pilot's dt = 20 grid; resets n = 1..3 only):
    cycle 2 -> results/traj_conv_cycle2_W10_Omega2.828
    cycle 3 -> results/traj_conv_cycle3_seedfix_W10_Omega2.828  (main-chain lineage)
    cycle 4 -> results/traj_conv_cycle4_W10_Omega2.828

ALL importance-sampling quality metrics are computed and judged SEPARATELY per
Hamiltonian seed h — never averaged over Hamiltonians. With
X_{h,a} = W_{h,a} * O_{h,a} over the Haar index a:

  V_h^{(n)}(eps)  = Var_a[X_{h,a}]          (ddof=1)
  R_h^{(n)}(eps)  = V_h(eps) / V_h(0)       (primary criterion; n <= 3 only)
  Wbar_h          = mean_a W  with SE(Wbar_h) = std_a(W, ddof=1)/sqrt(N_Haar)
  N_eff,h         = (sum W)^2 / sum(W^2)
  pathology       = max/min W, zero-weight fallback count

Pooled variance across both seeds is reported only as a clearly-labeled
secondary diagnostic (it mixes Haar noise with disorder fluctuations).

The recommendation requires R_h < 1 CONSISTENTLY for each individual
Hamiltonian over the production range n <= 2 (n <= 4 as margin), with a sane
weight distribution. An eps that helps one seed but hurts the other is flagged
as not robust. Rare-outcome counts are never a criterion.

Run under Docker from the repo root (base image lacks h5py/matplotlib):
    docker run --rm -w /home/dnm -v "$PWD":/home/dnm gdmeyer/dynamite \
        sh -c "pip install -q h5py matplotlib && python scripts/analyze_eps_pilot.py"

Outputs: PNGs + eps_pilot_summary.txt under notebooks/analysis/MBC_reset/.
"""

import os
import re
import sys

import h5py
import numpy as np

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Every constant below is env-overridable so the same script runs on the L=11
# Docker smoke output (see plan.md step 4) — production defaults otherwise.
RESULTS = os.path.join(ROOT, os.environ.get("EPS_PILOT_RESULTS", "results"))
OUT_DIR = os.environ.get(
    "EPS_PILOT_OUT", os.path.join(ROOT, "notebooks", "analysis", "MBC_reset"))

H_SEEDS = [int(s) for s in os.environ.get("EPS_PILOT_HSEEDS", "312,313").split(",")]
_lo, _hi = (int(x) for x in os.environ.get("EPS_PILOT_INIT", "14:114").split(":"))
INIT_SEEDS = list(range(_lo, _hi))         # default: 100 Haar states per H seed
N_HAAR = len(INIT_SEEDS)
EPS_ARMS = {                               # eps value -> job-name tag (100*eps)
    float(p.split(":")[0]): p.split(":")[1]
    for p in os.environ.get(
        "EPS_PILOT_ARMS", "0.02:002,0.05:005,0.1:010,0.2:020").split(",")
}
RESETS = [int(n) for n in os.environ.get("EPS_PILOT_RESETS", "1,2,3,4").split(",")]
BASELINE_DIRS = {                           # eps = 0: existing non-IS chain (dt = 2)
    int(p.split(":")[0]): p.split(":")[1]
    for p in os.environ.get(
        "EPS_PILOT_BASELINES",
        "1:traj_conv_cycle2_W10_Omega2.828,"
        "2:traj_conv_cycle3_seedfix_W10_Omega2.828,"
        "3:traj_conv_cycle4_W10_Omega2.828").split(",")
}
SUBSAMPLE = 10                             # dt=2 (101 pts) -> dt=20 grid (11 pts)

OBS = ["NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop",
       "P1-P1 energy", "P1 onsite energy", "total energy"]
HEADLINE = "P1-P1 energy"                  # primary observable for the recommendation
EPS_COLOR = {0.0: "0.35", 0.02: "#0173b2", 0.05: "#de8f05",
             0.1: "#029e73", 0.2: "#d55e00"}

_RX = re.compile(r"^r(\d+)_i(\d+)\.h5$")


def load_arm(directory, rs, expect_weights):
    """Load trajectories r{rs}_i{is}.h5 for is in INIT_SEEDS from one dir.

    Returns (times, data, weights, fallbacks) with data[name] (N_Haar, n_t),
    weights (N_Haar,), fallbacks (N_Haar,) bool — or None if the dir is
    absent/incomplete (partial downloads tolerated with a warning).
    """
    if not os.path.isdir(directory):
        print(f"  MISSING dir: {os.path.relpath(directory, ROOT)}")
        return None
    found = {}
    for fn in os.listdir(directory):
        m = _RX.match(fn)
        if m and int(m.group(1)) == rs and int(m.group(2)) in set(INIT_SEEDS):
            found[int(m.group(2))] = os.path.join(directory, fn)
    missing = [s for s in INIT_SEEDS if s not in found]
    if missing:
        print(f"  INCOMPLETE {os.path.relpath(directory, ROOT)} r{rs}: "
              f"{len(missing)} of {N_HAAR} trajectories missing")
        return None
    times = None
    cols = {name: [] for name in OBS}
    weights, fallbacks = [], []
    for s in INIT_SEEDS:
        with h5py.File(found[s], "r") as f:
            if times is None:
                times = f["times"][:]
            for name in OBS:
                cols[name].append(f[name][:])
            if expect_weights:
                weights.append(float(f.attrs["reset_weight"]))
                fallbacks.append(bool(f.attrs.get("used_zero_weight_fallback", False)))
            else:
                weights.append(1.0)
                fallbacks.append(False)
    data = {name: np.stack(v) for name, v in cols.items()}
    return times, data, np.asarray(weights), np.asarray(fallbacks)


def subsample_baseline(times, data):
    """dt=2 grid (101 pts) -> every SUBSAMPLE-th point = the pilot dt=20 grid."""
    return times[::SUBSAMPLE], {k: v[:, ::SUBSAMPLE] for k, v in data.items()}


def main() -> int:
    os.makedirs(OUT_DIR, exist_ok=True)

    # ---- load: arm[(eps, n, rs)] = (times, data, W, fallback) --------------
    arm = {}
    print("Loading eps = 0 baseline (existing traj_conv chain, subsampled x10):")
    for n, dname in BASELINE_DIRS.items():
        for rs in H_SEEDS:
            r = load_arm(os.path.join(RESULTS, dname), rs, expect_weights=False)
            if r is not None:
                t, d, w, fb = r
                if len(t) > 11:               # dt=2 file -> subsample onto dt=20 grid
                    t, d = subsample_baseline(t, d)
                arm[(0.0, n, rs)] = (t, d, w, fb)
    print("Loading IS arms:")
    for eps, tag in EPS_ARMS.items():
        for n in RESETS:
            dname = f"eps_pilot_e{tag}_c{n + 1}_W10_Omega2.828"
            for rs in H_SEEDS:
                r = load_arm(os.path.join(RESULTS, dname), rs, expect_weights=True)
                if r is not None:
                    arm[(eps, n, rs)] = r

    if not any(k[0] > 0 for k in arm):
        print("No IS pilot data found under results/eps_pilot_* — nothing to analyze.")
        return 1

    eps_list = [0.0] + list(EPS_ARMS)

    # ---- metrics -----------------------------------------------------------
    # V[(eps,n,rs)][name] -> (n_t,) per-time variance of W*O; scalar diagnostics
    V, Wbar, WbarSE, Neff, Wmax, Wmin, NFB = {}, {}, {}, {}, {}, {}, {}
    for key, (t, d, w, fb) in arm.items():
        V[key] = {name: np.var(w[:, None] * d[name], axis=0, ddof=1) for name in OBS}
        Wbar[key] = float(np.mean(w))
        WbarSE[key] = float(np.std(w, ddof=1) / np.sqrt(len(w))) if len(w) > 1 else 0.0
        Neff[key] = float(np.sum(w) ** 2 / np.sum(w ** 2))
        Wmax[key], Wmin[key] = float(w.max()), float(w.min())
        NFB[key] = int(fb.sum())

    def R(eps, n, rs, name, ti):
        """Variance ratio vs the eps=0 baseline; None when baseline absent."""
        k, k0 = (eps, n, rs), (0.0, n, rs)
        if k not in V or k0 not in V:
            return None
        v0 = V[k0][name][ti]
        return float(V[k][name][ti] / v0) if v0 > 0 else np.inf

    T_END, T_START = -1, 0    # end-of-cycle (primary) and t=0+ (variant)

    # ---- figure A/B: V_h and R_h vs reset number (per seed x observable) ---
    for ti, tag_t in ((T_END, "end"), (T_START, "t0")):
        for figname, quantity in (("variance", "V"), ("ratio", "R")):
            fig, axes = plt.subplots(len(H_SEEDS), len(OBS),
                                     figsize=(3.1 * len(OBS), 5.6),
                                     sharex=True, squeeze=False)
            for i, rs in enumerate(H_SEEDS):
                for j, name in enumerate(OBS):
                    ax = axes[i][j]
                    for eps in eps_list:
                        ns = [n for n in RESETS if (eps, n, rs) in V
                              and (quantity == "V" or R(eps, n, rs, name, ti) is not None)]
                        if not ns:
                            continue
                        ys = [V[(eps, n, rs)][name][ti] if quantity == "V"
                              else R(eps, n, rs, name, ti) for n in ns]
                        ax.plot(ns, ys, "o-", color=EPS_COLOR[eps], ms=4,
                                label=f"eps={eps}")
                    if quantity == "R":
                        ax.axhline(1.0, color="k", lw=0.8, ls="--")
                    ax.set_title(f"r{rs}  {name}", fontsize=8)
                    ax.set_xticks(RESETS)
                    if i == len(H_SEEDS) - 1:
                        ax.set_xlabel("reset n")
                    if j == 0:
                        ax.set_ylabel("Var$_a$[W·O]" if quantity == "V"
                                      else "R$_h$ = V(eps)/V(0)")
            axes[0][0].legend(fontsize=7)
            fig.suptitle(f"eps-pilot: per-Hamiltonian "
                         f"{'variance' if quantity == 'V' else 'variance ratio'} "
                         f"({'end of cycle' if ti == T_END else 't=0+ after reset'})",
                         fontsize=11)
            fig.tight_layout()
            out = os.path.join(OUT_DIR, f"eps_pilot_{figname}_vs_reset_{tag_t}.png")
            fig.savefig(out, dpi=150)
            plt.close(fig)
            print(f"wrote {os.path.relpath(out, ROOT)}")

    # ---- figure C: weight diagnostics per seed -----------------------------
    fig, axes = plt.subplots(len(H_SEEDS), 2, figsize=(9, 5.6), sharex=True,
                             squeeze=False)
    for i, rs in enumerate(H_SEEDS):
        for eps in EPS_ARMS:
            ns = [n for n in RESETS if (eps, n, rs) in Wbar]
            if not ns:
                continue
            wb = [Wbar[(eps, n, rs)] for n in ns]
            se = [WbarSE[(eps, n, rs)] for n in ns]
            axes[i][0].errorbar(ns, wb, yerr=se, fmt="o-", ms=4, capsize=3,
                                color=EPS_COLOR[eps], label=f"eps={eps}")
            axes[i][1].plot(ns, [Neff[(eps, n, rs)] for n in ns], "o-", ms=4,
                            color=EPS_COLOR[eps])
        axes[i][0].axhline(1.0, color="k", lw=0.8, ls="--")
        axes[i][1].axhline(N_HAAR, color="k", lw=0.8, ls="--")
        axes[i][0].set_ylabel(f"r{rs}\n" r"$\bar W_h \pm$ SE")
        axes[i][1].set_ylabel(r"$N_{\rm eff},h$")
    for ax in axes[-1]:
        ax.set_xlabel("reset n")
        ax.set_xticks(RESETS)
    axes[0][0].legend(fontsize=7)
    fig.suptitle("eps-pilot: weight diagnostics per Hamiltonian", fontsize=11)
    fig.tight_layout()
    out = os.path.join(OUT_DIR, "eps_pilot_weight_diagnostics.png")
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"wrote {os.path.relpath(out, ROOT)}")

    # ---- figure D: weight histograms per (h, eps, n) ------------------------
    fig, axes = plt.subplots(len(RESETS), len(EPS_ARMS),
                             figsize=(3.0 * len(EPS_ARMS), 2.1 * len(RESETS)),
                             sharex=True, squeeze=False)
    for i, n in enumerate(RESETS):
        for j, eps in enumerate(EPS_ARMS):
            ax = axes[i][j]
            for rs, color in zip(H_SEEDS, ("#0173b2", "#de8f05")):
                if (eps, n, rs) in arm:
                    ax.hist(arm[(eps, n, rs)][2], bins=30, histtype="step",
                            color=color, label=f"r{rs}")
            if i == 0:
                ax.set_title(f"eps={eps}", fontsize=9)
            if j == 0:
                ax.set_ylabel(f"reset n={n}")
    axes[0][0].legend(fontsize=7)
    fig.suptitle("eps-pilot: cumulative-weight histograms (per H seed)", fontsize=11)
    fig.tight_layout()
    out = os.path.join(OUT_DIR, "eps_pilot_weight_histograms.png")
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"wrote {os.path.relpath(out, ROOT)}")

    # ---- figure E: time-resolved variance (headline) + pooled secondary ----
    fig, axes = plt.subplots(len(H_SEEDS) + 1, len(RESETS),
                             figsize=(3.2 * len(RESETS), 7.6),
                             sharex=True, squeeze=False)
    for j, n in enumerate(RESETS):
        for i, rs in enumerate(H_SEEDS):
            ax = axes[i][j]
            for eps in eps_list:
                if (eps, n, rs) in V:
                    t = arm[(eps, n, rs)][0]
                    ax.plot(t, V[(eps, n, rs)][HEADLINE], "-", lw=1.2,
                            color=EPS_COLOR[eps], label=f"eps={eps}")
            if i == 0:
                ax.set_title(f"reset n={n} (cycle {n + 1})", fontsize=9)
            if j == 0:
                ax.set_ylabel(f"r{rs}\nVar$_a$[W·O]")
        # pooled panel (secondary diagnostic only)
        ax = axes[-1][j]
        for eps in eps_list:
            keys = [(eps, n, rs) for rs in H_SEEDS if (eps, n, rs) in arm]
            if len(keys) == len(H_SEEDS):
                x = np.concatenate([arm[k][2][:, None] * arm[k][1][HEADLINE]
                                    for k in keys])
                ax.plot(arm[keys[0]][0], np.var(x, axis=0, ddof=1), "-", lw=1.2,
                        color=EPS_COLOR[eps])
        if j == 0:
            ax.set_ylabel("POOLED (secondary,\nmixes disorder)")
        ax.set_xlabel("t within cycle [us]")
    axes[0][0].legend(fontsize=7)
    fig.suptitle(f"eps-pilot: time-resolved Var[W·O] for '{HEADLINE}'", fontsize=11)
    fig.tight_layout()
    out = os.path.join(OUT_DIR, "eps_pilot_variance_time_resolved.png")
    fig.savefig(out, dpi=150)
    plt.close(fig)
    print(f"wrote {os.path.relpath(out, ROOT)}")

    # ---- tables + recommendation -------------------------------------------
    lines = []

    def emit(s=""):
        lines.append(s)
        print(s)

    def table_at(n, eps_values, with_R):
        emit(f"\n=== reset n = {n} (cycle {n + 1}), observable '{HEADLINE}', "
             f"end-of-cycle ===")
        hdr = (f"{'eps':>5} {'seed':>5} {'V_h':>12} "
               + (f"{'R_h':>8} " if with_R else "")
               + f"{'Wbar +- SE':>20} {'N_eff':>7} {'maxW':>7} {'minW':>7} {'#fb':>4}")
        emit(hdr)
        for eps in eps_values:
            for rs in H_SEEDS:
                k = (eps, n, rs)
                if k not in V:
                    emit(f"{eps:>5} {rs:>5} {'(missing)':>12}")
                    continue
                r = R(eps, n, rs, HEADLINE, T_END) if with_R else None
                emit(f"{eps:>5} {rs:>5} {V[k][HEADLINE][T_END]:>12.5g} "
                     + (f"{r:>8.3f} " if r is not None else ("     n/a " if with_R else ""))
                     + f"{Wbar[k]:>12.5f} +- {WbarSE[k]:<7.5f}"
                     f"{Neff[k]:>7.1f} {Wmax[k]:>7.3f} {Wmin[k]:>7.3f} {NFB[k]:>4d}")

    emit("=" * 78)
    emit("EPSILON PILOT SUMMARY — all metrics per Hamiltonian seed, never averaged")
    emit("=" * 78)
    table_at(2, eps_list, with_R=True)               # production horizon: all five
    table_at(4, list(EPS_ARMS), with_R=False)        # final reset: IS arms only (no eps=0)

    # Recommendation: R_h < 1 for BOTH seeds over n <= 2 on the headline
    # observable; sane weights. Non-robust eps (helps one seed, hurts the
    # other) is flagged, never averaged into looking acceptable.
    emit(f"\n--- recommendation logic (headline '{HEADLINE}', n <= 2, end-of-cycle) ---")
    verdicts = {}
    for eps in EPS_ARMS:
        ratios = {rs: [R(eps, n, rs, HEADLINE, T_END) for n in (1, 2)] for rs in H_SEEDS}
        flat = [r for rr in ratios.values() for r in rr if r is not None]
        if len(flat) < 2 * len(H_SEEDS):
            verdicts[eps] = (np.inf, "incomplete data")
            emit(f"eps={eps}: incomplete data")
            continue
        worst = max(flat)
        pathological = []
        for rs in H_SEEDS:
            for n in (1, 2):
                k = (eps, n, rs)
                if abs(Wbar[k] - 1.0) > 4 * WbarSE[k]:
                    pathological.append(f"Wbar off 1 beyond 4SE at (r{rs}, n={n})")
                if Neff[k] < 0.5 * N_HAAR:
                    pathological.append(f"N_eff collapse at (r{rs}, n={n})")
                if NFB[k] > 0:
                    pathological.append(f"{NFB[k]} zero-weight fallback(s) at (r{rs}, n={n})")
        per_seed = {rs: max(r for r in ratios[rs]) for rs in H_SEEDS}
        robust = all(v < 1.0 for v in per_seed.values())
        split = (min(per_seed.values()) < 0.9 and max(per_seed.values()) > 1.1)
        note = []
        if pathological:
            note.append("PATHOLOGICAL: " + "; ".join(pathological))
        if split:
            note.append("NOT ROBUST: helps one seed, hurts the other")
        verdicts[eps] = (worst if robust and not pathological else np.inf,
                         "; ".join(note) if note else
                         ("R_h < 1 for both seeds" if robust else "no consistent gain"))
        emit(f"eps={eps}: per-seed worst R_h(n<=2) = "
             + ", ".join(f"r{rs}: {per_seed[rs]:.3f}" for rs in H_SEEDS)
             + f"  -> {verdicts[eps][1]}")

    ok = {e: v for e, (v, _) in verdicts.items() if np.isfinite(v)}
    emit("")
    if ok:
        best = min(ok, key=ok.get)
        emit(f"RECOMMENDED eps = {best} (smallest worst-seed R_h over n <= 2, "
             f"consistent for every Hamiltonian tested, weights sane).")
        emit("Check the n <= 4 panels for margin before adopting for longer chains.")
    else:
        emit("NO eps qualifies: none reduces V_h consistently for both Hamiltonians "
             "with sane weights. Recommend eps = 0 (no importance sampling) at this "
             "scale, or rerun the pilot with more Haar states.")

    out = os.path.join(OUT_DIR, "eps_pilot_summary.txt")
    with open(out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nwrote {os.path.relpath(out, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
