# The Five-Class Association Scheme of E6 Centralizers in the E8 Root System

Cory Brent — Crystal Prism Quantum Relativity research programme

*Computational package:* `theory/e8-e6-association-scheme/` in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
(generator, independent verifier, adversarial suite, certificate;
Python standard library only, exact arithmetic throughout).
*Source credit:* the construction and initial tables were supplied
in a pasted external text (ChatGPT collaboration relayed by the
author, 2026-12-27) and first reproduced as Crew 6063; the present
paper re-derives all values and adds type classification of every
distinct intersection, the D5 incidence census, the second
eigenmatrix, Krein parameters, fusion classification, primitivity,
automorphism scope, and a literature audit. This paper has not
been peer reviewed. It makes no priority claim (see §11) and no
physical claim (see §14).

## Abstract

This paper gives the rank-5 association scheme (4-class in Bannai–Ito convention) on the
1,120 E6 centralizers in E8, where an E6 centralizer = roots orthogonal to an A2 subsystem.
Let X be that set: for each A2 root subsystem S, the set of roots
orthogonal to S. There are
exactly 1,120 such centralizers, each of type E6 with orthogonal
complement A2. For E, F ∈ X the intersection E ∩ F is a root
subsystem of type E6, D5, D4, A4, or A2 ⊕ A2, and these five
possibilities define relations R0, …, R4 with valencies
1, 81, 270, 648, 120. We prove computationally, with an exact
certificate and an independent verifier sharing no code, that the
relations form a symmetric rank-5 association scheme (4-class in Bannai–Ito convention)
(the Bannai–Ito convention excludes the identity from the class
count; "five-class" in the title counts it). We give the
complete intersection matrices, first and second eigenmatrices,
multiplicities (1, 35, 84, 700, 300), Krein parameters, the unique
nontrivial fusion {R1, R3} | {R2, R4}, and primitivity. The
relations are exactly the orbitals of the Weyl group W(E8) acting
on X, so the scheme is Schurian and the permutation representation
is multiplicity-free. The 1,120 count is classical and tabulated;
an exact public statement of the orbital decomposition predates
this work; the full automorphism group of the scheme is left open.
The mathematics stands independently of any physical
interpretation.

## 1. Introduction

Paper 11 of this programme (the BERPC signature census theorem)
classified A2 and D5 structures inside E8, including the 1,120 E6
centralizers and 7,560 D5 subsystems with their incidence flags.
The present paper studies the relations *between* the centralizers:
two E6 chambers inside E8 overlap in a smaller root system, and
the overlap type turns out to organise all 1,120 chambers into a
finite algebra — an association scheme — whose intersection
numbers, spectrum, and fusion structure are completely explicit.

The result is elementary to state and finite to check. Its value,
if any, is as a usable exact object: a researcher with no interest
in the author's physics programme can download the certificate,
rerun the verifier, corrupt the data and watch the corruption be
rejected mathematically, and cite the tables. We therefore separate
sharply what is classical, what was stated publicly before, what
this package computes, and what remains open.

## 2. E8 root-system construction

Roots are stored scaled by 2, with integer coordinates and norm² 8.
The generator uses the standard construction: 112 roots
(±2, ±2, 0⁶) up to permutation and 128 roots (±1⁸) with an even
number of minus signs. The verifier instead enumerates the E8
lattice definition directly — equal coordinate parity, coordinate
sum divisible by 4, norm² 8 — and checks the two lists of 240 roots
coincide. Reflections are exact integer maps
x ↦ x − ((x·s)/4)s. No floating-point arithmetic is used in any
mathematical decision in either program.

## 3. The 1,120 E6 centralizers

An A2 subsystem is the reflection closure of two roots at 120°
(scaled dot product −4); exhaustive enumeration gives exactly
1,120 distinct 6-root closures. The centralizer E(S) of an A2
subsystem S — roots orthogonal to S — always has 72 roots, is
connected of rank 6, hence of type E6, and distinct A2 subsystems
give distinct centralizers. The verifier enumerates all A2
subsystems independently and confirms the certificate's vertex set
is complete. "Centralizer" here is the root-system orthogonal
complement; the stabilizer of a vertex in W(E8) is the subsystem
normalizer, of order 622,080 (§10), a different object.

