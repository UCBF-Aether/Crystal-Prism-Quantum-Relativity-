# The A8×D8 Cross-Incidence Theorem in E8 (Mission 001, Crew 6066, 2026-12-27)

Exact finite theorem, proved by certificate with an independent
verifier. Classical A8 and D8 maximal-subsystem theory is credited;
novelty of the assembled cross-census package is conditional (absence
in searched sources is not proof of being first). No physical claim is
made. The ledger is untouched; the parent grades.

Roots are x2-scaled: norm^2 = 8, unscaled inner product = scaled/4.
An A8 subsystem is a 72-root reflection-closed subsystem with an A8
simple system; a D8 subsystem is a 112-root one with a D8 simple
system. There are exactly 960 A8 subsystems and exactly 135 D8
subsystems (Crew 6065 and Crew 6064 chain identities, imported as
named lemmas and rechecked arithmetically).

## Statement

1. **Cross classification.** For every one of the 960 × 135 = 129,600
   pairs (A, D) with A an A8 subsystem and D a D8 subsystem, the
   intersection A ∩ D is a root subsystem of exactly one of two types,
   typed by connected components of the non-orthogonality graph and
   exact rank, never by size alone:
   - **A7''** (56 roots, one component, rank 7; the 8,640-member
     A7 class, 8,640 of the 12,960 A7 subsystems of E8, the other
     class A7' having 4,320; Douglass–Pfeiffer–Röhrle 2013,
     Table 5): 8,640 pairs;
   - **A4 + A3** (32 roots, components 20 + 12, rank 7): 120,960 pairs.
   No other size, component shape, or type occurs. Both types have
   rank 7: every A8 room meets every D8 room in a rank-7 subsystem.

2. **Regularity.** Every A8 subsystem has exactly 9 A7 partners and
   126 A4+A3 partners among the D8 subsystems. Every D8 subsystem has
   exactly 64 A7 partners and 896 A4+A3 partners among the A8
   subsystems. Every root lies in 288 A8 and 63 D8 subsystems.

3. **Uniqueness.** The 8,640 A7'' intersection sets are pairwise
   distinct, and so are the 120,960 A4+A3 intersection sets: an
   intersection set determines its (A8, D8) pair uniquely.

4. **Weyl orbitals.** Each type is a single orbit of W(E8) on ordered
   cross pairs, of sizes 8,640 and 120,960. The cross-incidence
   structure is therefore Schurian: two relations, no splitting.

5. **Common neighbours.** Let B be the 960 × 135 incidence matrix of
   the A7 relation (degrees 9 and 64). Two A8 subsystems share
   exactly 3, 1, or 0 A7-D8 partners according as they intersect in
   A5+A2 (36 roots, 40,320 pairs), A3+A3 (24, 151,200), or
   A2+A2+A2 (18, 268,800). Two D8 subsystems share exactly 8 or 0
   A7-A8 partners according as they intersect in A7 (56, 4,320 pairs)
   or D4×D4 (48, 4,725). Hence, in the association-scheme relation
   bases of Crew 6065 and Crew 6064,
   B^T B = 9I + 3·A(A8,36) + 1·A(A8,24) + 0·A(A8,18) and
   B B^T = 64I + 8·A(D8,56).
   The nonzero eigenvalues of both Gram matrices are 576 (multiplicity
   1) and 96 (multiplicity 84); B has rank 85, singular values 24 and
   4√6, nullity 50 on the D8 side and 875 on the A8 side. The
   incidence operator intertwines the two schemes and annihilates the
   175- and 700-dimensional A8 eigenspaces and the 50-dimensional D8
   eigenspace.

6. **Partner geometry.** For a fixed A8 subsystem, its 9 A7 D8
   partners pairwise intersect in A7 (all 36 pairs); the remaining
   126 partners split 4,095 D4×D4 / 3,780 A7 pairwise, and
   adjacent–nonadjacent pairs split 630 / 504. For a fixed D8
   subsystem, its 64 A7 A8 partners pairwise intersect 1,120 in
   A3+A3 and 896 in A5+A2 (never A2+A2+A2); the other censuses are in
   the certificate.

## Proof

The certificate contains the 240 roots, canonical simples, all 960
A8 and 135 D8 subsystems with a simple system for each, the cross
distribution with explicit example witnesses, pair-orbit sizes,
common-neighbour censuses, the incidence-operator data, and SHA-256
hashes of both subsystem lists. `generate_certificate.py` derives
every field by exact integer arithmetic (Weyl-orbit BFS under the
eight E8 simple reflections, bitmask intersections, component
classification of all 129,600 intersections, union-find pair orbits)
and asserts each preregistered bar. `verify_independent.py` shares no
code with the generator: roots come from the lattice definition by
bounded enumeration, both families are rebuilt as orbits under all
240 root reflections, every subsystem's simples are re-closed,
components are recomputed by set BFS, ranks by exact Fraction
elimination, and each pair orbit is recomputed by BFS under all 240
root reflections. It passes 27/27 checks. `test_adversarial.py`
corrupts the certificate 24 ways; all are rejected mathematically,
positive control accepted. The verifier never reads the manifest, so
rejection is never by hash.

Completeness of the two families is the one imported step, named
plainly: Crew 6065 proved 696,729,600 ordered A8 chains =
960 × 725,760 ordered bases, and Crew 6064 proved 1,393,459,200
ordered D8 chains = 135 × 10,321,920, so the Weyl orbits listed here
are all of each family with no conjugacy lemma imported from the
literature. The Gram-eigenvalue step imports the two schemes'
eigenmatrices from those crews; everything cross-family is recomputed
here.

## Scope

- [KNOWN] A8 and D8 maximal subsystems of E8, their branchings, and
  the A7 / A4+A3 subsystem types are classical.
- [CERTIFIED] The counts 960, 135, 129,600, 8,640, 120,960, the
  degrees 9/126 and 64/896, distinctness of all intersection sets,
  the two pair orbits, common-neighbour values 3/1/0 and 8/0, the
  Gram formulas, rank 85, and partner censuses are recomputed from
  scratch by the generator and independently by the verifier.
- [IMPORTED] Family completeness (Crew 6064/6065 chain identities)
  and the two within-family eigenmatrices (same crews).
- [CONDITIONAL] Novelty of the assembled package. No priority claim.
- No claim about Crystal Prism physics, constants, or cosmology. This
  is Mission 001 of the E8 Structural Atlas: a cross-incidence
  census connecting two previously separate room censuses, first
  computed in this programme; not located in the searched
  literature, novelty conditional.
