# E080 (Theorist): does a strongly coupled P1 enter seed 313 as the 12th spin?

2026-12-18. Arithmetic on the NV–P1 couplings only (`E080_theorist_sizes.py`, numpy; no bath Hamiltonian,
no simulation). **Illustration grade.** The hypothesis under test is the density-matrix arm's (E079).

## 0. What would count, written before computing

"A strongly coupled spin enters at n = 12" holds if **both**:
1. the P1 added at n = 12 (index 12, the 12th draw) carries the largest |J₀ᵢ| of the n = 12 system, and its
   field alone, |J₀ᵢ|/4, is above ω/2 = 2 MHz at that size (it alone tilts the NV by more than 45°);
2. the mean tilt click probability f̄ = mean over configurations of ½ sin²θ rises by at least 0.10 from
   n = 11 to n = 12.

**It fails if** the largest coupling is carried by the same spin at n = 11 and n = 12, or f̄ rises by
less than 0.05.

What I knew already: in E069 (section 4.1) I found that the largest coupling of 313 at L = 17
(J₀ᵢ/4 = 8.1 MHz) is not among the first 11 P1. I did not know at which n between 12 and 16 it enters.

## 1. Result: yes, by both marks

The n-spin system is the first n P1 of the L = 17 draw with every coupling multiplied by 16/n (the density
of P1 is fixed). Checked against the realization files for n = 7 to 13: agreement to 3e-14 MHz.
**Correction:** in E069 (4.1) and E074 (L1) I wrote the factor as 17/L. It is 16/n: 1.45 at L = 12, not 1.42.

**313.** Largest and second largest |J₀ᵢ|/4 (MHz) with the index of the P1; f̄ = mean tilt click
probability; "phase kept" = the same with the precession phase at T = 200 μs; exact p₊ at the first
read-out from E079.

| n | L | largest (index) | second (index) | f̄ | phase kept | Q0 | Q10 | exact p₊, W = 10 / W = 0 |
|---|---|---|---|---|---|---|---|---|
| 7 | 8 | 2.43 (4) | 1.38 (7) | 0.251 | 0.265 | 0.120 | 0.166 | 0.322 / 0.297 |
| 9 | 10 | 1.89 (4) | 1.07 (7) | 0.212 | 0.219 | 0.115 | 0.154 | 0.249 / 0.288 |
| 10 | 11 | 2.29 (10) | 1.70 (4) | 0.250 | 0.251 | 0.129 | 0.175 | |
| **11** | **12** | **2.08 (10)** | 1.54 (4) | **0.235** | 0.225 | 0.129 | 0.173 | **0.288 / 0.308** |
| **12** | **13** | **10.84 (12)** | 1.91 (10) | **0.480** | 0.478 | 0.0004 | 0.093 | **0.480 / 0.486** |
| **13** | **14** | **10.00 (12)** | 1.76 (10) | **0.477** | 0.478 | 0.0006 | 0.092 | **0.483 / 0.483** |
| 16 | 17 | 8.13 (12) | 1.43 (10) | 0.466 | 0.468 | 0.0012 | 0.089 | 0.46 (dynamite, E070) |

- **Mark 1 holds:** the 12th P1 carries the largest coupling from n = 12 on, 10.8 MHz, five times ω/2.
- **Mark 2 holds:** f̄ rises by 0.245 from n = 11 to 12.
- **The jump of p₊ is where the numbers jump, and by the same amount.** From n = 12 on the tilt alone gives
  p₊ within 0.01 of the exact value: the NV is tilted almost fully whatever the 12th P1 points, so half
  of all read-outs are +. Below n = 12 the tilt gives 0.04 to 0.07 less than the exact p₊; the rest is
  quanta.
- The largest coupling also changes hands once before, at n = 10 (P1 4 to P1 10, 1.9 to 2.3 MHz). No
  jump of p₊ goes with it.

**312.** Nothing comparable.

| n | L | largest (index) | second (index) | f̄ | Q10 | exact p₊, W = 10 / W = 0 |
|---|---|---|---|---|---|---|
| 11 | 12 | 0.567 (9) | 0.551 (1) | 0.069 | 0.086 | 0.095 / 0.144 |
| 12 | 13 | 0.520 (9) | 0.505 (1) | 0.062 | 0.079 | 0.106 / 0.208 |
| 13 | 14 | 0.480 (9) | 0.466 (1) | 0.056 | 0.073 | 0.117 / 0.265 |
| 16 | 17 | 0.390 (9) | 0.379 (1) | 0.042 | 0.059 | 0.138 (dynamite, W = 10) |

