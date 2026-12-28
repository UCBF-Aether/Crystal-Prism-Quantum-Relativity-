# Mission 015 (child B) — Proof attempt, obstruction, counterexample routes

Goal: prove or falsify — full energy E separates ordered maximal-subsystem
configurations within single Weyl-class families, simply-laced (with the
Out-rigidity proviso, THEORY_NOTES Lemma 7). Verdict up front: **no proof
found; the mechanism is now sharply localized** (Lemmas 1–4, 9 of
THEORY_NOTES.md), the formal routes (WL discreteness, coherent algebra,
trace words, invariant-ring dimension counting) are each provably
insufficient alone, and the remaining content is a concrete statement about
intersection Gram data vs double cosets, with explicit falsification
searches. Conjecture remains **open**.

## 1. The mechanism, as far as it goes (proved)

E factors through intersection data:
E_b = E_{b,quot}({tr(G_IG_J),|Ψ_I|}) + V_b(Cov_b(Q_I,Q_J))
(Lemmas 2, 4). Three regimes:

- **Equitable regime** (Q_I constant on fibers; sufficient: all Ψ_I
  maximal-rank, equal component Coxeter numbers): V=0, WL stable at round
  0, E = function of intersection types/Gram traces only. Separation ⟺
  intersection data separate orbits. *This is a theorem-shaped reduction,
  not a separation proof.*
- **Generic regime** (M012–M014 domains): V>0, WL refines but is rarely
  pair-discrete (M014: E₆ only), so M014's conditional reconstruction
  (discrete WL + histogram) is **not** the operative mechanism; instead
  quotient data already separate almost everything (M012: 4,451/4,453) and
  variance resolves the residual. Any proof must explain why
  intersection Gram traces are that discriminating — i.e. why the map
  {double cosets} → {tr(G_IG_J), |Ψ_I|} is nearly injective in these
  families. No general reason is known; Borel–de Siebenthal classifies
  single subsystems, not relative positions.
- **Trade-off regime:** B≠B′ with exact componentwise compensation
  (Prop. 9(ii)). Abstractly possible (M014 K₁,₃ vs K₃⊔K₁); root
  constraints have excluded it in 3,108 certified reps, unexplained.

## 2. Routes tried and where each breaks

**(a) Energy → block counts.** False formally: E_b=Σ_cB²_{b,c}/n_b+V_b is
one equation per b in the unknowns B_{b,·},V_b (M014 Cor. 3.2(iii)).
Rescue attempt via marginal constraints: B is equivalent to
{tr(G_IG_J),|Ψ_I|} (Lemma 2), a discrete, highly constrained set — but
"discrete" is not "determined by E": the trade-off equations are 2^k
Diophantine conditions, and nothing yet bounds V_b away from quotient
gaps. *Break point: no inequality V_b < min quotient gap; in M012 the
residual 2 orbits show variance is genuinely needed, so such an inequality
is false in the strong form.*

**(b) Variance zero / equitable.** Characterized exactly (Lemma 3) and
non-generic. Where it holds, separation reduces to intersection types —
which can repeat across non-conjugate tuples a priori (relative positions
of maximal subsystems with identical pairwise intersection types are the
norm in large rank, e.g. pairs in D_n). So the equitable regime is where a
counterexample is *most* plausible, not where proof is easiest. Note the
tension: equitability needs all Ψ_I equal-h maximal-rank, which restricts
tuples severely (intersections of maximal subsystems are usually reducible
with mixed h, or drop rank); whether the equitable locus in single-class
families is empty/small enough to check by hand is open and computable.

**(c) Coherent algebra = centralizer (dimension equality).** Criterion
proved (Lemma 6): 𝒜₀⊆𝒲⊆𝒞_H, equality iff dimensions match. But
Shrikhande vs rook graph shows dim 𝒜₀=dim 𝒲 + identical intersection
numbers + identical E with non-isomorphic objects; and even 𝒲=𝒞_H
(Schurian) only says orbitals are WL-computable, not that 2^k trace words
determine the orbitals. Energy sees only the fiber-averaged diagonal of
ADA (Lemma 5). *Break point: E is a tiny projection of the trace
functional; dimension equality upgrades the algebra, not the data.*

**(d) All word traces / invariant ring.** Specht–Procesi: all word traces
⟹ unitary equivalence of generator tuples; commutant of {A_t} exceeds
Aut(Φ)-permutations (Lemma 8: pair-orbits split in D₈), so the unitary
need not be rootwise and Gram rigidity never engages (Prop. 6.1).
Invariant-ring dimension counting gives no obstruction either way:
E_b≤n_b·v₊²≤|Φ|³ with |Φ|≤4·rank², so #possible E-vectors is
≤(64·rank⁶)^{2^k} — capacity grows doubly fast in k, while orbit counts
in fixed rank are finite; Chevalley/Procesi guarantee *some* separating
invariants (traces of all words in a separating set), not these 2^k.
*Break point: separating invariants exist abstractly; E being one is the
whole question.*

