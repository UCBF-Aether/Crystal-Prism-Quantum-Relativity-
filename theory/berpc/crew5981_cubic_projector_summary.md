# Crew 5981 — cubic projector: PARTIAL (projector exact from triples; Casimir needs Lie input)
2026-12-24. Preregistered bars P1-P5. Exact Fraction arithmetic; independent
abstract-Dynkin verify (Weyl dimensions 27/27/351/78). Ledger unchanged:
84 counted wins — 42 SOLVED, 18 DERIVED, 22 VERIFIED, 2 CONSTRUCTED.
No push, no third-party contact.

## Results
- P1 PASS support from intersections: triple D5-intersection=24 iff zero-sum
  triple, exactly 45, each index in exactly 5, each of 135 ip=-2/3 pairs in
  exactly 1 triple. Oriented signed ips {+1/3:216, -2/3:135}.
- P2 PASS projector: contraction M (27x378, all-+ cubic tensor on triples)
  satisfies M M^T = 5I exact (diag 5, all 702 offdiag 0). P=(1/5)M^T M
  idempotent, trace/rank 27; complement rank 351. Sym^2(27)=378=27+351
  split constructed from triple support alone.
- P3 PASS Weyl equivariance: all 36 E6 reflection permutations of the 27 D5s
  preserve triple support, M equivariant 36/36, so P commutes with Sym^2
  reflection action. Triple orbit under reflections is transitive (45/45),
  so invariance forces a constant sign on all triples (up to global/gauge).
- P4 sign ambiguity quantified: arbitrary per-triple signs (3 random trials)
  also give M M^T=5I rank-27 projectors; a single sign flip still gives a
  projector but breaks reflection equivariance for 24/36 perms. Gauge signs
  phi_i phi_j phi_k give conjugate projectors (basis phase freedom).
  Intersection numbers contain support, not signs; equivariance selects
  all-equal signs. Full Lie-algebra (root-operator) equivariance was not
  tested from intersections alone — only Weyl/reflection equivariance.
- P5 Casimir matched, not derived from intersections: exact
  <lambda,lambda+2rho> with |alpha|^2=2 gives 52/3 (omega6=27bar),
  112/3 (2omega1=351), ratio 28/13, adjoint 24=2h^v. Weyl dimension formula
  confirms dims 27/351. But highest-weight labels and root-length
  normalization are Lie-algebra input, absent from D5 intersection numbers.
  Projector ranks match the Casimir eigenspace dimensions; eigenvalues
  themselves are not readable from intersections alone.

## Grade
PARTIAL. The 45 triples readable from D5 intersections construct the exact
27/351 projector split, Weyl-equivariant, sign forced constant by invariance.
Standard E6 minuscule/cubic mathematics; no new CPQR coupling, mass, alpha,
or scale; Casimir values 52/3 and 112/3 require Lie normalization beyond
intersection data. Ledger unchanged.
Files: crew5981_cubic_projector_prereg.md, _check.py/.log, _verify.py/.log,
_summary.md
