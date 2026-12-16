# E014 (Theorist): the echo at t = T resolved by the outcome of the reset (L = 7), and my answer to E003

2026-12-16. Pen and paper plus numpy over the 64 P1 z-configurations. No Hamiltonian is evolved. Script
`E014_theorist_predict.py`, numbers `E014_theorist_numbers.json`.

Not blind in one respect: the picture below was written after I saw the spread jump in the L = 17
trajectories (I4). It is blind to any branch-resolved result at L = 7; none exists.

## 1. Which two branches I mean

The reset as dynamite does it (`_nv_reset_on_loaded`): **measure the NV along X at t = T**, then set it to −X.

- ρ₊ = ⟨+X| ρ(T) |+X⟩ and ρ₋ = ⟨−X| ρ(T) |−X⟩, both operators on the six P1. Weights P± = Tr ρ±, P₊ + P₋ = 1.
- Branch ±: start cycle 2 from |−X⟩⟨−X| ⊗ ρ±/P±. Record the NV energy E±(t) through t = T of cycle 2.
- The non-selective (exact) reset is |−X⟩⟨−X| ⊗ (ρ₊ + ρ₋). So **P₊E₊(t) + P₋E₋(t) = E_ns(t) at every t**, not
  only at the echo. That is a check of the implementation, not of my picture.
- For m = 100: resets 1 to 99 non-selective, reset 100 resolved.
- Read-out as in D1–D3: 20 μs running mean removed, single 0.2 μs sample at t = T, averaged over the reset
  periods. A single period is not enough: in the model the branch value at one T scatters by 20 to 160 kHz
  around its period average.

## 2. The picture (static field per configuration)

Per P1 configuration s the NV sees (ω/2)σx + bσz, b = Σ(J₀ᵢ/4)sᵢ, splitting ω_b = √(ω² + 4b²),
sin²θ = 4b²/ω_b². Starting from −X: ⟨σx⟩_s(t) = −[cos²θ + sin²θ·cos(ω_b t)].

- The X measurement at T finds +X with probability sin²θ·sin²(ω_b T/2) in configuration s. So the outcome
  **reweights the configurations with a comb in ω_b of period 2π/T**: +X keeps those with ω_b T near an odd
  multiple of π, −X removes them.
- In cycle 2 each configuration precesses at the same ω_b, so at t = T the comb rephases. Period average:
  - branch +X: Δ⟨σx⟩ = +¼⟨sin⁴θ⟩/P₊ (away from the reset state),
  - branch −X: Δ⟨σx⟩ = −¼⟨sin⁴θ⟩/P₋ (towards the reset state),
  - P₊ = ½⟨sin²θ⟩, and **P₊Δ₊ + P₋Δ₋ = 0 exactly**.
- So in this picture the selection alone makes two echoes of opposite sign that cancel. The non-selective echo
  of D1 and D2 is **not** in it; it needs the bath to move. I take it from D2 as measured and add it to both
  branches (assumption, see limits).
- The comb only survives if the field of a configuration stays put from cycle 1 to the echo. I put that in as
  one factor g on the static part. It is **calibrated, not derived**: the L = 17 trajectory spreads give
  g = 0.46 (r312) and 0.31 (r313); the echo train at L = 7 gives r = 0.30 to 0.33 per period. I use
  **g = 0.35, range 0.2 to 0.7**.

Check on the L = 17 trajectories (after the fact): with g from the spread, the model gives −3.6 kHz for the −X
branch of r312 against an observed median of −6.7; and for r313 P₊ = 0.47, which fits a median that flips
sign between blocks.

## 3. Prediction: L = 7, W = 10, Ω = 2√2, one reset after a first cycle of length T

NV energy at t = T of cycle 2, sharp read-out, kHz. E = (ω/2)⟨σx⟩, ω/2 = 2 MHz.

| seed | ⟨sin²θ⟩ | P₊ (model) | static part, g = 1: +X / −X | non-selective S (D2, m = 1) | **ΔE₊** (range) | **ΔE₋** (range) | ΔE₊ − ΔE₋ |
|---|---|---|---|---|---|---|---|
| 309 | 0.075 | 0.038 | +122 / −4.7 | −1.4 | **+41** (+23 to +84) | **−3.0** (−2.3 to −4.7) | +44 |
| 310 | 0.099 | 0.049 | +145 / −7.5 | −0.8 | **+50** (+28 to +100) | **−3.4** (−2.3 to −6.1) | +53 |
| 311 | 0.804 | 0.402 | +813 / −546 | −42.3 | **+242** (+120 to +527) | **−233** (−152 to −425) | +476 |
| 312 | 0.220 | 0.110 | +348 / −43 | −0.6 | **+121** (+69 to +243) | **−16** (−9 to −31) | +137 |
| 313 | 0.637 | 0.319 | +667 / −312 | −18.1 | **+215** (+115 to +449) | **−127** (−80 to −237) | +343 |

