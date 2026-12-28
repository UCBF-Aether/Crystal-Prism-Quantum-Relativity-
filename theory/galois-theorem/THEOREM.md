# Theorem — Galois chord spectrum of the E8 golden-ratio projection

**Crew 6029. Exact finite theorem with proof certificate and
independent verifier. Novelty conditional; no physics claim.**

## Definitions

- E8 roots at standard scale (norm² = 2): the 112 D8 roots
  ±e_i ± e_j and the 128 spinor roots (±1/2)⁸ with an even number of
  minus signs. The certificate stores roots ×2 as integers.
- φ = (1+√5)/2, φ′ = 1−φ its Galois conjugate.
- Coordinate-pair golden-ratio projection P (octahedral symmetry),
  distinct from the classical E8→H4 icosahedral projection of
  Elser–Sloane and Moody–Patera: P(x)_k = (x_k + φ·x_{k+4}) / √(2+φ), k = 0,1,2
  (coordinate pair (3,7) dropped). A *position* is a distinct value
  of P on roots; its *multiplicity* m is its fiber size.
- d²(p,q) = |p−q|² ∈ Q(φ), stored as [a,b] meaning a + bφ.
- T : R⁸ → R⁸, the quarter-turn T(a,b) = (b,−a) on each coordinate
  pair (a,b) = (x_k, x_{k+4}), k = 0..3.

## Statement

1. **Census.** 240 roots project to **137 positions** with fiber
   census **60×1 + 64×2 + 13×4**, in **12 shells** (origin + 11
   nonzero).
2. **Quarter-turn.** T permutes the 240 roots, has order exactly 4
   with T² = −I, and induces a multiplicity-preserving bijection on
   the 137 positions mapping each fiber onto the image fiber. Its
   cycle structure on positions is 1 fixed point (the origin) plus
   34 cycles of length 4.
3. **Chord conjugation.** For every pair of positions p,q,
   **d²(Tp,Tq) = conjugate of d²(p,q)** under φ → φ′.
4. **Galois-invariant spectrum.** The squared-chord spectrum has
   exactly **76 distinct values** over 9,316 unordered position pairs
   (multiplicity-weighted total W = 28,538). The conjugate of every
   value is in the spectrum with **identical unweighted count and
   identical W**: the spectrum is a Galois-invariant multiset.
5. **Shell pairing.** radius²(Tp) = conj(radius²(p)). Exactly two
   shells are self-conjugate (the origin, r²=0, and the r²=1 shell);
   the other ten form five conjugate pairs with equal position
   counts and equal multiplicities.
6. **Moments and trace.** Every multiplicity-weighted moment
   M_k = Σ W·d²ᵏ is rational; M₁=43,200, M₂=97,200, M₃=277,200,
   M₄=4,637,736/5, M₅=3,491,532, M₆=28,824,741/2. The trace
   d² + conj(d²) takes exactly the 10 values
   {1, 3/2, 2, 3, 7/2, 4, 5, 11/2, 6, 8}.

## Proof

**(2)** T is a signed coordinate permutation, hence orthogonal, and
T²(a,b) = (−a,−b), so T² = −I and T has order 4. Signed permutations
send D8 roots to D8 roots. Spinor roots keep entries ±1/2; writing
minus_a, minus_b for the minus counts in the two halves, the image
has minus_b + (4 − minus_a) minus signs, of parity
minus_a + minus_b (mod 2) — even, as required. A position is
determined by its retained pairs (a_k,b_k); T sends each key
(a,b) → (b,−a), so fibers map into fibers, and T⁻¹ gives the
inverse. Multiplicities are preserved.

**(3)** For a coordinate difference (da,db), the projected
difference numerator under T is db − φ·da, and
db − φ·da = −φ(da + φ′·db) because −φφ′ = 1. Hence
d²(Tp,Tq) = Σ φ²(da_k + φ′db_k)²/(2+φ), while
conj(d²(p,q)) = Σ (da_k + φ′db_k)²/(2+φ′). These agree because
2+φ′ = 3−φ and φ²(3−φ) = 2+φ (using φ² = φ+1). ∎

**(4)(5)(6, rationality)** follow from (2)+(3): T permutes pairs,
positions, and shells while conjugating every squared chord and
radius, preserving multiplicities. The census numbers in (1), the
76 values and counts in (4), the shell table in (5), the moment
values and the 10-value trace collapse in (6) are finite exact
computations, certified as below. (Trace identity: per coordinate,
(da+φdb)²/(2+φ) + conjugate = da²+db² exactly, since
1/(2+φ) = (3−φ)/5; the 10-value collapse is the computed content.)

In cut-and-project language T swaps physical and internal numerators
up to scale — numerator_phys(Tx) = −φ·numerator_int(x),
numerator_int(Tx) = (φ−1)·numerator_phys(x) — realised here by an
actual signed-permutation automorphism of E8 itself. The proof never
uses "3 of 4": the same T conjugates all chords of any nonempty
coordinate-pair sub-projection (Crew 6015A).

## Certificate and verifier

- `certificate.json` (~21 KB, SHA-256 in `manifest.sha256`): all 240
  roots, T permutations on roots and positions, all 137 positions
  with fibers and multiplicities, shell table with conjugate
  pairing, full 76-value spectrum with counts, W, and conjugate
  pairing, moments, trace counts. Regeneration byte-identical.
- `verify_independent.py` shares no code with the generator: roots
  are re-derived from the E8 lattice definition (×2-integer vectors,
  all coordinates equal parity, coordinate sum divisible by 4,
  squared norm 8) by bounded enumeration; arithmetic is in Q(√5)
  (conjugation = √5 → −√5) rather than the generator's Q(φ); every
  table is recomputed from first principles and compared exactly,
  including d²(Tp,Tq) = conj(d²(p,q)) on all 9,316 pairs.
- `test_adversarial.py`: positive control plus manifest-refreshed
  corruptions (dropped position/fiber root, altered spectrum
  count/W, fake conjugate pairing, altered moment, altered T
  permutation, altered root, altered shell pairing, altered trace
  count) — all must be rejected mathematically; unrefreshed tamper
  rejected by manifest.

## Prior art and honest scope

Known and credited, not re-claimed: Galois conjugation exchanging
physical/internal space in golden cut-and-project schemes is
classical quasicrystal theory (Elser–Sloane E8→H4, 1987; Moody–Patera;
Dechant 2016). The 137 positions / 76 difference shells for this
projection are Cory Brent's July 2026 shelling. Crews 6014A/6015A
found the census and proved the quarter-turn mechanism; this crew
packages them as theorem + certificate + independent verifier.
Searches in those crews found no exact match for the explicit
package, but absence in searched sources is not proof of first —
**novelty stays conditional**.

Not claimed: any physics, α derivation (137 is a position count),
setting removal, shell-uniform incidence, fiber inner-product types,
or a mechanism for low-k moment integrality. Ledger untouched;
parent decides grading.

## Reproduce

    python3 generate_certificate.py   # regenerates certificate+manifest
    python3 verify_independent.py     # ALL CHECKS PASS
    python3 test_adversarial.py       # all corruptions rejected

Python 3.10+ standard library only. No floats in any decision
(floats only order shells/spectrum for display).
