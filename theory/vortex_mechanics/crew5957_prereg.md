# Crew 5957 prereg — tick driving in canon: c=a/tick, s bound, E2/|E1| from tick harmonics
Date 2026-12-23. Written BEFORE computing (script after this file).
Novelty grep first: CPQR-SOLVED.md/STATUS.md "kapitza" = Crew 642/648
(vacuum V0, closed) + 5954 thread; "5957" absent; voxel hits are
315/317 (manifesto/Nyquist, closed); a=1.372937e-15 m postulated
(166/167 NOT SOLVED derivation). No discrete-tick (1-bit alternating
E1, period 2 ticks) Kapitza/Floquet entry. Closed 5918-5956 not
repeated: no 5954 continuous-cos re-run, no Bessel phase-mod (5954 H2a
dead), no Coxeter menu, no selection re-score (5954 enrich values used
as given brackets only). Ledger 84 (42/18/22/2) unchanged unless
SOLVED-grade; ledger/STATUS not edited by this crew.

## Setup (fixed here)
Canon inputs ONLY: a=1.372937e-15 m (postulated), c exact SI,
tick tau=a/c (voxel c=a/tick), 5954 model f*(x)=cos x-(1/4)cos2x
(E1=-1,E2=+1/4), tick modulates E1 with 1-bit alternative states:
E1(t)=-1+delta*g(t), delta=1, g=+-1 square wave flipping each tick
(full period 2 tau; fundamental Omega=pi/tau). Dimensionless time
u=omega0*t, L:=omega0*tau (order-parameter curvature frequency in
tick units — NOT in canon; this is the quantity to bound).
5954 results taken as given: A_eff=s^2/4>0, B_eff<0, E2_eff=
1/4+s^2/8, basin radius s, Floquet (cos drive) stable kappa=
delta/Omega'^2<0.45402, D5 enrich row(P) 6.56x at s=0.3, 7.18x at
s=0.5, collapse at s=1.0 (cliff in (0.5,1.0]).

## Hypotheses / tests
T1 (s from tick harmonics): general Kapitza A_eff=(1/4)sum_n
(a_n/(n Omega'))^2, a_n Fourier coeffs of g, Omega'=pi/L.
Square g: a_n=4/(pi n) odd n only. Predict s_eff^2:=4A_eff=L^2/6,
i.e. s_eff=L/sqrt(6); at natural L=1 (omega0=c/a) s=0.408, inside
5954 enrich bracket (0.3,0.5). Waveform controls (same period/delta):
sinusoid s=L/pi; triangular +-1 (compute series); these bound
waveform sensitivity. Kill: if series sum != closed form to 1e-12.
T2 (exact Floquet, square drive): q''=-g(u)q, intervals of length L
with q''=-q then q''=+q. Predict monodromy trace=2 cosh(L)cos(L),
stable iff |cosh L cos L|<=1; find first boundary L*>1 by bisection;
L=1 predicted stable. Physical window: omega0<L*/tau, hbar*omega0
bound in MeV. Lattice control: zone-edge omega=2c/a (L=2) predicted
check vs L* (if L=2 unstable, canon max-frequency reading fails).
T3 (ratio from tick harmonics): Kapitza spatial-2nd-harmonic shift
Delta(E2/|E1|)=s_eff^2/8=L^2/48 (square). Tests: (i) bare E2=0 =>
ratio=L^2/48, =1/4 requires L=sqrt(12)=3.464 — check vs T2 window
and s cliff; (ii) bare 1/4 => eff 1/4+L^2/48 (13/48 at L=1), exact
1/4 eff requires bare 1/4-L^2/48 (11/48 at L=1): tick shifts, does
not derive, unless a canon quantity fixes L AND bare value.
Temporal-harmonic control: square g has zero 2nd temporal harmonic
(a_2=0 exactly), so no direct a2/a1=1/4 route.
T4 (canon fixing of L): search stated canon quantities only:
omega0=c/a (L=1, assumption), 2c/a (L=2), pi c/a, 2pi c/a, and
hbar c/a=143.7MeV scale. L counts DERIVED only if a canon equation
(not dimensional analogy) fixes omega0; else L=1 is a named
assumption and s is conditional. No menu search beyond these.
T5 (ODE sanity): integrate q''=-g(u)q (L=1, q0=0.1,0.39 inside
basin s=0.408; nonlinear -1/2 q^3 term from 5954) >=200 ticks,
predicted bounded |q|<1; L=2 control predicted escape/growth.

## Bars
SOLVED: L derived from canon equation (T4) AND s in enrich window
AND Floquet stable AND E2/|E1|=1/4 derived (bare or eff, stated)
within 0.6% with no fit/assumption.
PARTIAL: s_eff formula + exact Floquet window + ratio-shift bound
quantified, L=1 conditional point inside window, but L or ratio
remains assumption/input.
NOT SOLVED: L=1 unstable, or s_eff outside (0,0.5] enrich-safe zone
at L=1, or series/Floquet analytic forms fail numeric check.
Independent rerun: verify script recomputes Fourier coeffs by
numeric integration, monodromy by RK4 ODE (no analytic matrices),
L* by scan, constants from a,c,hbar independently.
