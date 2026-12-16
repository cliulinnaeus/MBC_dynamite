#!/usr/bin/env python3
"""Autoresearch E009: split the change of the NV energy over one cycle into the NV-P1 term and the bath terms.

    dE_NV + dE_NVP1 + dE_bath = 0,   dE_bath = dE_ZZ + dE_flipflop + dE_onsite   (H conserved)
    bath share   f = -dE_bath / dE_NV          NV-P1 share   g = -dE_NVP1 / dE_NV = 1 - f

Runs used (read only, NV energy and every term averaged over 50 Haar initial states per realization):
  COOL   results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1/r{rs}_i{is}.h5 (December): cycle 1 from a fresh
         |-X> (x) Haar state at omega = 4.0 MHz, r309-318 x i14-63, dt = 2. All seven terms saved, P1 onsite
         energy included, total conserved to ~1e-13.
  PROBE  ../MBC_dynamite_gpu/results/prod_reset_L17_Omega{2.475,2.828,3.182}_W{5,10}_reset{m,p}X/r{rs}.h5 (July):
         the cycle after a +/-X reset of the cooled state, r309-458. These files do NOT carry the onsite term, and
         their "total energy" is NV + NV-P1 + P1-P1 only (checked: residual 3e-15, while it drifts by ~0.3).
         The onsite change is therefore inferred from conservation of the full H: dE_onsite = -d(recorded total).
Tests (dispatcher's prediction for E009):
  (1) plateau, mean over 2-10 us: |g - 1| < 0.2 and |f| < 0.2
  (2) Spearman rho(f(200 us), |J_0i|max) < -0.4
  (3) rho(f, tail fraction) > 0.8, tail fraction = (c_plat - E(200)/E(0)) / (1 - E(200)/E(0)), c_plat = 2-10 us mean
Outputs: autoresearch/figures/E009_energy_terms_raw.png, E009_bath_share_vs_coupling.png,
         autoresearch/reports/E009_numbers.json.
Run: ~/anaconda3/envs/py312/bin/python scripts/ar_E009_energy_budget.py
"""

import json
import os
import re
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from EDevolution_selectedcluster import MakeInteractionMatrices, density_conversion, place_points_M_samples  # noqa: E402
from plot_style import CRIMSON, GRAY, GREEN, GUIDE, NAVY, PALETTE, SKY, edge, use_style  # noqa: E402

GPU = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
FIG = os.path.join(REPO, "autoresearch", "figures")
REP = os.path.join(REPO, "autoresearch", "reports")
FREQS = {3.5: "2.475", 4.0: "2.828", 4.5: "3.182"}
SIX = [453, 415, 449, 338, 331, 428]                       # E007's six, across the |J0|max range
N_BOOT = 2000
rng = np.random.default_rng(0)
TERMS = ["NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1 onsite energy"]


def jmax(seed: int) -> float:
    """Largest |Jzz[0, i]| (MHz) of one realization."""
    box = (16 / (100 * density_conversion)) ** (1 / 3)
    pts = place_points_M_samples(16, box, d_min=1.0e-9, M=1, seed=int(seed))[0]
    _, Jzz = MakeInteractionMatrices(pts, box)
    return float(np.abs(Jzz[0, 1:]).max() * 1e-6)


def load_cool(W: int) -> tuple[dict[int, dict[str, np.ndarray]], np.ndarray]:
    """December cycle 1: {seed: {term: (101,) init mean}}, times (101,)."""
    d = os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1")
    acc: dict[int, dict[str, list]] = {}
    t = None
    for fn in sorted(os.listdir(d)):
        m = re.match(r"^r(\d+)_i(\d+)\.h5$", fn)
        if not m:
            continue
        with h5py.File(os.path.join(d, fn), "r") as h:
            r = int(m.group(1))
            a = acc.setdefault(r, {k: [] for k in TERMS + ["total energy"]})
            for k in a:
                a[k].append(h[k][()] if k in h else np.zeros_like(h["NV energy"][()]))   # W = 0: no onsite
            t = h["times"][()]
    return {r: {k: np.mean(v, 0) for k, v in a.items()} for r, a in acc.items()}, t


def load_probe(W: int, tag: str, sg: str) -> tuple[dict[int, dict[str, np.ndarray]], np.ndarray]:
    """July probe cycle: {seed: {term: (101,)}}; onsite inferred as minus the drift of the recorded total."""
    d = os.path.join(GPU, f"prod_reset_L17_Omega{tag}_W{W}_reset{sg}X")
    out, t = {}, None
    for fn in os.listdir(d):
        m = re.match(r"^r(\d+)\.h5$", fn)
        if not m:
            continue
        with h5py.File(os.path.join(d, fn), "r") as h:
            e = {k: h[k][()] for k in ("NV energy", "NV-P1 energy", "P1-P1 ZZ", "P1-P1 flip-flop", "P1-P1 energy",
                                       "total energy")}
            t = h["times"][()]
        resid = e["total energy"] - e["NV energy"] - e["NV-P1 energy"] - e["P1-P1 energy"]
        assert np.abs(resid).max() < 1e-10, "recorded total must be NV + NV-P1 + P1-P1 for the inference"
        e["P1 onsite energy"] = -(e["total energy"] - e["total energy"][0])          # change only, from t = 0
        out[int(m.group(1))] = e
    return out, t


