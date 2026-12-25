# E093 (dynamite): three checks on the hole-relaxation data (E088)

Tier A, data on disk only. Script `scripts/ar_E093_checks.py` (numbers `E093_numbers.json`). Figure
`autoresearch/figures/E093_checks.png` comes from notebook 04, section 10 (rerunnable). This report was written
before the Theorist's prediction (results.tsv E091p, `E091_theorist.md`) was opened.

**Statistics.**
- Tail ratio κ₊/κ₋, with κ = −ln[x(200)/x(4)]/196, on the curves averaged over the 50 initial states of one
  realization.
- K = tail ratio at ω_d = ω_c, divided by the median tail ratio over the probes at |ω_d − ω_c| ≥ 0.06 MHz.
- Probe share = ln K(t_w) / ln K(0). It is defined where K > 0 at both times.
- Spectral share is the E089 statistic:
  - R(w) = band sum of S_tw / band sum of S_0 in w ± 0.10 MHz;
  - n∓ = R(∓ω_c) minus the mean R of the two control windows;
  - X = (n₊ − n₋)/ω_c;
  - per seed X(t_w)/X(0); pooled P = ΣX(t_w)/ΣX(0) over the weak five (309, 310, 312, 315, 317).
- Errors: jackknife over seeds, paired across t_w.

## 1. Per-seed probe share and spectral share (W = 10, weak five)

Each cell gives probe share | spectral share. Spectral controls are at ±1 MHz.

| t_w | ω_c | 309 | 310 | 312 | 315 | 317 | std probe | std spectral | corr |
|---|---|---|---|---|---|---|---|---|---|
| 100 | 3.0 | 0.81 \| 0.67 | 0.71 \| 0.47 | 0.67 \| 0.22 | 0.68 \| 0.71 | 0.68 \| 0.44 | 0.058 | 0.198 | +0.53 |
| 100 | 4.0 | 0.84 \| 0.64 | 0.73 \| 0.27 | 0.68 \| 0.44 | 0.70 \| 0.63 | 0.70 \| 0.25 | 0.062 | 0.187 | +0.48 |
| 100 | 5.0 | 0.88 \| 0.64 | 0.77 \| 0.27 | 0.72 \| 0.14 | 0.73 \| 0.76 | 0.75 \| 0.62 | 0.065 | 0.268 | +0.27 |
| 200 | 3.0 | 0.79 \| 0.60 | 0.69 \| 0.38 | 0.65 \| 0.04 | 0.64 \| 0.62 | 0.66 \| 0.43 | 0.060 | 0.233 | +0.40 |
| 200 | 4.0 | 0.81 \| 0.48 | 0.72 \| 0.29 | 0.66 \| 0.35 | 0.67 \| 0.46 | 0.68 \| 0.40 | 0.060 | 0.076 | +0.33 |
| 200 | 5.0 | 0.86 \| 0.57 | 0.76 \| 0.45 | 0.70 \| −0.03 | 0.68 \| 0.57 | 0.72 \| 0.33 | 0.072 | 0.250 | +0.40 |

- **Answer.** At W = 10 the probe share is nearly the same from seed to seed: 0.67–0.88, std 0.06–0.07.
  - The spectral share varies 3–4× more: std 0.19–0.27, except 0.08 at 200 μs, 4.0 MHz.
  - The two statistics follow each other only weakly: correlation +0.27 to +0.53 over five seeds.
  - The same seed order holds at all three ω_c for the probe share (309 > 310 > rest). 309 is highest in both
    statistics.
- At the other W the probe share is not uniform (t_w = 100 μs, all seeds with a defined K):
  - W = 0: 0.06–0.72;
  - W = 5: −0.24 to 0.79.
  - One outlier: W0, 5.0 MHz, seed 314 gives 8.93, because ln K(0) is near 0 there.
  - The uniformity is a W = 10 property.

## 2. Spectral share P with nearer control windows (weak five)