The count 1,120 is classical: Douglass–Pfeiffer–Röhrle tabulate
1,120 conjugate E6 reflection subgroups in W(E8) (Communications
in Algebra 41 (2013), Table 5), and Chenevier–Taïbi describe the
unique W(E8)-orbit of E6 embeddings with orthogonal A2 as
"presumably folklore" (2026). Nothing in this section is new; it is
recomputed because everything later rests on the explicit list.

## 4. Intersection classification

The intersection of two root subsystems is a root subsystem, hence
a disjoint union of ADE components. We classify by component
sizes and rank, never by cardinality alone — 24 roots could a
priori form A3 ⊕ A3, and 12 roots A3 or A1⁶; connectedness and
rank exclude these. The generator component-checks every distinct
intersection set (1,120 E6, 7,560 D5, 3,150 D4, 24,192 A4, 67,200
A2 ⊕ A2 sets); representatives are rank- and reflection-closure-
checked, and §9 shows every pair in a relation is W(E8)-conjugate
to the representative pair. The outcome is the table in THEOREM.md
§2: valencies (1, 81, 270, 648, 120), ordered pair counts
(1,120, 90,720, 302,400, 725,760, 134,400), unordered distinct
pairs 626,640. As a by-product, every D5, D4, and A4 subsystem of
E8 occurs as an intersection (the distinct counts match the global
subsystem censuses), each A2 ⊕ A2 intersection occurs for exactly
one pair, and the D5 incidence is 27 per centralizer, 4
centralizers per D5, 30,240 flags — the Paper 11 incidence,
recovered from the relation R1 alone.

## 5. Rank-5 association scheme (4-class in Bannai–Ito convention)

Relations R0, …, R4 by intersection type partition X × X, R0 is
equality, and each relation is symmetric. Intersection numbers
p^k_ij are constant on each relation, proved two ways: in the
generator, from representative pairs plus pair-orbital transitivity
(§9); in the verifier, by direct bitset recount over all
1,254,400 ordered pairs. Commutativity p^k_ij = p^k_ji and the
standard triple-count identities hold exactly. The five matrices
P^(k) are displayed in THEOREM.md §4. In Bannai–Ito terminology
this is a rank-5 association scheme (4-class in Bannai–Ito convention).

## 6. Intersection matrices

See THEOREM.md §4. Two features are worth noting. First, the
zero pattern is rigid: p¹_44 = 40 while p¹_14 = p¹_24 = 0, so
D5-overlapping chambers have no A2 ⊕ A2 partner in common with
either endpoint in the R1/R2 positions, etc. Second, the matrices
satisfy the fusion identity of §8, which is invisible from any
single relation.

## 7. Spectral decomposition

The eigenmatrix is derived, not copied: multiplication operators
of the Bose–Mesner algebra, a generic element A1 + 2A2 with five
distinct rational eigenvalues, exact characteristic polynomial and
nullspaces, multiplicities from orthogonality. The result
(THEOREM.md §5) has multiplicities (1, 35, 84, 700, 300), second
eigenmatrix Q with rational entries, and Krein parameters all
nonnegative with nontrivial zeros
q¹¹₃ = q¹²₄ = q¹³₁ = q¹⁴₂ = q²⁴₁ = 0 (and symmetric
counterparts; full table in the certificate). The D5-sharing graph
has spectrum 81¹, 33³⁵, 21⁸⁴, (−3)¹⁰⁰⁰. The repeated eigenvalue
−3 combines the 700- and 300-dimensional eigenspaces, which the
remaining relations separate; it reflects a coincidence for the
single graph A1, not a decomposition of the scheme, as primitivity
(§8) confirms. Since the scheme is Schurian with five orbitals,
the permutation representation of W(E8) on X is multiplicity-free
with irreducible constituents of dimensions 1, 35, 84, 700, 300;
identifying these in Carter's φ_{d,e} notation is a routine
character-table exercise we leave to the literature follow-ups.

## 8. Fusion and primitivity

Exactly one nontrivial fusion exists: {R1, R3} | {R2, R4}, a
rank-3 scheme with valencies (1, 729, 390), eigenmatrix rows
(1, 729, 390), (1, 9, −10), (1, −27, 26), multiplicities
(1, 819, 300). All 15 partitions were tested by the exact fusion
criterion. Geometrically the fusion merges the two intersection
types with root counts divisible by 20 (D5, A4) against those
divisible by 12 (D4, A2 ⊕ A2); we offer no deeper interpretation.
Every nontrivial relation graph is connected and no union of
relations is a nontrivial equivalence relation, so the scheme is
primitive and a point stabilizer is maximal in W(E8).

