# Crew 6056 — triple-prior measurement design

**Grade: CONSTRUCTED design, preregistered bars 4/4 PASS / NOT SOLVED
physics, ledger untouched (84).** Prereg c9d01685 frozen before
compute; script stdlib-only, rerun byte-identical summary.json.
No real data scored; channel completeness values are design targets
for injection-recovery verification, not claimed survey performance.

## Why this crew exists
Crew 6053: the forward wide-binary pipeline recovers B10 within
+-0.025 when f_trip is free, but biases to -0.17 if f is fixed 0.1
too high and +0.125 if Vin is assumed 1.5x truth. Requirement:
independent prior f to ~+-0.02, Vin median to ~+-12%, per bin.
This crew prices that prior.

## Results
1. **Statistics is cheap.** N per bin for sigma_f<=0.020 at f=0.2,
   alpha=0.01: eps 0.4->1,320; 0.5->1,004; 0.6->802; 0.7->663;
   0.8->560; 0.9->482. Bar 1 PASS (eps>=0.6 needs <=1,500).
   95% half-width <=0.020 at eps=0.8 needs N=2,151.
2. **Calibration is the wall.** Systematic sigma_f<=0.010 (half
   budget) at f=0.2 requires delta_eps<=0.0395 at eps=0.8
   (0.0295 at eps=0.6; 0.0263 if f=0.3) and delta_alpha<=0.0099.
   Bar 2 PASS as a requirement statement. Worked budgets:
   N=2,000, eps=0.8, delta_eps=0.03, delta_alpha=0.005 ->
   sigma_f=0.014 total. N=10,000 with delta_eps=0.08 -> 0.021,
   still over budget: sample size cannot buy calibration.
   N=1,000, eps=0.6 -> 0.022, over budget despite passing the
   statistics-only bar.
3. **Vin median precision is cheap.** n_det=50 detected triples
   (40 with no measurement noise; 0.30 ln conversion noise assumed)
   for sigma_ln(median)<=0.12; survey N=313 at f=0.2, eps=0.8.
   Bar 3 PASS. The audit design (N=2,000/bin) yields ~320 detected,
   sigma_ln=0.047.
4. **Selection bias is not cheap.** MC (logistic detection in ln Vin,
   50% at 0.25 km/s, realised eps=0.655, ~263 detected/replicate):
   naive detected median biased +25.0% (0.438 vs 0.35). IPW with
   true selection: +0.8%, replicate sd 6.8%. IPW with selection
   threshold mis-calibrated +20%/-20%: -8.2%/+10.4% bias — inside
   the 12% requirement, consuming most of it. Bar 4 PASS.
5. **Channels:** targets RV 0.65 / astrometric 0.55 / imaging 0.35
   combine to eps=0.90 independent, 0.84 RV+astrometric, 0.65
   fully-correlated lower bound. Two channels with different failure
   modes are mandatory because their overlap (capture-recapture) is
   how eps gets measured rather than assumed. RV amplitude table:
   K=0.5 km/s at 5 sigma needs per-epoch 0.12/0.17/0.25/0.35 km/s
   at 3/6/12/24 epochs (period/inclination completeness excluded,
   lives in eps).

## Design delivered (DESIGN.md)
Per bin: audit N=2,000 systems from the gravity catalog itself;
three detection channels; injection-recovery calibration of
eps/alpha/selection function before unblinding; IPW Vin median;
frozen acceptance rule — prior carries a branch call only if
sigma_f<=0.020 AND sigma_ln(Vin med)<=0.12 AND calibration
tolerances met, else publish prior, no call. Thresholds unchanged
(B>=1.10 kills screened, B<=1.03 kills unscreened).

## Honest scope
eps/alpha/channel targets are assumptions to be verified by
injection into real pipelines; the deliverable is the budget
arithmetic showing where the wall is (completeness and selection
calibration, not N, not median statistics) and the acceptance rule.
f may vary with separation/mass (hence per-bin); channel correlation
unmeasured until overlap census; RV/astrometric-to-sky-jitter
conversion bias needs cross-channel calibrators. WALLABY loss
stands. Next: run the audit design against a real catalog's
RV/RUWE/imaging flags with injection, or fold the acceptance rule
into the Crew 6053 head-to-head protocol as leg 4's gate.
