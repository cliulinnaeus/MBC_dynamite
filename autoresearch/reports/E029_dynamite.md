# E029 (Numerics, dynamite): is the jump at t = T the echo, resolved by the outcome of the preceding reset?

2026-12-17. Tier A, existing data only (`../MBC_dynamite_gpu/results/traj_conv_*`, read only).

## Question

The Theorist (I4) found that the spread over trajectories of s(T) jumps at the last point of every cycle that
follows a reset. Is that the outcome-resolved echo of K6 at L = 17?

## Prediction on file (queue.md, before the run)

- In cycles 2 and 3, in r312 and r313, the mean of s(T) over trajectories whose preceding reset gave +X is
  positive, and over those that gave −X it is negative.
- The P-weighted sum equals the unsorted mean.
- The prediction is wrong if the two means have the same sign, or do not differ beyond their errors.

## Are the outcomes recorded?

- **Not stored.** The August files carry only seed attributes, and only in block 2. There is no outcome
  attribute or sidecar.
- **Rebuilt exactly instead**, from the sampler of that code (`MBC_dynamite_gpu` at 92dbfbf,
  `_nv_reset_on_loaded`):
  - outcome +X if `default_rng(init_state_seed + offset).random() < prob_X`;
  - prob_X = (1 + E_NV(T_prev) / (Ω/√2)) / 2.
  - E_NV(T_prev) is the last point of the previous cycle, measured on the very state that was saved and reset
    (E028 part 2).
- **Offsets**, from `../MBC_dynamite_gpu/sim_configs/traj_conv`: cycle 2: 0; cycle 3 with reused draw: 0, the same
  uniform as cycle 2 (N6); cycle 3 fresh: 30000.
- **Checks on the rebuild:**
  - no draw lies within 1e-9 of prob_X;
  - the fraction of +X agrees with the mean prob_X within binomial error (for example 0.150 against 0.150, and
    0.456 against 0.464);
  - the unsorted means reproduce I4 exactly (r312 block 1: −3.24, −5.30, −5.37).

## Method

- **Statistic.** s(t) = 10³ (E(t) − 2E(t−2) + E(t−4)) kHz, E = NV energy, as in `I4_theorist_revival.py`.
- **Data.** r312 and r313, W = 10, ω_c = 4.0 MHz. Block 1 is inits 14–513, block 2 is inits 514–1013; each
  block is reported on its own.
- **Controls.**
  - Cycle 1, where no reset precedes it.
  - s at five other times of the same cycle: 160, 170, 180, 190 and 198 μs.
- **Files.** Script `scripts/ar_E029_echo_by_reset_outcome.py`, numbers `autoresearch/reports/E029_numbers.json`.

## Result

s(T) in kHz, mean ± sem, split by the outcome of the reset that started the cycle.

| Seed, block | Cycle | f(+X) | +X | −X | Difference |
|---|---|---|---|---|---|
| r312, 1 | 2 | 0.126 | +40.9 ± 0.6 | −9.6 ± 0.2 | +50.5 ± 0.7 |
| r312, 2 | 2 | 0.150 | +39.2 ± 0.6 | −9.6 ± 0.2 | +48.7 ± 0.6 |
| r312, 1 | 3 fresh | 0.094 | +49.0 ± 1.5 | −10.9 ± 0.7 | +59.9 ± 1.6 |
| r312, 2 | 3 fresh | 0.114 | +48.6 ± 1.4 | −9.4 ± 0.7 | +58.0 ± 1.6 |
| r312, 1 | 3 reused | 0.126 | +68.4 ± 0.8 | −16.0 ± 0.2 | +84.4 ± 0.8 |
| r313, 1 | 2 | 0.422 | +291.1 ± 0.9 | −259.8 ± 0.9 | +550.9 ± 1.2 |
| r313, 2 | 2 | 0.500 | +291.9 ± 0.9 | −261.1 ± 0.9 | +553.0 ± 1.2 |
| r313, 1 | 3 fresh | 0.456 | +280.0 ± 14.3 | −293.5 ± 13.3 | +573.6 ± 19.5 |
| r313, 2 | 3 fresh | 0.478 | +306.9 ± 13.8 | −253.8 ± 14.2 | +560.6 ± 19.8 |
| r313, 1 | 3 reused | 0.422 | +487.2 ± 1.0 | −450.5 ± 0.8 | +937.8 ± 1.3 |

