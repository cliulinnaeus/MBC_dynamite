"""Score of the E024 scan against E024_theorist.md part 2. Estimators chosen before computing (2026-12-18):
G = (A - S_far)/(S0 - S_far), S_far = mean of A over |delta| in {32, 36, 40} (both signs); values at +-delta averaged.
(1) G at delta = 1/(2 f_table), interpolated; "stays positive through the first tilt period" = G > 0 at every grid
    point with 0 < |delta| <= 1/f_table (mean of the two sides).
(2) frequency: peak of the Hann-windowed power of G over |delta| <= 3 us (0.05 us grid, zero-padded x16) above 0.3
    cycles/us.
(3) envelope: env(delta) = max |G| over the grid points within half a table tilt period of delta (per side, then the
    mean of the two sides' half-widths); half-width = first delta > 0 with env < 0.5.
(4) correlation over |delta| <= 5 us on the grid points shared with the 0.2 us profiles: G(delta) against
    (a) the E023 cross-period chain (T' = T +- 40, X+ and X- averaged) profile around T', mirrored, and
    (b) the profile of m = 100 minus m = 1 around T (E017 curves), both through the same statistic, each divided by its value at d = 0 (sign as G).
(5) B in kHz, seed mean over 15 seeds at |delta| = 5 ... 40; drop between 5 and 40.
"""
import sys, pickle, numpy as np
sys.path.insert(0, ".")
import autoresearch_E024scan_report as rp, autoresearch_E024scan as r, autoresearch_E017 as b17
from scipy.stats import spearmanr
data = rp.load()
X = r.SHIFTS; I0 = rp.I0
TAB = {320: (2.00, .13, .5), 311: (1.56, .17, .6), 313: (1.16, .22, .9), 321: (.93, .27, 1.5), 317: (.83, .31, 1.7),
       312: (.80, .32, 2.3), 318: (.80, .32, 2.5), 315: (.70, .36, 5.0), 316: (.69, .37, 6.4), 310: (.69, .37, 6.8),
       319: (.83, .31, 7.2), 309: (.68, .37, 8.5), 314: (.66, .39, 17), 322: (.64, .39, 99), 323: (.65, .39, 99)}
SEL = list(range(309, 322))
e23 = pickle.load(open(r.E023, "rb"))["data"]
WIN = r.WIN
def sym(y):  # mean of +delta and -delta, on delta >= 0
    return 0.5 * (y[I0:] + y[I0::-1])
pos = X[I0:]
def stat_curve(c, t0, tgrid, d):
    """statistic at t = t0 + d from curve c sampled at tgrid (0.2 us steps)."""
    i0 = int(round((t0 + d - tgrid[0]) / 0.2)); idx = i0 + np.arange(-50, 51)
    return c[i0] - c[idx].mean()
