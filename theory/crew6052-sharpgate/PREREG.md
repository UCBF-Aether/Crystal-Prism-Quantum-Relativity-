# Crew 6052 PREREG — sharper gate + MC likelihood stack, frozen new-blind design
Frozen 2026-12-27 before any Crew 6052 computation. This crew does
NOT score a new blind sample and does NOT retune on seen data. It
freezes (a) a sharper-gate hypothesis, (b) an MC likelihood stack
estimator repairing Crew 6049's linearised-error flaw, and (c) a
new-blind design with simulation-priced power, so the next direct-WL
sample can be scored once, unchanged. Grade ceiling: CONSTRUCTED
frozen packet. Clusters/gate are NOT solved by this crew; the
sharper gate is a hypothesis generated from seen aggregate bins
(6038/6043/6049: groups need full D, transition 1-3e14 is centred
under B and over-suppressed -19% under the old 1->3e14 fade), and
only a new blind sample can test it. WALLABY loss unchanged.
Ledger untouched (84).

## Frozen sharper gate (hypothesis, endpoints are settings)
Old gate (6039, frozen then): G=1 for M14<=1, G=0 for M14>=3,
G=1-log10(M14)/log10(3) between. Sharper gate, frozen here:
  G2(M14) = 1                      M14 <= 1
          = 1 - log10(M14)/log10(2)  1 < M14 < 2
          = 0                      M14 >= 2
i.e. the fade completes by 2e14 instead of 3e14; full D in groups
is unchanged, transition systems above 2e14 are pure Model B.
Model SGD = Model B screened excess with Se = 1 - G2*(1-S),
S=min(1,excess^-0.25), all other Model B machinery identical to
crew6043/6049 predict() (reservoir w=0.31, fs=0.01875, a0(z)=a0*E(z),
cosmic a0=1.043442e-10). Controls frozen: B (no D), GD (old gate),
universal BD, MONDx2. No other gate shape/endpoint will be tried
in this crew; any other shape is a future preregistration.

## Frozen MC likelihood stack estimator
For each system i and model k: q_i = R_k(z,M_obs,fgas_obs)*(fgas_obs+fs),
ideal 1 (6049 forward ratio, no inversion). Measurement noise is
propagated by Monte Carlo, not log-derivatives: ND=2000 draws
(seed fixed in script) of lnM* ~ N(lnM_obs, sig_lnM^2) and
lnMgas* ~ N(lnMgas_obs, sig_lnMgas^2), q recomputed exactly per
draw. Per system: bias b_i = mean(ln q*) - ln q_obs (Jensen /
nonlinearity correction), variance s_i^2 = var(ln q*) + sigma_int^2,
sigma_int=0.15 named setting. Corrected log-ratio y_i = ln q_obs - b_i.
Gaussian likelihood for stacked log-amplitude mu=ln A:
  mu_hat = sum(y_i/s_i^2)/sum(1/s_i^2),  se_mu = 1/sqrt(sum 1/s_i^2),
  A = exp(mu_hat), chi2 = sum((y_i-mu_hat)^2/s_i^2),
  loglik(mu) profiled; model comparison by loglik at mu=0
  (model exactly right) with the disclosed approximation that
  b_i,s_i are model-dependent plug-ins from the same data.
Bins by observed M14: groups <1, transition 1-3, clusters >=3,
plus overall. This estimator, ND, seed policy, and sigma_int are
frozen for the new blind; sensitivities may be reported, not bar.

## Simulation validation + power (design pricing, not data)
Generative simulations with known truth. Template covariates
(z, sig_lnM, sig_lnMgas) resampled with replacement from the seen
6043 n=74 pool within bin; M_true log-uniform in bin range
(groups 0.3-1, transition 1-3, clusters 3-10, in 1e14 Msun);
fgas_true solved numerically so the TRUE model gives q=1 exactly
at (z,M_true,fgas_true); systems with no solution in
fgas in [0.005,0.20] are resampled and counted. Observed
M_obs,Mgas_obs lognormal about truth with template sigmas.
Two noise scenarios: (i) current: template sig_lnM as seen
(median ~1.03); (ii) design: sig_lnM redrawn uniform 0.15-0.40,
sig_lnMgas capped at 0.20. Truths: SGD, GD (old gate), B.
Catalogue size = proposed blind design: groups 40, transition 35,
clusters 15 (n=90). NCAT=60 catalogues per truth x scenario;
inner MC ND_SIM=250 draws (estimator identical otherwise).
Reported: mu_hat bias (median) and 68% CI coverage per bin under
SGD truth; transition-bin discrimination: fraction of catalogues
where loglik(mu=0) ranks the true model first among {SGD,GD,B},
and median delta-loglik true-vs-best-wrong, per truth/scenario.

