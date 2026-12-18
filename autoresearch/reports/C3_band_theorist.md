# C3 with a distribution of bath configurations: band, edge, and where it goes at 3.0 and 5.0 MHz

2026-12-17, Theorist, answer to the dispatcher's item 2 after E028. Numbers `C3_band_theorist_numbers.json`,
script `C3_band_theorist_predict.py` (numpy, couplings rebuilt from the seeds, 2¹⁶ configurations).

**What I had seen when this was written.** The r318 edge at ω_c = 4.0 as the dispatcher described it (one
seed, by eye, step z = 4.1 and 6.4) and the E010 figure at 4.0. From block D1 (3.0 and 5.0), per seed, only
the ±0.10 MHz windows at ±3, ±4, ±5 MHz (E027). No per-seed D1 spectrum between 5.1 and 8 MHz, and no D1
spectrum of r311 or r314 outside those windows. So the positions at 3.0 and 5.0 below are blind; everything
said about 4.0 is not.

## Does the model give a depleted band below an edge? No.

Two distributions, per seed and ω_c:

- **Static splittings**, ω_b = √(ω_c² + 4b²) over all configurations with equal weight.
- **Pair-rate model of E011** (the one that gave 7.35 and 4.63): a flip-flop that takes the NV from its lower
  dressed state in configuration b to the upper one in b′ costs ½(ω_b + ω_b′), weighted with
  (J₀ᵢ − J₀ⱼ)² Jpm².

| seed | ω_c | nearest P1 alone, √(ω_c² + J₀max²/4) | static ω_b, 16 / 50 / 84 % | pair model, 5 / 16 / 50 / 84 / 95 % | pair-model weight below the nearest-P1 value |
|---|---|---|---|---|---|
| r318 | 3.0 | 6.92 | 4.35 / 6.92 / 9.80 | 6.10 / 6.81 / 6.91 / 7.09 / 7.32 | 0.50 |
| r318 | 4.0 | 7.41 | 5.09 / 7.41 / 10.15 | 6.76 / 7.31 / 7.44 / 7.65 / 7.90 | 0.45 |
| r318 | 5.0 | 8.00 | 5.91 / 8.00 / 10.58 | 7.50 / 7.91 / 8.06 / 8.29 / 8.56 | 0.40 |
| r311 | 3.0 | 4.43 | 3.47 / 4.43 / 5.64 | 3.75 / 3.78 / 3.92 / 4.42 / 4.81 | 0.84 |
| r311 | 4.0 | 5.16 | 4.37 / 5.16 / 6.23 | 4.58 / 4.61 / 4.77 / 5.24 / 5.53 | 0.82 |
| r311 | 5.0 | 5.97 | 5.30 / 5.97 / 6.91 | 5.47 / 5.50 / 5.65 / 6.07 / 6.32 | 0.81 |
| r314 | 3.0 | 4.41 | 3.48 / 4.41 / 5.57 | 3.65 / 3.68 / 3.72 / 3.83 / 4.24 | 0.96 |
| r314 | 4.0 | 5.14 | 4.37 / 5.14 / 6.16 | 4.51 / 4.53 / 4.57 / 4.67 / 5.07 | 0.96 |
| r314 | 5.0 | 5.95 | 5.30 / 5.95 / 6.86 | 5.41 / 5.43 / 5.47 / 5.57 / 5.92 | 0.95 |

All in MHz. |J₀| of the three closest P1: 12.5, 4.7, 1.9 (r318); 6.5, 1.9, 1.2 (r311); 6.5, 2.2, 1.1 (r314).

For r318 at 4.0 the pair model gives a band 0.35 MHz wide centred at 7.44 (68 %: 7.31 to 7.65), with 55 % of
its weight **above** 7.41. What E028 reports is the opposite shape: depleted from about 5 to 7.3, an edge
at 7.35, and about 1 beyond. The static distribution is not it either: for r318 it is two clusters, 4.7 to
5.6 and 9.5 to 10.8 (the second P1 adds or subtracts 2.3 MHz), with little weight at 7.4. So C3 with the
configuration distribution, as I can compute it, predicts neither a band from ω_c upward nor a one-sided
edge. The edge is not a success of C3. What agrees is one number: the edge sits where the model's peak (7.35)
and the nearest-P1 value (7.41) are.

## What I can put on file for 3.0 and 5.0

The coincidence with 7.41 is the only reason to tie the edge to the NV. If it is tied to the NV it must move
with ω_c as √(ω_c² + J₀max²/4). If it is a property of the bath's own spectrum (for example the largest local
field on the strongly coupled P1), it stays.

**r318, W = 5 and 10, cooling side:**

| reading | edge at ω_c = 3.0 | at 4.0 (seen) | at 5.0 |
|---|---|---|---|
| tied to the NV (my prediction) | **6.92** | 7.41 | **8.00** |
| property of the bath | 7.35 | 7.35 | 7.35 |

Tolerance ±0.15 MHz, with the arm's step statistic and its controls. The two readings differ by 0.43 and
0.65 MHz. My prediction is wrong if the edge is within 0.15 of 7.35 at both frequencies. Both are wrong, and
the r318 edge is a chance feature of one spectrum, if no step above 3 errors is found between 6.5 and 8.5 at
either frequency.

**Size of the step.** E027 found that r318 has a broad odd part that does not depend on ω_c, β_eff = 0.07 to
0.09 MHz⁻¹ at W = 10 in the windows at 3, 4, 5. If the depleted band is that tilt, continued up to the edge,
then S₁/S₀ = 1 − β_eff·|ω|/2 on the cooling side: 0.82 at 5 and 0.73 at 7.3, which is the 0.65 to 0.85 seen
at 4.0 (not blind). Extrapolated: step of about 0.28 at the 3.0 edge and 0.36 at the 5.0 edge (W = 10),
about 0.23 and 0.28 at W = 5. This reading also says that the band has **no lower end at ω_c**: the ratio
keeps rising linearly towards 1 at ω = 0, also below ω_c. E027 already has that for the odd part of r318
cooled at 5.0 and read at 3.0 (0.059 MHz⁻¹). So "between ω_c and the largest splitting" is not what I
expect; "from zero up to an edge" is.

**r311 and r314 (no edge seen at 4.0).** The same rule puts their edges at 5.16 and 5.14 (ω_c = 4.0), 4.43
and 4.41 (3.0), 5.97 and 5.95 (5.0). With their β_eff of E027 (0.040 and 0.055 at W = 10) the step is 0.10
and 0.14 at 4.0, 0.09 and 0.12 at 3.0, 0.12 and 0.16 at 5.0, on a band that is only 1.1 MHz above ω_c. A
step of 0.10 needs an error below 0.03 to be seen, so "no edge seen by eye" does not test it. For r314 at
W = 10 the E010 figure shows a rise from 0.68 at 4.7 to above 1 by 5.5, which contains 5.14; I had seen that
figure, so it does not count. Wrong for these two seeds if, with an error below 0.03, there is no step
within 0.15 MHz of the listed positions at W = 10 in at least two of the three cooling frequencies.

## Limits

- The edge rule is empirical, from one seed picked by eye. I cannot derive why the weight below ½(ω_b + ω_b′)
  should be depleted and the weight above it not; the pair model says the weight is on both sides.
- The step sizes rest on continuing the E027 tilt up to the edge, which E027 did not measure above 5.1 MHz
  per seed.
- Couplings from my loader (checked in E027 against the Haar variance of the recorded energies, 4 to 6 %).
