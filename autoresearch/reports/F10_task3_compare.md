# F10 step h (task 3): summary, and E011 item 4 against it

Numbers: `F10_task3_table.md`, `F10_task3_numbers.json`. Figures:
- `F10_task3_bath_vs_W.png`
- `F10_task3_bond_vs_distance.png`
- `F10_task3_bond_maps.png`

Setup:
- One cycle at 4.0 MHz, r309–318.
- W = 0 comes from July (150 initial states); W = 5 and 10 come from block E (50 initial states).
- Bath = P1 onsite + P1–P1 (ZZ + flip-flop).
- E011 was read before this script was written (it was opened for step f).

## Result (sweep)

**1. How much leaves the bath.** The seed median of ΔE_bath is:

| W | median ΔE_bath (MHz) |
|---|---|
| 0 | −1.04 |
| 5 | −1.04 |
| 10 | −0.48 |

- The bath gives up less at W = 10 in 9 of 10 seeds. The median ratio W = 5 / W = 10 is 1.41.
- The drop from W = 5 to 10 comes almost entirely from the weak five: −1.09 → −0.47. The other five go −0.99 → −0.84.
- E053b counted only the P1–P1 bonds (−0.54 and −0.20 at W = 5 and 10). Those numbers leave out the onsite term, which at W ≥ 5 carries most of the change.

**2. Which term.**

| W | Term that carries the bath change | Share of the bath change (seed median) |
|---|---|---|
| 0 | P1–P1 Ising (ZZ) | 0.61–1.09 by seed (above 1 in r316, r318, where the flip-flop part gains) |
| 5 | split between onsite and ZZ | onsite 0.39 |
| 10 | onsite | 0.70 |

- At every W the flip-flop part is small: −0.01 to −0.5 MHz.
- In r313 and r316 most of the NV's gain does not come from the bath at all: the NV–P1 energy falls by 1.3–1.6 MHz at every W. This is the strongly coupled P1 trading energy directly with the NV.

**3. Which bonds. The same few bonds carry the change at every W.**
- The top 3 bonds carry 0.66–0.68 of Σ|ΔE_ij| (seed median) and the top 10 carry 0.88–0.91, at W = 0, 5 and 10 alike.
- The bonds themselves are mostly the same at each W: the bond maps keep their pattern from W = 0 to 10, and only the scale shrinks. Examples:
  - r310: bond 1–4;
  - r315: bond 7–10;
  - r316: bond 8–14;
  - r311: bonds 6–16 and 1–15.
- Geometry, not disorder, picks the active bonds. W sets how much they give up, and whether the onsite term or the bonds carry it.

**4. Where, relative to the NV.** Cumulative share of the P1–P1 change against bond distance:
- In the weak five the change sits on bonds far from the NV. At W = 10 almost nothing comes from bonds closer than 4 nm; half is reached at about 5 nm.
- In the other five, more than half comes from bonds within about 3 nm.
- Per site, the rank correlation of |e_k| with closeness has mean +0.00, +0.07 and +0.06 at W = 0, 5 and 10. It is positive in 4, 6 and 6 of 10 seeds.
- Negative in the weak seeds (r309, 310, 312: −0.13 to −0.51), positive in the tilted ones (r311, 316, 318).
- Caveat: per-site onsite energies are not stored, so this is the P1–P1 part only.

## E011 item 4

| Line | Predicted | Measured | Verdict |
|---|---|---|---|
| P4a, onsite share, seed median at W = 10 | > 0.5 | 0.70 | holds |
| P4a, 309, 310, 312, 315 | > 0.7 | 0.63, 0.88, 0.86, 0.77 | 3 of 4 |
| P4a, 316 and 318 | < 0.3 | 0.33, 0.59 | fails |
| P4a wrong-if: median < 0.3 | — | 0.70 | not triggered |
| Strongly coupled seeds: Ising carries the energy (model onsite share 0.44, 0.04, 0.06 for 313, 316, 318) | Ising | onsite 0.54, 0.33, 0.59; the NV–P1 term carries the NV's gain in 313 and 316 | fails |
| P4b, largest flip-flop drop contains one of the 3 P1 closest to the NV | ≥ 7 of 10 (wrong if < 4) | 4 of 10 at W = 10, 4 of 10 at W = 5 | fails the prediction; at the wrong-if edge |
| P4c, named pair in the top three flip-flop drops | ≥ 5 of 10 (wrong if ≤ 2) | 4 of 10 at W = 10 (311, 315, 316, 317); 5 of 10 at W = 5 | below the prediction at W = 10, holds at W = 5; not wrong |
| P4d, more bath energy leaves at W = 5 than W = 10 | ≥ 6 of 10 | 9 of 10; ratio 1.41 (E011: about 1.5) | **holds** |
| Size at W = 10 | weak five 0.1–0.25; 311, 314, 318 0.4–0.75; 313, 316 < 0.2 | 0.38–0.52; 0.84–1.41; 0.37, 0.37 | fails: about 2× larger everywhere |
| Distance matters: ρ > 0 in 8 of 10 at W = 10 (mean +0.46), 10 of 10 at W = 5 (+0.52) | — | 6 of 10 (+0.06), 6 of 10 (+0.07); P1–P1 part only | fails |
| Several pairs share it, top two sites carry 0.3–0.7 | — | top 3 bonds 0.44–0.88 of Σ|ΔE_ij| at W = 10 | consistent |

**Reading.** The term and W statements hold: at W = 10 the onsite term carries most of the bath change, and more leaves the bath at W = 5 than at W = 10.

The pair model's specifics fail: sizes, which bonds, and distance. The cold is not taken from bonds next to the NV. In the weakly coupled seeds it comes from bonds 4–6 nm away, and the same bonds at every W.