## Bars (PASS = CONSTRUCTED frozen packet ready to score blind)
1. Recovery (SGD truth, design noise): |median mu_hat| <= 0.05
   overall and in transition; 68% CI coverage in [0.50,0.85]
   overall (NCAT=60 binomial width disclosed).
2. Discrimination (design noise): transition true-model-first
   fraction >= 0.70 averaged over the three truths, and >= 0.60
   for SGD truth specifically.
3. Seen-sample diagnostic (6043 n=74, NOT a score): MC stack
   computed for SGD/GD/B; SGD transition |mu_hat| < GD transition
   |mu_hat| (direction check only; no grade rests on seen data).
4. Rerun byte-identical; prediction/design JSON frozen with hashes.
If bars fail, report PARTIAL with the failing leg named and the
design revised only in a future preregistration (e.g. larger n or
tighter sig_lnM requirement priced by the same simulations).

## Frozen new-blind design (to be scored once, unchanged)
Sample: direct weak-lensing M500 (not WL-calibrated proxy scale),
Mgas measured inside the SAME r500 aperture (repairing the
6043 500kpc-vs-r500 mismatch), systems not in any seen list
(6038 XXL-100, 6039 CCCP scored, 6043 HSC-XXL n=74), fs fixed,
no SNR cut beyond the design noise requirement that the sample
median sig_lnM <= 0.40 (if unmet, score anyway and report the
current-noise power row; do not cherry-pick systems).
Target n>=90 with groups>=40, transition>=35, clusters>=15;
if a bin falls short it is reported, not merged post-hoc.
Score SGD primary vs GD/B/BD/MONDx2 controls with the frozen MC
likelihood stack. Blind bar (frozen now): SGD overall
|A-1|<=0.15 AND |mu_hat|<=2 se_mu; every bin n>=8 |A-1|<=0.20;
SGD loglik(mu=0) > GD and > B overall; SGD transition
|A-1| < GD transition |A-1|. Pass = sharper gate supported blind
(still not clusters solved: endpoints remain settings, group
aperture/sample systematics and WALLABY stand). Fail = sharper
gate as frozen is refuted; no endpoint retune on that sample.

## Addendum (2026-12-27, after first run, methodological repairs only)
First run: BAR FAIL on coverage leg only (design/SGD cover68
overall 0.87 vs bar <=0.85); recovery/discrimination/seen-direction
passed. Two simulation defects identified, neither touches the
gate, estimator, bars, or blind design: (1) generative truth had
zero intrinsic scatter while the estimator carries sigma_int=0.15,
so coverage is mechanically >68%; repair: per-system intrinsic
log-q scatter eps~N(0,sigma_int) in generation (fgas solved for
q=exp(eps)), matching the estimator assumption. (2) B-truth
fgas solutions fall below the 0.005 floor in 99.8% of draws
(B requires very low fgas at group masses), so B catalogues were
a heavily selected subset; repair: solver range widened to
[0.0005,0.20], resample fraction still reported. Rerun once with
these repairs; bars unchanged.

## Addendum 2 (2026-12-27, after addendum-1 run)
Addendum-1 run: BAR FAIL coverage only (0.37); resample fraction
11% under SGD truth shows the intrinsic-scatter target truncates
against the fgas solver bounds, biasing generated eps negative.
Repair: purely generative solver range widened to [0.00005,0.40]
(no physical claim; generated fgas outside [0.005,0.20] is a
simulation device so truth/scatter are untruncated). Gate,
estimator, bars, blind design unchanged. Final rerun.