## 9. W(E8) orbital interpretation

Eight simple reflections, checked against the E8 Dynkin diagram,
permute X transitively, and each relation is a single orbit on
ordered pairs, of exactly the relation's size. Invariance of a
relation, being a single orbital, and having constant intersection
numbers are three different statements; here the strongest holds
and each is verified by its own computation. The scheme is
therefore the orbital (Schurian) scheme of the action, and
constancy of intersection numbers also follows group-theoretically
from pair transitivity within each relation.

## 10. Automorphism group

Proved: the image of W(E8) in Sym(X) is a transitive subgroup of
Aut(scheme); a point stabilizer in W(E8) has order 622,080 (using
the classical |W(E8)| = 696,729,600), twice |W(E6)|·|W(A2)|, and
is maximal in W(E8) by primitivity; the action kernel contains
{±I}, since −I fixes every root subsystem, so the action factors
through W(E8)/{±I} ≅ O₈⁺(2).2 in Atlas notation. Not proved: that
Aut(scheme) equals this image. We state this as an open problem
rather than an equality. A canonical-labelling computation on the
1,120-vertex relation-coloured complete graph, or maximal-subgroup
analysis in O₈⁺(2).2, would settle it; neither is in this package,
and no other claim depends on it.

## 11. Literature comparison

Full audit: literature_review.md. Summary. The 1,120 count,
transitivity, and E6⊥A2 complementarity are classical and
tabulated (Douglass–Pfeiffer–Röhrle 2013; Chenevier–Taïbi 2026,
"presumably folklore"). Orbital schemes, eigenmatrix theory,
fusion control, and Krein nonnegativity are standard Bannai-school
mathematics (Bannai–Ito 1984; Bannai–Song 1993; Martin–Tanaka
2009). W(E8) = 2.O₈⁺(2).2 and its character table are classical
(Atlas; GAP), so the eigenmatrix is in principle a routine
computation from known data. An exact public statement of the five
orbitals, intersection types and sizes, commutativity, and
idempotent ranks 1, 35, 84, 300, 700 appears on the non-peer-
reviewed TFPT Knowledge Atlas (source path dated 2026-10-24),
predating this package; its full text must be checked before any
priority language, and none is used here. No peer-reviewed source
giving the exact eigenmatrix, intersection matrices, or Krein
parameters was located in the searches recorded in the audit;
that is a statement about the search, not proof of firstness. An
attribution in earlier programme packages to Totaro's E8-torsor
work for an "index-1120 subgroup" was incorrect — Totaro's theorem
concerns splitting degree dividing 2880 — and is corrected here.
Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them.
At most, this package's contribution is an explicit, independently
verifiable presentation: complete tables, fusion and primitivity
analysis, and a certificate/verifier/adversarial standard that
another researcher can rerun or break.

## 12. Computational certificate

certificate.json (57,131 bytes) contains the 240 roots, A2 simples
for all 1,120 vertices, Weyl simples, relation data, distinct
intersection census, D5 incidence, intersection numbers,
eigenmatrix, multiplicities, second eigenmatrix and Krein
parameters as exact fraction strings, fusion classification,
primitivity, spectrum, and automorphism scope. Regeneration is
byte-identical; manifest.sha256 records the SHA-256. Paper 11's
certificate is unchanged (SHA-256
01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18);
this package does not alter Paper 11 definitions.

## 13. Independent verification

verify_independent.py shares no code with the generator: lattice-
enumeration roots, independent A2 completeness, direct containment
counting for D5 incidence, representative type checks, orbital BFS,
exact algebra identities, and an exhaustive recount of intersection
numbers over all ordered pairs. It passes 28/28 checks in ≈16 s.
test_adversarial.py corrupts the certificate in 30 ways covering
every class named in the research directive; all are rejected
mathematically (the verifier never reads the manifest hash), and
the positive control is accepted. The suite found one genuine
verifier gap during the build — an initially unchecked incidence
field — which was fixed in the verifier and is recorded in
REPORT.md. Hostile auditing is the intended use.

## 14. Crystal Prism connection — a negative result

