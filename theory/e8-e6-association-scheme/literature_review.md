# Literature / novelty audit: the 1120-point E8–E6 orbital scheme

Date of audit: 2026-12-27 (America/New_York). Web sources checked by
`browser.search` / `browser.open` on that date. This audit is not a
priority claim. **Absence of a hit below is not proof of being first.**
It also corrects two attributions in earlier packages in this programme
(Crew 6063 and its post): Totaro does not give an index-1120 subgroup
(§2), and the orbital decomposition was publicly stated before this
package (§4).

## Object audited, with terminology fixed

The parameters supplied were:

- 1120 objects, described as “E6 centralizers in E8”;
- valencies $(1,81,270,648,120)$;
- first eigenmatrix rows
  $(1,81,270,648,120)$, $(1,33,30,-24,-40)$, $(1,21,-30,-12,20)$,
  $(1,-3,-6,12,-4)$, $(1,-3,18,-24,8)$;
- multiplicities $(1,35,84,700,300)$.

Two wording corrections matter for any write-up:

1. **Class count.** With the identity relation included there are five
   relations, so this is a **rank-5 association scheme (4-class in Bannai–Ito convention)**, not a “5-class” scheme.
   If “5-class” is retained it must be explicitly defined as counting the
   identity.
2. **What the 1120 objects are.** The clean Weyl-group statement is: $W(E_8)$
   has one conjugacy class of reflection subgroups / root subsystems of type
   $E_6$, and that class has **1120** members. Equivalently one may use the
   orthogonal $A_2$ subsystem: an $A_2$ in $E_8$ has orthogonal complement of
   type $E_6$, and an $E_6$ in $E_8$ has orthogonal complement of type $A_2$.
   The point stabilizer is the **normalizer** of such a subsystem, of order
   $|W(E_8)|/1120 = 696729600/1120 = 622080$. It is not $W(E_6)$ itself
   (order $51840$, index $13440$) and not merely $W(E_6)\times W(A_2)$
   (order $311040$, index $2240$); the normalizer is twice the latter.
   “E6 centralizers” should therefore not be used without saying exactly
   which centralizer in which group (Lie group, Weyl group, or root system)
   is meant, because the three readings have different stabilizers.

## Bottom line

- The **1120 count, transitivity, and $E_6 \perp A_2$ complementarity are
  classical / explicitly tabulated**, not novel.
- The **general machinery** — orbitals of a transitive group action form an
  association scheme; commutativity $\iff$ multiplicity-free permutation
  character (Gelfand pair); character table / eigenmatrix; subschemes and
  fusions controlled by partitioning the character table — is standard
  Bannai-school theory from the 1980s–1990s.
- An **exact public statement of the five orbitals, their intersection types
  and sizes, and the idempotent ranks was found** on a non-peer-reviewed
  research-programme website (TFPT, see §4), with source path dated
  2026-10-24. That alone blocks any unqualified “first / new scheme” claim
  for the orbital decomposition as of this audit.
- **No peer-reviewed source giving this exact eigenmatrix was located** in
  the searches listed in §6. That is a statement about this search, not
  about the literature as a whole: the eigenmatrix is in principle a routine
  output of the known character table of $W(E_8)$ (equivalently
  $2.O_8^+(2).2$ in Atlas notation) together with the double-coset /
  induced-trivial-character computation for the index-1120 stabilizer, so
  even a genuinely unpublished table would be an explicit computation from
  known data rather than a new object. Any novelty claim should be scoped
  to, at most, “explicit presentation / proof / intersection and Krein
  parameters, to our knowledge not previously tabulated in print,” and only
  after checking the TFPT full text and the GAP/CHEVIE character-table
  route.

## 1. The 1120 E6 subsystems: known and tabulated

**Douglass–Pfeiffer–Röhrle, “On reflection subgroups of finite Coxeter
groups,”** *Communications in Algebra* 41(7) (2013), 2574–2592,
DOI: 10.1080/00927872.2012.661005; arXiv:1101.5893.
https://arxiv.org/abs/1101.5893