- The two largest couplings are P1 9 and P1 1 from n = 9 to 16. P1 12 and 13 add 0.10 and 0.13 MHz. The
  tilt falls smoothly, by the factor 16/n only.
- The exact p₊ *rises* over the same sizes, at W = 0 from 0.14 to 0.26. That is not in the couplings to
  the NV. So the turn of 312's R between L = 12 and 14 is a change in the bath, not in the NV's
  surroundings.

## 2. What my number does not get

- Q0 and Q10 fall at n = 12 (Q10 from 0.17 to 0.09). The exact C(1; 1) at W = 10 **rises**: 0.166, 0.217,
  0.203 at L = 12, 13, 14. So Q10 fails across this step.
- With the phase taken as definite (the scale of E069, section 7), C(1; 1) is 0.55 of the scale at L = 12
  and 0.47 at L = 13: the same within the spread found there. So the step is consistent with the
  definite-phase reading and against the 0.2 share I had put into Q10. Post hoc.
- From L = 14 to 17 the scale barely moves (0.46 to 0.44) while C(1; 1) falls from 0.203 to 0.138. That
  fall is not in the couplings. It is the bath holding the field less well as it grows.

## 3. What should be read differently in E074

- **Every size series mixes two things for every seed:** one P1 more, and all couplings smaller by n/(n+1).
  From L = 8 to L = 17 the couplings fall by 16/7 = 2.3 at fixed W and fixed drive. A trend against L is
  also a trend against coupling strength.
- **313 below L = 13 is not the 313 of L = 17.** Only L = 13 and 14 are the same surroundings. The medians
  of E071 and E076 to E078 contain one seed that changes kind inside the series; its own P moves little
  (0.79, 0.80, 0.74 at L = 12, 13, 14, cycle 10), so the medians stand.
- **My line L1 loses its ground, and I change it.** I wrote: lag 2 keeps 0.95 at L = 17, so "even if every
  further lag lost as much, P = 0.86". E079 shows that is not how 313 loses: at L = 14 lag 2 keeps 0.957
  and lag 4 keeps only 0.744 (lags 1 to 4: 0.203, 0.195, 0.164, 0.151); at L = 13, 0.999 and 0.794. The
  loss comes after lag 2. L = 17 has the same lag-2 value as L = 14.
  - **L1, changed: 313 at W = 10, P at least 0.65. Wrong if below 0.5.** (Was: at least 0.75, wrong
    below 0.6.) Ground: 0.79 and 0.74 at L = 13 and 14 in the same surroundings, falling 0.05 per spin,
    with the lag-2 value at L = 17 equal to that at L = 14.
  - L2 (316: at least 0.6, wrong below 0.45) stays, with less under it than I thought (next point).
- L3 to L6 do not rest on 313.

## 4. The same check on the other seeds of the proposed run (not asked; same script)

| seed | largest \|J₀ᵢ\|/4 at L = 17 (index) | enters at | f̄ before → after | exact sizes with the L = 17 surroundings |
|---|---|---|---|---|
| 313 | 8.13 (12) | n = 12, L = 13 | 0.235 → 0.480 | L = 13, 14 |
| **316** | 5.94 (15) | **n = 15, L = 16** | 0.101 → 0.451 | **none** |
| **318** | 3.12 (16) | **n = 16, L = 17** | 0.139 → 0.322 | **none** (a first step at n = 12: P1 12, 0.061 → 0.179) |
| 311 | 1.63 (1) | from the start | smooth, 0.377 → 0.191 over n = 7 to 16 | all |
| 312 | 0.39 (9) | n = 9 | smooth | all from L = 10 |
| 309 | 0.31 (8) | n = 8 | smooth | all from L = 9 |

- **Three of the six seeds, the three with the largest click correlation at L = 17, get their character
  from a P1 that the small exact systems do not contain.** For 316 and 318 no exact size up to L = 14
  says anything about the seed as it is at L = 17.
- This fits E070: 313 and 316 are the two seeds with C(1; 1) of 0.14 and 0.17 at L = 17, and 316 is not
  special at L = 12 (C(1; 10) = 0.08).
- **Consequence for the proposal:** the lines for 313, 316 and 318 rest on L = 17 data (lag 1, and lag 2
  for 313) and not on the size series. The size series bears on 311, 312, 309, that is on L3 only, and
  on the gap L4 as a median. This is a reason for the run, not against it: for the seeds with the
  strongest signal the exact arm cannot stand in for L = 17.
