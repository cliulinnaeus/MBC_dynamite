# E023 · density matrix · what makes the −X part of the echo grow with the number of resets? L = 7

Date 2026-12-16. Tier A: numpy on existing couplings, no change under `src/`, new data directory only. 15 seeds, both W.

## Answer

- **The growth is a comb locked to the period of the earlier resets and stored in the bath. "Cold bath only" is excluded.** With resets
  1–99 at T ± 40 μs and only the last period equal to T, the recorded echo at t = T drops from −43.6 to **−2.2 kHz** at W = 10 and from −57.7
  to **−12.7 kHz** at W = 0, the one-reset level (−7.8, −16.0). The bath is just as cold.
- **Read at the old period T′ instead, the echo is back:** −35.2 and −38.9 kHz, negative in 15 of 15 seeds.
- **It is mostly in conserved populations, but not cleanly in those of the P1-only Hamiltonian.** The restart in that basis keeps 79 % and 72 % of
  the −X part (E020: ≥ 70 %, holds) but only 44 % and 47 % of the grown part (E020: ≥ 60 %, **missed**; "wrong" is < 30 %).
- **The z-basis test fails E020 at W = 0:** the growth is lost. There the comb is not stored in z-configurations.

## Question and prediction

Populations, coherences, or only a colder bath? Prediction on file before the run: `E020_theorist.md` (commit bd1a4ff).

## Method

- The C++ code has one period per chain, so all cases were done **in numpy**, as a map on the 64 × 64 bath state. 41 periods T = 120–280 μs,
  read-out of E017. "−X part" = P₋ΔE₋, "+X part" = P₊ΔE₊, formed per period; they add up to the recorded echo S.
- **Fixed before looking:** eigenbasis of all P1–P1 terms plus disorder, found within each sector of total P1 Sz (at W = 0 the sectors
  ±Sz are degenerate; the state has no coherence between sectors, so this is unambiguous). Both signs of ±40 μs for every T, equal weight.
  Percentages are ratios of 15-seed means; errors from 4000 bootstrap draws of the seeds. Also fixed beforehand, not asked for: reading the
  cross-period chains at T′.
- **Checks, all passed (mark 10⁻⁹ MHz):** m = 1 and 100 against E017, 3 × 10⁻¹¹; m = 1000 against C++ for seeds 309–313, 4 × 10⁻¹¹; cross-period code with
  T′ = T against m = 100, exactly 0; weighted branches = non-selective curve in every case, 1 × 10⁻¹².
- Scripts `MBC_density_matrix/tools/autoresearch_E023.py`, `autoresearch_E023_report.py`. Data `data/echo_restart_L7/`.

## Figures

| file | shows |
|---|---|
| `figures/E023_echo_follows_earlier_period.png` | recorded echo per seed: one reset; earlier resets at T′ read at T and at T′ |
| `figures/E023_parts_per_seed.png` | −X and +X part per seed for all cases, and the means with the predicted bands (bars: spread over seeds) |
| `figures/E023_branch_profiles_W10.png`, `_W0.png` | raw NV energy around T, seeds 309–313, for m = 1, 100, both restarts, cross-period |

## Results: means over 15 seeds (kHz)

| case | W = 10: +X | −X | S | W = 0: +X | −X | S |
|---|---|---|---|---|---|---|
| m = 1 | +44.2 | −52.0 | −7.8 | +23.7 | −39.7 | −16.0 |
| m = 10 | +42.2 | −69.4 | −27.2 | +28.7 | −71.3 | −42.6 |
| m = 100 | +38.2 | −81.8 | −43.6 | +26.4 | −84.1 | −57.7 |
| m = 1000 | +36.6 | −85.8 | −49.2 | +24.5 | −84.4 | −59.9 |
| restart, eigenbasis | +33.5 | −65.0 | −31.5 | +20.9 | −60.4 | −39.5 |
| restart, z basis | +31.7 | −57.2 | −25.5 | +17.7 | −26.2 | −8.6 |
| **cross-period, read at T** | +42.6 | −44.7 | **−2.2** | +22.2 | −34.9 | **−12.7** |
| **cross-period, read at T′** | −7.6 | −27.6 | **−35.2** | +5.2 | −44.2 | **−38.9** |
| 10 periods of waiting, one more reset | −6.6 | −29.9 | −36.5 | +5.1 | −40.5 | −35.4 |

