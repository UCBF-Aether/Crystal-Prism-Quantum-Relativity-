# Crew 6051 report — A2xA2 census theorem

**Grade: SOLVED as scoped** (exact finite theorem, 8/8
preregistered bars pass; novelty conditional, classical A2/SU(3)
branching and subsystem theory credited, no physics claim, ledger
untouched — parent grades). Preregistration frozen before
certificate generation (sha256 bd663764...); exploratory scratch
arithmetic preceded the bars and is disclosed in PREREG.md, same
convention as Crews 6035/6040/6042/6045/6048.

## Headline
240 = 6+6+6+6 (four pairwise orthogonal A2 factors, read as
(A2xA2) x (A2xA2); left and right 12-root pairs are exact
orthogonal complements) + 216 mixed in E8. Mixed roots split
108+108 by left/right projection norm^2 (16/3 vs 8/3) and fall
into 8 sectors of 27 (patterns +++0, ---0, +0--, -0++, +-0+,
-+0-, 0+-+, 0-+-; 4 conjugate pairs), each bijecting onto 3x3x3
weight triples, projections summing exactly to the root; root
shadow of 248 = 4x8 + 8x27. Weight triangles: norm^2 8/3, pair
dots -4/3, differences recover the 6 A2 roots, pairwise sums are
the conjugate weights. Sector censuses identical; conjugate
cross dots carry the 27 antipodal -8 pairs. Single-factor
orthogonal complement 72 = 18 + 54 (E6 shadow). Global: 13,440
ordered A2 chains / 12 bases = 1,120 A2 subsystems, 28/root; 120
orthogonal partners each, 67,200 orthogonal A2xA2 pairs with
unique decomposition and 12-root A2xA2 complements; 11,200
mutually orthogonal quadruples, 40 per A2, exactly 1 completion
per pair, 1,120 per root.

## Honest scope
- The +/- sector pattern list depends on the recorded
  simple-order convention per factor; swapping simples swaps +
  and - in that coordinate. Counts and censuses are invariant.
- Classical branching/subsystem counts credited; absence in
  searched sources is not proof of first for the assembled
  package.

## Verification
- generate_certificate.py: ~2.2 s, byte-identical regeneration,
  certificate 44,535 bytes, sha256 68dcd751..., manifest OK.
- verify_independent.py: 25/25 PASS, ~3.5 s, no shared code
  (lattice-definition roots, Gaussian-elimination projections,
  reflection-closure subsystems, unique-completion quadruple
  count).
- test_adversarial.py: 24/24 PASS (23 corruptions rejected
  mathematically, positive control accepted); ~71 s.
- Python 3 stdlib only.
