# Crew 6056 — triple-prior measurement program (design)

Goal: deliver, per separation bin (control 2-4 / test 8-15 / far
15-30 kAU), f_trip with sigma <= 0.020 and Vin median with
sigma_ln <= 0.12, measured independently of the wide-binary velocity
tail (Crew 6053 requirement). Channel completeness figures below are
design targets to be verified by injection-recovery on the actual
pipelines, not claimed performance of any existing survey.

## The program, in order
1. **Audit sample per bin: N = 2,000 systems** drawn from the same
   catalog and cuts as the gravity analysis (Crew 6053 protocol leg 1),
   stratified by separation bin and, if counts allow, by total mass.
   At eps=0.8, alpha=0.01, f=0.2 the total budget is sigma_f = 0.014
   (stat 0.0106, eps-calibration 0.0076 at delta_eps=0.03,
   alpha-calibration 0.0051 at delta_alpha=0.005). Statistics alone
   needs only N=560/bin at eps=0.8 (802 at eps=0.6, 1,320 at
   eps=0.4); 2,000 buys margin for stratification and for the 95%
   half-width reading (N=2,151 at eps=0.8).
2. **Three detection channels on the same audit systems**, targets
   RV multi-epoch eps 0.65, astrometric excess (RUWE-like) 0.55,
   resolved imaging 0.35. Combined 0.90 if independent, 0.84 for
   RV+astrometric alone, 0.65 fully-correlated lower bound. The
   overlap pattern between channels is itself the completeness
   measurement (capture-recapture), which is why at least two
   channels with different failure modes are mandatory: RV misses
   face-on and long-period inner pairs, astrometry misses
   photocenter-quiet pairs, imaging misses close/faint companions.
3. **Completeness calibration by injection, before unblinding.**
   Synthetic inner companions spanning period, mass ratio,
   inclination, and luminosity ratio are injected into the real RV
   time series / astrometric residuals / images and recovered with
   the frozen detection pipeline. Requirement from the budget:
   eps known to delta_eps <= 0.04 absolute at eps=0.8, f=0.2
   (systematic sigma_f <= 0.010, half the budget); alpha known to
   delta_alpha <= 0.010. This is the wall: at N=10,000/bin with
   delta_eps=0.08 the total is still sigma_f=0.021, over budget.
   Sample size cannot buy calibration.
4. **RV leg sizing (amplitude only):** 5-sigma detection of
   K=0.5 km/s needs per-epoch precision 0.12/0.17/0.25/0.35 km/s at
   3/6/12/24 epochs. Period aliasing and inclination incompleteness
   are not in this table; they live in eps and must come out of
   step 3, not out of this formula.
5. **Vin median from detected triples, selection-corrected.**
   Only ~50 detected triples per bin are needed for
   sigma_ln(median) <= 0.12 (40 without measurement noise); the
   audit sample yields ~320 at f=0.2, eps=0.8, for sigma_ln=0.047.
   But the naive detected median is biased +25% in simulation
   (detection favours large jitter), so the median must be
   inverse-probability weighted with the injection-measured
   selection function. IPW with the true selection recovers the
   median to +0.8%; mis-calibrating the selection threshold by
   +-20% biases it -8% / +10%, inside the 12% requirement but
   consuming most of it — selection-function calibration is the
   Vin-side wall, mirroring eps on the f side.
6. **Acceptance rule (frozen):** the prior may carry a branch call
   only if, per bin, posterior sigma_f <= 0.020 AND
   sigma_ln(Vin median) <= 0.12 AND eps/alpha/selection calibration
   from step 3 meets the tolerances above. Otherwise publish the
   prior as measured and make no branch call. Thresholds unchanged:
   B>=1.10 kills screened, B<=1.03 kills unscreened.

## Failure modes this design does not hide
- f_trip may vary with outer separation and mass; that is why the
  prior is per-bin, and why a single global triple fraction borrowed
  from field-star statistics does not satisfy the requirement.
- Channel independence is an assumption until the overlap census
  measures it; the fully-correlated bound (eps=0.65) still passes
  the statistics bar at N=802/bin but tightens delta_eps to 0.03.
- Vin here is the sky-plane photocenter jitter of Crew 6053's model;
  converting an RV amplitude or an astrometric wobble into that
  quantity carries a per-system conversion noise (0.30 in ln assumed)
  and a possible population-level conversion bias that injection
  into one channel alone cannot see. Cross-channel systems detected
  by two channels are the conversion calibrator.
- Nothing here scores the sky. This is the measuring instrument for
  the nuisance parameter that Crew 6050 showed controls the fork.
