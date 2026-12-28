# Definitions and conventions

## Roots and subsystems

All root vectors are stored scaled by 2, so coordinates are
integers and every root `r` satisfies `r·r = 8` (unscaled norm
squared 2). The reflection in a root `s` is
`x ↦ x − ((x·s)/4) s` in scaled coordinates; `x·s` is always
divisible by 4 for roots `x, s`, so this is exact integer
arithmetic.

A *root subsystem* is a subset of the 240 E8 roots closed under
the reflections in its own roots. An *A2 subsystem* is a root
subsystem of type A2 (6 roots). The *E6 centralizer* attached to
an A2 subsystem `S` is

    E(S) = { r an E8 root : r·s = 0 for all s in S },

the root-system centralizer (orthogonal complement) of `S`. It
has 72 roots and type E6. Conversely every E6 root subsystem of
E8 arises this way, with orthogonal complement an A2 subsystem.
"E6 centralizer" in this package always means this root-system
object; it is not a centralizer in the Lie group E8 or in W(E8),
whose stabilizers are different groups (see THEOREM.md §7).

## Relations

`X` is the set of 1,120 E6 centralizers. For `E, F ∈ X` the
intersection `E ∩ F` is again a root subsystem (closed under
reflections, since both factors are), hence a disjoint union of
simply laced (ADE) components. Relations are defined by the
*type* of the intersection, verified from components and rank,
not by cardinality alone:

- `R0`: `E = F`, intersection E6, 72 roots;
- `R1`: intersection D5, 40 roots;
- `R2`: intersection D4, 24 roots;
- `R3`: intersection A4, 20 roots;
- `R4`: intersection A2 ⊕ A2, 12 roots.

`A_i` is the 0–1 adjacency matrix of `R_i`. The *valency* `v_i`
is the row sum of `A_i`. Intersection numbers are

    p^k_ij = |{ z ∈ X : (x,z) ∈ R_i, (z,y) ∈ R_j }|
             for (x,y) ∈ R_k,

and `P^(k)` denotes the matrix `(p^k_ij)_{i,j}` (rows `i`,
columns `j`). Note the index placement: some literature writes
`p_ij^k`; the certificate field is `intersection_numbers[k][i][j]`.

## Class-count convention

There are five relations including the identity. In the
Bannai–Ito convention this is a **rank-5 association scheme (4-class in Bannai–Ito convention)**. The directive's
phrase "five-class" counts the identity; this package says
"rank-5 association scheme (4-class in Bannai–Ito convention)" except in the paper title, where the convention is
stated in the abstract.

## Spectral conventions

The *first eigenmatrix* `P` has rows indexed by eigenspaces
`i = 0..4` and columns by relations `t = 0..4`: `A_t` acts on
the `i`-th common eigenspace as the scalar `P[i][t]`.
Multiplicities `m_i` are the eigenspace dimensions. Eigenspaces
are ordered by decreasing `A_1` eigenvalue, ties broken by
increasing `A_4` eigenvalue; this gives
`m = (1, 35, 84, 700, 300)`.

Primitive idempotents `E_i` are the orthogonal projections onto
the eigenspaces. The *second eigenmatrix* `Q` is defined by
`E_i = (1/n) Σ_t Q[t][i] A_t`, `n = 1120`, so
`Q[t][i] = m_i P[i][t] / v_t`. Krein parameters `q_ij^k` are
defined by `E_i ∘ E_j = (1/n) Σ_k q_ij^k E_k` (∘ = entrywise
product). They are computed exactly by solving
`Σ_k q_ij^k Q[t][k] = Q[t][i] Q[t][j]` for all `t`.

## Fusion, primitivity, orbitals

A *fusion* merges some of `R1..R4` (R0 always alone) and asks
whether the merged relations again form an association scheme.
The scheme is *primitive* if every nontrivial relation graph
`(X, R_i)`, `i ≥ 1`, is connected; equivalently there is no
nontrivial equivalence relation on `X` that is a union of
relations. (This is scheme primitivity; for the Schurian action
below it also implies the permutation action is primitive, i.e.
a point stabilizer is maximal in W(E8).)

Three statements are kept distinct throughout:

1. a relation is *invariant* under a group action;
2. a relation is a single *orbital* (orbit on ordered pairs);
3. a relation has constant intersection numbers.

(2) implies (1) and, for all relations simultaneously, implies
(3); neither converse holds in general. This package proves (2)
for W(E8) by explicit orbit computation, and independently
verifies (3) by exhaustive counting in the verifier.

## Exactness

No floating-point arithmetic is used in any mathematical
decision in `generate_certificate.py` or `verify_independent.py`.
Counts are Python integers, spectral/Krein quantities are
`fractions.Fraction`, and ranks are exact rational Gaussian
elimination. Both scripts use only the Python standard library.