They classify reflection subgroups of finite Coxeter groups up to conjugacy
(for Weyl groups via the Borel–de Siebenthal algorithm, following Carter).
Table 5, “Reflection subgroups of $W(E_8)$,” lists for type $E_6$:
$|R| = 51840$ and $|[R]| = 1120$ — i.e. 1120 conjugate $E_6$ reflection
subgroups in $W(E_8)$. The same table lists $A_2$, $|R|=6$, $|[R]|=1120$,
matching the
$E_6 \leftrightarrow A_2$ orthogonal-complement bijection. (Preprint PDF
checked directly:
https://maths.nuigalway.ie/research/Preprints/2011/IRL-GLWY-2011-002.pdf —
Table 5 entry “E6 51840 1120 E6”.)

**Chenevier–Taïbi, “Weyl orbits of embeddings of root systems,”** note dated
27 January 2026 (appendix to a forthcoming article).
http://gaetan.chenevier.perso.math.cnrs.fr/articles/weyl_orbits_of_embeddings.pdf

Table 1 gives a unique $W(E_8)$-orbit of embeddings $E_6 \to E_8$ with
orthogonal root system $A_2$, and a unique orbit of embeddings
$A_2 \to E_8$ with orthogonal $E_6$. The authors state explicitly: “This
result is presumably folklore, but we could not find any reference,” and
cite King’s table for the corresponding sublattice orbits. This is strong
evidence that the transitivity/complementarity layer is folklore-grade
classical, however hard it is to pin to a single old reference.

## 2. Totaro and “index 1120”: a false lead to correct

**Totaro, “Splitting fields for $E_8$-torsors,”** *Duke Mathematical
Journal* 121(3) (2004), 425–455, DOI: 10.1215/S0012-7094-04-12132-3.
https://projecteuclid.org/euclid.dmj/1078170755

