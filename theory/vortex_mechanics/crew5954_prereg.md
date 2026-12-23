# Crew 5954 prereg — DRIVEN STATE: clock-tick Floquet/Kapitza stabilisation of f*, and staircase origin of E2/|E1|=1/4
Date 2026-12-23. Written BEFORE computing.
Novelty grep (before prereg): "5954" not in CPQR-SOLVED.md/STATUS.md;
"Floquet" hits are Crew 635 (Mathieu m*), 638 (Bloch c), 894, 1490 —
none is driven stabilisation of the 5952 saddle f*=cos x-(1/4)cos2x;
"Kapitza/ponderomotive/driven state" no selection-thread hit.
Closed 5918-5953 not repeated (no combinatorics/group/fiber/jewel/
E9-E11/clock-LCM/fractal/push/a0/phonon/tick-eigen/entropy/gradient/
Hooke/overlay/photon, no 5952 equilibrium re-run, no 5953 annealing).
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
reported, not edited; ledger/STATUS untouched.

## Context (given)
5952: A=0+B<0 impossible at stable equilibrium; sign-flipped
f*(x)=cos x-(1/4)cos2x (E1=-1,E2=+1/4) selects D5 5.78x row(P),
joint 29.86x C+U, but x=0 is global max. Missing: staircase quantity
fixing E2/|E1|=1/4 and a saddle/driven operating state.

## Hypotheses (fixed here)
H1 (driven stabilisation): clock tick modulates first harmonic,
E1(t)=-1+delta*cos(Omega t), E2=1/4 fixed, i.e.
f(t,x)=f*(x)-delta*cos(Omega t)*cos x.
Kapitza averaging predicts U_eff(x)=f*(x)+(delta^2/(4 Omega^2)) sin^2 x
+O(Omega^-3), hence A_eff=delta^2/(4 Omega^2)>0 (stable),
E2_eff=1/4+delta^2/(8 Omega^2), B_eff=-(3+2 delta^2/Omega^2)/24<0.
Linearised mode q''=-delta cos(Omega t) q (+1/2 q^3 nonlinear) is
Mathieu a=0; Floquet multipliers predicted on unit circle for
delta/Omega^2 small, with finite basin |q|<~delta/Omega from
U_eff=alpha q^2-q^4/8, alpha=delta^2/(4 Omega^2), well depth
delta^4/(8 Omega^4). Selection scored with U_eff (minimise, row(P),
t=1, strict win, geometry reused 5952 head) predicted D5 enrich >=2
for delta/Omega in {0.1,0.3,0.5,1.0} sampled, decaying as ratio grows.
Controls: delta=0 reproduces f* enrich ~5.78 (5952, seed/N may differ);
static A_eff-equivalent (no drive, E2=E2_eff) must give same scoring
to averaging order (checks Kapitza term is just E2 shift);
Omega->small (delta/Omega^2 large) Floquet predicted UNSTABLE
(|mult|>1) — drive must be fast, quantified boundary.
Direct ODE integration of q''=-d/dx f(t,x) from small q0 must stay
bounded over >=200 ticks in predicted stable regime and escape in
unstable regime (independent of averaging).

H2 (ratio from staircase): ONLY these pre-listed routes count as
derivation; anything else found is labelled menu/numerology.
 (a) Phase-modulated tick: bare stable-critical (E1,E2)=(1,-1/4),
     x->x+a cos(Omega t): E1_eff=J0(a), E2_eff=-J0(2a)/4,
     ratio R(a)=-J0(2a)/(4 J0(a)). R=1/4 iff J0(a)+J0(2a)=0.
     Candidate tick amplitudes fixed now: a in {2pi/h, pi/h, 4pi/h
     for h=12,18,30 (E6/E7/E8 Coxeter), pi/2, sum_h 2pi/h,
     sum_h pi/h}. Derivation requires a candidate giving R=1/4
     within 0.6% AND sign-flipped branch (E1_eff<0<E2_eff).
     The fitted root a* is reported as diagnostic only.
 (b) Kapitza self-consistency: stability margin A_eff>0 forces
     E2_eff/|E1|=1/4+delta^2/(8 Omega^2) >1/4 strictly; exact 1/4
     is the delta->0 marginal limit with zero basin/depth.
     Quantify deviation vs basin/depth tradeoff; this counts as
     derivation ONLY if a staircase quantity fixes delta/Omega
     from the candidate set {1/h, 2/h, sqrt(1/h), (h_i-h_j)/h_k
     combos of 12/18/30} giving a stated nonzero margin — else it
     is a quantified input, not a derivation.
 (c) Coxeter arithmetic menu audit: enumerate simple rationals
     from {12,18,30} (pair sums/differences/ratios, triple sums)
     equal to 1/4; if >=3 distinct such expressions exist, any
     single one is menu-saturated and cannot count as derivation
     without a mechanism. Count reported.
 (d) Projection-weight route: shell/root counts of staircase
     (roots 40 D5, 72 E6, 126 E7, 240 E8; folds 12/18/30) —
     pre-listed ratios N_i/(sum) etc. checked against 1/4 at 0.6%;
     same menu rule.

## Bars
SOLVED: H1 stable (Floquet |mult|<=1+1e-6, ODE bounded, basin>0)
 AND D5 enrich >=2 with U_eff AND H2(a) or (b) derives R=1/4
 within 0.6% from a pre-listed staircase quantity, no fit.
PARTIAL: H1 stabilisation+selection quantified (stable regime +
 enrich>=2 + unstable boundary) but ratio remains input/menu, OR
 ratio derived but stabilisation/selection fails one leg.
NOT SOLVED: Floquet unstable throughout sampled fast regime, or
 U_eff enrich <2 at all sampled delta/Omega, or ODE escapes in
 predicted stable regime.
Kill criteria: if static-equivalent control differs from U_eff
scoring beyond MC error, averaging claim killed; if a* fitted is
the only route to 1/4, H2 killed as derivation (reported honestly).
Independent rerun: separate verify script, different seed/N,
direct root-sum scoring + independent Floquet via ODE monodromy.
