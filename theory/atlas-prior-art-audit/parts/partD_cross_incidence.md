# Part D — Prior-art audit: cross-incidence Missions 001–003 (A8×D8, A8×E6, D8×E6)

Audit date: 2026-12-28. Scope: ONLY `crew6066_a8d8` (Mission 001),
`crew6067_a8e6` (Mission 002), `crew6068_d8e6` (Mission 003) — exact
`THEOREM.md` / `PAPER.md` / `REPORT.md` in each. No frozen file was edited,
nothing was contacted or pushed. Imported lemmas (Crew 6064/6065 chain
identities, Paper 11 / Crew 6023 E6 census, within-family eigenmatrices) are
treated as dependencies, not re-audited here.

## Verdict in one paragraph

The three families, their sizes (960 A8, 135 D8, 1,120 E6), their single
W(E8)-orbit status, and the counts of every distinct intersection type that
appears are classical and in print — most compactly in Douglass–Pfeiffer–
Röhrle, Table 5 (2013), which lists reflection-subgroup conjugacy classes of
W(E8) with class sizes. What was **not located** in the searched literature is
the explicit cross table itself: which intersection types occur between two
named families, with what frequencies, that each type is one W(E8)-orbit on
cross pairs (equivalently, the double-coset count for the two stabilizers),
and the resulting common-neighbour coefficients and incidence-operator
spectra. Those are therefore **candidate-new as stated** (types/frequencies/
orbit count) or **candidate-new only as packaged/certified** (coefficients,
spectra, partner censuses, certificates), with a high folklore risk: the same
numbers are a standard finite computation from classical data (subsystem
enumeration, or GAP/CHEVIE double cosets / permutation characters, available
since the 1990s), so "not in print" must never be upgraded to "first" or
"unknown to specialists." Regularity, common-neighbour constancy, Gram-matrix
form, and Schurian/intertwining language are formal consequences of
transitivity and orbital theory — known in substance. No physics claim is
made in any of the three packages, and none is assessed here.

## Classification counts (35 claim rows)

| Classification | Rows |
|---|---:|
| CLASSICAL/KNOWN | 4 |
| KNOWN IN SUBSTANCE | 10 |
| CANDIDATE-NEW AS STATED | 6 |
| CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | 8 |
| UNRESOLVED | 2 |
| OVERCLAIMED/NEEDS CORRECTION | 5 |
| **Total** | **35** |

## Separation: mathematics / certificate / physics

- **Mathematics.** Core candidate-new content is exactly six rows: the three
  type-and-frequency censuses (1.1, 2.1, 3.1) and the three single-orbit
  statements (1.4, 2.4, 3.4). Everything else mathematical is either
  classical, a formal consequence of those rows plus transitivity, or an
  algebraic consequence of those rows plus the imported within-family
  eigenmatrices.
- **Certificate.** The generator/verifier/adversarial packages are new
  artifacts and genuinely useful receipts (exact arithmetic, independent
  verifier, corruption suite, byte-identical regeneration). That is a
  packaging/certification contribution, not mathematical novelty: exact
  subsystem enumeration and orbital computation are standard (DPR used
  GAP+CHEVIE for the reflection-subgroup classification). Certificate claims
  were read as stated in THEOREM/REPORT, not re-run in this audit.
- **Physics.** All three packages explicitly make no physical claim. Any
  Crystal Prism significance of ranks 85/785/85, singular values, or
  eigenspace annihilation is outside these theorems and is UNRESOLVED here
  (row C7); it must not be cited as following from Missions 001–003.

## Why so much is formal (the derivation the papers should state)

Each family is a single W(E8)-orbit (classical, row C2), and intersection
type is W-invariant. Hence, *given* a type list: (i) degrees are automatically
regular on both sides; (ii) each cross relation is a union of W-orbitals on
cross pairs, i.e. a relation in the Schurian coherent configuration of the
intransitive action on the disjoint union of the two families; (iii) for any
W-invariant cross relation with incidence matrix B, BBᵀ and BᵀB are
W-invariant, hence constant on within-family orbitals — so common-neighbour
constancy and the Gram formulas' *form* are automatic once the within-family
relations are the orbitals (imported schemes); (iv) B is a W-intertwiner
between the two permutation representations, so its rank/spectrum are
constrained by the common irreducible constituents (permutation-character
theory: Frame/Carter character table of W(E8), CHEVIE induction tables).
The genuinely computed inputs are the type list, the orbit count (double
cosets of the two stabilizers), and the numerical coefficients. This is why
degrees/constancy/language rows are KNOWN IN SUBSTANCE while coefficients and
spectra are only packaged-new: they are consequences, computed and certified
here, of the census rows plus imported eigenmatrices.

