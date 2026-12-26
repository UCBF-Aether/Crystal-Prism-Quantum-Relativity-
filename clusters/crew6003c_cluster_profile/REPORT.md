# Crew 6003C — Cluster profile shape: screened vs NFW/MOND

**Grade: PARTIAL diagnostic / NOT SOLVED. Ledger untouched (84).**
Preregistered bars in `PREREG.md`, script `crew6003c.py`, `run.log`.
Bullet main inputs from 5999A (Mlens~1.5e15 Msun, fbar=0.13, Mbar=1.95e14),
screened excess multiplier 1.642 from 6002B d=1 (N_eff=3.42, fractions
fg=0.112/fs=0.020). Observed anchor: projected M(<250 kpc)=2.8±0.2e14 Msun
main cluster, Bradač+2006 via Paraficz+2012 summary. Caveats up front:
projected aperture mass vs 3D Meff mismatch, point-baryon assumption
inflates inner Meff (extended baryons make inner errors worse), single
aperture anchor — no observed M(<1000 kpc) in hand to score shape directly.

## Profile table, Meff(<R) in 1e14 Msun
| R kpc | single r0=Ra0 | screened r0=Ra0 | screened r0=300 | screened r0=100 | MOND simple-ν | NFW c4 |
|---|---|---|---|---|---|---|
| 100 | 1.97 | 1.98 | 2.01 | 2.20 | 2.03 | 0.29 |
| 250 | 2.11 | 2.22 | 2.46 | 3.21 | 2.39 | 1.34 |
| 500 | 2.70 | 3.18 | 3.92 | 4.99 | 3.24 | 3.58 |
| 1000 | 4.63 | 6.35 | 7.56 | 8.22 | 5.19 | 8.00 |
| 2000 | 9.07 | 13.64 | 14.38 | 14.49 | 9.23 | 15.00 |

Ra0=510 kpc. NFW is a fitted-halo shape control (M200=1.5e15, c=4,
R200=2000 kpc), not a prediction; its inner deficit here is normalization/
concentration choice, a fitted halo would re-adjust.

## M250 score vs observed 2.8±0.2e14
Single −24.6%, **screened r0=Ra0 −20.9% (−2.9σ)**, screened r0=300 −12.0%,
screened r0=100 +14.5%, MOND −14.7%, NFW control −52.3%.
Preregistered bar missed: screened primary is just outside 20% and MOND
beats it at this aperture. r0 required to hit M250 exactly is 181 kpc,
not Ra0=510 kpc — cluster turn-on radius is still an undefined setting,
smaller than the coherence scale. Screening helps amplitude (6002B R500
score 12.4% median) but does not fix inner profile shape.

## Shape ratios M1000/M250 (log-slope 250→1000)
Single 2.19 (0.57), screened Ra0 **2.86 (0.76)**, screened 300 3.07,
screened 100 2.56, MOND 2.17 (0.56), NFW rs=500 5.99 (1.29).
NFW degeneracy: rs=125 kpc gives 3.03, mimicking screened shape — profile
shape alone cannot separate screened vortex from a fitted concentrated
halo. Joint amplitude+offset+profile required (6001A/6002B legs).
Asymptotically vortex and MOND Meff grow ~linear in R (isothermal-like),
NFW ~ln R; at 4000 kpc screened 26.9, MOND 17.4, NFW 24.2 (1e14 Msun).

## Bullet profile factor revisited
Meff/Mlens_total at R=1000: single 0.31, screened Ra0 0.42, screened
r0=100 0.55, MOND 0.35, NFW 0.53. The 5999A "factor ~3 short" conflated
aperture profile with whole-system mass (6001B already flagged); against
the actual aperture anchor M250, screened is ~21% short, not factor 3.
Remaining gap is turn-on radius + baryon extent, not amplitude screening.

## Prediction (falsifiable)
Uniform weak-lensing profiles to 1 Mpc on the merging sample:
screened r0=Ra0 predicts M1000/M250≈2.86 with boost rising with R;
MOND predicts 2.17. Ratio <2.0 kills screened-Ra0 shape; ratio ≈2.9
together with screened amplitude supports it over MOND. Fitted
concentrated NFW (rs~125 kpc) is degenerate on shape alone, so the test
must be joint with offset (6001A) and R500 amplitude (6002B), blind,
same apertures, projected masses compared like-for-like.

## Verdict / upgrade
Profile shape is discriminating in principle, screened model not solved
in fact: inner aperture short, MOND ahead at 250 kpc, r0 undefined.
Upgrade: derive cluster r0 (why ~180 kpc, not Ra0) from vortex field
equation or gas-law extrapolation, extended baryon profiles, projected
Meff forward-model, uniform lensing profile sample scored blind vs
MOND and fitted-NFW controls. WALLABY galaxy dual-bar loss unchanged.
