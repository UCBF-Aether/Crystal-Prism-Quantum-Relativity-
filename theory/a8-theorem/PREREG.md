# Crew 6065 Preregistration — A8 census theorem in E8 (2026-12-27)

Target: the strongest exact E8 subsystem census not yet done in this
programme. Done already: A2/E6 (BERPC), D5/27-lines, A4, D4 triality,
A2xA2, A1xE7, A5, the E6-centralizer association scheme, and D8.
Chosen: the maximal A8 subsystem (72 roots) with its 168-root
complement sector, the root-level shadow of the classical branching
248 = 80 + 84 + 84bar.

Disclosure: a short exploratory scratch computation preceded this
preregistration and suggested 960 subsystems in the Weyl orbit, pair
intersections of sizes 36, 24, and 18 only, and a rank-4 association
scheme. Those numbers are hypotheses here, not results; the
certificate generator must re-derive every one from exact arithmetic
and assert each bar, and the independent verifier must share no code
with the generator.

Roots are x2-scaled (norm^2 = 8; unscaled inner product = scaled/4).
No floating point, no sampling. Classical A8 branching theory is
credited; novelty of the assembled census package is conditional
(absence in searched sources is not proof of being first). No physics
claim. Ledger untouched; parent grades.

Bars:
B1. Canonical decomposition 240 = 72 (A8) + 168 (complement),
    explicit A8 simples with A8 Gram, complement split by the A8
    reflection action into two sectors, antipode swapping them,
    orthogonal complement of A8 empty.
B2. Complement census: pair dots within and across sectors, per-root
    cross dots, ordered differences of complement roots recover the
    A8 roots with constant multiplicity.
B3. Global census: ordered A8 simple chains in E8 counted exactly
    by state aggregation; ordered bases inside the canonical A8
    counted exactly; Weyl orbit of the canonical 72-set enumerated;
    orbit size x bases = chains, so the orbit is ALL A8 subsystems
    with no imported conjugacy lemma; root incidence constant.
B4. Pair intersections: against a fixed subsystem and over all
    unordered pairs, sizes exact; type from component sizes + rank
    of representatives, transported to all pairs by the pair-orbit
    result in B5 (never size alone); distinct intersection sets
    counted.
B5. Association scheme: relations by intersection type form a
    symmetric association scheme; each relation is a single Weyl
    pair-orbit (Schurian, proved by orbit BFS under E8 simple
    reflections); intersection matrices from representatives;
    valencies, eigenmatrix, multiplicities exact and verified
    against the Bose-Mesner algebra equations; relation graphs
    connected (primitive).
B6. Certificate regenerates byte-identically; manifest SHA-256.
B7. Independent verifier (lattice-enumerated roots, different chain
    count route, pair-orbit union-find) passes every check.
B8. Adversarial suite: positive control accepted, every corruption
    rejected mathematically (verifier never reads the manifest).
