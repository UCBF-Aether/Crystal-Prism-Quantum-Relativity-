# Crew 6059 preregistration — orientation anisotropy, triple-immune leg

Frozen before production compute. Exploratory scratch disclosed: a quick
extension of the Crew 6053 simulator with a sky-plane external-field axis
showed the far-bin (15-30 kAU) aligned-vs-perpendicular log-median
difference is ~+0.03..0.05 unscreened and ~0 screened across triple
fractions, with per-catalogue sd ~0.01-0.03 at ~10k far systems; a
capped-mean difference was noisier. Estimator below was chosen from that
scratch; bars are set loose relative to it. No real data scored.

## Question
Crews 6050/6053/6056: the angle-averaged wide-binary boost is hostage to
the unseen-triple prior (f to +-0.02, Vin to +-12%). Crew 6044/6047:
the unscreened branch predicts signed orientation anisotropy
B_par-B_perp = +0.027 (10 kAU), +0.086 (15), +0.140 (30), two-body
table; screened branches predict B=1 isotropic. Can an orientation
estimator be built that triples cannot fake, and what sample does it need?

## Estimator (frozen)
Primary: slope A in OLS of winsorised log u (u=v_proj^2 s_proj/GM,
clip log u to [-3,2]) on w = dB(s)*(cos^2 phi - 1/2), dB(s)=B_par-B_perp
log-interpolated from the Crew 6047 table (5/10/15/30 kAU), phi = angle
between projected separation and projected external-field direction,
sample s_proj 8-30 kAU, intercepts per s-bin (8-11/11-15/15-21/21-30)
absorbing any isotropic triple/separation trend. A=1 is the full
unscreened anisotropy as projected through phi; A=0 screened.
Secondary: far-bin aligned (|cos phi|>1/sqrt2) minus perpendicular
log-median u difference. Placebos: phi rotated 45 deg (expect ~0),
90 deg (expect sign flip), phi shuffled (expect ~0), control bin 2-4 kAU
slope with same w form (expect small vs far signal).

## Simulation (frozen)
Crew 6053 population (Opik a, lognormal M, thermal-ish e, isotropic
orientations), external field along sky X axis, B(theta,s) =
B_perp(s)+dB(s)cos^2(theta), theta = 3D separation angle to field,
velocity scaled sqrt(B); screened B=1. Triples: fraction f in
{0,0.1,0.2,0.3}, isotropic jitter Vin lognormal median in
{0.20,0.35,0.525} km/s. Paired base catalogues, 12 replicates,
60,000 generated each. No estimator input uses f or Vin.

## Bars
1. Null immunity: screened |median A| <= 0.30 in every (f,Vin) cell,
   and no cell median A > 0.30 (triples cannot manufacture signal).
2. Signal: unscreened median A >= 0.40 at f<=0.2, Vin=0.35; attenuation
   vs f reported honestly (magnitude may need triple prior; null may not).
3. Placebos: |A_45|, |A_shuffle| medians <= 0.30 unscreened f=0.2;
   A_90 median < 0 (sign flip); control-bin |A| median <= 0.30.
4. Power: report sd(A) at simulated N and N(s>=8) needed for 3-sigma
   separation of screened null from attenuated unscreened A at f=0.2.
5. Comparator: angle-averaged far-vs-control log-median shift moves
   with f under screened truth (the hostage), while A does not cross bar 1.

Grade ceiling: CONSTRUCTED design+validation / NOT SOLVED physics,
ledger untouched (84). Push + varied-voice post if bars pass.

## Addendum 1 (disclosed, after first production run)
Control-bin A as frozen is ill-posed: dB(s) at 2-4 kAU is ~0 (table
extrapolation crosses zero), so dividing by it inflates the slope
(screened median 1.57, unscreened 2.13 — a scaling artefact, both
truths alike). Control placebo is therefore the unscaled slope beta_ctrl
of winsorised log u on (cos^2 phi - 1/2) at 2-4 kAU, bar |median|<=0.10.
All other bars/estimators unchanged. Original failure recorded in REPORT.
