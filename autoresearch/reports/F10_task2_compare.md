# F10 step g (task 2): summary, and E011 item 3 against it

Numbers: `F10_task2_table.md`, `F10_task2_numbers.json`. Figures: `F10_task2_diag_offdiag.png`,
`F10_task2_TR_vs_spectral.png`.

- **Diagonal:** cooled at ω_c and probed at ω_c (blocks B and C, and the 4.0 scan).
- **Off-diagonal:** cooled at 4.0 MHz and probed at ω (July data, the E044 sets).
- **Seeds:** r309–318 in both. The initial states differ between the two arms.

Disclosure: I had read E011 before this analysis. It was opened for step f, after f084a5e. The definitions in the
script header were fixed before the first run. A, the fraction of the reset NV energy gone after the probe, is my
reading of E011's "energy absorbed".

## Result (sweep)

**1. Cooling and probing at the same frequency blocks the second cycle at every frequency from 1 to 8 MHz.**
- The diagonal tail ratio (seed median) is:
  - W = 0: 1.6–2.3;
  - W = 5: 1.4–1.7;
  - W = 10: 1.4–1.9.
- It is flat in ω_c within the errors.
- What was seen at 4.0 MHz is not special to 4.0.

**2. Off the cooled frequency, the blocking depends on W.**

| W | Off-diagonal tail ratio (2–6 MHz) | D/O, at every common ω |
|---|---|---|
| 10 | 1.03–1.14 (nearly none) | 1.43–1.67 |
| 5 | 1.17–1.27 | 1.21–1.42 |
| 0 | 1.4–1.9, close to the diagonal | 1.07 at 1 MHz, rising to 1.49 at 8 MHz |

So the frequency selectivity of one cooling cycle grows with disorder. At W = 0 the cold is spread over the whole band.

**3. The plateau ratio PR is 1.00–1.05 in both arms.** It does not separate them.

**4. The fraction of NV energy gone after the probe (A) is nearly the same in both arms.** D/O is 0.98–1.00, at most a 2 % effect at W = 10.

**5. The diagonal tail ratio does not follow the spectral tilt at the probe frequency.**
- S₁(+ω_c)/S₁(−ω_c) after cooling at ω_c rises steadily with ω_c:
  - W = 0: 1.03 → 1.61;
  - W = 10: 1.12 → 1.64.
- Over the seeds and the 9 ω_c, the rank correlation with ln TR is −0.06, +0.08 and +0.16 at W = 0, 5 and 10.
- For the weak five it is +0.29, +0.58 and +0.23.
- S₀(+)/S₀(−) is 0.97–1.02, as it must be.
- The probe sees something the spectral ratio at ±ω_c does not carry. This agrees with E048: the tail ratio over
  the spectral ratio was 1.34, 1.06 and 1.04 at 4.0.

## E011 item 3

| Line | Predicted | Measured | Verdict |
|---|---|---|---|
| Off-diagonal TR follows exp(0.047 ω): 1.10, 1.15, 1.18, 1.24, 1.27, 1.33 at 2, 3, 3.5, 4.5, 5, 6 | rising with ω | W = 10: 1.14, 1.04, 1.10, 1.05, 1.06, 1.03. W = 5: 1.17, 1.23, 1.27, 1.24, 1.23, 1.21. W = 0: 1.94 at 2, falling to 1.38 at 8 | **fails**: flat at W = 5 and 10, falling at W = 0 |
| D/O of TR at 3.0, 3.5, 4.5, 5.0, W = 5 and 10 | 1.3 (1.15–1.6) | W = 5: 1.21, 1.23, 1.27, 1.31. W = 10: 1.50, 1.66, 1.43, 1.67 | holds at W = 5; at W = 10 two of four slightly above the range |
| D/O at 1 and 2 MHz | 1.0–1.2 | W = 0: 1.07, 1.11. W = 5 at 2: 1.22. W = 10 at 2: 1.57 | holds at W = 0; fails at W = 10 |
| D/O at 6 and 8 MHz | about 1.3 at W = 10, near 1 at W = 0 | W = 10 at 6: 1.54. W = 0: 1.40 at 6, 1.49 at 8 | fails at W = 0 |
| Fitted T₋/T₊, D/O 3–8 | — | not computed (fit-free measures only) | not scored |
| Energy absorbed, D/O | 0.90–0.96 | A ratio 0.98–1.00 | fails (the effect is smaller) |
| Wrong if D/O ≤ 1.05 at both 3.0 and 5.0 | — | 1.16–1.67 | not triggered |
| Wrong if the off-diagonal at 3.5 or 4.5 is as large as the diagonal | — | not at W = 5 or 10. At W = 0, 3.5: 1.83 against 1.95, inside the errors | not triggered at W = 5 and 10; marginal at W = 0 |
| **Wrong if the off-diagonal TR falls with ω instead of rising** | — | W = 0 falls (1.94 → 1.38); W = 10 flat to falling (1.14 → 1.03); W = 5 flat | **triggered at W = 0** |

**Reading.** The first-order statement, "the second cycle is blocked only where the first one cooled", holds at
W = 5 and 10. At W = 0 the blocking is spread over the whole band.

What fails is the picture of the off-diagonal background as one effective temperature. The background does not
rise with ω. At W = 10 there is almost no background at all, and the diagonal blocking is as strong at 2 MHz as at
5 MHz.
