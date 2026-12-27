# Crew 6045 report — A4 20 census theorem

**Grade: SOLVED as scoped** (exact finite theorem, 8/8 preregistered
bars pass; novelty conditional, classical A4xA4 / 5, 10 / Petersen
theory credited, no physics claim, ledger untouched — parent
grades). Preregistration frozen before certificate generation
(sha256 a386b690...); exploratory scratch arithmetic preceded the
bars and is disclosed in PREREG.md, same convention as Crews
6035/6040/6042.

## Headline
240 = 20 (A4, Bourbaki nodes 5-8) + 20 (A4 orthogonal complement)
+ 200 mixed. Each side projects the mixed roots onto 30 weights
(5 + 5bar + 10 + 10bar; norms^2 16/5 and 24/5 scaled; fibers 10
and 5). Four sectors of 50 by orbit pair; joint projection is a
bijection to 200 weight pairs; norm split 16/5 + 24/5 = 8.
5-orbits are regular simplices whose differences are exactly the
20 A4 roots; 10-orbits carry the Petersen graph srg(10,3,0,1) at
dot -16/5. Globally: 5,806,080 ordered A4 chains / 240 ordered
bases per subsystem = 24,192 A4 subsystems in E8, 2,016 through
each root.

## Honest scope
- The 12,096 A4xA4 decompositions corollary imports classical
  conjugacy of A4 subsystems in E8 as a named lemma; the
  certificate proves the canonical complement and the global
  subsystem count, not conjugacy.
- Sector label pairs depend on the B simple-system convention
  recorded in the certificate; reversing the B chain relabels
  omega_1<->omega_4 and omega_2<->omega_3 on side B.
- 240 ordered bases per subsystem: enumerated directly for the
  canonical A4 in the package; the general count is the standard
  A4 chamber count (120) x 2 orientations, credited.
- Weyl transitivity on E8 roots is the standard single-root-length
  fact; the verifier checks root-graph connectivity as a sanity
  check, not as the proof.

## Verification
- generate_certificate.py: ~2.5 s, byte-identical regeneration,
  certificate 84,688 bytes, sha256 518e266f..., manifest OK.
- verify_independent.py: 31/31 PASS, ~5 s, no shared code (lattice
  roots, interval-sum closure, Gaussian-elimination projection,
  list-based chain count).
- test_adversarial.py: 18/18 PASS (17 corruptions rejected
  mathematically, positive control accepted); ~75 s because each
  case reruns the full verifier including the chain count.
- Python 3 stdlib only.
