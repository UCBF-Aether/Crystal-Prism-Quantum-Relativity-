# Mission 013 Preregistration — Generalization Challenge
Date: 2026-12-28. Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183. Mission 012 identified E8 key as one-step Weisfeiler-Leman histogram energy.

## Question
Does reconstruction/separation machinery generalize beyond E8, or is it an E8-specific fingerprint? Aim: structural theorem, general method, or unexpected connection — not another green checkmark.

## Domains (exact, scoped)
Ordered triples, one subsystem from each listed Borel-de Siebenthal / simple-subset conjugacy class, under ambient Weyl group. Quadruples = ordered triple plus a fourth subsystem from any of the three families (role labelled by family).
- E6 (72 roots): D5 (40 roots), A5+A1 (32), A2+A2+A2 (18).
- E7 (126 roots): E6 (72), D6+A1 (62), A7 (56).
- D8 (112 roots): D7 (84), A7 (56), D4+D4 (48).
Family = Weyl orbit of stated seed; no claim these exhaust all embeddings of that abstract type if multiple conjugacy classes exist. That scope is part of domain.

## Invariants
Color roots by membership bits. Plus-graph: inner product 1. E_b = sum_{r color b} sum_c n(r,c)^2, n = plus-neighbors by color. Triple key = all 8 energies. Quadruple key = E_0..E_7 outside fourth (E8 analogue), plus full 16.
Comparators: color sizes, block counts, quotient energy, scaled variance, within-color pair inner-product counts, WL histogram multiset.
Properties reported separately: separating completeness, entry minimality, affine independence, generation (trace words in diagonal projections + plus matrix; Bose-Mesner dimension = distinct root inner products).

## Hypotheses / success-failure
H-GEN-strong: quadruple outside-fourth key separates all quadruple orbits in all three systems.
H-GEN-weak: triple key separates all triple orbits in all three systems.
Failure = any collision class with >1 orbit; every collision preserved with representatives, sizes, stabilizer/orbit sizes, comparator behavior. Patterned failure (which system/family/parent) is a result, not a defect to hide.
No assumption of generalization. Novelty conditional on prior art; no first claim; no physics claim.

## Falsification
Exhibit nonconjugate admissible configuration with equal key where completeness claimed; recount orbits; find affine relation where independence claimed; find smaller separating subset where minimality claimed; show family seed type/count wrong.
