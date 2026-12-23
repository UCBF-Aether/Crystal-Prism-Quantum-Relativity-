# Crew 5943 preregistration — E2 CANCELLATION MECHANISM
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep + reading 5935-5941 records only).

## Novelty check (grep first, as tasked)
Counts in `~/workspace/theory/CPQR-SOLVED.md` / `vortex_mechanics/STATUS.md`:
`crew ?5943` 0/0, `E2 cancellation` 0/0, `tight-frame subtraction` 0/0,
`deviatoric` 0/0, `normal ordering` 0/0, `complement.*cancell` 0/0,
`gauge.*quadratic` 1/1 (unrelated generic). No ledger entry derives an
E2-cancellation mechanism. Ledger 84 counted wins (42 SOLVED, 18 DERIVED,
22 VERIFIED, 2 CONSTRUCTED); report only, do not edit ledger/STATUS.

## Given (5935-5941 PARTIAL, closed, not repeated)
score_k(S;g)=sum_{r in S}(g.r)^{2k}, maximise, fixed amplitude.
5937: row(P) Q_u=sum_{r in S_u}(Pr)(Pr)^T = 11.577708764 I_3 exactly
(tight frame); Farkas Q_u=0.059017 Q_11+0.940983 Q_12, so unique D5
never strict E2 winner in row(P) for ANY quadratic coupling. E4 row(P)
strict-win ~0.227 (6.1x uniform 1/27); A2 rep orbit 0 in row(P) all
forms. Mixed score2+lambda score4 row(P): 1x at lambda=0.134, 2x at
0.286. 5939/5941: E2 dominates coupling side, amplitude relaxation /
stability sign kills selection (unique D5 0/20000 minimised).
5940: targets block-complementary (A2 plane in C={1,2,3}, unique D5
span Phi+U, Phi={5,6,7}, U={4,8}); C+U support narrowed to 2, not
derived. 5938: joint (D5 + A2 rep) strict selection lives in C+U
under E4-dominant coupling. Closed 5918-5941 routes not reopened;
geometry reused from 5918/5920/5935, credited.

## Question
Is there a mechanism — tight-frame subtraction, gauge/constraint
removing the quadratic term, or projection/constraint dynamics —
DERIVED from staircase/projection structure (not hand-subtracted,
no free sign/scale/ratio/threshold) that makes the E2 term
ordering-neutral, so E4 then strictly selects BOTH targets
(unique D5 among 27; A2 rep orbit among 1120; joint in C+U)?

## Necessary condition (to prove/test, stated now)
Quadratic term with per-candidate matrix A_S is ordering-neutral-or-
selecting for all h iff A_S=c_S I with c_u>=c_s all s (then E4 breaks
ties), or c_u>c_s strict. Any residual deviatoric part, or c_u below
some competitor, reinstates E2 dominance at small lambda. Every
candidate below is judged against this.

## Closed candidate mechanisms (fixed now, no additions after numbers)
C1 Universal tight-frame subtraction: score2 - c|h|^2, any c
   (incl. c=11.577708764, mean trace/3). Claim: ordering invariant
   exactly, lambda_c unchanged, both spaces. Numeric identity check.
C2 Per-candidate trace/deviatoric subtraction (normal ordering /
   anisotropy-only coupling): Q_S -> Q_S-(tr Q_S/d)I, d=3 row(P),
   d=5 C+U. Mixed s2dev+lambda s4, lambda log grid 1e-3..1e2,
   seeded MC N=20000 tie-aware: D5 row win prob + lambda_c(1x,2x)
   vs 0.134/0.286 baseline; C+U D5/A2/joint win probs. Also pure
   s2dev (lambda=0) both signs. Judged: derived only if staircase
   symmetry forces trace decoupling (check: tr Q_S varies over S;
   dilation is not a symmetry of fixed-amplitude coupling).
C3 Complement/background cancellation: F_S=sum_S F(g.r)+
   sum_{not S} G(g.r). Algebra: ordering depends only on H=F-G on S
   plus S-independent total. E2 cancels iff a2=b2 exactly; quartic
   survives iff a4!=b4. Root-symmetric F=G cancels ALL orders (no
   selection). Tests: total score2=60|h|^2 identity (row), total
   score4 S-independence, F=G=1-cos total S-independence exact;
   tuning measure: |a2-b2| bound implied by lambda_eff=
   (a4-b4)/(a2-b2) >= 0.286 (2x row) for Josephson-scale a4-b4.
C4 Constraint/Lagrange: (i) fixed |h| and fixed total E8 quadratic
   (automatic tight frame) — check no new constraint; (ii) isotropy
   constraint/penalty mu*||Q_S-(tr/d)I||_F^2 minimised: defect ranks
   and gaps for D5s in row(P) and A2s in C+U, mu->infty winners,
   finite-mu vs E4 tradeoff. Judged: penalty sign/mu are inputs
   unless derived; a constraint that restates the target property
   is not a derivation. (iii) per-S Lagrange multiplier enforcing
   score2_S=const: equivalence to C2/hand subtraction, stated.
C5 Projection dynamics: (a) rotational averaging (fast precession):
   averaged score = tr Q_S/d + lambda <score4>; deterministic ranks
   of both targets, strict-winner check. (b) integrating out ker(P)
   Gaussian modes, variance sigma^2: E[(g.r)^4] generates quadratic
   term 6 sigma^2 |ker r|^2 (h.Pr)^2, i.e. weighted form
   Q'_S=sum |ker r|^2 (Pr)(Pr)^T. Check Q'_u isotropy/defect,
   whether exists ratio t making Q_u + t Q'_u proportional to I,
   sign of t vs a2,a4,sigma^2 signs, and whether same t neutralises
   competitors (necessary condition). Exact Josephson version:
   weights w_r=exp(-sigma^2|ker r|^2/2), weighted Q^w_u defect and
   max competitor eigenvalue vs c_u at sigma^2 in {0.1,1}.

## Bars (fixed now)
SOLVED: a mechanism with zero free sign/scale/ratio/threshold,
derived from staircase/projection structure (not postulated
subtraction/penalty/constraint restating the target), makes E2
exactly ordering-neutral per necessary condition, and E4 then
strictly selects both targets (joint enrichment >2x in C+U, D5
>2x in row(P)) — with the space itself not an added input beyond
5938/5940 standing.
PARTIAL: exact necessary-condition/no-go anatomy for the closed
candidate class PLUS at least one quantified positive: a mechanism
reducing lambda_c(2x) by >=10x, or exact defect-extremality
selecting both targets with the single remaining input named, or
a derived ratio/sign fixing cancellation up to one named input.
NOT SOLVED: none of the above; cancellation remains hand-subtraction
or tuning with no quantified advance.
Ledger 84 reported, not edited. Independent rerun: separate script,
fresh seed, direct root sums, headline numbers must agree.
