# Crew 6052 — sharper gate + MC likelihood stack, frozen new-blind design
**Grade: CONSTRUCTED frozen packet, preregistered bar PASS (5/5
legs, after two disclosed simulation-repair addenda). NOT SOLVED:
no new blind sample scored, clusters/gate not solved, gate
endpoints remain settings. Ledger untouched (84).**
PREREG sha256 60c83ed8 frozen before compute; addenda bd64b442 /
8f15ea37 repair simulation defects only (intrinsic scatter in
generation; untruncated generative fgas range). Rerun
byte-identical (run.log = run_rerun.log, summary.json identical).

## Frozen hypothesis + estimator
Sharper gate SGD: full profile-D suppression below 1e14 Msun,
log-fade to zero at 2e14 (old GD fade ended 3e14), pure Model B
above 2e14. Hypothesis generated from seen bins (6038/6043/6049:
groups need D, transition centred under B, old gate over-suppresses
transition by ~19-23%); only a new blind can test it.
Estimator: MC log-q likelihood stack — per system 2000 draws of
(M,Mgas) lognormal measurement noise, q recomputed exactly,
Jensen bias b_i and variance s_i^2=var(ln q*)+0.15^2 per system,
Gaussian likelihood for mu=ln A per bin. Repairs 6049's
linearised errors (MC/analytic sd ratio was 1.68).

## Simulation validation (n=90 design: 40/35/15, 60 catalogues)
Design noise (sig_lnM 0.15-0.40): SGD truth median mu overall
-0.009, transition +0.015 (recovery bar |mu|<=0.05 PASS);
68% coverage overall 0.75, transition 0.65 (bar [0.50,0.85]
PASS); transition true-model-first fraction SGD 0.80, GD 0.93,
B 0.95, average 0.89 (bars >=0.60 / >=0.70 PASS); median
delta-loglik SGD +2.1, GD +2.6, B +13.7.
Current noise (sig_lnM median ~1.03, as in 6043): estimator
biased (SGD median mu overall -0.060, coverage 0.17; GD first
only 0.40) — the design requirement median sig_lnM<=0.40 is
essential, not cosmetic. SNR~1 samples cannot carry this test.
Disclosed limits: B-truth catalogues are conditional on the
~25% of draws where B admits an fgas solution at all (B requires
near-zero gas at group masses; resample fraction 0.75), so B
discrimination is overstated as a population statement. Template
covariates resampled from seen pool; clusters-bin templates fall
back to transition pool (seen clusters n=2). Intrinsic scatter
sigma_int=0.15 assumed in both generation and estimator.

## Seen-sample diagnostic (6043 n=74, direction only, NOT scored)
MC stack A (mu): overall SGD 0.915 (-0.089+-0.036) vs GD 0.861
(-0.150) vs B 1.325 (+0.281); transition SGD 0.919 (-0.085+-0.054)
vs GD 0.794 (-0.231) vs B 1.000 (0.000). Direction leg PASS:
sharper gate removes most of the old gate's transition
over-suppression on seen data, but B is still centred in
transition and SGD still sits ~8% low there and overall — the
seen sample does not confirm SGD, it only fails to kill the
direction. Groups SGD 0.931 vs universal BD 1.036; clusters
n=2 uninformative. Aperture mismatch and SNR~1 persist in seen
data. WALLABY loss unchanged.

## Frozen new-blind design (design.json)
Direct WL M500 + Mgas inside same r500, unseen vs 6038/6039/6043,
n>=90 (groups>=40, transition>=35, clusters>=15), median
sig_lnM<=0.40, frozen estimator/gate/controls, blind bar frozen
in PREREG (SGD |A-1|<=0.15 and |mu|<=2se overall; bins |A-1|<=0.20;
SGD loglik0 > GD,B; SGD transition closer than GD). Pass =
sharper gate supported blind (not clusters solved). Fail =
sharper gate as frozen refuted, no retune on that sample.
Next: assemble a sample meeting the design (per-cluster
Mgas(<r500,WL) catalogue is the clean route) and score once.
