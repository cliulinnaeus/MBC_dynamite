# E016 (Theorist): the papers E015 leans on, read in full, and a check of every E015 reference

2026-12-16. Reading only. Generic search terms and public identifiers only; nothing of ours in any request.

## Prediction, written before reading

- **De Luca and Rosso 2015 (arXiv:1503.08181):** I expect **"same idea, different regime"**. Same idea: a hole-burnt
  spectrum against a spin temperature as the sign of localized against ergodic eigenstates. Different regime: a
  steady state under a continuous drive with relaxation to a lattice, against our reset probe and time domain.
- **Çakır and Takagahara 2008 (arXiv:0801.1723):** I expect **"our finding is a special case of theirs"** for the
  static part of E014 (an outcome reweights the bath configurations and the central spin revives when the second
  evolution time equals the first). I expect them not to have the cancellation between outcomes, the reset, or an
  interacting bath.

## Result

**What I read.** Downloaded the arXiv PDFs and read them myself.

| paper | read |
|---|---|
| De Luca, Rosso, arXiv:1503.08181v2 | main text in full; supplement sections I to IV and appendices A, B (start); appendix C not |
| Çakır, Takagahara, arXiv:0801.1723v1 | in full, 21 pages, appendices included |
| Caracciolo, Filibian, Carretta, Rosso, De Luca, arXiv:1603.08620v2 | in full, 8 pages |
| Maimbourg, Basko, Holzmann, Rosso, arXiv:2009.11784v3 | main text in full; of the supplement only the contents and the first two pages |

**Predictions.** Both held. De Luca and Rosso: same idea, different regime. Çakır and Takagahara: the static
part of E014 is a special case of theirs. The second paper pre-empts **more** than I predicted (three items,
below).

### 1. De Luca and Rosso 2015: verdict "same idea, different regime"

- **Model.** Electron spins only. Their Eq. (1): Zeeman term with site fields ω_e + Δ_i plus H_dip; Eq. (3):
  H_dip = Σ A_ij (S₊ⁱS₋ʲ + c.c.), **flip-flop only**, A_ij Gaussian with variance U²/N for all pairs (their
  "mean field approximation"), Δ_i equally spaced over Δω_e = 108 MHz. Microwaves on **all** spins,
  2ω₁ Σ S_x cos(ω_MW t). Lattice bath with T₁ = 0.25 to 4 s and dephasing T₂ = 10⁻⁶ s, as a master equation
  for the occupations of the exact eigenstates, rates Eq. (4a), (4b).
- **Size.** N = 12 by exact diagonalization (Fig. 3); a random-matrix toy model for N = 64 (Eq. 5, Fig. 4).
- **Quantity.** The stationary polarization of each spin against its Zeeman frequency, P_e(ω), "dubbed EPR
  spectrum".
- **Closest statement.** Page 3, after Fig. 3: "For weak interactions, the hole burning shape […] is
  recovered. Instead, in presence of strong dipolar interactions, we show that all electrons rearrange
  according to the spin temperature profile". Same page: the spin temperature falls "up to a point where the
  system approaches the many-body localization (MBL)". Concluding remarks: the work "candidates DNP as a good
  ground for the direct observation of the MBL transition".
- **What ours has that theirs does not.** A hole in the spectrum of the field seen by one probe spin (theirs
  is a polarization profile of the driven spins themselves). One probe spin that burns through its coupling,
  with a reset; no drive on the bath and no lattice (theirs is a steady state held by microwaves against
  T₁). Any time dependence: no lifetime, no refill. The Ising part of the dipolar coupling. Real positions.
- **What exactly is pre-empted.** The statement "hole-burnt profile = localized side, thermal-like profile =
  ergodic side, and the profile can be used to find the transition". **Not** pre-empted: the lifetime of a
  hole once the burning stops, which is our Q2 as a measurement.

### 2. Caracciolo et al. 2016: verdict "same idea, different regime"

- **Model.** Their Eq. (4), (5): H_dip = Σ U_ij [4S_zS_z − (S₊S₋ + S₋S₊)], the secular dipolar form with the
  true angular factor. This is the **same structure and the same ratio of Ising to flip-flop as our P1–P1
  term**. N = 12 spins on a cubic lattice with periodic boundaries (Fig. 1), two concentrations (1.5 and
  15 mM), Gaussian site fields of width 108 MHz, microwaves on all spins, lattice T₁ = 1 s, about 600
  realizations. Master equation for eigenstate occupations, Eq. (9) to (11).
- **Quantity.** A spectral function, not a polarization profile: Eq. (19) to (23), the Fourier transform of
  the spin–spin time correlation in the stationary state. This is the closest object in the literature to
  our S₁(ω), which is also a correlation spectrum evaluated in the state the burning left behind.
