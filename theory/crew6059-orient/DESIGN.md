# Crew 6059 — orientation-anisotropy leg: real-data protocol

Purpose: a wide-binary test leg that unseen triples cannot fake.
Angle-averaged boost (6041/6047 thresholds unchanged: B>=1.10 kills
screened, B<=1.03 kills unscreened at 5-15 kAU) is hostage to the
triple prior (6053/6056). The unscreened branch additionally predicts
signed anisotropy B_par-B_perp = +0.027/+0.086/+0.140 at 10/15/30 kAU
(6047 two-body); screened branches predict isotropy. Triple jitter is
isotropic, so it can dilute an orientation slope but not create one.

## Frozen estimator
A = slope of winsorised log u (u=v_proj^2 s_proj/GM, clip [-3,2]) on
w = dB(s)(cos^2 phi - 1/2), s_proj 8-30 kAU, intercepts per s-bin
(8-11/11-15/15-21/21-30), dB from the 6047 table, phi = angle between
projected separation and projected external-field (ge) direction.
Secondary: far-bin (15-30) aligned-minus-perpendicular log-median u.
Placebos mandatory: phi+45deg ~0, phi+90deg sign flip, phi shuffled
~0, control bin 2-4 kAU unscaled slope ~0.

## Protocol
1. Publish ge direction model before analysis (Galactic potential
   model + solar position frozen; per-system projected ge direction
   and |ge_sky|/|ge| recorded). Primary sample: |ge_sky|/|ge| >= 0.7
   (field mostly in sky plane; LOS field dilutes phi, never fakes A).
   Report dilution factor from the ge geometry distribution.
2. One catalog, cuts/bins/catalog hash frozen (6053 protocol). A is
   computed blind (phi offset by unknown rotation) alongside CAL/FWD.
3. Stratify/match orientation bins on s, total mass, distance,
   Galactic latitude, RUWE/quality flags: anything correlating phi
   with sky position or selection can fake a slope. Covariate-adjusted
   A (adding those regressors) is the headline; raw A is a cross-check.
   A phi-correlated triple fraction (e.g. via Galactic latitude) is
   the named failure mode — the stratification is what closes it.
4. Decision use: A>0 at >=3 sigma with placebos clean kills screened
   branches independently of the triple prior. A consistent with 0
   does NOT kill unscreened unless sigma_A <= A_expected/3 with
   A_expected attenuated for measured f/Vin and ge dilution
   (simulation: A=0.61 at f=0, 0.47 at f=0.2, Vin=0.35 — projection
   through phi and winsorising already attenuate the nominal 1).
5. Power honesty: slope alone needs ~55k systems at s=8-30 kAU for
   3 sigma at f=0.2 (sd(A)=0.31 at n=14.2k). It is a degeneracy-
   breaking leg inside the 6053 forward fit (orientation cells), and
   an RV-clean subsample leg (f~0: A=0.61, sd 0.19 at same n), not a
   cheap standalone verdict at current catalog sizes.
6. Publish A, placebos, covariate-adjusted A, and the angle-averaged
   B together; disagreement pattern diagnoses which systematic rules.

## Honest scope
Synthetic population named (6053 assumptions); ge taken in sky plane
in simulation, real dilution priced in step 1/4, not simulated.
Equal-mass two-body dB table (6047); unequal masses reshape dB(s).
No real data scored. WALLABY loss stands. Ledger untouched (84).
