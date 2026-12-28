# Proof structure

This is a finite exact theorem. The proof is a human-readable
reduction to a finite enumeration, plus two independent programs
that perform the enumeration by different routes and an
adversarial suite. No floating-point arithmetic and no sampling
occur anywhere. Runtimes on the build machine: generator ≈ 70 s,
verifier ≈ 16 s, adversarial suite ≈ 70 s (positive control plus
30 corruptions, most rejected on exact algebra identities before
any exhaustive recount).

## 1. Roots and vertices

Terminology: an E6 centralizer = roots orthogonal to an A2 subsystem; the relations below form a
rank-5 association scheme (4-class in Bannai–Ito convention).

Generator: standard construction, scaled ×2 — 112 roots
`(±2, ±2, 0^6)` permutations plus 128 roots `(±1^8)` with an even
number of minus signs; 240 roots, norm² 8. Verifier: bounded
enumeration of the E8 lattice definition (equal coordinate
parity, coordinate sum divisible by 4, norm² 8); the two root
lists are checked equal.

A2 subsystems are reflection closures of root pairs with scaled
dot product −4 (angle 120°). Exhaustive enumeration gives 1,120
distinct 6-root closures. For each, the orthogonal complement in
the root system has 72 roots; the 1,120 complements are distinct.
The verifier enumerates all A2 subsystems independently and
checks the certificate's vertex set equals the full set of
complements — completeness, not sampling. Type E6 for the
72-root complement: connected (non-orthogonality graph), rank 6,
72 roots; among ADE systems only E6 fits (A6 = 42, D6 = 60).

## 2. Intersection classification

The intersection of two root subsystems is a root subsystem:
if `a, b ∈ E ∩ F` then the reflection `s_a(b)` lies in both `E`
and `F` (each is reflection-closed: for a centralizer `E(S)`,
reflecting a root orthogonal to `S` in another such root stays
orthogonal to `S`). Hence every intersection is a disjoint union
of ADE components, and (root count, component sizes, rank)
identifies the type in the cases that occur:

- 72, [72], rank 6 → E6; 40, [40], rank 5 → D5 (A5 has 30 roots;
  no other connected ADE system has 40);
- 24, [24], rank 4 → D4; 20, [20], rank 4 → A4;
- 12, [6, 6], rank 4 → A2 ⊕ A2.

Computation: the generator component-checks **every distinct
intersection set** (1,120 + 7,560 + 3,150 + 24,192 + 67,200 sets)
and rank/closure-checks a representative of each relation. The
verifier component/rank/closure-checks representatives and
proves ( §5) that every pair in a relation is W(E8)-conjugate to
the representative pair, so representative type is the type of
the whole relation. Cardinality alone is never used as the type
criterion: e.g. 24 roots could a priori be A3 ⊕ A3, excluded by
connectedness; 12 roots could be A3 or A1^6, excluded by
components [6, 6] and rank 4.

Census and valencies are counted over all 1,254,400 ordered
pairs by bitmask intersection/popcount in both programs.

## 3. D5 incidence

Distinct R1 intersections: 7,560. Generator: each vertex has 81
R1-neighbours whose intersections with it take exactly 27
distinct values; the endpoints of R1 pairs realising a given D5
form a 4-set. (If `D5 ≤ E ∩ F`, `E ≠ F`, then `E ∩ F` strictly
contains or equals D5; sizes force `E ∩ F = D5`, so every E6
containing the D5 is such an endpoint.) Verifier: direct
containment counting over all 7,560 × 1,120 pairs. Both give
27 per E6, 4 per D5, 30,240 flags.

## 4. Association scheme axioms

- Partition: every ordered pair has exactly one intersection
  type (§2). Identity: R0 is equality (72-root intersection of
  two 72-root sets). Symmetry: intersection is symmetric.
- Constant intersection numbers, two independent routes:
  (a) generator — compute `p^k_ij` from one representative pair
  per relation by bitset popcount, then prove constancy from
  pair-orbital transitivity (§5): if `(x, y), (x', y') ∈ R_k`,
  some `w ∈ W(E8)` sends `(x, y)` to `(x', y')` and bijects the
  counted `z`'s, since W(E8) preserves every relation;
  (b) verifier — recount `(N_i(x) ∩ N_j(y))` popcounts for all
  1,254,400 ordered pairs and all `i ≤ j` (the `i > j` counts
  follow from `p` symmetry and
  `count_{x,y}(i,j) = count_{y,x}(j,i)`), checking constancy and
  equality with the certificate matrices entry by entry.
