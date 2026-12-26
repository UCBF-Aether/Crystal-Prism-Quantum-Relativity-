# Crew 5999B — Merging-cluster sample scoring

**Grade: PARTIAL diagnostic / NOT SOLVED for clusters. Ledger untouched.**

## Question
Does the frozen galaxy vortex law, extrapolated to merging clusters with no new knobs, predict the observed lensing/dynamical mass boost over baryons, against MOND and NFW baselines?

## Sample (sourced, heterogeneous apertures — flagged)
7 named dissociative/merging clusters: Bullet 1E0657-56, MACS J0025.4-1222, El Gordo ACT-CL J0102-4915, Abell 2744, Musket Ball DLSCL J0916.2+2951, Abell 520, Sausage CIZA J2242.8+5301.
Inputs are published total mass + gas/stellar fractions (Bradac+2008 MACS0025 fgas=0.09, fstar=0.010; Menanteau+2012 El Gordo M500c=1.17e15, fgas=0.133, fstar<0.01; Mahdavi+2007 A520 fgas~0.15; Dawson Musket Ball 4.8e14, 86/12/2 composition; Ebeling+2010 A2744 M500/R500 with NASA/Merten fractions ~20% gas/<5% stars, aperture mismatch; Springel & Farrar Bullet masses, fgas=0.7x0.16; Jee+2015 Sausage M200, sim fgas=0.14). Harvey+2015 context: 72 collisions, dark mass detected 7.6 sigma, offset from stars 5.8±8.2 kpc — spatial offset is not scored here, only amplitude boost. This is a small heterogeneous sample, not a uniform survey; fractions/masses come from different apertures and methods, so scores are diagnostic, not precision.

## Method (script: crew5999b.py, run.log)
Observed boost = 1/f_baryon. R500 from literature where given, else M500 definition estimate.
- Baryons only: boost 1.
- MOND simple-nu: nu=1/2+sqrt(1/4+a0/gbar), gbar=GMbar/R500^2, a0=1.043442e-10 (cosmic frozen).
- Vortex asymptotic: boost=1+Vf^2 R500/(G Mbar), Vf^4=G Mbar a0. Turn-on factor set to 1 = upper envelope; any finite r0 turn-on only lowers it. Galaxy gas-law r0 is not extrapolated (no R_HI/R_disk for clusters) — that itself is a gap.
- NFW: halo mass fitted per cluster, boost = observed by construction. Score 0% is tautology, not prediction; NFW's real content is profile shape/offset behaviour, not scored here.

## Results (median / mean |pred-obs|/obs)
| model | median | mean | worst |
|---|---|---|---|
| baryons only | 85.7% | 84.5% | 90.0% |
| MOND simple-nu | 43.9% | 41.9% | 48.4% |
| Vortex asymptotic | 37.2% | 34.7% | 43.3% |
| NFW fitted | 0% by construction | — | — |

Excluding aperture-mismatched A2744: MOND 44.3/43.5%, Vortex 37.3/37.0%. Vortex beats MOND on amplitude in this sample but **underpredicts every cluster** (predicted boosts 3.2–5.7 vs observed 4.0–10.0). Consistent with Crew 107 Bullet amplitude shortfall. No new knob was added; adding one (cluster alpha/r0) would be fitting, labelled as such if done.

## WALLABY honesty
Galaxy-scale context must not be overstated: canonical pooled Gas 16.08/25.48% vs MOND 16.23/26.85%, but WALLABY (n=188) is a dual-bar loss, Gas 16.15/25.88% vs MOND 15.41/24.33%. Cluster amplitude here is a separate, worse regime; galaxy pooled win does not transfer.

## Verdict
NOT SOLVED for merging clusters. Vortex amplitude is closer than MOND simple-nu on this diagnostic but systematically short by ~37% median, and spatial offset (Harvey 72-collision test) is unscored by this amplitude test. Upgrade: uniform-aperture sample with lensing profiles + offset scoring, and a derived (not fitted) cluster turn-on/r0 law.