- **Closest statement.** Section IV: "in the low-concentration sample, a hole burning modifies the spectrum
  around the microwave frequency"; "in the case of high-concentration, microwaves affect the whole EPR
  spectrum even at very low intensity". Section V: "the transition separating hole burning and
  spin-temperature scenarios can be identified with a many-body localization", and the spectrum is proposed
  as "an additional and important tool to detect and investigate this transition". Also Section V: no
  phenomenological term was added, so spectral diffusion "can be directly put in relation with dipolar
  interactions".
- **What ours has that theirs does not.** As for paper 1: one probe spin and a reset in place of a steady
  drive, a closed bath, the time after the burning, and anything resolved by outcome. Ours is also larger
  (16 bath spins against 12) and uses random positions.
- **What exactly is pre-empted.** A hole at the drive frequency in a correlation spectrum of secular dipolar
  spins with disorder, at exact-diagonalization size, and its reading as the localized side. This is nearer to
  N1 than paper 1 is.

### 3. Çakır and Takagahara 2008: verdict "our finding (static part of E014) is a special case of theirs"

- **Model.** Two electrons in a double dot reduced to a two-level system, their Eq. (36): H = J S_z + r δh_z
  S_x, with δh_z the hyperfine field of the nuclei, static and Gaussian distributed (Eq. 41). **This is our
  tilt Hamiltonian**: a fixed field along one axis and a random static field along a perpendicular one. Single
  dot version, Eq. (85): H = (B_e + h_z) S_z with the electron prepared and measured along x. Nuclear bath
  without interactions; its relaxation enters only as a diffusion equation for the field (Eq. 58). No finite
  size: a continuum of field values.
- **Protocol (Fig. 5).** Initialize the electron, let it evolve for τ, measure it, **initialize again**, repeat N
  times, then evolve for t and measure. So measurement followed by re-initialization, which is our reset.
- **Quantity.** Outcome statistics, the nuclear state conditioned on the outcomes, the probability of finding
  the initial electron state after a further time t, the nuclear purity.
- **Closest statements.**
  - Section II B, Eq. (39) and (44): the long-time probability is ½⟨h²/(h² + J²)⟩. **This is the K2 plateau
    formula** (our c_pred is one minus twice this). They cite it to earlier work on the same qubit (their
    refs. 6 and 24, which I have not read) and give the approach to it, a t^(−3/2) power law.
  - Section III A, Eq. (53), (54): the nuclear state after k singlet and N − k triplet outcomes is the initial
    distribution times |α_n|^(2k)|β_n|^(2(N−k)), with |β_n|² = [h²/(h² + J²)]·sin²(Ω_n τ). **This is the
    reweighting of E014, with the tilt included.**
  - Section III B, Eq. (60): after one measurement "the spectrum of the HF field becomes" a Gaussian times
    (1 ± cos hτ), "corresponding to either singlet(+) or triplet(−) outcome". **The two outcomes carry combs
    of opposite sign.**
  - Section IV A, Eq. (66) to (68): the conditioned state gives "revivals at t = nτ (n = 1, 2, …) with a
    decreasing amplitude", ½ + C(2N, N−n)/[2·C(2N, N)]. For one prior measurement that is ¾ at t = τ, which is
    the full-tilt limit of my E014 formula.
  - Section III B, Eq. (61): with diffusion of the field over a waiting time T the comb is damped by a factor
    that depends on τ; "the period of modulation ≃ 1/τ induced in the nuclear field spectrum affects the speed
    of diffusion".
