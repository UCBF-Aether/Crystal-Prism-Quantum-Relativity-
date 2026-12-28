# Crew 6064 Preregistration — D8 census theorem in E8 (2026-12-27)

Target: the strongest exact E8 subsystem census not yet done in this
programme. Done already: A2/E6 (BERPC), D5/27-lines, A4, D4 triality,
A2xA2, A1xE7, A5, and the E6-centralizer association scheme. Chosen:
the maximal D8 subsystem (112 roots) with its 128-root spinor sector,
the root-level shadow of the classical branching 248 = 120 + 128.

Disclosure: a short exploratory scratch computation preceded this
preregistration and suggested 135 subsystems, pair intersections of
sizes 56 and 48 only, and a rank-3 association scheme. Those numbers
are hypotheses here, not results; the certificate generator must
re-derive every one from exact arithmetic and assert each bar, and
the independent verifier must share no code with the generator.

Roots are x2-scaled (norm^2 = 8; unscaled inner product = scaled/4).
No floating point, no sampling. Classical D8/spinor branching theory
is credited; novelty of the assembled census package is conditional
(absence in searched sources is not proof of being first). No physics
claim. Ledger untouched; parent grades.

Bars:
B1. Canonical decomposition 240 = 112 (D8) + 128 (spinor), explicit
    D8 simples with D8 Gram, spinor = even-parity sign vectors,
    orthogonal complement of D8 empty.
B2. Spinor census: pair dots, per-root cross dots both ways,
    ordered-difference and unordered-sum censuses exact; differences
    recover D8 roots with constant multiplicity.
B3. Global census: ordered D8 simple chains counted exactly;
    canonical ordered bases counted exactly; Weyl orbit of the
    canonical 112-set enumerated; orbit size x bases = chains, so
    the orbit is ALL D8 subsystems with no imported conjugacy lemma;
    root incidence constant.
B4. Pair intersections: against a fixed subsystem and over all
    unordered pairs, sizes and typed components exact (type from
    component sizes + rank + subsystem closure, never size alone).
B5. Association scheme: relations by intersection type form a
    symmetric association scheme; intersection matrices constant on
    every ordered pair; valencies, eigenmatrix, multiplicities
    exact; both relation graphs connected (primitive); relations
    are single Weyl pair-orbits (Schurian).
B6. Certificate regenerates byte-identically; manifest SHA-256.
B7. Independent verifier (lattice roots, E8 simple reflections,
    different chain-count route) passes every check.
B8. Adversarial suite: positive control accepted, every corruption
    rejected mathematically (verifier never reads the manifest).
