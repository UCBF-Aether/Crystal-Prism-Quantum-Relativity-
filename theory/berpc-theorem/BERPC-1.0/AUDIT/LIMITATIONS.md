# BERPC-1.0 — Limitations (audit, 2026-12-27)

What the certified census does **not** establish. Each item is a wording
constraint on the paper/README until closed.

- **L1 — "Embedding" means root subsystem.** The 1,120 count enumerates
  A2 root subsystems (6-root sets) of E8. It is not a count of abstract
  Lie-algebra embeddings up to conjugacy (a much smaller orbit count),
  and the package must say so wherever 1,120 appears.
- **L2 — D5 uniqueness scope.** "Unique 19-position D5" is certified
  inside the 27 D5 subsystems of one fixed E6 centralizer, reached by
  Weyl-orbit BFS from one seed. Completeness uses W(E6) transitivity on
  D5 subsystems (standard, but uncited in-package). D5 subsystems of E8
  outside that E6 are not censused; do not state E8-wide uniqueness.
- **L3 — Projection convention.** π uses coordinate pairs
  (1,5),(2,6),(3,7) and drops the (4,8) pair. 137 positions / 12 shells
  are exact for this convention; invariance under other dropped-pair
  choices is a separate claim needing its own certificate if stated.
- **L4 — Shell wording.** Code counts 12 distinct r² values among the
  240 roots (origin is not a root projection; it is adjoined to reach
  137 positions). Prose must keep "11 nonzero shells + origin" vs
  "12 r² values" consistent with the code, and never "137 = α⁻¹ derived":
  137 is a position count only.
- **L5 — Stabilizer definition.** 192 is the order of the group of
  orthogonal maps preserving each projected shell (as enumerated via
  basis-root images with matching shell + Gram, leaf-checked on all
  240 roots). State the group this way; do not call it "the" stabilizer
  of an unspecified object.
- **L6 — Branching 81/81 not certified.** See CLAIMS_REGISTER G1. Until
  a script certifies the split, 81/81/6/72 may be cited only as the
  standard E6×A2 branching pattern consistent with the certified 72+6,
  not as a BERPC computation result.
- **L7 — Independence is partial.** One author, one enumeration
  strategy, two implementations. Kit Cosby's independent recomputation
  (2026-12-23/24) is external corroboration but is not packaged as a
  verifier artefact; do not present the shipped verifier as third-party.
- **L8 — No novelty claim.** The classical E8→H4 icosahedral
  projection and quasicrystal constructions are established
  literature (e.g. Moody–Patera 1993; Dechant 2016). The projection
  π used here is the coordinate-pair golden-ratio projection
  (octahedral symmetry), distinct from that classical projection. Any contribution claim must be
  scoped to the exact census under the stated definitions and backed by
  a documented prior-art search.
- **L9 — No physics.** The census constrains nothing physical by itself:
  no particle spectrum, gauge dynamics, lattice existence, or constant
  derivation follows from these counts. Physical bridge claims belong in
  a separate document with their own evidence.
- **L10 — Computational certification, not formal proof.** Results are
  exact-arithmetic computations with asserted expected values. That is
  strong, reproducible evidence; it is not a machine-checked proof
  (no proof assistant), and the paper should label it as such.
