#!/usr/bin/env python3
"""Figure for findings N5 (i): the autocorrelation computed from a saved state equals the in-run snapshot, L = 17.

Data (read only):
    new  results/val_nv_field_autocorr_L17_W10_Oc2.828_s1/r309_i{14..18}.h5   C (1, 2001), from the saved state
    old  results/nv_field_autocorr_L17_W10_Omega2.828_n1/r309_i{14..18}.h5    C (2, 2001), snapshot 1 = in-run
Panel a: Re and Im of C(t') for one pair, both paths overlaid. Panel b: |Delta C|(t') for the 5 pairs, against the
size of C and against the difference to the Haar snapshot (what a wrong state would give).

Output: autoresearch/figures/N5_method_checks.png
Run: env -u MPLBACKEND ~/anaconda3/envs/py312/bin/python scripts/ar_N5_method_check_figure.py
"""

import os
import sys

import h5py
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from plot_style import CRIMSON, GRAY, NAVY, sequential, use_style  # noqa: E402

NEW = os.path.join(REPO, "results", "val_nv_field_autocorr_L17_W10_Oc2.828_s1", "r309_i{}.h5")
OLD = os.path.join(REPO, "results", "nv_field_autocorr_L17_W10_Omega2.828_n1", "r309_i{}.h5")
INITS = range(14, 19)


def main() -> None:
    use_style()
    fig, (a, b) = plt.subplots(1, 2, figsize=(8.4, 3.2))
    col = sequential(5)
    for k, i in enumerate(INITS):
        with h5py.File(NEW.format(i)) as hn, h5py.File(OLD.format(i)) as ho:
            cn, co = hn["autocorr/default/C"][0], ho["autocorr/default/C"][()]
            tp = hn["autocorr/tprime"][()]
            assert np.array_equal(tp, ho["autocorr/tprime"][()])
        if k == 0:
            a.plot(tp, co[1].real, color=NAVY, lw=2.2, alpha=0.45, label="Re, in-run snapshot")
            a.plot(tp, cn.real, color=NAVY, lw=0.7, ls="--", label="Re, from saved state")
            a.plot(tp, co[1].imag, color=CRIMSON, lw=2.2, alpha=0.45, label="Im, in-run snapshot")
            a.plot(tp, cn.imag, color=CRIMSON, lw=0.7, ls="--", label="Im, from saved state")
            b.semilogy(tp, np.abs(co[1]), color=GRAY, lw=0.7, label=r"$|C|$")
            b.semilogy(tp, np.abs(co[0] - co[1]) + 1e-16, color=GRAY, lw=0.7, ls=":",
                       label="|Haar snapshot − in-run|")
        b.semilogy(tp, np.abs(cn - co[1]) + 1e-16, color=col[k], lw=0.7, label=f"|Δ$C$|, i{i}")
    a.set_xlim(0, 20)
    a.set_xlabel(r"$t$′ (μs)")
    a.set_ylabel(r"$C(t$′$)$ (MHz$^2$)")
    a.set_title("r309, i14")
    a.legend(loc="center right", fontsize=6.5)
    b.set_xlim(0, 200)
    b.set_ylim(1e-14, 10)
    b.set_xlabel(r"$t$′ (μs)")
    b.set_ylabel("absolute value")
    b.set_title("r309, 5 initial states")
    b.legend(loc="center right", fontsize=6.5, ncols=2)
    fig.suptitle(r"$L$ = 17, $W$ = 10, $\sqrt{2}\Omega_c$ = 4.0 MHz")
    fig.tight_layout(h_pad=0.6, w_pad=0.4)
    out = os.path.join(REPO, "autoresearch", "figures", "N5_method_checks.png")
    assert not os.path.exists(out)
    fig.savefig(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