| t_w | W | ω_c = 3.0: 0.3 / 0.5 / 1.0 MHz | 4.0 | 5.0 |
|---|---|---|---|---|
| 100 | 0 | 0.15±0.11 / 0.10±0.11 / 0.29±0.13 | 0.16±0.35 / 0.27±0.33 / 0.38±0.26 | 0.20±0.47 / 0.33±0.27 / 0.37±0.13 |
| 100 | 5 | 0.14±0.16 / 0.22±0.14 / 0.34±0.06 | 0.16±0.20 / 0.37±0.16 / 0.38±0.11 | 0.04±0.26 / 0.25±0.14 / 0.31±0.15 |
| 100 | 10 | 0.40±0.08 / 0.42±0.13 / 0.51±0.09 | 0.35±0.12 / 0.38±0.07 / 0.45±0.09 | 0.37±0.15 / 0.38±0.19 / 0.47±0.12 |
| 200 | 0 | 0.17±0.08 / 0.14±0.13 / 0.25±0.09 | 0.04±0.19 / 0.04±0.23 / 0.34±0.18 | 0.20±0.10 / 0.12±0.37 / 0.35±0.09 |
| 200 | 5 | 0.20±0.10 / 0.21±0.10 / 0.30±0.05 | 0.19±0.17 / 0.36±0.11 / 0.40±0.09 | −0.02±0.29 / 0.18±0.18 / 0.19±0.06 |
| 200 | 10 | 0.31±0.11 / 0.38±0.11 / 0.43±0.10 | 0.26±0.10 / 0.30±0.07 / 0.39±0.04 | 0.20±0.12 / 0.22±0.16 / 0.39±0.09 |

- **Answer: no.** At W = 10, P does not rise towards the probe share (0.6–0.75) as the controls move in. It falls
  slightly:
  - at 100 μs, from 0.45–0.51 at ±1 MHz to 0.35–0.40 at ±0.3 MHz;
  - every ω_c and both t_w go the same way.
  - The fall at W = 10 is 0.10–0.19, each step within about 1σ, so the trend is only consistent in direction.
- The nearer controls do not close the gap between the spectral and probe statistics. Possible reason, not tested:
  the ±0.3 MHz windows reach 0.2–0.4 MHz from ω_c and may overlap the shoulders of the mark itself.
- At W = 0 and 5 the errors at ±0.3 MHz are as large as P (±0.1–0.5).

## 3. Energies across the wait

**What the wait recorded.**
- Each wait segment is one dynamite evolve step of 100 μs (H = H_P1, `P1_only`), from the cycle-1 end state.
- It recorded at t = 0 and 100 μs of the segment, i.e. t_w = 0, 100 for the first segment and 100, 200 for the
  second:
  - NV energy, NV–P1 energy;
  - P1 onsite energy (W > 0 only);
  - P1–P1 ZZ, P1–P1 energy, P1–P1 flip-flop;
  - total energy.
- `pairwise: false`, so there are **no bond-resolved energies during the wait**.
- Every wait starts exactly at the cycle-1 end: |difference| = 0, and 3e-9 for W0, 4.0, where the cycle reference is
  the pairwise production run on the same trajectories.

Change per term, in MHz (seed mean of init means, jackknife over 10 seeds). The cycle column is the change over
cycle 1 (t = 0 → 200 μs), i.e. what the cooling removed from that term.

