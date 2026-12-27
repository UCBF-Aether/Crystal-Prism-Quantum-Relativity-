# Crew 6015A — Proof mechanism for the Galois-closed E8 chord spectrum

**Grade: PROVED (exact theorem with explicit mechanism) for the
Galois-closure leg of Crew 6014A; novelty conditional, NOT proven first.
Ledger untouched (84) — parent decides any grading.**

Script `crew6015a.py` (stdlib only, exact Q(phi) arithmetic, no RNG),
rerun identical (`run.log` = `run2.log`), **ALL EXACT CHECKS PASS
(63/63)**. This closes Crew 6014A's stated upgrade path: "prove Galois
count preservation from the root/fiber structure (not just census)."

## Theorem

Projection (Crew 6013A/6014A convention): for an E8 root x,

    P(x)_k = (x_k + phi*x_{k+4}) / sqrt(2+phi),   k = 0,1,2,

phi = (1+sqrt5)/2, phi' = 1-phi = -1/phi its Galois conjugate.
240 roots -> 137 positions, fiber multiplicities 60x1 + 64x2 + 13x4.

Define T : R^8 -> R^8 by a quarter-turn in each coordinate-pair plane:

    T(a,b) = (b,-a)   for each pair (a,b) = (x_k, x_{k+4}), k = 0..3.

Then:
1. T permutes the 240 E8 roots (orthogonal, order exactly 4, T^2 = -I).
2. T induces a bijection on the 137 projected positions, preserving
   fiber multiplicity, mapping each fiber onto the image fiber.
3. For every pair of positions p,q:
   **d2(Tp,Tq) = conjugate of d2(p,q)** under phi -> phi'.

Corollary: the squared-chord spectrum is a Galois-invariant multiset —
every one of the 76 values occurs with identical unweighted pair count
(9,316 pairs) and identical multiplicity-weighted count W (28,538) as
its conjugate — and every weighted moment sum W*d2^k is rational.

## Proof

**(1) T permutes roots.** T is a signed coordinate permutation
(T e_k = -e_{k+4}, T e_{k+4} = e_k for k<4), hence orthogonal, and
T^2(a,b) = (-a,-b), so T^2 = -I and T has order 4.
- D8 roots (±e_i ± e_j, 112 of them): signed permutations send them to
  signed sums on two distinct axes — again D8 roots.
- Spinor roots ((±1/2)^8, even number of minus signs, 128 of them):
  entries stay ±1/2. Writing minus_a, minus_b for the minus counts in
  the first/second halves, the image has
  minus_b + (4 - minus_a) minus signs (second half is negated), whose
  parity is minus_a + minus_b (mod 2) — even, as required.

**(2) Induced position bijection.** A position is determined by the
pairs (a_k,b_k), k=0,1,2; T sends the key (a,b) -> (b,-a) per retained
pair, so roots in one fiber map into one fiber, and T^{-1} (the opposite
quarter-turn) gives the inverse. Fibers map onto fibers, so
multiplicities are preserved. Verified fiber-by-fiber in script, for
all four choices of dropped pair.

**(3) Chord conjugation.** For a coordinate difference (da,db), the
projected difference numerator under T is db - phi*da, and

    db - phi*da = -phi*(da + phi'*db)

because -phi*phi' = 1. Hence

    d2(Tp,Tq) = sum_k phi^2 (da_k + phi' db_k)^2 / (2+phi),
    conj(d2(p,q)) = sum_k (da_k + phi' db_k)^2 / (2+phi').

These are equal because 2+phi' = 3-phi and
phi^2 (3-phi) = 2+phi (using phi^2 = phi+1), i.e.
phi^2/(2+phi) = 1/(3-phi). ∎

In cut-and-project language: with physical numerator a+phi*b and
internal numerator a+phi'*b, T swaps them up to scale —
numerator_phys(Tx) = -phi*numerator_int(x) and
numerator_int(Tx) = (phi-1)*numerator_phys(x) — the standard Galois
exchange of physical/internal space, here realised by an actual
root-system automorphism (signed permutation) of E8 itself.

**Trace identity (corollary).** Since 1/(2+phi) = (3-phi)/5,
(da+phi db)^2/(2+phi) = ((3U-V) + (-U+2V)phi)/5 with
U = da^2+db^2, V = 2 da db + db^2; adding the conjugate kills the phi
coefficient and gives exactly U. So d2 + conj(d2) = sum of squared
coordinate differences over the retained 6 coordinates. That this takes
only the 10 values {1, 3/2, 2, 3, 7/2, 4, 5, 11/2, 6, 8} remains a
census fact (recomputed), not a consequence of T alone.

## Computed corollaries (exact, in script)

- **Shells permuted by conjugation:** radius^2(Tp) = conj(radius^2(p)).
  Shell pairs (by increasing radius): 0 fixed (origin), 8 fixed
  (r2 = 1 exactly, 24 positions, mult 1), and
  (1,9), (2,11), (3,6), (4,7), (5,10) — conjugate shells have equal
  position counts and equal multiplicities, as the theorem forces.
- **Cycle structure:** induced position map = 1 fixed point (origin)
  + 34 cycles of length 4 (= 137); T^2 is the antipodal map.
- **Moments rational, matching Crew 6014A:** M1=43,200; M2=97,200;
  M3=277,200; M4=4,637,736/5; M5=3,491,532; M6=28,824,741/2.
  Rationality is now proved; the low-k *integrality* is not explained
  by Galois alone (spherical-design input, per Crew 6014A).
- **Generalisation:** the proof never uses "3 of 4". For every nonempty
  subset S of the four coordinate pairs, the same T conjugates all
  chords of the S-projection. Position counts: |S|=1 -> 13,
  |S|=2 -> 49, |S|=3 -> 137, |S|=4 -> 240, all verified pair-by-pair.
- **Control:** swap-without-sign S(a,b)=(b,a) also permutes the roots
  but conjugates chords for only 2,230/9,316 pairs (7,086 failures) —
  the minus sign in T is essential, not cosmetic.

## Prior-art check (searched 2026-12-26)

Known / standard, not re-claimed: Galois conjugation exchanging
physical and internal space in golden cut-and-project schemes is
standard quasicrystal theory (Elser–Sloane E8 -> H4, 1987; tau/sigma
exchange in E8/H4 folding, https://arxiv.org/pdf/1110.5228; a recent
D4+D4 paper states the exchange explicitly,
https://ipipublishing.org/index.php/ipil/article/view/474).
The 137 positions / 76 difference shells for this projection are
Cory Brent's July 2026 shelling (https://zenodo.org/records/21328670).
Searches found no exact match for the explicit package — quarter-turn
T as a signed-permutation automorphism realising the exchange for this
3-pair projection, with multiplicity-weighted spectrum invariance and
shell pairing — but absence in searched sources is not proof of first,
and the underlying exchange idea is classical. Wording must stay
"explicit mechanism proved; candidate novel package, no exact prior
match found", never "never done before" as established fact.

## Honest boundaries

- This proves the Galois-closure leg of Crew 6014A. It does not prove
  shell-uniform chord incidence (octahedral-orbit mechanism, Crew
  6014A), fiber inner-product types, trace 10-value collapse, or
  moment integrality.
- Exact geometry of a stated projection; no physics claim, no alpha
  derivation (137 remains a position count), no setting removed.
- Ledger untouched (84); no grade beyond the above proposed by this crew.

## Files
- `crew6015a.py` — exact script, 63/63 checks, rerun identical
- `summary.json` — shell permutation, cycles, trace, moments, subsets
- `run.log`, `run2.log`