The theorem is that every $E_8$-torsor splits over an extension of degree
dividing $2^6\cdot 3^2\cdot 5 = 2880$, and this is optimal. There is **no
index-1120 statement** in the abstract/theorem, and a targeted search for
“1120 Totaro E8” returned nothing connecting the two numbers. The companion
paper, Totaro, “The torsion index of $E_8$ and other groups”
(https://math.ucla.edu/~totaro/papers/public_html/torsione8.pdf), likewise
centres on $t(E_8)=2880$; its Weyl-group index is $[W_G : W_H]$ for
maximal-rank subgroups $H$ (Euler characteristic of $G/H$), which for
$E_6A_2$ is $2240$, not $1120$. Chernousov’s “Another proof of Totaro’s
theorem on $E_8$-torsors,” *Canadian Mathematical Bulletin* 49(2) (2006),
196–202, DOI: 10.4153/CMB-2006-020-5, confirms the original proof used
“an analysis of the subgroup structure of the Weyl group of type $E_8$”
but again the operative number is $2880$
(https://www.cambridge.org/core/services/aop-cambridge-core/content/view/05AEC2027593C7D200A83C8596D177FE/S0008439500004628a.pdf/another_proof_of_totaros_theorem_on_e8torsors.pdf).

Conclusion: do not cite Totaro for the 1120. Cite Douglass–Pfeiffer–Röhrle
Table 5 (and, for folklore status, Chenevier–Taïbi). Totaro is relevant
only as evidence that $W(E_8)$ subgroup structure was being mined in print
by 2004.

## 3. Association-scheme machinery: Bannai school

- **Bannai–Ito, *Algebraic Combinatorics I: Association Schemes***
  (Benjamin/Cummings, 1984), ISBN 9780805304909. The standard reference for
  eigenmatrices (“character tables”), multiplicities, orthogonality
  relations, and the orbital construction: orbitals of a transitive group
  action form an association scheme, commutative iff the permutation
  character is multiplicity-free.
- **Tanaka, “On some relationships among the association schemes of finite
  orthogonal groups acting on hyperplanes”** (2001, adviser E. Bannai).
  https://hajimetanaka.org/docs/master.pdf
  States the subscheme definition and: “Bannai [1, Lemma 1] showed that any
  subscheme of a given commutative association scheme is obtained by
  partitioning its character table into appropriate blocks”; also the
  orbital construction and the multiplicity-free criterion (citing
  Bannai–Ito p. 49, Theorem 1.4, and p. 53, Example 2.1). This is the
  “Bannai subschemes” item: it is a general lemma about fusions, not a
  source for the $E_8$–$E_6$ parameters.
- **Bannai–Song, “Character tables of fission schemes and fusion schemes,”**
  *European Journal of Combinatorics* 14(5) (1993), 385–396,
  DOI: 10.1006/eujc.1993.1043. Fusion/fission character-table control in
  general; its worked example is $G_2(q)$ / $O_7(q)$, not $E_8$.
- **Song–Tanaka, “Group-case commutative association schemes and their
  character tables,”** arXiv:0809.0748. https://arxiv.org/abs/0809.0748
  Survey of the Bannai programme: collect group-case (Schurian) primitive
  commutative schemes from maximal subgroups of finite simple groups and
  compute their character tables; commutativity $\iff$ multiplicity-free
  permutation character; primitive $\iff$ maximal point stabilizer. Note
  for our case: every nontrivial relation graph of the 1120 scheme is
  connected (verified computationally in this package), so there is no
  nontrivial block system: the action is primitive and the index-1120
  point stabilizer (order 622080) is maximal in $W(E_8)$. The scheme
  therefore falls inside the scope of primitive group-case lists in
  principle; its absence from the tables found in this search should not
  be explained by imprimitivity. (An earlier draft of this audit asserted
  the opposite; the connectivity computation refutes it.)
- **Martin–Tanaka, “Commutative association schemes,”** *European Journal
  of Combinatorics* 30 (2009), 1497–1525 (preprint:
  https://arxiv.org/pdf/0811.2475). Survey: Bose–Mesner algebra of a
  transitive action = centralizer (Hecke) algebra; commutative iff the
  permutation representation is multiplicity-free; eigenmatrices =
  zonal spherical functions.

## 4. Exact prior public statement found (non-peer-reviewed)

**TFPT Knowledge Atlas, “Complete E6 orbital algebra with five irreducible
components.”**
https://www.fixpoint-theory.com/results?search=finding%3Ae8-cut-five-orbital-incidence-algebra-complete

Verbatim substance: “The actual Weyl action is transitive on 1120 E6 cuts.
An explicit stabilizing E6/A2 reflection subgroup is transitive on each
intersection class: D5 with 81, D4 with 270, A4 with 648, A2+A2 with 120
neighbours. Including equality these are the full five orbitals. All 125
structure constants yield the commutative full commutant. Normalized
primitive idempotents have ranks 1, 35, 84, 300, 700, proving the complete
irreducible Weyl decomposition.” Scope note on the page: regular
$A_2$-normal $E_6$ root cuts in standard $E_8$ under the Weyl action, not
arbitrary Lie-subalgebra embeddings. Cited evidence:
`experiments/theory-contracts/e-series-incidence-algebra-20261024/THEOREMS.txt`
lines 57–89, with a SHA-256 fingerprint on the page; search index dated the
page “49 days ago” relative to 2026-12-27.

Assessment: this matches the audited valencies exactly, names the four
non-identity intersection types ($D_5, D_4, A_4, A_2{+}A_2$), asserts
commutativity/full commutant and all 125 structure constants, and gives the
same multiplicity multiset $\{1,35,84,300,700\}$. It does **not**, on the
page checked, print the eigenmatrix. It is not peer-reviewed and its
provenance/verification standard is unclear, so it should be cited as a
prior public statement to be checked, not as established literature — but
it is enough to forbid “first computation of the orbitals” language until
its full text and date are examined.

## 5. The $O_8^+(2)$ angle

$W(E_8)$ has order $696729600 = 2^{14}\cdot 3^5\cdot 5^2\cdot 7$ and, in
Atlas notation, structure $2.O_8^+(2).2$, where $O_8^+(2)$ denotes the
simple group $\mathrm{P}\Omega_8^+(2)$ of order $174182400$ (GAP Character
Table Library entry:
http://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/O8+(2).html).
See e.g. Jouve–Kowalski–Zywina, “An explicit integral polynomial whose
splitting field has Galois group $W(E_8)$,” *Journal de Théorie des
Nombres de Bordeaux* 20 (2008), 761–782:
https://jtnb.centre-mersenne.org/item/10.5802/jtnb.649.pdf
(“in Atlas notation … the group $2\cdot O_8^+(2)\cdot 2$”). Note the
correction to the audit prompt: $O_8^+(2).S_3$ is the full automorphism
group of the simple group (triality), **not** $W(E_8)$; $W(E_8)$ maps onto
$O_8^+(2).2$ with kernel $\{\pm I\}$. Since $-I$ fixes every root subsystem,
the 1120-point action factors through $O_8^+(2).2$ with stabilizer of order
$311040$.

The Bannai-school orthogonal-group schemes are a different family:
**Bannai–Shen–Song, “Character tables of the association schemes of finite
orthogonal groups acting on the nonisotropic points,”** *Journal of
Combinatorial Theory, Series A* 54 (1990), 164–200,
DOI: 10.1016/0097-3165(90)90029-v; and Tanaka’s hyperplane schemes for
$GO_{2m+1}(q)$, $q$ even (§3). Those are actions on points/hyperplanes of
a finite orthogonal geometry, with parameters polynomial in $q$. No source
found identifies the 1120-point $E_6$-subsystem scheme with a member of
that family at $q=2$ (the natural $O_8^+(2)$ geometries have 120 / 135
points of the two types in $\Lambda/2\Lambda$, not 1120), so the
$O_8^+(2)$ connection should be presented as “same group, character table
available in GAP/Atlas,” not as “a known Bannai orthogonal scheme.” That
character-table availability is precisely why the eigenmatrix is a routine
computation in principle: induced trivial character from the stabilizer +
spherical-function evaluation.

## 6. Searches run (negative results recorded honestly)

Exact-parameter searches, all on 2026-12-27, none returning a peer-reviewed
match for the scheme or eigenmatrix:

- `"81, 270, 648, 120" association scheme` — no relevant hit.
- `"1, 81, 270, 648, 120" E8` — no relevant hit.
- `"1120" association scheme 5-class valencies` — no relevant hit.
- `"1120 points" "association scheme"` — no relevant hit.
- `"E6" "1120" "association scheme"` — no relevant hit.
- `"multiplicities" "1, 35, 84, 700, 300" association` — no relevant hit.
- `"33" "30" "-24" "-40" eigenmatrix association scheme` — no relevant hit.
- `"1120" "Totaro" E8` — no connection found (see §2).
- `"D5" "81" "D4" "270" "A4" "648" E6 E8 orbitals` and
  `"five orbitals" E6 E8 Weyl 1120` — the TFPT page of §4 (exact match),
  plus Chenevier–Taïbi.
- `"1120" "E6" subsystems E8 Weyl`, `W(E8) action E6 subsystems 1120` —
  Douglass–Pfeiffer–Röhrle Table 5 and the TFPT page.
- `Bannai association schemes subschemes Weyl groups exceptional`,
  `exceptional Weyl group orbital association scheme E8 E7 E6 Bannai`,
  `"O8+(2)" association scheme` — Bannai-school general theory and
  orthogonal-group families (§§3, 5); no exceptional-Weyl orbital table
  containing this scheme.

Limitations: web search only; no MathSciNet/zbMATH full-text search, no
access to paywalled full texts beyond abstracts/first pages, no check of
GAP/CHEVIE output, and the TFPT underlying `THEOREMS.txt` was not retrieved.
Book-length tables (Carter, *Finite Groups of Lie Type*; Atlas of Finite
Groups, pp. 85–87 for $O_8^+(2)$) were not inspected page-by-page.

## 7. Known vs. potentially novel, item by item

| Item | Status |
|---|---|
| 1120 conjugate $E_6$ (resp. $A_2$) subsystems in $E_8$; transitivity | Known; tabulated (Douglass–Pfeiffer–Röhrle 2013, Table 5); folklore per Chenevier–Taïbi 2026 |
| $E_6^\perp = A_2$ complementarity | Classical (Borel–de Siebenthal / Dynkin); Table 1 of Chenevier–Taïbi |
| Orbitals form an association scheme; commutativity $\iff$ multiplicity-free | Standard (Bannai–Ito 1984; Martin–Tanaka 2009) |
| Subscheme/fusion control by character-table blocks | Standard (Bannai’s lemma, via Tanaka 2001; Bannai–Song 1993) |
| $W(E_8) = 2.O_8^+(2).2$; character table in Atlas/GAP | Known (Atlas pp. 85–87; Jouve–Kowalski–Zywina 2008) |
| Five orbitals, sizes $1,81,270,648,120$, intersection types $D_5,D_4,A_4,A_2{+}A_2$ | Stated publicly with exactly these numbers on the TFPT page (source path dated 2026-10-24); not found in peer-reviewed print in this search |
| Multiplicities $\{1,35,84,300,700\}$; commutativity; 125 structure constants | Same TFPT statement; also derivable from known character table + stabilizer |
| Explicit eigenmatrix as supplied | Not located in any source checked; potentially unpublished in print, but a routine computation from known data — at most a presentational/tabular contribution |
| Intersection numbers, Krein parameters, primitive idempotents in closed form | Not located; TFPT asserts structure constants exist in its source file — must check before claiming |

## 8. Recommended claim language

Safe: “We give an explicit treatment of the rank-5 association scheme (4-class in Bannai–Ito convention) orbital
association scheme of $W(E_8)$ on its 1120 conjugate $E_6$ root subsystems
(equivalently $A_2$ subsystems), with valencies $(1,81,270,648,120)$,
multiplicities $(1,35,84,700,300)$, and eigenmatrix [as supplied]. The
1120 count is classical (Douglass–Pfeiffer–Röhrle, Table 5); the orbital
decomposition has been stated publicly before [TFPT citation, with date];
we are not aware of the eigenmatrix having been tabulated in the
peer-reviewed literature, and we do not claim priority for the scheme
itself.”

Unsafe / unsupported: “new association scheme,” “first computation,”
“Totaro’s index-1120 subgroup,” “5-class” without the counting convention,
“E6 centralizers” without specifying the ambient group, and any
identification with Bannai’s finite-orthogonal-group schemes.

## 9. Follow-ups before any public claim

1. Retrieve and date-check the TFPT `THEOREMS.txt` (lines 57–89) and
   compare its structure constants/eigen-data with the supplied eigenmatrix.
2. Recompute independently via GAP/CHEVIE: character table of $W(E_8)$,
   fusion from the index-1120 stabilizer, induced trivial character,
   spherical functions; confirm eigenmatrix row order vs. multiplicities
   $(1,35,84,700,300)$ and identify the five irreducibles in Carter
   notation $\phi_{d,e}$.
3. Cross-check the maximality of the index-1120 stabilizer (proved here
   via relation-graph connectivity) against Atlas maximal-subgroup lists
   for $O_8^+(2).2$, and determine the full automorphism group of the
   scheme, which this package leaves open.
4. Search MathSciNet/zbMATH for “1120” + “association scheme” and for
   orbital schemes of exceptional Weyl groups, which web search may miss.

## Classical sources added (2026-12-28 prior-art audit)

Explicit finite tables, not located in the literature searched on 2026-12-28; novelty conditional. Subsystem counts and branching rules are classical (Douglass–Pfeiffer–Röhrle 2013, Table 5) and are credited, not claimed. No physics claim is proved by this mathematics. The five orbitals were stated publicly before (TFPT Knowledge Atlas, 2026-10-24); novelty is conditional and no priority is claimed for them.

- A. Borel, J. de Siebenthal, *Les sous-groupes fermés de rang maximum
  des groupes de Lie clos*, Comment. Math. Helv. 23 (1949), 200–221.
- Dynkin (1952), regular/maximal semisimple subalgebras (E8 list
  includes D8, A8, E6+A2), as attributed in arXiv:1003.5823, appendix.
- R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio
  Math. 25 (1972), 1–59.
- J. M. Douglass, G. Pfeiffer, G. Röhrle, "On reflection subgroups of
  finite Coxeter groups," *Communications in Algebra* 41 (2013),
  2574–2592. DOI:10.1080/00927872.2012.661005; arXiv:1101.5893.
- R. Lawther, M. W. Liebeck, G. M. Seitz, *Fixed point spaces in
  actions of exceptional algebraic groups*, Pacific J. Math. 205(2)
  (2002).
- M. W. Liebeck, G. M. Seitz, *The maximal subgroups of positive
  dimension in exceptional algebraic groups*, Mem. Amer. Math. Soc.
  169, no. 802 (2004).
