# Cross-validation data: typicality run (dynamite / state-vector side)

For the author of `../MBC_density_matrix`. This describes what the dynamite side
produced, where it is, and how to read it — enough to run the comparison without
knowing anything about this repo.

Both codes ran the same five realizations of the NV + P1-bath cooling protocol.
That code evolves the full density matrix, so its bath average and its average
over measurement outcomes are exact. This side is the **typicality estimate** of
the same quantity: 100 Haar bath states per realization, with a sampled NV reset.
**The quantity being estimated is identical** — the plain Born average. The
comparison target does not move.

Agreement criterion: every observable's mean here should sit within a few
**standard errors** of your exact value, at every grid point, in all 5 cycles.
The standard error is supplied for exactly this purpose (§3).

---

## 1. Where the data is

Everything below is on the local machine at repo root
`/Users/cheliu/Documents/Code/MBC_dynamite_gpu`, and on the cluster at
`/n/netscratch/yao_lab/Lab/cheliu/MBC_dynamite_gpu` (same relative paths).

| What | Path | Count |
|---|---|---|
| **Averaged observables + error bars** (start here) | `processed_results/xval_dm/r{seed}_c{cycle}.h5` and `.csv` | 25 + 25 |
| Run summary / diagnostics table | `processed_results/xval_dm/summary.txt` | 1 |
| **Hamiltonian inputs** (check these first on any disagreement) | `hamiltonian_dumps/xval_dm/r{seed}.{npz,txt,json}` | 5 × 3 |
| Per-trajectory raw output | `results/xval_dm_c{cycle}_L12_W10_Omega2.828/r{seed}_i{init}.h5` | 2500 |
| Saved final states + weight sidecars | `final_state/xval_dm_c{cycle}_L12_W10_Omega2.828/r{rs}_i{is}.psi.{vec,metadata,weight.json}` | 500/cycle |
| Configs that produced it all | `sim_configs/xval_dm/xval_dm_c{1..5}_L12_W10_Omega2.828.yaml` | 5 |

`seed` ∈ {309, 310, 311, 312, 313}, `cycle` ∈ {1..5}, `init` ∈ {14..113}.

**Realizations are kept separate on purpose.** They are five independent
Hamiltonians; averaging them together would hide a disagreement in any one of
them. There is deliberately no across-realization average anywhere in this output.

---

## 2. Physical parameters (both codes)

| Quantity | Value |
|---|---|
| `N_p1` | 11 (L = 12 including the NV) |
| `Omega` | 2.8284271247461903 (= 2√2) |
| `number_density_ppm` | 100 |
| `d_min` | 1.0e-9 m |
| onsite disorder | enabled, `W = 10`, seeded by the realization seed |
| Hamiltonian | `full_H` — NV drive + NV-P1 Ising + full P1 sector |
| truncation | **none** — all 11 P1s evolved exactly, no dimer cutoff, no ensemble truncation |
| `total_time` | 200.0 µs **per cycle** |
| grid | 21 points, log-spaced, `tau = 1.0` |
| cycles | 5, NV reset to `-X` |

Units are this repo's: **energies MHz, times µs**, `exp(-iHt)` on the raw
numbers, **no factor of 2π**.

### Hamiltonian convention

```
H = (Omega/sqrt(2)) * sigma_x^NV
  + sum_i (omega_i/2) * sigma_z^i
  + sum_i (Jzz[0,i]/4) * sigma_z^NV sigma_z^i
  + sum_{i<j} (Jzz[i,j]/4) * sigma_z^i sigma_z^j
  + sum_{i<j} (Jpm[i,j]/2) * (sigma_x^i sigma_x^j + sigma_y^i sigma_y^j)
```

Index 0 is the NV; 1..11 are the P1s. `omegas` has length 11, aligned to sites
1..11. **`Jzz` and `Jpm` already carry negative signs** from
`MakeInteractionMatrices` — do not negate them again.

---

## 3. The main artifact: `processed_results/xval_dm/r{seed}_c{cycle}.h5`

One file per (realization, cycle) — 25 in total. Each holds the average over the
100 initial states, on the 21-point grid.

### Datasets (all shape `(21,)` unless noted)

