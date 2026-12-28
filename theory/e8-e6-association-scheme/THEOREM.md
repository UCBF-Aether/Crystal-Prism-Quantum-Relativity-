# Theorem — the rank-5 association scheme (4-class in Bannai–Ito convention) of E6 centralizers in E8

Author of the research programme: Cory Brent (Crystal Prism
Quantum Relativity). Source credit: the construction and initial
tables came from a pasted external claim (ChatGPT collaboration
relayed by Cory Brent, 2026-12-27), first reproduced by Crew 6063
(`theory/scheme-theorem/`). This package re-derives every value
and extends it (type classification of every distinct
intersection, D5 incidence, second eigenmatrix, Krein parameters,
fusion classification, primitivity, automorphism scope, literature
audit). Conventions are in DEFINITIONS.md; proof structure in
PROOF.md; priority discussion in literature_review.md. **No
priority or "first" claim is made**: Totaro's theorem concerns a splitting degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5.
The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them. Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics.

## Statement

Let `X` be the set of E6 centralizers in E8 (an E6 centralizer = roots orthogonal to an A2 subsystem):
for each A2 root subsystem `S` of E8, `E(S)` is the set of E8
roots orthogonal to `S`. Then:

**(1) Vertices.** There are exactly 1,120 A2 subsystems and
exactly 1,120 distinct E6 centralizers, in bijection, each with
72 roots of type E6, orthogonal complement the defining A2.

**(2) Intersection classification.** For `E, F ∈ X`, `E ∩ F` is a
root subsystem whose type is exactly one of

| relation | type | roots | components | rank | valency | ordered pairs |
|---|---|---|---|---|---|---|
| R0 | E6 (E = F) | 72 | [72] | 6 | 1 | 1,120 |
| R1 | D5 | 40 | [40] | 5 | 81 | 90,720 |
| R2 | D4 | 24 | [24] | 4 | 270 | 302,400 |
| R3 | A4 | 20 | [20] | 4 | 648 | 725,760 |
| R4 | A2 ⊕ A2 | 12 | [6, 6] | 4 | 120 | 134,400 |

Unordered distinct pairs: 626,640 = 45,360 + 151,200 + 362,880 +
67,200. Distinct intersection sets: 1,120 (E6), 7,560 (D5),
3,150 (D4), 24,192 (A4), 67,200 (A2 ⊕ A2); component sizes were
checked for every distinct set. In particular every D5, D4, A4
root subsystem of E8 arises as such an intersection (counts
match the global subsystem censuses), and each A2 ⊕ A2
intersection is realised by exactly one unordered pair.

**(3) D5 incidence.** 7,560 distinct D5 subsystems; 27 in each
E6 centralizer; each D5 in exactly 4 E6 centralizers; 30,240
incidence flags.

**(4) Association scheme.** `R0, …, R4` form a symmetric
rank-5 association scheme (4-class in Bannai–Ito convention). Intersection numbers `P^(k) = (p^k_ij)`:

    P^(0) = diag(1, 81, 270, 648, 120)

    P^(1) =                P^(2) =
      0   1   0   0   0      0   0   1   0   0
      1  28  20  32   0      0   6  27  48   0
      0  20  90 160   0      1  27  66 144  32
      0  32 160 376  80      0  48 144 384  72
      0   0   0  80  40      0   0  32  72  16

    P^(3) =                P^(4) =
      0   0   0   1   0      0   0   0   0   1
      0   4  20  47  10      0   0   0  54  27
      0  20  60 160  30      0   0  72 162  36
      1  47 160 370  70      0  54 162 378  54
      0  10  30  70  10      1  27  36  54   2

**(5) Spectral decomposition.** First eigenmatrix (rows =
eigenspaces, columns = relations) and multiplicities:

    P =  1   81  270  648  120     m = (1, 35, 84, 700, 300)
         1   33   30  -24  -40
         1   21  -30  -12   20
         1   -3   -6   12   -4
         1   -3   18  -24    8

Second eigenmatrix `Q[t][i] = m_i P[i][t] / v_t` (rows =
relations, columns = eigenspaces):

    Q =  1      35       84       700       300
         1    385/27    196/9    -700/27    -100/9
         1     35/9     -28/3     -140/9     20
         1    -35/27    -14/9     350/27    -100/9
         1    -35/3      14       -70/3      20

Krein parameters `q_ij^k` (all ≥ 0; `q_0j^k = δ_jk`) are in
certificate.json. Nontrivial zero pattern:
`q_11^3 = q_12^4 = q_13^1 = q_14^2 = q_24^1 = 0` and symmetric
counterparts (full list in the certificate). The D5-sharing
graph `A_1` has spectrum `81^1, 33^35, 21^84, (−3)^1000`; the
repeated eigenvalue −3 is the sum of two distinct eigenspaces
(dimensions 700 and 300) separated by `A_2, A_3, A_4` — a
coincidence for `A_1` alone, not a decomposition of the scheme.

**(6) Fusion and primitivity.** Of the 15 fusions of
`{R1, R2, R3, R4}`, exactly three are association schemes: the
discrete fusion, the trivial fusion, and
`{R1, R3} | {R2, R4}`, a rank-3 scheme with valencies
(1, 729, 390), eigenmatrix rows (1, 729, 390), (1, 9, −10),
(1, −27, 26), multiplicities (1, 819, 300). The scheme is
primitive: every nontrivial relation graph is connected, and no
nontrivial union of relations is an equivalence relation (block
size `1 + Σ v_i` over any proper nonempty subset never divides
1,120).

**(7) Orbitals and automorphism scope.** The relations are
exactly the orbitals of the W(E8) action on `X`: the action is
transitive (vertex orbit 1,120) and each relation is a single
ordered-pair orbit of the size in the table. The scheme is
therefore Schurian, and the permutation representation is
multiplicity-free with irreducible constituents of dimensions
1, 35, 84, 700, 300. A point stabilizer in W(E8) has order
696,729,600 / 1,120 = 622,080 (the subsystem normalizer; twice
`|W(E6)|·|W(A2)|`), and primitivity implies it is a maximal
subgroup of W(E8). The kernel of the action contains `{±I}`.
**The full automorphism group of the scheme is not determined
here**; only the W(E8) subgroup is proved. Equality
`Aut = image of W(E8)` is left as an open problem.

## What is established, imported, conjectural

- *Established by this package's exact computation* (certificate
  + independent verifier + adversarial suite): items (1)–(7)
  above, within the stated scope.
- *Imported classical mathematics*: ADE root-subsystem
  classification; `|W(E8)| = 696,729,600`; Bannai–Ito scheme
  theory (orbital construction, eigenmatrix orthogonality,
  Krein nonnegativity as a theorem — here also checked
  entrywise); the 1,120 count itself is tabulated in
  Douglass–Pfeiffer–Röhrle (2013), Table 5.
- *Not claimed*: priority for the scheme or tables (a prior
  public TFPT statement exists; see literature_review.md);
  peer review; any derivation of physical constants; any proof
  of Crystal Prism Quantum Relativity.
