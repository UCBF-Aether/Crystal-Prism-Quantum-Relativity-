# Crew 6029 — Preregistration (frozen before computation)

Task: package the Galois chord-spectrum result (Crews 6014A census,
6015A quarter-turn mechanism) as an exact theorem with proof
certificate and independent verifier. No new physics claim.

## Fixed conventions
- E8 roots at standard scale (norm^2 = 2): 112 D8 roots
  (+-e_i +- e_j) + 128 spinor roots ((+-1/2)^8, even #minus).
  Certificate stores roots x2 as integers.
- Projection P(x)_k = (x_k + phi x_{k+4}) / sqrt(2+phi), k=0,1,2
  (pair (3,7) dropped), phi=(1+sqrt5)/2.
- Position key: retained coordinate pairs (a_k,b_k), stored x2 integers.
- d2 = squared chord, exact element of Q(phi), stored as [a,b] meaning
  a + b*phi with a,b rational strings.
- T(a,b)=(b,-a) on each of the four coordinate pairs.

## Theorem bars (all must pass exactly; no floats in any decision)
B1. 240 roots -> 137 positions, fiber census 60x1+64x2+13x4,
    12 shells (origin + 11 nonzero).
B2. T permutes roots (order 4, T^2=-I), induces multiplicity-preserving
    bijection on positions, fibers map onto fibers; cycle structure
    1 fixed + 34 4-cycles.
B3. For every one of 9,316 unordered position pairs,
    d2(Tp,Tq) = conj(d2(p,q)) exactly in Q(phi).
B4. Spectrum: exactly 76 distinct d2 values; conjugate of each is in
    spectrum with identical unweighted count and identical
    multiplicity-weighted count W; totals 9,316 and 28,538.
B5. Shell pairing by conjugation: origin and r2=1 shell fixed,
    remaining 10 shells form 5 conjugate pairs with equal position
    counts and multiplicities.
B6. Weighted moments M_k = sum W d2^k rational for k=1..6 with the
    Crew 6014A values; trace d2+conj(d2) takes exactly the 10 values
    {1,3/2,2,3,7/2,4,5,11/2,6,8}.
B7. Certificate regeneration byte-identical; independent verifier
    (different root construction, Q(sqrt5) arithmetic, no shared code)
    re-derives census/spectrum from first principles, set equality.
B8. Adversarial: manifest-refreshed corruptions all rejected
    mathematically; unrefreshed tamper rejected by manifest.

## Honest scope fixed in advance
- Galois exchange of physical/internal space in cut-and-project is
  classical (Elser-Sloane etc.); 137 positions/76 shells previously
  recorded (Cory Brent July 2026 shelling). Novelty of the explicit
  package conditional; absence of prior match != first.
- No physics claim, 137 is a position count not alpha derivation,
  no setting removed, ledger untouched (parent decides grading).
- Shell-uniform incidence, fiber inner-product types, moment
  integrality mechanism are NOT part of this theorem.
