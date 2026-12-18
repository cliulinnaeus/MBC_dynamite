#!/usr/bin/env python3
"""Autoresearch E048: independent reproduction of the Theorist's E043 (C2 fit-free, N4 split, section 6).

Tail ratio TR = kappa_+/kappa_- (E041 definition: kappa = -ln[x(200)/x(4)]/196 us, x = E_NV(t)/E_NV(0)).
  (1) 150 realizations r309-458, broad scan, from autoresearch/reports/E044_numbers.json (key TR, (150, n_freq)).
      Tilt bins by <sin^2 theta> at 4.0 MHz from E045_numbers.json: < 0.1, 0.1-0.5, > 0.5.
      Median TR per probe frequency, 95 % percentile bootstrap over realizations (2000), n = finite TR in the bin.
      Also the four weak seeds of E043 section 6 (309, 310, 315, 317), and its wrong-if lines.
  (2), (3) r309-318, fine scan, from E041_numbers.json (per_W[W].TR (10, 13), K (10,)) at 3.5, 4.0, 4.5 MHz.
Spectra (my estimator, fixed before comparing with E043):
  C = Haar (snapshot 0) and after one cooling cycle at 4.0 MHz (snapshot 1), stored conjugated, from
  results/nv_field_autocorr_L17_W{W}_Omega2.828_n1/r{309..318}_i{14..63}.h5; averaged over the 50 inits first.
  S(omega) = 2 Re sum_tau dtau w(tau) e^{i omega tau} C(tau), trapezoid weights, tau in [0, 200] us.
  Primary: one-sided Blackman lag window w = 0.42 + 0.5 cos(pi tau/T) + 0.08 cos(2 pi tau/T), T = 200 us,
           evaluated at the single frequency +-omega_d.  Secondary: Hann w = cos^2(pi tau / 2T) (E043's choice).
  R(omega_d) = S1(+omega_d) / S1(-omega_d); null R0 = S0(+omega_d) / S0(-omega_d), must be 1.
  Spectral contrast = R(4.0) / mean(R(3.5), R(4.5)), next to E041's tail contrast K.
Outputs: autoresearch/reports/E048_numbers.json, autoresearch/figures/K9_C2_reproduction.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E048_reproduce_E043.py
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
from plot_style import CRIMSON, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

REP = os.path.join(REPO, "autoresearch", "reports")
FIG = os.path.join(REPO, "autoresearch", "figures")
SEEDS10 = list(range(309, 319))
WEAK4 = [309, 310, 315, 317]
WEAK5 = [309, 310, 312, 315, 317]
TILTED3 = [311, 314, 318]
TMAX = 200.0
COL = {0: NAVY, 5: SKY, 10: CRIMSON}
rng = np.random.default_rng(0)


def window(tau: np.ndarray, kind: str) -> np.ndarray:
    x = np.pi * tau / TMAX
    if kind == "blackman":
        return 0.42 + 0.5 * np.cos(x) + 0.08 * np.cos(2 * x)
    return np.cos(x / 2) ** 2


def spec_at(C: np.ndarray, tau: np.ndarray, om: np.ndarray, kind: str) -> np.ndarray:
    """C (..., n_tau) -> S (..., n_om)."""
    dt = np.full(len(tau), tau[1] - tau[0])
    dt[[0, -1]] /= 2
    w = dt * window(tau, kind)
    return 2 * (C @ (np.exp(1j * np.outer(tau, om)) * w[:, None])).real


def load_C(W: int) -> tuple[np.ndarray, np.ndarray]:
    """tau (n_tau,), init-averaged conjugated C (10 seeds, 2 snapshots, n_tau)."""
    d = os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1")
    acc: dict[int, list] = {}
    tau = None
    for f in glob.glob(os.path.join(d, "r*_i*.h5")):
        r, _ = map(int, re.findall(r"r(\d+)_i(\d+)\.h5", f)[0])
        with h5py.File(f, "r") as h:
            acc.setdefault(r, []).append(np.conj(h["autocorr/default/C"][()]))
            t = h["autocorr/tprime"][()]
        assert tau is None or np.array_equal(t, tau)
        tau = t
    assert sorted(acc) == SEEDS10 and all(len(v) == 50 for v in acc.values()), d
    return tau, np.array([np.mean(acc[r], axis=0) for r in SEEDS10])


def med_ci(x: np.ndarray) -> tuple[float, float, float, int]:
    x = x[np.isfinite(x)]
    if len(x) < 3:
        return (float(np.median(x)) if len(x) else np.nan, np.nan, np.nan, int(len(x)))
    bs = [np.median(x[rng.integers(0, len(x), len(x))]) for _ in range(2000)]
    return float(np.median(x)), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5)), int(len(x))


def part1() -> dict:
    e44 = json.load(open(os.path.join(REP, "E044_numbers.json")))
    sin2 = np.array(json.load(open(os.path.join(REP, "E045_numbers.json")))["sin2"])
    bins = {"<0.1": sin2 < 0.1, "0.1-0.5": (sin2 >= 0.1) & (sin2 <= 0.5), ">0.5": sin2 > 0.5}
    out = {}
    for W in ("0", "5", "10"):
        wd = list(e44[W]["wd"])
        TR = np.array(e44[W]["TR"], dtype=float)                                    # (150, n_wd)
        row = {"wd": wd, "bins": {}, "weak4": {}}
        for b, m in bins.items():
            row["bins"][b] = {"n_real": int(m.sum()), "per_wd": [med_ci(TR[m, j]) for j in range(len(wd))]}
        for s in WEAK4:
            row["weak4"][str(s)] = TR[s - 309].tolist()
        w4 = TR[[s - 309 for s in WEAK4]]
        row["weak4_median"] = [float(np.nanmedian(w4[:, j])) for j in range(len(wd))]
        out[W] = row
        print(f"\n(1) W = {W}: median TR [95 %] (n) per probe frequency")
        for b in bins:
            print(f"   tilt {b:7s} n_real {row['bins'][b]['n_real']:3d}: " + "  ".join(
                f"{f:g}:{v[0]:.2f}[{v[1]:.2f},{v[2]:.2f}]({v[3]})" for f, v in zip(wd, row["bins"][b]["per_wd"])))
        print("   weak4 median: " + "  ".join(f"{f:g}:{v:.2f}" for f, v in zip(wd, row["weak4_median"])))
        for s in WEAK4:
            print(f"   r{s}: " + "  ".join(f"{f:g}:{v:.2f}" for f, v in zip(wd, row["weak4"][str(s)])))
    return out


def part23() -> dict:
    e41 = json.load(open(os.path.join(REP, "E041_numbers.json")))
    wd = e41["wd"]
    j35, j40, j45 = wd.index(3.5), wd.index(4.0), wd.index(4.5)
    om = np.array([3.5, 4.0, 4.5])
    omega = np.concatenate([om, -om])
    out = {}
    for W in (0, 5, 10):
        tau, C = load_C(W)
        TR = np.array(e41["per_W"][str(W)]["TR"], dtype=float)[:, [j35, j40, j45]]   # (10, 3)
        K = np.array(e41["per_W"][str(W)]["K"], dtype=float)                           # (10,)
        row = {"TR": TR.tolist(), "K": K.tolist()}
        for kind in ("blackman", "hann"):
            S1 = spec_at(C[:, 1], tau, omega, kind)                                    # (10, 6)
            S0 = spec_at(C[:, 0], tau, omega, kind)
            R = S1[:, :3] / S1[:, 3:]
            R0 = S0[:, :3] / S0[:, 3:]
            ctr = R[:, 1] / R[:, [0, 2]].mean(1)
            row[kind] = {"R": R.tolist(), "R0": R0.tolist(), "contrast": ctr.tolist()}
        out[W] = row
        b = row["blackman"]
        R, R0, ctr = np.array(b["R"]), np.array(b["R0"]), np.array(b["contrast"])
        h = np.array(row["hann"]["R"])
        # the 8 seeds with a decaying tail (E041/E043): r313 and r316 have kappa_- <= 0 or a rising -X tail
        tail = np.isfinite(TR).all(1) & (TR > 0).all(1) & ~np.isin(SEEDS10, [313, 316])
        print(f"\n(2,3) W = {W}: null R0 rms dev {np.sqrt(np.mean((R0 - 1) ** 2)):.3f}, max |R0-1| {np.abs(R0 - 1).max():.3f}"
              f" (Hann: {np.sqrt(np.mean((np.array(row['hann']['R0']) - 1) ** 2)):.3f})")
        for k, s in enumerate(SEEDS10):
            print(f"   r{s}: TR {TR[k, 0]:6.2f} {TR[k, 1]:6.2f} {TR[k, 2]:6.2f} | R(B) {R[k, 0]:.2f} {R[k, 1]:.2f} {R[k, 2]:.2f}"
                  f" | R(H) {h[k, 0]:.2f} {h[k, 1]:.2f} {h[k, 2]:.2f} | TR/R on {TR[k, 1] / R[k, 1]:6.2f} | Rcon {ctr[k]:.2f}"
                  f" (H {row['hann']['contrast'][k]:.2f}) K {K[k]:.2f}")
        for kind in ("blackman", "hann"):
            Rk = np.array(row[kind]["R"])
            q_on = TR[tail, 1] / Rk[tail, 1]
            q_off = (TR[tail][:, [0, 2]] / Rk[tail][:, [0, 2]]).ravel()
            row[kind]["TR_over_R_on"] = (float(np.median(q_on)), float(q_on.min()), float(q_on.max()), int(tail.sum()))
            row[kind]["TR_over_R_off"] = (float(np.median(q_off)), float(q_off.min()), float(q_off.max()))
            row[kind]["seedmean_on_tail_R"] = (float(TR[tail, 1].mean()), float(Rk[tail, 1].mean()))
            print(f"   {kind}: TR/R on median {np.median(q_on):.2f} ({q_on.min():.2f}-{q_on.max():.2f}), n {tail.sum()};"
                  f" off median {np.median(q_off):.2f} ({q_off.min():.2f}-{q_off.max():.2f}); seed mean on: tail"
                  f" {TR[tail, 1].mean():.2f}, R {Rk[tail, 1].mean():.2f}")
        row["tail_defined"] = [bool(x) for x in tail]
    return out


def main() -> None:
    r1 = part1()
    r23 = part23()
    json.dump({"part1": r1, "part23": {str(k): v for k, v in r23.items()}},
              open(os.path.join(REP, "E048_numbers.json"), "w"), indent=1)

    use_style()
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), squeeze=False)
    ax = axes[0, 0]
    ax.axhline(1, **GUIDE)
    for W in ("0", "5", "10"):
        c = COL[int(W)]
        wd = np.array(r1[W]["wd"])
        for b, mk, ls, lab in (("<0.1", "o", "-", r"$\langle\sin^2\theta\rangle$ < 0.1"),
                               (">0.5", "s", "--", r"$\langle\sin^2\theta\rangle$ > 0.5")):
            v = np.array(r1[W]["bins"][b]["per_wd"], dtype=float)
            ax.errorbar(wd + (0.04 if b == ">0.5" else 0), v[:, 0], yerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]],
                        fmt=mk + ls, ms=4.5, color=c, mec=edge(c), mew=0.6, elinewidth=0.8, lw=1.0,
                        mfc=c if b == "<0.1" else "white",
                        label=(rf"$W$ = {W}" if b == "<0.1" else None), zorder=3 if b == "<0.1" else 2)
    ax.plot([], [], "o-", color="0.4", ms=4, label=r"$\langle\sin^2\theta\rangle$ < 0.1")
    ax.plot([], [], "s--", color="0.4", mfc="white", ms=4, label=r"$\langle\sin^2\theta\rangle$ > 0.5")
    ax.set_yscale("log")
    ax.set_yticks([0.8, 1, 1.5, 2, 3])
    ax.set_yticklabels(["0.8", "1", "1.5", "2", "3"])
    ax.minorticks_off()
    ax.set_xlabel(r"probe frequency $\omega_d$ (MHz)")
    ax.set_ylabel(r"median tail ratio $\kappa_+/\kappa_-$")
    ax.set_title("(a) 150 realizations, by tilt")
    ax.legend(loc="upper right", fontsize=6.5, ncol=1)
    ax = axes[0, 1]
    lim = (0.7, 3.0)
    ax.plot((0.7, 5), (0.7, 5), **GUIDE)
    for W in (0, 5, 10):
        c = COL[W]
        row = r23[W]
        TR, R = np.array(row["TR"]), np.array(row["blackman"]["R"])
        tail = np.array(row["tail_defined"])
        for j, (mk, lab) in enumerate((("<", "3.5"), ("o", "4.0"), (">", "4.5"))):
            ax.plot(R[tail, j], TR[tail, j], mk, ms=6 if j == 1 else 4.5, color=c, mec=edge(c) if j == 1 else c,
                    mew=0.6 if j == 1 else 0.9,
                    mfc=c if j == 1 else "white", zorder=3 if j == 1 else 2,
                    label=(rf"$W$ = {W}" if j == 1 else None))
    ax.plot([], [], "<", color="0.4", mfc="white", ms=4.5, label="3.5 MHz")
    ax.plot([], [], ">", color="0.4", mfc="white", ms=4.5, label="4.5 MHz")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlim(*lim)
    ax.set_ylim(0.7, 5.0)
    ax.set_xticks([0.8, 1, 1.5, 2, 3])
    ax.set_yticks([0.8, 1, 1.5, 2, 3, 4])
    ax.set_xticklabels(["0.8", "1", "1.5", "2", "3"])
    ax.set_yticklabels(["0.8", "1", "1.5", "2", "3", "4"])
    ax.minorticks_off()
    ax.set_xlabel(r"$S_1(+\omega_d)/S_1(-\omega_d)$, Blackman")
    ax.set_ylabel(r"tail ratio $\kappa_+/\kappa_-$")
    ax.set_title("(b) r309–318, filled: on resonance")
    ax.legend(loc="upper left", fontsize=6.5)
    fig.suptitle(r"One cooling cycle at $\sqrt{2}\Omega_c$ = 4.0 MHz")
    fig.tight_layout(h_pad=0.6, w_pad=0.6)
    fig.savefig(os.path.join(FIG, "K9_C2_reproduction.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
