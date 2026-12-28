# Mission 015 (child B) — Prior art

Citations from memory, standard references; novelty conditional throughout,
no first/only claim. The machinery below is classical; the Atlas/M012–M014
contribution is the specific energy key, its separation certificates on
stated domains, and (M015) the intersection-Gram factorization of E
(THEORY_NOTES Lemmas 1–4) — the latter is an assembly of classical facts
(Casimir/Coxeter-number identity, Möbius inversion, equitable partitions)
applied to this key, and may well be known in substance to subsystem
specialists; it is claimed only as the mechanism analysis for this
conjecture, pending literature check.

## Weisfeiler–Leman / color refinement / equitable partitions
- Weisfeiler–Leman (1968), refinement of pair partitions (2-WL / coherent
  configurations); 1-WL = color refinement, stable partition = coarsest
  equitable refinement.
- Godsil–Royle, *Algebraic Graph Theory* (2001), Ch. 6: equitable
  partitions, quotient matrices, spectrum inclusion; 1-WL equivalence =
  fractional isomorphism.
- Cai–Fürer–Immerman (1992): for each fixed k, graphs indistinguishable by
  k-WL — histogram equality without discreteness cannot imply isomorphism.
- Babai (2016) quasipolynomial graph isomorphism; Grohe, *Descriptive
  Complexity, Canonisation, and Definable Graph Structure Theory* (2017);
  Kiefer (2020) WL survey. Lovász (1967): homomorphism counts determine
  graphs; tree counts ⟺ 1-WL.

## Coherent configurations / Bose–Mesner / orbitals
- Bose–Mesner (1959) association schemes; Delsarte (1973) schemes and
  linear programming; Higman (1970/1975) coherent configurations from
  orbitals. Bannai–Ito, *Algebraic Combinatorics I*; Zieschang, *An
  Algebraic Approach to Association Schemes*; Muzychuk–Ponomarenko,
  *Algebraic Combinatorics* (coherent configurations).
- Evdokimov–Ponomarenko: Schurian vs non-Schurian coherent configurations
  (closure need not equal orbitals of its automorphism group) — the
  𝒲⊆𝒞_H gap in THEORY_NOTES Lemma 6. Cameron, *Permutation Groups*
  (1999): orbitals, centralizer algebra dimension = #orbitals.
- Cospectral/energy-equal non-isomorphic graphs: Schwenk (1973) cospectral
  trees; Godsil–McKay (1982) switching (cospectral, equitable-partition
  preserving); Shrikhande (1959) vs 4×4 rook graph, SRG(16,6,2,2) pair
  with identical scheme intersection numbers.

## Trace words / invariant theory
- Specht (1940): matrices unitarily equivalent iff traces of all words in
  A, A* agree; Procesi, *Rings with Polynomial Identities* (1973) /
  invariant theory of matrix tuples: trace words generate invariants under
  simultaneous conjugation. Used in Prop. 6.1 only to locate the
  obstruction (unitary ≠ rootwise permutation).
- Chevalley (1955): invariant ring of a finite reflection group is
  polynomial; separating invariants exist abstractly — no guarantee for a
  specific finite set of invariants such as E.

## Subsystems / maximal subgroups / Aut vs W
- Borel–de Siebenthal (1949): maximal-rank closed subsystems / maximal
  subgroups of maximal rank via extended Dynkin diagram (prime
  coefficients). Dynkin (1952): maximal semisimple subalgebras (including
  rank r−1 cases such as A₇⊂D₈). Bourbaki, *Lie Groups and Lie Algebras*,
  Ch. VI (root systems, Aut(Φ)/W(Φ) = diagram automorphisms, subsystem
  closure); Humphreys, *Introduction to Lie Algebras and Representation
  Theory*, §12; Carter, *Lie Algebras of Finite and Affine Type*.
- |Φ|=rank·h and Σ_{s∈Ψ}ssᵀ=2h·Id on span Ψ (irreducible simply-laced):
  standard Casimir/Coxeter-number facts, e.g. Bourbaki Ch. VI, Humphreys
  §10–12; related to Freudenthal–de Vries strange formula. Lemma 1's
  marginal formula U_I=½Q_I−4·1_{Ψ_I} is elementary from these.
- Subsystem conjugacy counts/tables: de Graaf (subalgebra conjugacy,
  incl. two W(D₈)-classes of A₇ fused by Out); Douglass–Pfeiffer–Röhrle
  (2013) subsystem tables; Oshima (2007); Chenevier–Taïbi, Weyl orbits of
  embeddings (counts matched in M013). None of these classify ordered
  tuples/relative positions of maximal subsystems — that joint problem is
  what the energy key addresses empirically.

## Novelty boundary
Classical: WL/coherent/Bose–Mesner/equitable machinery, Specht–Procesi
traces, Borel–de Siebenthal/Dynkin subsystem classification, Casimir
identity, SRG/switching counterexamples, outer-automorphism obstruction.
Candidate-new only as packaged: the full color-energy key for ordered
maximal-subsystem configurations, its exact separation certificates
(M012–M014 domains), and the M015 mechanism localization (E factors
through intersection Gram traces + Q_I covariances; equitability criterion
Q_I constant on fibers; same-B vs trade-off failure classification;
Out-rigidity proviso; D₈ scheme correction, Lemma 8). Novelty conditional
on literature search; no first/only/physics claim.
