# Mission 007: The Connectivity Invariant

## Formalizing the leftover-root separator for the twenty-two triple orbits of E8

Cory Stephen Brent - Crystal Prism Quantum Relativity programme
Crew 6076, 2026-12-28

## Abstract

Mission 006 reported that the 145,152,000 triples formed by the 960 A8 subsystems, 135 D8 subsystems, and 1,120 E6 centralizers of E8 fall into 20 classes by pairwise signature and triple-intersection type, but into 22 orbits under the Weyl group W(E8), with two classes splitting and leftover-root connectivity separating the split orbits. This paper is Mission 007 of the E8 Structural Atlas: it turns that discriminator into a formally defined invariant and proves invariance and separation. For a triple (a,d,e) with core T = a∩d∩e, the invariant L(a,d,e) is the sorted component-size pattern of the non-orthogonality graph on the leftover roots (a∩d) minus T. Invariance under W(E8) is proved directly: the group preserves intersections, set difference, and orthogonality, hence induces graph isomorphisms preserving component sizes. Separation follows from invariance together with a certified exhaustive census: in the split class of type A2+A1 the two orbits carry L = (14,10) and (18,6), and in the split class of type A2+A1+A1 they carry L = (16,6) and (12,10), so no triple in one orbit carries the other orbit's value. An asymmetry audit shows the other two pairwise leftovers do not separate either split, so among pairwise-leftover patterns this separator is unique; canonicity beyond that class, and minimality of the invariant itself, remain open. Novelty is conditional on the literature searched in the programme's prior-art audit; classical orbital theory and subsystem counts are credited; no physics claim is made.

## 1. Where this sits

The corrected E8 Structural Atlas is frozen as Track A. Mission 007 is Track B theorem work: the first step of the E8 Triple-Orbit Reconstruction Theorem programme, whose later missions address minimality of the invariant (Mission 008), a canonical reconstruction algorithm (Mission 009), and independent verification at scale (Mission 010). A successful verifier establishes computational reproducibility; the mathematical theorem requires proofs of the relevant properties. This paper keeps that distinction explicit throughout: invariance is proved, separation is proved from invariance plus a certified finite census, and neither is presented as the other.

## 2. Definitions

The E8 root system has 240 roots of norm 2. Computationally we scale roots by 2 as integer vectors, with inner product the scaled dot product divided by 4; orthogonality is unaffected by the scaling. The families are the 960 A8 subsystems and 1,120 E6 centralizers with 72 roots each, and the 135 D8 subsystems with 112 roots; an E6 centralizer is the set of roots orthogonal to an A2 subsystem. For a triple (a,d,e), the pairwise signature is (|a∩d|, |a∩e|, |d∩e|), the core is T = a∩d∩e, and the triple type is the root-system type of T read from the connected components of its non-orthogonality graph. The leftover set is (a∩d) minus T, its graph joins distinct non-orthogonal roots, and L(a,d,e) is the sorted list of component sizes, with the empty pattern for an empty leftover. In the census L is never empty, since |a∩d| is at least 32 and |T| at most 30.

## 3. Hypotheses imported

Three inputs are imported as named hypotheses rather than reproved: family completeness, with classical counts tabulated by Douglass, Pfeiffer, and Röhrle in 2013; the census that signature and type take 20 values while W(E8) has 22 triple orbits with exactly two split classes, both at signature (32,22,32), from Mission 006, its hostile audit, and the specialist validation package; and the fixed-A8 block lift, by transitivity of W(E8) on the A8 family, under which the 151,200 block triples times 960 account for all 145,152,000 triples exactly once.

## 4. Invariance

For every w in W(E8), L(wa,wd,we) = L(a,d,e). The group acts by orthogonal transformations permuting the roots and preserving each family. Images under a bijection commute with intersection and set difference, so w carries the leftover set of (a,d,e) onto the leftover set of (wa,wd,we). Orthogonal transformations preserve inner products, so orthogonality of a pair is preserved in both directions, and w restricts to an isomorphism of the leftover graphs. Graph isomorphisms preserve component sizes, which completes the proof. No computation substitutes for any step. In particular L, the signature, the type, and the analogous patterns from the other two leftovers are constant on each orbit.

## 5. Separation

The generator rebuilds the families from seeds, enumerates the fixed-A8 block exhaustively, computes signature, type, and all three leftover patterns for every block triple, and forms orbits by union-find under the A8 stabilizer generators, whose generation is proved by the order count 725,760 = |W(E8)|/960. There are 22 orbits, each carrying a single (signature, type, L) value, with explicit representative root sets in the certificate. In the split class ((32,22,32), A2+A1), the orbit of 29,030,400 triples with stabilizer 24 carries L = (14,10), and the orbit of 14,515,200 triples with stabilizer 48 carries L = (18,6). In the split class ((32,22,32), A2+A1+A1), the orbit of 14,515,200 triples with stabilizer 48 carries L = (16,6), and the orbit of 7,257,600 triples with stabilizer 96 carries L = (12,10). By invariance every triple carries its orbit representative's value, so within each exceptional class the two orbits are separated by L, and (signature, type, L) takes exactly 22 values coinciding with the 22 orbits. The 22 W-orbits form the coarsest W-invariant partition of A×D×E separating all triple orbits; whether this extends to a ternary coherent configuration on the full cube is open.

## 6. Asymmetry audit

The invariant uses the A8-D8 leftover specifically, so we audited the alternatives. On both orbits of the A2+A1 split, the A8-E6 leftover pattern is (12,2) and the D8-E6 pattern is (22,2). On both orbits of the A2+A1+A1 split, they are (12) and (22). Neither alternative separates either split. Among the three pairwise-leftover component patterns, the A8-D8 leftover is therefore the unique separator, and its choice is forced within that class of invariants. We do not claim canonicity among all conceivable invariants; that specialist question remains open, as does minimality of this invariant, which is Mission 008 and is a different statement from the class-count bound that refining 20 classes to 22 orbits requires at least two additional distinctions.

## 7. Verification and scope

The certificate contains representatives for all 22 orbits with root sets, signature, type, all three leftover patterns, orbit sizes, and stabilizers, plus the four exceptional witnesses. An independent verifier sharing no code with the generator recomputes every value from the root sets, checks invariance under all 240 root reflections on every representative, and confirms the separation and asymmetry values. An adversarial suite of twelve corruptions, including pattern swaps, wrong-leftover substitution, signature and type collisions, and root-set flips, is rejected in every case. Certificate regeneration is byte-identical. Novelty of the explicit architecture is candidate-new conditional on the literature searched in the programme's prior-art audit; absence of a located precedent is not proof of being first. The claim offered is a defined invariant with proved invariance and certified separation, not priority, and not physics.

## References

Douglass, Pfeiffer, and Röhrle, reflection subgroups of W(E8), 2013, Table 5, for classical subsystem counts. Mission 006 higher-order incidence package, Mission 006 hostile audit, and specialist validation package, E8 Structural Atlas, 2026, for hypotheses H2 and H3. Atlas prior-art audit, Crew 6074, 2026, for novelty scope and safe wording.
