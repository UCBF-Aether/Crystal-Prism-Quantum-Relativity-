# Crew 6048 report — D4 triality census theorem

**Grade: SOLVED as scoped** (exact finite theorem, 9/9 preregistered
bars pass; novelty conditional, classical D4 triality / 8v,8s,8c /
D4xD4 branching theory credited, no physics claim, ledger
untouched — parent grades). Preregistration frozen before
certificate generation (sha256 09700855...); exploratory scratch
arithmetic preceded the bars and is disclosed in PREREG.md, same
convention as Crews 6035/6040/6042/6045.

## Headline
240 = 24 (D4L) + 24 (D4R orthogonal complement) + 64 (vv) + 64
(ss) + 64 (cc) in E8; each mixed sector projects bijectively onto
the 8x8 weight pairs of its type (root shadow of
248 = (28,1)+(1,28)+(8v,8v)+(8s,8s)+(8c,8c)). Each 8-dim weight
set: pair dots {-4:4, 0:24}, srg(8,6,4,6), differences and sums
both recover exactly the 24 D4 roots. Incidence 6/12/6 per weight,
orthogonal 12-sets are A3 (4/sector, 12 total). Explicit triality
matrix T (order 3, trace 1) cycles outer simples and
8v->8c->8s->8v, 6 fixed roots = A2; TxT preserves E8 and cycles
sectors vv->cc->ss->vv (12 fixed, 88 orbits) while TxI does not
preserve E8; <T,S> = full S3 outer action diagonally in E8.
Global: 3,628,800 ordered D4 chains / 1,152 bases = 3,150 D4
subsystems, 315 through each root.

## Honest scope
- The 1,575 D4xD4 decompositions corollary imports classical
  conjugacy/complement as a named lemma; the certificate proves
  the canonical complement and the global subsystem count.
- s/c labels depend on the recorded parity convention; swapping
  it swaps ss/cc and reverses the T cycle.
- Verifier boundedness fix during adversarial testing: reflection
  closure and group generation are capped so corrupted simples /
  triality entries are rejected in finite time (first adversarial
  run exposed an unbounded closure; fixed and rerun 20/20).

## Verification
- generate_certificate.py: ~1.2 s, byte-identical regeneration,
  certificate 32,749 bytes, sha256 a84683d5..., manifest OK.
- verify_independent.py: 33/33 PASS, ~1.4 s, no shared code
  (lattice-definition roots, bitmask-triangle chain count).
- test_adversarial.py: 20/20 PASS (19 corruptions rejected
  mathematically, positive control accepted); ~29 s.
- Python 3 stdlib only.
