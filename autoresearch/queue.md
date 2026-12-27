# Queue

Ranked experiments. The dispatcher re-ranks after every result; the human may reorder or delete anything.
Status of this file: **2026-12-18 15:20. The sweep data are local (F9) and the six predictions on file have been
counted at F10, each against a table the dynamite arm committed first.** New `keep` findings today:
K10 (L = 7: the echo does not need the drive at 4.0 MHz), K11 (L = 7: the echo follows the whole outcome
history; the later outcome counts more; waiting does not erase an older outcome, resetting does, at
W = 10), K12 (L = 17: five of ten seeds carry a narrow spectral change that follows the cooling frequency
from 1 to 8 MHz, the other five none at ω_c; the tilt does not sort them), K13 (the probe peak follows the
cooling frequency and equals the ratio of the bare spectra at W = 5 and 10), K14 (in tilted seeds the
spectral mark sits at the NV's dressed splitting), and under K7 the scan of T′ − T. Failed predictions are
logged as `discard`, the dispatcher's among them (bond energies at W = 10; the rule of E055; W = 0 of
E057). **The frequency sweep is finished: F10 complete 2026-12-18 15:37**, notebook
`notebooks/analysis/MBC_reset/freq_sweep.ipynb` (not committed). The dynamite arm is idle. **2026-12-18 16:30: E037 done, `keep` K15** (L = 7 to 14: the burned slice is not
population of the bath; about half is coherence between far-apart levels, gone within 20 μs with the NV decoupled, same at W = 0 and 10; the lifetime
spec E036 has to be rewritten). **2026-12-18 16:48: E061 done, `keep` K16** (L = 12 chain: ten cycles do not tell W = 0 from W = 10 by the energy per cycle). E062 done (lifetime run withdrawn as a waiting run; a snapshot run proposed in its place). **2026-12-18 16:55: E063 done** (the far coherences of K15 need the strong NV–P1 coupling; one valid cell of four). **2026-12-18 17:04: E065 done, `keep` K17** (L = 12: a + outcome is followed by more + outcomes in every seed; larger and longer lived at W = 10, noticed after the run). E064 done (energy lines of the ten-cycle chain withdrawn; check on existing L = 17 data first). **2026-12-18 17:14: E068 done, `keep` under K17** (the click correlation lasts longer at W = 10 than at W = 0 in 23 of 23 seeds at L = 12). **2026-12-18 17:33: E071 done, `keep` under K17** (persistence falls with size at both W; the gap stays near 0.25 to L = 13). **2026-12-18 17:56: E072 done, `keep` under K17** (the conservation of S_z is at most 4 % of the click correlation; the memory sits within the sectors). **2026-12-18 18:03: E067 done** (the stopped W = 0 chains have no single explanation; the Theorist's line fails in 2 of 3). **2026-12-18 18:16: E076 done, `keep` under K17** (ten seeds at L = 13: the gap between W = 10 and W = 0 grows with size, both keep falling). **2026-12-18 18:32: E077 done, `keep` under K17** (L = 14 on two seeds: W = 10 still above W = 0, both still falling, gap in these two seeds no longer growing). **2026-12-18 18:56: E078 done, `keep` under K17** (six seeds at L = 14: W = 10 persistence 0.63 and falling, gap flat at 0.31 on equal seeds, one W = 0 seed unusable). **2026-12-18 19:09: E079 done, `keep` under K17** (exact sizes against L = 17 on disk: ratio agrees in 313, heads there in 312, straight line errs high). **2026-12-18 19:13: E080 done, `baseline` under K17** (three of the six seeds proposed for L = 17 get their dominant spin only at L = 13, 16, 17). **2026-12-24 17:57: the hole-relaxation run E088 is done, `keep` → K19** (the narrow mark loses about half within 100 μs with the NV detached, then stays; the broad asymmetry does not move). **2026-12-24 18:03: E090 done, `keep` under K19** (share kept larger at W = 10 by 0.16 ± 0.07). **2026-12-24 18:07: E091 on file** (the Theorist's reading of E088). **2026-12-24 18:26: E093 done, `keep` under K19** (probe share uniform across seeds at W = 10; bath energy terms hardly move in the wait). **2026-12-24 18:33: E092 done, `keep` under K19** (exact at L = 13: half-time 5 to 7 μs at both W; level 0.51 against 0.73). **2026-12-24 18:39: E094 done, `keep` under K19** (kept level falls with size at both W; ratio W = 0 over W = 10 constant near 0.7). **2026-12-24 18:44: E096 done** (Theorist's mechanism and tests, `prediction`). **2026-12-24 18:57: E095 done, `keep` under K19** (a thermal bath carries none of the narrow peak: the kept level is memory beyond energy and S_z at both W). **2026-12-24 19:15: E097 done** (σz populations hold only a tenth, W = 0, to two fifths, W = 10, of the kept level; `keep` under K19). **2026-12-24 19:20: E099 done** (Theorist: exchange-coupled pairs near the cooling frequency hold the kept level; `prediction`). **2026-12-24 19:42: E098 and E100 done, both `keep` under K19** (the kept level is not held by single pairs at W = 0; at L = 17 the same bonds are marked at every cooling frequency; the Theorist's pair mechanism is refuted). Running: density matrix E101 (kept level against probe and cycle time), **2026-12-24 20:12: E101 done, `keep`** (all shares so far sit on a bump at window end = cycle length; off it the kept level is 0.4 at W = 0 from L = 12 to 17). **2026-12-24 20:24: E104 done, `baseline`** (off the match the fall with size is halved, not gone). **2026-12-26 14:14: E105 `keep` and E107 `baseline` logged** (run 12-24). Running: dynamite E108 (bond energies against cooling frequency, asked by the human). Dynamite E107 (the echo at L = 17 seen in the probe curves). E106 (Theorist) done 20:18. **2026-12-24 19:51: E103 done, `keep`** (the L = 17 shares do not depend on the probe window beyond 0.07). E102 (Theorist) done. Notebooks E081 to E087 done; The other two arms wait for the human's decision on the next cluster run; Theorist idle after E074 (2026-12-18 17:59: final proposal for the next cluster run, with the human); Theorist idle after E069 (2026-12-18 17:22: the sign explained, a number from the couplings orders the seeds, the chain respecified for the click record). **2026-12-18 17:27: E073 done** (the click-record chain needs no code change; about 3 600 core-hours). Dynamite idle. **2026-12-18 17:09: E066 done, `keep` K18** (L = 17: cycle 2 takes 0.78 of cycle 1 at both W). **2026-12-18 17:15: E070 done, `keep` under K17** (L = 17: the first reset already separates W = 10 from W = 0 in 10 of 10 seeds). **2026-12-18 18:05: E075 done** (the snapshot run needs no code change, costs about 3 300 core-hours, and cannot read W = 0 as specified). Dynamite idle. Waiting for the human: the order and content of the next tier B run (chain of 10
cycles with per-trajectory outcome bits, lifetime run, four-seed test of E056); the per-trajectory chain
at L = 17.
For reading: `AR Home` and one page per agent under `Agents/`.

Target question (Obsidian, proposed 2026-12-07, not confirmed): does resetting one resonant spin cool the bath,
or only the narrow slice of it that is resonant with that spin?

## Priority: tier B first

Set by the human on 2026-12-16: "F3 of dynamite moves up the priority queue. Tier B tasks of dynamite always
take longer, so they need to be run first."