| Dataset | Meaning |
|---|---|
| `times` | grid, µs (identical in all 25 files) |
| `NV energy` | ⟨(Ω/√2) σ_x^NV⟩ |
| `NV-P1 energy` | ⟨Σ_i (Jzz[0,i]/4) σ_z^NV σ_z^i⟩ |
| `P1-P1 ZZ` | ⟨Σ_{i<j} (Jzz[i,j]/4) σ_z^i σ_z^j⟩ |
| `P1-P1 flip-flop` | ⟨Σ_{i<j} (Jpm[i,j]/2)(σ_x^i σ_x^j + σ_y^i σ_y^j)⟩ |
| `P1-P1 energy` | `P1-P1 ZZ` + `P1-P1 flip-flop` (derived, not independent) |
| `P1 onsite energy` | ⟨Σ_i (omega_i/2) σ_z^i⟩ |
| `total energy` | ⟨H⟩ — the sum of all of the above except `P1-P1 energy` |
| `<name> sem` | **standard error of the mean** for each of the above |
| `reset_weights` | shape `(100,)`, the per-trajectory cumulative weights |

Seven observables, each with its `sem` partner. Note `P1-P1 energy` is a
derived sum, so it is not an independent test.

### Root attributes

| Attr | Example | Meaning |
|---|---|---|
| `realization_seed` | 309 | |
| `cycle_index` | 2 | 1..5 |
| `n_init_states` | 100 | N in the formulas below |
| `reset_epsilon` | 0.1 | 0.0 in cycle 1 (no reset fires there) |
| `reset_weight_mean` | 1.00457 | should sit at 1 — the unbiasedness check |
| `reset_weight_ess` | 98.30 | N_eff = (ΣW)²/ΣW² |
| `reset_weight_min` / `_max` | 0.593 / 1.049 | weight spread |
| `estimator` | *(string)* | the formula, written into every file |

### Estimator

```
mean(t) = (1/N) * sum_a W_a * O_a(t)      N = 100, UNNORMALIZED
sem(t)  = sqrt( Var[W*O](t) / N )         ddof = 1
```

The mean is deliberately **not** normalized by ΣW — the unnormalized form is the
unbiased estimator of the plain Born average, which is what you compute exactly.
Cycle 1 has W ≡ 1 for every trajectory, so the same formula applies unchanged.

### CSV equivalent

`r{seed}_c{cycle}.csv` carries the same numbers so you needn't link HDF5:
three `#` comment lines (provenance + the estimator string), then a header, then
21 rows. Columns are `time` followed by `<name>,<name>_sem` per observable,
sorted by name. All values at `%.17g`.

```
# realization_seed=309 cycle_index=2 n_init_states=100
# reset_epsilon=0.1 reset_weight_mean=1.0045690344131 reset_weight_ess=98.29899985665591
# estimator: mean = (1/N) sum_a W_a O_a (unnormalized); sem = sqrt(Var[W O]/N), ddof=1. Energies MHz, times us.
time,NV energy,NV energy_sem,NV-P1 energy,NV-P1 energy_sem,...
0.0,-2.0091380688262,0.026562552815386897,0.0,0.0,...
```

### The time grid (identical in all 25 files)

```
0, 0.3036463796, 0.6994938829, 1.215539048, 1.888279458, 2.765295059,
3.908613271, 5.39909592, 7.342158228, 9.875224372, 13.17744688, 17.48237729,
23.09448425, 30.41068715, 39.94842859, 52.38227068, 68.5916039, 89.72284247,
117.2705051, 153.1829158, 200
```

Generated as `tau * expm1(linspace(0, log1p(T/tau), 21))` with `tau = 1.0`,
`T = 200`, endpoint pinned to exactly 200.0. It hits t=0 and t=200 exactly and is
dense at early times. **Each cycle restarts its clock at t = 0** — cycle 3's
`times[0] = 0` means 400 µs of total protocol time elapsed, not 0.

---

## 4. Hamiltonian inputs — `hamiltonian_dumps/xval_dm/`

This repo writes no couplings into its result files, so without these there is no
way to tell a genuine physics disagreement from the two codes having built
different Hamiltonians. **On any disagreement, diff these first.**

`r{seed}.npz` (also `.txt` at `%.17g`, and `.json` with provenance):

| Key | Shape | Units |
|---|---|---|
| `points` | (12, 3) | metres; row 0 is the NV, at the box centre |
| `Jzz` | (12, 12) | **MHz, after the SI→MHz ×1e-6 scaling** — exactly what `build_H` received |
| `Jpm` | (12, 12) | MHz, same |
| `omegas` | (11,) | MHz, aligned to sites 1..11 |
| `box_size` | scalar | metres |

