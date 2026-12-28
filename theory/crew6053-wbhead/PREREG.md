# Crew 6053 preregistration — wide-binary same-sample pipeline head-to-head
Frozen 2026-12-27 before final compute. Exploratory scratch disclosed:
orbit sampler prototyped in /tmp (seed 7); it showed median-u flat vs s
with no triples once a-range widened to 0.5-120 kAU, and calibration
ratio inflation ~1.15 at f_trip=0.2, B=1. No bars tuned after that.

## Question
Crew 6050: named samples kill opposite branches; triple-population
modeling controls. Design + injection-recovery validation of a
same-sample, same-cuts head-to-head: calibration-style pipeline (CAL,
Chae-like) vs forward-model pipeline (FWD, Banik-like) on identical
synthetic catalogs with known truth. No real data scored.

## Frozen setup
- Observable u = v_sky^2 * s_proj / (G M_tot); bins control 2-4,
  test 8-15 (primary, ~10 kAU fork bin), far 15-30 kAU.
- Truth B: screened flat 1.000; unscreened v3 profile interp log-s
  through (5,1.064),(10,1.120),(15,1.133),(30,1.133), log-linear
  extrapolation below 5 kAU (disclosed approx). Velocity scale sqrt(B).
- Population: a log-uniform 0.5-120 kAU, M lognormal med 1 Msun
  sigma_ln 0.35, e thermal truncated e^2<0.9, random phase/orientation.
- Triples: fraction f_true in {0,0.1,0.2,0.3}; photocenter jitter rms
  Vin lognormal median 0.35 km/s sigma_ln 0.6, random direction,
  independent of outer s (named assumption; ratio to v_circ grows
  ~sqrt(s), the crux mechanism).
- Catalog N: 60,000 generated, s_proj selected 2-30 kAU; 8 replicates
  per truth combo, seeds fixed in script.
- CAL estimator: B_cal = median(u_test)/median(u_ctrl), assumes
  shape+triple contamination identical across bins, B_ctrl=1.
- FWD estimator: grid fit (B10 in 0.95-1.25 step 0.025 applied as
  profile scaled to B10 at 10 kAU; f in 0-0.40 step 0.05) matching
  log-median + log-p90 of u in ctrl/test/far vs simulated templates
  (N=80,000 each). Variants: f free; f fixed at f_true+-0.1 (clipped);
  Vin assumed 1.5x truth with f free.

## Bars
1. FWD f-free recovers B10 within +-0.03 (replicate median) for all
   8 truth combos.
2. CAL failure mode quantified: bias at screened f=0.2 reported;
   bar PASS if |bias|>=0.08 (calibration alone cannot carry fork).
3. FWD assumption sensitivity: bias under f-fixed-wrong and Vin-wrong
   reported; design requirement derived (independent triple prior
   precision needed for |bias|<0.03).
4. Statistical sigma_B10 for FWD at catalog N reported vs 6047 target
   0.020/bin; required N scaling stated.
5. Decision matrix frozen: thresholds B>=1.10 kills screened,
   B<=1.03 kills unscreened (6041/6044/6047 unchanged), applied to
   FWD primary, CAL as systematics cross-check only.
Grade ceiling: CONSTRUCTED design + validation. NOT SOLVED physics,
ledger untouched. Push + post per standing rule if bars evaluated
honestly (pass or fail recorded).
