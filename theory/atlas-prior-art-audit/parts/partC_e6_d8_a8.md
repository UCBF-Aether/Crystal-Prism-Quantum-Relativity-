# Part C — Prior-art audit: E6 five-class scheme, D8 census, A8 census

Audit date: 2026-12-28. Scope ONLY: `~/workspace/theory/e8-e6-association-scheme/`
(THEOREM.md, PAPER.md, REPORT.md, literature_review.md),
`~/workspace/theory/vortex_mechanics/crew6063_scheme/` (THEOREM.md, REPORT.md),
`~/workspace/theory/vortex_mechanics/crew6064_d8/` (THEOREM.md, PAPER.md, REPORT.md),
`~/workspace/theory/vortex_mechanics/crew6065_a8/` (THEOREM.md, PAPER.md, REPORT.md).
No contact, no push, no edit to any frozen package was made. This audit does not
re-verify the computations; it classifies novelty/prior art of the stated claims.

## Verdict taxonomy (exactly one per material claim row)

- **CLASSICAL/KNOWN** — exact statement (or exact numbers) in prior literature /
  prior public statement located and opened.
- **KNOWN IN SUBSTANCE** — not located verbatim, but implicit in / routine from
  prior known data (known group action, character table, double counting).
- **CANDIDATE-NEW AS STATED** — exact formulation not located and not merely a
  relabelling; still conditional (absence of a hit is not proof of firstness).
- **CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED** — content known/routine, but the
  explicit table, proof route, or certificate/verifier package as presented was
  not located.
- **UNRESOLVED** — open in the package and not settled by this audit.
- **OVERCLAIMED/NEEDS CORRECTION** — wording/attribution as stated is wrong or
  broader than the evidence; correction given.

Mathematics, certificate, and physics are separated in every section. In all
three packages the physics position is explicitly negative/none; no row below
should be read as supporting a physical claim.

## Cross-cutting prior art verified (opened, not just searched)

