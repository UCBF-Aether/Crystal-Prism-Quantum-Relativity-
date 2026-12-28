# BERPC-1.0 — Claims Register (audit, 2026-12-27)

Scope: every quantitative claim the flagship BERPC census makes, what
evidence currently backs it, and its status against the five publication
gates (exactness, completeness, uniqueness, independence, adversarial).
Evidence base audited: `theory/falsification-packet/exact/` (the public
exact scripts) and `theory/falsification-packet/REPRODUCE.md`.
All scripts were re-run for this audit; see REPRODUCTION.md.
No physical (Crystal Prism) claim is registered here — mathematics only.

## Claim table

| # | Claim | Evidence in current package | Status |
|---|-------|------------------------------|--------|
| C1 | E8 root system has 240 roots, all norm² 2 | Constructed explicitly (112 integer + 128 half-integral, even minus-sign parity), asserted `len == len(set) == 240`, scaled Gram diagonal 8 (= 4·2) in `exact_common.py` / `exact_verify.py` | CERTIFIED (computation) |
| C2 | Golden-ratio projection π(x) = (x_k + φx_{k+4})/√(2+φ), k=1..3, sends 240 roots to 136 distinct nonzero positions; + origin = 137 | Exact Q(φ) keys (`exact_common.proj_key`) and independent Q(√5) keys (`exact_verify.pkey`); both give 137 incl. adjoined origin | CERTIFIED, with convention note L3 |
| C3 | 12 shells (11 nonzero + origin shell in the count as coded: 12 distinct r² values among roots), shell root-counts [4,16,6,24,48,12,24,48,24,16,12,6] | Exact r² keys in Q(φ)/Q(√5), exact sign ordering, asserted in verifier | CERTIFIED; wording gap L4 |
| C4 | 1,120 A2 embeddings (root subsystems) in E8 | Exhaustive pair scan: all root pairs with scaled Gram −4 (dot −1), deduplicated as 6-root sets; count asserted = 1120 in verifier | CERTIFIED for root subsystems; definition gap L1 |
| C5 | For every A2, roots orthogonal to it number exactly 72 (the E6 centralizer roots) | Asserted per embedding in both `exact_e6.py` and verifier | CERTIFIED |
| C6 | Branching census 3:81, anti-3:81, adjoint:6, singlets:72 (sum 240) | **Not computed by any audited script.** Stated in falsification-packet README only. 72 (C5) and 6 (the A2 roots themselves) are certified; the 81/81 split of the remaining 162 roots is not | GAP — see G1 |
| C7 | 45 distinct E6 signatures (shell-occupancy + projected-position count) over the 1,120 A2; position distribution {35:80, 51:512, 64:120, 72:408}; minimum 35, attained 80 times; representative occupancy (4,4,0,0,12,0,24,12,0,4,12,0) occurs 4 times | Computed and asserted in verifier | CERTIFIED (computation) |
| C8 | Inside one fixed E6 centralizer, 27 D5 root subsystems; position distribution {17:6, 19:1, 27:16, 34:4}; 8 signatures with counts [1,2,2,3,3,4,6,6] | Seed D5 from exact backtrack on Dynkin adjacency, then BFS under E6 root reflections; asserted in verifier | CERTIFIED conditional on completeness argument L2 |
| C9 | Unique 19-position D5, occupancy (4,0,0,0,0,0,24,0,0,0,12,0), signature count 1 | Same computation as C8 | CERTIFIED within C8's scope; uniqueness scope gap L2 |
| C10 | Shell stabilizer order = 192 | Exact backtrack over images of a fixed 8-root basis (same shell + same Gram), full 240-root leaf check with exact rational coordinates; two recursion orders agree | CERTIFIED; group definition must be stated (L5) |
| C11 | Novelty / priority of the census | No prior-art search artefact in the audited package. Classical E8→H4 icosahedral/quasicrystal geometry is established literature (Moody–Patera; Dechant); π here is the distinct coordinate-pair golden-ratio projection (octahedral symmetry) | NOT ESTABLISHED — do not claim |
| C12 | Any physical interpretation (particles, lattice, constants) | None in the exact package | OUT OF SCOPE for BERPC-1.0 mathematics |

## Five-gate verdicts

1. **Exactness — PASS.** Integer roots scaled ×2, `Fraction` arithmetic in
   Q(φ) and independently Q(√5), exact sign test for shell ordering.
   No floats, no RNG, no tolerances in any audited script (grep-verified).
2. **Completeness — PARTIAL.** A2 scan is exhaustive over root pairs
   (C4). D5 census is a Weyl-orbit BFS from one seed inside one E6 —
   completeness rests on transitivity of W(E6) on D5 subsystems, which is
   true standard theory but is neither proved nor cited in the package (L2).
   Stabilizer backtrack is exhaustive over basis images given the stated
   constraints (C10).
3. **Uniqueness — PARTIAL.** C9 uniqueness is exact *inside the 27 D5 of
   one fixed E6 centralizer, under the signature as defined*. The package
   does not yet define the equivalence relation in prose, nor address D5
   subsystems of E8 outside that E6 (L2).
4. **Independence — PARTIAL.** `exact_verify.py` imports nothing from
   `exact_common.py`, reverses root construction order, uses Q(√5) keys
   instead of Q(φ), reversed D5 seed search, natural-order stabilizer
   recursion, generic linear solve instead of precomputed inverse.
   But it is the same author and the same enumeration strategy
   (pair scan / Weyl BFS / Gram backtrack) — it re-derives, it does not
   check an independently supplied certificate. No certificate files
   (JSON/manifest) exist yet for a verifier to check.
5. **Adversarial — NOT YET IN PACKAGE.** No negative controls shipped.
   Audit-side spot check (not shipped): corrupting the expected counts
   1120→1121 and 192→191 in a copy of the verifier makes it fail with
   AssertionError, exit 1 — the asserts bite, but corrupted-*certificate*
   rejection cannot be tested until certificates exist.

## Gaps to close before BERPC-1.0 publication

- **G1 (blocking):** Certify C6. Add an exact script/verifier section that,
  per A2 (or per orbit representative with completeness argument), splits
  the 240 roots into 72 singlets + 6 adjoint + 81 + 81 by an explicit
  exact criterion (e.g. pairing/weight of roots against the A2), or
  downgrade C6 in all prose to "standard branching, not part of the
  certified census."
- **G2 (blocking):** Definitions document: "A2 embedding" = A2 root
  subsystem (6 roots), not abstract Lie-algebra embedding up to conjugacy;
  D5 census scope = inside a fixed E6 centralizer; stabilizer group
  definition; projection convention (dropped coordinate pair).
- **G3:** Completeness prose: cite or prove W(E6) transitivity step for
  C8/C9, or replace BFS with an exhaustive D5 subsystem scan.
- **G4:** Certificates + manifest (orbit representatives, signatures,
  hashes) so the verifier checks supplied witnesses, not only re-runs
  the generator's strategy.
- **G5:** Ship negative controls: corrupted certificate/count/signature
  inputs that the verifier must reject, with expected failure output.
- **G6:** Prior-art statement crediting classical E8→H4 icosahedral
  literature, distinguishing π as the coordinate-pair golden-ratio
  projection (octahedral symmetry), and
  scoping any novelty claim to the exact census as defined; no
  "first/never" wording without a documented search.