def budget(e: dict[str, np.ndarray], t: np.ndarray) -> dict[str, float]:
    """Shares at the plateau (2-10 us mean) and at 200 us, plus the tail fraction."""
    dlt = {k: e[k] - e[k][0] for k in TERMS}
    bath = dlt["P1-P1 ZZ"] + dlt["P1-P1 flip-flop"] + dlt["P1 onsite energy"]
    pl = (t >= 2) & (t <= 10)
    dnv_pl, dnv_end = dlt["NV energy"][pl].mean(), dlt["NV energy"][-1]
    y = e["NV energy"] / e["NV energy"][0]
    c, yend = y[pl].mean(), y[-1]
    return {"f_pl": -bath[pl].mean() / dnv_pl, "g_pl": -dlt["NV-P1 energy"][pl].mean() / dnv_pl,
            "f_end": -bath[-1] / dnv_end, "g_end": -dlt["NV-P1 energy"][-1] / dnv_end,
            "tail": (c - yend) / (1 - yend), "dnv_end": dnv_end, "dbath_end": bath[-1],
            "closure": float(np.abs(sum(dlt.values())).max())}


def boot_rho(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    ok = np.isfinite(x) & np.isfinite(y)
    x, y = x[ok], y[ok]
    n = len(x)
    v = [spearmanr(x[i], y[i])[0] for i in (rng.integers(0, n, n) for _ in range(N_BOOT))]
    return float(spearmanr(x, y)[0]), float(np.nanstd(v))


def summarize(B: dict[int, dict], J: dict[int, float]) -> dict:
    seeds = sorted(B)
    a = {k: np.array([B[s][k] for s in seeds]) for k in B[seeds[0]]}
    j = np.array([J[s] for s in seeds])
    q = lambda v: [float(np.nanpercentile(v, p)) for p in (25, 50, 75)]          # noqa: E731
    return {"n": len(seeds), "f_pl_q": q(a["f_pl"]), "g_pl_q": q(a["g_pl"]), "f_end_q": q(a["f_end"]),
            "frac_pl_test1": float(np.mean((np.abs(a["g_pl"] - 1) < 0.2) & (np.abs(a["f_pl"]) < 0.2))),
            "rho_f_J": boot_rho(a["f_end"], j), "rho_f_tail": boot_rho(a["f_end"], a["tail"]),
            "f_disorder_avg": float(-a["dbath_end"].sum() / a["dnv_end"].sum()),
            "closure_max": float(a["closure"].max())}


def main() -> None:
    os.makedirs(FIG, exist_ok=True)
    os.makedirs(REP, exist_ok=True)
    J = {s: jmax(s) for s in range(309, 459)}
    res, pts = {}, {}
    print(f"{'run':<26}{'n':>4} {'f_pl q25/50/75':>22} {'g_pl med':>9} {'test1':>6} {'f_200 q25/50/75':>22} "
          f"{'rho(f,J)':>14} {'rho(f,tail)':>14} {'f avg':>7} {'closure':>9}")
    for W in (0, 5, 10):
        E, t = load_cool(W)
        B = {s: budget(e, t) for s, e in E.items()}
        res[f"cool_W{W}"] = summarize(B, J)
        pts["cool", W] = (B, E, t)
    for W in (5, 10):
        for f, tag in FREQS.items():
            for sg in ("p", "m"):
                E, t = load_probe(W, tag, sg)
                B = {s: budget(e, t) for s, e in E.items()}
                res[f"probe_W{W}_{f}_{sg}X"] = summarize(B, J)
                pts["probe", W, f, sg] = (B, E, t)
    for k, r in res.items():
        print(f"{k:<26}{r['n']:>4} {'/'.join(f'{v:+.2f}' for v in r['f_pl_q']):>22} {r['g_pl_q'][1]:>9.2f} "
              f"{r['frac_pl_test1']:>6.2f} {'/'.join(f'{v:+.2f}' for v in r['f_end_q']):>22} "
              f"{r['rho_f_J'][0]:+.2f}+/-{r['rho_f_J'][1]:.2f} {r['rho_f_tail'][0]:+.2f}+/-{r['rho_f_tail'][1]:.2f} "
              f"{r['f_disorder_avg']:>+7.3f} {r['closure_max']:>9.1e}")
    with open(os.path.join(REP, "E009_numbers.json"), "w") as fh:
        json.dump(res, fh, indent=1)

    use_style()
    # ---- figure 1: every term against time, change from t = 0, W = 10, 4.0 MHz, +X probe, E007's six
    lab = {"NV energy": "NV", "NV-P1 energy": "NV–P1", "P1-P1 ZZ": "P1–P1 ZZ", "P1-P1 flip-flop": "P1–P1 flip-flop",
           "P1 onsite energy": "onsite (inferred)"}
    colr = {"NV energy": NAVY, "NV-P1 energy": CRIMSON, "P1-P1 ZZ": SKY, "P1-P1 flip-flop": GREEN,
            "P1 onsite energy": GRAY}
    B, E, t = pts["probe", 10, 4.0, "p"]
    fig, axes = plt.subplots(2, 3, figsize=(9, 5), sharex=True, squeeze=False)
    for ax, s in zip(axes.ravel(), SIX):
        e = E[s]
        tot = 0
        for k in TERMS:
            d = e[k] - e[k][0]
            tot = tot + d
            ax.plot(t, d, "-", lw=1.0, color=colr[k], label=lab[k])
        ax.plot(t, tot, "--", lw=0.9, color="k", label="sum")
        ax.axhline(0, **GUIDE)
        ax.set_title(rf"r{s}, $|J_{{0i}}|_\mathrm{{max}}$ = {J[s]:.1f} MHz, $f$ = {B[s]['f_end']:.2f}", fontsize=8)
    for ax in axes[1]:
        ax.set_xlabel(r"$t$ (μs)")
    for ax in axes[:, 0]:
        ax.set_ylabel(r"$E(t) - E(0)$ (MHz)")
    axes[0, 0].legend(loc="lower left", fontsize=6)
    fig.suptitle(r"$W$ = 10, $\sqrt{2}\Omega_d$ = 4.0 MHz, $+X$ probe cycle, init-averaged")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    p1 = os.path.join(FIG, "E009_energy_terms_raw.png")
    fig.savefig(p1)
    plt.close(fig)

    # ---- figure 2: bath share f at 200 us against |J0|max; columns W; probes at 4.0 MHz +/-X, cooling cycle on top
    fig, axes = plt.subplots(1, 3, figsize=(9, 3.8), sharey=True, squeeze=False)
    for c_, W in enumerate((0, 5, 10)):
        ax = axes[0, c_]
        ax.axhline(0, **GUIDE)
        ax.axhline(1, **GUIDE)
        lines = []
        if W:
            for sg, cc in (("p", NAVY), ("m", PALETTE[2] if len(PALETTE) > 2 else SKY)):
                Bp = pts["probe", W, 4.0, sg][0]
                ss = sorted(Bp)
                ax.plot([J[s] for s in ss], [Bp[s]["f_end"] for s in ss], "o", ms=3, alpha=0.55, color=cc,
                        mec=edge(cc), mew=0.3, label=f"{'+' if sg == 'p' else '−'}$X$ probe", zorder=2)
                r = res[f"probe_W{W}_4.0_{sg}X"]["rho_f_J"]
                lines.append((cc, rf"{'+' if sg == 'p' else '−'}$X$: $\rho$ = {r[0]:+.2f} ± {r[1]:.2f}"))
        Bc = pts["cool", W][0]
        ss = sorted(Bc)
        ax.plot([J[s] for s in ss], [Bc[s]["f_end"] for s in ss], "o", ms=6, color=CRIMSON, mec=edge(CRIMSON),
                mew=0.6, label="cooling cycle", zorder=4)
        r = res[f"cool_W{W}"]["rho_f_J"]
        lines.append((CRIMSON, rf"cooling: $\rho$ = {r[0]:+.2f} ± {r[1]:.2f}"))
        for i, (cc, txt) in enumerate(lines):
            ax.text(0.03, 0.05 + 0.09 * i, txt, transform=ax.transAxes, va="bottom", fontsize=6.5, color=cc)
        ax.set_xscale("log")
        ax.set_title(rf"$W$ = {W}")
        ax.set_xlabel(r"$|J_{0i}|_\mathrm{max}$ (MHz)")
    axes[0, 0].set_ylabel(r"bath share $f$ at 200 μs")
    h, l = axes[0, 2].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 0.885), fontsize=7)
    fig.suptitle(r"$f = -\Delta E_\mathrm{bath}/\Delta E_\mathrm{NV}$, one cycle at 4.0 MHz")
    fig.tight_layout(h_pad=0.6, w_pad=0.4, rect=(0, 0, 1, 0.86))
    p2 = os.path.join(FIG, "E009_bath_share_vs_coupling.png")
    fig.savefig(p2)
    plt.close(fig)
    print("\nwrote", p1, p2)


if __name__ == "__main__":
    main()
