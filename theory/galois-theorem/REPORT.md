# Crew 6029 — Galois chord-spectrum theorem, certificate, verifier

**Grade: SOLVED as scoped (exact finite theorem + proof certificate +
independent verifier; all 8 preregistered bars pass). Novelty
conditional, known cut-and-project Galois exchange credited, no
physics claim. Ledger untouched — parent decides grading.**

Preregistration frozen before computation: `PREREG.md`,
sha256 `7efe394c3a89c40330b4edd0fb4fcb3cba89946bbe08ea135767d536a9311e81`.

This packages Crew 6014A (census) + Crew 6015A (quarter-turn proof
mechanism) to the Crew 6023 BERPC standard: theorem statement with
human proof, explicit certificate, independent verifier with no
shared code, adversarial corruption tests.

## Theorem (full statement + proof in THEOREM.md)

Projection P(x)_k = (x_k + φ·x_{k+4})/√(2+φ), k=0,1,2, on E8 roots;
T(a,b)=(b,−a) quarter-turn on each coordinate pair.

1. 240 roots → 137 positions, fibers 60×1+64×2+13×4, 12 shells.
2. T permutes roots (order 4, T²=−I), induces multiplicity-preserving
   position bijection, fibers onto fibers; cycles 1 fixed + 34×4.
3. d²(Tp,Tq) = conj(d²(p,q)) for every pair — proved from
   db − φ·da = −φ(da + φ′·db) and φ²(3−φ) = 2+φ.
4. Spectrum: 76 distinct d² values, 9,316 pairs, W=28,538;
   conjugate of each value present with identical count and W —
   Galois-invariant multiset.
5. Shells: origin and r²=1 self-conjugate; pairs (1,9), (2,11),
   (3,6), (4,7), (5,10) with equal counts/multiplicities.
6. Weighted moments rational: M₁=43,200; M₂=97,200; M₃=277,200;
   M₄=4,637,736/5; M₅=3,491,532; M₆=28,824,741/2. Trace
   d²+conj(d²) exactly 10 values {1,3/2,2,3,7/2,4,5,11/2,6,8}.

## Certificate / verifier / adversarial

- `certificate.json` 21,473 bytes, sha256
  `e73899f5610cae19709c9ad3edddb5306571497818b68057100d309c16c08947`
  (`manifest.sha256`); regeneration byte-identical (verified by cmp).
  Contains roots, T permutations, positions/fibers/multiplicities,
  shell table + conjugate pairing, 76-value spectrum + conjugate
  pairing, moments, trace counts, cycle structure, totals.
- `verify_independent.py`: no shared code. Roots re-derived from the
  E8 lattice definition (×2 integers, equal coordinate parity,
  coordinate sum ≡ 0 mod 4, norm²=8) by bounded enumeration vs
  generator's D8+spinor construction; Q(√5) arithmetic (conjugation
  √5→−√5) vs generator's Q(φ); all tables recomputed, B3 checked on
  all 9,316 pairs. **20/20 PASS, ALL CHECKS PASS** (~2 s).
  (First verifier run failed its own lattice check — missing mod-4
  coordinate-sum condition; fixed in verifier, certificate unchanged.
  Recorded here so the fix is not hidden.)
- `test_adversarial.py`: **12/12 pass** — positive control accepted;
  10 manifest-refreshed corruptions rejected mathematically (dropped
  position, dropped fiber root, altered spectrum count, altered W,
  fake conjugate pairing, altered M₁, altered T permutation, altered
  root sign, altered shell pairing, altered trace count);
  unrefreshed tamper rejected by manifest.

## Honest scope

- Galois physical/internal exchange in golden cut-and-project is
  classical (Elser–Sloane 1987, Moody–Patera, Dechant 2016);
  137 positions/76 shells are Cory Brent's July 2026 shelling.
  Explicit quarter-turn package: no exact prior match found in
  Crews 6014A/6015A searches; absence ≠ first, novelty conditional.
- No physics claim; 137 is a position count, not an α derivation;
  no setting removed. Shell-uniform incidence, fiber types, and
  moment-integrality mechanism are outside this theorem.
- Nothing pushed to GitHub; parent/Cory decide.

## Files
- `PREREG.md`, `THEOREM.md`, `REPORT.md`
- `generate_certificate.py`, `certificate.json`, `manifest.sha256`,
  `generator.log`
- `verify_independent.py`, `verifier.log`
- `test_adversarial.py`, `adversarial.log`

Reproduce: `python3 generate_certificate.py && python3
verify_independent.py && python3 test_adversarial.py`
(Python 3.10+ stdlib only; exact arithmetic, floats display-only.)
