# Mission 011: Quadruple Reconstruction

## A Minimal Complete Invariant System for Admissible E8 Quadruples

Cory Stephen Brent - Crystal Prism Quantum Relativity programme
Crew 6080, 2026-12-28

## Abstract

Missions 001 to 010 of the E8 Structural Atlas classified triples of A8, D8, and E6 subsystems into 22 Weyl orbits and their fourth-subsystem extensions into 4,453 extension orbits. Mission 011 unifies those results into one reconstruction framework for admissible ordered quadruples (a,d,e,x) with explicit roles. A single engine validates any fourth family, computes the parent triple profile itself with no parent label supplied, computes a complete invariant profile combining parent data, intersection and core patterns, Venn regions, adjacency counts, and colored degree sequences, and reconstructs the unique W(E8) orbit without consulting any preassigned input label. We prove, under named hypotheses from the earlier missions, invariance under the Weyl group, global uniqueness of the complete profile, and parent-extension compatibility. Systematic ablation then asks for the smallest sufficient invariant system relative to the tested components: the colored degree sequence is the only individually necessary block of the complete profile, its removal leaving exactly one collision, while an eight-integer color-energy key, recording for each root color outside the fourth subsystem the summed squared plus-degree norms, is sufficient alone and globally unique across all 22 parents and three fourth families, so cross-parent confusion is impossible. No three color-energy entries suffice and exactly fourteen four-entry subsets do, reported as scoped ablation findings rather than a claim of global minimality or information optimality. An independent verifier exhaustively rechecks all 4,453 orbits, stabilizer orders, sizes, profile hashes, and ablation counts, and an adversarial suite including cross-parent and Weyl-transformed reconstruction passes 17 of 17. The double-coset formalism is classical; novelty of the explicit tabulation is conditional on the literature searched; no physics claim is made.

## 1. From extension census to reconstruction engine

Mission 010 classified how a fourth subsystem attaches to each of the 22 triple orbits. Mission 011 asks the operational question: given an arbitrary admissible quadruple, with no parent label and no preassigned orbit, can its structural invariants alone identify its Weyl orbit? The answer is yes, and the invariant needed is far smaller than the complete profile suggests.

## 2. The unified profile and theorem

Roots carry colors by membership in (a,d,e,x), sixteen classes in all. The complete profile combines the parent signature, type, and separator bit, the fourth family, intersection sizes and component patterns and types for pairs, triples, and the quadruple core, Venn-region patterns, adjacency counts between the sixteen color classes, and the colored degree sequence. Every block is invariant under W(E8), because Weyl elements preserve inner products, intersections, regions, and degree vectors with roles fixed. Under hypotheses H1 family completeness, H2 the triple classification, and H3 the Mission 010 extension census with its stabilizer correspondence, equal complete profiles imply the same Weyl orbit: representatives of all 4,453 orbits have pairwise distinct complete profiles, and invariance extends this to every admissible quadruple. Parent-extension compatibility is checked both exhaustively and at runtime: the parent orbit computed from (a,d,e) always agrees with the reconstruction table row.

## 3. Ablation and the minimal key

Removing one block at a time from the complete profile shows that only the colored degree sequence is individually necessary: without it exactly one collision remains, extension orbits 3064 and 3066 over parent orbit 11 with an E6 fourth subsystem, while every other block is redundant given the degree sequence, which alone already separates all 4,453 orbits globally. Compressing further, the color energy of a root color class, the sum over its roots of squared plus-degree vector norms, gives a sixteen-integer invariant that is sufficient alone, and its eight entries for colors outside the fourth subsystem, averaging 42.2 canonical-JSON bytes, remain sufficient and globally unique across parents and families. The complementary eight entries inside the fourth subsystem are not sufficient, leaving 98 collision classes, and adjacency counts alone leave exactly the sole collision. Entry ablation finds no sufficient three entries and exactly fourteen sufficient four-entry subsets. Minimality here is scoped relative to the tested component architecture and the stated byte measure; ablation necessity does not prove a globally minimal encoding or information optimality over all conceivable invariants, and completeness, uniqueness, and minimality are kept as three distinct statements.

## 4. Cross-parent reconstruction and verification

The engine receives quadruples from different parent triple orbits without any parent label, computes the parent profile itself, and never confuses Weyl orbits across parents, because the minimal key is globally unique. Adversarial testing reconstructs representatives from all 22 parents and three fourth families and their Weyl transforms, 66 of 66 in each case, rejects malformed and non-member inputs, and detects tampering, passing 17 of 17. An independent standard-library verifier sharing no code with the generator rebuilds the families, verifies stabilizer generators and orders, repartitions all 66 extension censuses, recomputes every profile-block hash for all 4,453 representatives, and recounts the ablation collision numbers: all checks pass. Reconstruction identifies the orbit of the ordered quadruple, not the original quadruple itself.

## 5. Scope and prior art

The stabilizer and double-coset formalism is classical, and computer algebra systems could in principle generate such censuses on demand. The contribution claimed is the explicit unified reconstruction tabulation with its collision and ablation hierarchy, candidate-new conditional on the literature searched in the programme prior-art audit, not a first classification and not a physics claim. The natural next step is a general extension theory for larger finite E8 subsystem configurations, with independent verification at scale as a separate track.

## References

Douglass, Pfeiffer, and Roehrle, reflection subgroups of W(E8), 2013, Table 5. Lawther, Liebeck, and Seitz, maximal subsystem subgroups, 2002. Missions 006 to 010 and Atlas prior-art audit, E8 Structural Atlas, 2026.