| W | ω_c | term | cycle | wait 0→100 | wait 100→200 | wait 0→200 |
|---|---|---|---|---|---|---|
| 0 | 3.0 | flip-flop | −0.170±0.058 | +0.0038±0.0044 | −0.0022±0.0018 | +0.0016±0.0050 |
| 0 | 3.0 | Ising | −0.732±0.080 | −0.0038±0.0044 | +0.0022±0.0018 | −0.0016±0.0050 |
| 0 | 4.0 | flip-flop | −0.222±0.069 | +0.0083±0.0027 | −0.0017±0.0012 | +0.0066±0.0031 |
| 0 | 4.0 | Ising | −0.806±0.087 | −0.0083±0.0027 | +0.0017±0.0012 | −0.0066±0.0031 |
| 0 | 5.0 | flip-flop | −0.285±0.089 | +0.0151±0.0071 | +0.0030±0.0040 | +0.0181±0.0109 |
| 0 | 5.0 | Ising | −0.830±0.100 | −0.0151±0.0071 | −0.0030±0.0040 | −0.0181±0.0109 |
| 5 | 3.0 | flip-flop | −0.118±0.036 | +0.0097±0.0034 | −0.0001±0.0016 | +0.0096±0.0042 |
| 5 | 3.0 | Ising | −0.308±0.048 | −0.0136±0.0032 | −0.0013±0.0019 | −0.0148±0.0045 |
| 5 | 3.0 | onsite | −0.364±0.076 | +0.0039±0.0034 | +0.0014±0.0012 | +0.0052±0.0044 |
| 5 | 4.0 | flip-flop | −0.156±0.049 | +0.0114±0.0047 | +0.0027±0.0026 | +0.0141±0.0066 |
| 5 | 4.0 | Ising | −0.380±0.067 | −0.0132±0.0053 | −0.0038±0.0034 | −0.0170±0.0082 |
| 5 | 4.0 | onsite | −0.431±0.092 | +0.0018±0.0040 | +0.0011±0.0016 | +0.0029±0.0055 |
| 5 | 5.0 | flip-flop | −0.187±0.061 | +0.0137±0.0067 | +0.0031±0.0029 | +0.0167±0.0091 |
| 5 | 5.0 | Ising | −0.434±0.089 | −0.0124±0.0057 | −0.0040±0.0035 | −0.0163±0.0087 |
| 5 | 5.0 | onsite | −0.462±0.097 | −0.0013±0.0046 | +0.0009±0.0016 | −0.0004±0.0059 |
| 10 | 3.0 | flip-flop | −0.063±0.016 | +0.0003±0.0036 | +0.0019±0.0007 | +0.0023±0.0036 |
| 10 | 3.0 | Ising | −0.096±0.025 | +0.0001±0.0043 | −0.0004±0.0010 | −0.0002±0.0050 |
| 10 | 3.0 | onsite | −0.376±0.060 | −0.0005±0.0036 | −0.0015±0.0010 | −0.0020±0.0040 |
| 10 | 4.0 | flip-flop | −0.068±0.021 | +0.0002±0.0044 | +0.0022±0.0014 | +0.0023±0.0041 |
| 10 | 4.0 | Ising | −0.136±0.029 | +0.0031±0.0045 | −0.0009±0.0013 | +0.0023±0.0049 |
| 10 | 4.0 | onsite | −0.440±0.082 | −0.0033±0.0028 | −0.0013±0.0010 | −0.0046±0.0030 |
| 10 | 5.0 | flip-flop | −0.096±0.034 | +0.0044±0.0055 | +0.0013±0.0012 | +0.0057±0.0063 |
| 10 | 5.0 | Ising | −0.151±0.041 | +0.0008±0.0043 | −0.0013±0.0016 | −0.0005±0.0047 |
| 10 | 5.0 | onsite | −0.513±0.104 | −0.0052±0.0026 | −0.0000±0.0010 | −0.0052±0.0031 |

- At W = 0 the Ising change is exactly minus the flip-flop change: there is no onsite term and H_P1 is conserved.
- The 0→100 change carries nearly all of it. 100→200 changes are ≤ 0.004 MHz.

**O1 (pair tilt energy) is not available.**
- O1 = Σ J±_ij (b_i − b_j)² · E_ff,ij with b_i = J_0i/2 needs pairwise energies at t_w = 0, 100, 200. They exist only
  at t_w = 0 (end of cycle 1, 4.0 MHz) and not during the wait.
- Run that would give it (information for the human, not planned):
  - a `P1_only` wait from the cycle-1 end states over 0→200 μs;
  - time grid dt = 10 μs (20 steps), `pairwise: true`;
  - no probes, no spectra.
- Cost per (realization, init) pair: ≈ 14 min.
  - Krylov work ∝ ‖H‖·t, so this is about two of the measured 100 μs segments (median 6.9 min each).
  - The 262 observables add 20 × ~0.45 s ≈ 9 s.
- Totals:
  - all nine (W, ω_c) × 500 pairs ≈ 1,100 core-h (up to ~2,000 core-h on packed nodes);
  - 4.0 MHz only (3 configs, 1,500 pairs) ≈ 350–400 core-h.
  - Wall time a few hours as a job array.

## 4. One-line answers

- **Does the flip-flop energy relax during the wait?**
  - At W = 0 and 5: yes, a little. It rises by +0.004 to +0.015 MHz in the first 100 μs, i.e. 2–8 % of what the
    cycle removed from it. That is 2–3σ at 5 of 6 points (W0 3.0: 0.9σ), and flat after 100 μs.
  - At W = 10: no change is resolved (+0.000 to +0.004 ± 0.004–0.006).
- **Who takes it up?**
  - The Ising term: exactly at W = 0. At W = 5 the Ising term falls by 0.012–0.014 MHz while the onsite term stays
    flat (+0.004 to −0.001 ± 0.004).
  - At W = 10 the onsite term drifts down by 0.003–0.005 ± 0.003, with no partner resolved.

## What does not fit

- The probe share at W = 10 (0.67–0.88 per seed) stays well above the spectral share whichever control windows are
  used. P at ±0.3 MHz is 0.35–0.40, lower than at ±1 MHz.
