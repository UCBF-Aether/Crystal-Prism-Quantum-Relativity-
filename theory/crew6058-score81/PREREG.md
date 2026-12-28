# Crew 6058 PREREG — score frozen n=81 blind sample, PARTIAL ceiling
Frozen 2026-12-27 before any Crew 6058 scoring computation. This is
door 1 from Crew 6055: score the frozen assembled n=81 sample once
under the Crew 6052 frozen estimator, with design shortfalls declared
in advance. Grade ceiling: PARTIAL regardless of outcome, because the
Crew 6052 design bars were not met (n=81 vs >=90; groups 7 vs >=40;
transition 31 vs >=35; median sig_lnM 0.496 vs <=0.40; gas errors
absent). A pass cannot confirm the sharper gate at group scale (7
systems); a fail refutes the sharper gate as frozen on this sample
with no endpoint retune. Clusters/gate NOT solved either way.
Ledger untouched (84). WALLABY loss unchanged.

## Sample (frozen, Crew 6055)
crew6055_blindsample/sample.json, sha256
6c6b1f0aa19f79dbfc2d600b982c2a025c58859dfcaa2897462a2e1f9002e67e,
verified in-script before scoring; abort on mismatch. n=81
(Okabe+2025 eRASS1/HSC WL 70, Herbonnet+2020 MENeaCS 11), bins by
observed M14: groups 7, transition 31, clusters 43. Direct WL M500,
Mgas inside eROCOP R500 (median aperture ratio 1.028), unseen vs
6038/6039/6043. Primary score: all 81, no cuts.

## Model + estimator (frozen, Crew 6052, unchanged)
predict()/q_all()/mc_stack() copied verbatim from crew6052.py:
SGD sharper gate G2 (full D M14<=1, log-fade to 0 at 2e14), controls
GD (old 3e14 fade), B, BD (universal D), MOND (MONDx2). MC log-q
likelihood stack, ND=2000, seed 6058, sigma_int=0.15, per-system
Jensen bias correction, bins groups<1 / transition1-3 / clusters>=3
plus overall. fs=0.01875, cosmic a0, a0(z)=a0*E(z), reservoir w=0.31.

## One declared repair: missing gas errors
The eRASS1 VizieR table tabulates no Mgas error columns (Crew 6055
bar audit FAIL leg), so sig_lnMgas is absent for all 81. Declared
here, before scoring: primary sig_lnMgas = 0.20 for every system,
the cap Crew 6052's design-noise simulations used, as a named
setting. Sensitivities (reported, not bar): sig_lnMgas 0.10 and
0.30; exclude 8 poor-NFW-fit flagged systems; exclude the 1 system
with gas-match dz>0.05. No other repair, cut, or retune.

## Bar (Crew 6052 blind bar, unchanged; PARTIAL ceiling applies)
SGD overall |A-1|<=0.15 AND |mu_hat|<=2 se_mu; every bin n>=8
|A-1|<=0.20 (groups n=7 exempt by that rule, reported anyway);
SGD loglik(mu=0) > GD and > B overall; SGD transition |A-1| <
GD transition |A-1|. All legs pass = sharper gate supported on this
sample at PARTIAL ceiling (group leg untested at design strength).
Any leg fails = bar FAILED, failing legs named, no retune on this
sample. Rerun byte-identical required.