- **The prediction holds in every case.**
  - +X gives positive s(T) and −X gives negative, in both seeds, both blocks, and cycles 2 and 3.
  - The differences are 29σ to 750σ.
  - The two blocks agree within errors, so the result replicates, which the unsorted mean of I4 did not.
- **The controls.**
  - Cycle 1 has no split, and its mean s(T) is −2.2 to +1.5 kHz.
  - At 160–190 μs the outcome splits are ≤ 12 kHz. That is 5 to 50 times smaller than at T in r312, and 50 to
    100 times smaller in r313.
  - In r312 the split grows from 190 μs on (+4 kHz) and is largest at T. At 198 μs it has the opposite sign
    (−27 to −54 kHz), as it must for a single peak at T in a second difference.
  - The echo is a feature of the last 10 μs of the cycle.
- **The weighted sum.**
  - With the empirical outcome fractions it equals the unsorted mean by construction.
  - With the Born probabilities (mean prob_X), the sum is close to the cycle 1 level: r312 cycle 2 gives −2.0 and
    −2.2 kHz, against −2.2 and −2.5 in cycle 1; r313 cycle 2 gives +1.3 and +0.9.
  - **This explains I4.** The unsorted mean of s(T) is a ±550 kHz echo weighted by the sampled outcome
    fractions. A binomial fluctuation of the +X fraction moves it by about 550 kHz × Δf. In r313, f = 0.422 in
    block 1 and 0.500 in block 2, which gives −27 and +15 kHz. That is the "sign flip" the Theorist saw.
  - The I4 mean revival is outcome-sampling noise on top of an echo whose Born-weighted mean is about zero.
  - The spread jump of I4 is the echo itself: the two outcome groups sit at ±40 to ±290 kHz.

### Post hoc: memory of the reset two cycles back

Not part of the prediction; found because the within-outcome spread of r313 in fresh cycle 3 is 17 times that of
cycle 2. Fresh cycle 3, s(T) by the outcomes of reset 2 (start of cycle 2) and reset 3 (start of cycle 3):

| Seed | (+, +) | (+, −) | (−, +) | (−, −) |
|---|---|---|---|---|
| r312, blocks 1 / 2 | +68 / +69 | +27 / +27 | +45 / +44 | −16 / −16 |
| r313, blocks 1 / 2 | +488 / +489 | +9 / +9 | +57 / +58 | −451 / −451 |

- The echo at the end of cycle 3 carries both resets, with similar weight. For r313, s(T) ≈ 270·σ₃ + 220·σ₂ kHz,
  with σ = ±1 for each outcome.
- Both blocks agree to about 1 kHz.
- So the reset at the start of cycle 2 still shows at t = 2T after it.
- This is also why the reused-draw cycle 3 is larger (+84 against +60 in r312, +938 against +574 in r313). With
  reused draws the two outcomes are correlated (N6), so the (+, +) and (−, −) groups dominate.

## Figure

`autoresearch/figures/I4_echo_by_reset_outcome.png`: s(t) over the last 50 μs, mean ± sem per outcome (+X red,
−X blue). Rows are r312 and r313, columns are cycles 1, 2, 3 fresh and 3 reused; the two blocks are pooled.

- Cycle 1 is flat.
- After a reset, the two outcomes split at the last point, in opposite directions.

## Verdict

**The jump at t = T in cycles 2 and 3 is the outcome-resolved echo at L = 17.**

- The sign follows the preceding reset outcome, as K6 found at L = 7, in both seeds and both blocks.
- The Born-weighted mean is about zero, which is why the I4 mean revival did not replicate while its spread
  jump did.
- Post hoc: the echo at the end of cycle 3 also remembers the reset two cycles back, with similar weight.