Both matrices are symmetric with zero diagonal. `Jpm[0,:]` is all zeros — the NV
has Ising coupling only, no flip-flop.

---

## 5. Seeding

One seed per realization drives both draws, through two different RNG families.
There is no separate onsite-disorder seed.

| Draw | Seed | RNG |
|---|---|---|
| P1 positions | `realization_seed` | legacy global `np.random.seed()` → MT19937, one `rand(3)` per candidate (**rejected candidates consume draws**, so the reject stream is part of the contract) |
| onsite `w_i` | `realization_seed` | `np.random.default_rng(seed).uniform(-W, W, 11)` → PCG64 |
| Haar bath states | `init_state_seed` (14 + index) | legacy global `npr.seed()`, interleaved normals |
| NV reset outcome | `[realization_seed, init_state_seed, cycle_index]` | `default_rng` via `SeedSequence` (`per_trajectory` policy) |

The same 100 init-state seeds (14..113) are used for every realization.

---

## 6. Importance sampling — what it does and does not change

The reset outcome is drawn from **Q(m) = (1−ε)P(m) + ε/2** with ε = 0.1, tilting
toward the less likely branch, with a compensating per-trajectory weight
W ← W·p_m/q_m carried across cycles. **The estimand is unchanged** — still the
plain Born average. Apply no correction beyond the weighted estimator in §3.

In this repo the NV reset is applied **on load**, so:

| Cycle | reset fires? | ε | weights |
|---|---|---|---|
| 1 | no (fresh Haar states, NV built in `-X`) | 0.0 | W ≡ 1 |
| 2–5 | yes, at the **start** of the cycle | 0.1 | compounding |

So there are 4 weighted resets across the 5 cycles. Cycle 1 has no measurement
outcome to weight, so its weight is 1 by construction.

Measured weight health (full table in `summary.txt`): `⟨W⟩` ∈ [0.9545, 1.0251]
across all 20 weighted realization-cycles — its convergence to 1 is the
unbiasedness check. `N_eff` declines gently as weights compound: 100 (c1) →
93.2–99.8 (c4) → **90.1–99.6 (c5)**. r309 and r312 are the weight-heaviest arms;
r311 barely weights at all. Nothing collapsing. **If you see a disagreement,
read N_eff before interpreting it** — a collapsing N_eff means the weights, not
the physics.

---

## 7. Two things that will bite a naive comparison

**`NV-P1 energy` has `sem` exactly 0 at t=0, in every file.** Not a bug: the NV
starts in a `-X` eigenstate, so ⟨σ_z^NV σ_z^i⟩ = 0 identically on every
trajectory, giving zero variance. Your code must give exactly 0 there. Any
nonzero value is a real discrepancy, and a zero-sigma one — don't divide by it.

**`P1-P1 flip-flop` is the weak observable.** At t=200 µs it runs ~0.030 ± 0.022,
i.e. mean/sem ≈ 1.4 at N=100. "Agrees within a few sigma" is nearly vacuous
there. `NV-P1 energy` is the sharpest (mean/sem ≈ 230) and is the most
discriminating column — check it first.

---

## 8. Environment (the couplings depend on it at the ULP level)

Produced with **numpy 1.26.4, Python 3.11.8**, Linux x86_64, OpenBLAS 0.3.23
(inside `dynamite.sif`). If your reference was numpy 2.2.6 / Python 3.10.9, the
measured differences in the Hamiltonian inputs, over all five seeds, are:

| array | max relative | max absolute |
|---|---|---|
| `points` | **0** — bit-identical, all seeds | 0 |
| `Jzz` | 1.93e-13 | 2.49e-14 MHz |
| `Jpm` | 1.93e-13 | 6.22e-15 MHz |
| `omegas` | 1.19e-15 | 1.78e-15 MHz |
| `box_size` | **0** — bit-identical | 0 |

The 1.93e-13 *relative* figure is a small-denominator artefact near the
`3n_z²−1 = 0` magic angle (e.g. seed 310 element (2,4), where `Jzz = −1.84e-03`
and `|Δ| = 3.6e-16`), not a large error. Judged on absolute scale it is ~0.5 ULP
against couplings running to 51.8 MHz. Worst phase impact `|ΔJ|·t` = **5.0e-12
rad** over one cycle, 2.5e-11 over the whole chain.