In the last two rows the last period is not the one that is read, so the last reset writes no comb of its own there and the two outcomes do not oppose
each other.

Recorded echo S per seed (kHz); "T′→T" and "T′→T′" are the cross-period chains read at T and at T′:

| seed | W = 10: m = 1 | m = 100 | eigenb. | z | T′→T | T′→T′ | W = 0: m = 1 | m = 100 | eigenb. | z | T′→T | T′→T′ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 309 | −1.4 | −5.2 | −4.6 | −2.9 | +0.2 | −5.1 | −2.7 | −16.4 | −14.8 | −3.5 | +3.8 | −15.3 |
| 310 | −0.8 | −7.1 | −6.0 | −2.6 | +0.1 | −8.5 | +0.8 | −21.8 | −19.8 | +2.0 | +1.0 | −20.3 |
| 311 | −42.3 | −140.3 | −92.2 | −94.5 | −10.4 | −103.2 | −16.4 | −115.5 | −41.0 | −19.1 | −17.3 | −52.7 |
| 312 | −0.6 | −54.8 | −35.0 | −19.8 | +14.1 | −49.2 | −1.8 | −46.5 | −40.7 | −1.5 | +20.7 | −40.2 |
| 313 | −18.1 | −64.0 | −52.7 | −41.1 | −7.5 | −54.3 | −38.6 | −123.9 | −87.9 | −16.4 | −15.1 | −84.0 |
| 314 | −0.6 | −4.4 | −4.4 | −1.7 | −0.3 | −4.0 | −0.3 | −6.0 | −5.8 | −0.5 | 0.0 | −5.7 |
| 315 | −3.5 | −14.9 | −10.6 | −7.2 | −3.0 | −15.0 | −1.1 | −24.8 | −18.3 | −1.0 | −2.1 | −24.2 |
| 316 | −4.3 | −14.6 | −14.1 | −6.8 | −3.3 | −14.3 | −17.5 | −30.9 | −24.5 | −9.3 | −16.4 | −28.0 |
| 317 | +9.2 | −17.8 | −11.2 | −0.4 | +3.0 | −16.6 | −31.1 | −53.0 | −42.3 | −9.8 | −23.6 | −46.1 |
| 318 | −6.5 | −69.4 | −53.9 | −46.0 | −14.7 | −56.0 | −11.5 | −93.6 | −70.4 | −17.7 | −27.5 | −78.2 |
| 319 | −2.8 | −32.8 | −27.2 | −10.7 | +3.6 | −27.1 | −7.2 | −25.3 | −31.5 | −11.3 | +0.6 | −37.6 |
| 320 | +4.5 | −127.3 | −90.6 | −89.6 | −5.5 | −115.4 | −46.8 | −141.8 | −75.0 | −1.2 | −63.3 | −48.4 |
| 321 | −43.6 | −84.9 | −53.4 | −51.4 | −7.0 | −44.7 | −61.7 | −148.7 | −104.2 | −34.0 | −47.2 | −87.7 |
| 322 | −0.5 | −3.8 | −3.7 | −1.1 | −0.8 | −3.5 | −1.4 | −6.0 | −6.1 | −2.2 | −1.3 | −5.7 |
| 323 | −5.1 | −12.5 | −12.6 | −6.1 | −0.7 | −11.2 | −3.4 | −10.5 | −10.5 | −2.7 | −3.4 | −10.0 |

## Against the prediction

