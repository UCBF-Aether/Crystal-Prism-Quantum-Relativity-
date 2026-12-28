# Theorem — Moment-integrality mechanism for the E8 golden-ratio projection

**Crew 6035. Exact finite theorem with proof certificate and independent
verifier. Novelty conditional; no physics claim; ledger untouched.**

## Definitions
E8 roots at norm^2=2 (112 D8 roots ±e_i±e_j; 128 spinor roots
(±1/2)^8, even minus count), stored x2 as integers.
Coordinate-pair golden-ratio projection P (octahedral symmetry),
distinct from the classical E8→H4 icosahedral projection of
Elser–Sloane and Moody–Patera: P(x)_k=(x_k+φx_{k+4})/√(2+φ),
k=0,1,2; dropped pair (3,7).
Positions are the 137 distinct P-values, multiplicity m = fiber size
(60×1+64×2+13×4, Crew 6031). Weighted moments
M_k = Σ_{p<q} m_p m_q d²(p,q)^k, d²=|p−q|².
For a pair, with retained coordinate differences (da_k,db_k):
U = Σ(da_k²+db_k²) (retained squared norm),
s = Σ(−da_k²+4da_k db_k+db_k²).
A_{a,b} = Σ m_p m_q U^a s^b.
S_k = Σ_{r<s roots}|r−s|^{2k};
Iso_k = S_k·∏_{i<k}(3+2i)/(8+2i) (rank-3 isotropic prediction);
Δ_k = M_k − Iso_k.

## Statement
1. **Fiber weighting = root pairs.** For every k≥1,
   M_k = Σ_{r<s roots} |P(r−s)|^{2k}.
   Same-fiber root pairs contribute 0; every other root pair is counted
   exactly once with weight m_p m_q. This is why weighting matters:
   unweighted position moments have denominators
   [1,5,5,100,16,8000,32000] at k=1..7 and no isotropy.
2. **Galois parametrization.** For every pair,
   **d² = (U + s/√5)/2**, conjugate (U − s/√5)/2, with s∈Z,
   U∈½Z, trace U, norm (5U²−s²)/20. Equivalently the projector is
   A=(I_ret + B/√5)/2 with B block [[−1,2],[2,1]], B²=5I, and
   A+A′=I_ret for the Galois-conjugate projector A′. The quarter-turn
   T (Crew 6029) fixes U and sends s→−s; weighted (U,s) type counts
   are exactly symmetric, 76 types.
3. **Moment expansion.** M_k = 2^{−k} Σ_m binom(k,2m) 5^{−m}
   A_{k−2m,2m}, every needed A_{a,2m} (k≤7) an integer. Termwise:
   k=1,2,3,5 every term is integral; k=4 terms are
   353160 + 529632 + 223776/5; k=6 terms have denominators
   [2,1,5,5] cancelling to total denominator 2; k=7 terms have
   denominators [4,4,1,5] cancelling to total denominator 5.
   Hence denominators of M_1..M_7 are exactly [1,1,1,5,1,2,5]:
   M = 43200, 97200, 277200, 4637736/5, 3491532, 28824741/2,
   320691204/5.
4. **Design isotropy, then degree-8 deviation.** Δ_1=Δ_2=Δ_3=0
   exactly: through degree 6 the root distribution is isotropic
   (E8 roots form a spherical 7-design; Weyl-invariant polynomials
   have degrees 2,8,12,… so no non-isotropic invariant exists below
   degree 8). The first deviation is the degree-8 invariant:
   Δ_4=4536/5, Δ_5=16632, Δ_6=382041/2, Δ_7=8915454/5.
5. **Why M_5 is integral.** Δ_5 = (55/3)Δ_4 exactly — for this
   projector and independently for the coordinate rank-3 projector
   (Δ_4=5400, Δ_5=99000). Degree-10 invariants are norm² times the
   degree-8 invariant, so the k=5 deviation is a fixed rational
   multiple of the k=4 deviation for a rank-3 projector; the multiple
   55/3 cancels the denominator 5 in Δ_4=4536/5 (4536 divisible by 3):
   Δ_5 = 11·1512 = 16632, and Iso_5=3474900 is integral, so
   M_5=3491532 is integral. Integrality at k=5 is not a new design
   level; it is the degree-8 deviation with its denominator cancelled.
6. **Sharpness.** The mechanism stops where it should: at k=6 the
   degree-12 invariant enters (Δ_6 denominator 2), at k=7 total
   denominator 5, and exploratory exact computation gives
   denominator 4000 at k=8 — no all-k integrality is claimed.

## Proof
(1) Group root pairs by their position pair; same-fiber pairs have
P(r−s)=0. (2) Per retained pair,
(da+φdb)²/(2+φ) summed over k: using 1/(2+φ)=(3−φ)/5 the φ-coefficient
is s/5 and trace is U, giving d²=(U+s/√5)/2; s integral because per
pair da,db are both integers (same root kind) or both half-odd
(mixed kinds, odd squares ≡1 mod 8, so −da²+db² is an even integer);
U half-integral likewise. T:(a,b)→(b,−a) fixes U and negates s
(direct substitution), and T permutes positions preserving m
(Crew 6029), hence type symmetry and rationality of all M_k.
(3) Expand ((U+s/√5)/2)^k + conjugate over the symmetric type table;
odd s-powers cancel. A-integrality, term values, and denominators are
the finite exact computation in the certificate. (4) Δ_1..3=0 and the
Δ_4..7 values are finite exact computations; the design/invariant-degree
reading is known theory, credited below, and is the mechanism
identification, not a new derivation of E8 invariant theory.
(5) The identity Δ_5=(55/3)Δ_4 is certified exactly for two
independent rank-3 projectors; its invariant-theory reason is stated
in the statement. (6) k=6,7 certified; k=8 exploratory, labelled so.

## Certificate / verifier / adversarial
certificate.json (manifest.sha256): 76 (U,s) types with counts and W,
A-table, expansion terms, weighted/unweighted moments, inner-product
census, S/Iso/Δ, coordinate-projector moments/Δ. Regeneration
byte-identical. verify_independent.py shares no code: roots re-derived
from the E8 lattice definition (equal parity, sum divisible by 4,
norm²=8, bounded enumeration), arithmetic in Q(√5) vs generator Q(φ),
fiber-root identity checked by the root-pair route; ALL CHECKS PASS.
test_adversarial.py 17/17: positive control + 15 manifest-refreshed
corruptions (including fake-integer M_4, hidden-denominator term,
broken 55/3) rejected mathematically; unrefreshed tamper rejected by
manifest.

## Prior art and honest scope
Known/credited: E8/H4 cut-and-project and Galois physical/internal
exchange (Elser–Sloane 1987, Moody–Patera, Dechant 2016); spherical
designs and E8 Weyl-invariant degrees 2,8,12,14,18,20,24,30
(standard invariant theory); Galois spectrum (Crew 6029), fiber
classification (Crew 6031). New packaging here: the (U,s)
parametrization with s integral, fiber-weighting=root-pairs as the
integrality switch, termwise denominator accounting k=1..7, and the
Δ_5=(55/3)Δ_4 denominator-cancellation identification, all certified.
Absence of an exact prior match in searched sources is not proof of
first: novelty conditional. No physics claim; 137 is a position
count, not an α derivation. Ledger untouched; parent grades.

## Reproduce
    python3 generate_certificate.py
    python3 verify_independent.py
    python3 test_adversarial.py
Python 3.10+ stdlib only; no floats in any decision.
