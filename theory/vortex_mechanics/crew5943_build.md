# Crew 5943 — E2 cancellation mechanism

Date 2026-12-23. Prereg `crew5943_prereg.md` (bars before compute).
Script `crew5943_check.py` exit 0, log `crew5943_check.log`, numbers
`crew5943_summary.json`. Independent verify `crew5943_verify.py`
(seed 777, direct root sums) exit 0, log `crew5943_verify.log` —
agrees on all headlines. Geometry reused 5918/5920/5935 via 5941.
Closed 5918-5941 not repeated.

## Verdict: PARTIAL (cancellation anatomy exact; mechanism NOT derived)
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged, reported not edited.
PARTIAL earned per prereg: exact necessary-condition/no-go anatomy
for all five closed candidate classes, plus quantified positive in
C+U (deviatoric subtraction drives D5 lambda_c(2x) to 0 and lifts
joint strict-win ~4.6x at lambda=0.286 vs baseline). SOLVED not
met: no mechanism derived from staircase/projection structure
removes E2 — every working subtraction is an input, the physical
row(P) space is made *worse* by the natural subtraction, and joint
selection still needs the underived C+U support (5940) on top.

## Necessary condition (the bar every mechanism must clear)
Quadratic coupling with per-candidate matrix A_S is ordering-neutral
for all h iff A_S=c_S I with c_u>=c_s for all competitors s (E4 then
breaks ties). Residual deviatoric part, or c_u below one competitor,
reinstates E2 dominance at small lambda. All five candidates fail
this in row(P); the failures are exact, not statistical.

## C1 Universal tight-frame subtraction: exactly inert
score2 - c|h|^2 for any c (incl. tight-frame value 11.577708764)
leaves winner masks bit-identical at lambda=0/0.134/0.286/1 in both
row(P) and C+U (verify: identical). Subtracting the tight-frame
background changes nothing — it is S-independent. "Tight-frame
subtraction" as usually meant is a no-op for selection.

## C2 Deviatoric (trace) subtraction: backfires in row(P), helps in C+U
Q_S -> Q_S-(tr Q_S/d)I is S-dependent, so it is a new coupling, not
a gauge removal; no staircase symmetry forces trace decoupling
(tr Q_S varies: row(P) D5 trace rank of unique = 7/27, range up to
38.05 vs unique 34.733; dilation is not a symmetry at fixed
amplitude). In row(P) it is catastrophic: unique D5 deviatoric
score is identically 0 (tight frame), competitors have positive
deviatoric directions, so D5 win prob stays 0 through lambda=1,
0.00035 at lambda=3, and lambda_c(1x/2x) moves 0.141/0.316
(baseline, this MC) to 6.31/7.94 — ~25-45x *more* quartic needed,
the opposite of cancellation. Pure deviatoric either sign: D5 0,
A2 0 in row(P).
In C+U the same subtraction works for the D5 side, for a block
reason: Q_u=diag(0,0,0,16,16) on C+U coords, so deviatoric score
=16|g_U|^2-6.4, a pure U-weight detector. Pure deviatoric (no E4
at all): D5 strict-win 0.2037 (5.5x uniform; verify 0.2040), A2
rep 0.0196 (5.5x orbit-uniform; verify 0.0211), joint 0.0015
(verify 0.0011). Mixed deviatoric+lambda E4 joint rises to 0.0032
at lambda=0.286 vs baseline mixed joint 0.0007 (verify), 0.0071 at
lambda=100 vs pure-E4 joint 0.0048. But deviatoric *hurts* the A2
side in C+U (0.0196 pure vs 0.0868 baseline at every lambda — A2
baseline win prob is lambda-independent in C+U), and the whole
effect needs two inputs: C+U support + trace subtraction. It is a
quantified conditional, not a derivation.

## C3 Complement/background cancellation: exact equality or nothing
F_S=sum_S F+sum_{not S} G: ordering depends only on H=F-G on S plus
an S-independent total. E2 cancels iff a2=b2 exactly; root-symmetric
F=G cancels every order (verified: total score2=60|h|^2 exactly,
total score4=36 exactly in row(P) — E8 is a 4-design — and
F=G=1-cos total S-independent to 5.3e-14). Surviving quartic needs
a4!=b4 with a2=b2: the difference function H must start at quartic
order, which is the cancellation restated as a postulate on H.
Tuning quantified: Josephson-scale |a4-b4|=1/24 needs
|a2-b2|<=0.1457 for lambda_eff>=0.286 (29% of a2=0.5) and
<=0.0139 for lambda_eff>=3 (2.8%). Nothing in staircase/projection
data fixes a2=b2 while a4!=b4.

## C4 Constraint/Lagrange: selects D5 in row(P) only, by restatement
Fixed |h| and fixed total E8 quadratic are the same constraint
(total=60|h|^2 automatic) — no new restriction. Isotropy defect
||Q_S-(tr/d)I||_F: unique D5 defect exactly 0 in row(P), rank 1/27,
gap to next 0.2586. Penalty score4-mu*defect: D5 win 0.345 at
mu=0.1, 0.818 at mu=1 (verify 0.819), 1.0 at mu>=10. But A2 rep
defect rank in row(P) is 125/1120 and A2 win stays 0 (joint 0);
in C+U defect anti-selects both targets (D5 rank 23/27, defect
17.53; A2 rep rank 1081/1120, min defect 0 elsewhere), joint 0 at
every mu. The penalty's sign and mu are inputs, and the constraint
restates the tight-frame property that defines the target in
row(P) — selection by definition, one target, one space. Per-S
Lagrange multiplier enforcing score2_S=const is C2 in disguise.

## C5 Projection dynamics: isotropy preserved, dominance preserved
(a) Rotational averaging: averaged score ranks unique D5 7th/27 in
row(P) at lambda=0 and 0.286, 5th pure-averaged-E4; 23rd/27 in C+U
at every lambda. A2 rep averaged rank 1 (tied) in C+U, 849th+ in
row(P). Averaging never makes D5 strict winner — it deletes the
directional information E4 selection lives on.
(b) Integrating out ker(P) Gaussian modes: generated quadratic form
Q'_S=sum|ker r|^2(Pr)(Pr)^T has Q'_u exactly isotropic (eigs
10.588854382 x3, defect 0.0; verify identical), and Josephson
weights exp(-sigma^2|ker r|^2/2) likewise keep Q^w_u exactly
isotropic at sigma^2=0.1 (c_u=11.062) and 1.0 (c_u=7.449). So
projection dynamics preserves the tight frame — and preserves its
blindness: max competitor eigenvalue exceeds c_u at every t in
Q+tQ' (t=-1..1) and both sigma^2, pure-quadratic D5 win prob
exactly 0 throughout. Necessary condition fails on c_u rank, not
on isotropy. There is no ratio t to tune: defect(Q_u+tQ'_u) is
minimised at t=0 and c_u is never maximal.

## What is missing, exactly
A derived reason for H=F-G (or the effective coupling) to have
vanishing quadratic coefficient while keeping quartic — equivalently
a symmetry/gauge/constraint in staircase canon that decouples the
trace/dilation channel per candidate without touching E4, or that
raises c_u to maximal. Universal subtraction is inert, deviatoric
subtraction is an input that backfires in physical space,
complement cancellation is an exact-equality postulate, isotropy
penalty restates the target, projection dynamics preserves both
isotropy and blindness. E2 cancellation remains hand-subtraction;
in C+U only, that hand-subtraction is quantified to work
(joint 0.0032 at lambda=0.286, ~24x independent-uniform).
