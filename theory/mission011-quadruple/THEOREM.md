# Mission 011 theorem: A Minimal Complete Invariant System for Admissible
# E8 Quadruples (scoped relative to tested components)

Hypotheses: H1 family completeness 960/135/1120. H2 Missions 006-009:
22 triple orbits, signature+type+bit reconstruction. H3 Mission 010:
4,453 extension orbits (1,761 A / 488 D / 2,204 E), stabilizer/orbit
correspondence.

Theorem. Under H1-H3, for admissible ordered quadruples (a,d,e,x):
1. Invariance: Weyl-equivalent quadruples have identical complete
   profiles and identical minimal keys color_energy_nox. The profile is
   independent of representative selection.
2. Global uniqueness: equal complete profiles imply the same W(E8)
   orbit. Stronger: equal minimal keys alone imply the same orbit; the
   key takes 4,453 distinct values across all 22 parents and 3 fourth
   families, so no cross-parent or cross-family confusion is possible.
3. Parent-extension compatibility: the engine computes the parent
   Mission 009 profile itself (no parent label supplied), and the
   minimal-key table row always agrees with the computed parent orbit
   and fourth family. Every admissible quadruple reconstructs to exactly
   one of the 4,453 extension orbits.
4. Ablation/minimality (scoped): within the complete profile, removing
   degree_sequence creates exactly one collision class (orbits 3064/3066,
   parent 11, fourth E6); removing any other single block creates none,
   because degree_sequence alone is already globally sufficient.
   Single sufficient blocks: degree_sequence, degseq_no_color,
   degseq_plus, degseq_minus, color_energy (16 entries), and
   color_energy_nox (8 entries, average 42.2 canonical-JSON bytes), the
   smallest sufficient principled block tested. Adjacency alone leaves
   exactly the sole collision; color_energy_x alone leaves 98 collision
   classes. Entry ablation: no 3 color-energy entries suffice; 14
   four-entry subsets of the 16 do (2 inside the nox half). Minimality is
   relative to the tested architecture and measure only; it does not
   prove a globally minimal encoding or information optimality.
5. Reconstruction identifies the W(E8) orbit of the ordered quadruple,
   not the original quadruple; ambiguity is the orbit size.
