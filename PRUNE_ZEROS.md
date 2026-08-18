# `hpc.prune_zeros` — drop the stored exact zeros from H (CPU noshell: ~1.7× faster)

**TL;DR for agents:** add `prune_zeros: true` under `hpc:` in any config that runs
`use_shell: false` on CPU. Evolution gets ~1.7× faster at L=17, results are
**bit-identical** (not merely within tolerance). It is a no-op for shell mode and
GPU runs, and defaults to `false`, so no existing config changes behavior.

```yaml
hpc:
  use_shell: false     # pruning only applies to stored matrices
  prune_zeros: true
```

Implementation: [dynamite_prune.py](dynamite_prune.py), called from
`build_single` / `build_realization` in `dynamite_simulation.py` right after
`H.build_mat()`. Logs one line per build:

```
prune_zeros: 15,990,784 -> 8,126,464 stored entries (49.2% exact zeros dropped; 122.0 -> 62.0 per row)
```

---

## Why half of H's stored entries are zero

dynamite represents operators as Pauli strings in MSC (mask–sign–coefficient)
form and derives the matrix's sparsity pattern from the **bit-flip masks alone**,
before any value is computed. Our flip-flop term

```python
Jpm[i, j] * (sigmax(i)*sigmax(j) + sigmay(i)*sigmay(j)) / 2
```

puts XX and YY on the *same* mask (flip spins i and j), so they merge into one
allocated entry per bath pair per row. On basis states where spins i and j are
**parallel**, the XX and YY contributions cancel to exactly 0.0 — but the entry
was allocated from the mask, so PETSc stores it, loads it, and multiplies it on
every matvec. On average half of all pairs are parallel, so for the L=17 dipolar
Hamiltonian **49.2% of stored entries are exact zeros** (122 stored/row vs 62
genuinely nonzero).

This is not a PETSc inefficiency — its preallocation is exact (`nz_unneeded=0`,
`mallocs=0`); it faithfully stores the pattern dynamite requests. And it is not
fixable from dynamite's API:

- Writing the term with `sigma_plus`/`sigma_minus` produces **byte-identical
  storage** — dynamite canonicalizes S± into the same Pauli-string MSC form at
  definition time (measured).
- `Operator.truncate()` / `reduce_msc()` act on MSC coefficients, which are all
  legitimately nonzero; the zeros arise from per-basis-state cancellation
  *between* strings sharing a mask, a level those methods never see (measured).

So the zeros can only be removed **after assembly**, which is what
`prune_operator()` does: extract the CSR, drop `values == 0.0`, rebuild the AIJ
matrix, swap it into the operator's matrix cache (`Operator._mats`, the dict
`get_mat()` returns from — asserted at runtime so a dynamite upgrade fails
loudly rather than silently un-pruning).

## Measured results (cluster, node holy8a24101, L=17 seed 309, 20 expokit solves, dt=2, tol 1e-8)

| configuration | s/step |
|---|---|
| stock (122 entries/row) | 16.80 |
| **pruned (62 entries/row)** | **9.72** |

Speedup **1.73×**. All 7 production observables agree with the stock trajectory
to `max|diff| = 0.0` — bit-identical, because pruning removes only additions of
exact zeros and preserves the summation order of the surviving entries.

Context: this closes most of the measured 1.9–2.2× gap to an equivalent C++
(DanceQ/SLEPc) implementation of the same Hamiltonian, whose S±-based operator
algebra never generates the zeros. The residual ~1.1× is the container PETSc's
SpMV kernel throughput vs an `icpx -march=native`/MKL build (profiled with
`-log_view`: matvec counts per solve are equal; only per-entry matvec cost
differs).

## Scope and caveats

- **Benefits CPU `use_shell: false` runs only.** Shell mode and GPU evolution
  never assemble the matrix, so there is nothing to prune; the helper returns
  without doing anything. Production GPU sweeps gain nothing from this flag.
- **Memory also drops ~2×** for the stored H (the pruned copy replaces the
  original, which is destroyed).
- Applies to the evolution Hamiltonian built in `build_single` /
  `build_realization`. Observable operators are not pruned (they cost ~1% of a
  step; not worth touching).
- The zero fraction is specific to equal-weight XX+YY (flip-flop) terms. A model
  without them would see `prune_zeros: 0 dropped` and no effect — the flag is
  always safe.
- Pruning cost itself: ~4 ms at L=9, sub-second at L=17 — one-time, in setup,
  visible in the STEP TIMING report as `setup:prune_zeros`.
- Version coupling: touches dynamite's private `Operator._mats`. Verified
  against the production CPU image (`gdmeyer/dynamite`, PETSc 3.20.5). A future
  image bump that changes the cache raises `RuntimeError` at build time.

## Verification trail

- Smoke config: `sim_configs/test_prune_zeros.yaml`
  (`python submit_jobs.py sim_configs/test_prune_zeros.yaml --local 1`); both
  default and `--batch-init-states` modes exercised.
- Standalone A/B harness with per-observable trajectory diff:
  `Robins_code/scripts/dynamite_prune.py` (same `prune_operator`, plus timing).
- The zeros' cost was established causally before patching: PETSc `MatMult` on
  the as-built matrix vs a pruned copy = 1.84×, and `-log_view` profiling on one
  node attributed the entire cross-code gap to `MatMult` (equal matvec counts,
  2.0× flops from the zeros, 1.25× kernel throughput).
