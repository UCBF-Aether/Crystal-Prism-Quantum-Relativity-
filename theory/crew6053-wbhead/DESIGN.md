# Crew 6053 — same-sample wide-binary head-to-head: real-data protocol

Purpose: settle the Crew 6050 fork (Chae/Yoon boost vs Banik/Cookson
Newton) by running calibration-style and forward-model pipelines on ONE
catalog with ONE set of cuts, so the only difference left is the triple
population model. Frozen thresholds from 6041/6044/6047 unchanged:
angle-averaged B >= 1.10 at 5-15 kAU kills screened branches;
B <= 1.03 kills unscreened; sigma_B <= 0.020/bin for a 3-sigma
midpoint call. Tidal-vs-Debye leg at 30 kAU unchanged (1.183 vs 1.002
in the 6041 packet; v3 two-body values in prediction_v3.json).

## Frozen protocol
1. One catalog, published before analysis: Gaia wide binaries,
   s_proj 2-30 kAU, mass/quality cuts fixed in advance, catalog hash
   frozen. Both pipelines read the identical file.
2. Bins frozen: control 2-4, test 8-15, far 15-30 kAU (this crew),
   plus the 6047 5/10/15/30 kAU reporting points. No bin moving.
3. Blinding: B offset by an unknown constant until both pipelines
   freeze outputs; unblind once, publish both numbers with covariance
   (same sample => correlated errors; report B_cal - B_fwd and its
   own sigma, not two independent sigmas).
4. Triple prior measured independently, not fitted from the same
   velocity tail: RV variability / astrometric excess noise (RUWE) /
   resolved-companion census on the same sample. Injection-recovery
   (crew6053.py) sets the required precision: delta-f = +0.1 fixed
   wrong biases FWD by up to -0.17; Vin assumed 1.5x truth biases up
   to +0.125. Requirement: f_trip known to about +-0.02 and Vin
   median to about +-12% for |bias| < 0.03, or f and Vin fitted
   jointly with the independent prior as constraint.
5. CAL is a systematics cross-check only. Injection-recovery: at
   screened truth with f_trip = 0.2, CAL reads 1.116, across the
   1.10 kill threshold — calibration alone can falsely kill screened
   branches because triple jitter (fixed km/s) grows relative to
   v_circ ~ sqrt(s) while the control bin stays comparatively clean.
6. FWD primary, f free with prior: recovers B10 within +-0.025 in
   all 8 truth combos (screened/unscreened x f = 0/0.1/0.2/0.3),
   sigma_B median 0.018 at ~21,800 selected systems in bins; worst
   case (f = 0.3) sigma 0.031 needs ~2.4x sample for the 0.020 bar.
7. Orientation split (6044 anisotropy): screened predicts isotropic
   B = 1.000; unscreened predicts signed anisotropy (30 kAU range
   1.088-1.256). Triples are isotropic jitter, so an orientation
   signal cannot be manufactured by triple mismodeling — include
   B_parallel vs B_perpendicular as a triple-immune leg.
8. RV-clean subsample leg: systems with multi-epoch RV excluding
   inner companions; smaller N, near-zero f_trip; CAL and FWD must
   agree there. Disagreement on the full sample that vanishes on
   RV-clean convicts the triple model, not gravity.
9. Decision matrix: FWD B >= 1.10 (3 sigma) kills screened;
   FWD B <= 1.03 kills unscreened; between = inconclusive, publish
   as such. CAL-FWD gap > 0.05 with FWD in either kill zone means
   triple systematics still control; no branch call until leg 4/8
   closes it.

## Honest scope
Synthetic population assumptions are named, not measured: Vin median
0.35 km/s lognormal, thermal e truncated, Opik a, lognormal M.
Real eccentricity/triple distributions differ in detail; the design
requirements (prior precision, orientation leg, RV-clean leg) are the
deliverable, not the exact bias numbers. No real data scored here.
WALLABY loss stands. Ledger untouched (84).
