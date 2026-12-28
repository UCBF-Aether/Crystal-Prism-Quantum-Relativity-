# A2xA2 Census Theorem (Crew 6051)

**Scope.** A finite exact theorem: mutually orthogonal A2 pairs
inside E8, realized in one ambient E8 as an (A2xA2) x (A2xA2)
quadruple with 240 = 6+6+6+6+216, the 216 mixed roots in 8
sectors of 27 projecting bijectively onto 3x3x3 weight triples,
weight-triangle / sector / incidence censuses, and the global
census: 1,120 A2 subsystems, 67,200 orthogonal A2xA2 pairs, every
pair completing uniquely to one of 11,200 mutually orthogonal A2
quadruples. Certificate + independent verifier + adversarial suite
included. No physics claim. A2 / SU(3) trinification-style
branching theory is classical and credited; novelty of the
assembled census package is conditional (absence in searched
sources is not proof of first).

## Setting
240 E8 roots, x2 integer coordinates (norm^2 = 8; unscaled inner
product = scaled/4). Canonical mutually orthogonal A2 quadruple
with simples
F0: (-2,-2,0,0,0,0,0,0), (0,2,-2,0,0,0,0,0);
F1: (0,0,0,-2,0,2,0,0), (0,0,0,0,2,-2,0,0);
F2: (-1,1,1,-1,-1,-1,-1,-1), (0,0,0,0,0,0,2,2);
F3: (-1,1,1,1,1,1,-1,1), (0,0,0,0,0,0,2,-2).
Each factor's roots are {+-a, +-b, +-(a+b)}. A mixed root's
projection onto a factor span has Dynkin labels (dot(p,a)/4,
dot(p,b)/4); type + is the 3 (labels (1,0), (-1,1), (0,-1)), type
- is the 3bar, type 0 is zero projection. Swapping a factor's
simple order swaps + and - in that coordinate; the recorded
simples fix the convention, and the sector counts are invariant.

## Theorem
**T1 (decomposition).** 240 = 6+6+6+6 (four pairwise orthogonal
A2 factors) + 216 mixed. The left A2xA2 pair (F0,F1) and the
right pair (F2,F3), 12 roots each, are exact orthogonal
complements of each other. Mixed roots split by projection
norm^2 to the left span versus the right span as (16/3, 8/3)
x108 and (8/3, 16/3) x108. This is the root-level shadow of the
classical branching 248 = 4x8 + 8x27.

**T2 (sectors).** The mixed roots fall into exactly 8 sectors of
27, with type patterns +++0, ---0, +0--, -0++, +-0+, -+0-, 0+-+,
0-+-, forming 4 conjugate pairs. Each sector projects bijectively
onto the 3x3x3 weight triples of its three nonzero factors; each
nonzero projection has norm^2 8/3 scaled, the zero factor
contributes 0, and the four projections sum exactly to the root.

**T3 (weight triangles).** Per factor, the 3 weights and the 3bar
weights each have norm^2 8/3 and pair dots {-4/3: 3}. Ordered
differences are 7 distinct: zero three times and the 6 A2 roots
once each, so each weight triangle remembers the whole A2 root
system. The 3 pairwise sums are exactly the negatives of the
weights: sums of 3-weights are the 3bar weights and vice versa.

**T4 (sector censuses).** Internal pair dots of each 27-sector:
{-4:108, 0:162, 4:81}. Cross dots for the 4 conjugate sector
pairs: {-8:27, -4:162, 0:324, 4:216} (the -8 pairs are the 27
antipodal root pairs). Cross dots for the other 24 sector pairs:
{-4:162, 0:405, 4:162}. All eight sectors are census-identical.

**T5 (incidence and complements).** Per factor, factor-root versus
mixed-root dots are {-4:324, 0:648, 4:324}. Roots orthogonal to
one factor number exactly 72: the other three factors' 18 roots
plus the 54 mixed roots in the two sectors with 0 at that factor
(the E6 complement shadow, 72 = 18+54). Roots orthogonal to a
left or right A2xA2 pair number exactly 12, the complementary
pair.

**T6 (global A2 census).** Ordered A2 simple chains (a,b) with
dot(a,b) = -4 inside E8 number exactly 13,440. A canonical A2 has
exactly 12 ordered bases. Hence E8 has exactly 1,120 A2
subsystems, 28 through each root.

**T7 (global A2xA2 census).** Each A2 has exactly 120 orthogonal
A2 partners, so unordered orthogonal pairs number exactly 67,200,
giving 67,200 distinct A2xA2 root sets with unique factor
decomposition. The orthogonal complement of every orthogonal pair
is exactly 12 roots forming an A2xA2. Mutually orthogonal A2
quadruples number exactly 11,200: 40 through each A2, exactly 1
completion of each orthogonal pair (an A2xA2 pair determines its
complementary pair and its quadruple uniquely), and 1,120 through
each root.

## Verification
Preregistration frozen first (sha256 bd663764..., exploratory
scratch disclosed). Certificate 44,535 bytes, regeneration
byte-identical, manifest OK. Independent verifier shares no code:
roots re-derived by bounded enumeration from the lattice
definition, witnesses from the certificate, projections by generic
Gaussian elimination, A2 subsystems by bounded reflection closure,
quadruples counted through unique pair completion: 25/25 PASS.
Adversarial suite 24/24: positive control accepted, 23
corruptions rejected mathematically. Python 3 stdlib only.

## Honest scope
- Classical A2 / SU(3) branching and subsystem theory credited;
  novelty of the assembled census package conditional.
- The +/- pattern list depends on the recorded simple-order
  convention per factor; swapping a factor's simples swaps + and
  - in that coordinate. Sector sizes, censuses and global counts
  are convention-invariant.
- No physics claim. Crystal Prism interpretation must earn its
  seat through scoring, action consistency and falsification;
  this theorem stands before that argument and after it.