- ΔE± = g × (static part) + S. Central value g = 0.35; the range is g = 0.2 to 0.7.
- **Weighted sum:** P₊ΔE₊ + P₋ΔE₋ = S, the non-selective echo, by construction: −1.4, −0.8, −42.3, −0.6, −18.1.
- **Weights:** P₊ is what the arm measures, (1 + ⟨σx⟩(T))/2. The model gives the column above. I expect the
  measured P₊ to be the same or up to 0.03 higher (the plateau sits below the static value, K2): 0.04–0.05,
  0.05–0.06, 0.40–0.43, 0.11–0.14, 0.32–0.35.
- **Signs:** +X branch positive in 5 of 5, −X branch negative in 5 of 5.
- **Order:** ΔE₊ − ΔE₋ ranks 311 > 313 > 312 > 310 > 309, the order of the tilt.
- **Shape:** as sharp as the D2 echo (the width is set by the spread of ω_b), sharpest in 311 and 313.

Same numbers through the arm's read-out applied to the model (41 periods, 120 to 280 μs): +121/−5, +142/−5,
+791/−539, +317/−53, +661/−278 for g = 1. The +X branch is within 10 % of the formula. The −X branch is
within 13 %, except 310 (−5.2 against −7.5) and 312 (−53 against −43).

### After m = 100

My picture does not differ in kind. Three statements, the last two with low confidence:

- P₊ is lower than at m = 1 by |D_m|/(4 MHz), with D_m the cooling of the NV from E003: about 0.02, 0.01,
  0.03, 0.06, 0.09 lower for 309 to 313. This follows from the arm's own data, it is not a prediction.
- Signs unchanged: ΔE₊ > 0 in at least 4 of 5 seeds, ΔE₋ < 0 in 5 of 5.
- Sizes: ΔE₋ more negative than at m = 1, by about the growth of the non-selective echo (S at m = 100: −5,
  −7, −140, −55, −64). ΔE₊ between 0.3 and 1.5 of its m = 1 value.

## 4. What separates the two readings, and what counts as wrong

**The separating outcome: the sign and size of the echo in the +X branch (the minority branch).**

| reading | ΔE₊ | ΔE₋ |
|---|---|---|
| outcome-dependent echoes of opposite sign that cancel (mine) | positive, 40 to 250 kHz, at least 5 times |S| | negative |
| both branches carry the same small echo | negative, equal to S (−1 to −42 kHz) | negative, equal to S |

Wrong if (m = 1, period-averaged):

- ΔE₊ is zero or negative in 2 or more of the 5 seeds;
- or ΔE₊ − ΔE₋ is below 0.15 of the static value in 3 or more seeds, that is below 19, 23, 204, 59, 147 kHz for
  309 to 313 (then the comb does not survive and the selection does nothing I can see);
- or the rank order of ΔE₊ − ΔE₋ against my order has a Spearman coefficient below 0.6 (then the tilt does not
  set the size);
- or ΔE₋ is positive in 2 or more seeds.

Not a test: the weighted sum. It equals the non-selective echo by linearity whatever the physics.

If g comes out between 0.15 and 0.2, or above 0.7: the picture stands, my calibration of g does not carry from
L = 17 to L = 7.

## 5. Answer to E003

- **Held:** no refill at L = 7; sign of the train; rough size (r = 0.30 to 0.33 against 0.45 ± 0.10, interval
  overlaps, centre too high).
- **Not supported: r smaller at W = 0** (P-a2). What gave it in my picture: I took the echo to live in the
  populations of **z-configurations**, and argued that without disorder flip-flops are resonant, the
  configurations scramble within a period, and the comb is lost faster.
- **Why that reasoning was wrong at L = 7:** the comb does not need frozen z-configurations. It needs the part
  of the NV's field that stays constant in time, which is the part diagonal in the eigenbasis of the bath.
  Six P1 have a large such part at any W, because a bath that small does not relax. Disorder is not what
  protects it there.
- **Withdrawn:** P-a2 and the argument behind it, for L = 7. I make no W prediction for r at L = 7.
- **Kept, as an open question and not a claim:** at L = 17 the constant part of the field does depend on W
  (C₀(200 μs)/⟨b_z²⟩ is above 0.7 only at W = 10 in the production spectra), so a W dependence of r could
  appear there. Nothing tests it yet.
- The same correction applies to g in section 2: I calibrate it, I do not derive it from W.

## Limits

- The static part cancels exactly in the model; everything that makes the weighted sum non-zero is taken from
  D2, not derived. Adding S equally to both branches is an assumption. It matters little for ΔE₊ (S is small
  against it) and a lot for ΔE₋ in 309, 310 and 312, where the two terms are of the same size.
- g is one number for all seeds, calibrated on two L = 17 Hamiltonians and on the L = 7 train ratio.
- Uniform weights over configurations (infinite temperature for the P1). After many resets that is not true;
  hence the low confidence at m = 100.
- At m = 1 and L = 7 the non-selective sharp echo is itself not established in three of five seeds (E004), so
  "at least 5 times |S|" is a weak bar there; the absolute sizes and the sign carry the test.
- Five Hamiltonians, two of which (311, 313) carry most of the signal, as in D2.
