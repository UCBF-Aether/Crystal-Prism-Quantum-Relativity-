# Preregistration — E8–E6 intersection association scheme package

Date: 2026-12-27 (America/New_York). Author of the research
programme: Cory Brent (Crystal Prism Quantum Relativity). This
package reconstructs, challenges, and extends the Crew 6063
verification of a pasted external claim (ChatGPT collaboration text
relayed by Cory Brent, 2026-12-27). Source credit is retained
throughout: the construction and initial tables came from that
pasted text; nothing in it was assumed correct.

## Disclosure of prior exploration

This is a reconstruction package, not a blind discovery. Before
this preregistration was written, the following were already known
to the author of this package from Crew 6063 and from exploratory
scratch computation on 2026-12-27:

- the five relations, valencies (1, 81, 270, 648, 120), pair
  counts, intersection matrices, eigenmatrix, and multiplicities
  (1, 35, 84, 700, 300), all reproduced by Crew 6063;
- exploratory exact computation of the second eigenmatrix and
  Krein parameters from the Crew 6063 eigenmatrix (all
  nonnegative);
- exploratory fusion test over all 15 set partitions of
  {R1, R2, R3, R4}, indicating exactly one nontrivial fusion,
  {R1, R3} | {R2, R4}, besides the trivial and discrete fusions;
- a distinct-intersection census script was started before this
  file was frozen; its output is not used as a bar, only as a
  cross-check the generator must reproduce from scratch.

The bars below are therefore confirmatory for the Crew 6063 core
and genuinely testable for the new layers (type classification of
every distinct intersection, D5 incidence census, Krein/second
eigenmatrix, fusion classification, primitivity, automorphism
scope, literature audit). If any bar fails, the failure is
reported, the theorem is corrected, and the original claim is
preserved in REPORT.md's audit history. No bar may be edited
after the generator is run; amendments, if forced by a disclosed
error in this file, must be appended with date and reason, never
silently substituted.

## Canonical inputs (must not be altered)

- Paper 11 package: `theory/berpc-paper/` in
  https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
- Paper 11 certificate SHA-256:
  `01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18`
  (verified against the local copy before this package was built).
- Crew 6063 package: `theory/scheme-theorem/` on GitHub;
  local `workspace/theory/vortex_mechanics/crew6063_scheme/`.

## Bars

B1 (vertices). Exactly 1,120 A2 root subsystems of E8 and exactly
1,120 distinct E6 centralizers (an E6 centralizer = roots orthogonal to an A2 subsystem; 72 roots
each), in bijection. The scheme is a rank-5 association scheme (4-class in Bannai–Ito convention).
Completeness is proved by exhaustive enumeration, not sampling.

B2 (intersection classification). Every ordered pair intersection
is classified by root-system type from the actual root set —
connected components of the non-orthogonality graph, exact rank,
and reflection closure — not by cardinality alone. The only
types are E6 (72, diagonal), D5 (40), D4 (24), A4 (20),
A2 ⊕ A2 (12). Every *distinct* intersection set is classified;
the classification of all 1,254,400 ordered pairs follows.

B3 (census). Valencies (1, 81, 270, 648, 120); ordered pair
counts (1,120, 90,720, 302,400, 725,760, 134,400); unordered
distinct pairs 626,640 = 45,360 + 151,200 + 362,880 + 67,200.
D5 layer: 7,560 distinct D5 subsystems arising as R1
intersections, 27 per E6, 4 E6 per D5, 30,240 incidence flags.

B4 (scheme). Intersection numbers p^k_ij are constant on each
relation over all 1,254,400 ordered pairs and equal the five
matrices in the directive (P^(0) diagonal valencies). All five
association-scheme axioms are checked explicitly: partition,
identity relation, symmetry (transpose), constant intersection
numbers, and commutativity A_i A_j = A_j A_i (equivalently the
p-symmetry identities).

B5 (spectral). The eigenmatrix is derived from the intersection
algebra (simultaneous eigenvectors of the Bose–Mesner algebra,
exact rational arithmetic), not copied. Multiplicities derived
from orthogonality, sum 1,120. Second eigenmatrix Q computed
exactly. Krein parameters q_ij^k computed exactly from Q,
checked nonnegative, with the zero pattern reported. D5 graph
spectrum 81^1, 33^35, 21^84, −3^1000, with the repeated −3
analysed (two distinct eigenspaces separated by other relations).

B6 (fusion and primitivity). All 15 fusions of {R1,…,R4} tested
exactly. Primitivity decided by connectivity of each nontrivial
relation graph (eigenvalue = valency only with multiplicity 1)
and by the absence of a nontrivial equivalence-relation union.

B7 (orbitals and automorphism scope). Eight simple reflections
of W(E8) constructed and checked: they preserve the 240 roots,
permute the 1,120 centralizers, act transitively, and each
relation is a single ordered-pair orbital of the stated size.
Invariance, orbital, and constant-intersection-number are kept
distinct. The automorphism group is stated only as far as proved:
the effective action W(E8)/{±1} is a subgroup of Aut(scheme);
whether it is the full automorphism group is either proved or
explicitly left open — no unproved equality.

B8 (literature). Mandatory audit separating known group theory,
known scheme theory, previously published parameters, new
computational reconstruction, potentially novel statements, and
unresolved priority. Primary sources cited. No "first" claim from
absence in searched sources.

Wording correction (2026-12-28): Totaro's theorem concerns a splitting degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5. The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.

B9 (verification). Generator and verifier share no code; different
root constructions; exact integer/rational arithmetic only in
mathematical decisions (no floats); exhaustive, no sampling.
Certificate regenerates byte-identically; manifest SHA-256.
Adversarial suite: every corruption class in the directive
(dropped/duplicated centralizer, altered D5 containment, altered
intersection entry, swapped labels, corrupted root, eigenvalue,
multiplicity, false relation, merged relations, split relation,
altered orbital size, plus Krein/fusion corruptions) rejected
mathematically, not by hash alone. Positive control accepted.

B10 (scope). No claim of peer review, no derivation of the
fine-structure constant, no claim that Crystal Prism physics is
proved. The Crystal Prism bridge section may conclude negatively;
a negative result is a pass if it is argued from the computed
structure (projectors, eigenspaces, absence of canonical scale
or dynamics), not asserted.

## Deliverables

`theory/e8-e6-association-scheme/` containing PREREG.md,
DEFINITIONS.md, THEOREM.md, PROOF.md, REPORT.md,
generate_certificate.py, verify_independent.py,
test_adversarial.py, certificate.json, manifest.sha256,
generator.log, verifier.log, adversarial.log,
literature_review.md, README.md, and the standalone paper
PAPER.md. Python standard library only. Push to GitHub under the
standing solve rule; varied-voice post (≤4,000 characters) and
fresh poster after the push.
