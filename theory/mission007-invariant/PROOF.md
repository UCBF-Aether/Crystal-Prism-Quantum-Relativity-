# Proof (Mission 007)
## Invariance (proof, no computation)
Let w in W(E8). W(E8) acts by orthogonal transformations permuting the
240 roots and preserving each family. (i) w(a∩d)=wa∩wd and
w(T)=wa∩wd∩we, since w is a bijection and images commute with
intersection. (ii) Hence w(Lset(a,d,e))=Lset(wa,wd,we), images commuting
with set difference. (iii) w preserves inner products, so roots x,y are
orthogonal iff wx,wy are; thus w restricts to a graph isomorphism
Gamma(a,d,e) -> Gamma(wa,wd,we). (iv) Graph isomorphisms preserve
connected-component sizes. Therefore L(wa,wd,we)=L(a,d,e). QED.
Corollary: L is constant on each W(E8) orbit; likewise signature, type,
L_AE, L_DE.
## Separation (proof + certified finite census)
By H2/H3 the fixed-A8 block (151,200 triples) represents every orbit,
block counts x960 giving global sizes. The generator enumerates the
block exhaustively, computes (signature,type,L,L_AE,L_DE) for every
triple, and union-finds orbits under the A8 stabilizer generators
(chain reflections + antipode; generation by order count 725,760 =
|W(E8)|/960, as in the hostile audit). Result: 22 orbits, each with a
single (signature,type,L) value; exceptional values as in THEOREM.md,
with explicit representative root sets in certificate.json. By the
invariance corollary, every triple in an orbit carries its
representative's L value; since the two orbits in each exceptional
class carry different values, no triple in one carries the other's.
That is separation. The computational step is the census/representatives
(certificate); the invariance step is proof. A verifier establishes
computational reproducibility; the theorem is invariance+separation.
## Asymmetry
Same exhaustive block: L_AE, L_DE constant on each orbit (corollary) and
equal across each split pair (certificate other_leftover_audit), hence
they cannot separate. L_AD can and does. Uniqueness is claimed only
among the three pairwise-leftover component patterns.
