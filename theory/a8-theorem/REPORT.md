# Crew 6065 Report — A8 census theorem (2026-12-27)

Grade: **SOLVED as scoped** (exact finite theorem, 8/8 preregistered
bars pass, novelty conditional, classical A8 branching credited, no
physics claim, ledger untouched at 84 for the parent to grade).
Candidate-new only as an assembled, machine-verified census package and in the complement-recovery formulation; the count 960 and orbital scheme are known in substance. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.
Preregistration sha256
`3217dafc6e1e02e71e7b94f7f2432272a95a22b1bb9f6b12413bdab61d757046`,
with exploratory scratch disclosed in PREREG.md.

## Headline

Exactly 960 A8 subsystems in E8. Completeness without an imported
conjugacy lemma: 696,729,600 ordered A8 chains in E8 =
960 x 725,760 ordered bases per subsystem, and the Weyl orbit of the
canonical A8 already has 960 elements. Canonical split
240 = 72 + 168, complement two 84 sectors swapped by antipode
(248 = 80 + 84 + 84bar shadow), complement differences recover A8
roots at multiplicity 42. Each root in 288 subsystems; co-incidence
by dot 288/72/96/72/288. Pair intersections only A5+A2 (36 roots,
40,320 pairs), A3+A3 (24, 151,200), A2+A2+A2 (18, 268,800), typed by
components + rank; distinct intersection sets 40,320 / 151,200 /
44,800. The 960 subsystems form a primitive Schurian rank-4
association scheme, valencies (1, 84, 315, 560), pair orbits
960 / 80,640 / 302,400 / 537,600, eigenmatrix rows
(1,84,315,560), (1,24,15,-40), (1,-12,27,-16), (1,0,-9,8),
multiplicities (1, 84, 175, 700).

## Verification record

- Generator: exact integer arithmetic, all assertions pass,
  certificate 707,064 bytes, sha256
  `386ebdc6ed4febd7cd3686196ff0edeaee85210a6ed43e799defb8668b60226c`,
  regeneration byte-identical, manifest OK.
- Independent verifier: **26/26 PASS** in ~15 s, shares no code with
  the generator (roots from the lattice definition by bounded
  enumeration; chain count by (candidates, orthogonal-mask) state
  aggregation instead of the generator's (orthogonal-prefix, last)
  state; pair orbits by union-find instead of orbit BFS; verifier
  never reads the manifest).
- Adversarial: **29/29** — positive control accepted, 28 corruptions
  rejected mathematically.
- Disclosed build correction: one guessed assert constant
  (co-incidence by dot) was wrong in the first generator draft
  (guessed 168/84, actual 72/96) and was corrected before any
  certificate existed; no preregistered bar changed. The corrected
  values satisfy the incidence identity
  2x288 + 112x72 + 126x96 = 288x72.

## Files

PREREG.md, THEOREM.md, REPORT.md, README.md, certificate.json,
manifest.sha256, generate_certificate.py, verify_independent.py,
test_adversarial.py, generator.log, verifier.log, adversarial.log.
