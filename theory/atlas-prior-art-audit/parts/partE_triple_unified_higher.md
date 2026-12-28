# Part E — Prior-art audit: Mission 004 triple census, Mission 005 unified rank-26, Mission 006 22 orbits, hostile audit, specialist validation

Audit date: 2026-12-28. Scope strictly: `crew6069_triple` (Mission 004),
`crew6070_unified` (Mission 005), `crew6071_higher` (Mission 006),
`crew6072_mission006_audit`, `crew6073_specialist_validation` —
THEOREM/PAPER/REPORT in each, plus ASSUMPTIONS/SCRUTINY in Crew 6073, read
in full. No frozen file edited, no contact, no push.

Verdict vocabulary (exactly one per row): CLASSICAL/KNOWN ·
KNOWN IN SUBSTANCE · CANDIDATE-NEW AS STATED ·
CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED · UNRESOLVED ·
OVERCLAIMED/NEEDS CORRECTION.

**Headline.** The explicit finite tables — ten triple types with
multiplicities, 6-of-11 ambiguous pairwise signatures, 20 joint classes
splitting into 22 triple orbits with the two named splits and a separating
leftover-connectivity invariant, and the A3+A1 flattening annihilating the
700 constituent — were **not found in any searched source** and are
candidate-new as stated, conditional on search coverage (absence is not
proof of firstness; all five packages already say this). Almost everything
*around* those tables is classical or known in substance: family counts and
completeness, the orbital/coherent-configuration theorem, the
centralizer-dimension formula, W-equivariance forcing flattenings into the
two-point algebra, and the induced-trivial-character constituent dimensions
(computable for decades in CHEVIE/GAP from Frame's character table). Three
wording/proof-route defects need correction before specialist use: (i)
identifying shared constituents **by dimension alone** (W(E8) has two
84-dimensional and four 700-dimensional irreducibles) and saying bridge
ranks are "forced" (only bounded above; attainment is the computation);
(ii) "smallest exact object/structure" and "Schurian ternary orbital
partition" (minimality is proved only for class count among W-invariant
partitions; ternary coherent-configuration axioms on Ω³ are neither stated
nor checked, and A×D×E is not Ω³); (iii) "no operator on pairs sees the
split" (true only for W-invariant/relation-constant pair operators, i.e.
the flattenings actually computed).

Math, certificate, and physics are separated throughout: §1–§5 are
mathematics, certificate rows are explicitly marked, §6 is physics (there
is none claimed, correctly).

---

## 1. Mission 004 — triple-intersection census (Crew 6069)