- So the gap between the two statistics is not a control-window effect. The probe (tail ratio over 4–200 μs) and the
  band-sum spectrum weigh the hole differently.
- At W = 10 the energies show no flip-flop relaxation at all, while the probe share still loses 12–33 % of ln K over
  the wait. At this resolution, whatever empties the narrow mark at W = 10 does not move energy between the three P1
  terms.

## Against the Theorist's prediction (E091p, `E091_theorist.md`)

- The table was committed as ec32589 at 2026-12-24 18:24:37.
- `E091_theorist.md` and results.tsv row E091p were first opened at 18:24:40. They had not been opened before.
- Only the lines E093 measures are scored here. E091p (1) (short-wait time course) and (4) (200 → 400 μs) are not
  touched. (5) was scored in E090.

| E091p line | prediction | found (E093) | verdict |
|---|---|---|---|
| (2) main | per-seed probe share of 310 and 317 (W = 10, 4.0 MHz, 100 μs) ≥ 0.6 in both; nearly equal over the five seeds | 310: 0.73, 317: 0.70. Five seeds 0.68–0.84, std 0.06, against spectral std 0.19. Same at 3.0 and 5.0 MHz and at 200 μs | **held** |
| (2) second candidate | P with controls at ±0.3 MHz rises to ≥ 0.6 at W = 10 | P falls: 0.35–0.40 at ±0.3 MHz against 0.45–0.51 at ±1 MHz (100 μs) | **refuted** (as the Theorist expected, 3 in 10) |
| (3) O1 test | O1(t_w)/O1(0) equals the tilt ratio per W, from "the bond energies of block E and of the wait segments" | not formed: the wait has no bond energies (`pairwise: false`) | **not testable on disk** |
| (3) conversion vs spreading | conversion at W = 5, 10 (2:1): the total flip-flop energy relaxes toward zero, and the onsite (W = 5, 10) or Ising (W = 0) energy falls by the same amount | W = 0: flip-flop rises 2–5 % of the cycle deficit, Ising pays exactly. W = 5: flip-flop rises 7–8 %, but **Ising** pays and onsite is flat. W = 10: flip-flop flat (≤ 0.004 ± 0.005 against a deficit of 0.06–0.10) | **wrong in its stated form at W = 10**, wrong partner at W = 5, the W = 0 sign fits but the size is small |
| (3) "most of it inside the first 20 μs" | — | the wait has no time grid | not testable |

**Notes.**

- **Two premises of E091 about the data are false.**
  - Section 1 step 3 and section 6 say that "the wait segments have a time grid" and that "the time course of the
    tilt inside the wait is already recorded". In fact each wait segment is one 100 μs step, recorded at its two ends
    only, so the time course inside 0–100 μs needs a new run.
  - Pairwise energies exist only at the end of cycle 1 at 4.0 MHz (block E). They do not exist during the wait.
  - The run in section 3 above (a P1_only wait with a 10 μs grid and `pairwise: true`, ~400 core-h at 4.0 MHz) would
    give both O1(t) and the time course.
- **The conversion test fails at W = 10, where the Theorist's post-hoc argument was strongest** ("the tilt falls most
  where there is most onsite energy to share it").
  - At W = 10 the tilt keeps only 0.13–0.56, but the total flip-flop energy does not move. Onsite and Ising swap
    ≤ 0.005 MHz, which is 1–2σ and not paired with the flip-flop.
  - By the Theorist's own criteria this is the spreading signature: total flip-flop flat while the tilt falls. Since
    O1 is missing, it is consistent with spreading but does not show it.
  - Caveat: O1 weighs the bonds next to the NV as (b_i − b_j)². If those bonds hold a small part of the total
    flip-flop deficit, conversion confined to them could hide inside the ±0.005 error. Only O1 can tell.
- **At W = 5 the energy goes the "wrong" way for the Theorist's picture.** The flip-flop gain is paid from Ising
  (−0.012 to −0.014), not from onsite (+0.004 to −0.001 ± 0.004). So "more onsite energy to share it with" is not the
  channel at W = 5.
- **The main line of (2) held on every case measured.** The probe share is nearly seed-independent at W = 10, while
  the spectral share varies 3–4× more and correlates only +0.3 to +0.5 with it.
  - This supports the Theorist's mechanism (the spectrum counts a coherence term that the attached NV absorbs as a
    shift) over "the probe follows the spectrum with a constant factor".
  - One residue: 309 has the highest probe share at every ω_c and t_w (0.79–0.88 against 0.64–0.77). It is the
    seed the Theorist names as most weakly coupled.
