# Crew 6023 — BERPC signature census theorem (2026-12-27)

## Grade
**SOLVED: BERPC signature census theorem, global form — proved as a
finite exact census with proof certificate and independent verifier.**
All five preregistered bars pass. No ledger change made by this crew;
parent decides grading into the 84. Novelty conditional (Crew 6021
prior-art audit); Lie counts known and credited; no physics claim.

## What was solved
BERPC-1.0 T4 proved unique 19-position signature inside ONE fixed
E6. Crew 6021 extended the census to all E6 choices as a certified
computation. Crew 6023 promotes it to a theorem package:

- **THEOREM.md** — precise statement (definitions, scope, 5 census
  statements, all-D5 corollary via imported Douglass-Pfeiffer-Rohrle
  classification lemma, proof, non-claims). Headline: occupancy
  sigma*=(4,0,0,0,0,0,24,0,0,0,12,0) belongs to exactly ONE
  distinct D5 in the whole census (19 positions, 4 pair occurrences;
  20 distinct 19-position D5 exist — occupancy, not position count,
  is unique). Plus 1,120 A2 / 1,120 E6 / 45 E6 signatures /
  30,240 pairs / 7,560 distinct D5 / 4 E6 per D5 / 196 D5
  signatures / 4-pattern lock / 19-position iff minimum E6.
- **certificate.json** (2.4 MB, sha256
  01c106a8dc780e264cf957b0fd515b4c106850b327434e0153e9052f52ad6d18)
  — explicit witnesses: every E6 root set + A2 witness pair, every
  D5 root set + simple-system witness, signatures, containment.
  manifest.sha256 alongside. Generator rerun byte-identical.
- **generate_certificate.py** (~15 s) — E6-orbit BFS route, Q(sqrt5).
- **verify_independent.py** (~4 s) — updated independent verifier,
  no shared code: integer-first roots, Q(phi) keys, witness checking
  from first principles, and census re-derived by different routes
  (A2 pair scan for E6; A3-orthogonal-complement enumeration for
  D5 — 7,560 A3, every complement 40 roots, set identical to
  certificate). ALL CHECKS PASS (verifier.log).
- **test_adversarial.py** — 9/9 pass: positive control + 8
  manifest-refreshed corruptions all rejected mathematically
  (adversarial.log).

## Honest scope
Theorem as scoped (D5 in an A2-centralizer E6) is proved by the
certificate+verifier alone. The all-D5 corollary additionally uses
the imported known classification (single D5 class, 7,560) — named
in THEOREM.md, not hidden. Per-E6 orbit completeness in the
generator uses known W(E6) transitivity (27 lines); the verifier's
A3 route confirms the resulting D5 set independently of it.

## Files
PREREG.md, THEOREM.md, REPORT.md, generate_certificate.py,
verify_independent.py, test_adversarial.py, certificate.json,
manifest.sha256, generator.log, verifier.log, adversarial.log —
all in crew6023_berpc_theorem/.