1. **Maximal-rank / maximal subsystem tables.** Borel–de Siebenthal (1949),
   via Carter: maximal-rank semisimple subgroups of E8 are, up to conjugacy,
   D8, A1×E7, A8, A2×E6, A4×A4. Verified in Breuillard–Green–Guralnick–Tao,
   table summarising maximal-rank subgroups (E8 row: "D8, A1 × E7, A8, A2 × E6,
   A4 × A4"), citing Borel–de Siebenthal and Liebeck–Seitz Tables 5.1–5.2:
   https://www.math.u-psud.fr/~breuilla/densepaper.pdf
   Contains: existence/uniqueness-up-to-conjugacy of the D8, A8, E6+A2 types.
   Does not contain: counts of subsystems, intersections, schemes, censuses.
2. **Douglass–Pfeiffer–Röhrle (2013)**, "On reflection subgroups of finite
   Coxeter groups", *Comm. Algebra* 41, 2574–2592; arXiv:1101.5893.
   Opened full text: https://ar5iv.labs.arxiv.org/html/1101.5893
   Table 5, "Reflection subgroups of W(E8)", verified entry by entry:
   A2: |R|=6, |[R]|=1120; E6: 51840, 1120; A2E6: 311040, 1120;
   D5: 1920, 7560; D4: 192, 3150; A4: 120, 24192; A2^2: 36, 67200;
   D8: 5160960, 135; A8: 362880, 960; A2^3: 216, 44800; A3^2 (2A3''): 576,
   151200; A2A5: 4320, 40320; D4^2: 36864, 1575; A1^8: 256, 2025.
   Contains: every headline count in all three packages (1120, 135, 960) and
   most distinct-intersection-set counts, as conjugacy-class sizes.
   Does not contain: pair-intersection classifications, orbitals, valencies,
   eigenmatrices, Krein parameters, fusions, triple censuses, certificates.
   Note: |[R]| is the number of conjugate reflection subgroups; identifying it
   with the number of root subsystems of that type is the standard
   subsystem/reflection-subgroup correspondence the packages also use.
3. **Chenevier–Taïbi**, "Weyl orbits of embeddings of root systems" (note dated
   2026-01-27 in the package; opened copy dated February 10, 2026):
   http://otaibi.perso.math.cnrs.fr/weyl_orbits_of_embeddings.pdf
   Table 1: unique W(E8)-orbit for A2→E8 with orthogonal E6, E6→E8 with
   orthogonal A2, A8→E8 and D8→E8 with empty orthogonal; text: "This result is
   presumably folklore, but we could not find any reference."
   Contains: transitivity + complementarity. Does not contain: counts as
   numbers, orbitals, schemes.
4. **Bannai–Ito / Delsarte / Schurian machinery.** Bannai–Ito, *Algebraic
   Combinatorics I: Association Schemes* (1984): orbital (Schurian/group-case)
   schemes, eigenmatrices, multiplicities, orthogonality, Krein
   nonnegativity, fusion control by character-table blocks (Bannai's lemma;
   Bannai–Song 1993). Delsarte's 1973 thesis is the coding/design-theoretic
   foundation (Bose–Mesner algebra, primitive idempotents, Krein parameters,
   Delsarte bounds); verified via Martin–Stinson, *Canad. J. Math.* 51 (1999),
   §1.1, which states the Bose–Mesner/idempotent/Krein framework explicitly:
   https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0B63AFCA07BE709E833447CBD02C6BA5/S0008414X0000465Xa.pdf/div-class-title-association-schemes-for-ordered-orthogonal-arrays-and-span-class-italic-t-m-s-span-nets-div.pdf
   Song–Tanaka, "Group-case commutative association schemes and their
   character tables", arXiv:0809.0748 (opened abstract/full text):
   https://arxiv.org/abs/0809.0748 — group-case = Schurian; commutative iff
   permutation character multiplicity-free (Gelfand pair); primitive iff point
   stabilizer maximal; Bannai-school programme of collecting such schemes from
   maximal subgroups of finite simple groups and computing character tables.
   Contains: all general scheme theory used. Does not contain: these three
   specific parameter sets.
5. **Atlas/GAP maximal subgroups of O8+(2) and O8+(2).2.** W(E8) = 2.O8+(2).2;
   the 1120/135/960 actions factor through O8+(2).2. GAP Character Table
   Library (origin: ATLAS), opened:
   http://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/O8+(2).html
   — maximal subgroups of O8+(2) include index 135 (2^6:A8, three classes),
   index 960 (A9, three classes), index 1120 ((3×U4(2)):2, three classes);
   primitive groups PrimitiveGroup(135,2), (960,7), (1120,1).
   http://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/O8+(2).2.html
   — O8+(2).2 has PrimitiveGroup(135,3), (960,8), (1120,2).
   Contains: primitivity/maximality and the existence of these three primitive
   permutation actions in standard catalogues, hence their orbital schemes in
   substance. Does not contain (on the pages opened): orbital sizes,
   intersection-type labels, eigenmatrices. The three triality-related classes
   at each index must not be conflated with one another.
6. **TFPT Knowledge Atlas prior public statement (E6).** Opened 2026-12-28:
   https://www.fixpoint-theory.com/results?search=finding%3Ae8-cut-five-orbital-incidence-algebra-complete
   Verbatim substance verified on the page: transitive on 1120 E6 cuts;
   stabilizer transitive on each intersection class D5 81, D4 270, A4 648,
   A2+A2 120; with equality the full five orbitals; "All 125 structure
   constants yield the commutative full commutant"; primitive idempotent ranks
   1, 35, 84, 300, 700. Evidence cited there:
   `experiments/theory-contracts/e-series-incidence-algebra-20261024/THEOREMS.txt`
   lines 57–89, SHA-256 e80821d4…f0a5d. The source-path date 2026-10-24
   predates Crew 6063 / the E6 package (2026-12-27). Non-peer-reviewed;
   underlying THEOREMS.txt was NOT retrieved in this audit (same limitation as
   literature_review.md). Contains: five orbitals, types, sizes/valencies,
   commutativity, structure-constant existence, idempotent ranks/multiplicities.
   Does not contain (on the page opened): printed eigenmatrix P, Q, Krein
   table, fusion classification, primitivity proof, certificate.
   Consequence: any "first/new E6 scheme" or "first computation of the
   orbitals" language is blocked. The E6 package itself correctly makes no
   such claim; Crew 6063's conditional-novelty wording must be read subject
   to this prior statement.

---

## A. E6 five-class association scheme (e8-e6-association-scheme + crew6063_scheme)

| ID | Exact claim (source) | Verdict | Prior art verified; contains / does not contain | Residual candidate-new | Confidence | Safest wording |
|---|---|---|---|---|---|---|
| E1 | "exactly 1,120 A2 subsystems and exactly 1,120 distinct E6 centralizers, in bijection, each with 72 roots of type E6, orthogonal complement the defining A2" (THEOREM (1)) | CLASSICAL/KNOWN | DPR Table 5: A2 1120, E6 1120, A2E6 1120. Chenevier–Taïbi Table 1: unique orbit, E6⊥=A2, "presumably folklore". Borel–de Siebenthal: A2×E6 maximal-rank. Contains count+transitivity+complement. Does not contain scheme. | None for the count; explicit list is packaging (E16). | High | "The 1,120 count is classical (Douglass–Pfeiffer–Röhrle, Table 5); we recompute it explicitly." |
| E2 | Intersection types E6/D5/D4/A4/A2⊕A2 with valencies 1, 81, 270, 648, 120; five orbitals (THEOREM (2),(7); crew6063 THEOREM) | CLASSICAL/KNOWN | TFPT Atlas page (source path 2026-10-24) states exactly these five orbitals, types and neighbour counts 81/270/648/120, stabilizer transitivity per class. Non-peer-reviewed prior public statement. Does not print P/Q/Krein/fusion. | None for orbitals/types/sizes. | High (page opened; underlying file not retrieved) | "The five-orbital decomposition was stated publicly before this package (TFPT Knowledge Atlas, source dated 2026-10-24); no priority is claimed for it." |
| E3 | Distinct intersection sets 1,120 / 7,560 / 3,150 / 24,192 / 67,200; every D5, D4, A4 subsystem arises; each A2⊕A2 intersection from exactly one pair (THEOREM (2)) | KNOWN IN SUBSTANCE | DPR Table 5 gives exactly 7560 (D5), 3150 (D4), 24192 (A4), 67200 (A2^2) as class sizes. "Every one arises" + uniqueness then follow by comparing pair counts with class sizes (double counting). DPR does not state the intersection realisation. | Explicit component-check of every distinct set: packaging only. | High | "Distinct-set counts match the tabulated subsystem censuses; the realisation statement follows by counting and is verified explicitly here." |
| E4 | D5 incidence: 7,560 D5; 27 in each E6; each D5 in exactly 4 E6; 30,240 flags (THEOREM (3)) | KNOWN IN SUBSTANCE | 7560 is DPR Table 5. 27 D5 in an E6 and the 4/30,240 figures are double-counting consequences once E2/E3 are known (1120×27 = 7560×4 = 30240); Paper 11 incidence in-programme. No prior source opened states 27/4 verbatim. | None beyond explicit verification. | Medium-high | "D5 incidence (27 per E6, 4 E6 per D5) recovered from R1 and checked by two counting routes." Avoid "new incidence". |
| E5 | Rank-5 (4-class Bannai–Ito) symmetric scheme; full intersection matrices P^(0)…P^(4) as printed (THEOREM (4)) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | TFPT asserts all 125 structure constants + commutativity in its source file; Bannai–Ito/Delsarte theory gives scheme-from-orbitals. No source opened prints these five matrices. Matrices are routine from the known action/character table. | Printed matrices + exhaustive constancy check as a citable table. | Medium (TFPT source file unchecked; GAP route unchecked) | "Explicit intersection matrices, not located in print in our search; the orbital scheme itself was stated publicly before (TFPT)." |
| E6 | First eigenmatrix P (rows as printed) and multiplicities (1,35,84,700,300) (THEOREM (5)) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Multiplicities/idempotent ranks 1,35,84,300,700 are on the TFPT page verbatim. P itself not on that page; P is routine from W(E8)/O8+(2).2 character table + stabilizer (Atlas/GAP). | Printed P derived from Bose–Mesner operators, with certificate. | Medium-high | "Multiplicities were stated publicly before; we give the explicit eigenmatrix and a rerunnable derivation." |
| E7 | Second eigenmatrix Q; all Krein parameters ≥0; zero pattern q11^3=q12^4=q13^1=q14^2=q24^1=0 (+sym.) (THEOREM (5)) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Krein theory/nonnegativity: Delsarte/Bannai–Ito classical. Q is determined by P, valencies, multiplicities by the standard formula the theorem itself cites. No prior table of these Krein values located. | Explicit Q/Krein table + zero pattern as printed data. | Medium | "Q and Krein parameters computed explicitly from P; nonnegativity is the classical Krein condition, also checked entrywise." |
| E8 | D5-sharing graph spectrum 81^1, 33^35, 21^84, (−3)^1000; −3 = 700⊕300 coincidence (THEOREM (5)) | KNOWN IN SUBSTANCE | Immediate from E6 (first column of P + multiplicities, themselves TFPT-stated). No separate prior source needed or located. | The explanatory remark only. | High | "Spectrum read off the eigenmatrix; the repeated −3 combines two scheme eigenspaces." |
| E9 | Exactly one nontrivial fusion {R1,R3}\|{R2,R4}, rank-3, valencies (1,729,390), multiplicities (1,819,300); all 15 fusions tested (THEOREM (6)) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Fusion control by character-table blocks is Bannai's lemma / Bannai–Song (1993), classical; applying it to P is routine. No prior source located naming this fusion. TFPT page does not mention fusions. | Named fusion + exhaustive 15-partition check as presented. | Medium | "The unique nontrivial fusion, determined by the standard block criterion applied to P and checked over all 15 partitions; not located in prior sources searched." |
| E10 | Primitive: every relation graph connected, no equivalence union; point stabilizer maximal in W(E8) (THEOREM (6),(7)) | CLASSICAL/KNOWN | GAP/Atlas: index-1120 maximal subgroups (3×U4(2)):2 of O8+(2); PrimitiveGroup(1120,1)/(1120,2). Song–Tanaka: primitive ⇔ maximal stabilizer. Contains maximality/primitivity in substance. | Connectivity/divisibility verification as presented. | High | "Primitive, as expected from the maximal index-1120 stabilizer in the Atlas/GAP lists; verified directly here." |
| E11 | Relations = W(E8) orbitals; Schurian; permutation representation multiplicity-free, irreps 1,35,84,700,300 (THEOREM (7)) | CLASSICAL/KNOWN | TFPT: five orbitals, commutativity/full commutant, idempotent ranks = these dimensions. Song–Tanaka/Bannai–Ito: Schurian + commutative ⇔ multiplicity-free. | Carter φ_{d,e} identification explicitly left open in package. | High | "Schurian orbital scheme; multiplicity-free decomposition as previously stated publicly." |
| E12 | Stabilizer order 622,080 = 2·\|W(E6)\|·\|W(A2)\|; kernel contains {±I}; factors through O8+(2).2 (THEOREM (7), PAPER §10) | CLASSICAL/KNOWN | \|W(E8)\|=696,729,600 classical (DPR Table 5, E8 row); 696729600/1120=622080 arithmetic. GAP O8+(2) maximal (3×U4(2)):2 order 155520, index 1120 in the simple group — consistent double-cover picture. | None. | High | State as classical group data + arithmetic, as the paper does. |
| E13 | "The full automorphism group of the scheme is not determined here… Equality Aut = image of W(E8) is left as an open problem" (THEOREM (7)) | UNRESOLVED | Atlas/GAP gives the W(E8) image (O8+(2).2, PrimitiveGroup(1120,2)) but no source opened determines Aut(scheme); triality-related classes warn against assuming equality. | Full Aut determination (canonical labelling / maximal-subgroup analysis) remains open. | High that it is open in-package | Keep exactly as open; never write Aut = W(E8) image. |
| E14 | Crew 6063: "Burt Totaro… identifies the index-1120 maximal subgroup preserving an A2 subsystem" (crew6063 THEOREM; REPORT "Totaro E8-torsors index-1120 subgroup credited") | OVERCLAIMED/NEEDS CORRECTION | Totaro, Duke Math. J. 121 (2004) 425–455, abstract opened: splitting degree dividing 2^6·3^2·5=2880, optimal. No index-1120 statement. Correct attribution: DPR (2013) Table 5; folklore status Chenevier–Taïbi. E6 package PAPER §11/REPORT already correct this. | None. Crew 6063 files stand as superseded audit history only. | High | "Totaro's theorem concerns degree dividing 2880; the 1,120 count is Douglass–Pfeiffer–Röhrle, Table 5." Never cite Totaro for 1120. |
| E15 | Title "Five-Class Association Scheme"; objects called "E6 centralizers" (PAPER title/abstract; crew6063 title) | OVERCLAIMED/NEEDS CORRECTION | Bannai–Ito convention: 4-class, rank 5 (identity excluded). "Centralizer" is ambiguous across root-system/Weyl/Lie readings with different stabilizers (622080 vs 51840 vs 311040); literature_review.md §"terminology fixed" and PAPER §§3,10 define it correctly in-body. | None if definitions travel with the title. | High | Always "rank-5 (4-class in Bannai–Ito convention)"; define "E6 centralizer = roots orthogonal to an A2 subsystem" at first use. |
| E16 | Certificate (57,131 bytes) + independent verifier 28/28 + adversarial 31/31; eigenmatrix derived not copied; byte-identical regeneration (PAPER §§12–13, REPORT) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | No prior certificate/verifier package for this scheme located. This is a presentation/verification contribution, not new mathematics. TFPT cites its own THEOREMS.txt + hash, unchecked here, so even "first certificate" must not be claimed. | The rerunnable package itself. | Medium-high | "An explicit, independently verifiable presentation with certificate and adversarial suite." No "first". |
| E17 | Physics: "no canonical Hamiltonian… neither derives the fine-structure constant nor proves Crystal Prism" (PAPER §14); "No physics claim" (THEOREM) | UNRESOLVED | No prior-art question arises: the package claims no physics. Any future CPQR bridge would need new premises (dynamics/scale) not in the scheme. | Physical interpretation entirely open/negative. | High | Keep the negative statement verbatim in any summary; do not upgrade projectors/channels to dynamics. |

## B. D8 census (crew6064_d8)

| ID | Exact claim (source) | Verdict | Prior art verified; contains / does not contain | Residual candidate-new | Confidence | Safest wording |
|---|---|---|---|---|---|---|
| D1 | 240 = 112 (D8) + 128 (spinor); shadow of 248 = 120 + 128; orthogonal complement empty (THEOREM 1) | CLASSICAL/KNOWN | Borel–de Siebenthal maximal-rank list includes D8⊂E8; branching 248=120⊕128 is textbook maximal-subalgebra data (verified in maximal-subgroup table source, cross-cutting §1). Root split 112+128 is the standard E8=D8^+ construction. | Explicit simples in certificate: packaging. | High | "Classical D8 maximal subsystem and spinor branching, credited as prior art." |
| D2 | Pair censuses by scaled dot (D8/spinor/cross) and per-root uniformity 28/56/28, 32/64/32 (THEOREM 1) | KNOWN IN SUBSTANCE | Inner-product distributions of E8 roots and of the D8/spinor split are elementary consequences of the standard construction; no source opened prints these exact tables. | Printed census tables only. | Medium-high | "Pair censuses computed explicitly from the standard construction." |
| D3 | Spinor differences: 3,153 distinct, multiplicities {128:1, 32:112, 8:1120, 2:1792, 1:128}, multiplicity-32 class = D8 roots; sums: 3,025 distinct, {64:1,16:112,4:1120,1:1792}, multiplicity-16 class = D8; 56 orthogonal D8 roots per spinor root, 64 distinct sets (THEOREM 2) | CANDIDATE-NEW AS STATED | Searches for spinor-difference/sum recovery of D8 at multiplicity 32/16 located no prior statement (see search log). Underlying lattice fact (E8 = D8 + spinor coset) is classical, so this is a new formulation of a routine consequence, not a new object. | The recovery formulation + exact multiplicity censuses, conditional on fuller search (MathSciNet/zbMATH not searched). | Medium-low | "Spinor difference/sum censuses recovering D8 at constant multiplicity, as formulated here; not located in sources searched — absence is not proof of firstness." |
| D4 | Exactly 135 D8 subsystems; Weyl action transitive; each root in exactly 63; co-incidence 63/27/31 by dot (THEOREM 3) | CLASSICAL/KNOWN | DPR Table 5: D8, \|R\|=5160960, \|[R]\|=135. GAP/Atlas: index-135 maximal 2^6:A8 in O8+(2), PrimitiveGroup(135,2)/(135,3). 63 and co-incidence values are double-counting consequences. Contains 135+transitivity. | Explicit list of all 135 with simples: packaging. | High | "135 is tabulated (Douglass–Pfeiffer–Röhrle, Table 5); we list all 135 explicitly." |
| D5 | Chain count 1,393,459,200 = 135 × 10,321,920 ordered bases; completeness "with no imported conjugacy lemma" (THEOREM 3) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Result (135, completeness, transitivity) is D4-classical. The chain/orbit counting proof route was not located in prior sources; it is an elementary counting argument. | Proof route + exact chain/basis numbers as presented. | Medium | "A self-contained chain-counting completeness proof of the tabulated count 135, importing no conjugacy lemma." Do not imply the count itself is new. |
| D6 | Pair intersections only A7 (56 roots, 4,320 pairs) or D4⊕D4 (48 roots, 4,725 pairs); per subsystem 64 + 70 partners (THEOREM 4) | KNOWN IN SUBSTANCE | Orbital sizes 64/70 for the index-135 primitive action are implicit in Atlas/GAP primitive-group data; triality-related 135-sets with 64/70 stabilizer orbits are in print (e.g. isotropic 4-spaces discussion in Butler et al., arXiv:1709.05532 — different triality class, same parameters; must not be cited as the D8 labelling). DPR Table 5 also gives D4^2 class size 1575 and A7 class sizes. No source opened labels D8-pair intersections A7 vs D4⊕D4 verbatim. | Intersection-type labelling + component/rank certification as presented. | Medium-high | "Pair intersections classified as A7 vs D4⊕D4 with partner counts 64/70, the orbital sizes of the known index-135 action." |
| D7 | Triple intersections over 400,995 triples: {48:1575, 32:40320, 24:302400, 16:56700} (THEOREM 4) | CANDIDATE-NEW AS STATED | No prior triple-intersection census located in searches. Note 1575 = DPR D4^2 class size, consistent with 48-root triples being D4⊕D4 sets; the full distribution is a routine enumeration once D4/D6 are known. | Exact triple distribution as stated, conditional. | Medium-low | "Triple-intersection census computed explicitly; not located in sources searched." |
| D8 | Rank-3 (2-class) primitive Schurian scheme, valencies (1,64,70), matrices P1/P2 as printed, eigenmatrix [[1,64,70],[1,4,-5],[1,-8,7]], multiplicities 1,84,50 (THEOREM 5) | KNOWN IN SUBSTANCE | Schurian/primitive: Song–Tanaka + GAP maximal index-135. Eigenmatrix/multiplicities follow from SRG parameters (D9) by standard rank-3 theory (Bannai–Ito). No source opened prints this eigenmatrix for the D8 labelling. | Printed matrices/eigenmatrix in D8-intersection language. | Medium-high | "The orbital scheme of the known index-135 action, with parameters made explicit in intersection language." |
| D9 | A7 graph is SRG(135,64,28,32), eigenvalues 64, 4, −8, multiplicities 1, 84, 50 (THEOREM 5) | CLASSICAL/KNOWN | SRG(135,64,28,32) is in print with Aut O8+(2):2: Crnković–Rukavina–Švob list of U(4,2) SRGs (parameters incl. (135,64,28,32), Aut O8+(2):Z2), https://www.iti.zcu.cz/wl2018/pdf/wl2018_crnkovic.pdf ; also Table 6 of the S(6,2) structures paper, https://riviste.unime.it/index.php/AAPP/article/download/AAPP.96S2A5/AAPP96S2A5 . Spectrum follows from SRG parameters by standard formulas. Contains graph+parameters. Does not contain D8-intersection interpretation. | Identification "A7-intersection graph = this SRG" as presented. | High | "The A7-intersection graph is the known SRG(135,64,28,32) (Aut O8+(2):2), here realised by D8 subsystems." Never "new SRG". |
| D10 | "The candidate-new layer is the assembled, machine-verified census package: spinor censuses…, chain/orbit count…, two-type classification with triple census, and rank-3 scheme / SRG package" (THEOREM Scope; PAPER §§1,7) | OVERCLAIMED/NEEDS CORRECTION | As scoped in PAPER §7 ("absence… is not proof of being first") it is defensible, but read without D4/D8/D9 it overclaims: 135, primitivity, scheme and SRG are known (DPR; Atlas/GAP; Crnković et al.). Only D3/D5/D7 formulations and the package are candidate-new. | Narrowed claim in next column. | High | "Candidate-new only as an assembled, machine-verified census package and in the spinor-recovery/triple-census formulations; the count 135, the scheme and SRG(135,64,28,32) are known." |
| D11 | Certificate 157,910 bytes, verifier 37/37, adversarial 25/25, byte-identical regeneration (THEOREM Proof; REPORT) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | No prior certificate package for the D8 census located. Verification contribution, not new mathematics. | The package itself. | Medium-high | "Explicit certificate with independent verifier and adversarial suite." No "first". |
| D12 | "No physics claim is made"; classical branching credited (THEOREM head/Scope; PAPER §7) | UNRESOLVED | No physics claimed; nothing to audit against prior art. Any CPQR reading would be new premises, not in the census. | Physical interpretation open/none. | High | Keep "no physics claim" in every summary. |

## C. A8 census (crew6065_a8)

Terminology warning: this is the rank-8 A8 subsystem (72 roots, 960 copies).
It is not A1^8 (8 orthogonal root lines, 2025 copies, DPR Table 5) and not
"A8^1" orthogonal-frame objects in other literature; conflating 960 with 2025
would be an error.

| ID | Exact claim (source) | Verdict | Prior art verified; contains / does not contain | Residual candidate-new | Confidence | Safest wording |
|---|---|---|---|---|---|---|
| A1 | 240 = 72 (A8) + 168 complement = two 84 sectors swapped by antipode; shadow of 248 = 80 + 84 + 84bar; orthogonal complement empty (THEOREM 1) | CLASSICAL/KNOWN | Borel–de Siebenthal maximal-rank list includes A8⊂E8; branching 248=80⊕84⊕84bar is textbook maximal-subalgebra data. Chenevier–Taïbi Table 1: A8→E8 unique orbit, empty orthogonal. | Explicit simples/sectors in certificate: packaging. | High | "Classical A8 maximal subsystem and branching, credited as prior art." |
| A2 | Complement/cross pair censuses and per-root uniformity (18/36/18 etc.) (PAPER §2) | KNOWN IN SUBSTANCE | Elementary consequences of the standard construction/branching; exact tables not located verbatim. | Printed tables only. | Medium-high | "Pair censuses computed explicitly." |
| A3 | Complement ordered differences: 5,617 distinct; each A8 root recovered at multiplicity exactly 42 (THEOREM 1; PAPER §3) | CANDIDATE-NEW AS STATED | No prior complement-difference recovery statement located in searches. Underlying A8⊂E8 structure classical; formulation is a routine-consequence census, as with D3. | Recovery formulation + exact multiplicity, conditional. | Medium-low | "Complement difference census recovering A8 at multiplicity 42, as formulated here; not located in sources searched." |
| A4 | Exactly 960 A8 subsystems; transitive; each root in 288; co-incidence 288/72/96 by dot (THEOREM 2) | CLASSICAL/KNOWN | DPR Table 5: A8, \|R\|=362880, \|[R]\|=960. GAP/Atlas: index-960 maximal A9 in O8+(2), PrimitiveGroup(960,7)/(960,8). 288 and co-incidence values are double-counting consequences (incidence identity in PAPER §4). | Explicit list of all 960: packaging. | High | "960 is tabulated (Douglass–Pfeiffer–Röhrle, Table 5); we list all 960 explicitly." |
| A5 | Ordered A8 chains 696,729,600 = 960 × 725,760 bases; completeness with no imported conjugacy lemma; chain counts by length (THEOREM 2) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Result classical (A4). Note 696,729,600 = \|W(E8)\| (DPR E8 row), so the identity is orbit–stabilizer in counting form. Proof route/exact length table not located prior. | Proof route + tables as presented. | Medium | "Self-contained chain-counting completeness proof of the tabulated count 960." |
| A6 | Pair intersections only A5+A2 (36 roots, 40,320 pairs), A3+A3 (24, 151,200), A2+A2+A2 (18, 268,800); partners 84/315/560 (THEOREM 3) | KNOWN IN SUBSTANCE | Partner counts are orbital sizes of the known index-960 primitive action (Atlas/GAP A9 maximal). DPR Table 5 gives related class sizes: A2A5 40320, A3^2 (2A3'') 151200, A2^3 44800. No source opened labels A8-pair intersections verbatim. | Type labelling + rank/component certification. | Medium-high | "Pair intersections classified by type with partner counts 84/315/560, the orbital sizes of the known index-960 action." |
| A7 | Distinct intersection sets 40,320 / 151,200 / 44,800; A2^3 sets in exactly 6 pairs, others unique; representative triple censuses in certificate (THEOREM 3) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | 40320/151200/44800 are DPR Table 5 class sizes (A2A5 / 2A3'' / 3A2). Uniqueness/6-fold statements follow by comparing pair counts with class sizes. Triple censuses not located prior but are certificate data, not headline theorem. | Explicit distinct-set verification + triple data as packaged. | Medium | "Distinct-set counts match tabulated class sizes; realisation multiplicities verified explicitly." |
| A8 | Rank-4 (3-class) primitive Schurian scheme, valencies (1,84,315,560), intersection matrices as printed, eigenmatrix [[1,84,315,560],[1,24,15,-40],[1,-12,27,-16],[1,0,-9,8]], multiplicities (1,84,175,700) (THEOREM 4) | KNOWN IN SUBSTANCE | Primitive/Schurian: Song–Tanaka + GAP maximal index-960 (A9). Parameters are routine from the known action/character table of O8+(2).2. Exact-parameter searches located no prior printed eigenmatrix/valency table. | Printed matrices/eigenmatrix in intersection language. | Medium-high | "Orbital scheme of the known index-960 action, parameters made explicit; explicit table not located in sources searched." |
| A9 | "The candidate-new layer is the assembled and machine-verified package: complement census…, chain count…, three-type classification…, rank-4 scheme" (PAPER §§1,7; THEOREM Scope [CONDITIONAL]) | OVERCLAIMED/NEEDS CORRECTION | Defensible only with A4/A8 attached: 960, primitivity and the orbital scheme are known (DPR; Atlas/GAP). Candidate-new is A3 formulation, A5 proof route, explicit tables, package. | Narrowed claim in next column. | High | "Candidate-new only as an assembled, machine-verified census package and in the complement-recovery formulation; the count 960 and orbital scheme are known in substance." |
| A10 | Certificate 707,064 bytes, verifier 26/26, adversarial 29/29, byte-identical regeneration (PAPER §8; REPORT) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | No prior certificate package for the A8 census located. Verification contribution only. | The package itself. | Medium-high | "Explicit certificate with independent verifier and adversarial suite." No "first". |
| A11 | "No physical claim is made… No claim about Crystal Prism physics, constants, or cosmology" (THEOREM head/Scope) | UNRESOLVED | No physics claimed; nothing to audit. | Physical interpretation open/none. | High | Keep "no physics claim" in every summary. |

## Counts

40 material claim rows (E1–E17, D1–D12, A1–A11):

- CLASSICAL/KNOWN: 10 (E1, E2, E10, E11, E12, D1, D4, D9, A1, A4)
- KNOWN IN SUBSTANCE: 9 (E3, E4, E8, D2, D6, D8, A2, A6, A8)
- CANDIDATE-NEW AS STATED: 3 (D3, D7, A3)
- CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED: 10 (E5, E6, E7, E9, E16, D5,
  D11, A5, A7, A10)
- UNRESOLVED: 4 (E13, E17, D12, A11)
- OVERCLAIMED/NEEDS CORRECTION: 4 (E14, E15, D10, A9)

Total = 10+9+3+10+4+4 = 40 (machine-recounted from the table rows).

Headline: no headline count (1120/135/960), no orbital decomposition, no
scheme existence, and no SRG is new. The defensible contribution across all
three packages is explicit tables + self-contained counting proofs +
certificate/verifier/adversarial packaging, plus three conditional
formulation-level censuses (D3, D7, A3). E6 priority language is additionally
blocked by the prior public TFPT statement.

## Corrections required / preserved

1. **Totaro attribution wrong (crew6063).** Totaro (2004) = splitting degree
   dividing 2880, optimal; no index-1120 subgroup. Correct: Douglass–
   Pfeiffer–Röhrle (2013) Table 5 for 1120 (and 135, 960); Chenevier–Taïbi
   for folklore/transitivity. Already corrected in e8-e6-association-scheme
   PAPER §11 / REPORT / literature_review.md §2; crew6063 THEOREM/REPORT
   remain wrong as frozen audit history and must not be quoted for attribution.
2. **"First/new E6 scheme" blocked.** TFPT Knowledge Atlas public statement,
   source path dated 2026-10-24, gives five orbitals/types/sizes/
   commutativity/idempotent ranks. E6 package correctly claims no priority;
   any post/summary must carry the TFPT citation. Underlying THEOREMS.txt
   still unretrieved — retrieve and compare structure constants before any
   stronger statement about E5–E7/E9.
3. **Terminology.** Rank-5 = 4-class (Bannai–Ito); rank-3 = 2-class; rank-4 =
   3-class. "E6 centralizer" must be defined as root-orthogonal complement of
   A2 at first use; stabilizer is the normalizer (622,080), not W(E6) or
   W(E6)×W(A2). D8/A8 are maximal-rank subsystems; "maximal subsystem" must
   not be read as a new maximal-subgroup discovery (Atlas/GAP lists the
   corresponding maximal subgroups). A8 (960) ≠ A1^8 (2025).
4. **D8/A8 candidate-new wording narrowed** per D10/A9: counts, primitivity,
   orbital schemes and SRG(135,64,28,32) are known; candidate-new is package +
   formulations D3/D7/A3 + proof routes D5/A5.
5. **Full Aut(E6 scheme) open** (E13); do not state Aut = W(E8) image.
   Carter-notation irrep identification and GAP/CHEVIE third-route check
   remain open follow-ups named in the E6 package.
6. **Physics separation.** All three packages make no physics claim (E6
   explicitly negative). Summaries must not convert chambers/projectors/
   channels into dynamics, scales, α, or CPQR proof.

## Search log (2026-12-28, web search + opened sources)

Queries run (multiple phrasings per claim; negative = no relevant prior hit):

- `TFPT Knowledge Atlas E6 orbital algebra five irreducible 1120 E8
  fixpoint-theory` — TFPT page found and opened; verbatim five orbitals
  81/270/648/120, commutativity, ranks 1/35/84/300/700, source path
  e-series-incidence-algebra-20261024/THEOREMS.txt lines 57–89.
- `Douglass Pfeiffer Röhrle reflection subgroups W(E8) Table 5 E6 1120 D8 135
  A8` — DPR full text opened (ar5iv 1101.5893); Table 5 verified entry by
  entry (see cross-cutting §2).
- `Totaro splitting fields E8 torsors degree 2880 index 1120` — Project
  Euclid abstract opened: degree dividing 2880; no 1120 connection.
- `"135" D8 subsystems E8 strongly regular graph 64 28 32`;
  `"SRG(135,64,28,32)" OR "(135, 64, 28, 32)" strongly regular` —
  SRG(135,64,28,32) in print, Aut O8+(2):2 (Crnković et al.; S(6,2) paper
  Table 6). No D8-intersection labelling found.
- `"960" A8 subsystems E8 association scheme valencies 84 315 560`;
  `"1, 84, 175, 700" OR "84 315 560" association scheme 960`;
  `"A5+A2" "A3+A3" intersection A8 subsystems E8 960` — no relevant prior
  table; hits were DPR Table 5 and unrelated material.
- `"81, 270, 648, 120" E6 E8 orbitals eigenmatrix`;
  `W(E8) permutation character 1120 stabilizer 622080 multiplicity free 35 84
  300 700`; `fusion association scheme {R1 R3} valencies 729 390 E6` — no
  peer-reviewed exact eigenmatrix/fusion table located (TFPT page is the
  exact orbital hit, via first query).
- `"64, 70" valencies 135 association scheme eigenmatrix 84 50`;
  `"D4+D4" OR "D4xD4" intersection D8 subsystems E8 135 A7` — no D8-labelled
  scheme table; general scheme theory only.
- `E8 maximal subsystems D8 A8 E6 A2 Dynkin Borel de Siebenthal branching 248
  120 128 80 84` — maximal-rank list D8/A1E7/A8/A2E6/A4A4 and branchings
  verified (Breuillard et al. table).
- `Bannai Ito association schemes Schurian orbital Delsarte Krein parameters
  primitive idempotents`; `Delsarte association schemes 1973 Krein parameters
  Bose Mesner primitive idempotents history`;
  `Song Tanaka group case commutative association schemes maximal subgroups
  primitive Schurian` — Bannai–Ito/Delsarte/Song–Tanaka framework verified;
  arXiv:0809.0748 opened.
- `Chenevier Taibi Weyl orbits embeddings root systems E6 E8 folklore A2` —
  note opened; Table 1 + "presumably folklore" verified.
- `"135" "O8+(2)" maximal subgroup index D8 Weyl E8` — GAP CTblLib pages for
  O8+(2) and O8+(2).2 opened: maximal indices 135/960/1120 and
  PrimitiveGroup(135,·)/(960,·)/(1120,·) verified.
- `"spinor" differences D8 roots E8 128 multiplicity 32 sum`;
  `"complement" differences A8 roots E8 multiplicity 42 168` — no prior
  recovery-census statement located (basis for D3/A3 conditional verdicts).

Limitations: web search only; no MathSciNet/zbMATH full-text search; TFPT
underlying THEOREMS.txt not retrieved; GAP/CHEVIE character-table recomputation
not performed; Atlas book pages not inspected page-by-page (GAP CTblLib
Atlas-origin pages used instead); paywalled full texts beyond abstracts not
read. Absence of a hit is recorded as a search result, never as proof of
firstness. Prior literature_review.md searches (2026-12-27) are consistent
with the above and are not repeated here.

## Sources opened for verification

- TFPT Knowledge Atlas, "Complete E6 orbital algebra with five irreducible
  components": https://www.fixpoint-theory.com/results?search=finding%3Ae8-cut-five-orbital-incidence-algebra-complete
- Douglass–Pfeiffer–Röhrle, arXiv:1101.5893 full text:
  https://ar5iv.labs.arxiv.org/html/1101.5893
- Totaro, Duke Math. J. 121 (2004), abstract:
  https://projecteuclid.org/euclid.dmj/1078170755
- Chenevier–Taïbi, "Weyl orbits of embeddings of root systems":
  http://otaibi.perso.math.cnrs.fr/weyl_orbits_of_embeddings.pdf
- Song–Tanaka, arXiv:0809.0748: https://arxiv.org/abs/0809.0748
- GAP CTblLib O8+(2): http://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/O8+(2).html
- GAP CTblLib O8+(2).2: http://www.math.rwth-aachen.de/homes/sam/ctbllib/ctbltoc/data/O8+(2).2.html
- Crnković SRG list incl. (135,64,28,32), Aut O8+(2):2:
  https://www.iti.zcu.cz/wl2018/pdf/wl2018_crnkovic.pdf
- S(6,2) structures paper, Table 6 SRG (135,64,28,32):
  https://riviste.unime.it/index.php/AAPP/article/download/AAPP.96S2A5/AAPP96S2A5
- Breuillard–Green–Guralnick–Tao (maximal-rank table, Borel–de Siebenthal):
  https://www.math.u-psud.fr/~breuilla/densepaper.pdf
- Martin–Stinson (1999) §1.1 (Bose–Mesner/idempotents/Krein):
  https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0B63AFCA07BE709E833447CBD02C6BA5/S0008414X0000465Xa.pdf/div-class-title-association-schemes-for-ordered-orthogonal-arrays-and-span-class-italic-t-m-s-span-nets-div.pdf
- Bannai–Ito (1984); Bannai–Song, *European J. Combin.* 14 (1993) 385–396;
  Delsarte thesis (1973); Borel–de Siebenthal, *Comment. Math. Helv.* 23
  (1949) 200–221 — bibliographic, via opened secondary sources above.
