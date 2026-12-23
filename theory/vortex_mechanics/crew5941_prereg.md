# Crew 5941 prereg — sign selection: stability / arrow / energy minimization

Date 2026-12-23. Cory continue-push cycle, angle (3).
Context (given, not recomputed as novelty): 5935-5938 PARTIALs; quartic
coupling score S2+lambda*S4 enriches unique D5 in row(P), crossings
lambda=0.134 (1x), 0.286 (2x); C+U joint D5+A2 win 42x at pure E4;
sign of lambda and its magnitude unfixed. Closed: 5918-5938 routes
(direction choice, projection-quartic dynamics 5936, form anatomy /
lambda>=0 scan 5937, subspace/form joint scan 5938). This crew asks
only: does stability, thermodynamic arrow (cooling/heating, gradient
flow), or energy minimization over amplitude fix sign(lambda) and
|lambda|, and what follows for mass/alpha if it did?
Novelty grep before compute: "Crew 593[5-8]"/"Crew 5941" absent from
CPQR-SOLVED.md and vortex_mechanics/STATUS.md (ledger not yet updated
for 5935-38); sign-selection / Landau-amplitude criteria below not in
5935-38 builds (5936 noted sign chosen for its potential; 5937 scanned
lambda>=0 at fixed amplitude only).

## Model fixed in advance
Candidate S (27 D5s, 1120 A2s; geometry reused 5918/5920/5935),
unit direction g, amplitude x=t^2>=0:
  E_S(x,g) = A Q_S x + B F_S x^2 + C H_S x^3,
  Q=sum(g.r)^2, F=sum(g.r)^4, H=sum(g.r)^6  (all >0 generically).
Fixed-amplitude score of 5937 is Q+lambda F maximised, i.e.
A=-a2<0, B=-a4, lambda=(a4/a2) x at the working amplitude.
Distributions: g isotropic in row(P) (physical) and in C+U
(blocks C={1,2,3},U={4,8}, 5938 joint cell). N=20000 each, seed 5941,
strict-win, tie-aware. Uniform baselines: D5 1/27, A2 rep orbit
4/1120, joint product.

## Tests
S1 Boundedness/order sign table (analytic + numeric amplitude check):
   no sextic (C=0): bounded below + nontrivial minimum iff A<0<B.
   With C>0: B<0 allowed (first-order). Record implied sign(lambda).
S2 Canonical Landau (C=0, A<0<B), minimise over x: E*=-A^2Q^2/(4BF),
   winner max Q^2/F. Enrichment D5 / A2 / joint, row(P) and C+U.
   Also fixed-amplitude lambda<0 scan {-3,-1,-0.286,-0.134} vs
   {0,0.134,0.286,1,3} (negative side is new; positive = control).
S3 Sextic-stabilised selecting sign (A=-1,B=-1,C=gamma>0):
   minimise over x analytically per candidate; gamma scan
   {0.01,0.03,0.1,0.3,1,3,10,30,100}; enrichment + joint;
   lambda_eff=x* distribution for unique D5. Limits gamma->inf
   (E2-like) and gamma->0 (winner max F^3/H^2) checked as criteria.
S4 Arrow: cooling through first-order transition (B<0<C, A=r rising/
   falling): first to condense / last to melt criterion
   max F^2/(H Q) (derived in script header); enrichment + joint.
   Compare B>0 cooling criterion Q^2/F (S2). Does arrow direction
   itself fix sign(B)?
S5 Local stability: F_u(h), h in row(P) S^2 (Q_u constant, 5937):
   global max/min, tangent-Hessian eigenvalues, gradient-flow basins
   for E=-lambda F_u both signs. Does local stability pick a sign?
S6 Consequence if selected: canonical e4/e5 winner vs sign(lambda);
   joint C+U probability vs sign; state exactly what mass/alpha
   quantity would follow (candidate narrowing only, or a number).

## Bars (fixed before compute)
SOLVED: a zero-free-input principle fixes sign(lambda)=+ AND
  lambda_eff>0.286 (2x crossing) or deterministic joint D5+A2
  selection, with a mass/alpha consequence derived. Ledger +1.
PARTIAL: a conditional stability/arrow criterion (stated extra input
  named) enriches D5 >=2x or joint >=2x over uniform in row(P)/C+U,
  or stability bounds lambda_eff into the selecting range.
NOT SOLVED: stability/arrow fixes the anti-selecting sign, or leaves
  sign/magnitude a free dimensionless ratio, with no >=2x conditional
  criterion. Anti-selection theorem alone does not earn PARTIAL.
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2
CONSTRUCTED) unchanged unless SOLVED; reported, not edited.
Independent verify: fresh seed 777, direct root sums, key criteria.
