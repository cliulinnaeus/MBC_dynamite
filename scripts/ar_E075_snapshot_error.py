"""Autoresearch E075 item 5: error of the snapshot-run statistic from the December 4.0 MHz autocorrelation data.

Data: results/nv_field_autocorr_L17_W{W}_Omega2.828_n1/r{s}_i{i}.h5, snapshot 0 = Haar state (S_0), snapshot 1 =
after one cooling cycle at 4.0 MHz (S_1 at t_w = 0), C(tau) to 200 us (conjugated, as sweep_D1_first_look.py).
Statistic of E036/E062: A(c) = [R(+c) - R(-c)]/c, R(+-c) = band sum of S_1 over +-c +- 0.10 MHz / same of S_0,
X = A(4.0) - mean(A(3.0), A(5.0)); P(t_w) = sum_s X_s(t_w) / sum_s X_s(0) over the weak five (309, 310, 312, 315, 317).
Errors: bootstrap over the 50 initial states per seed (S_0 and S_1 resampled together), 2000 resamples.
P error, projected: X(t_w) = P X(0) with the same noise per window as X(0) (E062's assumption), noise of X(t_w)
and X(0) taken independent (upper end) and fully correlated in the population part (lower end, sigma_P = sigma_X0 |1-P| / sum X0 ... see report).
Output: autoresearch/reports/E075_numbers.json
"""
from __future__ import annotations

import json
import os
import sys

import numpy as np

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "scripts"))
from sweep_D1_first_look import band, read_dir, spectra  # noqa: E402

WEAK = [309, 310, 312, 315, 317]
WS = [0, 5, 10]
C0, CTRL = 4.0, (3.0, 5.0)
HALF = 0.10
N_BOOT = 2000
rng = np.random.default_rng(75)


def X_of(s0: np.ndarray, s1: np.ndarray, om: np.ndarray) -> float:
    """s0, s1: (n_init, n_omega) of one seed -> X."""
    S0, S1 = s0.mean(0), s1.mean(0)

    def R(c: float) -> float:
        m = band(om, c - HALF, c + HALF)
        return S1[m].sum() / S0[m].sum()

    def A(c: float) -> float:
        return (R(c) - R(-c)) / c

    return A(C0) - 0.5 * (A(CTRL[0]) + A(CTRL[1]))


def main() -> None:
    om = np.concatenate([np.arange(-5.2, -2.79, 0.005), np.arange(2.8, 5.21, 0.005)])
    out = {}
    for W in WS:
        tau, C = read_dir(os.path.join(REPO, "results", f"nv_field_autocorr_L17_W{W}_Omega2.828_n1"), [0, 1])
        S = spectra(C, tau, om)                     # (10 seeds, 50 inits, 2, n_om)
        seeds = list(range(309, 319))
        rows, boots = {}, []
        for s in WEAK:
            k = seeds.index(s)
            s0, s1 = S[k, :, 0], S[k, :, 1]
            x = X_of(s0, s1, om)
            b = np.array([X_of(s0[idx], s1[idx], om) for idx in rng.integers(0, 50, size=(N_BOOT, 50))])
            rows[s] = {"X0": float(x), "err": float(b.std())}
            boots.append(b)
        B = np.array(boots)                         # (5, N_BOOT)
        sumX = sum(rows[s]["X0"] for s in WEAK)
        sig_sum = float(B.sum(0).std())
        proj = {}
        for P in (0.3, 0.5, 0.8):
            proj[str(P)] = {"sigma_P_indep": float(np.sqrt(1 + P**2) * sig_sum / abs(sumX)),
                            "sigma_P_one_window": float(sig_sum / abs(sumX))}
        out[W] = {"seeds": rows, "sumX0": float(sumX), "sigma_sumX0": sig_sum, "rel_err_sumX0": float(sig_sum / abs(sumX)),
                  "projected_sigma_P": proj}
        print(W, {s: (round(v["X0"], 3), round(v["err"], 3)) for s, v in rows.items()}, "sum", round(sumX, 3), "+-", round(sig_sum, 3), flush=True)
    with open(os.path.join(REPO, "autoresearch", "reports", "E075_numbers.json"), "w") as f:
        json.dump({str(k): v for k, v in out.items()}, f, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))


if __name__ == "__main__":
    main()
