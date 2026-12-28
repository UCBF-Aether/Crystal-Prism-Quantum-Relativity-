# A5 Census Theorem (Crew 6057)

Exact finite theorem inside E8, with certificate, independent
verifier, and adversarial suite. Roots are x2-scaled (norm^2 = 8;
unscaled inner product = scaled/4). Classical A5 x A2 x A1
branching theory is credited; novelty of the assembled census
package is conditional (absence in searched sources is not proof
of being first). No physics claim is made.

## Statement

Let A5 be the subsystem on Bourbaki nodes {4,5,6,7,8}.

1. **Decomposition.** 240 = 30 (A5) + 6 (A2) + 2 (A1) + 202 mixed.
   The 8 roots orthogonal to the A5 are exactly an A2 plus an A1,
   with explicit simples in the certificate, and the three factor
   spans are pairwise orthogonal.

2. **Sectors.** The 202 mixed roots split by projection norm^2
   triple (A5, A2, A1) into
   (10/3, 8/3, 2) x72, (16/3, 8/3, 0) x90, (6, 0, 2) x40,
   each triple summing to 8. Their A5 projections are 12 / 30 / 20
   distinct weights with fibers 6 / 3 / 2, and joint
   (A5, A2, A1) Dynkin labels are a bijection on each sector.
   Chirality is locked: the 72 sector is
   (6,3,2) + (6bar,3bar,2), the 90 sector is
   (15,3bar,1) + (15bar,3,1), and the 40 sector is (20,1,2) —
   the root-level shadow of the classical branching
   248 = (35,1,1)+(1,8,1)+(1,1,3)+(6,3,2)+(6bar,3bar,2)
         +(15,3bar,1)+(15bar,3,1)+(20,1,2).

3. **Weight censuses.** Per sector (12/30/20 weights), pair dots,
   ordered-difference and unordered-sum censuses are exact in the
   certificate: difference and sum distinct counts are
   73 / 301 / 141 in each sector, with the multiplicity profiles
   recorded there.

4. **Sector censuses.** Internal, cross-sector, A5-vs-sector and
   complement-vs-sector pair-dot censuses are exact in the
   certificate (e.g. internal zero counts 1224 / 1980 / 360).

5. **Global census.** Ordered A5 simple chains in E8 number
   exactly 58,060,800, with 241,920 starting at each root. The
   canonical A5 has 1,440 ordered bases, 48 from each of its
   roots. The Weyl orbit of the canonical 30-root set has exactly
   40,320 members; since 40,320 x 1,440 = 58,060,800, these are
   ALL A5 subsystems of E8, the action is transitive, each root
   lies in exactly 5,040 subsystems, and each subsystem's
   orthogonal complement is an A2+A1, giving exactly 40,320
   A5xA2xA1 decompositions — with no imported conjugacy lemma.

6. **Pair intersections.** Against any fixed subsystem, the
   40,320 subsystems intersect it in sizes
   {0:2400, 2:17280, 4:9450, 6:7650, 8:2520, 12:920, 14:45,
    20:54, 30:1} and no other size. Types: empty, A1, A1xA1,
   then size 6 splits as A2 x7,560 + 3A1 x90, size 8 is A2+A1,
   size 12 splits as A3 x870 + A2xA2 x50, size 14 is A3+A1,
   size 20 is A4, size 30 is the subsystem itself.

## Proof

The certificate contains explicit simples, root lists, sector
roots with joint labels, weights and fibers, all censuses, the
global counts, and a SHA-256 hash of the sorted Weyl orbit.
`generate_certificate.py` derives every field by exact
integer/Fraction arithmetic (inverse-Cartan projections, memoised
chain DP, reflection-permutation orbit BFS) and asserts each
preregistered bar. `verify_independent.py` shares no code with
the generator: roots come from the lattice definition by bounded
enumeration, projections from Gaussian elimination on the Gram
system, the chain count from brute recursion at one fixed root
plus reflection transitivity on roots, and the orbit from
reflection permutations derived in the verifier. It passes
31/31 checks. `test_adversarial.py` corrupts the certificate 18
ways; all are rejected mathematically, positive control accepted
(19/19).

One disclosed preregistration amendment: the first generator run
refuted the original "same census per intersection size" clause;
sizes 6 and 12 each split into two types, as stated above. The
amendment is recorded in PREREG.md before any certificate was
written.

## Scope

This is exact finite mathematics about E8 root subsystems. It
does not by itself establish any physical claim of Crystal Prism
Quantum Relativity, and the classical A5xA2xA1 maximal-subsystem
branching is prior art, credited plainly. The candidate-new layer
is the assembled, machine-verified census package: sector label
bijections with chirality locking, weight censuses, the
chain/orbit global count with no imported lemma, and the typed
pair-intersection distribution including the 3A1 and A2xA2
splits. Ledger untouched; parent grades.
