# Specialist Validation Package: A Formal Completeness Theorem for the Twenty-Two Triple Orbits of E8

Cory Brent — Crystal Prism Quantum Relativity research programme

*Computational package:* `theory/specialist-validation/` in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
(formal theorem, assumptions ledger, scrutiny guide, validator,
adversarial suite, certificate; exact integer arithmetic throughout).
This paper has not been peer reviewed. It makes no priority claim
and no physical claim.

## Abstract

Mission 006 reported that the 145,152,000 triples formed by the 960
A8 subsystems, 135 D8 subsystems, and 1,120 E6 centralizers of E8
fall into 20 classes by pairwise signature and triple-intersection
type, but into 22 orbits under the Weyl group W(E8), with two classes
splitting and leftover-root connectivity separating the split
orbits. A hostile independent audit rebuilt the result from the
roots up with none of the original code and confirmed it. This
package packages that result for specialist scrutiny: a formal
completeness theorem with every hypothesis named (H1-H4), an
assumptions ledger listing every imported ingredient with its
discharge route (A1-A7), a scrutiny guide giving 30-minute, 2-hour,
and from-scratch falsification paths with four explicit predictions
to attack, and an arithmetic validator cross-checking the two
independent certificates entry for entry. The two split classes, both
at signature (32, 22, 32), are type A2+A1 separating into orbits of
29,030,400 and 14,515,200 triples with leftover patterns (14, 10)
and (18, 6), and type A2+A1+A1 separating into 14,515,200 and
7,257,600 with patterns (16, 6) and (12, 10). Signature, type, and
invariant together form a complete invariant, and 22 is the smallest
possible class count for a complete invariant partition. Flattening
ranks are 85 for A8-D8 and D8-E6 and 785 for A8-E6 except type
A3+A1 at rank 85, isomorphic trivial and 84-dimensional constituents
persisting at third order. The 22 W-orbits form the coarsest W-invariant partition of A×D×E separating all triple orbits (22 classes, best possible); no W-invariant pair operator separates the split classes. Whether this extends to a ternary coherent configuration on the full cube is open. The claim offered is correctness and reproducibility, not
priority, and not physics: the Atlas is a mathematical object that
specialists can test independently.

## 1. Why a validation package

Independent code is powerful evidence, but it is not the end of
scrutiny. A specialist asked to trust the 22-orbit classification
should not have to excavate hypotheses from scripts. This package
therefore separates the result into four layers: the theorem, stated
formally with named hypotheses; the assumptions, each listed with
the route by which a reviewer can discharge it; the certificates,
cross-checked arithmetically by a validator that trusts neither
computation; and the scrutiny guide, which tells a reviewer exactly
what would refute each statement. The conceptual content is the
hierarchy Mission 006 exposed: pairwise measurements see 20 classes,
symmetry sees 22 orbits, and the difference is genuine third-order
information that no W-invariant pair operator can recover, because
every flattening already lies in the rank-26 two-point algebra.

## 2. The formal theorem

The full statement, definitions, and proof structure are in
THEOREM.md. In brief: under family completeness (H1), exhaustive
fixed-block enumeration (H2), and stabilizer generation proved by
the order count 725,760 = |W(E8)|/960 (H3), the Weyl group has
exactly 22 orbits on triples, exactly two (signature, type) classes
split, both at signature (32, 22, 32), and signature, type, and
leftover-connectivity invariant together coincide with the orbits in
both directions. Minimality is immediate: invariant blocks are
unions of orbits, so no complete invariant partition has fewer than
22 classes. The 22 W-orbits form the coarsest W-invariant partition of A×D×E separating all triple orbits (22 classes, best possible); no W-invariant pair operator separates the split classes. Whether this extends to a ternary coherent configuration on the full cube is open. The invariant alone is not complete across classes —
pattern (14, 8) occurs in two distinct orbits — and the theorem
says so plainly. Flattening ranks (statement 6) additionally use
the family eigenmatrices (H4); statements 1-5 do not.

## 3. Assumptions, in the open

ASSUMPTIONS.md lists seven items. The load-bearing ones: family
completeness, proved inside the programme for A8 and D8 by chain
counting and classical for E6 centralizers (Douglass, Pfeiffer, and
Roehrle); the component-size to Dynkin-type reading, safe at the
ranks occurring; eigenmatrices, used only for flattening spectra;
and the computational trust base — exact integer arithmetic, two
implementations sharing no code and using different fixed blocks.
Novelty is conditional and no priority is claimed; a prior public
statement of the E6 orbital structure is on record. Nothing here
evidences Crystal Prism physics. If an assumption fails, the ledger
says exactly which statements fall with it.

## 4. How to break it

SCRUTINY.md gives three paths. Thirty minutes: run the validator
and adversarial suite, checking that the two certificates agree
entry for entry, that orbit sizes sum to 145,152,000, that
orbit-stabilizer holds on all 22 rows, and that flattening trace and
rank arithmetic closes. Two hours: rerun both independent
computations and inspect the seeds, the reflection action, and the
generator order argument. From scratch: rebuild the families in a
computer algebra system of your choice and compare the 22-row table.
Four predictions are singled out for attack, including the exact
split sizes and patterns and the vanishing 700-constituent
eigenvalue for type A3+A1. A 23rd orbit, a merged split pair, a
third split class, or a nonzero eigenvalue refutes the corresponding
statement cleanly. That refutability is the point.

## 5. Questions for specialists

Four questions are posed in the scrutiny guide. Is leftover
connectivity the natural separator, or is there a canonical
algebraic invariant explaining why exactly these two classes split?
Whether the 22-orbit partition extends to a ternary coherent
configuration on the full cube is open; does it carry a coherent
higher-order algebra, or is the orbital partition the end of the
structure? Why
does A3+A1 alone annihilate the 700 constituent? And are these
orbit tables known in the literature? We claim correctness, not
priority, and pointers are welcome. The theory proposes a universe;
the Atlas is becoming a mathematical object people can actually
test, and this package is how we invite them to test it.