Added by the human on 2026-12-16 after a window crashed: "the window crashed because too much tasks running.
let numerics dynamite go through all cluster submissions first." So the dynamite arm gets no tier A task until
every submission step of the sweep is on the cluster (rule in `program.md`, "Submissions before anything
else").

Submission steps of the sweep (`plan.md`), in order:

| Step | What | State on 2026-12-18 14:20 (reported by the dynamite arm) |
|---|---|---|
| F5 | Validation of the autocorrelation-from-state path, array 2979575 | **passed**: 5 of 5 pairs, max \|dC\| = 7.4e-11 against the December C1 run |
| F6 | Blocks A + E, 26 configs, controller 2979810 (`multisweep_ctl`) | **done 2026-12-17 00:05**: 26 of 26 configs, 0 failed pairs |
| F6 | Verify 12 000 + 1 000 states, download (purge) | **done**: 13 000 files, 26 GB, local copy checksum-verified, 0 differ |
| F7 | D1 (6 arrays, 3000 tasks) | **done**: 3000 of 3000, downloaded, 0 differ |
| F7 | Blocks B + C (144 probe configs, K = 13), controller 3073535 | **done 2026-12-18 09:55**: 144 of 144 configs, 0 failed; the two transient pair failures (r313_i24, r313_i34) were rerun, folders 500 of 500 |
| F8 | Block D2 (18 arrays, 9000 tasks) | **done**: 9000 of 9000, all 18 folders 500 of 500 (reported 2026-12-18 14:20). The two node-fault tasks were rerun as 3480242_271 and 3480243_379, exit 0, clean error files. Approved by the human in the dynamite session on 2026-12-18 (the arm's statement, recorded in `plan.md` under F8); F9 and F10 are covered by the human's approval of F4 to F10 of 2026-12-16 in that session |
| F9 | Download, checksums, processing | **done** (reported 2026-12-18 14:53; `plan.md` commit 7ec7f87): 195 folders local (2.4 GB new), `rsync -c` finds 0 differing files, counts match the cluster; 194 averaged files in `processed_results/`, 10 realizations × 50 initial states each, 0 errors; four rows added to BENCHMARKS.md, about 51 500 core-hours in all. The probes had 4 failed tasks, not 2 (two died at start-up without a `PAIR FAILED` line); all were rerun by `chunk_sweep.sh`, folders 500 of 500. No result opened yet |
| F10 | Analysis, in a notebook (`notebooks/analysis/MBC_reset/freq_sweep.ipynb`, the human's request) | **done** 2026-12-18 15:37 (`plan.md` commit 1f80f10): six predictions counted, each against a table committed first; steps g and h done. The notebook is not committed |

State from the dynamite arm, 17:35: context survived the crash (summary plus files); order accepted; one
watcher polls every 5 min for the end of F5, the end of the controller, or a failed pair; the state download
is one rsync to a new local folder, started when the block A + E states are verified, with nothing else
running locally. Nothing waits for the human. The arm will report its first look at D1 before it submits D2
(F8). A new SSH login will be needed if the master session expires.

**Blindness of the sweep comparison.** The dispatcher's mistake: this file and `results.tsv` carried a one-line
summary of the E011 predictions, and the dynamite arm read it at 17:30 on 2026-12-16, before any block A
result was opened. The arm is therefore **not blind to three items**: the predicted positions for r314, the
seeds predicted to have no hole near ω_c, and the predicted diagonal over off-diagonal ratio. It fixed its
F10 hole statistic in `plan.md` (commit 122e3bc) with the E005 windows, which were written before it read
the summary, and disclosed this there. The summaries are now removed from both files (they remain in the git
history). Everything else in E011 is still blind for the arm. Added 2026-12-17: for E026 the arm read
`reports/E010_theorist.md`, which shows the E011 hole positions at 4.0 MHz (not those at 3.0 or 5.0); the arm
disclosed it in its report. Added later the same day: the Theorist's prediction for the r318
edge at 3.0 and 5.0 MHz is in `reports/C3_band_theorist.md` (E033). That file is closed to the dynamite arm
until its own scan for the edge in the D1 spectra is on file.

F9 (download, process) and F10 (analysis) are not submissions; tier A for the dynamite arm may start again
once F7 is on the cluster and the human has decided on F8, or earlier if the human says so.

| Order | What | Who | State |
|---|---|---|---|
| 1 | **Frequency sweep, steps F4 to F10** | dynamite | **On the cluster since 2026-12-16.** F4 to F6 done; states of blocks A + E and the D1 results are local and verified. F7 probes done (144 of 144, 2026-12-18 09:55). F8: D2 done, 9000 of 9000 (2026-12-18). Next: F9 (download, process), F10 (analysis, with the checks added after the D1 first look, `plan.md` commit d2e3817). |
| 3 | Prediction file for the sweep (rank 3), on file before block A is submitted in F6 | Theorist | **Done, E011, committed before block A.** `reports/E011_theorist.md` |
| 4 | Tier A, in the time left | all | see below |

## In flight

| id | Agent | Sent | Task | State |
|---|---|---|---|---|
| E109 | dynamite | 2026-12-26 14:38 | **Tier B, asked by the human 2026-12-26 14:38:** hole relaxation with a fine wait grid at L = 17: 11 waits on a log scale including the existing 0, 100, 200 μs (largest 200 μs), the current probe grids ω_d, all three cooling frequencies, W = 0, 5, 10, no spectra (no autocorrelation). **Changed by the human 14:43:** probe grid cut to three points per cooling frequency, ω_c and ω_c ± δ with δ on the existing grid; the human left δ to the dispatcher, who chose δ = 0.0375 MHz (432 probe configs, 216,000 pairs). **Second change by the human:** no baseline of any kind; the analysis is the fitted cooling ratio, computed directly at each wait and probe frequency. The arm drafts the plan in `plan.md`; **the human approves in the arm's window; the dispatcher starts nothing** | plan R1 to R8 written with the human's four choices (plan.md, b94219d); **plan approved by the human in the arm's window; R1 (configs) done 15:31, commit 58f0504: 72 wait + 432 probe configs in `sim_configs/hole_relax_fine/`; R2 (local L = 9 test) done, all checks pass by the arm's report (15:38: energies constant to 3e-9 during the wait, same reset outcome at every wait, probe start reproduced from the waited state to 3e-15); R3 (504 dry runs) done 15:45, commit af255f2: waits 72 configs × 125 tasks at 120 min, probes 432 configs × 100 tasks at 360 min (5 pairs per task; measured pair max 52 min); R4 done 15:48, commit e22da87 (code pushed and pulled on the cluster; the 9 cycle-1 state sets complete there, purge about 2027-03-08; no name collisions; queue empty; `yao` partition checked at the human's request, not in the configs yet, the human decides); **R5 done 17:58 (arm's commit 5c3be31, 18:05): the 72 wait arrays submitted 15:52 to 15:53 (job ids 5505496 to 5505679) after the human had `yao` added to the partitions of all 504 configs (1f3a70f); at 15:57 1,922 of 36,000 pairs done, 0 failures; at 16:41 25,541 of 36,000 wait pairs done, one task rerun off a bad node (holy8a28612); **R6 approved by the human in the arm's window at 16:30: 8 probe controllers submitted 16:34 (one per wait, at most 12 configs each, ids 5520024 to 5520033, commit 61a18ca), held behind their wait arrays**; all 36,000 wait pairs complete by 17:58, result files downloaded and checked by the arm (bath and NV energy drift at most 1.7e-9, at t_w = 50 μs; each wait starts exactly at the t_w = 100 μs starting point); the waited states stay on the cluster (72 folders, 500 states each); wait cost per pair, median: 0.20 min at 0.391 μs, 5.7 min at 50 μs (BENCHMARKS.md); **R6 running: at 18:07 1,144 of 216,000 probe pairs done, about 900 tasks running, 0 failures; the arm's rough wall time is 3 days** (status written 18:09)** |

Done so far:

| id | Agent | Outcome |
|---|---|---|
| E001 | Theorist | Predictions on file for E003 (a), the off-resonance echo (b) and where the cold sits (c). `reports/E001_theorist.md` |
| E002 | dynamite | `keep` → K1: at W = 10 the wing ratio ranks with the nearest NV–P1 coupling, not with η |
| E005 | dynamite | Dip at −4.0 MHz against its local baseline with a flank-aware error: a localized hole in 2 of 10 seeds (r309, r310), `keep`; N1 in `findings.md`. N5 figure done. **Left over:** figures for N6 and I5 (old data to be found through notebooks, put off while on battery); N5 part (ii), the July GPU data not located |
| E026 | dynamite | E010 repeated with the E005 statistic: no localized hole at any displaced position, r314's success in E010 does not hold; `keep`, under C3 in `findings.md`. The dispatcher reads an edge at the predicted 7.35 MHz in r318 |
| E028 | dynamite | (1) Edge at the predicted splitting in r318 (z 4.1 and 6.4 at W = 5, 10, above 62 controls), none in r311 and r314; one seed, picked by eye, `discard` as a test, kept as an observation under C3; real test in D1 at F10. (2) Code path: the t = T point of a chained cycle is measured before the reset (`baseline`); the spread jump of I4 is not a measurement-order artefact |
| E029 | dynamite | The echo at L = 17 by reset outcome: +X positive, −X negative, both seeds, both blocks, cycles 2 and 3; mean over outcomes zero within 1 kHz. `keep`, K8 in `findings.md`. Explains I4. Post hoc: memory of the reset two periods back |
| E027 | Theorist | Uniform cooling does not give the broad tilt (too small by 4 to 26 at W = 5, 10); per seed at W = 10 five seeds carry a feature that follows ω_c and four a broad tilt. Not blind, so not a `keep`; C6 in `findings.md`. Corrects the dispatcher's first-look reading |
| E033 | Theorist | Prediction on file for the r318 edge at 3.0 and 5.0 MHz (`reports/C3_band_theorist.md`, contents withheld here); and: the coupling model does not give a depleted band below an edge, only the position |
| E030 | dynamite | Unread, the L = 17 echo cancels to below 1 % of its split after one reset (`keep`, under K8); after two resets r313 keeps −2.1 ± 0.6 kHz, r312 nothing within ±0.17, so growth with the number of resets rests on one seed |
| E032 | Theorist | Prediction on file for the echo per outcome history in chains of 4 and 5 cycles at L = 17 (`reports/E032_theorist.md`, contents withheld here). Its clause on the unread echo after two resets is already met by E030 |
| E035 | Theorist | Obsidian `Questions.md` brought up to 2026-12-17 (16 dated entries). Its proposal of 2026-12-16 stands with two changes, listed under "Needs the human now" |
| E036 | Theorist | Spec and prediction for the hole-lifetime run on file (`reports/E036_theorist.md`): NV decoupled during the wait, F = X(t_w)/X(0), W = 0 as the control, L = 17 (and 19 for the floor) because below about one level per burn window nothing can refill |
| E031 | dynamite | `discard` as a test, with a post hoc observation: the pre-registered cut (k × bootstrap error) gives 1 / 0 / 1 seeds and decides nothing, since the null is heavy-tailed over a floor of about 0.015 MHz⁻¹. Post hoc, at W = 10 the Theorist's five seeds (309, 310, 312, 315, 317) lie above every null value at all three cooling frequencies; four of them at W = 5; at W = 0 only r309 is narrow. C6 stays a claim. Blind count on D2 with the rule fixed now: E038 |
| E038 | dynamite | `prediction` on file before any D2 result exists locally (b3b8182): the E031 floor rule, fixed, for the six new cooling frequencies; null windows 1.5, 2.5, 5.5, 7.0 MHz; a seed follows ω_c if it passes in at least half of its measurable windows. Predicts the same five seeds at W = 10 and none of the others; fewer than 4 of the five, or 2 of the others, makes C6's groups wrong. At 1.0 MHz at most 1 of the five should pass. Counted at F10 |
| E034 | dynamite | `crash`: the `cool_cycle` chains hold only init-averaged curves, so there is no outcome history to sort; the dispatcher had not checked. E032 stays untested at cycles 4 and 5. Side result, under N6: with the reused reset draw the mixed outcome histories do not exist at all (0 of 500), because the probability of + steps towards the last outcome by far more than its spread; the chains from cycle 3 on are a mixture of two locked histories with wrong weights |
| E039 | dynamite | `baseline`: the outcome rebuild is exact (0 mislabelled of 2000; code lines checked); the low + counts were one unlucky set of 500 random numbers shared by both seeds. N6 has its figure. A small-L per-trajectory chain with fresh draws needs config only but costs 1.7 h (L = 9) to 7.5 h (L = 11) in one process: not tier A; configs in `sim_configs/local_e039/`, not run |
| E041 | dynamite | `discard` of the dispatcher's prediction, and a revision of N3: fit-free, the probe resonance is in the tail rate and not in the plateau, but its contrast is 1.35 to 1.57 at W = 10, not 4.5 to 10 (that size came from a fit without a plateau). r318 joins the five seeds; a peak of 1.24 exists at W = 0 in three seeds. Tail-only N2: the on-resonance ratio is 2.0 / 1.6 / 1.6 at W = 0 / 5 / 10, and what changes with W is that the wings fall to 1 |
| E040 | Theorist | `prediction` on file for the exact L = 7 test of the echo against the outcome history (30 histories up to four resets, eight wrong-if lines). Contents only in `reports/E040_theorist.md`, closed to both numerics arms until the density-matrix table exists (E042, behind "continue E025") |
| E044 | dynamite | `keep` → K9: after one cycle the probe tail asymmetry is broad at W = 0 (1.55 to 2.26 from 1 to 8 MHz) and confined to the cooling frequency at W = 10 (1.80 at 4.0 MHz, 1.12 to 1.19 elsewhere), 150 realizations; the dispatcher's prediction was on file first. The on-resonance value does not grow with W; the background falls |
| E045 | dynamite | Two entries. `keep` (K1 extended): fit-free and on 150 realizations the off-resonance probe asymmetry ranks with the nearest NV–P1 coupling, ρ = +0.65 at W = 10 and +0.47 at W = 5; prediction on file first. `discard`: the dispatcher's prediction that the peak at 4.0 MHz falls with the tilt fails at every W; the peak contrast at W = 10 is 1.47 (quartiles 1.36 to 1.62) whatever the couplings. That is in tension with C6's two groups |
| I5 figure | dynamite | `baseline`: figure for I5 made from 200 seeds at W = 0. The bond correlation over its thermal value rises smoothly with the isolation η, with no threshold at 2 to 3; isolated bonds hold 8 to 60 times the thermal value, not less. The threshold wording of I5 is not supported; it stays a working hypothesis |
| E043 | Theorist | Post hoc: **C2 withdrawn** (fit-free, the golden rule from each seed's bare spectrum gives the on-resonance tail ratio at W = 10 to 4 % in the median; the factor 3.7 was the fit), **C5 weakened** (no threshold; the frozen field removes the broad part, it does not make the peak), **N4 holds for the tilted seeds only**, **C6 reworded** (two groups by where the slice sits in the bare spectrum, not seeds with and without a slice). One blind part: its expected probe width per W for the weak-tilt seeds; checked against E044 by the dispatcher, it holds (under K9). To be reproduced by the dynamite arm: E048 |
| E047 | dynamite | `discard` for the Theorist's call on its own checks S2 and S3 (on file since E006): the plateau ratio has no peak at the cooling frequency (median difference 0.0002 in 150 realizations), which rules out early exchange with a cooled bath as the main cause of c₋/c₊ ≠ 1; 3.5 MHz lies above 4.5 MHz as the other reading wants, but a static tilt gives that too. S2 undecided with 20 points. I5 reworded by its owner |
| E048 | dynamite | `baseline`: the Theorist's E043 reproduced with the arm's own script. K9 in its cleanest form (32 weakly tilted realizations): background 1.30 to 1.50 at W = 0, 1.12 to 1.20 at W = 5, 1.03 to 1.10 at W = 10, each with a peak at 4.0 MHz (1.65, 1.45, 1.56). Golden rule fit-free: tail ratio over spectral ratio on resonance 1.34 / 1.06 / 1.04. N4 restricted by its owner to the tilted seeds. Post hoc; the blind version is E049 at F10 |
| E050 | dynamite | `baseline`: N5 (ii) has its evidence. CPU and GPU agree on the init-averaged NV energy of the probe run to 5e-11 over the full 200 μs, for both probes. Nothing further is queued for the arm tonight; it keeps the sweep watcher |
| E049 | Theorist | `prediction` on file for the probe blocks B and C of the sweep (cooling at 3.0 and 5.0 MHz): the fit-free tail ratio per seed, W and probe frequency from the D1 spectra, with wrong-if lines. Contents only in `reports/E049_theorist.md`, closed to the dynamite arm until its table is on file at F10. No probe file of those blocks exists locally (0 files in 144 folders, counted by the dispatcher) |
| E051 | Theorist | Headline note for the human, in `reports/E051_theorist.md` and at the top of Obsidian `Questions.md`: eight sentences tied to finding ids. Core: every NV marks the slice at the cooling frequency; disorder removes what is around it (K9, `keep`); this is not a colder bath; the peak is the bath's own field spectrum (post hoc, E049 on file); the echo exists only per outcome. Its ranking of the next run changed: first a bias-free chain of about 10 cycles with a probe at and away from the cooling frequency, then the lifetime run with four changes to its spec (E036). Six open contradictions listed |
| E052 | dynamite | `keep` (K9 extended): the probe asymmetry is there when the probe starts (early window 1.26 to 1.37 at W = 0, 1.10 to 1.19 at W = 5, 1.03 to 1.05 at W = 10, away from resonance); at W = 0 it also grows during the probe (late window 1.35 to 1.78), as the Theorist predicted; at W = 10 on resonance the late window is larger too (1.75 against 1.43), which the Theorist's prediction did not have. Both predictions were on file first |
| E053 | dynamite | `baseline` at W ≤ 1, and the dispatcher's prediction for W = 10 stays on file for F10: the pairwise data at W = 5 and 10 are block E of the sweep, blind until F10, and the arm did not open them. At W = 0 the bath's energy change is spread over the bonds (the two nearest P1s carry 20 %, rank correlation with the weight +0.32); read as a local temperature the near bonds give 1.18 against 1.3 to 1.5 in the probe, so the broad change at W = 0 is not paid for by energy even locally |
| E025 | density matrix | `keep` → K10: at L = 7 the echo at t = T is there at every drive (3, 4, 5, 8 MHz), negative in 15 of 15 seeds, at T, oscillating at the tilt frequency and not at the drive; from 4 to 8 MHz it grows in the strongly coupled seeds and halves in the weak ones, Q = 3.26 (95 % 1.94 to 5.69), which is the tilt picture and excludes "nearest P1 alone". Both predictions (E001 b, E018) were on file since 12-16. The size per seed at 8 MHz is not given by the tilt model |
| E042 | density matrix | `keep` → K11 (E042a): at L = 7 the echo at t = T follows the whole outcome history, from −780 kHz after four − to +789 kHz after four + in seed 311; the recorded echo is the Born mean of these to rounding; the probability of + at the next reset rises with every +. `discard` (E042b) for the Theorist's "the order does not matter": 121 of 170 same-class pairs differ by more than 3 errors and the later outcome counts more. Seven of the eight wrong-if lines of E040 hold |
| E054 | Theorist | `discard` (E054a) for its rule that gives the weight kept per reset from the couplings: the wrong-if lines hold for 314 to 321 but it is no better than one number for all seeds (rms 0.13 against 0.12). Kept from it, under K11: W = 0 forgets more than W = 10 in 12 of 13 seeds, predicted blind for 8. `prediction` (E054b) on file: the loss is per reset, not per time; idle periods between two resolved resets leave the older weight unchanged. Test sent as E055 |
| E038 | dynamite | `keep` → K12 (E038a): on D2 the pre-registered count gives the same five seeds at W = 10 (309, 310, 312, 315, 317) at all six new cooling frequencies and nothing in the other five; four at W = 5, one at W = 0. `discard` (E038b): the five were predicted to lose the feature at 1.0 and 2.0 MHz where the NV is tilted; all five keep it, so E027's tilt explanation of the two groups is wrong by the note's own line |
| E053b | dynamite | `discard` of the dispatcher's prediction for W = 10 (logged as E053c): the bonds of the two P1 nearest the NV carry 0.13 [−0.06, 0.43] of the bath's energy change, not at least half, and the rank correlation with the bond's weight is +0.10, not +0.5. The broad change is not local cooling of the bonds next to the NV at any W; the bath gives up −1.03 / −0.54 / −0.20 MHz at W = 0 / 5 / 10 |
| E024-scan | density matrix | `keep`, under K7: with the 99 earlier resets at T′ = T + δ, the echo read at T is gone after a fraction of a μs of mismatch and stays at zero to 40 μs; read at T′ it stays at 0.87 to 0.89 of full size. The loss curve is the time profile of the echo. E024's structural lines hold; three of its targets (depth of the swing, frequency, width) are missed, logged `discard`. Seed 318 does not follow. W = 0 not run |
| E049 | dynamite, against the Theorist | `keep` → K13 (E049a): cooled at 3.0 and 5.0 MHz the probe peak sits at the cooling frequency with the same width as at 4.0, and at W = 5 and 10 the tail ratio on resonance equals the ratio of the bare spectra at ±ω_c (1.05 and 1.07 of it at W = 10; predicted 1.04). The tilted seeds 311 and 314 show the probe peak without a spectral one. `discard` (E049b): the predicted plateau height at 3.0 MHz is 0.10 to 0.15 too low in four of the weak five |
| E055 | density matrix | `discard` as a test: the rule fixed beforehand (the dispatcher's) used the ratio of the older to the newer weight, and the newer weight read at t = T vanishes when the second reset closes a longer cycle. After the fact, the older weight alone: idle periods do not lower it (median 1.18 at W = 10, 1.03 at W = 0 after two idle periods; 0.94 and 0.93 with a reset in each), idle above resets in 11 and 7 of 13 seeds, below in none. Direction of the Theorist's E054; repeat on new seeds sent as E057 |
| E056 | Theorist | `discard` (E056a) for its own check of a coupling-only sorter of the K12 seeds: the share F of bath configurations with almost no field on the NV separates the five (0.25 to 0.42) from the others (at most 0.024), but the line shape it implies is not in the null windows. The full tilt average confirms that the mean tilt cannot sort them. `prediction` (E056b) on file: band-summed on − off in 311 and 314 (test A, sent as E058); four new seeds (test B, tier B) |
| E033 | dynamite, against the Theorist | `keep` → K14 (E033a): at W = 10 the step in the bare spectrum of r314 and r318 sits at the NV's dressed splitting and moves with the cooling frequency (r314: −4.30, −5.10, −5.95 against 4.41, 5.14, 5.95, z 8 to 10). `discard` (E033b): r311 has no such edge. At W = 5 and 0 the step in r318 does not move |
| E057 | density matrix, against the dispatcher | `keep` at W = 10 (E057a), under K11: on 13 new seeds, with the rule fixed first, idle periods between two resolved resets leave the older outcome's weight at 1.12 (two periods) and 1.04 (nine), a reset in each period lowers it to 0.92 and 0.85; idle above resets in 8 of 13 by more than 3 errors, below in none. `discard` at W = 0 (E057b): the medians hold, the counts fail (5 above, 2 below). A dip after exactly one idle period in 7 of 13 seeds is not explained |
| E011, E013 | dynamite, against the Theorist | `keep` for the lines that hold (E013a), under K12: by the hole statistic the five weak seeds carry a hole at ω_c when cooled at 3.0 and 5.0 MHz (6 and 5 dips of 10, 10 and 9 positive) and none at the frequency not cooled; the probe peak sits at zero offset in every weak seed. In r314 at W = 10 the hole is at the shifted positions (3.71 and 5.47), which the Theorist had bet against. `discard` (E013b): W = 5 depth is 0.42 to 0.45 of W = 10, not within 30 %; the peak is not Fourier-limited; the plateau table; contrast against ω_c |
| E058 | dynamite, against the Theorist | `baseline`: the band-summed on − off difference in the tilted seeds 311 and 314 at W = 10 is positive in 8 of 8 bands, as E056 test A predicted, but only 2 of 8 stand above the null bands; 313 and 316 are zero as predicted. Holds by sign only, and the same signs appear at W = 0 and 5. The off runs at 3.0 and 5.0 bias two of the four bands |
| F10 steps g, h | dynamite | `baseline`, not blind (E011 was open). g, under K9: cooled and probed at the same frequency the tail ratio is 1.4 to 2.3 at every frequency from 1 to 8 MHz; off the cooled frequency it is 1.03 to 1.14 at W = 10 and as large as on it at W = 0. h, under K3: with the onsite term the bath gives up −1.04, −1.04, −0.48 MHz at W = 0, 5, 10; the Ising term carries it at W = 0, the onsite term at W = 10; the same three bonds carry two thirds of the bond part at every W. This corrects the dispatcher's reading of E053b. Failed lines of E011 items 3 and 4 logged `discard` (E011c). **F10 is complete; the notebook is `notebooks/analysis/MBC_reset/freq_sweep.ipynb`, not committed** |
| E060 | Theorist | `prediction` on file and a note for the human, `reports/E060_theorist.md` (headline box also at the top of Obsidian `Questions.md`): ten sentences tied to finding ids, four sentences of E051 withdrawn, eleven open contradictions, and one ranked proposal for the next cluster run. First: a chain of ten cycles with independent reset draws and the outcome bit of every reset, in two stages. Second: the lifetime run, held until E037. Dropped: the four-seed test. Wrong-if lines for the chain are on file |
| E037 | density matrix | `keep` K15, with five E036 lines `discard`: the slice burned by one cycle is not population at L = 7 to 14 (median share 0.06 at W = 0 below one level per window, 0.3 to 0.5 at L = 11 to 14, same at both W); the rest is coherence between far-apart bath levels and is gone within 20 μs with the NV decoupled. Neither outcome E036 named for the lifetime run occurred. 53 min, over the tier A limit |
| E062 | Theorist | `prediction` on file, `reports/E062_theorist.md`: all three readings of E036 fail as written; the lifetime run is withdrawn as a waiting run (with the NV decoupled only dephasing can happen, and what is left after 20 μs is below the error at 50 states). In its place a snapshot at L = 17 with four wrong-if lines (tier B, about 1 500 core-hours by its estimate). A test with wrong-if lines for the cause of the far coherences (E063). Two sentences of the headline note changed |
| E061 | density matrix | `keep` K16, the dispatcher's prediction `discard`: in the exact chain at L = 12 the energy given up per cycle falls the same way at W = 0 and W = 10 over ten cycles (r10 0.27 to 0.40 at both; W = 0 larger in 4, 5, 3 of 10 seeds). At 100 cycles W = 0 gives less, carried by three seeds that stop while their NV still depolarises. The 200 μs control does not stand apart. 17 min |
| E063 | density matrix | `keep`, added under K15; one guess of the Theorist `discard`: scaled down, the far coherences vanish and the burned slice becomes population (far share 0.52 to 0.62 at the real coupling, below 0.05 at 1/32; population share 0.94 to 1.03 there). So the far coherences need the strong NV–P1 coupling. By the rule fixed in advance only one cell of four is valid (W = 10, T = 20 μs); the other three show the same fall. 5 min |
| E064 | Theorist | `prediction` on file, `reports/E064_theorist.md`: a law with no parameter (independent saturated lines) reproduces the L = 12 chain at W = 10; the energy lines of E060 for the ten-cycle chain are withdrawn and replaced; the Theorist no longer asks for the ten-cycle chain unconditionally and names a check on existing L = 17 data first (E066). The click record alone does not carry the run. A test for the stopped W = 0 seeds (E067). All after seeing the numbers |
| E065 | density matrix | `keep` K17; one line of the dispatcher and one of the Theorist `discard`: in the exact reset chain at L = 12 a + outcome is followed by more + outcomes in every seed, both W, both cycle lengths (C(1; 10) median 0.087 at W = 10, 0.042 at W = 0). After the fact: larger at W = 10 in 10 of 10 seeds and longer lived (0.76 against 0.45 over four lags). About 2 000 pairs of outcomes per seed would show it at W = 10. 7 min |
| E066 | dynamite | `keep` K18, the dispatcher's prediction `discard`: at L = 17 the second cooling cycle takes 0.78 of the bath energy of the first at W = 0 and at W = 10 alike (paired difference −0.010 ± 0.016; seeds 0.57 to 0.88). Close to the independent-line value 0.75, far from a refilling bath. Nearest to the Theorist's branch "do not run the ten-cycle chain for the energy record". New caveat: all seeds and runs share the same 50 reset draws. After the fact: at W = 0 the ratio falls with the cooling frequency, at W = 10 it is flat. 30 s |
| E068 | density matrix | `keep`, added under K17; all three lines of the dispatcher's prediction hold on new seeds 324 to 336: the click correlation is larger at W = 10 than at W = 0 in 11 of 13 seeds, longer lived in 13 of 13, positive in 13 of 13. With the old seeds: 21, 23, 23 of 23. W = 5 lies between. 8 min |
| E070 | dynamite | `keep`, added under K17; one line of the dispatcher `discard`, and the dispatcher's pooled estimator found unsound by the arm: at L = 17 the probability of + after the second cycle is higher after a + at the first reset, in 10 of 10 seeds at W = 10 (median +0.036), 10 of 10 at W = 5, 7 of 10 at W = 0 (median +0.004); larger at W = 10 than at W = 0 in 10 of 10 seeds and at every cooling frequency. In 312 the correlation halves at lag 2, in 313 it stays. 25 s |
| E069 | Theorist | `keep` for one line, two lines `discard`, new lines `prediction`; added under K17: the positive sign is the spread of the probability of + over the P1 configurations; a number from the couplings alone orders the click correlation at W = 10 on the new seeds with rank correlation +0.87 (recomputed by the dispatcher). Its two lines for W = 0 fail. The ten-cycle chain is respecified for the click record, at about a third of the earlier cost, and put back first by the Theorist |
| E073 | dynamite | `baseline` (information for the human, no prediction): the click-record chain of E069 can run on the code as it stands. Records per trajectory and cycle exist in default or chunk mode (not in batch mode); independent draws from the config alone (`reset_seed_policy: per_trajectory` with a distinct `cycle_index` per cycle); chaining with `scripts/cycle_chain.sh`, 120 configs, about 23 GB of states. Cost: 1.2 million steps, about 3 600 core-hours (ceiling 8 300), 30 to 40 hours of wall time for ten cycles; GPU not usable today. Local test at L = 9, three cycles, passes. `reports/E073_dynamite.md` |
| E071 | density matrix | `keep`, added under K17; the three lines of the dispatcher's prediction hold by the letter, the second by 0.006: the persistence of the click correlation falls with size at both W (median 0.64 to 0.45 at W = 0, 0.86 to 0.69 at W = 10, L = 8 to 13) and the difference stays near 0.25. Larger at W = 10 in 10 of 10 seeds at L = 8, 10, 12 and 5 of 6 at L = 13. The persistence at W = 10 is not size-independent. 18 min |
| E072 | density matrix | `keep`, added under K17; two lines of the Theorist `discard`: the part of the click correlation fixed by the conservation of the P1's total S_z is at most 4 % and flat; the persistence sits within the sectors and is larger at W = 10 in 10 of 10 seeds (0.76 against 0.44). The growth of S(m) does not separate W (2 of 10) and is dropped as a statistic. 20 min |
| E074 | Theorist | `prediction` on file, `reports/E074_theorist.md` (one page plus six lines): the final form of the click-record chain for the human. Seeds 313, 316, 311, 318, 312, 309 (309 in place of 315); W = 0 and 10; 4.0 MHz; ten cycles; 100 trajectories; about 3 600 core-hours. S(m) dropped. Lines for L = 17 on the persistence P = K(4)/K(1), and the meaning of "the difference does not survive at L = 17" fixed in advance |
| E067 | density matrix | `discard` for the Theorist's line, added under K16: the three stopped W = 0 chains give three answers when the drive is moved. 311 gives again at 6 to 8 MHz (a tenth of its first cycle), 314 a little and then takes, 316 is dark. All stay 3.5 to 7 times below the controls. The null at 4 MHz holds. 6 min |
| E075 | dynamite | `baseline` (information for the human, no prediction): the snapshot run of E062 can be made from the config alone (`hamiltonian.type: P1_only`, one config per seed block, no chaining, states at 4.0 MHz on disk), but it costs about 3 300 core-hours, twice the Theorist's figure, and **as specified it is worthless at W = 0**: the error of the ratio there is 0.28 to 0.34 against the Theorist's own limit of 0.2. At W = 5 and 10 the error is 0.06 to 0.08. `reports/E075_dynamite.md` |
| E076 | density matrix | `keep`, added under K17; all three lines of the dispatcher's prediction hold: at L = 13 on all ten seeds the persistence is 0.34 at W = 0 and 0.68 at W = 10, larger at W = 10 in 9 of 10. With ten seeds the gap grows with size (0.22, 0.27, 0.32, 0.34 at L = 8, 10, 12, 13); the flat gap of E071 was a property of its six seeds. Both W keep falling. L = 14 timed, not run. 12 min |
| E077 | density matrix | `keep`, added under K17; all lines of the dispatcher's prediction hold, two narrowly. L = 14, seeds 312 and 313: P = 0.19 and 0.57 at W = 0, 0.62 and 0.74 at W = 10. All four fell from L = 13, W = 10 by more than W = 0; the gaps shrink by 0.03 and 0.01. No plateau. Two seeds, not typical ones. 14 min |
| E078 | density matrix | `keep`, added under K17; all three lines of the dispatcher's prediction hold. L = 14 on six seeds: median P at W = 10 is 0.63 (0.69 at L = 13), every seed falls, no plateau. On the same five usable seeds the gap is 0.32 at L = 13 and 0.31 at L = 14: flat, not closed. 314 at W = 0 loses its click correlation (0.002). Exact sizes end here: L = 15 does not fit tier A. 24 min |
| E079 | density matrix | `keep`, added under K17; all three lines of the dispatcher's prediction hold. Lag-2 over lag-1 click correlation at the first reset, W = 10: 313 is 0.96 at L = 14 against dynamite's 0.95 ± 0.03 at L = 17; 312 falls 0.83, 0.78, 0.68 from L = 12 and a straight line gives 0.64 at L = 17 against 0.57 ± 0.03. Direction right, straight line too high. Amplitudes at L = 14 are 20 to 50 % above L = 17. 12 min |
| E080 | Theorist | `baseline` (no figure), added under K17; one line `discard` (Q10 across the step). The density-matrix arm's guess holds: in 313 the 12th P1 carries 10.8 MHz and enters at L = 13. Same check: 316's dominant P1 enters at L = 16 and 318's at L = 17, so no exact size has them. Line L1 of the proposal lowered (313: at least 0.65, wrong below 0.5). Script rerun by the dispatcher, identical. 10 min |
| E081 | dynamite | `baseline` (a notebook for the human, no test). `notebooks/analysis/master_data_analysis/01_cooling_ratio_and_spectral_hole.ipynb` with `mda.py`, commit 9d29481; 16 figures, all drawn by code in the notebook; the dispatcher looked at 7. A ratio-against-probe curve exists only for cooling at 3, 4, 5 MHz; the other six cooling frequencies are single on-resonance points. Per-realization fits unusable in 313 and 316. Fix list sent (unreadable log ticks in the per-realization figures, a legend over data). 95 s |
| E082 | dynamite | `baseline` (a notebook for the human, no test). `notebooks/analysis/master_data_analysis/02_bond_strength_and_bond_energy.ipynb`, commit d1f4794; 11 figures drawn by code; the dispatcher looked at 3. One figure per realization: bond strength, then the bond value at 200 μs for W = 0, 5, 10 on one colour scale. Bond energies exist only for cooling at 4.0 MHz. In 313 the NV–P1 12 bond carries nearly all of it at every W, the spin E080 named. 5 s |
| E083 | dynamite | `baseline` (a notebook for the human, no test). `notebooks/analysis/master_data_analysis/03_cooling_ratio_fit_quality.ipynb`, commit 65e5afc; 15 grids of raw ±X curves with the fit line (rows: disorder average, then r309 to 318; columns: probe frequencies), a count of fits by quality, the worst 25, and the fit-free tail ratio in a separate last section. The dispatcher looked at 2 figures. Of 2 519 per-realization fits, 495 are unusable (313, 316, part of 318) and 391 more have T below the 2 μs step; at W = 10 the weakly coupled seeds give T of 10³ to 10⁵ μs on a 200 μs window. Fitted ratio 0.5 to 33 where the tail ratio is 1.1 to 2. 48 s |
| E084 | dynamite | `baseline`. Fix pass on the three notebooks, commit dfc3565; all 12 items of the dispatcher's list done, all three rerun top to bottom (no error cell, none unexecuted; the dispatcher looked at 5 of the new figures). New count in notebook 03: 1 069 per-realization fits have T beyond the 200 μs window, 391 below the 2 μs step, 495 unusable; 754 of 1 243 per-realization ratios and 37 of 41 disorder-averaged points at W = 10 rest on such a fit |
| E085 | dynamite | `baseline`. Asked by the human: in notebook 02 the P1 nodes of the bond-strength column are filled with the onsite field (at `ONSITE_W_FOR_STRENGTH` = 10 MHz, same colour bar as the other columns). Commit 55c18e5; rerun, no error cell; the dispatcher looked at r309. The fields scale exactly with W (same draws per seed) |
| E086 | dynamite | `baseline`. Asked by the human: notebook 02 shows the bond strength with the nodes coloured by the onsite field at both W = 5 and W = 10. Two rows per realization aligned by W (top: bond strength; bottom: bond value at late time). Commit a45ac02; rerun, no error cell; the dispatcher looked at r309 |
| E087 | dynamite | `baseline`. Asked by the human: in notebook 01 the S₁/S₀ curves of the nine cooling frequencies are shifted vertically (0.3 in the disorder average, 0.6 per realization), each with its own dashed line at 1, minor ticks every 0.1, a scale bar, and marks at ∓ω_c. Commit 5ea3fb5; rerun, no error cell; the dispatcher looked at the averaged figure, r309 and r313. Seen in the shifted view, not tested: at W = 0 a notch near −4.2 MHz in every averaged curve with ω_c ≥ 3 that does not move with ω_c; in r309 at W = 5 and 10 a dip at −ω_c and a peak at +ω_c that follow ω_c from 1 to 3.5 MHz |
| E089 | Theorist | `prediction` on file (2026-12-22 10:58), `reports/E089_theorist.md`, for the hole-relaxation run E088 before any L = 17 data of it exists (only the arm's local L = 9 test is on disk; the Theorist states it opened no file of the run). Core: with the interaction off the run measures a share, not a lifetime. Narrow mark and probe peak fall to 0.25 to 0.6 of zero wait at W = 5 and 10 (wrong at 0.8 or more, or below 0.15); 100 and 200 μs do not differ (wrong if by more than 0.15 and 3 errors); the broad tilt and the off-resonance level stay; W = 0 narrow share not readable at 50 states |
| E088 | dynamite | `keep` → **K19**, with four lines of the Theorist's E089 `discard`. Hole relaxation at L = 17, the run the human asked for: with the NV detached the narrow probe peak at the cooling frequency keeps 0.40 to 0.48 (W = 0), 0.48 to 0.51 (W = 5), 0.59 to 0.61 (W = 10) of its height at 100 μs and loses 1 to 4 % more by 200 μs; the broad background does not move; in the spectrum the marks at ±ω_c and the broad tilt shrink within 100 μs at W = 5 and 10. The time of the loss is below 100 μs, not resolved. Whether the share kept depends on W has no error bar yet (E090). 408 configs, none failed |
| E090 | dynamite | `keep`, added under K19; the dispatcher's prediction held. Share of the narrow probe peak kept at 100 μs: 0.44 ± 0.09 (W = 0), 0.49 ± 0.06 (W = 5), 0.60 ± 0.05 (W = 10); W = 10 above W = 0 by 0.16 ± 0.07 (2.3 errors) and above W = 5 by 0.11 ± 0.04 (2.7); same sign in 14 of 15 defined seed cases; W = 0 and W = 5 not told apart. An indication, below three errors. 4 min |
| E091 | Theorist | `prediction` on file, `reports/E091_theorist.md`: its reading of E088. What survives the detached wait is what bath populations carry (background 0.98 to 1.00, probe peak 0.42 to 0.76, spectral mark 0.19 to 0.51, tilt 0.13 to 0.66). The tilt fell because it measures the flip-flop energy of the bonds next to the NV, not the bath energy. Predicts no W dependence of the time course; advises the exact code at L = 13 to 14 and the energies already recorded before any short-wait run; if run: probe on resonance, 4.0 MHz, W = 0 and 10, t_w = 3, 10, 30 μs, about 2 000 core-hours, no spectra |
| E093 | dynamite | `keep`, added under K19, with two of the Theorist's lines `discard`. At W = 10 the probe share is the same from seed to seed (0.67 to 0.88, sd 0.06) while the spectral share is not (0.14 to 0.76); nearer control windows lower the spectral share, they do not close the gap; over the 200 μs wait the flip-flop term regains 2 to 8 % of the cycle's deficit at W = 0 and 5 and nothing at W = 10. The wait recorded only 0, 100, 200 μs and no bond energies. 17 min |
| E092 | density matrix | `keep`, added under K19 as the second code's check, with two of the Theorist's lines `discard`. Exact at L = 13: with the NV detached the probe's narrow peak falls with a half-time of 5 to 7 μs at both W and is flat from about 40 μs at 0.51 (W = 0) and 0.73 (W = 10); the spectral mark is gone within 1 μs and then beats. The time does not depend on W, the level does. L = 14 does not fit; no W = 5 realizations. 25 min |
| E094 | density matrix | `keep`, added under K19. Exact, L = 9 to 13: the share of the probe peak kept at infinite wait falls with size at both W (W = 0: 0.74 to 0.51; W = 10: 1.06 to 0.73), toward the L = 17 values (0.44, 0.60). Dispatcher: W = 0 keeps 0.67 to 0.73 of what W = 10 keeps at every size, L = 17 included; a line in 1/L meets L = 17; infinite size not resolved (0.01 ± 0.21, 0.08 ± 0.17). My prediction holds, line (c) by 0.007 only. 3 min |
| E096 | Theorist | `prediction` (a guess with tests; summary under K19). Mechanism proposed: the kept level is the part of the cycle's local populations that the bath alone conserves; the 5 to 7 μs is the read-out's own time. Size law is a fit (about 1/n); expects zero at infinite size at W = 0, probably at W = 10; **a larger cluster size would not decide it** (one error bar from L = 17 to 21). Does not explain the constant ratio 0.7. Tests A and B and a line for E095 on file. Withdraws four of its E091 statements. 7 min |
| E095 | density matrix | `keep`, added under K19; both background lines `discard`. Exact, L = 9 to 13: a thermal bath with the same energy and S_z weights carries none of the narrow peak (share within 0.03 of zero at W = 0, within 0.002 at W = 10) while the infinite-wait state keeps 0.51 to 1.06: the kept level is memory beyond the conserved quantities at both W. The background is untouched by the wait; the thermal state carries 0.54 to 0.73 of it at W = 0 and 0.10 to 0.23 at W = 10 (I predicted within 25 %, the Theorist 0.1 to 0.3). 15 min |
| E097 | density matrix | Test A `keep`, added under K19, with the Theorist's W = 10 line `discard`; test B `baseline`. Exact, L = 9 to 13: the σz configuration populations hold 0.08 to 0.14 of the kept level at W = 0 and 0.32 to 0.44 at W = 10; the rest is in coherences between configurations (5 to 15 paired errors). Dispatcher: that rest is the same at both W at every size (within 0.03), so the W difference sits in the σz part. Half-time at W = 0: 2.9 ± 1.3, 3.5 ± 0.9, 5.6 ± 0.7 μs at L = 9, 11, 13; W = 10 too noisy below L = 13. 18 min |
| E099 | Theorist | `prediction` (a guess with tests; summary under K19). Revised mechanism: the NV is Ising-coupled only (read from the code, checked), so it burns P1 pairs through their exchange; the kept level is mostly the population difference of the two exchange states of a few pairs with 2\|Jpm\| near but below the cooling frequency, the same at both W; disorder adds a σz part. Lines for E098 (c), (d) and a check on L = 17 states on disk (E100) on file. Does not explain why the pair part is equal at both W. 4 min |
| E098 | density matrix | `keep`, added under K19; my lines (b), (c) and the Theorist's (c) `discard`. Exact, L = 9 to 13: σz populations plus one-pair exchange coherences keep 0.73 to 0.87 of the kept level at W = 10 but 0.35 to 0.55 at W = 0, falling with size; three tight pairs add at most 0.14. Cutting all coherences lowers the kept share equally at both W (paired, within 0.03), but the shares of the parts do not add (off-diagonal part alone 0.12 to 0.29 short). 24 min |
| E100 | dynamite | `keep`, added under K19; the Theorist's two pair lines `discard`. L = 17, saved cycle-1 states: the same bonds carry the exchange correlation after cooling at 3.0, 4.0, 5.0 MHz; bonds at 3 to 5 MHz rise by 1.2 to 1.4 from 3.0 to 5.0, not 2; bonds above the cooling frequency are marked all the same. Sums carried by seeds 313, 316. Notebook 05 added. 20 min |
| E102 | Theorist | `prediction` (summary under K19). Withdraws the pair mechanism and its L = 17 check; names the broken assumption (the NV's splitting moves by megahertz when a near P1 flips). Heisenberg time of the bath: 150 to 300 μs at L = 13, 2 to 3 ms at L = 17; reads the kept level as local in origin, not single-level resolution; **cautions that the L = 17 shares at 100 μs are upper bounds on the infinite-wait level.** Lines for E101 and E104 on file; its E103 lines are blind on its word only. 4 min |
| E103 | dynamite | `keep`, added under K19. L = 17, data on disk: the share kept moves by 0.03 to 0.07 between tail windows ending at 50 and 200 μs; W = 10 minus W = 0 is 0.12 to 0.17 and W = 10 minus W = 5 is 0.10 to 0.12 at every window. My three lines hold. Per seed at W = 10 the five weakly coupled seeds keep 0.62 to 0.80 and the other five 0.09 to 0.45 (corrects E093's "uniform across seeds"). Notebook 04 section 11. 5 min |
| E101 | density matrix | `keep`, added under K19; my lines (b), (c) `discard`. **Every share kept quoted so far sits on a bump where the probe window ends at the cycle length** (K +0.09 to +0.24 there, at every cycle length, both W, L = 11 to 13; the same step is in E103 at L = 17). Off the match K at L = 13 is 0.40 to 0.45 (W = 0) and 0.61 to 0.63 (W = 10), flat in the probe window (25 to 800 μs) and the cycle length (50 to 400 μs), and it does not follow the level spacing. Off the match the fall with size of E094 mostly goes away. 20 min |
| E106 | Theorist | `prediction` (summary under K19). The bump is the echo of D1 for the −X probe (same protocol); it is narrow in probe frequency; by its arithmetic the echo part keeps 0.6 to 0.7 (W = 0) and 0.8 to 0.95 (W = 10), so it is read from populations. Quote the off-match share, the echo's beside it. **Flags the probe peaks of K9, K13, N3 as matched-window numbers** (E107). Lines for E105 and for the κ₋/κ₊ split on file. Withdraws its size law and constant-ratio statements. 4 min |
| E104 | density matrix | `baseline` (not blind: the arm had the Theorist's line in front of it through a shared row, my doing; and the W = 0 step is under 2.5 errors). Off the matched window the rescaled size series still falls, by about 0.03 per spin (W = 0 0.53 to 0.40, W = 10 0.75 to 0.62 from 8 to 12 P1), half the matched fall; ratio W = 0 over W = 10 stays 0.65 to 0.71. Nearest-n series: flat off the match at W = 10 from 10 to 12 P1 (the dependence is in the bump), falling at W = 0 by 0.11 to 0.13 (1.8 to 2.3 errors). 8 min |
| E105 | density matrix | `keep`, added under K19; my lines (a), (e) and the Theorist's Z2 line `discard`. Off the matched window: K = 0.42 (W = 0) and 0.61 to 0.64 (W = 10) at L = 12, 13, continuing to 0.43 and 0.55 at L = 17; the statements "not thermal", "σz populations a tenth to under a half", "single pairs under half at W = 0" all stand. The bump is on resonance only, shrinks slowly with size, and has two scales (a 20 μs hump and a spike under 0.5 μs at t = T). The many-spin holder at W = 0 is not the echo. 15 min |
| E107 | dynamite | `baseline`. L = 17: the spike at t = T is at the edge of detection in the pooled probe curves (1 to 1.5 errors), plain in seeds 313 and 316 (+0.14 to +0.29), on resonance only, unchanged by the wait; x₊ rises as much as x₋ (the Theorist's line refuted). It adds 2 to 4 % to the L = 17 peak; K9, K13, N3 peaks are 0.80 to 0.90 of their values with the window ended at 150 μs. A stored GPU run shows a spike of +0.22 at 2T after 14 cycles. Notebook 04 section 12. 5 min |
| E108 | dynamite | `baseline` (asked by the human), block under K19. Bond energies after one cycle at 1 to 8 MHz, W = 0, 5, 10, all 50 states: the P1–P1 change grows with the cooling frequency in the seed mean (W = 0: −0.35 at 1 MHz to −1.30 at 8 MHz), is five times smaller at W = 10, and sits in about five strongly coupled bonds, the same ones at every frequency; single seeds are not monotone. Notebook 06 with heat maps and graph plots for every seed. |
| E110 | Theorist | `prediction` for E109 (summary under K19, row E110p; file committed on arrival e389fcc 16:02:31). Fitted T₋/T₊ falls smoothly, half done at 5 to 11 μs at every W and cooling frequency, slower end at W = 10; wings fall in proportion. Caution: the fitted ratio is a W-dependent power of the tail ratio, so losses of R cannot be compared across W. Names x₋(100 μs), x₊(100 μs) as a second directly measured quantity, the human's decision. |
| E111 | density matrix | `baseline`, block under K19; my lines (a), (b) at W = 10 `discard`. Exact, L = 11 to 13, E109's waits and probe points: **no fitted T₋/T₊ is clean** (all 594 rest on fits flagged beyond or not usable; values 10 to 500 with errors as large; a cut of the window at 150 μs moves them by 29 to 68 %). The fit-free tail ratio of the same curves is clean: on resonance 2.23 → 1.86 (W = 0), 1.94 → 1.73 (W = 10) at L = 13, half the fall by 6 μs, nine tenths by 25 μs, wings fall slightly with no rise. |
| E004 | density matrix | Figures for D2 to D5 and X1; D1 to D3 and X1 reworded by the owner. `discard`, pending the cross-code check |
| E007 | dynamite | `keep` → K2: the fast drop of the NV energy is static-field dephasing, no free parameter. K1 extended to W = 5 |
| E009 | dynamite | `keep` → K3: in one cycle 57 to 72 % of the NV's energy gain comes out of the bath; the bath share falls with the nearest NV–P1 coupling (ρ = −0.72 to −0.90). My prediction that the bath does not move at the plateau failed |
| E012 | dynamite | `keep` → K2 extended: the plateau deficit is the same in the first cooling cycle (paired difference ≤ 0.002, n = 150), so it is not caused by the cooling; the field is not static over 2 to 10 μs |
| E024 | Theorist | Prediction on file for the scan of T′ − T: read at t = T the stored echo is not lost monotonically. It oscillates at the seed's tilt frequency and changes sign after 0.13 to 0.39 μs of mismatch, inside an envelope that is the locked packet of E018 (half-width 0.5 μs for seed 320 up to 17 μs for 314); the loss curve is the time profile of the echo, mirrored. The scan needs steps of 0.05 μs up to 3 μs. The Theorist's formula has no skill at 40 μs (its own check). From E020 it withdraws the P1-only eigenbasis and the z basis at W = 0, and says "populations of the full Hamiltonian" is a tautology at L = 7 unless tested by which populations gain. **Estimate for L = 17, not a result:** the store decays, lifetime about 400 μs at W = 10 (230 to 1100) and 220 μs at W = 5, saturating after 2 to 6 resets; no existing L = 17 run can show it (2 μs steps). `reports/E024_theorist.md` |
| E023 | density matrix | `keep` → K7: the bath stores the period of the earlier resets. With resets 1 to 99 at T ± 40 μs and the last period T, the echo at t = T falls to the one-reset level (−2.2 against −43.6 kHz at W = 10); read at the earlier period it is back (−35.2, negative in 15 of 15), and it survives ten periods of waiting. "Cold bath only" is excluded. The Theorist's mechanism holds in kind; its statements on the basis of the store are partly wrong (P1-only eigenbasis keeps 44 to 47 % of the growth, z basis fails at W = 0) |
| E021 | density matrix | `keep`, under K5: at L = 7 the echo does not decay with the reset period from 120 to 440 μs. Outcome difference 1.003 ± 0.025 (W = 10), 1.000 ± 0.034 (W = 0); control-subtracted echo 0.90 ± 0.07 and 1.03 ± 0.12; a decay with a time of a few hundred μs would give 0.51. The trend seen in E019 was one low block. A 10 to 20 % lower echo at long periods at W = 10 is not excluded |
| E020 | Theorist | Prediction on file for why the echo grows with resets: earlier resets store a comb in conserved populations of the bath, and the last reset hands it to the −X branch. Test 1: restart from the m = 100 branch states with coherences removed in the eigenbasis of the P1-only Hamiltonian; the −X part keeps at least 70 % (wrong if it falls back to its m = 1 value). Test 2, which separates it from "cold bath only": earlier resets at T ± 40 μs, last period at T; the growth is lost. One reset alone cannot write the observed size (derived bound exceeded in 7 of 13 seeds). The size of the stored comb is not derived. `reports/E020_theorist.md` |
| E019 | density matrix | `discard`, not decisive: the echo does not fall with the reset period within the resolution (pooled −0.14 ± 0.19 at W = 10, −0.06 ± 0.25 at W = 0; a fall by half is 2 errors away), E018 not contradicted. Control-subtracted at W = 10: −0.28 ± 0.12, all 13 seeds negative. After the fact: the difference between the two outcomes is flat to ± 0.03. Under K5 in `findings.md` |
| E017 | density matrix | `keep` → K6: the two outcomes of a reset carry echoes of opposite sign at t = T (+69 to +391 kHz after +X, −6 to −293 after −X, 5 of 5 seeds; 9 and 10 of 10 new seeds); the recorded echo is the remainder. E014 holds on all four tests; identity check to 10⁻¹⁰ MHz. After the fact: the recorded echo grows with m because the −X part grows |
| E018 | Theorist | Prediction on file: at L = 7 the echo does **not** fall with the reset period (pooled change within ± 25 % between the 14 shortest and 14 longest periods, both W), against the Theorist's own suggestion in E016; a diffusing continuum would give a fall by half or more. The test resolves only that difference, and only pooled over 13 seeds. From E008: order, sign and group split kept; the size law withdrawn and replaced after the fact by a proportionality that is not derived. Width of the locked packet predicted per seed (0.5 μs to over 20 μs). A run that separates the tilt picture from "nearest P1" is named: ω = 8 MHz at L = 7. `reports/E018_theorist.md` |
| E016 | Theorist | Four papers read in full, all 15 references verified (`baseline`). Known already: the K2 plateau formula and the outcome-resolved echo of E014 (Çakır and Takagahara 2008), and the hole as a sign of localization in driven steady states (De Luca and Rosso 2015; contested by Maimbourg et al.). Not found: the echo with the non-selective reset and its train (D1, K4, K5), and the lifetime of the hole after the burning stops. Table under "Prior work" in `findings.md` |
| E008 | density matrix | `keep` → K5: with ten new seeds the echo at t = T is negative in 15 of 15 at both W, and its size follows the order predicted from the couplings before the run (ρ = +0.98 at W = 10, +0.92 at W = 0). The prediction's size factor fails at W = 0. The profiles show a wave packet locked to t = T, not a single-sample dip. D2 is no longer "two seeds" |
| E015 | Theorist | Literature pass, from abstracts only (`baseline`, provisional). Echo train at the reset period: no precedent found. Hole burning as a sign of localization in a driven steady state: already published (De Luca and Rosso, PRL 115, 080401, 2015), which pre-empts the framing of Obsidian Q2. Conditional revival after successive measurements: known for non-interacting nuclear baths (Cakir and Takagahara, PRB 77, 115304, 2008), which partly pre-empts E014. No refill time found for a dipolar electron-spin bath. `reports/E015_theorist.md` |
| E014 | Theorist | Prediction on file for the echo resolved by reset outcome at L = 7: the +X branch (minority, weight 0.04 to 0.40) carries a positive echo of 40 to 250 kHz at t = T, the −X branch a negative one, and they cancel down to the non-selective echo. The rival reading (both branches carry the same small negative echo) differs in the sign of the +X branch. The W dependence of r predicted in E001 a is withdrawn for L = 7. `reports/E014_theorist.md` |
| E003 | density matrix | `keep` → K4: at L = 7 no refill over 50 periods (late minus early below 0.3 kHz on a level of 100 to 220 kHz); the sharp echo repeats at 2T and is gone by 3T to 4T (r ≈ 0.2 to 0.4). The predicted W dependence of r is not supported. X1 bookkeeping answered. Says nothing about L = 17 |
| E010 | Theorist | `keep`, as a failed prediction: no dip at the shifted position predicted by C3 in r311 or r318, by a rule committed first. C3 is contradicted as a rule for where the hole sits, beyond the weakly coupled seeds. Figure for C3 now exists |
| E013 | Theorist | Amendment to the sweep prediction after E010, on file before any block A result is downloaded. E011 is unchanged; the amendment says what is withdrawn, kept and replaced, and names one separating observation. Contents only in `reports/E013_theorist.md` (blind comparison). Obsidian Q1 updated by the Theorist |
| E013b | Theorist | I4: `discard`. The mean revival at t = T at L = 17 does not replicate in a second block of 500 trajectories (cycle 2 net −0.4 ± 0.6 kHz). New and unchecked: the spread over trajectories jumps at t = T after a reset. Figure for I4 now exists |
| E011 | Theorist | Predictions for the frequency sweep on file before block A. Contents only in `reports/E011_theorist.md`; they are kept out of this file until F9 so the dynamite arm compares blind (see "Blindness of the sweep comparison" below) |
| E006 | Theorist | Part 1: sharp echo of seeds 314–323 predicted from the couplings, committed before the run (order and frequency derived, sizes calibrated on 309–313). Part 2: K2 formula confirmed; cooled z-distribution ruled out as the cause of the deficit and the asymmetry. `reports/E006_theorist.md` |

Waiting to be sent, in this order per agent:

- density matrix, once the human has restarted it, after E025 and the scan of T′ − T (E037, tier A, L = 7 to
  12, exact): the part of the E036 spec that needs no waiting run. The exact population part F_inf of the
  hole in the bath eigenbasis, against the number of levels per burn window, with short burns (T = 20 μs)
  at W = 0 and 10; and the three wait protocols side by side (NV decoupled, drive off, drive on).
- dynamite, **done as far as the data allow, see the Done table; the rest is tier B** (E034, tier A, existing cool_cycle chains): s(T) at
  the end of cycles 4 and 5 sorted by the full outcome history, outcomes rebuilt as in E029, and the
  Born-weighted mean with the joint history probabilities. Blind against `reports/E032_theorist.md`, which
  stays closed to the arm until its table is on file.
- dynamite, **done 2026-12-17, see the Done table** (E031, tier A, D1 and December data already opened): the
  calibrated two-sided test that E027 asks for. Statistic: odd part of S₁/S₀ at ±ω_c divided by ω, in the
  cooled window ("on") against the same window of the same seed under the two other cooling frequencies
  ("off"). Calibration fixed before the run: the same on/off difference in windows that were never cooled
  (±2.0, ±6.0, ±7.0 MHz). Question: how many seeds carry a feature that follows ω_c, 2 (E005) or 5 (E027)?
- density matrix, **done 2026-12-18 14:42 (E042, K11)**; E040 is on file, `reports/E040_theorist.*` closed to both numerics arms (E042, analysis on saved branch states as in E017 and
  E023, no source change): echo at t = T per outcome history up to four resets at L = 7, the Born weight of
  each history, the + probability after each history, and the non-selective mean. Blind against
  `reports/E040_theorist.md`.
- Theorist, **sent 2026-12-17 22:55** (E043): C2, C5 and N4 rest on fitted T₋/T₊; redo their arguments with the tail-only
  numbers of E041 (contrast 1.35 to 1.57; plateau ratio flat but not 1 in the tilted seeds; r318 with the
  five; tail ratio 2.0 across the scan at W = 0) and say which of the three claims survive. Also: why is
  c₋/c₊ above 1 only in the tilted seeds?
- At F9/F10, files closed to the dynamite arm until its own tables are on file: E011, E013,
  `C3_band_theorist.*` (E033), `E032_*`, `E040_*`, `E049_*`. The arm's own pre-registration for D2 is E038.
- E046 (Theorist: probe peak in every seed against spectral slice in five) is dropped: answered in E043,
  section 5 (b); the direct test is E033 at F10.
- density matrix: E008 is done (K5); what follows in this entry is kept for the record (the ten new seeds 314–323, as an out-of-sample test of the Theorist's
  tilt picture; prediction on file: seed 320 largest at about −150 kHz, 322 and 323 near zero, rank correlation
  with the tilt amplitude at least 0.6), then rank 6 (echo off resonance) and rank 7 (where the cold sits), whose
  predictions are on file (E001 b, c).
- dynamite: **nothing until the sweep submissions are through** (F7 on the cluster, F8 decided). Then, one at
  a time: E005 again, then the redo of N2, N3 and C2 with the fit-free tail ratio on the fine scans.
- dynamite, after the submissions, a few minutes: repeat the E010 test (r311 at 4.63 MHz, r318 at 7.35 MHz)
  with the E005 statistic, so the verdict on C3 does not rest on the Theorist's script alone.
- density matrix: the outcome-resolved echo is sent as E017 (possible with an analysis script on the saved
  pre-reset state, no source change; the C++ code itself cannot follow a branch).
- density matrix, done as E023 (K7); kept for the record: (1) restart from the m = 100 branch states made
  diagonal in the eigenbasis of the P1-only Hamiltonian with disorder, and in the z basis; (2) the
  cross-period test, resets 1 to m − 1 at T ± 40 μs and the last period at T; (3) P₊, the +X part and the
  −X part at m = 10, 100, 1000 for seeds 314–321 against the per-seed ranges in E020.
- density matrix, sent as E025 together with ω = 3.0 and 5.0: the period scan at ω = 8 MHz, L = 7, which the Theorist
  names as the run that separates the tilt picture from "the nearest P1 sets the size" (echo of 311 and
  320 rises by 1.3 to 1.5, of 309, 310, 314–316 halves). Combines with rank 6 (echo off resonance, ω = 3.0
  and 5.0, prediction E001 b).
- density matrix, later: a fine scan of the profile around t = T for seeds 309–313, to test the predicted
  width of the locked packet (the dispatcher's "at least 6 μs" is predicted to fail for 320, 311, 313, 317,
  321).
- density matrix, **done 2026-12-18 15:06 (under K7; took 19 min, W = 10 only)**, prediction on file (E024): the scan of T′ − T, in steps
  of 0.05 μs from 0 to 3 μs and coarser to 40 μs, read at T and at T′; the time profile of the echo around
  T at the same step; and the three-curve comparison E024 asks for. This also tests the packet width of E018.
- density matrix, later, analysis of a state it already has: which eigenstate populations gain under the
  reset train, against the Theorist's formula in E024 part 1 (iii).
- Theorist: E054 done 2026-12-18 14:51; idle. Was: E054 sent 2026-12-18 14:42 (why L = 7 forgets the older outcomes; prediction for seeds 314 to 323).
- dynamite, after the submissions, a few minutes, no run: is the t = T point of a chained cycle measured
  before anything is done to the state (I4, spread jump in the last point)?
- Theorist: after E015, nothing queued that it can do alone. The figures for C2 and C5 wait for the dynamite
  arm's redo with the fit-free tail ratio, since K2 shows the fitted T₋/T₊ they rest on mixes plateau and tail.
- dynamite, after the submissions, about 20 min, its own proposal after E009: split the bath share at the plateau into ZZ, flip-flop
  and onsite, and rank it against the largest P1–P1 flip-flop coupling.
- dynamite, after the submissions, a few minutes each, from the Theorist's E006: S2 to S4 as listed in `reports/E006_theorist.md`
  (S1 is done, E012).

**Predictions on file, written before the runs** (Theorist, `reports/E001_theorist.md`):

- *E003, relaxation after the resets stop.* Wait with the drive left on, plus an m = 0 control. Clock 1: a
  sharp echo at every kT, same sign, shrinking by r = 0.45 ± 0.10 per period at m ≥ 100, so −11 kHz at 3T and
  nothing above 3 kHz from 6T on; r smaller at W = 0. Clock 2: no refill at L = 7, the difference to the
  control stays negative and keeps at least 0.8 of its maximum. Wrong if the train does not decay, the sign
  alternates, r(W = 0) ≥ r(W = 10), or the difference to the control falls by more than 30 % in 4 of 5 seeds.
  A null for clock 2 at L = 7 says nothing about L = 17.
- *Rank 6, echo off resonance.* The echo does not need 4.0 MHz: present at 3.0 and 5.0, still at t = T, sharp
  part 0.91 and 1.05 of its 4.0 value in the seed mean; fast oscillation at seed-specific frequencies given
  with no free parameter. Wrong if either echo is below 25 % of its 4.0 value, or the oscillation is at ω/2π
  in every seed.
- *Rank 7, where the cold sits.* Not near the NV: no dependence of the per-site change on distance (rank
  correlation −0.94 to +0.43 across seeds); the onsite term carries about 60 % of the removed bath energy at
  W = 10; at least one P1 polarized beyond 0.3 per seed. Wrong if the change tracks closeness to the NV (above
  +0.6 in 4 of 5 seeds), the onsite share is below 30 %, or no P1 is beyond 0.1.

## First wave (go given 2026-12-16)

The Theorist is the bottleneck: every numerical experiment needs its prediction first. So its first task is a
batch of short predictions, and the arms start as each one lands. The dynamite arm starts on analysis of
existing data, which needs no run.

| id | Agent | Task | Starts |
|---|---|---|---|
| E001 | Theorist | Predictions, a few lines each, for E003 and for ranks 6 and 7: sign, size, time scale, and what would count as wrong. For E003 also say which wait Hamiltonian is the right one (O3: no-reset tail, drive off, detuned drive). 30 min. | at once |
| E002 | dynamite | Rank 5: does T₋/T₊ rank with the nearest NV–P1 coupling or with η? Analysis only. | at once |
| E003 | density matrix | Rank 1: relaxation after the resets stop. | when E001 lands |
| E004 | density matrix | Figure backfill, while waiting for E001: redo the D2 and D3 figures with the L = 10 data to m = 1000 and with every seed shown; new figures for D4 (energy per term at the echo), D5 (step norm against m) and X1 (z-scores at L = 12). Answer the dispatcher's readings under D1 to D3. Analysis only. | at once |
| E005 | dynamite | Figure backfill, after E002: N5, N6, I5; and for N1 the depth of the dip at −4 MHz against its local baseline, per realization (the dispatcher's reading is that the localized hole is clear in 2 of 10). Analysis only. | after E002 |
| E006 | Theorist | Figure backfill, after E001: C3 (predicted ω_NV per configuration against the position of the dip), C5, I4, and C2 as the ratio itself per W. From existing data only. | after E001 |

## Tier A: can run without the human once the program is confirmed

"Timed" means the owner gave the time in its baseline. "Run" means it needs a new simulation run, which the
dynamite arm does only after the human has said so in its own session (see "Needs the human now", item 1).

| Rank | Q | Experiment | Agent | Time | Prediction on file |
|---|---|---|---|---|---|
| 1 | Q2, O3 | **Relaxation after the resets stop.** After m = 10 / 100 / 1000 resets, stop resetting and record a free tail of 50 T, all 7 energy observables, at W = 0, 5, 10, L = 7. Does the cooled bath relax back, and how fast relative to T? One clock or two? This measures energies, not S(ω): it is the refill question in the time domain. | density matrix | 10 min, timed | E001 |
| 2 | Q4, D1, D2 | **Cross-code check of the echo.** The same L = 7 chain with sampled resets, dt ≤ 0.2 μs, unbiased reset seeds, same couplings. Does the dip at t = T agree with D1 and D2 within errors? This turns D1 and D2 into `keep`, or removes them. The arm must first say how many trajectories reach a 1 kHz error. Run. | dynamite | untimed (L = 9: 4 pairs × 100 steps in 10–15 s) | D1, D2 |
| 2a | X1, every multi-cycle dynamite number | **Is dynamite's multi-cycle estimator biased?** At L = 12 its mean sits +0.2 sem above the exact value in every cycle after a reset, in bath observables too; cycle 1 is clean (+0.02). All points share 100 initial states, so it is unresolved. Decisive: the same comparison at L = 7 with many more initial states (so 0.2 of the old sem is several new sem) and independent states per point. Run in both arms. | dynamite and density matrix | untimed | if unbiased, mean z over cycles 2 to 5 is 0 within 1/√N; the owner suspects the weighted estimator |
| 2b | D2 | **Is the sharp echo typical or rare?** 10 more seeds at L = 7, W = 10 and W = 0, 100 resets; per-seed sharp part against \|J₀ᵢ\|max. E008. | density matrix | 10 min, timed | from the 5 seeds on file: negative in at least 8 of 10 new seeds at m = 100, median between −5 and −65 kHz |
| 3 | O2, plan F | **Prediction file for the frequency sweep, before block A runs (step F6).** Per seed, the predicted position and shape of the bare-S hole at ω_c = 3.0, 4.0, 5.0 from the couplings (2¹⁶ configurations): at 2√(ω_c²/4 + b²), above ω_c by about 2b²/ω_c, so a larger offset at 3.0 than at 5.0 (r310: +0.16, +0.12, +0.10 MHz), while the probe resonance stays at Ω_d = Ω_c. Needs 0.05 MHz resolution to test. | Theorist (A1) | untimed | is the prediction |
| 4 | O1, C2, C3, N4 | **Golden rule with the NV–P1 term kept.** Derive the two-branch correlator (bath Hamiltonians H_pp ∓ √(Ω²/2 + b_z²)), its validity range and small-b limit; give a formula both arms can implement and a predicted ratio for one small-L case. Then the density-matrix arm checks it exactly. Separates "neglected term" from "probe backaction". | Theorist (A2), then density matrix | untimed | is the prediction |
| 5 | Q3, C5 | **Done (E002, keep → K1).** At W = 10 the wings rank with the nearest NV–P1 coupling (ρ ≈ +0.65), not with η. W = 5 and on resonance: no claim. | dynamite | 30 min | — |
| 5a | K1, N2, N3, C2, C5 | **In flight (E007).** E_NV(t) drops in a few μs to a plateau ordered by the nearest NV–P1 coupling; the stretched-exponential T mixes plateau and tail. Fit with a plateau; test the plateau against (Ω²/2)/(Ω²/2 + b²) averaged over configurations, no free parameter; rank the tail separately. | dynamite | 30 min | plateau follows the static-field value (ρ > 0.9, median error < 0.1) and c₋/c₊ = 1; dispatcher's derivation from C3, Theorist to confirm |
| 5b | N3 | The same separation on the fine W = 10 scan (r309–458 × 13 ω_d): resonance contrast of the tail, per realization. | dynamite | untimed | after E007 |
| 6 | Q4, Q5 | **Is the echo tied to resonance?** Reset-period scan with Ω off 2√2 (ω = 3.0 and 5.0 MHz), W = 10, 100 resets, 41 T × 5 seeds per Ω, L = 7. | density matrix | 10 min per Ω, timed | E001 |
| 7 | Q5 | **Where the cold sits.** From the 30 saved final states: bath energy per site and per term against distance to the NV, against W. Analysis only. | density matrix | 25 min, timed | E001 |
| 8 | Q1, C3 | **What sets the position of the hole: pair flip-flop lines or the configuration-shifted NV splitting?** Per realization (10 r × 3 W), compare the position and depth of the S₁/S₀ dip near −4.0 MHz with (i) the flip-flop lines of its strongest pairs and (ii) the Theorist's ω_NV(b) of C3. Two predictions, one data set. Analysis only. | dynamite (5b), predictions from Theorist (A3) | 30 min, timed | C3 for (ii); pair list for (i) to be written |
| 9 | plan F | **L = 9 preview of the diagonal sweep, in both codes.** Cool at ω, probe ±X at the same ω; 9 values of ω, W = 0 and 10, 4 r × 8 i in dynamite; the density-matrix arm reproduces it exactly. Run. | dynamite (5c) and density matrix | 20 min, timed | rank 3 |
| 10 | C2 | Recompute C2 at W = 0 and 5 from the fine probe scan (the Theorist used the coarse grid), with an error bar on S₁(+)/S₁(−), which N4 lacks. | dynamite | untimed | C2 medians 1.37, 1.46 |
| 11 | Q5 | Detuning test of the cooling at L = 7: after the cooling stalls, shift Ω. Does the energy absorbed per cycle recover? | density matrix, check by dynamite | untimed | Obsidian: yes, the blockade is spectral |
| 12 | Q5 | Energy bookkeeping on existing L = 17 data: energy removed per cycle against the spectral weight inside the hole window. Does the global temperature move? | dynamite | untimed | none |
| 13 | — | Second literature pass: prior work on hole burning and hole refill in MBL numerics. Only one search pass exists. | Theorist (has web search) | untimed | — |

Local limits reported.
- Density matrix: L = 7 comfortable (about 10 s per 100-reset chain with 1000 recorded points, 8 at once, so
  about 1400 chains in 30 min); L = 8 and 9 not timed; L = 10 is tier B.
- Dynamite, local Docker: L = 9, 4 pairs × 100 steps in 10–15 s, 4 pairs × 2000 t′ calls in 45 s. L ≈ 13
  should fit 30 min, unverified.
- Theorist: host conda python with numpy and h5py, no scipy. Anything it computes with numpy alone is an
  illustration, not a result.

Data for the analysis entries (from the dynamite baseline): fine ±X scans `results/detect_cycle1_W{0,5}_*`
(10 r, 13 ω_d) and `../MBC_dynamite_gpu/results/detect_cycle1_W10_*`; coarse ±X scans, 150 realizations, 9 ω_d,
`../MBC_dynamite_gpu/results/prod_reset_L17_Omega*`; C₀ and C₁ per pair in
`results/nv_field_autocorr_L17_W{0,5,10}_Omega2.828_n1`. Couplings, nearest-P1 and η are recomputed from the
seeds. Bond energies exist only at W = 0, 0.1, 1.0.

## Tier B: needs the human

Each needs a plan in the owning repo's `plan.md`, approved step by step. A new plan goes into
`MBC_dynamite/plan.md` as a new section; the frequency-sweep plan there is not replaced.

| Item | Owner | State |
|---|---|---|
| Cooling-frequency sweep (about 28 000 core-h without D2) | dynamite | F1 and F2 done and committed (774d621, c2f8c1e, 3aed2c1). **F3 (dry runs) waits for the human.** Nothing submitted. Rank 3 should be on file before F6. From F6 on, 13 000 states (25 GB) must be downloaded at once (purge). |
| Hole refill at L = 17 (Q2); L = 13 is too small by the Theorist's size condition | dynamite | **no plan yet; a measurement spec exists since 2026-12-17 (E036, `reports/E036_theorist.md`).** From the saved D1 states, NV decoupled during the wait, seeds r309, r310, r318, r313 at least, W = 0, 5, 10, six waiting times to 2000 μs. The arm has to confirm that the code can evolve a saved full state under the P1-only Hamiltonian, and size it from `BENCHMARKS.md`. The human asks for the plan |
| Refill against W and η (Q2) | dynamite | no plan yet |
| Bias-free chain, 10+ cycles, no-reset tail, fine steps near T and 2T (Q4, Q5) | dynamite | no plan yet |
| Size scaling of the hole, L = 13, 15, 17 | dynamite | no plan yet |
| Cycle-length sweep (Q1, C4) | dynamite | no plan yet |
| Any density-matrix scan at L = 10 (cluster `test` partition) | density matrix | no plan open; its `plan.md` rev 6 is complete |
| Cross-code check of the energy observables at L = 10 and L = 14 (X1 covers only L = 12) | both arms | no plan yet |
| Cross-period test at L = 17 (K7): resets at T′, last period T, read at T and at T′. Does a bath that can relax keep the period of the earlier resets, and for how long? Proposed by the density-matrix arm; time-domain form of Q2 | dynamite | no plan yet; after the sweep submissions; needs unbiased reset seeds and ≤ 0.2 μs sampling near T and T′ |

## Raised by the figures (dispatcher's readings, 2026-12-16)

Answered by the density-matrix arm in E004 (details under D1 to D3 and X1 in `findings.md`):

- **D2: the sharp echo does not need disorder.** Confirmed. Present at W = 0 in 5 of 5 seeds; no W dependence
  resolved (paired W = 0 minus W = 10: −10.5 ± 14.2 kHz).
- **D1, D2: one seed dominating.** For the sharp part it is two seeds of five (311, 313), at both sizes; the
  median is now quoted next to the mean. The broad part is not made by one seed.
- **D1: the m = 1 sharp dip at L = 7 is not established** (seed 311 alone, partly its own background).
- **D3 wording** corrected. **D2, D3 figures** redone to m = 1000 with every seed.
- **New, from the X1 figure:** a one-sided offset of +0.2 sem between dynamite and the exact result in every
  cycle after a reset. Now rank 2a.

Still open, with the dynamite arm in E005:

- **N1 / C1.** "Hole in 30 of 30" is a band average below 1. The raw curves show a dip localized at −4 MHz in
  2 of 10 realizations; elsewhere S₁/S₀ is below 1 over the whole window, and the disorder average is a broad
  tilt (0.9 for ω < 0, 1.1 for ω > 0) with a dip to 0.8 on top.

Raised by E002: every fitted T₋/T₊ (N2, N3, C2, C5) mixes a fast plateau with the slow tail. In flight as E007.

## Needs the human now

- **2026-12-26 16:35: evidence for that decision from the exact code (E111).** At L = 11 to 13 the fitted T₋/T₊ has no stable value at any wait: every one of 594 fits is flagged beyond or not usable, the values are 10 to 500 with errors as large, and cutting the fit window at 150 μs moves them by 29 to 68 %. The probe curve drops in 2 μs and then is nearly level, which fixes no time. At L = 17 the same fit gave 1.7 to 12 (E088), so it is better conditioned there, but L = 13 exact and L = 17 cannot be compared in the fitted ratio. The tail ratio of the same curves is finite everywhere with small errors. The analysis reports the fit as you asked; the question below (a second column) stands.
- **2026-12-26 16:03: one decision on the E109 analysis, raised by the Theorist (E110), no hurry (the probes are not run yet).** You asked for the fitted cooling ratio, and that is what the analysis reports. The Theorist notes from the first run's numbers that the fitted T₋/T₊ behaves like the fit-free tail ratio raised to a power that grows with W (2.0, 2.4, 4.9 at W = 0, 5, 10), and that at W = 10 and at 5.0 MHz T₋ is longer than the 200 μs window, so the ratio there is an extrapolation. The time course and the wings can be read from it; "W = 10 loses more than W = 0" cannot. Not checked by an arm. If you want a second column next to the fit, both come from the same measured curves with nothing subtracted: (i) the fit-free tail ratio κ₊/κ₋, (ii) the probe curves at a fixed time, x₋(100 μs) and x₊(100 μs). Say which, or neither.

- **2026-12-26 14:58: your four choices for the E109 plan, passed to the arm as plan text (not as an approval).** Your words: "choices for the plan: 1. keep ratio at 2  2. waits in parallel from cycle 1 states  3. yes, put states on the cluster  4. yes probe length stays 200 us". So: waits 0.390625, 0.78125, 1.5625, 3.125, 6.25, 12.5, 25, 50 μs plus the existing 0, 100, 200; each wait started from the cycle-1 states in parallel; the 72 GB of waited states stay on the cluster; probe 200 μs. **Still yours to give, in the dynamite arm's window: approval of the plan R1 to R8, then of each step.** Nothing has been submitted.
- **2026-12-26 14:51: the E109 plan draft is in `plan.md` (section R1 to R8, commit f97032c), waiting for you in the dynamite arm's window. Not approved, nothing submitted.** Arm's figures: waits 0.390625, 0.78125, 1.5625, 3.125, 6.25, 12.5, 25, 50 μs plus the existing 0, 100, 200; probes at ω_c and ω_c ± 0.0375 MHz, 432 configs, 216,000 pairs; measured 0.30 core-h per pair, so about 65,000 core-h plus about 800 for the waits; wall time about 45 h at the first hole-relaxation run's rate, about 4.3 days at the sweep's slower rate. Your choices in it: the wait grid; waits started in parallel from the cycle-1 states (recommended, about 3 h) or chained; the 72 GB of waited states stay on the cluster; probe length stays 200 μs. **Revised by the arm (commit 38c1b8a), checked by the dispatcher:** the baseline text and the ±0.25 / ±0.0125 options are gone; step R8 is the direct fit of the ±X curves (fit of notebooks 01 and 03) giving T₋/T₊ with jackknife errors at every wait, cooling frequency, W and probe point, the existing 0, 100, 200 μs points refitted the same way, raw curves with fit lines shown.
- **2026-12-26: E109 analysis rule set by you: no baseline, the fitted cooling ratio directly.** Your words: "don't worry about the baseline. anything to add to the baseline would be fake. don't fake data. you should compute directly the fit and get the cooling ratio. do you understand?" Passed to the arm: my baseline items are withdrawn (nothing borrowed or interpolated from the waits 0, 100, 200 μs; no extra ±0.25 or ±0.0125 MHz points). For every wait, cooling frequency, W and each of the three probe frequencies the ±X curves are fitted and the cooling ratio is reported with its error, per seed and averaged, all 50 states, raw curves with fit lines shown. Standing rule for the loop: a quantity that was not measured is never filled with values taken or interpolated from other runs.
- **2026-12-26 14:44: E109 probe grid changed at your word: ω_d = ω_c and ω_c ± 0.0375 MHz only.** Your words: "only omega_c and omega_c \pm something is good, we should do this. however, your suggestion of 0.25 MHz is too large, it needs to be aroudn the center of the hole. maybe 0.05 MHz? you can decide and tell me. it should over lap with existing data." My choice of δ = 0.0375 MHz: 0.05 MHz is on no existing grid; ±0.0125, ±0.0375, ±0.25, ±0.5 MHz are on disk at all three cooling frequencies, all W and the waits 0, 100, 200 μs (±0.0625 and ±0.125 at 4.0 MHz only). At zero wait 0.24 to 0.29 of the peak height is left at ±0.0375 MHz in the weak seeds (K13), so the point is on the wing of the hole. Size by my scaling of the first plan's figure (0.30 core-h per pair), to be replaced by the arm's measured number: 3 points × 3 ω_c × 2 signs × 3 W × 8 new waits = 432 configs, 216,000 pairs, about 65,000 core-hours. Consequence to know: no off-hole baseline (±0.25 MHz) at the new waits; the old statistic would borrow its baseline from the waits 0, 100, 200 μs (it moves by 2 % at most there). The arm lists the cost of adding ±0.25 or ±0.0125 as options. You can change δ when you read the plan in the arm's window.
- **2026-12-26 14:38: a new cluster run is being planned at your request (E109): hole relaxation on a fine wait grid.**
  Your words: "i want to have more points in the wait time. do it on log scale for a total of 11 points,
  including the currently available 0, 100, and 200 us. use 200 us as the largest point. run the simulation
  at the current set of omega_d, and for all omega_c. also, don't run autocorr this time for time saving".
  The dynamite arm writes the plan in `plan.md` (grid, cost, steps); **approval is yours, in the arm's
  window, step by step.** Dispatcher's suggestion for the grid: 0 and 0.39, 0.78, 1.56, 3.13, 6.25, 12.5,
  25, 50, 100, 200 μs (factor 2). My scaling of the first run's plan figures gives about 220 000 core-hours
  for the probes of the eight new waits on the full probe grid; the arm will give the measured figure.


- **2026-12-24 17:57, the hole-relaxation run is done (E088, finding K19).** With the NV detached, the narrow probe peak
  at the cooling frequency loses 40 to 60 % of its height within 100 μs and then stays (1 to 4 % more by
  200 μs); the broad cooling asymmetry does not move. Share kept: 0.42 (W = 0), 0.49 (W = 5), 0.60 (W = 10).
  Report `reports/E088_dynamite.md`, notebook `04_hole_relaxation.ipynb`.
  - **Where K19 stands after the correction (2026-12-26 14:14):** with the NV detached the probe's narrow peak falls
    within about 20 to 30 μs to a level that then stays: **off the bump 0.42 (W = 0) and 0.61 (W = 10) at
    L = 13 (exact), 0.43 ± 0.09, 0.45 ± 0.06, 0.55 ± 0.07 at L = 17 (W = 0, 5, 10).** What is kept is not
    thermal; σz populations hold a tenth to under a half of it; at W = 0 more than half is in many-spin
    coherences. These statements were rechecked off the bump (E105). The bump at probe time = cycle
    length is real in both codes, only on resonance, and small at L = 17 (2 to 4 % of the peak, E107).
    Whether the kept level survives in a large bath is not known; the evidence that it dies with size has
    been weakened, not reversed.
  - **CORRECTION to the hole-relaxation numbers (2026-12-24 20:12, E101 with E103):** the shares 0.44, 0.49, 0.60 of
    K19 were taken with the probe's rate window ending at 200 μs, the cycle length, and there the probe
    signal has a bump (exact code: K higher by 0.09 to 0.24 at L = 11 to 13; at L = 17 by 0.01 to 0.06).
    With windows ending at 100 or 150 μs the L = 17 shares are 0.39 to 0.43, 0.44 to 0.45, 0.54 to 0.55.
    The order in W and the differences stand (E103). **The "fall with size" I reported after E094 is about halved off
    the match (E104, 20:24):** about 0.03 per spin up to L = 13 at both W; from L = 13 to 17 flat at W = 0
    (0.40, then 0.39 to 0.43) and still falling slowly at W = 10 (0.62, then 0.55). Being
    redone off the match now (E104, E105). No decision needed; the notebooks' default window is yours to
    choose (the knob is in notebook 04 section 11).
  - **A caution on the L = 17 shares, and the cluster run the Theorist names (2026-12-24 19:48, E102):** the bath's
    Heisenberg time at L = 17 is about 2 to 3 ms by its estimate, 10 to 25 times the waits that were run.
    At L = 13 the level at 100 μs is the infinite-wait level; at L = 17 it may still be drifting down (the
    run saw 2 to 4 % between 100 and 200 μs). Run it names, **for you to decide, nobody has started or
    costed it properly:** waits of 500, 1 000 and 2 000 μs at L = 17 on the saved states, probe on
    resonance, 4.0 MHz, W = 0 and 10; about 2 000 core-hours by the Theorist's scaling of the arm's figure.
    It would say whether 0.44 and 0.60 are final or upper bounds; it would not say what a large bath does.
  - **How the kept level moves with size (2026-12-24 18:39, E094, exact, L = 9 to 13):** it falls at both W and the
    L = 17 values continue the fall; W = 0 keeps 0.7 of what W = 10 keeps at every size. The fall goes
    about as 1/L, and whether it ends at zero or near 0.2 cannot be told below L = 17. A larger size would not settle it either: by
    the Theorist's fit (E096) the share moves by 0.07 to 0.10 from L = 17 to 21, about one error bar of the
    L = 17 point. No cluster run is asked for. What is being tried instead, without cluster time: find
    what holds the kept level (E095 thermal reference, E097 the Theorist's tests). No decision is needed now.
  - **When the loss happens (2026-12-24 18:33, E092, exact at L = 13):** the probe peak falls with a half-time of 5 to
    7 μs and is flat from about 40 μs; the time is the same at W = 0 and W = 10, only the level differs. **A
    short-wait run at L = 17 is therefore no longer advised by either the Theorist or the dispatcher:** it
    would most likely repeat this at about 2 000 core-hours. If you want the L = 17 number all the same,
    the waits to take are about 3, 6, 12 and 25 μs, probe on resonance, 4.0 MHz, W = 0 and 10.
  - **A small run that would show where the energy goes and the time course inside 0 to 100 μs (2026-12-24 18:26,
    the arm's figure in E093, not planned):** the detached wait again from the cycle-1 states, 0 to 200 μs in
    steps of 10 μs with bond-resolved energies, no probes and no spectra: about 350 to 400 core-hours at
    4.0 MHz, about 1 100 for all nine. It gives energies only, not the probe peak. Yours to ask for.
  - **Share kept against W (2026-12-24 18:03, E090):** larger at W = 10 than at W = 0 by 0.16 ± 0.07 and than at W = 5
    by 0.11 ± 0.04, with the same sign in 14 of 15 seed cases. An indication at 2 to 3 errors from ten
    seeds, not more.

- **2026-12-18 17:59, THE OPEN DECISION: the next cluster run. Everything asked for beforehand is in.** The Theorist's
  final proposal is one page, `reports/E074_theorist.md`; feasibility and cost are the dynamite arm's,
  `reports/E073_dynamite.md`. This item replaces the three dated items below it on the same subject.
  - **The run:** a chain of ten cooling cycles at L = 17 that keeps every reset outcome and its probability
    per trajectory. Seeds 313, 316, 311, 318, 312, 309; W = 0 and 10; drive 4.0 MHz; 100 trajectories per
    seed and W; states after every cycle kept (about 25 GB).
  - **Cost:** 1.2 million steps, about 3 600 core-hours (ceiling 8 300), 30 to 40 hours of wall time. No
    change to the four core files; config keys only. Not on GPU. Must not run in batch mode.
  - **The one question it asks:** does the disordered bath at L = 17 remember a reset outcome for longer
    than the clean one?
  - **Why it is worth asking:** this is the only statistic found so far that separates W = 0 from W = 10
    at small sizes in every seed (K17: 23 of 23 at L = 12; 10 of 10 at the first reset at L = 17), and it is
    not the conservation of S_z (E072). The energy per cycle does not separate W (K16, K18), and the
    lifetime run was withdrawn (E062).
  - **Exact sizes, updated 2026-12-18 18:16 (E076):** with ten seeds the persistence is 0.86, 0.84, 0.77, 0.68 at
    W = 10 and 0.64, 0.58, 0.45, 0.34 at W = 0 for L = 8, 10, 12, 13. The gap grows (0.22 to 0.34); neither
    has a plateau.
  - **Its weak point, stated by the Theorist:** at 4.0 MHz the correlation at W = 0 is small at L = 17, so
    fewer than three seeds may be usable for the comparison and the run could end undecided. And up to
    L = 13 the persistence falls with size at both W; by the ten seeds of E076 the Theorist now puts the
    W = 10 value at L = 17 at 0.33 to 0.52 (was 0.45 to 0.57), so its line for the four weaker seeds can
    fail (2026-12-18 18:18, section 5 of its report). No line on file was changed.
  - **Lines on file:** 313 at W = 10 keeps at least 0.65 over four cycles (wrong below 0.5; lowered by the
    Theorist on 2026-12-18 19:13 from 0.75 / 0.6, after E079 and before any run); 316 at least
    0.6 (wrong below 0.45); the other four a median of at least 0.3 (wrong below 0.2); the gap between
    W = 10 and W = 0 is 0.15 to 0.35, and "does not survive at L = 17" means a gap below 0.10.
  - **What the exact sizes cannot say, 2026-12-18 19:13 (E080):** in 313, 316 and 318, the three seeds with the largest
    click correlation at L = 17, the P1 that dominates the NV enters only at L = 13, 16 and 17. Up to L = 14
    the exact code has 316 and 318 without it. For these seeds only an L = 17 run answers; the size trends
    above bear on 311, 312, 309 and on the gap as a median.
  - **Alternatives:** the snapshot run of E062. Checked 2026-12-18 18:05 by the dynamite arm (E075,
    `reports/E075_dynamite.md`): no code change, states on disk, but about 3 300 core-hours (twice the
    Theorist's figure) and, as specified, worthless at W = 0: the error of the ratio there is 0.28 to 0.34
    against the Theorist's own limit of 0.2, because the mark at W = 0 sits in two seeds only. It would
    answer for W = 5 and 10 (error 0.06 to 0.08). Making W = 0 readable needs 100 to 150 states per seed,
    another 1 800 to 3 500 core-hours. Or no cluster run, and the exact persistence carried to L = 14
    (L = 13 done in E076; L = 14 on seeds 312 and 313 done in E077, 2026-12-18 18:32: 0.19 and 0.57 at W = 0, 0.62 and 0.74 at
    W = 10, all four lower than at L = 13 and the gap in these two seeds down by 0.03 and 0.01; four more
    seeds done in E078, 2026-12-18 18:56: six-seed median at W = 10 is 0.63, down from 0.69, every seed falls; on the
    same five usable seeds the gap is 0.32 at L = 13 and 0.31 at L = 14; seed 314 at W = 0 has no click
    correlation left at L = 14). The exact sizes end at L = 14 within tier A.
  - **Small sizes against L = 17, 2026-12-18 19:09 (E079):** for the one click ratio that exists at L = 17 (first reset,
    seeds 312 and 313, W = 10), the exact sizes give the right direction, and a straight line from them
    ends 0.07 too high in 312. So extrapolated persistence values for L = 17 are more likely too high
    than too low.
  - **How to start it:** tell the dynamite arm in its window to write the plan in `plan.md`. The
    dispatcher starts nothing and relays no approval.

- **2026-12-18 17:22, the Theorist's recommendation for the next cluster run, third and current version (E069 section 8).**
  A chain of ten cycles run for its click record, not for its energy:
  - seeds 313, 316, 311, 318, 312, 315; W = 0 and 10; cooling at 4.0 MHz; ten cycles of 200 μs; 100
    trajectories per seed and W;
  - stored per trajectory and cycle: the reset outcome, ⟨σx⟩ of the NV at the end of the cycle, the bath
    energy terms; no saved states, no probes; reset draws independent between trajectories and cycles;
  - 1.2 million steps, 4 to 8 thousand core-hours by its estimate (a third of its first proposal);
  - it would decide what no data on disk can: whether at L = 17 the disordered bath keeps what the resets
    report over ten cycles and the clean bath does not (lags 3 to 9 do not exist; at W = 0 not even lag 2).
    Wrong-if lines are on file (`results.tsv` row E069c).
  What supports it: K17 at L = 12 on 23 seeds, the first reset at L = 17 on 10 seeds (E070), a number from
  the couplings that orders the seeds (+0.87). **Checked 2026-12-18 17:56 (E072): the longer persistence at W = 10 is
  not the conservation of the P1's total S_z** (that part is at most 4 %). The Theorist's S(m) lines for the
  chain are dropped (they fail at L = 12); its C(l) lines stay, and it is writing the final form (E074).
  Size (E071): the persistence falls with size at both W and the gap stays near 0.25 up to L = 13; what
  it is at L = 17 is what the chain would measure. Code and cost: **answered 2026-12-18 17:27 by the dynamite arm (E073, `reports/E073_dynamite.md`):
  no code change is needed.** The per-trajectory records exist in default or chunk mode (batch mode, used
  by the July GPU runs, stores only averages and would make the run worthless); independent draws come from
  two config keys (`reset_seed_policy: per_trajectory` and a distinct `cycle_index` per cycle; different
  initial-state ranges per W); chaining with the existing driver, 120 configs, about 23 GB of states if
  all are kept. Cost by the sweep's measured rate: about 3 600 core-hours, 8 300 as the ceiling on packed
  nodes; 30 to 40 hours of wall time for ten cycles; GPU not usable today. Cycle 1 has to be rerun (only
  50 states per seed on disk). A local chain at L = 9 passes. The snapshot run of E062 is its second choice. If you want the
  chain, the plan is the dynamite arm's to write in its window after your word; I start nothing.

- **2026-12-18 17:15, update to the item below: two of the three results are in (E068, E070), both `keep`.** The click
  correlation separates W = 10 from W = 0 at L = 12 on new seeds (persistence: 23 of 23) and at L = 17 at
  the first reset (10 of 10 seeds, same cooling frequency). With the probability of + stored per
  trajectory its error at L = 17 is 1e-4 from 50 states. So a chain run for its click record looks
  affordable and has a statistic that works at L = 17; what it would decide, and its lines, are with the
  Theorist (E069). Still to come: E069 and E071 (how the persistence changes with size).

- **2026-12-18 17:09, E066 is in (K18) and the choice of the next cluster run is yours again; I would wait for three
  short tier A results first (E068, E069, E070).** Where it stands:
  - *The chain of ten cycles, for its energy record: no.* At L = 17 the second cycle takes 0.78 of the
    first at W = 0 and W = 10 alike, as at L = 12. By the Theorist's own rule (E064) the energy record of ten
    cycles would not tell the two apart.
  - *The chain of ten cycles, for its click record: open.* At L = 12 a + outcome is followed by more +
    outcomes in every seed, more so and for longer at W = 10 (K17), and two seeds on file at L = 17 show the
    same sign. E068 (new seeds), E069 (theory) and E070 (L = 17 data on disk) are running on this. If it
    holds, a chain that stores the probability of + at every reset per trajectory needs far fewer
    trajectories than the Theorist counted.
  - *The snapshot run of E062* (how much of the mark is population at L = 17, about 1 500 core-hours by
    the Theorist's estimate) is the Theorist's first choice if the chain is not run.
  - *Noticed after the fact:* at cooling frequencies of 1 and 2 MHz the clean bath does give more in the
    second cycle than the disordered one (0.93 against 0.78). A chain at a slow drive might separate W by
    its energy. Not tested.
  - *New caveat:* every sweep and July run uses the same 50 reset draws for all seeds. A chain started
    from these states with the same labels would carry that.

- **2026-12-18 16:56, the Theorist has changed its own recommendation for the next cluster run (E064).** It no longer
  asks for the chain of ten cycles unconditionally. Order it now proposes: (1) a check on existing L = 17
  data, running now as E066 (tier A, dynamite): the bath energy given up in cycle 2 over cycle 1; (2) the
  ten-cycle chain only if that ratio separates W = 0 from W = 10 or is high at both; (3) otherwise the
  snapshot run of E062 first, and the many-cycle question followed exactly at L ≤ 14. A hundred cycles at
  L = 17 would be 100 to 200 thousand core-hours by its estimate and it does not ask for that. Nothing for
  you to decide until E066 is in.

- **2026-12-18 16:48, bears on the first choice below (the chain of ten cycles).** E061 (K16), exact at L = 12: the
  energy given up in cycle 10 is 0.27 to 0.40 of cycle 1 at both W, so both of the Theorist's energy lines
  for the chain (W = 10 below a half, W = 0 above a third) hold at once and decide nothing; W = 0 and W = 10
  part only near 30 to 100 cycles, and the other way round. This is L = 12, not L = 17. The Theorist has
  been asked (E064) whether the chain needs more cycles or another statistic. I would wait for its answer
  before asking the dynamite arm for a plan.

- **2026-12-18 16:30, for your information: E037 ran 53 minutes, over the 30 minute limit of tier A.** The
  density-matrix arm timed one L = 14 job alone and then ran four at once; it also ran to L = 14 where the
  task named L = 7 to 12. Local only, nothing overwritten. The arm reported it itself. E061 is sent with
  the instruction to time four jobs in parallel first and to stop at 30 minutes.

- **2026-12-18 15:44, the decision that now holds up the dynamite arm: the next cluster run.** The sweep is finished
  and the arm is idle. The Theorist's ranked proposal is `reports/E060_theorist.md` section 4 (also the
  dated box at the top of Obsidian `Questions.md`). Its first choice: **a chain of ten cooling cycles at
  4.0 MHz with independent reset draws, storing the outcome of every reset and the energy per cycle for
  every trajectory, and the state after cycles 1, 2, 5, 10**; seeds 309, 310, 312, 315, 317, 311, 314;
  W = 0 and 10; 100 to 200 trajectories per seed and W; its estimate 10 to 20 thousand core-hours on CPU
  (not checked against `BENCHMARKS.md` by the arm). It decides whether cooling stops once the slice is
  used up, and whether a reset erases what earlier resets wrote (K11 at L = 17). Probes from the saved
  states are a second stage, only if the first shows a change. It needs a change to the simulation code
  (per-trajectory outcome record, independent draws) and has no plan: if you want it, ask the dynamite
  arm for a plan in its window. Second, changed 2026-12-18 16:39 (E062): the lifetime run is withdrawn as a waiting run. In its place the Theorist
  proposes a snapshot: spectra 20 and 60 μs after one cycle with the NV decoupled, seeds 309, 310, 312, 315,
  317, W = 0, 5, 10, the saved states, about 1 500 core-hours by its estimate (not checked by the dynamite
  arm; whether the pipeline can evolve with the NV decoupled without a code change is not checked either).
  It asks how much of the mark of K12 is population at L = 17. Wrong-if lines in `reports/E062_theorist.md`
  section 1. Dropped by
  the Theorist: the four-seed test of E056. The items below are older.

- Done 2026-12-18 14:20: the two D2 tasks were rerun and completed; D2 is at 9000 of 9000.
- **2026-12-17 23:20, the Theorist's headline note after tonight (E051): `reports/E051_theorist.md`, also the
  third boxed paragraph at the top of Obsidian `Questions.md`.** Eight sentences, each tied to a finding and
  marked keep, claim or post hoc. Two decisions in it are yours. (1) **Order of the next tier B run.** The
  Theorist now ranks first a bias-free chain of about 10 cycles (fresh reset draws, per-trajectory records)
  with the ±X probe at and away from the cooling frequency after 1, 2, 5 and 10 cycles: K9 is one cycle, the
  paper's question is many, and the only many-cycle evidence is the production chain that N6 voids. This
  contradicts its own E036 ("lifetime first"); it says so. (2) **The lifetime-run spec (E036) needs four
  changes:** probe at the cooling frequency and at one or two frequencies away from it; at W = 0 the
  question becomes whether the broad change relaxes to the 1.02 that the removed energy pays for; weakly
  tilted realizations only; waiting times below the 200 μs of the probe are not resolved. Neither run has
  a plan; the dispatcher starts neither.
- **2026-12-18 14:51, one more requirement for that chain, from E042 and E054 (K11).** The recorded mean echo is
  exactly the Born average over outcome histories, and the order of the outcomes is lost in it. To see at
  L = 17 whether older outcomes are forgotten per reset, the chain has to store the outcome bit of every
  reset for every trajectory, with independent reset draws (N6), and the Theorist asks for one arm with a
  reset every second period to split loss per reset from loss per time (`reports/E054_theorist.md`
  section 7). Storing per-trajectory records is a change to the simulation code: tier B, your decision.
- **2026-12-18 15:12, a four-seed run the Theorist names to test what sorts the seeds of K12 (E056, test B).** One
  cooling cycle at two frequencies with the field spectrum at W = 10 for seeds 376, 320, 332, 398, where
  "share of configurations with no field on the NV" and "largest coupling" predict opposite groups. New
  cluster runs: tier B, no plan, your decision.
- **2026-12-17, echo against the outcome history at L = 17 (E032's prediction) needs a new run, tier B.**
  The existing `cool_cycle` chains cannot test it: they store only init-averaged curves, and their reset
  draws are reused, which leaves only the histories (+, +, …) and (−, −, …) (E034, under N6). Needed: cycles
  1 to 5 per trajectory with a fresh `reset_seed_offset` per cycle, r312 and r313, 500 trajectories; in
  August a traj_conv pair took about 60 min. No plan exists; ask the dynamite arm for one if you want it.
  A small-L local version needs config only but is not tier A (E039): 1.7 h at L = 9, 7.5 h at L = 11 in one
  process, configs in `sim_configs/local_e039/`, not run; it runs only on your word. The exact route at
  L = 7 goes through the density-matrix arm (E042, after the Theorist's prediction E040), which also waits
  for "continue E025".
- **2026-12-17, any curve from the production `cool_cycle` chains at cycle 3 or later is a mixture of two
  locked outcome histories with wrong weights** (r312: all-plus weighted 0.126 instead of 0.019 at cycle 3).
  Cycle 2 and every single-reset run are clean. Worth keeping in mind for old notebooks.
- **2026-12-17, the hole-lifetime run (tier B, no plan): a spec is ready for you to read,
  `reports/E036_theorist.md` (also in the vault under `reports/`).** Main points: wait with the NV decoupled;
  with the drive left on nothing can change at any size, which is what K4 saw; L = 13 has less than one
  level per burn window, so the run belongs at L = 17, from the D1 states that are already saved; W = 0 is
  the control that lets the run fail. If you want it, ask the dynamite arm for a plan in `plan.md`; the
  dispatcher does not start it.
- **2026-12-17, headline, the Theorist's update after today's results (E035; full text at the top of Obsidian
  `Questions.md`).** Unchanged: Q5 is the question, the hole-lifetime run at L = 13 to 17 comes first, "a
  hole means localization" is not the headline, the echo stays the second thread. Changed: (1) Q5 has a
  first answer, C6: one cycle does not cool the bath as a whole; five seeds show a slice at ω_c, four a broad
  tilt that the removed energy cannot pay for. Not blind, waits for the calibrated test E031. (2) The echo is
  now seen at L = 17 in the second code (K8), but only per reset outcome; without read-out it cancels to
  below 1 % after one reset (E030), so an experiment without single-shot read-out sees nothing unless the
  remainder grows over many resets. New caution for the lifetime run: in a closed system the part of the
  hole that sits in conserved populations cannot refill at any size, so the run has to separate it from the
  part in coherences or it repeats K4. A measurement spec is being written (E036). The decision on the
  headline is yours.
- **2026-12-17: to restart the density-matrix arm, type "continue E025" in its window.** The arm will not take the dispatcher's word for it, which is right. Everything queued for that arm (E025, then the scan of T′ − T with the prediction E024 on file) waits on this.
- Done 2026-12-17: block D2 (F8) decided by you in the dynamite session; first half submitted in the evening, second half at 22:24, so every submission of the sweep is on the cluster. With that the
  dynamite arm is no longer parked; E005 (report, clean figure, figures for N6, I5, N5) is back with it.
- New 2026-12-16, from the literature pass (E015), no action required but worth a read by you: De Luca and
  Rosso, PRL 115, 080401 (2015), hole burning in a driven steady state as a sign of localization; Cakir and
  Takagahara, PRB 77, 115304 (2008), conditional bath squeezing by successive measurements. Both touch the
  novelty of the hole (Q2) and of the outcome-resolved echo (E014). Read in full by the Theorist (E016): the K2 formula and
  the outcome-resolved echo are already in the second paper; the echo with the non-selective reset and the
  lifetime of the hole were not found. This narrows what the paper can claim as new; see "Prior work" at
  the end of `AR Findings`.
0. Done 2026-12-16 17:30: the three agent sessions are back under their old names. Rule and status
   questions sent; replies pending. Open: whether each session kept its context.
1. Done 2026-12-16: go given; tier A standing approval written into `MBC_dynamite/CLAUDE.md` (gitignored, on
   disk only) and `MBC_density_matrix/CLAUDE.md` §8a (committed). If an agent's window shows a held message
   from the dispatcher, approve it there.
2. Confirm the headline (Obsidian `Todo.md` §0): the cooling limit (Q5) is the question, the hole lifetime (Q2)
   is the mechanism. **New input, 2026-12-16 (the Theorist's proposal after the prior-work reading, at the top
   of Obsidian `Questions.md`):** keep Q5 as the question and Q2 as the measurement; put the Q2 refill run at
   L = 13 to 17 first, because the lifetime of the hole after the burning stops is the one item the reading
   did not find in the literature and L = 7 cannot answer it (K4); do not lead with "a hole means
   localization" (published for driven steady states, contested, and a localized hole in only 2 of 10
   realizations here); carry the echo (Q4) as the second thread until the unconditional echo is seen at
   L ≥ 10 and in the second code. The refill run is tier B with no plan yet (table above); the dynamite arm
   can write the plan only after the sweep submissions are through, unless you say otherwise.
4. From the density-matrix agent: commit the 29 MB notebook `echo_vs_resets.ipynb` or not. (Obsidian Q4 is now
   up to date: the Theorist rewrote Q1 to Q5 in `Questions.md` on 2026-12-16 with today's results, E022.)
5. From the Theorist: whether to pursue the two-branch correlator test (rank 4); where the importance-sampled
   run with a no-reset tail is (it may already hold refill data); the Zotero collection is still nested under
   "T1 Problem".
