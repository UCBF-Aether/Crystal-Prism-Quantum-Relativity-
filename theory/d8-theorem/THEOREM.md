# D8 Census Theorem (Crew 6064)

Exact finite theorem inside E8, with certificate, independent
verifier, and adversarial suite. Roots are x2-scaled (norm^2 = 8;
unscaled inner product = scaled/4). Classical D8 maximal-subsystem
and spinor branching theory is credited. Candidate-new only as an assembled, machine-verified census package and in the spinor-recovery/triple-census formulations; the count 135, the scheme and SRG(135,64,28,32) are known.
Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.

## Statement

Let D8 be the subsystem of integer roots of E8, and let the spinor
sector be the 128 even-parity sign vectors.

1. **Decomposition.** 240 = 112 (D8) + 128 (spinor), the
   root-level shadow of the classical branching 248 = 120 + 128.
   The orthogonal complement of D8 in E8 is empty: D8 spans the
   whole space. Explicit D8 simples are in the certificate.
   Pair censuses (scaled dots): D8 {-8:56, -4:1344, 0:3472, 4:1344};
   spinor {-8:64, -4:1792, 0:4480, 4:1792};
   cross {-4:3584, 0:7168, 4:3584}. Every spinor root sees D8 dots
   28/56/28 at -4/0/4; every D8 root sees spinor dots 32/64/32.

2. **Spinor censuses.** Ordered spinor differences: 3,153 distinct,
   multiplicities {128:1, 32:112, 8:1120, 2:1792, 1:128}; the
   multiplicity-32 differences are exactly the 112 D8 roots.
   Unordered spinor sums: 3,025 distinct, multiplicities
   {64:1, 16:112, 4:1120, 1:1792}; the multiplicity-16 sums are
   exactly the D8 roots. The D8 roots orthogonal to a spinor root
   number 56 and form only 64 distinct sets as the spinor root
   varies over all 128.

3. **Global census.** Ordered D8 simple chains in E8 number exactly
   1,393,459,200, with 5,806,080 starting at each root. The
   canonical D8 has 10,321,920 ordered bases. The Weyl orbit of the
   canonical 112-root set has exactly 135 members; since
   135 x 10,321,920 = 1,393,459,200, these are ALL D8 subsystems of
   E8, the action is transitive, and each root lies in exactly 63
   subsystems — with no imported conjugacy lemma. Root co-incidence
   depends only on the scaled dot: 63 at -8, 27 at -4 and at 4,
   31 at 0.

4. **Pair intersections.** Two distinct D8 subsystems intersect in
   exactly one of two ways: an A7 (56 roots) for 4,320 unordered
   pairs, or a D4xD4 (48 roots, two mutually orthogonal 24-root
   components) for 4,725 pairs. No other size or type occurs.
   Against a fixed subsystem the distribution is itself once,
   64 A7 partners, and 70 D4xD4 partners. Types are certified by
   component structure, exact rank (7 resp. 4+4), and pair censuses,
   never by cardinality alone; intersections are root subsystems
   because each factor is reflection-closed.
   Triple intersections over all 400,995 triples:
   {48:1575, 32:40320, 24:302400, 16:56700}.

5. **Association scheme.** The 135 subsystems with relations
   I / A7-intersection / D4xD4-intersection form a symmetric
   association scheme of rank 3 (2-class in the Bannai-Ito
   convention), valencies (1, 64, 70), intersection matrices
   P0 = diag(1,64,70),
   P1 = [[0,1,0],[1,28,35],[0,35,35]],
   P2 = [[0,0,1],[0,32,32],[1,32,37]],
   constant on all 18,225 ordered pairs. The A7-intersection graph
   is strongly regular with parameters SRG(135,64,28,32),
   eigenvalues 64, 4, -8 with multiplicities 1, 84, 50; the
   eigenmatrix is [[1,64,70],[1,4,-5],[1,-8,7]]. Both relation
   graphs are connected, so the scheme is primitive. The relations
   are exactly the Weyl pair-orbits (sizes 135, 8,640, 9,450), so
   the scheme is Schurian.

## Proof

The certificate contains explicit simples, the canonical root and
spinor lists, all censuses, all 135 subsystems with a simple system
for each, the pair/triple distributions, the scheme data, and a
SHA-256 hash of the sorted subsystem list. `generate_certificate.py`
derives every field by exact integer arithmetic (memoised mask DP
for chains, E8 simple-reflection orbit BFS, bitmask pair counting)
and asserts each preregistered bar. `verify_independent.py` shares
no code with the generator: roots come from the lattice definition
by bounded enumeration, the orbit from all 240 root-reflection
permutations on bitmasks, the chain count from bottom-up state
aggregation, canonical bases from brute recursion, and ranks from
exact Fraction elimination. It passes 37/37 checks.
`test_adversarial.py` corrupts the certificate 24 ways; all are
rejected mathematically, positive control accepted (25/25). The
verifier never reads the manifest, so rejection is never by hash.

Completeness (statement 3) is the chain argument: every D8
subsystem has ordered simple bases, each an ordered D8 chain in
E8, and distinct subsystems have disjoint basis sets; the 135
listed subsystems already account for every chain, so no other
D8 subsystem exists.

## Scope

This is exact finite mathematics about E8 root subsystems. It does
not by itself establish any physical claim of Crystal Prism Quantum
Relativity, and the classical D8/spinor branching is prior art,
credited plainly. Candidate-new only as an assembled, machine-verified census package and in the spinor-recovery/triple-census formulations; the count 135, the scheme and SRG(135,64,28,32) are known. The package comprises spinor
difference/sum censuses recovering D8, the chain/orbit global count
with no imported lemma, the two-type pair-intersection
classification with triple census, and the rank-3 scheme /
SRG(135,64,28,32) tables. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. Ledger
untouched; parent grades.