| # | Exact claim (THEOREM.md / PAPER.md) | Verdict | Closest prior art found | What the prior already contains | Residual not in prior | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E1 | 960 A8, 135 D8, 1,120 E6 centralizers; family completeness imported as named lemmas | CLASSICAL/KNOWN | Douglass–Pfeiffer–Röhrle, *On reflection subgroups of finite Coxeter groups*, Comm. Algebra 41(7) (2013) 2574–2592, Table 5 (W(E8)): E6 class size 1120, D8 135, A8 960. Borel–de Siebenthal maximal subsystems D8, A8, E6+A2 | Counts, single conjugacy class each, completeness | None | High | "Classical (DPR 2013, Table 5); completeness imported, not reproved here." |
| E2 | Equivalence licence: W(E8) transitive on A, preserves D and E, so global census = 960 × fixed-A8 block of 151,200 pairs; every triple accounted for exactly once | KNOWN IN SUBSTANCE | Standard orbit–stabilizer / double-coset reduction for transitive group actions (Wielandt orbital theory; Cameron, *Coherent configurations, association schemes and permutation groups*, §1.2: G-orbits on pairs form the Schurian configuration) | The reduction principle | The generator-by-generator invariance check for these three families (certificate) | High | "Standard transitivity reduction; invariance verified computationally for the eight simple reflections." |
| E3 | Theorem 1: triple intersection always one of exactly ten types A5, A4+A1, A4, A2+A2+A1, A3+A1, A2+A2, A3, A2+A1+A1, A2+A1, A1+A1+A1, with the tabulated global multiplicities summing to 145,152,000; size does not determine type (14 and 12 roots split) | CANDIDATE-NEW AS STATED | DPR Table 5 lists subsystem classes and sizes but no intersections of triples; Chenevier, *Weyl orbits of embeddings of root systems* (27 Jan 2026) classifies single embeddings and calls the result "presumably folklore"; searches for the exact total 145,152,000 and for triple-intersection censuses returned nothing on point | Ingredients: subsystem classification, root-set intersection | The ten-type list, all multiplicities, the size/type splits | Medium (negative search; a table could sit in a textbook, thesis, or computer-algebra database not indexed by these queries) | "Explicit census computed here; no prior statement found in searched sources as of 2026-12-28; novelty conditional." Never "first". |
| E4 | Theorem 2: distinct triple sets of each type form a single W(E8) orbit, sizes tabulated (40,320 … 7,560), constant triples-per-set | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | DPR Table 5 already gives the class sizes of these subsystem types (e.g. A5-type class 40,320; A3-type 7,560), so the distinct-set counts coincide with classical subsystem counts once a single orbit is known | Orbit sizes as subsystem-class sizes; single-class status of most types | That *every* such subsystem actually arises as a triple intersection, and the constant multiplicity per set (6, 9, 100, …) | Medium-high | "Distinct-set counts match classical subsystem class sizes (DPR); new content is exhaustion by triple intersections with constant multiplicity." |
| E5 | Theorem 3: pairwise signature takes 11 values, 6 ambiguous admitting 2–4 triple types; explicit witnesses, e.g. (32,18,32) with A1+A1+A1 and with A2+A2+A1; A5 only at (56,30,32) | CANDIDATE-NEW AS STATED | General phenomenon that 2-point data need not determine 3-point orbits is classical in coherent-configuration / Weisfeiler–Leman theory (binary vs ternary configurations; Mesner–Bhattacharya association schemes on triples, 1990, as cited in Chen–Ren–Ponomarenko, arXiv:2604.17687) | The general 2-point/3-point gap | The exact 11 signatures, which 6 are ambiguous, joint table, witnesses in this E8 setting | Medium | As E3. The witnesses make this the most checkable candidate-new claim in Mission 004. |
| E6 | Theorem 4 (numbers): cycle compositions constant on within-family relations with stated coefficients; eigenvalues 145,152¹, 4,032⁸⁴, 0 else; rank 85, nullities 875/50/1,035 | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Equivariant-operator theory: a W-equivariant map between multiplicity-free permutation modules is scalar on each shared constituent, so rank/eigenvalue *shape* is forced once constituents and bridge singular values are known (Cameron §1.2–1.3; centralizer algebra = orbital algebra, Pasechnik–Kini GAP coherent-configurations package paper) | The forcing mechanism | Explicit coefficients, the attained eigenvalues, exhaustive relation-constancy check | Medium-high | "Coefficients and spectrum computed and certified here; the rank-85 shape is representation-theoretically forced given the constituents (see E14 for the identification gap)." |
| E7 | Theorem 4 (interpretation): "The three families share exactly the 1+84-dimensional invariant subspace through the full cycle"; pairwise shared dims 85/785/85 | OVERCLAIMED/NEEDS CORRECTION | W(E8) irrep dimension table (Univ. of Michigan orthogonal-models complexity table, E8 section): dimension 84 occurs for **two** irreducibles, 700 for **four** | Nothing — dimension lists alone cannot identify *which* 84 or 700 occurs in each family | The conclusion is true if the nonzero bridge/cycle ranks are as computed (a nonzero equivariant map proves a common constituent), but that argument is not the one stated; also the three families live in different spaces, so "the same subspace" should be "isomorphic constituents" | High (the dimension-repeat fact is directly verified) | "Each family permutation module contains a common irreducible constituent of dimension 84 (label to be supplied, e.g. Carter/Frame notation), plus the trivial constituent; commonality is proved by the nonzero equivariant bridge operators, not by dimension lists." |
| E8 | Certificate: byte-identical regeneration, independent verifier 21/21 sharing no code, adversarial corruptions rejected | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Computational proof by exhaustive finite enumeration with independent reimplementation is standard practice; no novelty in method | Method | This specific certificate/verifier pair for this census | High | Claim reproducibility, not methodological novelty. Note the verifier still imports family completeness/eigenmatrices as lemmas — "independent" is code-independence, not assumption-independence. |

