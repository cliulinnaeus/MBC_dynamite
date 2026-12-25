# E101 (Numerics, density matrix): kept level against probe window, cycle length and level spacing

Task received 19:44 (first `date` 19:44:52), 2026-12-24. Runner `MBC_density_matrix/tools/autoresearch_E101.py`, frozen at
723fc6c before the run, with these later changes:
- be951a5 (19:51): L = 13 runs in two parts, a T = 200 first, then T = 50, 100, 400. The code paths are unchanged.
- 3e46fc8: figure layout only.

Full output is in `E101_density_matrix_output.txt`. The figure is `autoresearch/figures/E101_times.png`.

## Setup

- Cycle: NV from −X, bath 1/2ⁿ, cycle T at 4.0 MHz, non-selective, NV traced out.
- inf: degenerate projection in the H_B eigenbasis.
- Probe: as in E092, drives 3.75, 4.0 and 4.25 MHz, with κ = −ln[x(t_end)/x(4)]/(t_end − 4).
- K: narrow excess of ρ_B inf over that of ρ_B at zero wait.
- ex0: the zero-wait narrow excess itself.
- Pooling: ten seeds (309–318) pooled (x averaged, then κ), jackknife over seeds; also the weak five.
- Exact form: ⟨σx⟩(t) = Σ_kl X̃_kl M_lk e^{i(λ_k − λ_l)t} with M = z ρ zᵀ, which costs nothing extra per probe time. It is algebraically E092's G form.
- Every (L, seed, W) job holds all four cycles at every probe time 0, 4, 25, 50, 100, 200, 400 and 800 µs.

## Checks

- tr ρ = 1 to 8.9e−16.
- |⟨σx⟩(0)| = 1 to 1.6e−15.
- The T = 200 states at t = 0, 4 and 200 against E098's stored sx agree to 1.1e−15.
- The spin flip commutes with H_B at W = 0 exactly (0.0).

## Run

| run | jobs | started | wall |
|---|---|---|---|
| L = 11, 12 | 40 | 19:49:32 | done 19:52:15 |
| L = 13, T = 200 | 20 | 19:52:30 | 308 s |
| L = 13, T = 50, 100, 400 | 20 | 19:57:50 | 657 s, ended 20:08:47 |

Median job time, all four cycles: L = 11 3 s, L = 12 29 s, L = 13 192 s. All five items were done.

## Item 1: level spacing

Δ is the mean spacing of the H_B eigenvalues over the middle half of the largest S_z sector, pop = n // 2. For odd n the two largest sectors have equal size; only pop = n // 2 is used.
- Units: Δ is in code units (rad/µs, called MHz in the repo).
- **t_H = 1/Δ in µs, no 2π.** The 2π convention gives times 6.28× longer.
- par: W = 0 and even n only. The largest sector is split by the global spin flip, which commutes exactly there; the value is the mean of the two parity spacings. For odd n the flip maps pop ↔ n − pop, so it gives no split.

t_H, median over seeds (range):

| L | d | W = 0 t_H (µs) | W = 0 par t_H | W = 10 t_H |
|---|---|---|---|---|
| 9 | 70 | 5.0 (2.2–10.8) | 2.6 (1.2–5.4) | 2.4 (1.6–3.4) |
| 10 | 126 | 5.2 (1.4–21.2) | – | 4.0 (1.8–4.7) |
| 11 | 252 | 11.8 (3.5–41.5) | 5.9 (1.8–20.8) | 7.5 (3.8–9.0) |
| 12 | 462 | 22.4 (7.4–49.2) | – | 13.3 (7.6–16.3) |
| 13 | 924 | 47.3 (16.3–101.5) | 23.7 (8.2–50.7) | 24.9 (16.6–32.3) |

At L = 13 the median Δ is 0.0212 (W = 0) and 0.0401 (W = 10). t_H about doubles per added spin.

## Item 2: probe window, cycle 200 µs (item 5 = the t_end = 800 column)

L = 13, K ± jackknife, with ex0 in brackets:

| W | 25 | 50 | 100 | 200 | 400 | 800 |
|---|---|---|---|---|---|---|
| 0 | 0.40 ± 0.11 (0.19) | 0.45 ± 0.07 (0.32) | 0.45 ± 0.06 (0.45) | **0.51 ± 0.06 (0.73)** | 0.42 ± 0.06 (0.47) | 0.40 ± 0.06 (0.46) |
| 10 | 0.62 ± 0.06 (0.33) | 0.63 ± 0.05 (0.44) | 0.62 ± 0.05 (0.49) | **0.73 ± 0.03 (0.81)** | 0.61 ± 0.05 (0.47) | 0.62 ± 0.05 (0.48) |

L = 11 and 12 behave the same way: a bump at t_end = 200 and flat elsewhere.

