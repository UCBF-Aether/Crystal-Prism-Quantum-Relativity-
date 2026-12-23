# Crew 5952 prereg — B<0 root coupling WITH E2 cancellation, one mechanism

Date 2026-12-23. Written BEFORE computing. Ledger 84 (42 SOLVED /
18 DERIVED / 22 VERIFIED / 2 CONSTRUCTED), report only, do not edit
unless SOLVED-grade.

## Context / closed routes (not repeated)
5935 direction, 5936 potential form, 5937 quadratic-blind theorem +
lambda tuning, 5938 C+U joint cell, 5939 plain Josephson
F=E_J sum[1-cos] (B<0 conditional, coupling side fails, E2 dominates),
5940 support, 5941 Landau stability/arrow (incl. heating-spinodal
criterion F^2/(HQ) — distinct from below), 5942 canonical fixed-density
pin (~7x D5 row(P), B<0 + constraint identity inputs), 5943 E2
cancellation candidates C1-C5 (universal/deviatoric/complement/
constraint/projection; missing = derived gauge/constraint decoupling
trace channel per candidate while keeping E4), 5944 sign/bit,
5945-5950 mass/Hooke/photon routes. Joint 42.3x conditional on
1 bit/sign (task context). This crew must give B<0 AND A(E2)=0 from
ONE mechanism, not two separate inputs.

## Novelty grep (before compute, 2026-12-23)
Word "5952": 0 lines CPQR-SOLVED.md, 0 STATUS.md.
"josephson" (word, case-insens): 2 lines each (5939).
"spinodal": 0/0 in SOLVED/STATUS; 1 of crew59*_build.md (5941 heating
spinodal, different object, disclosed). "washboard" 0/0/0 builds.
"second.harmonic": 1 SOLVED / 0 STATUS / 0 builds59.
"phi-junction"/"φ-junction" 0/0. "tricritical" 0/0.
"critical current" 0/0. "barrier selection" 0/0.
"depinning": 0 SOLVED / 30 STATUS (old vortex context, not this
selection mechanism). Fresh angle = stability-boundary operating
point of a Josephson phase (below), not in 5918-5950.

## Mechanism (one idea, two realisations)
Operate the Josephson/vortex phase AT its stability boundary, where
curvature (the E2 coefficient A) vanishes by criticality, not by
subtraction; the quartic coefficient B is then fixed by the same
energy function. Candidate energy E_S(g)=sum_{r in S} f(g.r),
|g|=1 fixed amplitude, minimise E_S; f even analytic periodic.
Expansion f(x)=f0+A x^2+B x^4+C x^6+... so E_S = const + A*E2 +
B*E4 + C*E6 with E2=sum(g.r)^2 etc. Selecting sign is B<0 (5941/5942
convention: minimise, winner max E4 when A=0).
 (a) Two-harmonic (phi-junction) f(theta)=-E1 cos theta - E2 cos2theta.
     A=(E1+4E2)/2, B=-(E1+16E2)/24, C=(E1+64E2)/720.
     A=0 iff E1=-4E2. Two branches: stable-critical E1=+1,E2=-1/4
     (B=+1/8) and sign-flipped E1=-1,E2=+1/4 (B=-1/8, C=+1/48),
     f*(theta)=cos theta-(1/4)cos2theta.
 (b) Tilted washboard (driven vortex depinning / critical current)
     G(theta)=-E_J cos theta - j theta; spinodal j=E_J, theta*=pi/2,
     curvature G''=0 forced at depinning threshold.

## Tests (fixed now)
T1 Stability theorem: even analytic f with local min at operating
   point 0 => A>=0, and A=0 => B>=0 (Taylor). Numeric: grid over
   (E1,E2) two-harmonic, A=0 line B sign vs stability of theta=0;
   exact fractions for both branches; global extrema of f* and of
   stable branch. Claim to check: A=0+B<0 together is impossible at
   a stable operating point; it lives only at a saddle/maximum
   (barrier / driven state).
T2 Together-form selection: minimise sum f*(g.r), t=|g| scale in
   {0.5,1,1.5,2} (phase-scale input disclosed), row(P) and C+U,
   N=20000, seed 5952, strict-win D5 (unique, /27), rep A2 orbit
   (/ (4/1120)), joint vs independent-uniform. Controls same MC:
   stable-critical branch minimise, plain Josephson minimise and
   maximise (5939 control only), pure E4 maximise.
T3 Detuning tolerance: E1=-1+delta, E2=+1/4, delta in
   {-0.5,-0.1,-0.02,0,0.02,0.1,0.5,1.0}, row(P) t=1: A=delta/2,
   B=-(3+delta)/24; D5/A2/joint enrichment vs delta. How exact must
   criticality be to keep >=2x?
T4 Spinodal: exact expansion at j=E_J (cubic, A=B=0); root-pair
   +/-r cancellation identity numeric; sign-aligned driven reading
   score sum|g.r|^3 maximise, row(P)+C+U selection (extra input:
   bias sign aligned per root). 
T5 Barrier reading: expansion of f* around its global min theta=pi
   (A there = ?), selection minimise sum f*(g.r+pi) row(P): does
   barrier/ground-state reading keep cancellation?
T6 Self-tuning audit: does any staircase/CPQR quantity on disk fix
   E2/|E1|=1/4, j=j_c, operating point at saddle, or phase scale t?
   Audit against 5939 load-bearing inputs; no new canon invented.

## Bars (fixed now)
SOLVED: critical operating point derived from staircase canon (no
assumed ratio/bias/saddle/phase-scale) AND A=0 with B<0 together AND
D5 enrichment >=2x row(P) AND (A2 >=2x or joint >=2x), script-checked
+ independent rerun headline agrees.
PARTIAL: exact stability no-go (T1) AND quantified together-form
conditional (f* D5 >=2x row(P) at t=1, T2) AND detuning tolerance
quantified (T3); or spinodal anatomy exact with |x|^3 D5 >=2x.
NOT SOLVED: f* D5 <2x at t=1 and no exact anatomy beyond restating
5943 tuning; or theorem fails.
Either way: name exactly what is missing. No mass/alpha claim.
Geometry reused 5918/5920/5935 via 5941 head. Independent rerun:
fresh seed / direct sums for headline (f* row(P) D5, T1 fractions).