Stabilizer note (for correct double-coset phrasing): |W(E8)| = 696,729,600.
Stabilizer orders are 696,729,600/960 = 725,760 = 2·|W(A8)| for A8 (normalizer
has the extra Z2, cf. Lawther–Liebeck–Seitz Prop. 1.1: A8 with M/M0 = Z2),
696,729,600/135 = 5,160,960 = |W(D8)| for D8, and 696,729,600/1,120 = 622,080
= 2·|W(A2)|·|W(E6)| for the E6 family (A2E6 with M/M0 = Z2). Cross-orbit
counts are double cosets of these stabilizers, not of the bare Weyl subgroups
W(A8), W(E6).

## Verified prior-art sources used

Only sources actually opened or returned with the quoted content in search
results on 2026-12-28 are cited. No citation below was invented; bibliographic
details are as returned by the sources themselves.

1. **Borel–de Siebenthal (1949)** — maximal-rank / maximal closed subsystems.
   A. Borel, J. de Siebenthal, *Les sous-groupes fermés de rang maximum des
   groupes de Lie clos*, Comment. Math. Helv. 23 (1949), 200–221 (citation as
   given in DPR reference list and in Moroianu–Semmelmann). E8 maximal
   semisimple maximal-rank types: D8, A8, A4×A4, E6×A2, E7×A1 (opened:
   https://en.wikipedia.org/wiki/Borel%E2%80%93de_Siebenthal_theory ).
2. **Dynkin (1952)** — regular/maximal semisimple subalgebras; E8 list
   D8, A8, A7+A1, A5+A2+A1, 2A4, D5+A3, E6+A2, E7+A1 as maximal semisimple
   regular subalgebras (search-result text of arXiv:1003.5823 appendix,
   attributing the list and procedure to Dynkin; also de Graaf,
   arXiv:1004.1972, on Dynkin's classification and its corrections).
   Note the Dynkin list is wider than Borel–de Siebenthal's because it
   includes non-maximal-rank regular types such as A7+A1, D5+A3.
3. **Douglass–Pfeiffer–Röhrle (2013)** — the single most damaging prior-art
   source for novelty, and the papers do not cite it. J. M. Douglass,
   G. Pfeiffer, G. Röhrle, *On reflection subgroups of finite Coxeter groups*,
   Comm. Algebra 41(7) (2013), 2574–2592, doi:10.1080/00927872.2012.661005,
   arXiv:1101.5893 (bibliographic details from the author's publication page;
   full text opened: https://maths.nuigalway.ie/research/Preprints/2011/IRL-GLWY-2011-002.pdf ).
   It classifies reflection subgroups up to conjugacy (Carter's procedure via
   Borel–de Siebenthal; computed with GAP+CHEVIE). Table 5 (W(E8)) gives, in
   particular: D8 class size 135; A8 class size 960; E6 class size 1,120;
   A2 class size 1,120; A2E6 class size 1,120; A7 two classes, sizes 8,640
   (A7′′) and 4,320 (A7′); A3A4 size 120,960; A5 size 40,320; A1A4 size
   241,920; A2³ size 44,800; D5 size 7,560; A1A5 two classes, sizes 40,320
   (A5+A1′) and 120,960 (A5+A1′′). Table 3 (W(E6)) gives D5 class size 27
   inside E6. Reflection subgroups of W(E8) correspond to root subsystems, so
   these class sizes are exactly the subsystem counts used below.
4. **Lawther–Liebeck–Seitz (2002)** — R. Lawther, M. W. Liebeck, G. M. Seitz,
   *Fixed point spaces in actions of exceptional algebraic groups*, Pacific
   J. Math. 205(2) (2002) (opened: https://msp.org/pjm/2002/205-2/pjm-v205-n2-p05-s.pdf ).
   Prop. 1.1: maximal subsystem subgroups of E8 include A1E7, D8, A8 (M/M0 =
   Z2), A2E6 (M/M0 = Z2), D4D4, A4A4, etc.; Prop. 1.2: order-3 centralizers
   A8 and A2E6; Prop. 1.3: double-coset bound |W(D)\W(G)/W(M)| — the standard
   framing for relative position of subsystem subgroups.
5. **Liebeck–Seitz (2004)** — M. W. Liebeck, G. M. Seitz, *The maximal
   subgroups of positive dimension in exceptional algebraic groups*, Mem.
   Amer. Math. Soc. 169, no. 802 (2004) (bibliographic details from search
   results; maximal maximal-rank list for E8: D8, A1E7, A8, A2E6, A4A4, as
   reproduced in Testerman's 2012 slides, search-result text). The memoir
   itself was not opened; only its statement as reproduced elsewhere is used.
6. **Carter / Frame** — conjugacy classes and character table of W(E8):
   R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio Math. 25
   (1972), 1–59 (search-result text; states W(E6), W(E7), W(E8) classes and
   character tables were determined by Frame). Permutation characters of
   reflection subgroups are computable in CHEVIE (`InductionTable`,
   `ReflectionSubgroup`; GAP forum answer, 1997, search-result text:
   https://www.gap-system.org/ForumArchive/Luebeck.1/Frank.1/Re__Perm.7/1.html ).
7. **Schurian coherent configurations** — orbitals of a permutation group
   form a coherent configuration, Schurian by definition; homogeneous case =
   association scheme (search-result texts: arXiv:2112.02911 introduction;
   Ustimenko–Woldar, Australas. J. Combin. 67(2) (2017), 166–202, on
   Chevalley-type coherent configurations from orbitals). Bannai–Ito and
   Delsarte, already cited in Mission 001, are the standard scheme references.
8. **135 D8 decompositions** — also in elementary form: the 112+128 root
   split has exactly 135 realizations (Madore's E8 page, search-result text:
   http://www.madore.org/~david/math/e8w.html ); stabilizer of a D8 sublattice
   has index 135 and is W(D8) (Kulkarni, arXiv:2109.14106, search-result
   text). 1,120 A2 subsystems of E8 likewise in print (Lemma 5.8 of the
   cubic-fourfold paper returned in search, arXiv:2509.22491 as returned).

Excluded as prior art: the programme's own GitHub/Academia pages returned by
search (self-citation, not prior art); 2026 `srfp311t1.com` preprints returned
repeatedly (unverified, and their "2025 A8¹" is the A1⁸ orthogonal-frame
family, a different object — a live confusion risk if cited); generic
number-theory/combinatorics hits on exact integers (8,640, 80,640, 30,240)
with no E8 subsystem content.

## Claim rows

### Common to Missions 001–003

| ID | Material claim (as stated) | Classification | Basis |
|---|---|---|---|
| C1 | A8, D8 are maximal subsystems of E8; E6 occurs as the A2-complement factor of maximal A2×E6; branchings/classical subsystem theory credited | CLASSICAL/KNOWN | Borel–de Siebenthal 1949; Dynkin 1952; Lawther–Liebeck–Seitz Prop. 1.1; Liebeck–Seitz 2004 list. E6 alone is rank 6, not maximal — see corrections |
| C2 | Exactly 960 A8, 135 D8, 1,120 E6 (A2-orthogonal) subsystems; each family one W(E8)-orbit | CLASSICAL/KNOWN | DPR 2013 Table 5 class sizes 960 / 135 / 1,120 (and A2, A2E6 also 1,120); 135 also Madore/Kulkarni as returned |
| C3 | Root incidence: each root in 288 A8, 63 D8, 336 E6 subsystems | KNOWN IN SUBSTANCE | Double counting from C2: 960·72/240, 135·112/240, 1120·72/240; transitivity on roots classical |
| C4 | Family completeness imported as named lemmas (Crew 6064/6065 chains, Paper 11/Crew 6023) | CLASSICAL/KNOWN | Completeness/conjugacy already follows from Borel–de Siebenthal + DPR Table 5; the imported chain identities are an alternative internal proof, not needed for the fact. (Their internal correctness is outside this audit's scope.) |
| C5 | Within-family association schemes and eigenmatrices imported (Crews 6064/6065, E6 scheme package); spectra of B read off them | UNRESOLVED | Dependency not audited here and exact eigenmatrices not located in searched literature. In substance the permutation characters are classical/computable (Frame/Carter table, CHEVIE induction), so this is an audit-scope gap, not evidence of novelty |
| C6 | Exact certificate + independent verifier + adversarial corruption suite; byte-identical regeneration; verifier never reads manifest | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | New artifacts/receipts; method is standard exact enumeration (cf. DPR GAP+CHEVIE). Read as stated, not re-run in this audit |
| C7 | No physics claim; (implicit) Atlas significance for Crystal Prism | UNRESOLVED | Explicit no-claim is correct and credited. Any physical significance of ranks/spectra is not established by these theorems and was not assessed |
| C8 | "First cross-incidence census / first proved connection" (001 REPORT); "three largest families / every road between them" (003 PAPER §6, REPORT) | OVERCLAIMED/NEEDS CORRECTION | "First" unqualified contradicts the packages' own conditional-novelty scope; E7×A1 (128 roots) and A4×A4 families are omitted, so "three largest / every road" is false as stated. Qualify to "first in this programme, among the A8/D8/E6 families" |
| C9 | Verifier "proving A8 completeness by orbit under all 240 root reflections" (002 PAPER §2; cf. 003 PAPER §2, §5) | OVERCLAIMED/NEEDS CORRECTION | An orbit computation alone proves existence/transitivity, not completeness; completeness rests on the imported chain identity (as THEOREM.md correctly states). PAPER wording must match THEOREM |
| C10 | Reference lists as the prior-art record (001: Bourbaki, Humphreys, Delsarte, Bannai–Ito, own packages; 002/003: own packages + Bourbaki/Humphreys, 003 + Bannai–Ito) | OVERCLAIMED/NEEDS CORRECTION | Omits Borel–de Siebenthal, Dynkin, Carter, DPR 2013, Lawther–Liebeck–Seitz, Liebeck–Seitz — i.e. the sources that already contain C1/C2 and every distinct-set count. A reader cannot judge novelty from the lists as printed |

### Mission 001 — A8×D8 (crew6066_a8d8)

| ID | Material claim | Classification | Basis |
|---|---|---|---|
| 1.1 | All 129,600 pairs intersect in A7 (56 roots, 8,640 pairs) or A4+A3 (32 roots, 120,960 pairs); no other type; both rank 7 | CANDIDATE-NEW AS STATED | No cross table located in searched sources. Not a corollary of the maximal-subsystem list alone; it is the double-coset/subsystem computation. High folklore risk (standard computation since GAP/CHEVIE) |
| 1.2 | Degrees 9/126 per A8, 64/896 per D8, perfectly regular | KNOWN IN SUBSTANCE | Formal from 1.1 frequencies + transitivity (C2); arithmetic 960·9 = 135·64 = 8,640 |
| 1.3 | All 8,640 A7 and all 120,960 A4+A3 intersection sets distinct; intersection determines pair | KNOWN IN SUBSTANCE | Distinct counts are DPR Table 5 class sizes (A7′′ 8,640; A3A4 120,960); multiplicity 1 is frequency ÷ distinct count, given 1.1. Exhaustion of those classes is part of 1.1, not of this row |
| 1.4 | Each type a single W(E8)-orbit on cross pairs (8,640 / 120,960); two relations, no splitting | CANDIDATE-NEW AS STATED | Double-coset count = 2 for stabilizers of orders 725,760 and 5,160,960; not located in print. Same folklore caveat as 1.1 |
| 1.5 | Common A7-neighbour counts 3/1/0 (A8 pairs, by A5+A2/A3+A3/A2³) and 8/0 (D8 pairs, by A7/D4×D4); Gram formulas BᵀB, BBᵀ | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Constancy on relations is formal (orbital theory); the coefficient values are computed consequences of 1.1/1.4 + imported within-family relations |
| 1.6 | Gram eigenvalues 576¹, 96⁸⁴; rank 85; singular values 24, 4√6; nullities 875/50; annihilates 175-, 700-, 50-dim eigenspaces | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Algebraic consequence of 1.5 + imported eigenmatrices (C5). Eigenspace dimensions are W(E8) irrep dimensions in the permutation characters — classical in substance, exact package new |
| 1.7 | Partner geometry: 9 A7 partners of an A8 pairwise meet in A7; 126 others split 4,095/3,780; adjacent–nonadjacent 630/504; 64 partners of a D8 split 1,120/896, never A2³ | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Finer census consequences of the same computation; not located in print, not independent theorems |
| 1.8 | "Schurian: two relations"; B "intertwines the two schemes", "maps one family's scheme into the other's" | KNOWN IN SUBSTANCE | True in the coherent-configuration / permutation-representation sense (orbitals; B a W-intertwiner). Wording needs the two-sort qualifier — see corrections; B does not intertwine individual relation matrices of the two schemes, which have no canonical pairing |
| 1.9 | A7 intersections presented without class distinction (8,640 distinct A7 sets) | OVERCLAIMED/NEEDS CORRECTION | E8 has two A7 subsystem classes: A7′′ (8,640, the one occurring here) and A7′ (4,320) (DPR Table 5). As printed a reader may take 8,640 as all A7 subsystems; total is 12,960. Name the class |

### Mission 002 — A8×E6 (crew6067_a8e6)

| ID | Material claim | Classification | Basis |
|---|---|---|---|
| 2.1 | All 1,075,200 pairs intersect in A5 (30 roots, 80,640), A4+A1 (22, 725,760), or A2+A2+A2 (18, 268,800); no other type | CANDIDATE-NEW AS STATED | No cross table located; double-coset computation for stabilizers 725,760 / 622,080. Folklore caveat as 1.1 |
| 2.2 | Degrees 84/756/280 per A8; 72/648/240 per E6 | KNOWN IN SUBSTANCE | Formal from 2.1 + transitivity |
| 2.3 | Distinct sets 40,320 / 241,920 / 44,800, each from exactly 2 / 3 / 6 pairs | KNOWN IN SUBSTANCE | DPR Table 5: A5 40,320; A1A4 241,920; A2³ 44,800 — each a single class, so these are all subsystems of those types; multiplicities are frequency ÷ distinct count given 2.1 |
| 2.4 | Each of three relations a single W(E8)-orbit on cross pairs | CANDIDATE-NEW AS STATED | Double-coset count = 3; not located in print. Folklore caveat as 1.1 |
| 2.5 | Common A5-neighbour counts 84/21/8/3 (A8 side), 72/16/0/5/12 (E6 side, incl. exact 0 for 24-root/D4-meeting pairs); Gram formulas | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Constancy formal; values (including the zero) computed consequences of 2.1/2.4 + imported relations |
| 2.6 | Gram eigenvalues 6048¹, 588⁸⁴, 36⁷⁰⁰; rank 785; singular values 12√42, 14√3, 6; nullities 175 / 335 | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Consequence of 2.5 + imported eigenmatrices (C5) |
| 2.7 | "Schurian with three relations"; B intertwines schemes, annihilates exactly the 175- and 335-dim eigenspaces "with no counterpart" | KNOWN IN SUBSTANCE | Orbital/intertwiner formalism as 1.8; "no counterpart" = irrep absent from the other permutation character. Needs two-sort qualifier |

### Mission 003 — D8×E6 (crew6068_d8e6)

| ID | Material claim | Classification | Basis |
|---|---|---|---|
| 3.1 | All 151,200 pairs intersect in D5 (40 roots, 30,240 pairs) or A5+A1 (32 roots, 120,960 pairs); no other type | CANDIDATE-NEW AS STATED | No cross table located; double-coset computation for stabilizers 5,160,960 / 622,080. Folklore caveat as 1.1 |
| 3.2 | Degrees 224/896 per D8; 27/108 per E6 | KNOWN IN SUBSTANCE | Formal from 3.1 + transitivity |
| 3.3 | Distinct sets: 7,560 D5 (each from 4 pairs), 40,320 A5+A1 (each from 3 pairs) | KNOWN IN SUBSTANCE | DPR Table 5: D5 7,560 (single class — "full D5 census" is classical, not Paper 11's alone); A5+A1′ 40,320. Multiplicities from 3.1 |
| 3.4 | Each relation a single W(E8)-orbit on cross pairs (30,240 / 120,960) | CANDIDATE-NEW AS STATED | Double-coset count = 2; not located in print. Folklore caveat as 1.1 |
| 3.5 | Common D5-neighbour counts 224/56/32 (D8 side), 27/11/3/5/9 (E6 side); Gram formulas | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Constancy formal; values computed consequences of 3.1/3.4 + imported relations |
| 3.6 | Gram eigenvalues 6048¹, 288⁸⁴; rank 85; singular values 12√42, 12√2; nullities 50 / 1,035; rank/top-singular-value echoes of Missions 001/002 | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Consequence of 3.5 + imported eigenmatrices (C5). The "echoes" are shared irrep constituents (1, 84) and degree arithmetic, not independent structure |
| 3.7 | Each E6 contains 27 D5 subsystems; every D5 in an E6 lies in a D8 (27 D5-partners per E6) | CLASSICAL/KNOWN | 27 = DPR Table 3 D5 class size in W(E6) (27 lines/D5s in E6, classical). That all 27 occur as D8∩E6 is part of census 3.1/3.2 |
| 3.8 | A5+A1 intersections presented without class distinction (40,320 distinct sets) | OVERCLAIMED/NEEDS CORRECTION | Two A5+A1 classes in E8: A5+A1′ (40,320, occurring here) and A5+A1′′ (120,960) (DPR Table 5); total 161,280. Name the class, as in 1.9 |
| 3.9 | "Schurian with two relations"; B intertwines D8/E6 schemes, annihilates exactly the eigenspaces "the other family cannot see"; "151,200 relationships carry only 85 dimensions of independent information" | KNOWN IN SUBSTANCE | Orbital/intertwiner formalism as 1.8. Last phrase is rank of one chosen relation matrix, not of the full cross structure (the A5+A1 relation is J−B, same rank — fine, but say so) |

## Corrections required (consolidated, for the parent — no frozen file edited)

1. **Cite the actual prior art** in all three papers: Borel–de Siebenthal
   1949; Dynkin 1952; Carter 1972 (and Frame's W(E8) character table);
   Douglass–Pfeiffer–Röhrle 2013, Table 5; Lawther–Liebeck–Seitz 2002,
   Props. 1.1–1.3; Liebeck–Seitz 2004. State plainly that family counts,
   conjugacy, and every distinct-intersection count are already in DPR
   Table 5, so the candidate-new residue is the cross table + orbit count +
   coefficients/spectra as an explicit certified package.
2. **Name the split classes:** Mission 001 intersections are A7′′ (8,640 of
   12,960 A7 subsystems); Mission 003 intersections are A5+A1′ (40,320 of
   161,280). Mission 002's types are single-class, which is worth stating.
3. **Remove/qualify "first" and "three largest families / every road"**
   (C8). Safe form: "first cross-incidence census in this programme,
   connecting the A8, D8, and E6 families; novelty of the explicit table is
   conditional." E7×A1 and A4×A4 bridges remain open even inside the Atlas.
4. **Fix verifier-completeness wording** in 002/003 PAPER (C9) to match
   THEOREM: orbit BFS rebuilds the family; completeness is the imported
   chain identity (or, alternatively, Borel–de Siebenthal/DPR).
5. **Terminology:** (a) "E6 centralizers" — define once as roots orthogonal
   to an A2 subsystem, i.e. the E6 factor of a maximal A2×E6; centralizer of
   an order-3 element can also be A8 (Lawther–Liebeck–Seitz Prop. 1.2), so
   the bare word invites confusion. E6 alone is not a maximal subsystem.
   (b) "Schurian" — say "Schurian coherent configuration on the disjoint
   union of the two families (two/three cross relations)", not association
   scheme. (c) "Intertwines the schemes" — say B intertwines the two
   permutation representations and BBᵀ, BᵀB lie in the respective
   Bose–Mesner algebras; B does not pair individual relation matrices.
   (d) "Annihilates exactly the eigenspaces the other family cannot see" —
   tie to common irreducible constituents of the permutation characters.
6. **State the formal derivation** (transitivity ⇒ regularity, constancy,
   Gram form) in each paper, so computed inputs (type list, orbit count,
   coefficients) are separated from consequences. This strengthens, not
   weakens, the candidate-new claim by making its exact boundary visible.
7. **Novelty language ceiling:** "no prior table was located in the sources
   searched (2026-12-28); absence is not proof of first" — already present in
   THEOREM files, keep everywhere, including REPORTs. Do not claim the
   numbers were unknown: they are a routine double-coset/permutation-
   character computation from classical data (GAP/CHEVIE), so specialist
   folklore is a real possibility that web search cannot exclude.

## Search log — 2026-12-28 (negative results and their limits)

Queries run (multiple phrasings per topic; web search + opening returned
sources). Positive finds are cited above; the rest returned no cross-incidence
table.

- Maximal subsystems: "E8 maximal subsystems A8 D8 E6 A2 Borel de Siebenthal
  Dynkin classification"; "Liebeck Seitz maximal subgroups exceptional
  algebraic groups E8 A8 D8"; "Dynkin 1952 maximal subgroups semisimple Lie
  groups E8 subsystems table A8 D8"; "Borel de Siebenthal 1949 maximal rank
  subgroups E8 D8 A8 E6 A2 original paper"; "Dynkin semisimple subalgebras
  semisimple Lie algebras 1952 maximal E8 A8 D8 regular subalgebras";
  "Lawther maximal subgroups E8 subsystem intersections A8 D8 E6 centralizer";
  "Liebeck Seitz 2004 maximal subgroups exceptional algebraic groups memoir
  classification citation".
- Family counts / orbitals: "135 D8 subsystems E8 root system 960 A8
  subsystems"; "\"960\" \"A8\" subsystems \"E8\" Weyl group index"; "\"1120\"
  E6 subsystems E8 A2 orthogonal complement"; "Weyl group E8 orbitals
  permutation character action D8 subsystems 135 points"; "\"135\" points
  Weyl group E8 action rank orbitals subdegrees"; "Weyl group E8 permutation
  character induced trivial subgroup A8 D8 irreducible constituents 84 175";
  "Carter conjugacy classes Weyl group E8 character table irreducible degrees
  84 175 700"; "\"reflection subgroups\" W(E8) A8 960 D8 135 E6 1120
  conjugacy classes"; "Douglass Pfeiffer Rohrle reflection subgroups finite
  Coxeter groups E8 table subsystem counts"; "\"On reflection subgroups of
  finite Coxeter groups\" Douglass Pfeiffer Rohrle journal volume pages".
- Cross intersections (all negative for a prior table): "intersection of A8
  and D8 subsystems E8 A7 A4 A3"; "pairs of maximal subsystem subgroups E8
  intersection subsystem types relative position"; "\"double cosets\" Weyl
  group E8 subsystem subgroups A8 D8"; "E8 root subsystem incidence matrix
  association scheme A8 D8 E6 eigenvalues"; "\"8640\" A7 A8 D8 E8 subsystems
  incidence" (hit: DPR Table 5 A7′′ class size, not a cross table);
  "\"80640\" A5 A8 E6 E8 root subsystems" (hit: DPR table values);
  "\"30240\" D5 D8 E6 E8 subsystems incidence" (hit: DPR table values);
  "\"A4+A3\" 120960 E8 subsystems A8 D8 intersection" (hit: DPR Table 5);
  "E8 subsystem lattice incidence A7 prime A7 double prime classes 4320 8640"
  (no useful hit beyond DPR); "CHEVIE GAP Weyl group E8 reflection subgroups
  double cosets orbitals computation" (hit: 1997 GAP/CHEVIE permutation-
  character method).
- Association schemes: "Schurian association scheme orbitals transitive
  permutation group coherent configuration intertwining incidence matrix".

**Limits of the negative result.** (1) Web search only: no MathSciNet/
zbMATH full-text, no paywalled books opened (Liebeck–Seitz memoir,
Bannai–Ito, Carter's book, ATLAS-type tables), no GAP/CHEVIE/Magma database
query, no non-English literature, no theses beyond returned hits.
(2) Exact-integer queries are noisy and a table phrased in double-coset,
suborbit, or permutation-character language without the words "intersection"
or "incidence" could be missed. (3) Unpublished specialist computation
(folklore) is invisible to search and, given the standard tooling, plausible.
(4) Search indexes return the programme's own 2026 pages and unverified 2026
preprints; both were excluded, which also means very recent independent work
could be under-weighted. Conclusion licensed by this log: **no prior explicit
cross-incidence table was located**, nothing stronger.