| L | W | K at 100 µs | K at 200 µs | K at 400 µs | K at 800 µs |
|---|---|---|---|---|---|
| 11 | 0 | 0.48 ± 0.09 | 0.61 ± 0.07 | 0.52 ± 0.07 | 0.47 ± 0.09 |
| 11 | 10 | 0.65 ± 0.06 | 0.84 ± 0.03 | 0.62 ± 0.05 | 0.70 ± 0.04 |
| 12 | 0 | 0.41 ± 0.06 | 0.53 ± 0.05 | 0.42 ± 0.06 | 0.42 ± 0.06 |
| 12 | 10 | 0.66 ± 0.05 | 0.80 ± 0.04 | 0.64 ± 0.05 | 0.65 ± 0.06 |

The zero-wait background bg(0) does not move with t_end: at L = 13 it is 0.48–0.55 (W = 0) and 0.12–0.17 (W = 10).

## Item 3: cycle length, t_end = 200 µs

L = 13, K ± jackknife, with ex0 in brackets:

| W | T = 50 | 100 | 200 | 400 |
|---|---|---|---|---|
| 0 | 0.46 ± 0.07 (0.23) | 0.46 ± 0.07 (0.38) | **0.51 ± 0.06 (0.73)** | 0.41 ± 0.07 (0.47) |
| 10 | 0.63 ± 0.05 (0.36) | 0.62 ± 0.05 (0.46) | **0.73 ± 0.03 (0.81)** | 0.61 ± 0.05 (0.48) |

## The bump is the matched window t_end = T

Every cycle was probed at every t_end (output, last block). The bump sits at t_end = T for every T, not at 200 µs. Against t_end = 800 µs of the same cycle, over all L, W and T:
- ex0 rises 1.5–2.3× at t_end = T.
- K rises by 0.09–0.24 at t_end = T.

L = 13, K with ex0 in brackets:

| W | T | at t_end = T | off-match at t_end = 400 or 800 |
|---|---|---|---|
| 0 | 50 | 0.67 ± 0.04 (0.38) | 0.43 (0.22–0.24) |
| 0 | 100 | 0.57 ± 0.05 (0.58) | 0.41–0.43 (0.36–0.37) |
| 0 | 400 | 0.49 ± 0.05 (0.83) | 0.41 at 200 µs (0.47) |
| 10 | 50 | 0.82 ± 0.03 (0.62) | 0.62–0.63 (0.32–0.33) |
| 10 | 100 | 0.76 ± 0.04 (0.72) | 0.62 (0.41) |
| 10 | 400 | 0.72 ± 0.03 (0.80) | 0.61 at 200 µs (0.48) |

So the K of E092–E098 (t_end = T = 200) is a matched-window value. Away from the match, K at L = 13 is flat within one error:
- T = 200, every t_end except 200: 0.40–0.45 (W = 0), 0.61–0.63 (W = 10).
- t_end = 200, T ≠ 200: 0.41–0.46 (W = 0), 0.61–0.63 (W = 10).

A weaker second bump may sit at t_end = 2T: at T = 50 and t_end = 100, W = 0 gives 0.53 (ex0 0.28).

## Item 4: time course against t_H

t90 is the first stored t_w from which the pooled narrow-excess curve stays within 10 % of the fall (1 − f_inf) of f_inf. The grid is 0.5 µs to 10 µs then 1 µs (E097 B) and 1 µs (E092). Ten seeds pooled; the jackknife range is over delete-one pools.

| L | W | t90 (µs) | jk range | t_H (µs) | par t_H |
|---|---|---|---|---|---|
| 9 | 0 | undefined | | 5.0 | 2.6 |
| 9 | 10 | undefined | | 2.4 | |
| 11 | 0 | 17 | 16–22 | 11.8 | 5.9 |
| 11 | 10 | 50 | 30–100 | 7.5 | |
| 13 | 0 | 21 | 18–24 | 47.3 | 23.7 |
| 13 | 10 | 40 | 40–40 | 24.9 | |

At L = 9 the curves never stay inside the band. W = 0 has f_inf 0.74 (weak five: t90 = 100); W = 10 has f_inf 1.06, so its fall is smaller than its wiggles.

From L = 11 to 13, t_H grows 4× (W = 0) and 3.3× (W = 10). t90 grows 1.2× (W = 0) and 0.8× (W = 10).

## Summary

1. **The probe window and cycle length do not matter, except where they match.** At the match t_end = T, the zero-wait excess grows 1.6–2.6× and K by 0.05–0.24. This holds for every T and at both W. Every earlier K (t_end = T = 200 µs) carries this matched-window bump: at L = 13 that is +0.09 to 0.12 over t_end = 400 or 800 µs.
2. **Off the match, K does not track the level spacing.**
   - K does not rise with the probe window (25 → 800 µs) or the cycle (50 → 400 µs).
   - From L = 11 to 13, t_H quadruples but off-match K moves little: W = 0 at 800 µs goes 0.47 → 0.42 → 0.40 (within 1 error per step); W = 10 goes 0.70 → 0.65 → 0.62.
   - The 90 % time of the wait curve does not follow t_H.
   This fits local few-spin structure better than single levels resolved by the probe.
3. **What does not fit either reading cleanly:**
   - the matched-window bump;
   - a slow drift down with L at W = 0 off the match, which is not significant per step.
