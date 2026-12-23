# Crew 5962 prereg — CHARGE FROM DRIVEN ALTERNATIVES
Date 2026-12-23, BEFORE computing (script after this file).
Novelty grep CPQR-SOLVED.md + STATUS.md: "5962", "driven alternative",
"alternative linear", charge<->Kapitza, w_R<->alternat*, sideband<->charge
all 0/0. Closed 5918-5959 not repeated: no alpha group-algebra/ratio hunt,
no Wyler re-derivation (value used as given baseline only), no selection
re-score, no 5954/5957 Kapitza re-run (their drive taken as given).
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged unless SOLVED-grade; ledger/STATUS not edited.

## Given context
Y(f)=<f,w_R>+B-L(f) exact SM (Crew 421: four w_R in one W(D5) orbit,
|W(D5)|=1920, words fix colour/B-L/generation; B-L not Cartan/commutant,
so sin2=2/(|Yvec|^2+2) blocked). w1=(0,0,0,1,1,0,0,0),
w2=(0,0,0,1,-1,0,0,0), w3=(0,0,0,0,0,1,1,0), w4=(0,0,0,0,0,1,-1,0).
Wyler D5 alpha PARTIAL: 1/alpha=137.03608245 (+0.61ppm), why-D5 open.
Unique-D5 enrichment ~7x quartic+pinning; driven Kapitza selection
5954/5957 (1-bit square tick, s_eff=L/sqrt6=0.408 at L=1, basin s).
Targets: alpha^-1=137.036 within 1%, sin2thetaW=0.23122 if reachable.

## Hypothesis / model (fixed here)
Driven alternatives: tick alternates the hypercharge frame among the
alternative linear states w_i (charge assignment Y_i(f)=<f,w_i>+B-L is
linear in w_i), square wave period 2 ticks (5957), duty p for a pair
(p=1/2 symmetric), equal occupancy for all-4. B-L fixed under drive
(421 words fix it), so all oscillation is in t_i=<f,w_i>.
Predictions to test:
P1 Linearity no-go: time/Floquet zero-harmonic charge is exactly
  Ybar=<f,wbar>+B-L, wbar=sum p_i w_i; Kapitza 1/Omega^2 ponderomotive
  correction to a LINEAR operator is identically 0 (5954 term came from
  nonlinear sin x). No drive-generated shift of charge eigenvalues.
P2 Geometry: w_i pairwise orthogonal, |w_i|^2=2 (check). Pair wbar
  |wbar|^2=1 at p=1/2, all-4 |wbar|^2=1/2; r:=|wbar|^2/2 = p^2+(1-p)^2
  (pair), 1/4 (all-4). Over 240 E8 roots: mean t_i^2=1/2, mean
  (t1-t2)^2=1, pair Var(t) mean=1/4 (RMS dY=1/2, dQ=1/4), all-4 3/8.
  tbar distribution over roots: fraction outside SM t-set {-1,0,1}
  reported; exact SM assignment only at p in {0,1} (interior convex
  combo of distinct t values; -1/+1 midpoint exception counted).
P3 Trace/sin2: per 16-plet Tr t^2=8, Tr(B-L)^2=16/3, Tr Y^2=40/3
  hence Tr(t(B-L))=0 (each frame); Tr(Ybar^2)=8r+16/3 ASSUMING
  Tr(t_i t_j)=0 i!=j on fermion set, justified only via root covariance
  sum_f f f^T=60 I over 240 roots (mean t_i t_j=(60/240)w_i.w_j=0) and
  mean t^2 match 1/2=8/16 — flagged assumption A-trace, sensitivity:
  sin2 range if Tr(t1t2) in [-8,8] also reported.
  sin2(GUT)=1/(1+Tr(Ybar/2)^2/Tr T3^2), Tr T3^2=2 => 3/(5+3r):
  single 3/8, pair 6/13=0.4615, all-4 12/23=0.5217. Reachable convex
  range [3/8,12/23]; 0.23122 needs r=2.66>1 impossible. Drive moves
  sin2 AWAY from target (wrong direction even before running).
P4 Alpha: at fixed alpha2, alpha=alpha2 sin2; Wyler baseline
  alpha^-1=137.03608245 single-frame => pair 137.036*(3/8)/(6/13),
  all-4 *(3/8)/(12/23), both predicted >1% off (approx -18.8%, -28.1%).
  Duty tolerance for alpha within 1%: minority duty <=~1.3%.
  Quadratic control: instantaneous Tr Y^2 is SM-exact every tick
  (permutation), so total coupling power unchanged; sideband fraction
  (TrY^2-TrYbar^2)/TrY^2 predicted pair 30%, all-4 45% of hypercharge
  power at odd tick harmonics, first-harmonic dY amplitude (2/pi)|dt|,
  sideband quantum hbar*Omega=pi*hbar*c/a (a=1.372937e-15m postulated,
  5957) approx 451 MeV. Charge universality per root broken by Var.
Controls: p=0,1 recover single frame (r=1,sin2=3/8,Var=0); p scan
{0,.01,.05,.1,.25,.5}; sinusoid vs square zero-harmonic identical
(linearity), only sideband spectrum differs.

## Bars
SOLVED: driven frame gives exact SM charges AND sin2 within 1% of
0.23122 AND alpha^-1 within 1% of 137.036, no fit/duty tuning.
PARTIAL: exact no-go + quantified bounds (P1-P4 verified, reachable
range excludes target, duty tolerance + sideband fraction stated).
NOT SOLVED: predictions fail (e.g. w_i not orthogonal, root moments
differ, A-trace sensitivity overturns exclusion) or no quantified bound.
Independent rerun: verify script, roots built differently (itertools
spinor parity vs recursion), exact Fractions for traces/sin2, duty
tolerance by bisection vs closed form.