Isolating the BLAS axis alone (same numpy, OpenBLAS vs Accelerate): 2 of 144
`Jzz` elements at 5.6e-17 — ~450× smaller than the numpy-version effect.

**Two mechanisms, not one.** Besides the BLAS-backed `npl.norm` in
`MakeInteractionMatrices`, `Generator.uniform` changed its arithmetic at
numpy 2.0: `omegas` is bit-identical among 2.0.2 / 2.2.6 / 2.3.4 but differs on
1.26.4. So the disorder draw pins the numpy **major version**, not just the seed.
If you want `omegas` to match bit-for-bit, stay on numpy ≥ 2.0 — but note this
side is pinned at 1.26.4 by the container. At 1.8e-15 MHz it does not matter
physically; it is documented so it is not mistaken for a disagreement.

**Nothing here can produce a visible discrepancy. Any real one will be ≫1e-11.**

---

## 9. Independent correctness checks already passed on this side

- **⟨H⟩ conservation.** H is time-independent within a cycle, so `total energy`
  must be flat. Worst within-cycle drift across all 25 runs: **2.93e-13 MHz**
  (1.39e-13 relative), at cycle 2 / r309. Range 3.1e-14 – 2.9e-13.
- **⟨H⟩ steps between cycles**, as it must (the reset is not unitary), and the
  steps (0.12–0.99 MHz) dwarf the drift, so the cooling signal is unambiguous:

  | real | c1 | c2 | c3 | c4 | c5 |
  |---|---|---|---|---|---|
  | 309 | −1.9941 | −2.1099 | −2.1603 | −2.2385 | −2.2820 |
  | 310 | −2.0150 | −2.4149 | −2.7621 | −3.0305 | −3.2528 |
  | 311 | −2.0331 | −3.0265 | −3.7959 | −4.4539 | −5.0368 |
  | 312 | −1.9575 | −2.0780 | −2.1274 | −2.1930 | −2.2241 |
  | 313 | −1.9917 | −2.1021 | −2.3585 | −2.4442 | −2.7978 |

  (`total energy` at t=0 of each cycle, MHz. These are a good coarse first
  comparison — one number per cell.)

- `NV energy[t=0] = -Ω/√2 = -2.000000000000` exact to 1e-12.
- Observable parts sum to `total energy` to 2.2e-14.
- Reset provenance: cycle 1 fired no reset; cycles 2–5 fired on all 500
  trajectories, `per_trajectory` policy, ε = 0.1. Outcome split at cycle 2 is
  394 `-X` / 106 `+X`, so the ε-tilt is visibly working.
- Run completeness verified on disk (h5 + `.vec` + `.weight.json` parity, no
  leftover checkpoints): 5/5 cycles, 100/100 trajectories in every
  realization-cycle, 0 failures, 0 rerun rounds.

---

## 10. Minimal reader

```python
import h5py, numpy as np

def load(seed, cycle, root="processed_results/xval_dm"):
    with h5py.File(f"{root}/r{seed}_c{cycle}.h5", "r") as f:
        t = f["times"][:]
        obs = {k: (f[k][:], f[f"{k} sem"][:])
               for k in f if not k.endswith(" sem")
               and k not in ("times", "reset_weights")}
        meta = dict(f.attrs)
    return t, obs, meta

# compare one observable against your exact values
t, obs, meta = load(309, 2)
mean, sem = obs["NV-P1 energy"]
z = (mean - your_exact) / np.where(sem > 0, sem, np.nan)   # sem==0 at t=0
print("max |z|:", np.nanmax(np.abs(z)), " N_eff:", meta["reset_weight_ess"])
```

---

## 11. If it disagrees, where it sits tells you what broke

| Symptom | Likely cause |
|---|---|
| cycle 1, **one** realization only | that realization's Hamiltonian — diff §4 against your couplings **before anything else** |
| cycle 1, **all five** | a shared convention: a factor, a sign, the time grid |
| absent at cycle 1, growing with cycle index | the reset or the seed chain |
| within a few sigma everywhere but consistently one-sided | a genuine bias, not noise — say so rather than calling it agreement |
| `N_eff` drifting or collapsing | the weights, not the physics — report it before interpreting anything else |

Regenerate the aggregates at any time with:

```
python scripts/xval_aggregate.py --cycles 5 --out-dir processed_results/xval_dm
```