- **What ours has that theirs does not.**
  - The **unconditional** echo (D1: an echo with the exact non-selective reset). In their static model the
    two outcome distributions of Eq. (60) add up to the original one, so the unconditional revival is zero.
    They do not say this; they treat post-selected sequences only (Section IV: "we consider the case where
    all measurement outcomes are singlets").
  - The statement that the outcome echoes cancel, and that what is left measures the motion of the bath.
  - A bath that interacts through a Hamiltonian. Theirs relaxes by a phenomenological diffusion term.
  - The revival worked out with the fixed field present (they set J = 0 for the revival; the conditional state
    of Eq. 54 is general).
  - Cooling of the bath and the energy bookkeeping.
- **What ours does not add, against what I wrote in E015 and E014:**
  - "No reset" in the E015 table is **wrong**. They re-initialize after every measurement.
  - The comb with opposite sign in the two outcomes is theirs (Eq. 60), not ours.
  - The K2 plateau formula is in this paper (Eq. 44) and older. My E015 line "not confirmed either way" is
    superseded: **K2 is known as a formula.** What stays ours is the check on a dipolar bath at L = 17.
  - A train of revivals at multiples of the period exists in their model for post-selected sequences. So
    "no precedent for an echo at the reset period" in E015 must be narrowed to "no precedent for the
    **unconditional** echo and its train".

### 4. Maimbourg et al. 2021: verdict "same idea, different regime", and it argues against the inference

- **Model.** Same secular dipolar Hamiltonian (their Eq. 1, 2), Gaussian couplings of variance U²/N, N = 10,
  parameters chosen so that the eigenstates are ergodic. Each spin is coupled to its own vibrational bath
  (Eq. 3). The new element is a master equation without the secular approximation, with jump operators that
  are local in space (Eq. 6 to 8). Microwaves on all spins.
- **Quantity.** Stationary EPR spectrum (Eq. 11), and the entanglement of the eigenstates of the steady state.
- **Closest statement.** Page 2: "we compute the EPR spectrum and show a crossover from a spin-temperature to
  a hole-burning shape. We interpret this crossover as a manifestation of a bath-induced Zeno localization".
  Page 3: the spectrum "develops a hole burning similar to the one already observed when H_S has MBL
  eigenstates, although H_S eigenstates are ergodic for our parameters".
- **Bearing on us.** A hole does not prove localized eigenstates. Their mechanism needs frequent local jumps
  on every spin; our bath is closed and only the probe is measured, once per cycle, so their mechanism is not
  ours. The caution is the same as our own: N1 finds the hole at W = 0 too.

## So what exactly is pre-empted

| our item | status after reading |
|---|---|
| Q2 as an idea: a hole against a thermal-like spectrum tells localized from ergodic | **Pre-empted** (papers 1 and 2), for a steady state under a continuous drive on all spins with a lattice. Contested by paper 4 |
| Q2 as a measurement: how long the hole lives after the burning stops, against disorder | **Not in any of the four.** All four are steady states |
| N1, hole at the drive frequency in a correlation spectrum of dipolar spins | Pre-empted in kind (paper 2, N = 12). Ours: burnt by one reset probe, closed bath, N = 16 |
| K2, plateau formula | **Known** (paper 3, Eq. 44, and earlier work it cites) |
| E014, opposite combs in the two outcomes and the revival they give | **Pre-empted** (paper 3, Eq. 54, 60, 66), including the re-initialization |
| E014, cancellation in the unconditional average | Follows in one line from paper 3, Eq. (60). Not stated there |
| D1, an echo with the non-selective reset; K4, its train | **Not pre-empted.** Zero in the static model of paper 3; needs bath dynamics |
| survival factor g of E014 | Paper 3 has a phenomenological counterpart (Eq. 61) that makes it depend on the period |

## A consequence worth a test (suggestion, not a result)

Paper 3, Eq. (61), says a finer comb is erased faster by the motion of the bath field. Our comb has period
2π/T in the NV splitting. If the same holds here, the outcome-resolved echo and the survival factor g should
fall as the reset period T grows, at fixed bath. The density-matrix period scans (T = 120 to 280 μs) already
exist; whether they resolve this is for that arm to say.

## Reference check of E015

All 15 rows and the K2 reference resolve to the titles and authors I wrote. **None removed.** Method: one
query to the arXiv listing for 17 identifiers, and the DOI registry for four journal articles.

- The two with 2026 dates were checked first. arXiv:2603.27619 exists (Kumar, Lazarides, Ala-Nissila,
  submitted 29 March 2026, no journal reference). arXiv:2401.09810 carries the journal reference Proc. Natl.
  Acad. Sci. U.S.A. 123 (22) e2529694123 (2026), DOI 10.1073/pnas.2529694123, in its own listing.
- Corrected or completed (details in the new column of E015): full title and authors for the cooling paper
  (arXiv:2404.12175); authors and journal for arXiv:1911.12192 (Scerri, Gauger, Bonato, New J. Phys.); journal
  references for Kofman and Kurizki, Maimbourg et al., Dréau et al., Coish et al.; the two titles of
  Belthangady et al. (arXiv against PRL).
- The reading-queue line I had marked "authors from memory" (arXiv:1602.01931) is confirmed: De Luca,
  Rodríguez Arias, Müller, Rosso, Phys. Rev. B 94, 014203 (2016).

## Limits

- Four papers read. The other eleven references of E015 are verified to exist as cited, and are still known
  to me from abstracts or search summaries only.
- Papers 1 and 4: supplements not read to the end.
- "Not in any of the four" is a statement about these four papers, not about the literature. The earlier work
  that paper 3 cites for the plateau formula is not read.
- Short quotations only, with section or equation; the wording is theirs, the reading of what it means for us
  is mine.
