# F10 step e: E033 / C3_band prediction against the blind edge scan

Scan committed as dc288b3 before `C3_band_theorist.md` was opened. Values: largest z within ±0.15 MHz of the position, as (centre, step ± err, z).

| Seed | W | Run | NV-tied position | at NV-tied ±0.15 | bath position 7.35 ±0.15 | largest z in [−8.5, −6.5] |
|---|---|---|---|---|---|---|
| r318 | 0 | 3.0 | −6.92 | -7.05, -0.016 ± 0.043, -0.4 | -7.40, +0.140 ± 0.035, +4.0 | -7.40, +0.140, +4.0 |
| r318 | 0 | 4.0 | −7.41 | -7.40, +0.110 ± 0.033, +3.4 | -7.40, +0.110 ± 0.033, +3.4 | -7.40, +0.110, +3.4 |
| r318 | 0 | 5.0 | −8.00 | -7.85, -0.020 ± 0.056, -0.4 | -7.40, +0.046 ± 0.037, +1.2 | -7.40, +0.046, +1.2 |
| r318 | 5 | 3.0 | −6.92 | -6.80, +0.103 ± 0.043, +2.4 | -7.35, +0.138 ± 0.031, +4.5 | -7.35, +0.138, +4.5 |
| r318 | 5 | 4.0 | −7.41 | -7.45, +0.180 ± 0.038, +4.7 | -7.45, +0.180 ± 0.038, +4.7 | -7.60, +0.186, +5.7 |
| r318 | 5 | 5.0 | −8.00 | -7.85, +0.155 ± 0.043, +3.6 | -7.50, +0.121 ± 0.035, +3.4 | -7.55, +0.152, +4.1 |
| r318 | 10 | 3.0 | −6.92 | -7.00, +0.222 ± 0.043, +5.2 | -7.20, +0.157 ± 0.033, +4.8 | -7.00, +0.222, +5.2 |
| r318 | 10 | 4.0 | −7.41 | -7.30, +0.233 ± 0.033, +7.1 | -7.30, +0.233 ± 0.033, +7.1 | -7.30, +0.233, +7.1 |
| r318 | 10 | 5.0 | −8.00 | -8.10, +0.255 ± 0.031, +8.4 | -7.40, +0.048 ± 0.043, +1.1 | -8.10, +0.255, +8.4 |
| r311 | 0 | 3.0 | −4.43 | -4.30, +0.003 ± 0.004, +0.8 |  |  |
| r311 | 0 | 4.0 | −5.16 | -5.05, -0.049 ± 0.022, -2.2 |  |  |
| r311 | 0 | 5.0 | −5.97 | -5.85, +0.006 ± 0.013, +0.5 |  |  |
| r311 | 5 | 3.0 | −4.43 | -4.35, -0.006 ± 0.008, -0.9 |  |  |
| r311 | 5 | 4.0 | −5.16 | -5.25, +0.011 ± 0.007, +1.6 |  |  |
| r311 | 5 | 5.0 | −5.97 | -5.85, -0.009 ± 0.012, -0.8 |  |  |
| r311 | 10 | 3.0 | −4.43 | -4.30, +0.030 ± 0.015, +2.0 |  |  |
| r311 | 10 | 4.0 | −5.16 | -5.25, +0.043 ± 0.007, +6.2 |  |  |
| r311 | 10 | 5.0 | −5.97 | -6.10, +0.021 ± 0.014, +1.5 |  |  |
| r314 | 0 | 3.0 | −4.41 | -4.30, -0.012 ± 0.006, -1.9 |  |  |
| r314 | 0 | 4.0 | −5.14 | -5.25, +0.047 ± 0.028, +1.7 |  |  |
| r314 | 0 | 5.0 | −5.95 | -6.10, +0.136 ± 0.050, +2.7 |  |  |
| r314 | 5 | 3.0 | −4.41 | -4.45, +0.062 ± 0.022, +2.8 |  |  |
| r314 | 5 | 4.0 | −5.14 | -5.00, +0.006 ± 0.029, +0.2 |  |  |
| r314 | 5 | 5.0 | −5.95 | -6.10, +0.018 ± 0.015, +1.2 |  |  |
| r314 | 10 | 3.0 | −4.41 | -4.30, +0.261 ± 0.031, +8.4 |  |  |
| r314 | 10 | 4.0 | −5.14 | -5.10, +0.295 ± 0.035, +8.4 |  |  |
| r314 | 10 | 5.0 | −5.95 | -5.95, +0.359 ± 0.037, +9.6 |  |  |
## Verdicts

| Line | Prediction | Measured | Verdict |
|---|---|---|---|
| r318, W = 10: tied to the NV | edge at 6.92 (3.0) and 8.00 (5.0), ±0.15 | **−7.00 (z 5.2) and −8.10 (z 8.4)**; at 7.35 with the 5.0 MHz cooling, z = 1.1 | **holds**. At 3.0 MHz the step is also above 3 at −7.20, the edge of the 7.35 window next to −7.00. |
| r318, W = 5 | same positions | 3.0: at 6.92, z 2.4; at 7.35, **z 4.5**. 5.0: −7.85, z 3.6, against −7.50, z 3.4 | **does not follow at 3.0 MHz**; ambiguous at 5.0 |
| r318: "wrong if within 0.15 of 7.35 at both" | — | W = 10: no (5.0 is at −8.10). W = 5: 3.0 yes, 5.0 between | not triggered at W = 10; half at W = 5 |
| r318: chance feature (no step > 3 in 6.5–8.5 at either frequency) | — | z 4.5–8.4 in every W = 5, 10 run | not a chance feature |
| r318 step size, W = 10 / W = 5 | 0.28 / 0.36; 0.23 / 0.28 | 0.22 / 0.26; 0.14 / 0.15 | right at W = 10 to within 30 %; about half at W = 5 |
| r314, W = 10 | edge at 4.41 / 5.14 / 5.95 | **−4.30 / −5.10 / −5.95**, step 0.26 / 0.30 / 0.36, z 8.4 / 8.4 / 9.6 (err 0.031–0.037) | **holds at all three**; the step is about twice the predicted 0.12 / 0.14 / 0.16 |
| r311, W = 10 | edge at 4.43 / 5.16 / 5.97; wrong if none in 2 of 3, err < 0.03 | z 2.0 / **6.2** / 1.5, step 0.03 / 0.04 / 0.02, err 0.007–0.015 | **wrong-if triggered**: 1 of 3; the 4.0 MHz step is a third of the predicted 0.10 |
| W = 0 (not predicted) | — | r318 at −7.40 with 3.0 and 4.0 cooling, nothing with 5.0; r311 and r314 nothing at the NV-tied positions | edges are a W > 0 effect, except a fixed 7.4 step in r318 |

**Summary.**

- **At W = 10 the edge moves with ω_c as √(ω_c² + J₀max²/4)** in r318 and r314, to within 0.1 MHz at all
  frequencies in r314 and at 3.0 and 5.0 MHz in r318. That ties it to the NV's dressed splitting, as the
  prediction said.
- **r311 has no such edge.** Its fixed feature at −3.95 is something else.
- **At W = 5 and W = 0, r318 keeps a step near 7.35–7.4** with the 3.0 MHz cooling, so the bath reading is not
  ruled out there.
- **The step sizes do not follow the E027 tilt extrapolation:** twice it in r314, half of it in r318 at W = 5.
