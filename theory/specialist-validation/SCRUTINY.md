# External scrutiny guide — for specialist group theorists (Crew 6073)

Claim under review: W(E8) has exactly 22 orbits on A8 x D8 x E6
triples; (signature, type) gives 20 classes, two of which split;
leftover-root connectivity separates the splits; flattening ranks
85/785 with one exception. Full statement: THEOREM.md.
Assumptions: ASSUMPTIONS.md. This page tells a reviewer exactly how
to break it, at three depths.

## 30-minute path (arithmetic audit)
Run: python3 validate.py && python3 test_adversarial.py
Checks both certificates agree entry-for-entry, orbit sizes sum to
145,152,000, orbit-stabilizer holds for all 22 rows, exactly two
splits with the stated invariants, flattening trace/rank arithmetic.
Falsifies: any internal inconsistency between the two computations.

## 2-hour path (independent rerun)
Rerun Crew 6072 audit.py (stdlib, ~20 s) and Crew 6071
verify_independent.py. They share no code and use different fixed
blocks (A8 vs D8). Inspect: seed definitions, reflection action,
generator set (eight simple reflections + antipode), order argument
725,760 = |W|/960. Falsifies: implementation error in either route;
a missing stabilizer generator would show as orbit count > 22 in a
correct rerun, an extra generator as < 22.

## Full path (from scratch, the real test)
Rebuild E8 roots your own way (e.g. in Sage/GAP/Magma: WeylGroup,
root subsystems or centralizers), enumerate the three families,
compute orbits on triples via stabilizer action on a fixed-A8 block,
and compare the 22-row table (signature, type, invariant, size,
stabilizer) in validation_certificate.json. Specific predictions to
attack first:
  P1. Exactly two (sig,type) classes are not single orbits, both at
      signature (32,22,32).
  P2. A2+A1 splits 29,030,400 / 14,515,200 with leftover patterns
      (14,10) / (18,6); A2+A1+A1 splits 14,515,200 / 7,257,600 with
      (16,6) / (12,10).
  P3. (sig,type,inv) separates all 22 orbits; inv alone does not
      (pattern (14,8) in two orbits).
  P4. A8-E6 flattening of type A3+A1 has rank 85, not 785; its
      700-constituent Gram eigenvalue is 0.
Any counterexample — a 23rd orbit, a merged split pair, a third
split class, a nonzero 700 eigenvalue for A3+A1 — refutes the
corresponding statement cleanly. That is the point of the package.

## Questions we invite specialists to answer
Q1. Is leftover connectivity the natural invariant, or is there a
    canonical algebraic separator (e.g. a double-coset or
    stabilizer-representation invariant) explaining why exactly
    these two classes split?
Q2. Whether the 22 W-orbits, which form the coarsest W-invariant
    partition of A x D x E separating all triple orbits (22 classes,
    best possible), extend to a ternary coherent configuration on
    the full cube is open. Does that partition carry a coherent
    higher-order algebra (ternary coherent configuration axioms),
    or is the orbital partition the end of the structure?
Q3. Why does A3+A1 alone annihilate the 700 constituent — is there
    a representation-theoretic reason visible before computation?
Q4. Literature: are these orbit tables known? We claim correctness,
    not priority (ASSUMPTIONS.md A6); pointers welcome.

## Reproduction environment
Python 3.10+ stdlib only for validate.py/audit.py/verifiers.
Certificates are JSON; hashes in manifest.sha256. GitHub package:
theory/specialist-validation/ in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
with Mission 006 at theory/higher-incidence/ and the hostile audit
at theory/mission006-audit/.
