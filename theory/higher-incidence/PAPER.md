# The Higher-Order Incidence Architecture of E8: Twenty-Two Triple Orbits of A8, D8, and E6 Subsystems

Cory Brent — Crystal Prism Quantum Relativity research programme

*Computational package:* `theory/higher-incidence/` in
https://github.com/UCBF-Aether/Crystal-Prism-Quantum-Relativity-
(generator, independent verifier, adversarial suite, certificate;
exact integer arithmetic throughout). This paper has not been peer
reviewed. It makes no priority claim and no physical claim.

## Abstract

We study the 145,152,000 triples formed by the 960 A8 subsystems, 135
D8 subsystems, and 1,120 E6 centralizers of the E8 root system. The
pairwise intersection signature together with the triple-intersection
type takes exactly 20 values, but the Weyl group W(E8) has exactly 22
orbits on triples: two joint classes split into two orbits each, both
at pairwise signature (32, 22, 32), with triple types A2+A1 and
A2+A1+A1. The split orbits are separated by a single geometric
invariant, the component pattern of (A ∩ D) minus the triple
intersection, and the invariant classes coincide exactly with the 22
orbits. For each of the ten triple types we construct the three
flattening counting operators between family pairs; each depends only
on the pair relation, so every flattening already lies in the rank-26
two-point coherent configuration algebra, with exact Gram spectra
computed from the family eigenmatrices. The A8-D8 and D8-E6 flattenings
all have rank 85, the A8-E6 flattenings have rank 785 for nine types
and rank 85 for A3+A1, whose 700-dimensional constituent eigenvalue
vanishes. The shared 1+84 component therefore persists at third order
in every flattening. The smallest exact structure capturing what the
pairwise atlas cannot see is the 22-class Schurian ternary orbital
partition of A8 × D8 × E6.

## 1. Introduction

The three subsystem families A8, D8, and E6 inside E8 have been
censused separately, their three pairwise bridges classified, their
triple intersections enumerated, and their two-point relations unified
into a rank-26 Schurian coherent configuration. That two-point algebra
provably cannot determine triple geometry: six pairwise signatures
admit several triple types. This paper asks the next question. Once
the triple type is also recorded, is the resulting classification the
end of the story, or does the Weyl group see still finer structure
among triples that agree on every pairwise signature and on the triple
type itself? The answer is that it does, in exactly two places, and
that the finer structure is captured by one elementary invariant.

## 2. Twenty joint classes, twenty-two orbits

Colour each triple by its pairwise signature, the three intersection
sizes (|A ∩ D|, |A ∩ E|, |D ∩ E|), and by the component type of the
triple intersection A ∩ D ∩ E. Exactly 20 colours occur. We then
computed the orbit partition of the fixed-A8 block of 151,200 triples
under the stabilizer generators given by the eight A8 simple
reflections and the antipode, by exhaustive breadth-first search, and
lifted the result to all 145,152,000 triples by transitivity of W(E8)
on the A8 family. There are exactly 22 orbits. Eighteen joint classes
are single orbits. The remaining two, both at signature (32, 22, 32),
split: type A2+A1 into global orbits of sizes 29,030,400 and
14,515,200 with triple stabilizer orders 24 and 48, and type
A2+A1+A1 into orbits of sizes 14,515,200 and 7,257,600 with
stabilizer orders 48 and 96. The full orbit table, with
representatives, sizes, and stabilizer orders, is in the certificate.

## 3. The separating invariant

The split is visible in the roots that two of the subsystems share but
the third excludes. For a triple, remove the triple intersection from
A ∩ D and take the connected-component pattern of the remaining roots
in the non-orthogonality graph. For type A2+A1 at signature
(32, 22, 32) the two orbits have patterns (14, 10) and (18, 6); for
type A2+A1+A1 they have patterns (12, 10) and (16, 6). Exhaustive
checking over the whole fixed block shows the invariant is constant
on every orbit and that its classes coincide exactly with the 22
orbits, so signature, triple type, and this one pattern together form
a complete invariant of the triple orbit. In words, two triples can
agree on all three pairwise intersections sizes and on the exact
geometry of their common roots, yet differ in how the pairwise-shared
roots outside the common core hang together, and the Weyl group
respects that difference.

## 4. Flattening operators and the persistence of 85

For each triple type and each pair of families, define the counting
matrix whose entry for a pair counts the third-family members
completing the pair to a triple of that type. Each such flattening
depends only on the pair relation: the coefficient tables are in the
certificate, verified by regularity over the fixed block and by orbit
transitivity on pairs. Consequently every flattening is a linear
combination of the bridge relation matrices and already lies in the
rank-26 two-point algebra; no flattening sees the orbit split. Their
Gram matrices are constant on family relations, so their spectra are
exact linear forms in the family eigenmatrices. The A8-D8 and D8-E6
flattenings all have rank 85. The A8-E6 flattenings have rank 785,
which is 85 plus the 700-dimensional constituent shared by A8 and E6
alone, for nine of the ten types. The exception is A3+A1, whose
A8-E6 flattening has Gram eigenvalues 348,364,800 once, 2,764,800
with multiplicity 84, and zero on both the 175 and 700 constituents,
hence rank exactly 85. The shared 1+84 component therefore persists
at third order in all thirty flattenings; it never splits and never
disappears, while the extra 700 appears only across the A8-E6 bridge
and is annihilated by exactly one triple type.

## 5. The smallest exact structure

These results identify the higher-order object precisely. It is not
an association scheme and not an extension of the rank-26 algebra by
new pair operators, because every pair operator the triple layer
defines is already in that algebra. The new information is genuinely
ternary, and its atoms are the 22 Weyl orbits on triples: a Schurian
ternary orbital partition of A8 × D8 × E6, refining the 20-class
signature-and-type partition, with explicit stabilizers and a
complete elementary invariant. Anything coarser that is Weyl-invariant
merges distinct orbits; anything defined on pairs alone cannot
separate the split classes at all. That 22-class partition is the
smallest exact mathematical structure capturing everything the
pairwise E8 atlas cannot see.

## 6. Verification and scope

All counts are exact integers. The generator enumerates the fixed-A8
block directly, partitions it into stabilizer orbits by exhaustive
search, and checks the invariant against the orbits and the Gram
matrices against family relations entry by entry. The independent
verifier shares no code: it enumerates roots by bounded lattice
search, uses the fixed-D8 block instead, classifies components by
adjacency bitmasks, and recomputes orbits, coefficients, Gram
relation-constancy, trace moments, ranks, and stabilizers. Adversarial
corruptions of the certificate are rejected mathematically. Family
completeness, family eigenmatrices, the Mission 004 distinct-set
census, and the Mission 005 rank-26 configuration are imported as
named lemmas; classical subsystem and orbital theory is credited.
Novelty of the assembled census is conditional, and no physical claim
is made.
