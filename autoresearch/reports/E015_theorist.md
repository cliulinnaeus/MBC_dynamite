# E015 (Theorist): second literature pass

**Added by E016 (same day):** every reference below was checked against the arXiv listing or the DOI; see the
last column of each table. All 15 rows are verified, none removed. The K2 reference (arXiv:0904.0263, PRL 102,
237601) is verified too. Three statements of content in this file are corrected by the reading in
`E016_theorist.md`; the text here is left as written.

2026-12-16. Reading only. Web search with generic physics terms; no name, repository, path or number of ours
in any query.

## What I expect to be already known (written before searching)

| finding of ours | my expectation |
|---|---|
| K2, plateau of a driven spin in a static field per bath configuration | **Known physics.** A driven spin in a quasi-static field is the standard picture for the decay of Rabi oscillations and for spin locking; a plateau set by the ratio of drive to field should be in that literature in some form. I expect to find it pre-empted as a formula, not for this bath. |
| K4, echo train at multiples of the reset period, ratio about 0.3 | **Mechanism known, this setting probably not.** Periodic excitation writing a comb that rephases at the period is mode locking and the atomic frequency comb. I do not expect a paper with a reset ancilla and an interacting bath showing a train and its decay. |
| E014, echoes of opposite sign in the two reset outcomes that cancel in the average | **Half known.** That a measurement of a central spin narrows or structures the bath distribution, depending on the outcome, is known (measurement-based narrowing of a nuclear bath). I do not expect to find the statement that the two outcomes carry opposite echoes that cancel. |
| Hole follows the drive frequency (weak seeds) | **Known.** Resonant transfer at the dressed frequency (Hartmann–Hahn, spin locking) is textbook; a hole at the drive frequency in the bath spectrum is the expected consequence. Refill times in dipolar baths: known experimentally as spectral diffusion. |

## Result

**How far this goes.** 17 web searches and 6 abstract pages. **Nothing was read in full in this pass.**
"Abstract" = I have the abstract page. "Search summary" = I have only what the search returned, which is weaker.
"In vault" = a note exists from the first pass; not re-read. Not finding a paper in 17 searches is weak
evidence that it does not exist.

### Topic 1: an echo or revival at the reset period

**Not found.** No paper in this search reports an echo at the reset period for one periodically reset spin in
an interacting bath. The mechanism has close relatives (first pass: mode locking, atomic frequency comb).

| reference | shows | system, size | bears on | read | reference check (E016) |
|---|---|---|---|---|---|
| Kumar, Lazarides, Ala-Nissila, "Coherence-controlled quantum Zeno dynamics from exact reset maps", arXiv:2603.27619 (2026) | Exact stroboscopic resets of the environment; Zeno law with decay rate linear in the reset interval; anti-Zeno windows at finite interval | Quadratic (non-interacting) fermions or bosons; one level on a semi-infinite chain | Closest formal framework to our reset. Reports no echo at the period and has no interactions, so it neither supports nor pre-empts D1 or K4 | abstract | verified (arXiv listing: title, authors, 29 Mar 2026; no journal reference) |
| Liu, Tornow, Kessler, Barkai, "Fractionally quantized recurrence detection times in monitored quantum many-body systems", arXiv:2401.09810, PNAS 2026 | Recurrence times of interacting spin systems under repeated measurements, tied to dark states; run on a quantum computer | Interacting spins, small; size not in the abstract | Same family (stroboscopic monitoring, outcome-conditioned returns). Does not pre-empt K4; relevant language for E014 | abstract | verified (arXiv listing; journal reference there: Proc. Natl. Acad. Sci. U.S.A. 123 (22) e2529694123 (2026), DOI 10.1073/pnas.2529694123) |
| Kofman, Kurizki, "Frequent observations accelerate decay: the anti-Zeno effect", arXiv:quant-ph/0102002 (2001) | Interrupting the evolution every τ broadens the system's line by about 1/τ; the decay rate is the overlap of that line with the bath spectrum | General two-level system and reservoir | Supports C4 (the probe resonance is Fourier-limited by the cycle length) and the golden-rule reading of the cooling ratio; says nothing about an echo | search summary | verified; journal added: Z. Naturforsch. A 56, 83 (2001) |
| Lloyd et al., "Quasiparticle cooling algorithms", arXiv:2404.12175 | Cooling by resonant transfer to auxiliaries that are reset; kinetic theory; time dependence of the coupling matters most | Spin chains with reset auxiliaries | Context for the cooling limit (Q5). No echo | in vault | verified; corrected: full title "Quasiparticle cooling algorithms for quantum many-body state preparation", authors Lloyd, Michailidis, Mi, Smelyanskiy, Abanin |
| Greilich 2006, 2007 and the mode-locking theory notes | Periodic excitation writes a comb in the precession frequencies that rephases before the next pulse | Electron spin ensembles in quantum dots with nuclear baths | Still the closest pre-emption of the **mechanism** of D1 and K4; different excitation (optical pulse, not reset), ensemble not single spin | in vault | verified by DOI (Science 313, 341 (2006), 10.1126/science.1128215; Science 317, 1896 (2007), 10.1126/science.1146850) |

