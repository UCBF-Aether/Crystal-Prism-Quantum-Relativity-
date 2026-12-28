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
