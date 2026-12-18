# E050 (Numerics, dynamite): N5 part (ii), CPU against the GPU probe run (W = 10, r309, L = 17)

2026-12-17. Tier A, existing data, one process, nothing new was run. Script `scripts/ar_E050_cpu_gpu_check.py`,
numbers `E050_numbers.json`, figure `autoresearch/figures/N5_cpu_gpu_check.png`.

## Answer

**N5 (ii) holds, more tightly than stated.** The init-averaged NV energy from the CPU agrees with the GPU run to
**5.4e-11 max and 2.1e-11 rms (+X), and 3.6e-11 max and 1.6e-11 rms (−X)**, relative, point by point over all 101
time points (0 to 200 μs).

- The "1e-8" in N5 is the worst observable, not the NV energy. P1–P1 energy relative to its t = 0 value reaches
  1.03e-8, which is the "≤ 1.1e-8" in BENCHMARKS.md.

## Which run is which

- **CPU (the run N5 refers to).** `results/detect_cycle1_W10_Omega2.828_reset{p,m}X_val`, arrays 210264/210268,
  December 2026. These are the BENCHMARKS.md row of 2026-12-08: "Matches July GPU to ≤ 1.1e-8".
  - One file per init, r309 × i14–63, averaged here over the 50 inits.
  - The protocol is the cycle-1 state loaded, then a forced ±X reset, then a 100-step probe at dt = 2 μs.
- **GPU, coarse.** `../MBC_dynamite_gpu/results/prod_reset_L17_Omega2.828_W10_reset{p,m}X/r309.h5`, batched and
  init-averaged over inits 14–63. The file date is 2026-05-26, so "July" in N5 is loose for this file.
- **GPU, fine scan.** `../MBC_dynamite_gpu/results/detect_cycle1_W10_Omega2.828_resetpX/r309.h5`, dated
  2026-07-01. It has +X only.

## Pairs

Relative difference |ΔE|/|E_GPU(t)| per time point; max and rms over 101 points.

| Pair | Kind | NV energy: max | NV energy: rms |
|---|---|---|---|
| CPU +X vs GPU coarse +X | CPU–GPU | 5.37e-11 | 2.06e-11 |
| CPU −X vs GPU coarse −X | CPU–GPU | 3.57e-11 | 1.58e-11 |
| CPU +X vs GPU fine +X | CPU–GPU | 5.37e-11 | 2.06e-11 |
| GPU fine +X vs GPU coarse +X | **GPU–GPU** | 0 (byte-identical files) | 0 |
| control: CPU +X vs GPU −X | wrong pair | 2.0 | 1.95 |

- **The E041 pair (+X of prod_reset against the fine-scan +X, "7.5e-15") is GPU–GPU.**
  - For r309 the two files have the same md5, so the difference is exactly 0.
  - Over r309–318, 5 of 10 files are byte-identical (309, 311, 314, 315, 317). The others differ at the 1e-15
    level, the 7.5e-15 of E041.
  - They are two GPU runs with different file dates, so this is bitwise or near-bitwise GPU reproducibility, not a
    CPU check.
- **The only CPU–GPU comparisons are the three CPU rows above.**

## Other observables (CPU vs GPU coarse)

| Observable | +X | −X |
|---|---|---|
| NV energy, max relative | 5.4e-11 | 3.6e-11 |
| NV–P1 energy, max absolute | 5.1e-11 | 5.2e-11 |
| P1–P1 energy, max relative to t = 0 | 1.03e-8 | 8.1e-9 |
| P1–P1 energy, max pointwise relative | 7e-6 | 7.4e-9 |
| total energy, as stored | 8.7e-2 | 1.85e-1 |
| total energy minus P1 onsite energy | 5.4e-10 | 3.8e-10 |

- **NV–P1 energy:** a relative value is undefined, since the energy is 0 at t = 0.
- **P1–P1 energy, pointwise:** the 7e-6 for +X comes from a point near zero.
- **Total energy is not a disagreement.** The December CPU code stores a `P1 onsite energy` dataset and adds it to
  `total energy`. The July GPU code had neither.

## Other notes

- **The `reset_outcome` attribute of the CPU files is +X in some files and −X in others, within each folder.** It
  records the sampled cycle-1 reset of each init, not the forced probe reset. The probe sign is the folder name.
  The control row confirms that the folders are not swapped.
- **Limits:** one realization, one W, one cooling and probe frequency, and only 50 inits averaged. The
  per-init GPU states were not saved, so the per-init agreement cannot be checked.
