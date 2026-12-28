# A1xE7 Global Census Theorem (Crew 6054)

**Scope.** A finite exact theorem: every A1xE7 decomposition of E8,
counted and cross-examined — how many there are, how any two of
them intersect, how roots are distributed among them, how any three
intersect, and the unique-completion phenomenon for the 72-root
intersections. Certificate + independent verifier + adversarial
suite included. No physics claim. A1xE7 maximal subsystems of E8
are classical and credited; novelty of the assembled census package
is conditional (absence in searched sources is not proof of first).
Crew 6040 certified the inside of one decomposition (the 56
weights); this theorem is about the whole family of 120.

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8 scaled; unscaled
inner product = scaled/4). For an antipodal pair {+-u} write
B(u) = {roots orthogonal to u}. Root-system type names below
(D6, E6, D5, A5, A1+D4) use the classical simply-laced
classification applied to the certified root count, rank bound, and
component structure; the certificate itself proves the counts and
components.

## Theorem
**T1 (the family).** There are exactly 120 blocks B(u), pairwise
distinct, each 126 connected roots (an E7). The roots orthogonal
to a whole block are exactly its defining pair {+-u}, so antipodal
A1 pairs and E7 blocks are in bijection: 120 A1xE7 decompositions.
Outside a block sit its own pair (dots +-8) and 112 mixed roots
(56 at dot +4, 56 at dot -4). That these exhaust the E7 subsystems
of E8 imports the classical maximal-subsystem classification as a
named lemma.

**T2 (one orbit).** Root reflections (the Weyl group) act
transitively on the 120 blocks: the orbit of any one block is all
120. No decomposition is privileged.

**T3 (pairs).** Of the 7,140 block pairs, 3,780 have defining
roots orthogonal (|<u,v>| = 0) and intersect in exactly 60
connected roots (D6); 3,360 have |<u,v>| = 4 and intersect in
exactly 72 connected roots (E6). Every block has 63 partners of
the first kind and 56 of the second. The inner product of the
defining roots decides the intersection completely.

**T4 (incidence design).** Each of the 240 roots lies in exactly
63 of the 120 blocks. Two roots lie together in a number of blocks
depending only on their inner product: 63 if antipodal, 36 if dot
+-4, 30 if orthogonal. (Consistency: 120 x 126 = 240 x 63.)

**T5 (triples).** Of the 280,840 block triples, intersections have
size 26 in 37,800 cases (components 1+1+24: an A1 beside a D4),
30 in 120,960 (connected, A5), 40 in 120,960 (connected, D5), and
72 in 1,120 (connected, E6). By sorted |dots| of the defining
roots: (0,0,0) always gives 26; (0,0,4) always 30; (0,4,4) always
40; (4,4,4) splits 30,240 giving 40 and 1,120 giving 72.

**T6 (unique completion).** Whenever |<u,v>| = 4, the vector
w = u - sign(<u,v>) v is again a root, and its block B(w) contains
the whole 72-root intersection B(u) cap B(v). It is the unique
third block with that property: the 1,120 size-72 triples are
exactly these completions, and each of the 3,360 dot-4 pairs lies
in exactly one of them. Three E7s can share an E6, and when two of
them do, the third is forced.

## Verification
Preregistration frozen first (sha256 4c114e53..., exploratory
scratch disclosed in it), 7/7 bars pass. Certificate 238,807 bytes
(sha256 9e291b1b...), regeneration byte-identical, manifest OK.
Independent verifier shares no code: roots re-derived from the E8
lattice definition by bounded enumeration, every field recomputed
from the certificate witnesses — 21/21 PASS. Adversarial 22/22:
positive control accepted; dropped/duplicated/altered roots,
representatives, block members, swapped blocks, fake censuses and
fake completions all rejected mathematically.

## Non-claims
No physics claim. 120 is a count of decompositions, not a derived
constant of nature. Ledger untouched; parent grades.