Only now, with the mathematics complete, do we ask whether the
scheme bridges to Crystal Prism Quantum Relativity. The honest
answer is: not yet, and not by force. What the scheme genuinely
offers is a canonical finite state space (1,120 chambers), four
geometric intersection channels with exact transition counts, and
canonical projectors (the primitive idempotents, in closed form via
Q) with no fitted parameters. What it does not offer is dynamics:
there is no canonical Hamiltonian, time evolution, locality
structure, or physical scale in the scheme; choosing coefficients
for a linear combination of relation operators would introduce
exactly the kind of unnamed setting the programme's Settings
Theorem forbids smuggling in. The eigenspace dimensions
1, 35, 84, 700, 300 are W(E8) representation dimensions, not E6,
A2, or D5 representation dimensions in any evident way, and the
fusion {R1, R3} | {R2, R4} has no established physical reading.
The scheme therefore neither derives the fine-structure constant
nor proves Crystal Prism, and we claim neither. Its role in the
programme is the same as Paper 11's: exact architecture that any
future physical interpretation must respect, and a falsifiable
object that stands whether or not the interpretation survives.

## 15. Limitations and open problems

1. Full automorphism group of the scheme (§10).
2. Carter-notation identification of the five irreducible
   constituents, and GAP/CHEVIE recomputation from the character
   table as a third independent route.
3. Retrieval and comparison of the TFPT source text (§11);
   MathSciNet/zbMATH search beyond web search.
4. Whether the fusion {R1, R3} | {R2, R4} and the Krein zero
   pattern have representation-theoretic explanations beyond the
   computation.
5. Any physical interpretation (§14) — currently negative.

## 16. Conclusion

The 1,120 E6 centralizers in E8 are wired together by a rank-5 association scheme (4-class in Bannai–Ito convention) with completely explicit intersection,
spectral, Krein, and fusion data, realising the orbitals of W(E8).
The object is classical in its ingredients, was stated publicly
before this package in its orbital outline, and is presented here
as a reproducible certificate that can be downloaded, verified,
challenged, and used without believing anything about Crystal
Prism. Build the mathematics first; let the evidence determine how
far the theory can go.

## References

- A. Borel, J. de Siebenthal, *Les sous-groupes fermés de rang
  maximum des groupes de Lie clos*, Comment. Math. Helv. 23 (1949),
  200–221. Maximal-rank subsystems; E8 types include E6×A2, D8, A8.
- Dynkin (1952), regular/maximal semisimple subalgebras (E8 list
  includes E6+A2, D8, A8), as attributed in arXiv:1003.5823, appendix.
- R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio
  Math. 25 (1972), 1–59. W(E6)/W(E7)/W(E8) classes and character
  tables (Frame).
- E. Bannai, T. Ito, *Algebraic Combinatorics I: Association
  Schemes*, Benjamin/Cummings, 1984.
- E. Bannai, S.-Y. Song, "Character tables of fission schemes and
  fusion schemes," *European J. Combinatorics* 14 (1993), 385–396.
  DOI:10.1006/eujc.1993.1043.
- G. Chenevier, O. Taïbi, "Weyl orbits of embeddings of root
  systems," note dated 2026-01-27.
- J. M. Douglass, G. Pfeiffer, G. Röhrle, "On reflection subgroups
  of finite Coxeter groups," *Communications in Algebra* 41 (2013),
  2574–2592. DOI:10.1080/00927872.2012.661005; arXiv:1101.5893.
- W. J. Martin, H. Tanaka, "Commutative association schemes,"
  *European J. Combinatorics* 30 (2009), 1497–1525;
  arXiv:0811.2475.
- B. Totaro, "Splitting fields for E8-torsors," *Duke Math. J.*
  121 (2004), 425–455. DOI:10.1215/S0012-7094-04-12132-3.
  (Cited to correct a prior misattribution; see §11.)
- TFPT Knowledge Atlas, "Complete E6 orbital algebra with five
  irreducible components," fixpoint-theory.com, source path dated
  2026-10-24, accessed 2026-12-27. Non-peer-reviewed; prior public
  statement, see §11.
- R. Lawther, M. W. Liebeck, G. M. Seitz, *Fixed point spaces in
  actions of exceptional algebraic groups*, Pacific J. Math. 205(2)
  (2002). Maximal subsystem subgroups of E8 include A2E6, D8, A8.
- M. W. Liebeck, G. M. Seitz, *The maximal subgroups of positive
  dimension in exceptional algebraic groups*, Mem. Amer. Math. Soc.
  169, no. 802 (2004).
- Paper 11, BERPC signature census theorem, this programme,
  `theory/berpc-paper/` in the repository above; Academia
  https://www.academia.edu/185005297/ (Paper 11).