rows = []
for s in range(309, 324):
    m, e = (lambda c: ({k: v.mean(0) for k, v in c.items()}, None))(rp.curves(data, s))
    A = m["A"]; S0 = A[I0]
    far = np.isin(np.round(np.abs(X), 6), [32, 36, 40]); Sfar = A[far].mean()
    G = (A - Sfar) / (S0 - Sfar); g = sym(G)
    f, z, hw = TAB[s]
    half = 1 / (2 * f)
    G_half = np.interp(half, pos, g)
    first = (pos > 0) & (pos <= 1 / f + 1e-9)
    stays_pos = bool((g[first] > 0).all())
    fine = np.abs(X) <= 3 + 1e-9
    y = G[fine] - G[fine].mean(); y = y * np.hanning(len(y))
    nfft = 16 * len(y); fr = np.fft.rfftfreq(nfft, 0.05); pw = np.abs(np.fft.rfft(y, nfft)) ** 2
    ok = fr > 0.3; f_meas = fr[ok][np.argmax(pw[ok])]
    hws = []
    for side in (1, -1):
        idx = np.arange(I0, len(X)) if side > 0 else np.arange(I0, -1, -1)
        xs, gs = np.abs(X[idx]), np.abs(G[idx])
        env = np.array([gs[np.abs(xs - x) <= half + 1e-9].max() for x in xs])
        below = np.flatnonzero((env < 0.5) & (xs > 0))
        hws.append(xs[below[0]] if len(below) else np.nan)
    hw_meas = np.nanmean(hws)
    # (4) profiles at 0.2 us grid
    dgrid = np.round(np.arange(-25, 26) * 0.2, 10)
    dgrid = dgrid[np.isin(dgrid, np.round(X, 10))]
    Ga = G[[int(np.flatnonzero(np.isclose(X, d))[0]) for d in dgrid]]
    pa, pb = [], []
    for T in r.PERIODS:
        T = int(T); d23 = e23[(s, 10, T)]
        tg = T + 40 + np.round(np.arange(-100, 101) * 0.2, 10); tg2 = T - 40 + np.round(np.arange(-100, 101) * 0.2, 10)
        prof_a = [0.5 * (stat_curve(d23["X+ at T'"]["ns"], T + 40, tg, -d) + stat_curve(d23["X- at T'"]["ns"], T - 40, tg2, -d)) for d in dgrid]
        pa.append(prof_a)
        z1 = np.load(f"{b17.OUT}/R{s}_W10_m1.npz"); z100 = np.load(f"{b17.OUT}/R{s}_W10_m100.npz")
        t1 = z1[f"t_T{T}"]
        pb.append([stat_curve(z100[f"ns_T{T}"], T, t1, d) - stat_curve(z1[f"ns_T{T}"], T, t1, d) for d in dgrid])
    pa, pb = np.mean(pa, 0), np.mean(pb, 0)
    j0 = int(np.flatnonzero(np.isclose(dgrid, 0))[0])
    pa, pb = pa / pa[j0], pb / pb[j0]          # normalized to 1 at d = 0, as G (E024: "both normalized")
    ca, cb = np.corrcoef(Ga, pa)[0, 1], np.corrcoef(Ga, pb)[0, 1]
    rows.append(dict(seed=s, S0=1e0*S0, Sfar=Sfar, f_tab=f, f_meas=f_meas, f_ratio=f_meas / f, G_half=G_half, stays_pos=stays_pos,
                     hw_tab=hw, hw_meas=hw_meas, hw_ratio=hw_meas / hw, corr_a=ca, corr_b=cb,
                     B5=np.mean([m["B"][np.isclose(np.abs(X), 5)]]), B40=np.mean(m["B"][np.isclose(np.abs(X), 40)]),
                     B_far=np.mean(m["B"][np.abs(X) >= 5])))
import pandas as pd
pd.set_option("display.width", 250, "display.float_format", lambda x: f"{x:.3g}")
df = pd.DataFrame(rows); print(df.to_string(index=False))
d13 = df[df.seed.isin(SEL)]
print("\n(1) G(half period) <= -0.4:", int((d13.G_half <= -0.4).sum()), "of 13; stays positive through first period:", int(d13.stays_pos.sum()))
fr12 = d13[d13.seed != 320] if False else d13
print("(2) frequency within 10 %:", int((np.abs(d13.f_ratio - 1) <= 0.1).sum()), "of 13 (320 included; step resolves all)")
print("(3) half-width within x2:", int(((d13.hw_ratio >= 0.5) & (d13.hw_ratio <= 2)).sum()), "of 13; Spearman",
      round(spearmanr(d13.hw_tab, d13.hw_meas, nan_policy="omit").correlation, 2), "; measured span", d13.hw_meas.min(), "-", d13.hw_meas.max())
print("(4a) corr >= 0.8:", int((d13.corr_a >= 0.8).sum()), "of 13;  (4b):", int((d13.corr_b >= 0.8).sum()), "of 13")
print("(5) B seed mean over 15 (kHz): at 5", round(df.B5.mean(), 1), " at 40", round(df.B40.mean(), 1), " all |delta|>=5", round(df.B_far.mean(), 1),
      " drop 5->40:", round(1 - df.B40.mean() / df.B5.mean(), 3))
