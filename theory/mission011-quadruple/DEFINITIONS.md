# Definitions

Admissible ordered quadruple: (a,d,e,x) with a in the 960 A8 subsystems,
d in the 135 D8 subsystems, e in the 1,120 E6 centralizers (roots
orthogonal to an A2 subsystem; bare E6 is not maximal-rank maximal), and
x in the fourth family A (960), D (135), or E (1,120). Roles are explicit:
same-type subsystems in different roles are never permuted. Canonical
encoding: sorted root indices under the fixed 240-root ordering.

Root colors: each root r has color b in 0..15, bits = membership in
(a,d,e,x). Plus-degree vector of r: 16 counts of roots s with inner
product +1 with r, by color of s. Color energy E_b = sum over roots r of
color b of the squared norm of the plus-degree vector. Minimal key:
color_energy_nox = (E_0,...,E_7), the colors outside x.

Complete profile: parent signature/type/bit (Mission 009), fourth family,
P0 intersections/pair/triple/quad patterns and types, P1 Venn regions,
P2 16-class adjacency counts, P3 colored degree sequence.

Completeness: every admissible quadruple lies in one of the 4,453
extension orbits (Mission 010 census, sizes summing to family sizes).
Uniqueness: equal complete profiles (indeed equal minimal keys) imply the
same W(E8) orbit. Minimality: scoped relative to the tested component
architecture and stated measure (average canonical-JSON bytes); ablation
necessity does not prove a globally minimal encoding or information
optimality over all conceivable invariants.
