# Proof

Invariance: w in W(E8) preserves inner products, intersections, Venn
regions, component patterns/types, adjacency counts, degree vectors, and
color energies, and carries the color classes of (a,d,e,x) to those of
w(a,d,e,x) with roles fixed. Hence every profile block, the complete
profile, and the minimal key are W-invariant; representative independence
follows.

Completeness: by H3 every admissible quadruple lies in exactly one of
the 4,453 extension orbits over its parent triple orbit; orbit sizes sum
to the fourth-family size in all 66 censuses (independently reverified).

Uniqueness: the certificate computes the complete profile and minimal
key for a representative of every one of the 4,453 orbits and finds
4,453 distinct complete profiles and 4,453 distinct minimal keys,
globally across parents and families. By invariance every quadruple in
an orbit shares its representative's profile/key, so equal profiles or
equal keys force the same orbit. The converse is invariance.

Parent-extension compatibility: parent signature/type/bit are computed
from (a,d,e) and identify the parent orbit by H2; the table row for the
minimal key records parent and family, and exhaustive representative
checking plus the engine's runtime agreement check certify consistency.
Cross-parent test: representatives from all 22 parents x 3 families,
and Weyl transforms thereof, reconstruct with no parent label supplied
(adversarial suite 17/17).

Ablation: exhaustive recount over all 4,453 representatives (independent
verifier recounts from block hashes). Necessity witnesses are preserved:
degree_sequence removal and adjacency alone collide exactly on orbits
3064/3066; color_energy_nox entry 6 removal collides on 4166/4168.
Minimality scope: fewest/smallest among tested principled blocks by
average canonical-JSON bytes; entry subsets are reported as ablation
findings, not adopted as the canonical key, because cherry-picked entry
sets are not a principled invariant system. No global minimality or
information-optimality claim is made.
