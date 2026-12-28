# Crew 6051 preregistration — A2xA2 census theorem

Frozen before certificate generation. Disclosure: exploratory scratch
arithmetic preceded these bars (same honesty convention as Crews
6035/6040/6042/6045/6048); the bars below are what the
certificate/verifier package must pass.

Setting: E8 roots x2-scaled (norm^2=8, unscaled dot = scaled/4).
Canonical mutually orthogonal A2 quadruple, read as
(A2xA2) x (A2xA2), with simples
F0: (-2,-2,0,0,0,0,0,0), (0,2,-2,0,0,0,0,0)
F1: (0,0,0,-2,0,2,0,0), (0,0,0,0,2,-2,0,0)
F2: (-1,1,1,-1,-1,-1,-1,-1), (0,0,0,0,0,0,2,2)
F3: (-1,1,1,1,1,1,-1,1), (0,0,0,0,0,0,2,-2)
Each factor's roots are {+-a, +-b, +-(a+b)}. For a mixed root, its
projection onto a factor span has Dynkin labels (dot(p,a)/4,
dot(p,b)/4); type + means labels in {(1,0),(-1,1),(0,-1)} (the 3),
type - the negatives (the 3bar), type 0 means projection zero.
Swapping a factor's simple order swaps + and - in that coordinate;
the recorded simples fix the convention.

Bars:
B1. Decomposition 240 = 6+6+6+6 (four A2 factors, pairwise
    orthogonal spans) + 216 mixed. The left A2xA2 pair (F0,F1,
    12 roots) and right pair (F2,F3, 12 roots) are exact orthogonal
    complements of each other. Mixed roots split by projection
    norm^2 to the left span vs right span as (16/3, 8/3) x108 and
    (8/3, 16/3) x108. Dimension shadow of the classical branching
    248 = 4x8 + 8x27.
B2. Sectors: mixed roots fall into exactly 8 sectors of 27, with
    type patterns +++0, ---0, +0--, -0++, +-0+, -+0-, 0+-+, 0-+-.
    Each sector projects bijectively onto the 3x3x3 weight triples
    of its three nonzero factors; each nonzero projection has
    norm^2 8/3 scaled, the zero factor contributes 0, and the four
    projections sum exactly to the root.
B3. Weight triangles: per factor, the 3 weights and the 3bar
    weights each have norm^2 8/3, pair dots {-4/3: 3}; ordered
    differences are 7 distinct (zero x3, the 6 A2 roots x1 each);
    the 3 pairwise sums are exactly the negatives of the weights
    (sums of 3-weights are the 3bar weights and vice versa).
B4. Sector pair censuses: internal pair dots of each 27-sector
    {-4:108, 0:162, 4:81}; cross dots for the 4 conjugate sector
    pairs {-8:27, -4:162, 0:324, 4:216}; cross dots for the other
    24 sector pairs {-4:162, 0:405, 4:162}.
B5. Incidence/complements: per factor, factor-root vs mixed-root
    dots {-4:324, 0:648, 4:324}. Roots orthogonal to one factor
    number exactly 72 (the other three factors' 18 roots plus the
    54 mixed roots in the two sectors with 0 at that factor), the
    E6 complement shadow. Roots orthogonal to a left/right pair
    number exactly 12, the complementary pair.
B6. Global A2 census: ordered A2 simple chains (a,b), dot(a,b)=-4,
    number exactly 13,440; canonical A2 ordered bases exactly 12;
    hence 1,120 A2 subsystems, 28 through each root.
B7. Global A2xA2 census: each A2 has exactly 120 orthogonal A2
    partners; unordered orthogonal pairs exactly 67,200, giving
    67,200 distinct A2xA2 root sets (unique factor decomposition).
    The orthogonal complement of every orthogonal pair is exactly
    12 roots forming an A2xA2. Mutually orthogonal A2 quadruples
    number exactly 11,200; 40 through each A2, exactly 1 completion
    of each orthogonal pair, 1,120 through each root.
B8. Package: certificate regenerates byte-identically, manifest
    OK, independent verifier (lattice-definition roots, witnesses
    from certificate, global census by a different route, no shared
    code) all PASS, adversarial suite rejects corruptions
    mathematically.
