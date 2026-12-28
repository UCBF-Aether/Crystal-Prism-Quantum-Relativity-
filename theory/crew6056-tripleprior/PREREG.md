# Crew 6056 preregistration — triple-prior measurement design (wide binaries)
Frozen 2026-12-27 before compute. No exploratory scratch for this crew;
inputs are Crew 6053's derived requirements only: independent triple
prior f_trip to about +-0.02 and Vin median to about +-12%, else the
forward pipeline biases B10 by up to -0.17 (f fixed +0.1 high) or
+0.125 (Vin assumed 1.5x). Thresholds unchanged: B>=1.10 kills
screened, B<=1.03 kills unscreened (6041/6044/6047).

## Question
What measurement program actually delivers that prior, per separation
bin (control 2-4 / test 8-15 / far 15-30 kAU, Crew 6053 bins), and
where is the bottleneck: sample size, detection completeness
calibration, false positives, or selection bias in the Vin median?
Design targets for channels (RV multi-epoch, astrometric excess /
RUWE-like, resolved imaging) are stated as targets to be verified by
injection into real pipelines, not claimed instrument performance.
No real data scored.

## Frozen model
- Per bin, N systems audited by a triple-detection program with
  completeness eps (fraction of true triples flagged) and false-
  positive rate alpha (fraction of true singles flagged).
  Estimator f_hat = (p_obs - alpha)/(eps - alpha), p_obs flagged share.
- Sigma_f budget: total <= 0.020 (1 sigma) per bin, split statistical
  (binomial) + systematic from eps calibration (delta_eps) and alpha
  calibration (delta_alpha), added in quadrature. Also report N for
  95% half-width <= 0.020.
- Grid: f in {0.1,0.2,0.3}, eps in {0.4,0.5,0.6,0.7,0.8,0.9},
  alpha in {0.005,0.01,0.02,0.05}.
- Vin: lognormal median 0.35 km/s, sigma_ln 0.6 (Crew 6053). Median
  ln standard error 1.2533*sigma_ln/sqrt(n_det) plus per-system
  measurement/conversion ln noise 0.30 in quadrature inside sigma.
  Requirement sigma_ln(median) <= 0.12. n_det = N*f*eps.
- Selection bias MC: detection probability logistic in ln Vin,
  50% at Vin50=0.25 km/s, width 0.35 in ln; N=2000/bin, f=0.2,
  400 replicates, fixed seed. Estimators: naive detected median vs
  inverse-probability-weighted (IPW) median with true selection
  function, and IPW with Vin50 mis-calibrated by +-20%.
- Channel combination: eps_comb = 1-prod(1-eps_i) under independence,
  with fully-correlated lower bound max(eps_i) also reported.
  Design targets RV 0.65 / astrometric 0.55 / imaging 0.35.
- RV epoch table: per-epoch precision needed for 5-sigma amplitude
  detection at K=0.5 km/s, sigma_epoch <= K*sqrt(n_ep/2)/5,
  n_ep in {3,6,12,24}. Amplitude sensitivity only; period/inclination
  completeness is a calibration item, not derived here.

## Bars
1. Sample size: N per bin for sigma_f<=0.020 at f=0.2, alpha<=0.02
   reported across eps; bar PASS if eps>=0.6 needs N<=1500/bin
   (statistics is not the wall at Gaia-scale samples).
2. Calibration wall: delta_eps allowed for systematic sigma_f<=0.010
   (half budget) at f=0.2 reported; bar PASS if the requirement is
   delta_eps <= 0.05 absolute at eps=0.8 (i.e. completeness must be
   calibrated to a few percent, the real design driver).
3. Vin median: n_det for sigma_ln<=0.12 reported; bar PASS if
   n_det<=100 (median precision is cheap once triples are found).
4. Selection bias: naive median bias and IPW bias in MC reported;
   bar PASS if naive bias >= +15% (selection matters) AND IPW with
   true selection recovers median within +-6%, with +-20% Vin50
   mis-calibration bias reported honestly either way.
5. Acceptance rule frozen: prior accepted for a branch call only if
   per-bin posterior sigma_f<=0.020 AND sigma_ln(Vin med)<=0.12 AND
   eps calibrated within bar-2 tolerance by injection-recovery on
   the actual pipelines; otherwise no branch call, publish prior
   as-is. Grade ceiling CONSTRUCTED design. NOT SOLVED physics,
   ledger untouched (84). Push + varied post per standing rule.