### Topic 2: hole burning and refill in disordered or dipolar spin baths

**Hole at the drive frequency and its link to localization: known. A refill time for a dipolar electron-spin
bath: not found as a number.**

| reference | shows | system, size | bears on | read | reference check (E016) |
|---|---|---|---|---|---|
| De Luca, Rosso, "Dynamic nuclear polarization and the paradox of quantum thermalization", PRL 115, 080401 (2015), arXiv:1503.08181 | The steady state of driven interacting electron spins depends on whether the eigenstates are ergodic: spin temperature on the ergodic side, a hole-burnt spectrum on the localized side; the two are separated by a many-body localization transition tuned by the interaction | Small driven dipolar electron-spin systems with a bath; size not in what I saw | **Pre-empts** our Q2 framing (hole burning as a diagnostic of localization) in a driven steady state. Ours differs: reset probe, no continuous drive on the bath, time-resolved | search summary | verified (arXiv listing and DOI 10.1103/PhysRevLett.115.080401) |
| Caracciolo, Filibian, Carretta, Rosso, De Luca, PCCP 18, 25655 (2016), arXiv:1603.08620 | Exact EPR spectrum under irradiation with dipolar interactions: broad depolarisation around the irradiated frequency, spectral diffusion from the dipolar coupling alone, spin temperature valid at usual concentrations | Dipolar electron spins; 12 spins according to the search summary, not in the abstract | Supports N1 and the "hole at the drive frequency" reading after E010; warns that with strong coupling the hole is broad and thermal-like, which fits "a hole alone proves nothing" | abstract | verified (arXiv listing, DOI 10.1039/C6CP05047F) |
| Maimbourg, Basko, Holzmann, Rosso, "Bath-induced Zeno localization", arXiv:2009.11784 | A hole-burnt spectrum can come from the coupling to a bath (Zeno), with ergodic eigenstates | Driven dipolar spins with a bath | **Contradicts** reading a hole as evidence of localization. Supports our standing caution | in vault | verified; journal added: Phys. Rev. Lett. 126, 120603 (2021) |
| El-Ella, Huck, Andersen, "Continuous microwave hole burning and population oscillations in a diamond spin ensemble", PRB 100, 214407 (2019), arXiv:1909.01050 | Burnt holes up to three orders of magnitude narrower than the inhomogeneous line, width dependent on detuning | Experiment, diamond with substitutional nitrogen and NV, macroscopic ensemble | Supports that narrow holes exist in this material. No hole lifetime or refill time in the abstract | abstract | verified (arXiv listing, DOI 10.1103/PhysRevB.100.214407) |
| Belthangady 2013 and Yoon 2026 | NV spin-lock signal drops when its dressed frequency matches a P1 resonance; repeated transfer polarizes the P1 and saturates | Experiment, NV plus P1 | Supports "the hole follows the drive frequency" as the expected consequence of resonant transfer. Saturation with the number of cycles is the experimental face of Q5 | in vault | verified: Belthangady et al., PRL 110, 157601 (2013), arXiv:1211.2749 (published title "Dressed-State Resonant Coupling between Bright and Dark Spins in Diamond"; the arXiv title says "Polarization Transfer"); Yoon, Oh, Kim, Lee, Choi, arXiv:2602.17074 |

### Topic 3: outcome-dependent dynamics after a projective reset that cancel in the average

**The mechanism is known for nuclear baths without interactions. The cancellation statement was not found.**

