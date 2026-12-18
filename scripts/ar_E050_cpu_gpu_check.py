#!/usr/bin/env python3
"""Autoresearch E050 (N5 part ii): CPU run against the July GPU probe run, W = 10, r309, L = 17, sqrt2*Omega = 4.0 MHz.

Data (read only), one cooling cycle at 4.0 MHz then a forced +X or -X reset and a probe at 4.0 MHz, dt = 2 us, 100 steps:
  CPU  results/detect_cycle1_W10_Omega2.828_reset{p,m}X_val/r309_i{14..63}.h5   (December 2026 validation, arrays
       210264/210268, one file per init; averaged here over the 50 inits)
  GPU  ../MBC_dynamite_gpu/results/detect_cycle1_W10_Omega2.828_resetpX/r309.h5   (July fine scan, +X only; batched,
       init-averaged over inits 14-63)
       ../MBC_dynamite_gpu/results/prod_reset_L17_Omega2.828_W10_reset{p,m}X/r309.h5   (July coarse probe, +X and -X)
Pairs: CPU-GPU (+X fine, +X coarse, -X coarse) and GPU-GPU (+X fine vs +X coarse, the 7.5e-15 pair of E041).
Relative difference per time point: |dE| / |E_GPU(t)| and |dE| / |E_GPU(0)|; max and rms over the 101 points.
Outputs: autoresearch/reports/E050_numbers.json, autoresearch/figures/N5_cpu_gpu_check.png.
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_E050_cpu_gpu_check.py
"""

import json
import os
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import CRIMSON, GRAY, GUIDE, NAVY, SKY, edge, use_style  # noqa: E402

GPU = os.path.abspath(os.path.join(REPO, "..", "MBC_dynamite_gpu", "results"))
OBS = ["NV energy", "NV-P1 energy", "P1-P1 energy", "total energy"]


def cpu(sign: str) -> dict[str, np.ndarray]:
    d = os.path.join(REPO, "results", f"detect_cycle1_W10_Omega2.828_reset{sign}X_val")
    acc = {k: [] for k in OBS + ["times"]}
    attrs = []
    for i in range(14, 64):
        with h5py.File(os.path.join(d, f"r309_i{i}.h5"), "r") as h:
            for k in acc:
                acc[k].append(h[k][()])
            attrs.append(str(h.attrs.get("reset_outcome")))
    out = {k: np.mean(v, axis=0) for k, v in acc.items()}
    assert all(np.array_equal(t, acc["times"][0]) for t in acc["times"])
    out["_outcome"] = sorted(set(attrs))
    return out


def gpu(path: str) -> dict[str, np.ndarray]:
    with h5py.File(path, "r") as h:
        assert int(h.attrs["realization_seed"]) == 309 and int(h.attrs["init_state_seed_base"]) == 14
        assert int(h.attrs["n_init_states"]) == 50
        return {k: h[k][()] for k in OBS + ["times"]}


def compare(a: dict, b: dict) -> dict:
    assert np.allclose(a["times"], b["times"])
    res = {}
    for k in OBS:
        d = np.abs(a[k] - b[k])
        rel_t = d / np.abs(b[k])
        rel_0 = d / abs(b[k][0])
        res[k] = {"max_rel_pointwise": float(rel_t.max()), "rms_rel_pointwise": float(np.sqrt(np.mean(rel_t ** 2))),
                  "max_rel_to_t0": float(rel_0.max()), "rms_rel_to_t0": float(np.sqrt(np.mean(rel_0 ** 2))),
                  "max_abs": float(d.max())}
    return res


