# Crew 6004A — Measured-fstar uniform holdout rescore

**Grade: PARTIAL / NOT SOLVED, screened loses to control. Ledger untouched (84).**
Script `crew6004a.py`, `run.log`, bar in `PREREG.md` frozen before scoring.

## Method / honesty
Same 12 holdout clusters and frozen models as 6003B (screened d=1,
MOND simple-nu, MOND excess x2). Only change: uniform fstar=0.015
replaced by measured scaling Chiu et al. 2016 (MNRAS 455,3367):
fstar=0.011 at M500=6e14 Msun, z=0.9, fstar ∝ M^-0.37 (1+z)^0.26,
applied per cluster. This is a measured relation, not direct per-cluster
stellar photometry for these 12; source excludes intracluster light (ICL).
Resulting fstar 0.0063-0.0111, median 0.0081 — about half the assumed
0.015. That assumption was flattering screened (stellar term carries
sqrt(N_eff) boost).

## Scores n=12 median/mean/worst %
| model | median | mean | worst |
|---|---|---|---|
| single vortex | 37.5 | 42.2 | 76.1 |
| two-component | 27.4 | 32.7 | 70.0 |
| screened d=1 | 19.6 | 23.4 | 62.2 |
| MOND | 44.3 | 48.6 | 78.3 |
| MOND x2 control | 7.7 | 13.9 | 61.4 |

Screened signed -10% to -62%, all underpredicted, beats MONDx2 on
0/12 clusters. Bar missed on every leg (median>15, mean>15, worst>25,
control not beaten). Compare 6003B uniform fstar: screened 11.8/16.6/56.2
vs MONDx2 9.9/13.1/58.5 — measured fstar reverses the near-parity;
ranking was indeed decided by the fstar assumption, against screened.

Sensitivities (none rescue): slope -0.28/-0.46 screened 19.0/19.8 median;
norm 0.010/0.012 -> 20.5/18.5; ICL x1.4 -> 14.8/19.6/59.3, still loses
MONDx2 8.6/13.5/60.1 (2/12); excl worst CL-J1226 screened 17.4/19.9/44.8
vs MONDx2 7.7/9.5/35.1.

## Verdict / upgrade
Cluster amplitude NOT SOLVED; screened scale was partly an artifact of
overstated fstar. Remaining routes: direct per-cluster fstar+ICL photometry
(unlikely to reach 0.015 given scaling+ICL sensitivity), derive larger
coherence/screening from field equation, or accept MONDx2-class generic
lensing factor. WALLABY loss unchanged.
