# Crew 6053 — wide-binary same-sample pipeline head-to-head

**Grade: CONSTRUCTED design + injection-recovery validation /
NOT SOLVED physics, ledger untouched (84).** Prereg 02e297d8 frozen
before compute (scratch disclosed in it); rerun byte-identical
summary.json. No real data scored. Bins/thresholds unchanged from
6041/6044/6047.

## Setup
Identical synthetic catalogs (60,000 generated, ~21,800 selected in
bins ctrl 2-4 / test 8-15 / far 15-30 kAU, 8 replicates) through two
estimators: CAL = median(u_test)/median(u_ctrl) calibration-style;
FWD = grid fit (B10, f_trip) to log-median + log-p90 in all three
bins vs simulated templates. Truth: screened B=1.000 or unscreened
v3 (B10=1.120), f_trip = 0/0.1/0.2/0.3, triple jitter Vin median
0.35 km/s independent of outer s (named assumption).

## Results (replicate median, bias vs true B10)
| truth | f | CAL | CAL bias | FWD | FWD bias | FWD sd |
|---|---|---|---|---|---|---|
| screened | 0.0 | 0.994 | -0.006 | 1.000 | +0.000 | 0.009 |
| screened | 0.1 | 1.061 | +0.061 | 1.000 | +0.000 | 0.018 |
| screened | 0.2 | 1.116 | +0.116 | 1.000 | +0.000 | 0.029 |
| screened | 0.3 | 1.167 | +0.167 | 0.975 | -0.025 | 0.019 |
| unscreened | 0.0 | 1.096 | -0.024 | 1.113 | -0.008 | 0.013 |
| unscreened | 0.1 | 1.147 | +0.027 | 1.125 | +0.005 | 0.012 |
| unscreened | 0.2 | 1.215 | +0.095 | 1.100 | -0.020 | 0.023 |
| unscreened | 0.3 | 1.279 | +0.159 | 1.100 | -0.020 | 0.031 |

## Bars
1. FWD recovery +-0.03 all combos: **PASS** (worst -0.025).
2. CAL failure mode: bias +0.116 at screened f=0.2, **PASS** —
   CAL reads 1.116, across the frozen 1.10 threshold: calibration
   alone can falsely kill screened branches. Mechanism: triple
   jitter fixed in km/s, v_circ falls as 1/sqrt(s), so contamination
   grows with separation while the control bin stays cleaner.
3. FWD assumption sensitivity: f fixed +0.1 too high biases B10 by
   up to -0.170 (absorbs real signal — the Banik-side failure mode);
   Vin assumed 1.5x truth biases up to +0.125. Design requirement:
   independent triple prior f to ~+-0.02, Vin median to ~+-12%, or
   joint fit constrained by that prior (DESIGN.md leg 4).
4. sigma_B FWD median 0.018 (6047 target 0.020 met at this N),
   worst 0.031 at f=0.3 => ~2.4x sample needed in that regime.
5. Decision matrix frozen in DESIGN.md; thresholds unchanged.

## Verdict
The 6050 disagreement is reproducible in miniature from triple
modeling alone: same catalog, screened truth, f=0.2 gives CAL 1.116
(boost-like) while FWD with correct triple freedom gives 1.000;
unscreened truth with f over-assumed gives FWD biased low by up to
0.17 (Newton-like). Neither pipeline is trustworthy without an
independently measured triple prior. The head-to-head protocol in
DESIGN.md (one catalog, blinding, independent triple prior,
orientation leg, RV-clean leg) is the decisive next step; this crew
validates the design, it does not score the sky. WALLABY stands.