**(e) Subsystem rigidity / Borel–de Siebenthal.** Single maximal
subsystems: finite W-classes, extended diagram. Tuples: multi-double
cosets W_{Ψ₁}\W/W_{Ψ₂}…; intersection types are invariants, and E factors
through Gram traces of intersections (Lemma 2). Rigidity would need:
{tr(G_IG_J)} determines relative positions of component spans of all
Ψ_I, and spans+types determine the Ψ_I root sets, and the Ψ_I (|I|≥2)
plus fiber data determine each Φ_i. Each step fails in general:
irreducible maximal-rank Ψ_I has scalar G_I (no positional data at all);
roots in fiber e_i are invisible to intersections; closed subsystems are
not determined by span (D₈⊂E₈, same span). *Break point: the data E sees
is provably coarser than the tuple; separation, where certified, is a
finite accident of small rank/families unless a new rigidity theorem for
relative positions of maximal subsystems is proved.*

## 3. Abstract counterexample and why roots may forbid/permit it

Abstractly, energy-equal non-isomorphic colored configurations are cheap:
(i) regular graphs, one color (C₆ vs 2K₃: same E, same WL histogram);
(ii) SRG pair (Shrikhande vs rook: same E, same coherent closure and
intersection numbers); (iii) Godsil–McKay switching: cospectral,
equitable-partition-preserving, non-isomorphic — with an equitable color
partition and equal quotient matrix, full energy is automatically equal
(V=0 both sides, Lemma 3 form). So **any** proof must use: colors are
membership patterns of closed subsystems; marginals are quadratic forms
Q_I with Coxeter spectra (Lemma 1); intersections are closed subsystems
with Borel–de Siebenthal-constrained types; signed Gram rigidity.
Roots *permit* a counterexample exactly through Prop. 9: same-B
(equitable or covariance-matched) non-conjugate tuples, or an exact
trade-off. Nothing in Lemmas 1–8 excludes either; the M014 certificate
says neither occurs in the tested domains (≤E₇, k≤4, selected families,
7 E₇ configs unrun). Larger rank (A_n, D_n, n→∞) with k=2,3 is the
untested direction where relative-position double cosets proliferate while
intersection types stay coarse — the most promising falsification ground.

## 4. Falsification conditions (any one kills the conjecture as stated)

- **F1.** One non-pooled full-energy collision in any single-class,
  Out-rigid family (extends M014 certificate search; includes the 7 unrun
  E₇ quadruple configs).
- **F2.** Two non-conjugate equitable configurations (Q_I constant on
  fibers, checkable via Lemma 3) with equal B — then E equal automatically.
  Subcase: all Ψ_I equal-h maximal-rank with equal intersection
  sizes/Coxeter numbers but non-conjugate tuples.
- **F3.** A trade-off pair: B≠B′, E_{b,quot}−E′_{b,quot}=V′_b−V_b ∀b,
  non-conjugate.
- **F4.** An Out-fusion inside a single-class family (g∈Aut\W mapping ℱ
  to itself across W-orbits) — falsifies the un-provisoed statement
  (Lemma 7); forces Aut-orbit conclusion.
- **F5.** Large-rank pair/triple families (A_n, D_n) where intersection
  types repeat across double cosets: compute E on representatives; a
  collision there falsifies the general simply-laced claim while leaving
  all E₆/E₇/E₈ certificates intact.

## 5. What a proof would now have to supply

1. **Intersection-data injectivity:** in single-class maximal families,
   {tr(G_IG_J), |Ψ_I|} (equivalently B) plus Q_I-covariances determine the
   tuple up to Aut(Φ). Equivalent to a relative-position rigidity theorem
   for maximal subsystems — new mathematics, not formalism.
2. **Trade-off exclusion:** an arithmetic argument (bounds/congruences —
   parity is empty, Lemma 5) that Prop. 9(ii) cannot occur, or a proof
   that B is recoverable from E using the discreteness of
   {tr(G_IG_J)} values.
3. **Out-rigidity** verified per family, or Aut-orbit restatement.
Until (1)–(2) exist, correct grade: **conjecture, finite certificates
only** — same boundary as M014, now with the mechanism localized to
intersection Gram data and the equitable/trade-off failure modes made
explicit and searchable.