| E020 | W = 10 | W = 0 | |
|---|---|---|---|
| **cross-period:** −X part within 30 % of its m = 1 value | 0.86 ± 0.09 | 0.88 ± 0.11 | **holds** |
| cross-period: S at the m = 1 level | −2.2 against −7.8 | −12.7 against −16.0 | **holds** |
| reading B (cold bath only): −X part unchanged from m = 100 | 0.55 ± 0.07 | 0.42 ± 0.06 | **excluded** |
| **eigenbasis:** −X part ≥ 70 % of m = 100 | 0.79 ± 0.03 | 0.72 ± 0.05 | holds |
| eigenbasis: grown part ≥ 60 % kept, wrong < 30 % | 0.44 ± 0.09 | 0.47 ± 0.10 | **missed, undecided zone** |
| eigenbasis: wrong if −X part within 25 % of m = 1 | 1.250 ± 0.12 | 1.52 ± 0.25 | W = 10 **on the mark** |
| eigenbasis: +X part 70–110 %, S ≥ 50 % | 0.88, 0.72 | 0.79, 0.69 | holds |
| eigenbasis: signs −X ≥ 13, +X ≥ 12 of 15 | 15, 14 | 15, 14 | holds |
| **z basis:** grown part relative to the eigenbasis 0.75–0.95 (W = 10), 0.65–0.9 (W = 0) | 0.40 ± 0.41 | −0.65 ± 0.29 | W = 10 not resolved, W = 0 **fails** |
| gap between the two tests < 0.2 | 0.10 ± 0.05 | 0.41 ± 0.07 | W = 0 **fails** |
| waiting 10 periods: the excess is still there | S 0.84 ± 0.03 of m = 100 | 0.61 ± 0.08 | holds |

### Part 3: dependence on m

| E020 | W = 10 | W = 0 (ranges were given for W = 10) |
|---|---|---|
| P₊ outside its range in > 2 of 8 (314–321): wrong | 0 of 8 | 0 of 8 |
| +X part up by > 10 % in > 2 of 8: wrong | 0 of 8 | 6 of 8 |
| ΔE₊ up by 0.85–1.6 | 1.00–1.59, 8 of 8 | mean 1.85, above |
| m = 1000 equals m = 100 within 15 % (P₊, +X, −X; S) | 0.96, 0.96, 1.05; 1.13 | 0.96, 0.93, 1.00; 1.04 |
| share of the change reached at m = 10: P₊ and −X part agree within 0.3 | 0.70, 0.58 | 0.74, 0.71 |

At W = 10 all hold. At W = 0 the +X part rises in most seeds, which "flat or slightly down" does not give.

## Added after seeing the data

**The baseline for "growth kept" needs the same treatment.** Removing coherences also takes away part of the last reset's own comb. With the m = 1 state
treated the same way, the eigenbasis keeps 0.52 ± 0.07 (W = 10) and 0.53 ± 0.07 (W = 0) of the growth of the −X part; the z basis 0.39 ± 0.09 and 0.08 ± 0.05.
Still below 60 %.

**The missing half is the basis, not coherences that matter.** The exactly conserved quantities are populations of the eigenstates of the *full* H,
NV included. Replacing the state before the last reset by its infinite-time average keeps only those:

| | W = 10 | W = 0 |
|---|---|---|
| S from exactly conserved populations alone | −36.0 = 0.83 ± 0.04 of m = 100 | −35.9 = 0.62 ± 0.07 |
| the same at m = 1 | +0.6 | +3.4 |
| that plus the one-reset echo | −43.8 (recorded −43.6) | −51.9 (recorded −57.7) |

So at W = 10 the recorded echo at m = 100 is, in the mean, the stored comb plus what one reset makes. At W = 0 about 6 kHz are left over. E020
named this basis difference as its likely weak point.

## Verdict

Supports E020's mechanism: a comb, locked to the reset period, stored in conserved populations. Excludes a cold bath alone, and
coherences as the main carrier. Contradicts E020 on how well the P1-only eigenbasis captures the store, and on the z basis at W = 0.

## Caveats

- L = 7: exact conservation and no refill are small-system properties. Nothing here says how long the comb lives at L = 17.
- ±40 μs only. How far T′ may be from T before the comb stops matching was not scanned.
- Means are dominated by a few strong seeds; the cross-period drop is seen in the table in every seed, though 320 and 321 at W = 0 keep 45 % and 32 %.
- The direction of the pumping is still not derived.
- Cost: 3.5 min of runs plus 1 min for the addition, 4 processes, about 12 min in all.

## Next

1. Tier A, ~5 min: scan T′ − T from 0 to 40 μs. The width of the loss is the width of the stored comb.
2. Tier B (cluster, needs the user): the cross-period test at L = 17 would show whether the store exists where the bath relaxes.