- Commutativity: `p^k_ij = p^k_ji` checked exactly, equivalently
  `A_i A_j = A_j A_i`; also the triple-count identity
  `v_k p^k_ij = v_i p^i_kj` and row-sum identity
  `Σ_j p^k_ij = v_i` are checked.

## 5. Weyl orbitals (Schurian)

Eight simple roots are produced (generator: indecomposable
positive roots for a generic height vector; verifier: read from
certificate) and checked to have the E8 Dynkin Gram graph
(degrees 1,1,1,2,2,2,2,3; pairwise dots in {8, −4, 0}). Their
reflections permute the 240 roots and the 1,120 vertices and
preserve relations. BFS orbit computation: vertex orbit 1,120;
ordered-pair orbits from representative pairs have sizes
90,720 / 302,400 / 725,760 / 134,400, equal to the relation
sizes, so each relation is a single orbital — not merely
invariant, and not merely constant-intersection-number. These
three notions are distinct in general; here all three hold and
each is checked by its own computation.

## 6. Spectral decomposition, Krein parameters

Generator derives the eigenmatrix: multiplication operators
`L_i` on the Bose–Mesner algebra (`L_i e_j = Σ_k p^k_ij e_k`),
generic element `L_1 + 2L_2` with five distinct rational
eigenvalues (characteristic polynomial by exact
Faddeev–LeVerrier, rational roots by the rational root theorem),
exact nullspaces; eigenvector coordinates are proportional to
primitive-idempotent coefficients `Q[t][i]`, converted to
`P[i][t] = v_t · valency_t`. Multiplicities from
`Σ_t P[i][t]²/v_t = n/m_i`. Verifier checks the algebra identity
`Σ_k p^k_ij P[t][k] = P[t][i]P[t][j]`, orthogonality
`Σ_t m_t P[t][i]P[t][j] = n v_i δ_ij`, distinct rows, and
`Σ m_i = 1120`, which together certify the complete spectral
decomposition. `Q` from `Q[t][i] = m_i P[i][t]/v_t`; Krein
parameters by solving `Σ_k q_ij^k Q[t][k] = Q[t][i]Q[t][j]`
exactly; nonnegativity checked entrywise (it is also a general
theorem, Bannai–Ito). Repeated `A_1` eigenvalue −3: eigenspaces
of dimensions 700 and 300 have distinct full eigenvalue rows,
so the scheme's Bose–Mesner algebra separates them; only the
single graph `A_1` fails to.

## 7. Fusion and primitivity

All 15 set partitions of `{R1, R2, R3, R4}` are tested by the
exact criterion: merged intersection counts
`Σ_{i∈B, j∈C} p^k_ij` independent of `k ∈ D` for all blocks
`B, C, D`. Only the discrete, trivial, and `{1,3}|{2,4}` fusions
pass. Fusion eigenmatrix by merging columns of `P` and
coalescing equal rows (multiplicities add: 35 + 84 + 700 = 819).
Primitivity: BFS connectivity of each relation graph, plus the
arithmetic check that no proper nonempty union has block size
`1 + Σ v_i` dividing 1,120. For the Schurian action this implies
no nontrivial block system, i.e. a point stabilizer is maximal
in W(E8).

## 8. Automorphism scope — what is not proved

Proved: `image(W(E8)) ≤ Aut(scheme)`, transitive, point
stabilizer in W(E8) of order 622,080 (using imported
`|W(E8)| = 696,729,600`), kernel containing `{±I}`.
Not proved: that `Aut(scheme)` equals this image. Determining
the full automorphism group (e.g. by canonical-labelling
computation on the 1,120-vertex coloured complete graph, or by
maximal-subgroup analysis in `O_8^+(2).2`) is left open and is
not needed for any other claim in the package. Any statement of
the form "the automorphism group is W(E8)" would currently be
unsupported.

## 9. Adversarial discipline

`test_adversarial.py` corrupts the certificate in 30 ways
covering every class in the directive (dropped/duplicated
centralizer, altered D5 containment, altered intersection entry,
swapped labels, corrupted root/eigenvalue/multiplicity, false
relation, merged relations, split relation, altered orbital
size, plus Krein/Q/fusion/spectrum/rank corruptions). The
verifier never reads the manifest hash, so rejection is
mathematical. One genuine verifier gap was found by this suite
during the build (the `d5_per_e6` field was initially unchecked)
and fixed in the verifier; see REPORT.md audit history.