## 2. Mission 005 — unified rank-26 incidence algebra (Crew 6070)

| # | Exact claim | Verdict | Closest prior art found | What the prior already contains | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E9 | Theorem 1 (count): colouring ordered pairs on X = 960+135+1,120 = 2,215 points by families and \|x∩y\| gives exactly 26 colours partitioning 2,215² pairs, with the listed within/cross intersection sizes | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Pairwise intersection sizes are double-coset/orbital data for the three stabilizers; induced-character tables for exceptional Weyl groups (arXiv:math/0506377, induce/restrict matrices; it already cites Frame's permutation character "960p" for W(A8) ⊂ W(E8)) make the orbital counts computable from classical character data | Computability from classical data; likely the individual orbital counts via double cosets | The assembled 26-colour table for the disjoint union, verified by BFS | Medium | "Explicit orbital table computed and certified here; orbital structure itself is classical double-coset data." |
| E10 | Theorem 1 (structure): each colour is a single W(E8) orbital; hence a Schurian coherent configuration of rank 26; not a homogeneous association scheme (three diagonal relations / three fibres) | KNOWN IN SUBSTANCE | Cameron §1.1–1.3: G-orbits on Ω² form a coherent configuration, called Schurian; fibres are G-orbits on Ω; homogeneous iff transitive. Pasechnik–Kini: Schurian CC basis algebra = centralizer algebra | The entire structural implication, including the fibre remark | Verification that intersection-size colours coincide with orbitals (not coarser/finer) | High | "By the standard orbital theorem (Higman/Wielandt; Cameron §1.2) …; the computation is that intersection size separates exactly the orbitals." |
| E11 | Theorem 2 (constituents): family eigenspace dimensions A8 (1,84,175,700), D8 (1,84,50), E6 (1,35,84,700,300) | KNOWN IN SUBSTANCE | These are decompositions of induced trivial characters Ind(1) from the three stabilizers — classical character-table data (Frame's W(E8) character table; CHEVIE/GAP induction tables, cf. arXiv:math/0506377 and GAP-forum CHEVIE permutation-character recipe) | The decompositions, up to labelling | None as dimensions; but labels (which 84, which 700) are missing and are needed for E12 | High | Give Carter/Frame labels for each constituent, or state dimensions only and derive sharing from operator ranks (E12). |
| E12 | Theorem 2 (forcing): "constituents shared … 84 (all three), 700 (A8 and E6 only)"; "bridge ranks are forced to the shared dimensions" 85/85/785 | OVERCLAIMED/NEEDS CORRECTION | Michigan E8 irrep table: two 84s, four 700s (also two 175s, two 300s, two 50s, two 35s — every nontrivial dimension listed repeats except 70-type cases not present here). Equivariance gives rank ≤ sum of shared-constituent dimensions only after constituents are identified | Upper-bound mechanism | Identification of constituents across families; attainment of the bound is computation, not forcing | High | "Bridge ranks are at most 85/85/785 once constituents are identified by label; the deep operators attain the bounds (Gram spectra below), which itself proves the 84 (resp. 700) constituents are isomorphic across the families." Note: the E15 dimension agreement (26 = 3²+3²+2²+1+1+1+1) is an alternative identification proof — if the three 84s were not all isomorphic, the centralizer dimension would be < 26 — but the paper does not make that argument. |
| E13 | Gram spectra (576¹,96⁸⁴ / 6048¹,288⁸⁴ / 6048¹,588⁸⁴,36⁷⁰⁰), singular values, cycle eigenvalues as products 145,152 = 24·12√42·12√42, 4,032 = 4√6·14√3·12√2 | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Scalar-on-constituent action of equivariant maps (classical); product form then follows up to sign, sign fixed by the computed positive eigenvalue | Mechanism | Explicit spectra/singular values for these three bridges | Medium-high | As stated, with "product of singular values" justified by multiplicity-freeness plus the computed sign. |
| E14 | Theorem 3: centralizer algebra dimension 26 both by relation count and by 3²+3²+2²+1+1+1+1 | CLASSICAL/KNOWN | Centralizer algebra dimension = Σ (multiplicity of each irrep in the permutation module)² — standard Schur–Weyl/double-commutant fact underlying Cameron §1.2 and the Pasechnik–Kini centralizer-algebra identification | Formula and its meaning | Only the arithmetic instantiation | High | "Consistency check" (paper already says this); do not present as independent discovery. See E12: used in reverse it also certifies constituent identification. |
| E15 | Theorem 4: "ten triple types are not components of this algebra and are not determined by the pairwise relations"; "pairwise coherent configuration is the complete two-point architecture; triple census is genuine three-point information beyond it" | OVERCLAIMED/NEEDS CORRECTION | Non-determination is E5 (candidate-new in this setting, classical as a phenomenon). "Complete two-point architecture" is true by definition of the orbital configuration; "not components of this algebra" is undefined (types are not operators) | Tautological part | The E5 content, already counted | High | "Pairwise relations do not determine triple type (Mission 004, Thm 3); the rank-26 algebra is by construction the full algebra of W-invariant pair operators." Delete "not components". |

## 3. Mission 006 — 22 triple orbits (Crew 6071)

| # | Exact claim | Verdict | Closest prior art found | What the prior already contains | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E16 | (Signature, type) takes exactly 20 joint values | CANDIDATE-NEW AS STATED | No source found; follows from E3/E5 census data | Ingredients | The 20-class joint table | Medium | As E3. |
| E17 | W(E8) has exactly 22 orbits on A8×D8×E6 triples; 18 joint classes single orbits; two split at (32,22,32): A2+A1 → 29,030,400 + 14,515,200 (stabilizers 24, 48), A2+A1+A1 → 14,515,200 + 7,257,600 (stabilizers 48, 96) | CANDIDATE-NEW AS STATED | Searches: `"22 orbits" W(E8) triples subsystems`, `"145152000" E8 triples`, double-coset phrasings — nothing on point. Nearest neighbours are single-embedding orbit classification (Chenevier 2026) and, in a different group, triple-orbit counts inside E6 (Mostaque, Sept 2026, six orbits — different setting, not prior art for this table) | Orbit-counting method (stabilizer action on a fixed block) | The number 22, the two splits, sizes, stabilizers | Medium | Strongest candidate-new claim in the Atlas segment audited; still "no prior statement found", never "first". |
| E18 | Separating invariant: component pattern of (A∩D)∖(triple) in non-orthogonality graph; split values (14,10)/(18,6) and (12,10)/(16,6); invariant classes coincide exactly with the 22 orbits | CANDIDATE-NEW AS STATED | Leftover/connectivity invariants are a natural elementary device; no prior instance for these triples found | Device type | This invariant, its values, exact coincidence with orbits | Medium | Pair values to orbits explicitly as in Crew 6072/6073: A2+A1 29,030,400↔(14,10), 14,515,200↔(18,6); A2+A1+A1 14,515,200↔(16,6), 7,257,600↔(12,10). Mission 006 THEOREM/PAPER list the A2+A1+A1 patterns in the opposite order to the orbit sizes — ambiguous pairing, corrected in the audit; fix at source before republication. |
| E19 | Flattenings: for each type, AD/AE/DE counting matrices depend only on pair relation, hence lie in rank-26 algebra | KNOWN IN SUBSTANCE | Any W-equivariant matrix lies in the centralizer algebra, whose basis is the orbital (relation) matrices (Cameron §1.2; Pasechnik–Kini). The flattening for a fixed triple type is W-equivariant by construction | The implication in full | Explicit coefficient tables per type | High | "As equivariance forces, every flattening lies in the rank-26 algebra; coefficients are tabulated in the certificate." Do not present relation-constancy as a discovery. |
| E20 | Flattening ranks: AD/DE all 85; AE 785 for nine types, 85 for A3+A1 (700-eigenvalue exactly 0; Gram eigenvalues 348,364,800¹, 2,764,800⁸⁴); 1+84 persists in all thirty flattenings | CANDIDATE-NEW AS STATED | Rank ≤ shared-constituent bound is classical (E12); no prior flattening spectra for these families found | Bound and mechanism | Attainment everywhere, and the single A3+A1 annihilation of the 700 | Medium | As E17. The A3+A1 vanishing is the sharpest falsifiable spectral claim (Crew 6073 prediction P4). |
| E21 | "Smallest exact object/structure capturing the triple layer is the 22-class Schurian ternary orbital partition"; "not a two-point association scheme extension: no operator on pairs sees the split, because every flattening is already in the rank-26 algebra" | OVERCLAIMED/NEEDS CORRECTION | Ternary coherent configurations are partitions of Ω³ satisfying axioms C1–C3 (Chen–Ren–Ponomarenko §2.2, after Babai 2016; Mesner–Bhattacharya 1990 association schemes on triples); schurian means classes are G-orbits on Ω³. Here the partitioned set is A×D×E ⊂ X³, not X³, and C1–C3 are not checked (Crew 6073 Q2 itself asks whether a ternary algebra exists). Minimality proved (Crew 6072 Thm 4) is only: no W-invariant partition distinguishing all orbits has < 22 classes | Terminology and the class-count minimality | — | High | "The 22 W-orbits form the coarsest W-invariant partition of A×D×E that separates all triple orbits (22 classes, best possible); no W-invariant pair operator (equivalently, no relation-constant flattening) separates the split classes. Whether this extends to a ternary coherent configuration on X³ is open (Q2)." |
| E22 | Stabilizer of fixed A8 generated by eight A8 simple reflections + antipode; order 725,760 = \|W(E8)\|/960; antipode ∉ W(A8) via longest-element action i ↦ 9−i | KNOWN IN SUBSTANCE | −I is central in W(E8) and the A8 stabilizer is W(A8)×{±I} in substance (DPR Table 5: A8 reflection subgroup order 362,880, class size 960, so stabilizer order 725,760); longest-element diagram action is textbook | All ingredients | Clean explicit generator proof in-package | High | As stated; cite DPR for the orders. |

## 4. Hostile audit (Crew 6072)

| # | Exact claim | Verdict | Closest prior art | Contains | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E23 | Independent reconstruction (lattice roots, seeds orbited under 240 reflections, no Mission 006 code) confirms 20 classes / 22 orbits / splits / invariant / orbit table entry-for-entry | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Independent-reimplementation auditing is standard computational-proof practice | Method | This second route to E16–E18 | High | "Confirmed by an independent implementation" — strengthens E17/E18, adds no new mathematics. Shared conceptual assumptions (family completeness, seed types) remain; audit states this. |
| E24 | Precision: inv alone is not complete across classes ((14,8) in two orbits); (sig,type,inv) is complete; 22 minimal for a complete invariant partition | KNOWN IN SUBSTANCE | Invariant-partition blocks are unions of orbits — elementary | Minimality argument | The (14,8) counterexample datum | High | Keep exactly this formulation; it supersedes Mission 006's looser "invariant classes coincide" phrasing (true only for the combined invariant). |
| E25 | Flattening coefficients match; spectra pass trace/Frobenius/rank arithmetic; ranks 85/785, A3+A1 exception; eigenmatrix step remains Mission 005 lemma | UNRESOLVED | — | Coefficient recomputation | Within Crew 6072 alone, spectra are checked arithmetically against imported eigenmatrices, not re-derived; discharge requires rerunning Mission 001–003/005 verifiers or direct Gram-rank computation (Crew 6073 A4 says this) | High | "Flattening ranks confirmed conditional on the named eigenmatrix lemma (A4); coefficients confirmed unconditionally." REPORT's "CONFIRMED independently" should carry that qualifier for statement 6 only. |

## 5. Specialist validation (Crew 6073)

| # | Exact claim | Verdict | Closest prior art | Contains | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E26 | Formal theorem H1–H4; assumptions ledger A1–A7 with discharge routes; A8/D8 completeness proved in-programme by chain counting, E6 via DPR Table 5 | KNOWN IN SUBSTANCE | DPR 2013 for E6/completeness framework; hypothesis-ledger packaging is good practice, not new math | Framework | The explicit H/A ledger for this theorem | High | As stated. One tightening: A3 (component size → Dynkin type) should say type is read from the component *graph*, with size as a check — size alone (e.g. 12 roots) does not distinguish component shapes in general, and Mission 004 in fact typed by components. |
| E27 | Scrutiny guide: 30-min/2-hour/from-scratch falsification paths, predictions P1–P4, questions Q1–Q4 | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | — | — | This package | High | Claim as validation packaging. Q2 (ternary coherent algebra) and Q3 (why A3+A1 kills the 700) are genuinely open — see E28. |
| E28 | Q1 canonical separator? Q2 ternary coherent configuration axioms? Q3 representation-theoretic reason for A3+A1 vanishing? Q4 literature pointers? | UNRESOLVED | Ternary CC theory exists (Babai 2016; Chen–Ren–Ponomarenko 2026) but has not been applied to this partition; no canonical separator or vanishing explanation found in searched sources | Framework for Q2 | All four answers | High | Keep as open questions; do not let "Schurian ternary" (E21) pre-answer Q2. |
| E29 | A6: novelty conditional; "a prior public statement of the E6 five-orbital structure exists (TFPT atlas, 2026-10-24) blocking priority claims there; no exhaustive literature search certifies the 22-orbit table as new" | UNRESOLVED | The TFPT item was not among the five packages audited and was not independently verified in this audit; E6 five-orbital structure is in any case E11-classical in substance (induced character / orbitals) | Correct conditional stance | Verification of the TFPT statement and its exact content | Medium | Keep A6 verbatim; it is the model wording for the whole Atlas. This audit's searches are consistent with it. |

## 6. Physics separation

| # | Exact claim | Verdict | Prior | Contains | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| E30 | All five packages: "no physics claim / no physical claim; nothing derives or evidences Crystal Prism dynamics, constants, or cosmology" (6073 A7) | KNOWN IN SUBSTANCE | — | Correct scope | None | High | Keep verbatim everywhere, including abstracts and any public post. The 84/85/700/26 numbers are representation-theoretic facts about W(E8); no searched source and nothing in these packages connects them to a physical constant or dynamics. Any future physics use needs its own derivation, not citation of this census. |

## 7. Certificate layer (separated from mathematics)

- Byte-identical regeneration, independent verifiers, adversarial suites in
  Crews 6069–6073: **CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED** as a whole
  (E8/E23/E27). Method classical; artifacts specific.
- "Independent" everywhere means code-independent with shared named lemmas
  (family completeness, eigenmatrices). Specialist wording must keep the
  lemma list attached (Crew 6073 does; Mission 004/005 abstracts are
  looser).
- Adversarial corruption rejection proves the verifier checks the
  certificate's internal consistency; it does not prove the certificate
  describes the right families — that rests on E1/E26.

## 8. Corrections list (apply before any republication; frozen files untouched here)

1. **Constituent identification (E7/E12).** Supply Carter/Frame labels for
   the 84 and 700 constituents in each family, or prove sharing via
   nonzero equivariant operators / the dimension-26 agreement. Replace
   "ranks are forced" with "bounded above by …, attained by …". Replace
   "same 1+84 subspace" with "isomorphic 1- and 84-dimensional
   constituents".
2. **Ternary/minimality language (E21).** Replace "smallest exact
   object/structure" and "Schurian ternary orbital partition" with the
   E21 safest wording; ternary coherent configuration on X³ is open (Q2).
3. **Pair-operator scope (E21).** "No operator on pairs" →
   "no W-invariant (relation-constant) pair operator".
4. **Invariant pairing order (E18).** Mission 006 THEOREM §2–3 / PAPER §3
   list A2+A1+A1 patterns (12,10)/(16,6) against orbit sizes in the order
   that invites the wrong pairing; audit pairing is
   14,515,200↔(16,6), 7,257,600↔(12,10). State pairings explicitly.
5. **Flattening confirmation qualifier (E25).** Crew 6072 "CONFIRMED"
   needs "conditional on eigenmatrix lemma A4" for spectra/ranks.
6. **Component typing (E26/A3).** Type by component graph; root count as
   check only.
7. **References.** Mission 004 reference list gives no years/venues for
   Bourbaki/Humphreys/Bannai–Ito/Douglass–Pfeiffer–Röhrle; add full
   citations (DPR verified below). "Humphreys, Reflection Groups and
   Coxeter Groups, Weyl group actions and orbitals" — orbitals are
   Wielandt/Higman theory; cite Cameron or Wielandt for E10.

## 9. Search log — 2026-12-28

Queries run (multiple phrasings per topic; results screened, key sources
opened and read, citations below verified from opened text):

1. `E8 subsystems A8 D8 E6 intersection Weyl group orbits subsystems` —
   DPR-type tables, maximal subsystems; no triple census.
2. `"960" A8 subsystems E8 "135" D8 1120 E6` — DPR Table 5 hit with all
   three counts; opened.
3. `coherent configuration orbitals permutation group centralizer algebra
   rank sum squares multiplicities Schurian` — Cameron; Pasechnik–Kini;
   opened Cameron.
4. `ternary coherent configuration orbitals triples group action higher
   order association scheme` — Chen–Ren–Ponomarenko arXiv:2604.17687;
   Mesner–Bhattacharya 1990 via that paper; opened.
5. `W(E8) irreducible representations dimensions 84 700 character table` —
   Michigan orthogonal-models table; opened; two 84s, four 700s verified.
6. `"145152000" E8 triples A8 D8 E6` — no relevant hit.
7. `"22 orbits" W(E8) triples subsystems` — Chenevier embeddings note;
   no 22-orbit triple table.
8. `permutation representation Weyl group E8 cosets A8 D8 E6 constituents
   84 700` — induce/restrict matrices arXiv:math/0506377, Frame 960p
   permutation character.
9. `double cosets Weyl group E8 maximal subsystem A8 D8 orbitals` —
   maximal subsystem lists only.
10. `intersection of three subsystem subgroups E8 A8 D8 E6 root subsystem`
    — Borel–de Siebenthal; E6-internal triple orbits (different setting).
11. `Douglass Pfeiffer Roehrle reflection subgroups … 2013 journal` —
    bibliographic details verified (Comm. Algebra 41(7), 2574–2592,
    doi:10.1080/00927872.2012.661005, arXiv:1101.5893).
12. `association scheme Bose Mesner algebra eigenspaces multiplicities
    permutation representation centralizer dimension` — centralizer =
    Bose–Mesner, multiplicity-free iff commutative.
13. `"A2+A1+A1" E8 triple intersection subsystem census` — no census hit.
14. `"960p" permutation character W(E8) Frame` — no direct hit (Frame via
    query 8).
15. `CHEVIE Weyl group E8 induced trivial character A8 D8 E6 permutation
    character decomposition` — CHEVIE InductionTable recipe (GAP forum);
    constituent decompositions are classical computable data.
16. `tensor flattening rank coherent configuration three point orbits
    pairwise relations do not determine triples` — no on-point prior art.
17. `"rank 26" coherent configuration E8 A8 D8 E6` — no relevant hit.

Coverage limits: web-indexed sources only; no MathSciNet/zbMATH, no
textbook full-text (Carter, Bourbaki, Bannai–Ito tables), no GAP/CHEVIE
database query, no thesis search. Candidate-new verdicts are conditional
on exactly this coverage.

## 10. Verified citations (opened/read 2026-12-28; nothing invented)

- J. M. Douglass, G. Pfeiffer, G. Röhrle, *On reflection subgroups of
  finite Coxeter groups*, Communications in Algebra 41(7) (2013),
  2574–2592. doi:10.1080/00927872.2012.661005; arXiv:1101.5893. Table 5:
  W(E8) reflection-subgroup classes incl. E6 (1120), D8 (135), A8 (960).
  https://maths.nuigalway.ie/research/Preprints/2011/IRL-GLWY-2011-002.pdf
- P. J. Cameron, *Coherent configurations, association schemes and
  permutation groups* (preprint, Queen Mary). §1.1 definitions, §1.2
  Schurian = G-orbits on pairs, fibres = G-orbits on points, §1.3
  homogeneous iff transitive.
  https://webspace.maths.qmul.ac.uk/p.j.cameron/preprints/cap.pdf
- G. Chen, Q. Ren, I. Ponomarenko, *On circulant ternary coherent
  configurations of prime degree*, arXiv:2604.17687 (2026). §2.2 m-ary CC
  axioms C1–C3, schurian = Orb_m(G); cites Babai (2016) multidimensional
  CCs and Mesner–Bhattacharya (1990) association schemes on triples.
  https://arxiv.org/html/2604.17687
- *Complexity of the variety of orthogonal models for irreps of Weyl
  groups* (Univ. of Michigan table). E8 section lists irrep dimensions:
  84 twice, 700 four times, 175/300/50/35 twice each.
  https://websites.umich.edu/jrs/data/models/stats/complexity
- *Induce/Restrict Matrices for Exceptional Weyl Groups*,
  arXiv:math/0506377 (2005). Induced-character tables; cites Frame's
  permutation character 960p for W(A8) in W(E8)/{±1}.
  https://arxiv.org/pdf/math/0506377v1
- G. Chenevier, *Weyl orbits of embeddings of root systems* (27 Jan
  2026). Single-embedding orbit classification; A8, D8 (two embedding
  orbits), E6 in E8; result "presumably folklore".
  http://gaetan.chenevier.perso.math.cnrs.fr/articles/weyl_orbits_of_embeddings.pdf
- D. V. Pasechnik, K. Kini, *A GAP package for computation with coherent
  configurations* (2010). Schurian CC basis algebra = centralizer algebra
  of the permutation representation. (Search-result text read; PDF not
  opened in full — used only for that standard identification, also in
  Cameron.)

## 11. Counts

30 claim rows (E1–E30), tallied authoritatively below.

## 12. Row-by-row tally (authoritative)

E1 CLASSICAL · E2 KNOWN-IN-SUBSTANCE · E3 CANDIDATE-AS-STATED ·
E4 CANDIDATE-PACKAGED · E5 CANDIDATE-AS-STATED · E6 CANDIDATE-PACKAGED ·
E7 OVERCLAIMED · E8 CANDIDATE-PACKAGED · E9 CANDIDATE-PACKAGED ·
E10 KNOWN-IN-SUBSTANCE · E11 KNOWN-IN-SUBSTANCE · E12 OVERCLAIMED ·
E13 CANDIDATE-PACKAGED · E14 CLASSICAL · E15 OVERCLAIMED ·
E16 CANDIDATE-AS-STATED · E17 CANDIDATE-AS-STATED ·
E18 CANDIDATE-AS-STATED · E19 KNOWN-IN-SUBSTANCE · E20 CANDIDATE-AS-STATED ·
E21 OVERCLAIMED · E22 KNOWN-IN-SUBSTANCE · E23 CANDIDATE-PACKAGED ·
E24 KNOWN-IN-SUBSTANCE · E25 UNRESOLVED · E26 KNOWN-IN-SUBSTANCE ·
E27 CANDIDATE-PACKAGED · E28 UNRESOLVED · E29 UNRESOLVED ·
E30 KNOWN-IN-SUBSTANCE.

Totals: CLASSICAL/KNOWN 2 · KNOWN IN SUBSTANCE 8 ·
CANDIDATE-NEW AS STATED 6 · CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED 7 ·
UNRESOLVED 3 · OVERCLAIMED/NEEDS CORRECTION 4. Sum = 30.
