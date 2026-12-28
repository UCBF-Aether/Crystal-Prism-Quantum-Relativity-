# Claim table - Crew 6074 prior-art audit

| Classification | Claims |
|---|---:|
| CLASSICAL/KNOWN | 40 |
| KNOWN IN SUBSTANCE | 57 |
| CANDIDATE-NEW AS STATED | 33 |
| CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | 35 |
| UNRESOLVED | 11 |
| OVERCLAIMED/NEEDS CORRECTION | 18 |
| **Total material claims audited** | **194** |

Each part below gives, per claim: exact claim, verdict, closest prior art with verified citation/link, what the source does and does not contain, residual difference, confidence, and safest public wording.


---

# Part A — Prior-art audit: BERPC / Paper 11, Galois chord spectrum, fiber classification, moment integrality

**Audit date:** 2026-12-28. **Scope audited only:** `crew6023_berpc_theorem`,
`crew6021_berpc_extend`, `~/workspace/theory/BERPC-paper` (Paper 11; its
`THEOREM.md` is byte-identical to Crew 6023's, verified by `diff`),
`crew6029_galois`, `crew6031_fiber`, `crew6035_moments` — exact claims in
their `THEOREM.md` / `REPORT.md` / `README.md` / Paper 11 text.
No frozen package was edited, nobody was contacted, nothing was pushed.

**Verdict vocabulary (exactly one per row):** CLASSICAL/KNOWN ·
KNOWN IN SUBSTANCE · CANDIDATE-NEW AS STATED ·
CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED · UNRESOLVED ·
OVERCLAIMED/NEEDS CORRECTION.

**Three-layer separation, applied throughout.** (i) *Mathematics*: the
finite exact statements. (ii) *Certificate packaging*: generator +
certificate + independent verifier + adversarial suite — a reproducibility
artefact, not a mathematical novelty claim in itself. (iii) *Physics*:
**no physics is proved anywhere in the audited packages**, and the packages
themselves say so (Paper 11 §7; each THEOREM.md "no physics claim"). 137 is
a position count, not a derivation of α; nothing here is evidence for a
physical lattice, a scale, or dynamics. Any presentation that upgrades
these censuses into physics is overclaimed (row X1).

**Headline finding.** Every Lie-theoretic count is classical and correctly
credited. The genuinely candidate-new layer is narrow and exactly the one
the packages already isolate: the census of known subsystems *relative to
one specific coordinate-pair golden-ratio projection*
π(x) = (x₁+φx₅, x₂+φx₆, x₃+φx₇)/√(2+φ), dropped pair (x₄,x₈), and the
derived Galois/fiber/moment tables for that projection. No independent
precedent for that layer was located in this audit; the only located source
for the exact formula / 137 positions / 76 difference shells is Cory
Brent's own July 2026 shelling. That is a *negative search result*, not
proof of priority — hence "candidate-new", never "first".

**One substantive correction (row B10).** This projection is **not**
icosahedral / A5-symmetric. Its visible symmetry is the 48 signed
coordinate permutations (octahedral), its shells have octahedral sizes
(1, 8, 6, 6, 24, 12, 6, 24, 24, 8, 12, 6 positions), and Crew 6031 itself
proves the octahedral mechanism. Elser–Sloane / Moody–Patera / Dechant
concern the *different*, genuinely icosahedral H4 construction. Calling
π "the icosahedral projection" (Paper 11 §1, §6; Crew 6021 table) conflates
the two and, ironically, *undersells* the residual: π is not the classical
H4 projection, so the classical papers do not contain its census.

## Verified citations used below

- **[DPR]** J. M. Douglass, G. Pfeiffer, G. Röhrle, "On reflection subgroups
  of finite Coxeter groups", *Communications in Algebra* **41** (2013),
  no. 7, 2574–2592, DOI 10.1080/00927872.2012.661005; arXiv:1101.5893.
  Opened and checked: Table 5 (W(E8)) lists A2 class 1120, E6 class 1120,
  D5 (order 1920) class 7560, A2D5 (order 11520) class 30240, A3D5 class
  7560. https://arxiv.org/abs/1101.5893
- **[ES]** V. Elser, N. J. A. Sloane, "A highly symmetric four-dimensional
  quasicrystal", *J. Phys. A: Math. Gen.* **20** (1987) 6161,
  DOI 10.1088/0305-4470/20/18/016. Abstract verified at publisher page:
  4D quasicrystal, point group (3,3,5) order 14400, projection of E8,
  3D icosahedral cross-section.
  https://beta.iopscience.iop.org/article/10.1088/0305-4470/20/18/016
- **[MP]** R. V. Moody, J. Patera, "Quasicrystals and icosians",
  *J. Phys. A: Math. Gen.* **26** (1993) 2829,
  DOI 10.1088/0305-4470/26/12/022. Abstract verified: quasicrystals of
  dimensions 1–4 governed by E8, icosian ring over Q(√5), cut-and-projection,
  concentric-shell decomposition and shell-counting formula.
  https://iopscience.iop.org/article/10.1088/0305-4470/26/12/022/pdf
- **[SM]** J.-F. Sadoc, R. Mosseri, "The E8 lattice and quasicrystals",
  *J. Phys. A* **26** (1993) 1789 (also *J. Non-Cryst. Solids* 153/154
  (1993) 247–252). Verified via citing sources: foliation of E8 into
  successive shells about a vertex, shell-by-shell 4D {3,3,5} quasicrystal.
  No DOI asserted here (not verified at publisher page in this audit).
- **[De]** P.-P. Dechant, "The birth of E8 out of the spinors of the
  icosahedron", *Proc. R. Soc. A* **472** (2016) 2185, arXiv:1602.05985;
  companion "The E8 geometry from a Clifford perspective",
  *Adv. Appl. Clifford Algebras* (2016), DOI 10.1007/s00006-016-0675-9.
  Abstracts opened: 240 E8 roots as double cover of the 120 H3 elements in
  the 8D Clifford algebra of 3D space; E8 splits into H4-invariant
  subspaces (previously known, Dechant says so).
- **[Shi]** J.-Y. Shi, "Some numeric results on root systems",
  *Pacific J. Math.* **160** (1993) no. 1: g(E8) = 1120 rank-2 subsystems
  of type A2. https://msp.org/pjm/1993/160-1/pjm-v160-n1-p12-p.pdf
  Corroborated in print by Lemma 5.8 ("exactly 1120 root subsystems of
  type A2 of E8") in the 2025 cubic-fourfolds preprint located by Crew 6021.
- **[27]** 27 lines / W(E6) / W(D5) stabilizer: e.g. Planat–Solé (2008,
  arXiv:0811.2109) and Elsenhans–Jahnel: permutations of the 27 lines =
  W(E6), order 51840; line stabilizer W(D5), 51840/27 = 1920.
- **[BdS]** Borel–de Siebenthal: maximal-rank subgroups of E8 include
  E6×A2 (standard; stated in DPR's introduction via Carter/Borel–de
  Siebenthal algorithm, and in every maximal-subgroup table).
- **[DGS/BB]** Spherical designs: Delsarte–Goethals–Seidel 1977;
  Bannai–Bannai, "A survey on spherical designs and algebraic combinatorics
  on spheres", *European J. Combin.* **30** (2009) 1392–1425: every shell
  of the E8 lattice is a spherical 7-design (Venkov; de la Harpe–Pache).
  https://www.math.unipd.it/~alvise/PHD_2024/LEZIONI/SPHERE/PDF/BANNAI%20Survey.pdf
- **[Inv]** Weyl-invariant degrees for E8 = {2,8,12,14,18,20,24,30}:
  Chevalley–Shephard–Todd; table verified in Perelomov,
  *Communications in Mathematics* **28** (2020) 301–305,
  DOI 10.2478/cm-2020-0024. https://cm.episciences.org/9515/pdf
- **[CC]** Coherent configurations / orbitals: Higman's theory; orbitals
  of a group action form a (Schurian) coherent configuration — standard,
  e.g. Chen–Ponomarenko, arXiv:1606.09438, and the definition/intersection
  numbers in Ars Math. Contemp. **12** (2017) 111–126.
- **[Brent26]** C. Brent, July 2026 shelling of π: 137 positions, 76
  difference shells (Zenodo record 21329337, published 2026-07-13 v2, as
  returned by search; also Academia/TeraOpenScience copies). This is the
  author's own prior work, not independent prior art.
  https://zenodo.org/records/21329337

## Claim table

| ID | Exact claim (source) | Verdict | Closest prior art (verified) | What the source does / does not contain | Residual | Confidence | Safest wording |
|---|---|---|---|---|---|---|---|
| B1 | E8 roots (112 D8 + 128 spinor); E6×A2 maximal subsystem; branching 248=(78,1)+(1,8)+(27,3)+(27̄,3̄) (6021, Paper 11 §6) | CLASSICAL/KNOWN | [BdS], [DPR] intro | Contains maximal-rank classification incl. E6×A2; branching is standard representation theory. No projection, no census. | None | High | "Classical; credited, not claimed." |
| B2 | Exactly 1,120 A2 subsystems and 1,120 distinct E6 centralizers, 72 roots each (6023 Thm 1, first half) | CLASSICAL/KNOWN | [DPR] Table 5: A2 class 1120, E6 class 1120; [Shi] g(E8)=1120 | Contains the counts and single conjugacy class. Does not contain any projection-relative signature. | None for the count; the 1:1 A2↔E6-centralizer reading is immediate from E6×A2. | High | "1,120 (known: DPR Table 5; Shi 1993)." |
| B3 | E6 signatures take exactly 45 occupancy values; position counts {35:80, 51:512, 64:120, 72:408} (6023 Thm 1, second half) | CANDIDATE-NEW AS STATED | [ES]/[MP]/[De] for E8 projection geometry in general; [Brent26] for π itself | Classical sources contain the H4/icosian projection and shell counting for *that* construction; none contains π, its 12 shells, or E6 occupancy signatures. | The whole 45-class table relative to π. | Medium (negative search) | "Exact census relative to π; no precedent located in audit of 2026-12-28; novelty conditional." |
| B4 | Each E6 contains 27 D5; 30,240 (E6,D5) pairs; 7,560 distinct D5; each D5 in exactly 4 E6 centralizers (6023 Thm 2) | CLASSICAL/KNOWN | [27]: 27 = 51840/1920, line stabilizer W(D5); [DPR] Table 5: D5 class 7560, A2D5 class 30240 | Contains 27, 7,560, 30,240. "Each D5 in exactly 4" is 30240/7560 once flags are identified with (E6,D5) pairs (see B8). No signatures. | None | High | "Counts known (27 lines; DPR Table 5); agreement is a check." |
| B5 | Per-E6 D5 position distribution: exactly four patterns locked to E6 position count (35→{17:6,19:1,27:16,34:4}; 51→{27:15,40:12}; 64→{32:1,34:8,40:18}; 72→{40:27}); 19-position D5 exists iff minimum E6, then exactly one (6023 Thm 3; 6021) | CANDIDATE-NEW AS STATED | None located; [27] gives only that the 27 D5 form one W(E6) orbit | W(E6)-transitivity does not determine π-position counts, which break the orbit into the stated patterns. | Entire pattern lock. | Medium | As B3. Never "first". |
| B6 | Distinct-D5 position distribution {17:120, 19:20, 27:2240, 32:30, 34:320, 40:4830}; exactly 196 distinct occupancy signatures (6023 Thm 4) | CANDIDATE-NEW AS STATED | None located | DPR counts D5s; it does not label them by π-occupancy. | Entire distribution + 196. | Medium | As B3. |
| B7 | Global unique occupancy σ\*=(4,0,0,0,0,0,24,0,0,0,12,0): exactly one distinct D5 in the whole census, 19 positions, 4 containing E6; 20 distinct 19-position D5 exist (6023 Thm 5; Paper 11 headline) | CANDIDATE-NEW AS STATED | None located | No classical source defines π-occupancy, so none can contain σ\* or its uniqueness. | Headline result, as a statement about π. | Medium | "For the projection π as defined, σ\* occurs for exactly one D5 subsystem (certificate + independent verifier). Novelty conditional on prior-art search." |
| B8 | Corollary: via imported DPR lemma (single D5 class, 7,560; 30,240 A2D5 flags; D5 root set recoverable from its 20 reflections), Thm 2–5 hold over *all* D5 root subsystems of E8 (6023 Corollary) | KNOWN IN SUBSTANCE | [DPR] Table 5, opened and checked line by line | DPR contains the class sizes. The flag↔(E6,D5)-pair identification and root-set-from-reflections step are the packages' bridge; they are elementary but should be spelled out, since an A2D5 reflection subgroup a priori packages an A2 and a D5, and the reader must see the A2 is the orthogonal complement whose centralizer is the E6. | Bridge exposition only. | High | Keep corollary explicitly conditional on [DPR]; add one sentence proving flag = (E6,D5) pair. |
| B9 | Signature-count per E6 not invariant (6–26); among 80 minimum E6 only 8 have the old 8-signature pattern, 72 have 10; minimum-position D5 unique in its E6 only for 64-position E6 (6021) | CANDIDATE-NEW AS STATED | None located | Same as B5/B6. | Whole refinement; also correctly *retracts* over-generalisation of BERPC-1.0 T4. | Medium | Present as correction of T4 scope, census-relative. |
| B10 | π described as "icosahedral projection" / "E8→A5→3⊕5 icosahedral projection" (Paper 11 §1, §6; 6021 table; [Brent26] title) | OVERCLAIMED/NEEDS CORRECTION | [ES]/[MP]/[De] (genuinely icosahedral H4); Crew 6031 Thm 3 (48 signed permutations, octahedral orbits = shells) | Classical icosahedral projection is E8→H4 (two 600-cells, φ-scaled). π drops a coordinate pair, has octahedral symmetry and shell sizes 6/8/12/24 — not icosahedral, and no A5 action is exhibited. | Wording only; mathematics unaffected. Fixing it strengthens B3–B7 (π ≠ classical projection). | High | "Coordinate-pair golden-ratio projection π (octahedral symmetry), distinct from the classical E8→H4 icosahedral projection of Elser–Sloane/Moody–Patera." |
| B11 | Proof packaging: certificate with witnesses for every object, independent verifier (different enumeration routes: A2 scan; A3-orthogonal-complement census = 7,560), adversarial corruptions rejected mathematically (6023, Paper 11 §8) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | [DPR] used GAP/CHEVIE classification algorithms | DPR is also computer-assisted classification, but publishes tables, not a witness certificate + independent verifier for a projection census. | The artefact, not a theorem. | High | "Reproducible exact census: certificate + independent verifier supplied." Do not claim methodological priority. |
| G12 | Census: 240 roots → 137 positions, fibers 60×1+64×2+13×4, 12 shells, root counts [4,16,6,24,48,12,24,48,24,16,12,6] (6029 Thm 1; 6031 Thm 1; 6023 Defs) | CANDIDATE-NEW AS STATED | [Brent26] (author's own July 2026); [MP] shell counting for icosian quasicrystals | MP counts shells of a different construction; no classical source located gives 137/12 for π. | Table relative to π. | Medium | As B3; cite [Brent26] as own prior shelling. |
| G13 | Quarter-turn T(a,b)=(b,−a) per coordinate pair permutes roots, order 4, T²=−I, induces multiplicity-preserving bijection on 137 positions, cycle structure 1 + 34×4 (6029 Thm 2) | KNOWN IN SUBSTANCE | Signed-permutation / complex-structure automorphisms of E8 are standard (T is an orthogonal signed permutation preserving both root kinds — the package's own proof is three lines) | Classical sources contain E8 automorphisms and complex structures in substance; the specific cycle census on π-positions is the package's computation. | Cycle census only. | High | "T is an elementary signed-permutation automorphism; its action on the 137 positions is censused exactly." |
| G14 | Chord conjugation d²(Tp,Tq) = conj(d²(p,q)) under φ→φ′; T swaps physical/internal numerators up to scale (6029 Thm 3) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | [MP]/[ES]: Galois conjugation exchanging physical/internal space in golden cut-and-project is classical; icosians over Q(√5) | Classical theory has the conjugation mechanism for the H4/icosian scheme. It does not state this identity for π realised by an actual E8 signed permutation. | Explicit realisation + proof for π. | High | "Classical Galois mechanism, realised explicitly for π by T." |
| G15 | Squared-chord spectrum: exactly 76 distinct values over 9,316 pairs, W=28,538; conjugate of every value present with identical unweighted count and identical W (6029 Thm 4) | CANDIDATE-NEW AS STATED | [Brent26] 76 difference shells (own work) | No independent source located with the 76-value table, counts, or W for π. Invariance itself follows from G13+G14. | Table; invariance is corollary of mechanism. | Medium | As B3. |
| G16 | Shell pairing: radius²(Tp)=conj(radius²(p)); exactly two self-conjugate shells (origin, r²=1); other ten in five conjugate pairs, equal counts/multiplicities (6029 Thm 5) | CANDIDATE-NEW AS STATED | [MP] shell decomposition (different construction) | MP does not contain π's 12 shells or their pairing. | Pairing table. | Medium | As B3. |
| G17 | Weighted moments M₁..M₆ = 43200, 97200, 277200, 4637736/5, 3491532, 28824741/2, all rational; trace d²+conj(d²) takes exactly 10 values {1,3/2,2,3,7/2,4,5,11/2,6,8} (6029 Thm 6) | CANDIDATE-NEW AS STATED | Rationality follows from G14 (classical mechanism) | Values and 10-value trace collapse are π-specific computations; no prior table located. | Values. | Medium | As B3; rationality credited to Galois mechanism. |
| G18 | Attribution: "137 positions / 76 difference shells for this projection are Cory Brent's July 2026 shelling" (6029 prior-art note) | UNRESOLVED | [Brent26] located (Zenodo 2026-07-13 v2; July 12, 2026 dated copies) | Search confirms the author's July 2026 disclosure and finds no earlier independent source for the exact formula, but web search cannot prove no earlier source exists (books, theses, non-indexed preprints, equivalent formula under change of coordinates). | Priority. | — | "Earliest source located in this audit is the author's July 2026 shelling; priority not established." |
| F19 | Fiber classification complete: 60 singletons (D8, dropped (0,0)); 64 doublets (spinor, antipodal dropped pairs, inner product +1, 32/32 sign split); 13 quartets (12 axis-cross, inner products {0,0,1,1,1,1}; origin quartet {(±2,±2)}, {−2,−2,0,0,0,0}); no mixed fiber (6031 Thm 2) | CANDIDATE-NEW AS STATED | None located; proof is dropped-pair case analysis | No classical source classifies π-fibers (π itself not in classical sources located). | Classification + shell assignment. | Medium | As B3; note proof is elementary case analysis. |
| F20 | Octahedral mechanism: 48 signed coordinate permutations act on positions, lift to roots; orbits exactly the 12 shells; stabilizers 48/6/8/8/2/4/8/2/2/6/4/8 (6031 Thm 3) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Signed permutations preserving root kinds: elementary/standard | Mechanism is transparent once π is defined; orbit= shell identification and stabilizer list are the certified computation. This row is also the evidence for correction B10. | Certified orbit census. | High | "Octahedral symmetry of π, censused exactly." |
| F21 | Shell incidence tensor A[d²][s][t] per position constant, reciprocity N_sA=N_tA′, row sums 136 (+1), reconstruction 9,316 / 28,538 (6031 Thm 4) | KNOWN IN SUBSTANCE | Forced by F20 group action (package itself: "Forced by (3)") | Constancy/reciprocity are standard orbit-counting consequences; tensor entries are π-specific data. | Tensor values as data. | High | "Incidence constancy follows from the octahedral action; tensor supplied in certificate." |
| F22 | Association-scheme verdict NO: 77 d² relations do not form an association scheme; 70/77 relations have nonconstant intersection numbers; explicit counterexample c=18/5−(11/5)φ, a=14/5−(8/5)φ, b=2−φ, pairs (5,126) vs (10,131) counts 0 vs 4 (6031 Thm 5) | CANDIDATE-NEW AS STATED | [CC] definitions; general fact distance relations need not form a scheme | Classical theory supplies the definition and the general warning, not this configuration's verdict, 70/77 count, or counterexample. | Verdict + count + witness. | Medium | As B3. |
| F23 | Orbitals of a group action form a coherent configuration; intersection numbers constant for orbital relations (6031 Thm 6, general part) | CLASSICAL/KNOWN | [CC] Higman; Schurian coherent configurations | Contains the general theorem. Package correctly credits it ("standard, credited"). | None | High | "Standard (Higman); credited." |
| F24 | 587 ordered pair orbitals; sizes {1:1, 6:40, 8:12, 12:12, 24:282, 48:240}; 12 diagonal orbitals = shells; 61 self-transpose; orbitals refine 554 (shell-pair,d²) classes (523 single, 29 split in 2, 2 split in 3) (6031 Thm 6, census part) | CANDIDATE-NEW AS STATED | [CC] general theory only | No prior census of this action located. | Entire census + refinement split. | Medium | As B3. |
| F25 | Wording: "neighbour count A[d²][s][t] per position is constant across s" (6031 Thm 4) | OVERCLAIMED/NEEDS CORRECTION | F20/F21 internal logic | As written it asserts constancy across source shells, which is false in general and not what is proved; proved constancy is across positions *within* shell s. | One-word fix in any future revision (frozen package untouched by this audit). | High | "…constant across positions in shell s." |
| M26 | Fiber weighting = root pairs: M_k = Σ_{roots r<s} \|P(r−s)\|^{2k} for all k≥1; same-fiber pairs contribute 0; unweighted denominators [1,5,5,100,16,8000,32000], k=1..7 (6035 Thm 1) | KNOWN IN SUBSTANCE | Bookkeeping/grouping identity | Identity is immediate grouping by position pair; unweighted denominator table is π-specific computation. | Denominator contrast table. | High | "Weighting identity (grouping); unweighted contrast computed exactly." |
| M27 | Galois parametrization d²=(U+s/√5)/2, s∈Z, U∈½Z, trace U, norm (5U²−s²)/20; projector A=(I_ret+B/√5)/2, B=[[−1,2],[2,1]], B²=5I, A+A′=I_ret; T fixes U, sends s→−s; 76 (U,s) types, symmetric counts (6035 Thm 2) | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | [MP]/G14 classical Galois mechanism | Algebra is a repackaging of φ-conjugation for π; s-integrality proof (parity/mod-8) and 76-type symmetry are the package's explicit form. | Explicit (U,s) form + integrality. | High | "Explicit (U,s) form of the classical Galois conjugation for π." |
| M28 | Moment expansion M_k=2^{−k}Σ_m binom(k,2m)5^{−m}A_{k−2m,2m}, A-integral; termwise denominators; M₁..M₇ denominators exactly [1,1,1,5,1,2,5], values incl. M₇=320691204/5 (6035 Thm 3) | CANDIDATE-NEW AS STATED | None located | No prior termwise denominator accounting for π located. | Expansion table. | Medium | As B3. |
| M29 | Design isotropy: Δ₁=Δ₂=Δ₃=0; E8 roots spherical 7-design; Weyl-invariant degrees 2,8,12,…; no non-isotropic invariant below degree 8 (6035 Thm 4, mechanism part) | CLASSICAL/KNOWN | [DGS/BB] E8 shells are 7-designs; [Inv] degrees {2,8,12,14,18,20,24,30} | Contains both facts. Package correctly credits them. | None | High | "Classical (Venkov; Chevalley–Shephard–Todd); credited." |
| M30 | First deviation values Δ₄=4536/5, Δ₅=16632, Δ₆=382041/2, Δ₇=8915454/5 (6035 Thm 4, values part) | CANDIDATE-NEW AS STATED | [Inv]/[DGS/BB] predict *where* deviation starts (degree 8), not π's values | Classical theory does not contain π-projector deviations. | Values. | Medium | As B3. |
| M31 | Why M₅ integral: Δ₅=(55/3)Δ₄ for π and independently for coordinate rank-3 projector (5400→99000); degree-10 invariants = norm²×degree-8, so multiple is fixed; 55/3 cancels denominator 5 (6035 Thm 5) | KNOWN IN SUBSTANCE | [Inv]: invariant ring degrees ⇒ degree-10 space spanned by (deg2)(deg8) | Invariant theory forces proportionality for any rank-3 projector; the specific multiple 55/3 and denominator cancellation arithmetic are the package's identification. | Numeric multiple + cancellation reading. | High | "Proportionality forced by invariant degrees; multiple 55/3 computed exactly for rank-3 projectors." |
| M32 | Sharpness: k=6 degree-12 enters (denominator 2), k=7 denominator 5, exploratory k=8 denominator 4000; no all-k integrality (6035 Thm 6) | UNRESOLVED | [Inv] degree 12 generator exists | k=6,7 are certified in-package; k=8 is explicitly labelled exploratory, outside the certificate bars — do not quote 4000 as theorem-grade until certified. | k=8 status. | — | "k≤7 certified; k=8 exploratory only." |
| X1 | Any physics reading: 137 ⇒ α, physical lattice/scale/dynamics, particle interpretation of σ\*/shells/moments (explicitly *not* claimed in packages; Paper 11 §7) | OVERCLAIMED/NEEDS CORRECTION | — | No audited package proves or claims physics; classical sources likewise prove none here. | Whole layer: absent. | High | "Mathematics only; no physical claim." (Keep verbatim in every presentation.) |
| X2 | Citing Totaro for E6/D5 flag counts (instruction: Totaro is wrong for this; DPR is correct) | OVERCLAIMED/NEEDS CORRECTION | [DPR] Table 5 (verified); Totaro located in search only for E8-torsors / invariant degrees, no D5 flag table | DPR contains exactly 1120/7560/30240. No Totaro source located containing these flag counts. | Citation hygiene. | High | Cite [DPR] Comm. Algebra 41 (2013) 2574–2592, Table 5; do not cite Totaro for flags. |

**Counts (34 rows):** CLASSICAL/KNOWN 5 (B1, B2, B4, F23, M29) ·
KNOWN IN SUBSTANCE 5 (B8, G13, F21, M26, M31) ·
CANDIDATE-NEW AS STATED 14 (B3, B5, B6, B7, B9, G12, G15, G16, G17, F19,
F22, F24, M28, M30) · CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED 4
(B11, G14, F20, M27) · UNRESOLVED 2 (G18, M32) ·
OVERCLAIMED/NEEDS CORRECTION 4 (B10, F25, X1, X2).

Note on double-counting: G12 restates the census already in B3's setting;
it is kept as its own row because Crew 6029/6031 state it as a theorem
item. The 14 "candidate-new as stated" rows are facets of one
projection-relative census, not 14 independent discoveries — present them
as one atlas with facets.

## Search log (2026-12-28)

Queries run (multiple phrasings per claim family; results opened for every
citation relied on above):

1. "Douglass Pfeiffer Rohrle reflection subgroups Weyl groups E8 D5 7560
   A2D5 flags" → DPR PDF opened; Table 5 values verified by find (7560,
   30240, 1120). Follow-up: journal/DOI query → Comm. Algebra 41 (2013),
   DOI 10.1080/00927872.2012.661005.
2. "Elser Sloane 1987 E8 roots projection icosahedral quasicrystal H4" →
   publisher page opened; citation/DOI/abstract verified.
3. "Moody Patera E8 quasicrystals shell decomposition golden ratio
   projection" → publisher page opened; citation/DOI/abstract verified.
   (Also surfaced [Brent26] copies — author's own work.)
4. "E8 roots projection 137 points shells golden ratio three dimensional"
   → only [Brent26] (Zenodo/Academia/Facebook copies) for exact 137/π.
5. "\"1120\" A2 subsystems E8 root subsystems" → [Shi] 1993 (g(E8)=1120)
   and 2025 Lemma 5.8.
6. "Dechant 2016 E8 icosahedron spinors Clifford algebra projection" →
   full text opened; DOI 10.1007/s00006-016-0675-9; H4-splitting noted as
   previously known by Dechant himself.
7. "E8 roots spherical 7-design Weyl invariant degrees 2 8 12" and
   "spherical design E8 lattice shells 7-design Delsarte Goethals Seidel"
   → Bannai–Bannai survey (E8 shells 7-designs), Perelomov degrees table.
8. "orbitals group action coherent configuration association scheme
   intersection numbers theorem" → Higman/CC standard sources.
9. "cut and project Galois conjugation physical internal space golden
   ratio quasicrystal" → classical physical/internal + Galois-conjugate
   embedding (q,q′) confirmed in substance.
10. "27 lines cubic surface W(E6) D5 stabilizer 1920" → Planat–Solé,
    Elsenhans–Jahnel.
11. "\"7560\" D5 subsystems E8 projection signature occupancy" → no
    relevant hit (negative).
12. "\"137\" E8 projection \"76\" chord spectrum Galois" → only author's
    own posts (negative for independent prior art).
13. "Totaro E8 D5 subsystems count reflection subgroups" → Totaro only
    for E8-torsors/degrees; no flag table (supports X2).
14. "Sadoc Mosseri 1993 E8 shelling quasicrystal DOI" → J. Phys. A 26,
    1789 (1993) via citing paper; J. Non-Cryst. Solids 153/154, 247–252.
15. "E8 projection octahedral symmetry shells 12 fiber multiplicity roots"
    → no independent π source; author's shelling only.
16. "E8 lattice complex structure quarter turn signed permutation
    automorphism J squared -I" → complex structures on E8 in substance
    (incl. a 2026 Gaussian-code note with a different pairing); nothing
    with π's chord spectrum.
17. "\"(x1 + phi\" E8 projection roots" → exact formula only in author's
    own computational derivation copies.
18. "association scheme distance relations not association scheme
    counterexample…" → general definitions only.
19. "invariant polynomials Weyl group E8 degrees Chevalley Shephard Todd
    2 8 12 14 18 20 24 30" → Perelomov table verified.
20. "E8 root system subsystem A2 E6 centralizer Borel de Siebenthal
    maximal subsystem" → E6×A2 in maximal list confirmed.

**Negative-result limits.** Web search indexes the open web, not books
(Bourbaki, Humphreys, Conway–Sloane SPLAG), theses, or paywalled full text
(Elser–Sloane/Moody–Patera verified at abstract level only). Equivalent
formulas under coordinate relabelling, different normalisation, or
different names ("A5 projection" misnomer included) can evade exact-string
search. A finite census this elementary could exist as an exercise,
appendix table, or unpublished computation. Therefore every
CANDIDATE-NEW verdict means exactly: *no precedent located in this audit*,
confidence Medium, and the packages' existing "novelty conditional"
wording must be retained verbatim. Priority (G18) is unresolved.

## Corrections needed (for future revisions; frozen packages untouched)

1. **B10 (main):** stop calling π icosahedral/A5. Rename to
   coordinate-pair golden-ratio projection with octahedral symmetry, and
   explicitly distinguish from Elser–Sloane/Moody–Patera H4 projection.
   Paper 11 §1/§6 and Crew 6021 table are the places.
2. **F25:** 6031 Thm 4 "constant across s" → "constant across positions
   in shell s".
3. **B8:** add the one-sentence flag↔(E6,D5) identification in the
   corollary; cite DPR with journal/DOI (Comm. Algebra 41 (2013)
   2574–2592, DOI 10.1080/00927872.2012.661005), not arXiv alone.
4. **References:** give full citations/DOIs verified here for [ES], [MP],
   [De] (Proc. R. Soc. A 472 (2016) 2185, not only arXiv:1602.05985);
   [SM] as J. Phys. A 26 (1993) 1789. Never cite Totaro for flags (X2).
5. **M32:** keep k=8 denominator 4000 labelled exploratory everywhere;
   certify before theorem-grade use.
6. **G18:** attribute 137/76 as "author's July 2026 shelling, earliest
   located", not established priority.
7. Keep X1 separation in every public presentation: census ≠ physics,
   137 ≠ α derivation.


---

# Part B — Subsystem censuses: prior-art audit (2026-12-28)

Scope audited only: Crew 6037 staircase overlay, 6040 E7-56, 6042 D5/27-lines,
6045 A4, 6048 D4 triality, 6051 A2xA2, 6054 A1xE7, 6057 A5. Exact claims are
from each frozen `THEOREM.md` (REPORT.md checked for novelty/physics wording).
No frozen file was edited; no contact or push was made.

## Bottom line

The mathematics is overwhelmingly classical. Every subsystem type, every
branching rule, and — decisively — every global subsystem count in these
eight packages already appears in the published reflection-subgroup table of
Douglass–Pfeiffer–Röhrle (DPR), Table 5 for W(E8): A1 120, A2 1,120,
A2² 67,200, A4 24,192, D4 3,150, A5 40,320, E6 1,120, E7 120, A4² 12,096,
D4² 1,575, A2⁴ 11,200, A1E7 120, A2E6 1,120, A1A2A5 40,320. The staircase
itself is the mapped M-theory/GUT/del Pezzo E_n staircase; it is never the
only staircase and must never be worded that way. What can plausibly be
candidate-new is not any headline count but (i) a few fine-grained
intersection/relative-position distributions stated in exactly this form,
and (ii) the assembled, independently verified, adversarially tested
certificate packages. No package makes a physics claim, and none of this
mathematics by itself derives a physical constant, coupling, or dynamics.

Verdict key (exactly one per row): CLASSICAL/KNOWN = stated in prior art;
KNOWN IN SUBSTANCE = forced by / immediate from published structure, even if
this exact table was not located; CANDIDATE-NEW AS STATED = exact statement
not located and not a trivial corollary (negative-search only, not proof of
first); CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED = content known/derivable,
residual is the assembled machine-verified package; UNRESOLVED;
OVERCLAIMED/NEEDS CORRECTION.

## Verified prior-art keys

- [MS96] Morrison & Seiberg, “Extremal Transitions and Five-Dimensional
  Supersymmetric Field Theories”, arXiv:hep-th/9609070 (1996), Nucl. Phys.
  B483:229–247 (1997), https://arxiv.org/abs/hep-th/9609070 — E_n list
  E8,E7,E6,E5=Spin(10),E4=SU(5),E3=SU(3)xSU(2),E2=SU(2)xU(1),E1=SU(2),
  plus Ẽ1=U(1), E0=none; del Pezzo / M-theory framing. Contains the
  staircase and low-end conventions; does not contain overlay chord tables.
- [BdS49] Borel & de Siebenthal, Comment. Math. Helv. 23:200–221 (1949),
  as cited in DPR; maximal-rank subsystem algorithm. E8 maximal semisimple
  types D8,A8,A4xA4,E6xA2,E7xA1 also verified in search result summary of
  Borel–de Siebenthal theory. Contains types/conjugacy route; no censuses.
- [DPR] Douglass, Pfeiffer & Röhrle, “On Reflection Subgroups of Finite
  Coxeter Groups”, arXiv:1101.5893, https://ar5iv.labs.arxiv.org/html/1101.5893
  — opened and Table 5 (W(E8)) read directly 2026-12-28: all counts listed
  in the bottom line above, plus W(E7) E6 count 28. Contains global counts
  and conjugacy classes; does not contain pair/triple intersection
  distributions, sector dot censuses, or weight difference/sum tables.
- [Shi93] Jian-yi Shi, “Some numeric results on root systems”, Pacific J.
  Math. 160(1), 1993, https://msp.org/pjm/1993/160-1/pjm-v160-n1-p12-p.pdf
  — opened; g(E8)=1,120 rank-2 (A2) subsystems. Contains A2 count; not
  A2 relative positions.
- [McKay76] McKay, Patera & Sharp, “Branching rules and Clebsch–Gordan
  series for E8”, J. Math. Phys. 17:1371–1375 (1976),
  https://pubs.aip.org/aip/jmp/article-abstract/17/8/1371/224892/Branching-rules-and-Clebsch-Gordan-series-for-E8?redirectedFrom=fulltext
  — abstract lists all 14 maximal semisimple subalgebras incl. A1-E7,
  A2-E6, A4-A4, A1-A2-A5. Contains branching programme/types; full tables
  paywalled, not inspected line-by-line.
- [Slansky81] Slansky, “Group theory for unified model building”, Phys.
  Rept. 79(1):1–128 (1981), https://web2.ph.utexas.edu/~vadim/Classes/2004f/Slansky.pdf
  — branching/subgroup tables for E6/E7/E8. Contains standard branchings;
  not these censuses.
- [Manivel05] Manivel, “Configurations of lines and models of Lie algebras”,
  arXiv:math/0507118 (2005), https://arxiv.org/pdf/math/0507118 — 27 lines =
  E6 minuscule weights, 28 bitangents / 56 = E7 minuscule weights, Gosset
  3_21, Steiner complexes, double-six/tritangent correspondences. Contains
  classical configurations; not root-projection fiber censuses.
- [LS] Liebeck–Seitz maximal-subgroup classification, via Testerman survey
  slides (2012) https://www.isibang.ac.in/~statmath/conferences/glttg/Bangalore_Testerman.pdf
  and Liebeck–Saxl–Seitz, Proc. London Math. Soc. 65 (1992) 297–325
  (search-verified). Contains maximal subsystem types/conjugacy; no counts
  of translates or intersections.
- [Gosset/Schläfli/Petersen graphs] Gosset graph 56 vertices, valency 27,
  distance-regular (search-verified, en.wikipedia.org/wiki/Gosset_graph);
  Schläfli srg(27,16,10,8), 45 tritangents, 36 double sixes (search-verified
  cubic-surface sources); Petersen srg(10,3,0,1) (search-verified).
  Contain graph parameters; not the ambient-E8 sector packaging.

Confidence: High = exact prior statement opened/verified; Medium = substance
forced by verified structure but exact table not located; Low would be used
for UNRESOLVED (none needed below).

## Crew 6037 — Staircase overlay

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B1 | Nested chain E8>E7>E6>E5=D5>E4=A4>E3=A2xA1 by node deletion | CLASSICAL/KNOWN | [MS96] staircase; [BdS49] node deletion. Contains chain/types; not overlay in one E8 | None | High | “the classical E_n staircase, overlaid in one E8” |
| B2 | E1=U1, E2=U1xU1, zero algebra roots, span roots 2/4 | OVERCLAIMED/NEEDS CORRECTION | [MS96]: E1=SU(2), Ẽ1=U(1), E2=SU(2)xU(1). Theorem does flag “CPQR-convention”, so internal text is honest; any external “the E1/E2” wording collides | Naming only; span-vs-algebra distinction is sound and useful | High | Always “CPQR-convention abelian steps (not Seiberg E1/E2)” |
| B3 | T1 span/algebra counts 0,2,4,8,20,40,72,126,240; complements E8,E7,D6,A5,A4,A3,A2,A1; mixed counts; entry layers 2,2,4,12,20,32,54,114 | KNOWN IN SUBSTANCE | Root counts of types + [BdS49]/[DPR] complements force increments (differences of known counts). Exact entry-layer list not located | Assembled overlay table | High | “entry layers computed for this overlay; increments are differences of classical root counts” |
| B4 | T2 entry layer = smallest step containing simple-coefficient support; antipodal preserves layer | KNOWN IN SUBSTANCE | Parabolic/subsystem support is textbook root theory (Bourbaki via [DPR] refs). No source states it as “entry mechanism” | Clean formulation + two-route verification | High | “support criterion, certified for all 240 roots” |
| B5 | T3 full 36-cell entry-layer x inner-product chord census; highlights; chords by smallest containing step 28/162/590/1776/5319/20805; antipodal by layer | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Root-pair inner-product profile per root (1,56,126,56,1) is standard; no entry-layer chord table located in multiple phrasings | The exact 36-cell table as a certified package | Medium | “no matching table found in searched sources; novelty conditional” |
| B6 | T4 120 E7 translates; pair intersections 60/D6 x3,780, 72/E6 x3,360 by defining-root dot | KNOWN IN SUBSTANCE | [DPR] E7/A1E7 =120; intersection = roots orthogonal to both defining roots, type by span A1xA1/A2 — forced. Pair counts are double-counting | Typed pair census in one place | High | “120 classical E7s; pair intersections certified” |
| B7 | T5 1,120 E6 translates; intersections 40/24/20/12 with counts 45,360/151,200/362,880/67,200 | KNOWN IN SUBSTANCE | [Shi93]/[DPR] 1,120 A2/E6/A2E6. Intersection sizes forced by A2 relative position (B8); exact frequencies not located | Frequency table | Medium | As B5 |
| B8 | T6 exactly four A2 relative positions with cross-dot censuses and generated/complement types | CANDIDATE-NEW AS STATED | Orbit/double-coset structure is classical ([DPR] conjugacy), but this 4-row cross-census classification was not located in any phrasing | The classification table itself (negative-search only) | Medium | “four relative positions, certified; no matching table found — conditional” |
| B9 | T7 canonical step vs all E7/E6 translate intersection distributions | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Follows from B6–B8 + nesting; exact distributions not located | Distribution package | Medium | As B5 |

## Crew 6040 — E7 56

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B10 | T1 240=126+2+112; 56 weights x2 fibers; 248=(133,1)+(1,3)+(56,2) | CLASSICAL/KNOWN | [BdS49]/[McKay76]/[Slansky81] A1xE7 branching. Contains decomposition; not fiber wording | Root-projection realization | High | “root-level shadow of the classical branching” |
| B11 | T2 56 weights, norm, 28 antipodal pairs, pair dots {2:756,-2:756,-6:28}, no orthogonal pairs | KNOWN IN SUBSTANCE | [Manivel05] minuscule 56, 28 opposite pairs, Gosset 3_21. Pair-dot frequencies forced by Gosset graph (756 edges) + antipodes | Frequency table | High | “Gosset weight geometry, censused” |
| B12 | T3 difference census 939 distinct, roots x12; sum census 883 | KNOWN IN SUBSTANCE | Minuscule weight differences containing roots is standard; exact multiplicity profile not located | Exact profiles | Medium | “difference/sum profiles certified” |
| B13 | T4 unique dominant minuscule ω7; Weyl transitive on 56 | CLASSICAL/KNOWN | Minuscule classification [Manivel05]. Contains both | None | High | “classical minuscule orbit” |
| B14 | T5 root-weight incidence 27/72/27, 12/32/12; 28 weight-orthogonal E6s, pairwise ∩=40/D5, each root in 16 | KNOWN IN SUBSTANCE | [DPR] W(E7) E6 count =28 exactly. Incidence numbers forced by counts/transitivity; ∩=40 table not located | Incidence package | High | “the classical 28 E6s, incidence certified” |
| B15 | T6 branchings 56=1+27+27+1 (E6xU1), 12+32+12 (D6xA1) | CLASSICAL/KNOWN | [Slansky81]/[Manivel05] restriction branching. Contains splits | Charge/dot realization | High | “classical branching, realized on weights” |
| B16 | T7 Gosset graph 27-regular, common neighbours 16/10/0; triple census; 1,008 zero-sum quadruples (630+378) | KNOWN IN SUBSTANCE | Gosset distance-regular parameters known; neighbourhood = Schläfli known. Triple/quadruple exact counts not located | Triple/quadruple tables | Medium | “Gosset parameters classical; triple/quadruple census certified” |

## Crew 6042 — D5 / 27 lines

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B17 | T1 240=72+6+162; 54 weights x3, 6 A2 values x27; 27+27bar; 248 branching | CLASSICAL/KNOWN | [BdS49]/[McKay76] A2xE6; [Slansky81]. Contains branching | Projection fibers | High | As B10 |
| B18 | T2 27 weights ω1, pair dots {4/3:216,-8/3:135}, cross-sector census | KNOWN IN SUBSTANCE | [Manivel05] 27 minuscule weights; Schläfli degrees 16/10 force pair counts | Cross-sector table | High | “27-line weight geometry, censused” |
| B19 | T3 differences 343 (roots x6), sums 243 | KNOWN IN SUBSTANCE | As B12 | Exact profiles | Medium | As B12 |
| B20 | T4 Weyl transitive on 27 | CLASSICAL/KNOWN | [Manivel05] W(E6) action, order 51,840 | None | High | Classical |
| B21 | T5 bijection 27 weights ↔ 27 D5 subsystems of E6; ∩ 20/A4 x216, 24/D4 x135; each root in 15; completeness by enumeration | KNOWN IN SUBSTANCE | D5 = stabilizer of a line / minuscule weight is classical ([Manivel05] spin10↔line); 27 = |W(E6)|/|W(D5)|. Exact ∩ table + self-contained completeness enumeration not located as such | Bijection packaged with completeness proof | High | “classical line–D5 correspondence, completeness certified in-package” |
| B22 | T6 Schläfli srg(27,16,10,8), meet srg(27,10,1,5), triples, 45 tritangents, 72 sixes, 36 double sixes | CLASSICAL/KNOWN | Cubic-surface classical theory (search-verified: srg parameters, 45 tritangents, 36 double sixes). Sixes count 72 follows (each line in 16 sixes) | Triple census table | High | “classical 27-line combinatorics” |
| B23 | T7 D5 branching 27=1+16+10 with pair censuses | CLASSICAL/KNOWN | Standard SO(10) branching [Slansky81]; contains split | Pair censuses | High | Classical branching |

## Crew 6045 — A4

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B24 | T1 240=20+20+200, A4 orthogonal complement A4 | CLASSICAL/KNOWN | [BdS49] A4xA4 maximal; [McKay76] lists A4-A4 | Explicit simples | High | Classical maximal subsystem |
| B25 | T2–T3 30 projection weights (5,5bar,10,10bar), four 50-sectors, joint bijection, norm split 16/5+24/5 | KNOWN IN SUBSTANCE | Branching 248=(24,1)+(1,24)+(10,5)+(10bar,5bar)+(5,10)+(5bar,10bar) verified in F-theory/GUT source (search). Sector sizes = representation dimensions; joint bijection is the root shadow | Bijection formulation | High | “root shadow of classical A4xA4 branching” |
| B26 | T4 weight pair/difference/sum censuses for 5- and 10-orbits | KNOWN IN SUBSTANCE | A4 minuscule weights (all fundamental weights minuscule in type A) — standard | Exact profiles | Medium | Certified profiles |
| B27 | T5 Petersen graph srg(10,3,0,1) in each 10-orbit | KNOWN IN SUBSTANCE | Petersen = Kneser(5,2), 2-subsets disjoint; A4 10-weights are 2-subset weights. Graph params classical | Identification in situ | High | “the 10-orbit is the Petersen graph” (not a discovery claim) |
| B28 | T6 5,806,080 ordered chains; 24,192 A4 subsystems; 2,016 through each root | CLASSICAL/KNOWN | [DPR] Table 5: A4 count 24,192 exactly. Chain count = 24,192x240 bases. Through-root by transitivity/double count | Chain-count derivation route | High | “24,192 — the published reflection-subgroup count, re-derived by chains” |
| B29 | Corollary 12,096 A4xA4 decompositions [IMPORTED conjugacy] | CLASSICAL/KNOWN | [DPR] A4² count 12,096 exactly. Import label is honest and correct | None | High | Keep “[imported]” or cite DPR directly |

## Crew 6048 — D4 triality

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B30 | T1 240=24+24+64+64+64; sectors biject to 8x8 weight pairs; 248 branching | CLASSICAL/KNOWN | D4xD4 branching (28,1)+(1,28)+(8v,8v)+(8s,8s)+(8c,8c) verified in 1997 heterotic source (search) and class-S source. Note D4xD4 is not maximal in E8 (inside D8) — theorem does not claim maximality | Sector bijection wording | High | “classical D4xD4 branching” |
| B31 | T2 each 8: pair dots, K2,2,2,2, differences/sums recover 24 D4 roots | KNOWN IN SUBSTANCE | 8v/8s/8c weight sets standard; difference/sum recovery is elementary from explicit sets | “Remembers the root system” formulation | Medium | Certified formulation |
| B32 | T3 incidence; 12 weight-orthogonal roots = A3; 4 per sector, 12 total | KNOWN IN SUBSTANCE | Stabilizer/root-subsystem structure standard; exact counts by double-counting | Table | Medium | Certified |
| B33 | T4 sector internal/cross dot censuses, all census-identical | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Triality forces census-identity; exact numbers not located | Exact census numbers | Medium | Conditional package wording |
| B34 | T5 explicit triality matrix T, order 3, leaf cycle, 6 fixed roots = A2 | KNOWN IN SUBSTANCE | Triality outer automorphism S3 classical; explicit matrix is a realization, fixed-root count follows from trace/eigenstructure | Explicit matrix in certificate | High | “explicit triality matrix exhibited” |
| B35 | T6 diagonal TxT preserves E8, cycles sectors, 12 fixed roots; TxI does not preserve E8 | KNOWN IN SUBSTANCE | Compensating-triality fact verified in 1997 source: triality rotations in one D4 undone by the other. Fixed counts elementary | Sharp TxI negative statement in-package | High | “diagonal triality — the classical compensating action, certified” |
| B36 | T7 full S3 diagonal; T8 3,628,800 chains, 3,150 D4 subsystems, 315/root; corollary 1,575 D4xD4 [imported] | CLASSICAL/KNOWN | [DPR] D4 =3,150 and D4² =1,575 exactly; Out(D4)=S3 classical. Import label honest | Chain route | High | Cite DPR for counts |

## Crew 6051 — A2xA2

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B37 | T1 (A2xA2)x(A2xA2), 240=24+216, complements, norm splits; 248=4x8+8x27 | KNOWN IN SUBSTANCE | A2⁴ subsystem in [DPR] (11,200); branching via E6 trinification chain [Slansky81]. Exact 8x27 form is arithmetic of iterated branching | Quadruple realization | High | “iterated classical branching” |
| B38 | T2 eight 27-sectors, type patterns, 3x3x3 bijection | KNOWN IN SUBSTANCE | Sector dimensions forced by B37 branching; sign patterns convention-dependent (theorem discloses) | Pattern table | Medium | Certified, convention stated |
| B39 | T3 weight triangles: differences = 6 A2 roots, sums = negatives | KNOWN IN SUBSTANCE | A2 minuscule 3/3bar elementary | Formulation | High | Certified |
| B40 | T4 sector internal/cross dot censuses | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Conjugacy forces identity; exact numbers not located | Exact numbers | Medium | Conditional package |
| B41 | T5 incidence; roots orthogonal to one A2 =72 (E6 shadow), to a pair =12 | KNOWN IN SUBSTANCE | A2 complement E6 classical [BdS49]; 72=18+54 bookkeeping | Bookkeeping table | High | Classical complement |
| B42 | T6–T7 1,120 A2; 120 partners each; 67,200 orthogonal pairs; complement A2xA2; 11,200 quadruples, unique completion of each pair | CLASSICAL/KNOWN | [Shi93] 1,120; [DPR] A2² =67,200, A2⁴ =11,200 exactly. Unique completion follows: 11,200x6 pairs-per-quadruple / 67,200 =1. Partner count 120 = 2x67,200/1,120 | Unique-completion phrasing | High | “published counts; unique completion by double-counting, certified” |

## Crew 6054 — A1xE7 global

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B43 | T1 120 blocks B(u), bijection A1 pairs ↔ E7s; exhaustiveness imports maximal classification | CLASSICAL/KNOWN | [DPR] A1/E7/A1E7 all =120; [BdS49]/[LS] maximality. Import label honest | Block formulation | High | Cite DPR/BdS |
| B44 | T2 Weyl transitive on 120 blocks | CLASSICAL/KNOWN | Single conjugacy class in [DPR] | None | High | Classical |
| B45 | T3 pair intersections 60/D6, 72/E6 (same as B6) | KNOWN IN SUBSTANCE | As B6 (duplicate of overlay T4 — cross-crew repetition, not independent novelty) | — | High | Do not count twice in Atlas novelty tally |
| B46 | T4 incidence: each root in 63 blocks; pairs in 63/36/30 by dot | KNOWN IN SUBSTANCE | Double-counting from B43/B45 + root profile; exact values not located | Incidence table | Medium | Certified incidence |
| B47 | T5 triple intersections 26/30/40/72 with counts and dot-pattern split (4,4,4 splits) | CANDIDATE-NEW AS STATED | No triple-intersection distribution located in multiple phrasings; not a one-line corollary of pair data (the (4,4,4) split is the content) | Triple census (negative-search only) | Medium | “triple census certified; no matching table found — conditional” |
| B48 | T6 unique completion: w=u∓v root, B(w) ⊇ B(u)∩B(v), unique; 1,120 size-72 triples | CANDIDATE-NEW AS STATED | Root arithmetic u∓v is elementary, but the unique-completion classification as stated was not located; 1,120 = E6 count [DPR] is consistent background | Completion phenomenon as stated | Medium | As B47 |

## Crew 6057 — A5

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B49 | §1 240=30+6+2+202, complement A2+A1 | CLASSICAL/KNOWN | [McKay76] A1-A2-A5 maximal type; [DPR] A1A2A5 =40,320 | Explicit simples | High | Classical maximal subsystem |
| B50 | §2 sectors 72/90/40, weights 12/30/20 fibers 6/3/2, joint-label bijection, chirality locking, 248 branching | KNOWN IN SUBSTANCE | Branching dimensions classical ([McKay76]/[Slansky81] programme); fiber sizes = sector/weights arithmetic; chirality pairing forced by conjugation | Bijection + chirality formulation | High | “root shadow of classical branching; labels bijective, certified” |
| B51 | §3–§4 weight and sector pair/difference/sum censuses | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Exact profiles not located; forced by explicit weight sets | Exact tables | Medium | Conditional package |
| B52 | §5 58,060,800 chains, 1,440 bases, orbit 40,320 = ALL A5 subsystems, transitive, 5,040/root, 40,320 decompositions, no imported lemma | CLASSICAL/KNOWN | [DPR] A5 =40,320 and A1A2A5 =40,320 exactly — count, transitivity (one class), and decompositions are published. “No imported lemma” is a proof-route virtue, not novelty of the count | Self-contained chain/orbit proof | High | “40,320 — published count, re-proved here with no imported conjugacy lemma” |
| B53 | §6 pair-intersection distribution vs fixed A5, typed, with size-6 split A2/3A1 and size-12 split A3/A2xA2 | CANDIDATE-NEW AS STATED | No pair-intersection distribution for A5 subsystems located (exact-number and phrasing searches negative); splits show size alone does not determine type — genuine content beyond DPR | Typed distribution (negative-search only) | Medium | “typed pair-intersection census certified; no matching table found — conditional” |

## Certificate layer and physics layer (separate from mathematics)

| # | Exact claim | Verdict | Closest prior art; contains / doesn't | Residual | Conf. | Safest wording |
|---|---|---|---|---|---|---|
| B54 | Each package: certificate.json + independent verifier sharing no code + adversarial corruption suite, byte-identical regeneration, preregistration where stated | CANDIDATE-NEW ONLY AS PACKAGED/CERTIFIED | Computer-assisted subsystem classification itself is prior art ([DPR] GAP/CHEVIE computation). The specific stdlib-only certificate+verifier+adversarial bundle per census was not located | The verification bundle as an artifact | Medium | “machine-verified census package” — never “first computer proof” |
| B55 | “No physics claim” in all eight THEOREM/REPORT files; counts are not derived constants | CLASSICAL/KNOWN | Correctly scoped. Staircase physics context is [MS96] M-theory/GUT/del Pezzo; subsystem counts (120, 1,120, 40,320…) are pure combinatorics | None — boundary is already right | High | Keep verbatim; any CPQR seat must be earned separately by scoring/action/falsification |

## Corrections required before any external wording

1. **E1/E2 naming (B2)** — the only OVERCLAIMED row, and only if the
   “CPQR-convention” qualifier is dropped. Seiberg/Morrison: E1=SU(2),
   Ẽ1=U(1), E2=SU(2)xU(1). Never present U1/U1xU1 steps as the standard
   staircase low end, and never call this staircase the only staircase.
2. **Global counts must cite DPR/Shi, not novelty language.** 120, 1,120,
   67,200, 11,200, 24,192, 12,096, 3,150, 1,575, 40,320 are published
   (DPR Table 5; Shi 1993 for A2). “No imported lemma” (A5) may be claimed
   as proof self-containedness only.
3. **Imported corollaries stay labelled** (A4 12,096; D4 1,575; A1xE7
   exhaustiveness) or are replaced by direct DPR citations, which actually
   prove them.
4. **Duplicate content counted once:** overlay T4 = A1xE7 T3; A2 count
   appears in 6037/6051; E6-translate data in 6037/6054-adjacent form.
   Atlas-level novelty tallies must not double-count.
5. **Candidate-new rows (B8, B47, B48, B53)** are negative-search results,
   not established firsts. Wording must stay “no matching table found in
   searched sources; novelty conditional” until a specialist (root-system /
   reflection-subgroup literature, incl. Carter, Dyer–Lehrer,
   Felikson–Tumarkin tables) confirms absence.
6. **Convention-dependence disclosed in-package must travel with claims:**
   A2xA2 +/- patterns, D4 s/c labels and T-cycle direction, A4 B-side orbit
   labels, A5 chirality pairing. Sector sizes/counts are invariant; labels
   are not canonical.
7. No correction to the physics boundary: it is already correct (B55).

## Search log (2026-12-28) and negative-result limits

Queries run (multiple phrasings per claim family): E_n staircase del Pezzo
Seiberg symmetry enhancement; Borel de Siebenthal maximal subsystems E8;
number of A2 subsystems E8 1120 Shi; E7 56 minuscule Gosset 3_21; 27 lines
Schläfli double six tritangent; E8 branching A4xA4 / D4xD4 triality /
A2⁴ trinification / A5xA2xA1; “24192”/“40320” reflection subgroups;
reflection subgroups W(E8) Douglass table; Petersen srg(10,3,0,1);
27 D5 subsystems E6; E8 entry-layer chord census; intersections of E7
subsystems / 120 blocks incidence; “67200” orthogonal A2 pairs quadruple
11200; pair intersections A5 subsystems E8 40320; Slansky branching;
Liebeck–Seitz maximal subgroups; minuscule weight differences E6/E7;
Morrison–Seiberg extremal transitions; “58,060,800” A5 chains.
Sources opened and read directly: DPR arXiv:1101.5893 (incl. Table 5),
Shi 1993 PDF, McKay–Patera–Sharp 1976 abstract page. Others verified at
search-result level with exact URLs in the key list; paywalled branching
tables (McKay76 full text, Slansky tables) were not inspected line-by-line.

Negative limits: web search cannot prove absence from books (Bourbaki,
Carter, Humphreys), CHEVIE/GAP data tables, or non-indexed theses; exact
census numbers may exist inside computer-algebra data without being stated
as theorems. Hence every CANDIDATE-NEW verdict is conditional. Conversely,
positive classical verdicts rest on opened tables (DPR/Shi) or multiple
independent verified sources, not on absence.

## Summary counts

55 material claim rows: CLASSICAL/KNOWN 19; KNOWN IN SUBSTANCE 25;
CANDIDATE-NEW AS STATED 4 (B8, B47, B48, B53); CANDIDATE-NEW ONLY AS
PACKAGED/CERTIFIED 6 (B5, B9, B33, B40, B51, B54); UNRESOLVED 0;
OVERCLAIMED/NEEDS CORRECTION 1 (B2, naming only, already qualified
in-package). Mathematics / certificate / physics are separated in B54–B55:
the residual novelty is fine census tables plus verification packaging;
there is no physics content to audit because none is claimed.


---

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


---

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


---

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