| reference | shows | system, size | bears on | read | reference check (E016) |
|---|---|---|---|---|---|
| Çakır, Takagahara, PRB 77, 115304 (2008), arXiv:0801.1723 | Successive measurements of the electron spin: bunching of outcomes, **revival of the electron spin state**, nuclear state squeezed by conditional measurement or postselection (purity rises) | Electron in a quantum dot with a nuclear spin bath, theory | **Pre-empts the mechanism of E014** (the outcome structures the bath, the central spin revives). No reset, no interacting bath, no opposite-sign statement in the abstract | abstract | verified (arXiv listing, DOI 10.1103/PhysRevB.77.115304) |
| Dasari et al., Nat. Commun. 13, 7527 (2022), arXiv:2108.09826 | Selective measurements make the bath evolution conditional on the outcomes; at anti-Zeno intervals the outcomes are correlated and the bath is purified for a long time; contrasted with non-selective measurements that leave the bath alone | NV probe, nuclear bath, experiment and theory; bath non-interacting | Pre-empts the selective against non-selective distinction that E014 rests on. Supports reading the spread jump of E013b as conditional and not ensemble physics | in vault | verified by DOI 10.1038/s41467-022-35045-3 and arXiv listing |
| "Extending qubit coherence by adaptive quantum environment learning", arXiv:1911.12192 | Each outcome updates the distribution of the bath field by an outcome-dependent factor; adaptive choice of settings narrows it | NV with a dilute nuclear bath, theory | Supports the algebra of E014 (outcome multiplies the configuration weights) | search summary | verified; authors added: Scerri, Gauger, Bonato; DOI 10.1088/1367-2630/ab7bf3 (New J. Phys.) |
| Dréau et al., "Probing the dynamics of a nuclear spin bath in diamond through time-resolved central spin magnetometry", arXiv:1406.5077 | Post-selection on the read-out narrows the bath field; its later evolution is followed in time | Single NV, nuclear bath, experiment | Supports that the conditioned bath state can be followed as it relaxes; a template for measuring our survival factor g | search summary | verified; journal added: Phys. Rev. Lett. 113, 137601 (2014) |
| Coish, Fischer, Loss, "Free-induction decay and envelope modulations in a narrowed nuclear spin bath", arXiv:0911.4149 | Dynamics of the central spin once the bath has been narrowed | Quantum dot, theory | Context for the residual echo after the static part cancels | search summary | verified; journal added: Phys. Rev. B 81, 165315 (2010) |

### K2 (not one of the three topics)

Dobrovitski, Feiguin, Hanson, Awschalom, PRL 102, 237601 (2009), arXiv:0904.0263: decay of Rabi oscillations
by a dipolar-coupled spin bath; neither exponential, Gaussian nor power law; non-monotonic in the coupling
inside the bath. Abstract only. It does not state our plateau formula. I did not find the formula in any
abstract. I still expect it is known, since it follows in two lines from a static field; this pass does not
confirm that.

## Expectation against what was found

| finding | expected | found |
|---|---|---|
| K2 | known physics | Not confirmed either way. Nearest: Dobrovitski 2009 (dynamic bath, no plateau in the abstract) |
| K4 and D1 | mechanism known, setting not | As expected. Mechanism: mode locking (first pass). Setting: nothing found |
| E014 | half known | As expected, and more pre-empted than I thought: revival of the central spin from outcome-conditioned bath states is in Çakır and Takagahara 2008. The opposite-sign cancellation and the residual echo from bath dynamics were not found |
| hole follows the drive | known | As expected. And the link between hole burning and localization is already made, for a driven steady state (De Luca and Rosso 2015), with a counter-argument (Maimbourg 2021) |
| refill time | known experimentally as spectral diffusion | **Not found as a number** for a dipolar electron-spin bath. Open |

## What this changes for the paper

- Hole burning as a localization diagnostic is not new. What could be new is the time-resolved version with a
  reset probe: lifetime of the hole after the resets stop, and its dependence on disorder.
- The outcome-resolved echo should be written as an instance of measurement-conditioned bath states, citing
  the 2008 and 2022 papers, with our addition stated narrowly: reset instead of read-out, an interacting
  bath, exact cancellation of the static part, and a residual that measures bath dynamics.
- The echo train at the reset period remains without a direct precedent in this search.

## Limits

- Abstracts and search summaries only. Every "supports" and "pre-empts" above is provisional until the paper
  is read.
- Author lists and journal references are given only where an abstract page confirmed them.
- Generic terms only in the queries; no name, path or number of ours was sent.
