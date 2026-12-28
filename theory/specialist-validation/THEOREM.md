# Formal completeness theorem — the 22 triple orbits of E8 (Crew 6073)

This is the specialist-facing statement. Every hypothesis is named;
nothing is smuggled. Proof obligations are discharged either inside the
two computational certificates (Mission 006, Crew 6071; hostile audit,
Crew 6072) or listed in ASSUMPTIONS.md as imported classical lemmas.

## Setting and definitions
Phi = E8 root system, 240 roots in R^8 (scaled-integer model:
permutations of (+-2,+-2,0^6) and (+-1)^8 with even sign parity).
W = W(E8), |W| = 696,729,600. Families:
  A = A8 subsystems (72 roots each), |A| = 960;
  D = D8 subsystems (112 roots each), |D| = 135;
  E = E6 centralizers of A2 subsystems (72 roots each), |E| = 1,120.
For a triple T=(a,d,e) in A x D x E (145,152,000 triples):
  sig(T)  = (|a cap d|, |a cap e|, |d cap e|)         (pairwise signature)
  type(T) = Dynkin type of a cap d cap e, read from connected
            components of its non-orthogonality graph
  inv(T)  = component-size pattern of (a cap d) \ (a cap d cap e)
            in the non-orthogonality graph (leftover connectivity)

## Hypotheses
H1 (classical, imported). Each family is a single W-orbit and complete:
   every A8 (resp. D8, E6-centralizer) subsystem is W-conjugate to the
   seed. Discharged in ASSUMPTIONS.md A1; also proved inside Crews
   6064/6065 for D8/A8 by chain counting, no import needed there.
H2 (computational). The fixed-A8 block census is exhaustive: all
   135 x 1,120 = 151,200 pairs (d,e) at fixed a0 are enumerated by
   direct root-set intersection, exact integer arithmetic.
H3 (computational). Orbit computation on the block uses generators of
   the full stabilizer Stab(a0): the eight A8 simple reflections plus
   the antipode -I. Generation is proved by order:
   |<generators>| = 725,760 = |W|/960 = |Stab(a0)|, using that -I is not
   in W(A8) (its longest element sends simple root i to minus simple
   root 9-i, not to its own negative for all i).
H4 (classical, imported, flattenings only). Family association-scheme
   eigenmatrices (Missions 001-003, 005) used to read Gram spectra
   from relation-constant coefficients.

## Theorem (completeness and invariant separation)
Under H1-H3:
1. (sig,type) takes exactly 20 values on triples.
2. W has exactly 22 orbits on A x D x E. Eighteen (sig,type) classes
   are single orbits. Exactly two classes split, both at
   sig = (32,22,32):
     type A2+A1:    orbits 29,030,400 (inv (14,10), stabilizer 24)
                    and    14,515,200 (inv (18,6),  stabilizer 48);
     type A2+A1+A1: orbits 14,515,200 (inv (16,6),  stabilizer 48)
                    and     7,257,600 (inv (12,10), stabilizer 96).
3. (sig,type,inv) is a complete invariant: its 22 classes coincide
   with the 22 orbits, equality in both directions. Within each split
   class inv alone separates; inv alone is NOT complete across
   classes (pattern (14,8) occurs in two distinct orbits).
4. Minimality: any W-invariant partition has blocks that are unions
   of orbits, so no complete invariant partition has fewer than 22
   classes. The 20-class (sig,type) partition is invariant but
   incomplete. The 22 W-orbits form the coarsest W-invariant partition of A x D x E separating all triple orbits (22 classes, best possible); no W-invariant pair operator separates the split classes. Whether this extends to a ternary coherent configuration on the full cube is open.
5. Stabilizers: for every orbit, |orbit| x |stabilizer| = |W|
   (checked for all 22 rows by validate.py, bar V3).

Under H1-H4 additionally:
6. Flattenings: for each of the ten types, the A8-D8, A8-E6, D8-E6
   counting matrices are constant on pair relations, hence lie in
   the rank-26 two-point coherent-configuration algebra (Mission 005);
   no W-invariant pair operator separates the split classes. Ranks: AD
   and DE all 85 (= 1+84); AE rank 785 (= 85+700) for nine types, and
   85 for A3+A1, whose 700-constituent Gram eigenvalue is exactly 0.
   Isomorphic trivial and 84-dimensional constituents persist at third
   order everywhere.

## Proof structure (where each step lives)
- Transitivity reduction: by H1 every global orbit meets the fixed-a0
  block in exactly one Stab(a0)-orbit; global size = 960 x block size.
  Exhaustiveness of the block is H2. [Crew 6072 audit.py]
- Stabilizer generation: H3 order count. [Crew 6072 THEOREM.md]
- Orbit enumeration: union-find under the nine generators on all
  151,200 block triples gives 22 orbits; (sig,type,inv) constant on
  each, distinct across them — both directions checked, not sampled.
  [Crew 6072; independently Crew 6071 via fixed-D8 block]
- Entry-for-entry agreement of the two independent orbit tables, all
  arithmetic identities (sums, orbit-stabilizer, trace/rank), and
  corruption rejection: validate.py in this package (bars V1-V6).
- Flattening relation-constancy: checked entrywise in Crew 6071;
  spectra via H4 eigenmatrices; trace/Frobenius/rank arithmetic
  rechecked here (V5).

## What this theorem does not claim
No priority/novelty claim (conditional, see ASSUMPTIONS.md A6). No
physical claim: this is E8 mathematics, evaluable independently of
Crystal Prism. No claim that inv is canonical or unique — it is one
complete separator; others may exist. The 22 W-orbits form the coarsest W-invariant partition of A x D x E separating all triple orbits (22 classes, best possible); no W-invariant pair operator separates the split classes. Whether this extends to a ternary coherent configuration on the full cube is open.
