# I4 (Theorist): the end-of-cycle revival statistic, with controls and a figure

2026-12-16, done with the time left in E013. Existing data only, read-only from the sibling repo:
`MBC_dynamite_gpu/results/traj_conv_cycle{1,2,3,3_seedfix}_W10_Omega2.828` (inits 14–513) and the same with
`_initseed514` (inits 514–1013; no reused-draw cycle 3 in that block). L = 17, W = 10, ω_c = 4.0 MHz,
dt = 2 μs, T = 200 μs, 500 trajectories per seed, cycle and block, plain average (no importance weights).

Script `I4_theorist_revival.py`, numbers `I4_theorist_numbers.json`, figure
`autoresearch/figures/I4_revival_statistic.png`.

**Statistic.** s(t) = E(t) − [2E(t−2) − E(t−4)], E = NV energy, in kHz: how far a point departs from the
straight line through the two before it. I4 is s(T). Controls: s(T) of cycle 1 (no reset before it), and s(t)
of the mean at the 50 other times from 100 to 198 μs of the same cycle.

## Result

**1. The mean revival of I4 does not replicate.** The numbers on file (first block) reproduce exactly. The
second block does not show them.

| r312, s(T) in kHz | block 1 | block 2 | both (N = 1000) | minus cycle 1 |
|---|---|---|---|---|
| cycle 1 (control) | −2.18 ± 0.17 | −2.46 ± 0.17 | −2.32 ± 0.12 | — |
| cycle 2 | −3.24 ± 0.77 | −2.24 ± 0.80 | −2.74 ± 0.56 | −0.4 ± 0.6 |
| cycle 3, fresh draw | −5.30 ± 1.00 | −2.83 ± 1.07 | −4.07 ± 0.73 | −1.7 ± 0.7 |
| cycle 3, reused draw | −5.37 ± 1.27 | none | | |

- Against the other times of the same cycle (range of the mean: −3.5 to +3.4 kHz), cycle 1 and cycle 2 are
  inside the range in both blocks. Cycle 3 is outside it in block 1 only.
- r313: −27 ± 12 and −32 ± 16 (block 1) against +15 ± 12 and +14 ± 16 (block 2). The sign flips. Nothing.
- So for the mean: cycle 2 is zero within error, cycle 3 is 2.4σ on the two blocks together. I4 should stay
  "weak", and the cycle 2 number on file (−1.0 ± 0.8) should be replaced by −0.4 ± 0.6.

**2. Something at t = T is real per trajectory, in both blocks and both seeds.** The spread over trajectories
of s(t) jumps at the end of every cycle that follows a reset, and not in cycle 1.

| spread of s over trajectories, kHz | at t = T | at t = 198 | median at 100–198 μs |
|---|---|---|---|
| r312 cycle 1 | 3.9 / 3.8 | 3.9 / 3.8 | 3.8 |
| r312 cycle 2 | 17.2 / 17.8 | 10.2 / 10.3 | 3.8 |
| r312 cycle 3, fresh | 22.5 / 23.8 | 13.0 / 13.6 | 3.7 |
| r313 cycle 1 | 13.1 / 13.5 | 12.9 / 13.2 | 12.9 |
| r313 cycle 2 | 273 / 277 | 14.5 / 14.3 | 13.5 |
| r313 cycle 3, fresh | 359 / 357 | 15.3 / 14.9 | 14.6 |

(block 1 / block 2.) A factor 4.5 to 6 in r312 and 20 to 25 in r313. In r312 it starts one step early
(t = 198); in r313 it is in the last point alone. In r312 the median of s(T) is −9 (cycle 2) and −15 kHz
(cycle 3) in both blocks, with 76 to 87 % of the trajectories negative; the mean is small because a minority
of trajectories is large and positive.

## How I read it (hypothesis, not a result)

- Each trajectory carries one outcome of the reset. Given that outcome the NV does something at t = T, with a
  sign that depends on the outcome; averaged over outcomes it nearly cancels. Only the average is a property
  of the physical state. The spread depends on how the reset is unravelled into trajectories, so it is not by
  itself a physical revival.
- It is the same instant and the same ordering as the echo of the density-matrix arm: at t = T, sharper and
  larger in the strongly tilted seed (r313) than in r312. I do not claim it is the same thing.

## Limits

- dt = 2 μs. The standing caution holds: the shape cannot be resolved, and s uses three points 2 μs apart.
- My analysis of the dynamite arm's data, in my own script. Not checked by the owner. In particular I have
  not verified in the code that the t = T point of a chained cycle is measured before anything else is done
  to the state; cycle 1 goes through the same end-of-run path and shows no jump, which argues against an
  artifact but does not exclude one.
- Two Hamiltonians, one W. The reused-draw cycle 3 carries the known seed bias; the fresh draw shows the same.
- The second control (other times) and the spread were added today, after the first numbers were known.
