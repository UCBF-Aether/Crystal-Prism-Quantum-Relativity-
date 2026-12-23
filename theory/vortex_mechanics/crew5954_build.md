# Crew 5954 — DRIVEN STATE: clock-tick Floquet/Kapitza stabilisation of f*

Date 2026-12-23. Prereg `crew5954_prereg.md` before computing
(novelty: Floquet hits 635/638/894/1490, none driven stabilisation
of 5952's f*; closed 5918-5953 not repeated). Script
`crew5954_check.py` exit 0, log `crew5954_check.log`, numbers
`crew5954_summary.json`. Independent `crew5954_verify.py` (seed 777,
N=10000, Omega=7 Floquet) exit 0 agrees (below).
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged, reported not edited; STATUS untouched.

## Verdict: PARTIAL (driven stabilisation + selection quantified; ratio NOT derived)
Prereg PARTIAL bar met: Floquet-stable regime exists, ODE bounded
inside predicted basin, U_eff D5 enrichment >=2. SOLVED not met:
no pre-listed staircase quantity fixes E2/|E1|=1/4, tick form/
amplitude/frequency are inputs, rep A2/joint remain 0 in row(P).

## Mechanism
Tick modulates first harmonic: E1(t)=-1+delta cos(Omega t), E2=1/4,
f(t,x)=f*(x)-delta cos(Omega t) cos x, f*=cos x-(1/4)cos2x.
Kapitza averaging: U_eff=f*+(delta^2/(4 Omega^2)) sin^2 x.
With s=delta/Omega: A_eff=s^2/4>0 (stable, was 0 at a global max),
E2_eff=1/4+s^2/8, B_eff=-(3+2s^2)/24<0 (selecting sign kept).
s=0.3: A_eff=0.0225, B_eff=-0.1325, E2_eff=0.26125 (series-fit
A_numeric 0.02249987). Exact 1/4 is only the s->0 marginal limit:
any stabilising drive pushes ratio above 1/4 by s^2/8, in exchange
for basin radius ~s and well depth s^4/8 (s=0.3: depth 0.00101,
shallow — stated, not hidden). Static-equivalent control identical
to U_eff scoring exactly, because sin^2x=(1-cos2x)/2: at this order
Kapitza stabilisation IS an E2 shift, no extra selection magic.

## Floquet / ODE stability (script + verify)
Linearised q''=-delta cos(Omega t) q (Mathieu a=0), monodromy
max|mult|=1 (det=1) for kappa=delta/Omega^2 = 0.01,0.05,0.1,0.3;
unstable kappa=0.5 (2.420), 1.0 (16.07), 2.0 (52.07), 5.0 (259.3).
Boundary kappa*=0.45402 (bisection, |trace|=2; verify Omega=7:
kappa 0.454 trace -1.9996, 0.5 mult 2.420 identical). Drive must
be fast: delta < 0.454 Omega^2.
Nonlinear ODE 200 ticks, Omega=20, delta=6 (s=0.3): q0=0.1 bounded
max|q|=0.103; q0=0.29 (inside basin 0.3) bounded 0.299; q0=0.6
escapes (max 5.68); no-drive q0=0.1 escapes (6.18, rolls to pi);
slow drive kappa=2 escapes. Basin prediction confirmed both sides.

## Selection (N=20000 seed 5954, minimise U_eff, t=1, strict win)
row(P) D5 enrich: s=0: 6.07 (control, cf 5952 5.78 seed diff);
0.1: 6.14; 0.3: 6.56; 0.5: 7.18; 1.0: 0.0 (cliff, E2_eff=0.375,
E2-blind side); 1.5: 0.0. A2/joint 0 in row(P) at all s.
C+U: D5 6.19/6.28/6.64/6.58/4.46 (s=0/0.1/0.3/0.5/1.0), A2 24.98
(s<=0.5), joint 28.73 (n=76) -> 64.26 (n=170, s=0.3) -> 234.36
(n=620, s=0.5) -> 0 (s=1.0). Verify seed 777: row 6.01/6.49/7.12/0,
C+U joint 40.82 (n=54)/58.21 (n=77)/213.95 (n=283)/0 — joint jump
with s is real in both seeds but C+U support itself remains the
underived 5940 input; do not read 234x as derived joint selection.

## Ratio 1/4: not derived (H2 fails, prereg sign error owned)
Prereg H2a wrote target R=E2eff/E1eff=+1/4 with sign-flipped branch
— inconsistent (sign-flipped means R=-1/4). Corrected in verify:
phase-modulated tick from bare (1,-1/4) gives A_eff=0 iff
J0(a)=J0(2a); nontrivial root a**=2.6117 (0.8313 pi), J0=-0.10228,
E1eff=-0.10228, E2eff=+0.02557, R=-0.25 exactly — but a** is a
fitted tick amplitude, no staircase candidate near it: pre-listed
a in {2pi/h,pi/h,4pi/h, h=12/18/30; pi/2; sums} max 1.082, all
E1eff>0 (stable branch, R from -0.248 to +0.161, best vs prereg's
+1/4 was pi/2 at 35.5% error, wrong branch anyway). Sign flip
needs a>2.405 (first J0 zero); Coxeter angles are far too small.
H2b: Kapitza margin forces ratio >1/4 strictly (above); no
staircase quantity fixes s. H2c menu audit: 12/(18+30)=1/4 exists
but menu-saturated (3 expressions incl. permutations in the small
pre-listed grammar; mechanism-free) — numerology, not derivation.
H2d root ratios 40/240=0.167, 72/240=0.30, 126/478=0.264: none 1/4.

## What is missing, exactly
Canon must supply: (i) a clock tick that modulates E1 (form above
asserted, not derived), with delta/Omega^2<0.454 and s~0.1-0.5;
(ii) bare sign-flipped branch E1<0<E2 near ratio 1/4 (drive
stabilises it, does not create it); (iii) C+U support for joint.
Upgrade vs 5952: the saddle operating point is no longer merely
"held at a max" — a fast tick makes it a genuine Floquet-stable
metastable state with quantified basin/depth/boundary, and
selection survives (row D5 6.56x at s=0.3) precisely in the stable
window, dying at s=1 where stability margin is largest. No
mass/alpha number. Ledger 84 stands.