def main() -> None:
    c = {s: cpu(s) for s in "pm"}
    g = {"fine_p": gpu(os.path.join(GPU, "detect_cycle1_W10_Omega2.828_resetpX", "r309.h5")),
         "coarse_p": gpu(os.path.join(GPU, "prod_reset_L17_Omega2.828_W10_resetpX", "r309.h5")),
         "coarse_m": gpu(os.path.join(GPU, "prod_reset_L17_Omega2.828_W10_resetmX", "r309.h5"))}
    pairs = {"CPU +X vs GPU fine +X (CPU-GPU)": (c["p"], g["fine_p"]),
             "CPU +X vs GPU coarse +X (CPU-GPU)": (c["p"], g["coarse_p"]),
             "CPU -X vs GPU coarse -X (CPU-GPU)": (c["m"], g["coarse_m"]),
             "GPU fine +X vs GPU coarse +X (GPU-GPU)": (g["fine_p"], g["coarse_p"]),
             "control: CPU +X vs GPU coarse -X (wrong pair)": (c["p"], g["coarse_m"])}
    out = {"cpu_reset_outcome_attr": {s: c[s]["_outcome"] for s in "pm"}}
    for name, (a, b) in pairs.items():
        r = compare(a, b)
        out[name] = r
        e = r["NV energy"]
        worst = max(r[k]["max_rel_pointwise"] for k in OBS)
        print(f"{name:48s} NV energy: max rel {e['max_rel_pointwise']:.2e} rms {e['rms_rel_pointwise']:.2e} "
              f"(to |E(0)|: max {e['max_rel_to_t0']:.2e} rms {e['rms_rel_to_t0']:.2e}); worst obs max rel {worst:.2e}")
    print("CPU reset_outcome attrs:", out["cpu_reset_outcome_attr"])
    json.dump(out, open(os.path.join(REPO, "autoresearch", "reports", "E050_numbers.json"), "w"), indent=1)

    use_style()
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.2), squeeze=False)
    t = g["coarse_p"]["times"]
    ax = axes[0, 0]
    for s, col, lab, gk in (("p", NAVY, "+X", "coarse_p"), ("m", CRIMSON, "−X", "coarse_m")):
        e0 = g[gk]["NV energy"][0]
        ax.plot(t, g[gk]["NV energy"] / e0, "-", color=col, lw=2.2, alpha=0.45, label=f"GPU, {lab}")
        ax.plot(t[::4], c[s]["NV energy"][::4] / e0, "o", ms=3.5, color=col, mec=edge(col), mew=0.6,
                label=f"CPU, {lab}")
    ax.set_xlabel(r"$t$ (μs)")
    ax.set_ylabel(r"$E_\mathrm{NV}(t)/E_\mathrm{NV}(0)$")
    ax.set_title("(a) init-averaged NV energy")
    ax.legend(loc="lower left", fontsize=6.5)
    ax = axes[0, 1]
    for name, col, mk in (("CPU +X vs GPU coarse +X (CPU-GPU)", NAVY, "o"), ("CPU -X vs GPU coarse -X (CPU-GPU)", CRIMSON, "o"),
                          ):
        a, b = pairs[name]
        d = np.abs(a["NV energy"] - b["NV energy"]) / abs(b["NV energy"][0])
        d = np.where(d > 0, d, 1e-17)
        lab = {"o": "CPU − GPU", "s": "GPU fine − GPU coarse, +X"}[mk] + ("" if mk == "s" else (", +X" if col == NAVY else ", −X"))
        ax.semilogy(t, d, mk, ms=2.8, color=col, mec=edge(col) if mk == "o" else col, mew=0.4, label=lab)
    ax.set_xlabel(r"$t$ (μs)")
    ax.set_ylabel(r"$|\Delta E_\mathrm{NV}|\,/\,|E_\mathrm{NV}(0)|$")
    ax.set_ylim(1e-16, 1e-6)
    ax.set_title("(b) CPU − GPU")
    ax.legend(loc="upper left", fontsize=6.5)
    ax.text(0.97, 0.05, "GPU fine scan − GPU coarse, +X: 0 at every point", transform=ax.transAxes, ha="right",
            va="bottom", fontsize=6.5, color=GRAY)
    fig.suptitle(r"$L$ = 17, $W$ = 10, r309, 50 inits, $\sqrt{2}\Omega$ = 4.0 MHz, one cycle then probe")
    fig.tight_layout(h_pad=0.6, w_pad=0.6)
    fig.savefig(os.path.join(REPO, "autoresearch", "figures", "N5_cpu_gpu_check.png"))
    print("wrote figure")


if __name__ == "__main__":
    main()
