# Mission 008: Minimality

## How little information separates the twenty-two triple orbits of E8?

Cory Stephen Brent - Crystal Prism Quantum Relativity programme
Crew 6077, 2026-12-28

## Abstract

Mission 007 formalized the leftover-root connectivity invariant L for the 145,152,000 triples formed by the 960 A8 subsystems, 135 D8 subsystems, and 1,120 E6 centralizers of E8, proving W(E8) invariance and separation of the two exceptional joint classes that pairwise signature and triple type cannot distinguish. This paper, Mission 008, asks in what precise senses that separator is minimal, and the answer separates three different statements. First, refinement minimality is proved: any W-invariant refinement of the 20 joint classes distinguishing all 22 orbits has at least 22 classes, and the orbit partition is the coarsest such refinement. Second, the information lower bound is exact: both exceptional classes split 2:1, so H(orbit | joint class) = (9/20)(log2 3 - 2/3), about 0.4132331253 bits under uniform triples, while worst-case extra information is exactly one bit. Third, and honestly, the raw pattern L is not information-minimal: the one-bit compression b = 1 exactly when the largest leftover component has size at least 15 is W-invariant, orbit-constant, and together with signature and type takes exactly 22 values on an exhaustive census. Exactly four Boolean functions of the four exceptional L values separate both split pairs, two up to complement, so no unique canonical one-bit separator exists in that class. Novelty is conditional on the literature searched in the programme prior-art audit; classical partition and entropy theory are credited; no physics claim is made.

## 1. Three meanings of minimal

Minimality is not one statement. A refinement can be minimal in class count while the particular invariant inducing it carries more values than necessary, and both differ from an information-theoretic lower bound in expected bits. Mission 007 left all three open. This paper proves the first two and refutes the strongest reading of the third, because a separator that survives hostile audit must state exactly what it does not prove.

## 2. Refinement minimality

Signature and triple type give 20 joint classes. Eighteen contain one W(E8) orbit each, and two exceptional classes, both at signature (32,22,32), contain two orbits each. Any W-invariant partition refining the joint partition and separating orbits must split each exceptional class at least twice, so it has at least 18 + 2 + 2 = 22 blocks. The orbit partition attains 22, refines the joint partition because the joint class is W-invariant, and every separating W-invariant partition refines it. The orbit partition is therefore the coarsest W-invariant refinement separating all triple orbits, in exact partition-lattice language.

## 3. The information lower bound

Both exceptional classes split in ratio 2:1, with orbit sizes 29,030,400 against 14,515,200 and 14,515,200 against 7,257,600. Conditional on either exceptional class, naming the orbit costs h(2/3) = log2 3 - 2/3, about 0.9182958341 bits in expectation. The exceptional classes carry mass 3/10 and 3/20 of all triples, and the other eighteen classes are deterministic, so under uniform triples H(orbit | joint class) = (9/20)(log2 3 - 2/3), about 0.4132331253 bits. Under uniform joint classes the value is (1/10)(log2 3 - 2/3), about 0.0918295834 bits. No separator can use less expected information, by data processing, and the orbit indicator attains the bound. Worst-case extra information is a different measure and equals exactly one bit, because some class requires a binary distinction and one bit suffices. Expected bits, worst-case bits, number of values, and description length must never be interchanged.

## 4. One bit suffices, so raw L is not minimal

Define b to be 1 exactly when the largest component of the leftover graph has size at least 15. As a function of L, the bit b is W-invariant and therefore constant on orbits. On the four exceptional orbits, in certificate order, L takes values (14,10), (18,6), (16,6), and (12,10), while b takes values 0, 1, 1, and 0, separating both split pairs. An exhaustive census of the fixed-A8 block, lifted by transitivity to all 145,152,000 triples, confirms that signature, type, and b together take exactly 22 values coinciding with the 22 orbits. Zero extra bits cannot split an exceptional class, so one bit is the smallest nontrivial separator size. The induced refinement is minimal; the raw four-value pattern on exceptional classes is not information-minimal, and this paper says so plainly.

## 5. Boolean classification and canonicity

A Boolean function of the four exceptional L values separates both pairs exactly when it differs within each pair. There are four such functions, 1010, 0110, 1001, and 0101, forming two classes up to complement: an orbit-size-correlated class and the threshold class realized by b. Several thresholds realize the same exceptional behaviour, including maximum at least 15, maximum at least 16, minimum at most 6, and range at least 8. There is therefore no unique canonical one-bit separator in this class, and universal canonicity remains open. Among the three pairwise-leftover patterns, Mission 007 proved only the A8-D8 leftover separates; that scope is exact and is not upgraded here.

## 6. Simpler statistics

By a stated tier measure, leftover size, component count, and degree maximum fail to separate both pairs, with exceptional values (24,24,22,22), (2,2,2,2), and (13,13,11,9). Maximum component, minimum component, range, edge count, orthogonal-pair count, degree minimum, and degree sequence separate both pairs as statistics. The simplest separators under the tier measure are single extremal-component thresholds, of which b is one. No absolute simplicity is claimed, because simplicity without a defined measure is not a theorem.

## 7. Verification and scope

The certificate contains representatives for all 22 orbits with root sets, L values, bit values, graph statistics, the Boolean classification, and exact entropy expressions. An independent verifier sharing no code with the generator recomputes every value, exhausts the fixed-A8 block by an independent family reconstruction, checks invariance under all 240 root reflections, and confirms the entropy arithmetic. An adversarial suite of corruptions, including bit flips, pattern swaps, entropy tampering, and wrong-leftover substitution, is rejected in every case. Certificate regeneration is byte-identical. A successful verifier establishes computational reproducibility; the lower bounds and refinement statements are proved mathematically. Novelty of the explicit architecture is candidate-new conditional on the literature searched in the prior-art audit, absence of a located precedent is not proof of being first, and no physics claim is made.

## References

Mission 006 higher-order incidence package, Mission 006 hostile audit, specialist validation package, and Mission 007 connectivity invariant package, E8 Structural Atlas, 2026, for hypotheses H1 to H4. Atlas prior-art audit, Crew 6074, 2026, for novelty scope and safe wording. Douglass, Pfeiffer, and Roehrle, reflection subgroups of W(E8), 2013, Table 5, for classical subsystem counts.
