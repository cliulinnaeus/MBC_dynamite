# E034 (Numerics, dynamite): echo by outcome history at cycles 4 and 5, PARTIAL (blocked by the data)

2026-12-17. Tier A, existing data only. Script `scripts/ar_E034_reused_draw_histories.py`, numbers
`E034_numbers.json`. `E032_theorist.md` not opened.

## Why the table per history cannot be made from existing data

- **cool_cycle chains (cycles 2–15),** `../MBC_dynamite_gpu/results/cool_cycle{n}_W10_Omega2.828`:
  - Each file `r{seed}.h5` holds the NV energy already averaged over the 50 initial states of that realization.
    The arrays have shape (101,), the file attribute `batched_init_states` is True, and there is no `_i` file.
  - Without the per-trajectory E_NV(T), neither prob_X nor the outcome can be rebuilt. So neither s(T) nor the
    history can be sorted per trajectory.
  - The final states of these chains are not local; the GPU folder on the cluster was purged.
- **Per-trajectory data** exist only in traj_conv (cycles 1–3; r312 and r313; blocks of 500), which E029 and E030
  used. These cannot reach cycles 4 and 5.

So no s(T) per history at cycles 4 and 5, no Born mean for those cycles, and no figure
`K8_echo_by_outcome_history.png`. Because no table exists, I committed no expectation paragraph either; there
was nothing to be blind to.

## What existing data can answer: reused draws and the histories that exist

- **Setup in the chains.** All production cool_cycle configs have no `reset_seed_offset`. Every reset of a
  trajectory therefore uses the same uniform, u = `default_rng(init_state_seed).random()`; this is N6. The
  outcome of reset n is + if u < prob_Xₙ.
- **Test.** traj_conv cycle 3 exists with the reused draw (offset 0, the same u as cycle 2) and with a fresh draw
  (offset 30 000), on the same cycle 2 states. I used block 1.
- **Born fraction** of a history: the mean over trajectories of 1[s₂] × P(s₃ | that trajectory).

| Seed | Draw | (+, +) | (+, −) | (−, +) | (−, −) |
|---|---|---|---|---|---|
| r312 | reused | n 63, 0.126 | **n 0**, 0.000 | **n 0**, 0.000 | n 437, 0.874 |
| r312 | fresh | n 8, 0.016 | n 55, 0.110 | n 39, 0.078 | n 398, 0.796 |
| r312 | Born | 0.019 | 0.107 | 0.104 | 0.770 |
| r313 | reused | n 211, 0.422 | **n 0** | **n 0** | n 289, 0.578 |
| r313 | fresh | n 118, 0.236 | n 93, 0.186 | n 110, 0.220 | n 179, 0.358 |
| r313 | Born | 0.229 | 0.193 | 0.235 | 0.343 |

**Why the reused draw locks the history.** prob_X of the next reset moves in the direction of the last outcome,
and by far more than its spread between trajectories:

| Seed | prob_X, reset 2 | prob_X, reset 3 after + | prob_X, reset 3 after − |
|---|---|---|---|
| r312 | 0.1501 (sd 0.0008) | 0.1519 | 0.1191 |
| r313 | 0.4738 (sd 0.0014) | 0.5436 | 0.4061 |

- **After +:** u < prob_X₂ < prob_X₃, so the next outcome is + again.
- **After −:** u > prob_X₂ > prob_X₃, so the next outcome is − again.
- With the same u, a mixed history needs prob_X to cross back past u. The spread of prob_X between trajectories
  (sd about 1e-3) is 20 to 70 times smaller than the step after an outcome (0.03 to 0.07).

## Consequence for the cool_cycle chains, cycles ≥ 3

This is an inference: it holds as long as the step keeps its sign at later cycles, which I cannot check there.

- **Histories.** Each trajectory has the constant history (+, +, …) or (−, −, …).
- **Weights.** The all-+ history gets weight ≈ P₊ of the first reset (0.15 for r312, 0.47 for r313), not the
  Born product.
  - At cycle 3 that is 6.6 times the Born weight for r312, 0.126 against 0.019.
  - For r313 it is 1.8 times, 0.422 against 0.229.
  - The gap grows with each cycle. With four resets (cycle 5), the Born weight of all-+ is of order P₊⁴
    (r312: about 5e-4, against 0.15 used).
- **Mixed histories** carry Born weight 0.19 to 0.24 each at cycle 3, and more at later cycles in total. They are
  absent from the chains.
- **The init-averaged energies of the chains are biased.** At cycles ≥ 3 they are a mixture of the two locked
  histories with the wrong weights. Any statement on s(T), cooling or the echo from those cycles inherits this.
- **What can and cannot be trusted.** Cycle 2 of the chains is unbiased: one reset, its own draw. The bias at
  cycle 3 is measured above. The bias at cycles ≥ 4 is the inference above.

## What would be needed for E034 as asked

This is tier B and needs the human's approval.

- **Run:** traj_conv-style per-trajectory runs of cycles 4 and 5, with fresh offsets per cycle, for r312 and
  r313.
- **Start state:** the cycle 3 states are not stored anywhere local, so the chain has to be rerun from cycle 1.
- **Size:** 2 seeds × 500 trajectories × 5 cycles at L = 17.
- **Cost:** in August, traj_conv needed about 60 min per pair on serial_requeue (memory note); I have not
  re-estimated from BENCHMARKS.md here.

## Verdict

**PARTIAL.** The table per history at cycles 4 and 5 cannot be made from existing data.

On the side question, the answer is clear:

- Reused draws leave only the two constant histories.
- They weight the all-+ history by P₊ of the first reset instead of the Born product: 6.6 times too much at
  cycle 3 for r312, 1.8 times for r313, and growing with the number of resets.
