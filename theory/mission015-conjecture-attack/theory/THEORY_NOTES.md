# Mission 015 (child B) — Proof-mechanism theory for the energy-separation conjecture

**Status labels.** **Lemma/Proposition** = proved here from stated hypotheses
(modulo standard facts cited in PRIOR_ART.md). **Conjecture/Open** = not proved.
Atlas E8 frozen, DOI 10.5281/zenodo.25718183; nothing here revises it.
Inputs: M012 (E8 key = one-step WL histogram energy, five generators,
quotient+variance), M013 (full 16-energy generalizes E6/E7/D8, outside-8
fails), M014 (conditional reconstruction from discrete signed WL + equal
histograms; outer obstruction; sharpness counterexamples; finite certificate
133 configs / 3,108 reps, zero non-pooled collisions).

**Conjecture under attack (M014, restated with one necessary refinement,
Lemma 7 below).** Let Φ be irreducible simply-laced, ℱ a family of ordered
k-tuples 𝒮=(Φ₁,…,Φ_k) of maximal proper closed subsystems, each Φ_i in a
fixed W(Φ)-class. Then the full color-energy vector E=(E_b)_{b∈{0,1}^k}
separates W(Φ)-orbits on ℱ — **provided ℱ is Out-rigid** (no g∈Aut(Φ)\W(Φ)
maps a member of ℱ to a non-W-conjugate member of ℱ); without that proviso
the correct conclusion is Aut(Φ)-orbit separation.

Notation as M014: c(r)∈{0,1}^k membership pattern, Φ_b fiber, n_b=|Φ_b|,
n(r,c)=#{s∈Φ_c:(r,s)=1}, B_{b,c}=Σ_{r∈Φ_b}n(r,c),
E_b=Σ_{r∈Φ_b}Σ_c n(r,c)², A=A₁ plus-matrix, P_b fiber projection,
D=⊕_c J_{n_c}, E_b=tr(P_bADA). Roots normalized (r,r)=2.
For I⊆[k]: Ψ_I=∩_{i∈I}Φ_i (Ψ_∅=Φ), a closed subsystem;
U_I(r)=#{s∈Ψ_I:(r,s)=1}=Σ_{c⊇I}n(r,c) (upper-set marginal count);
G_I=Σ_{s∈Ψ_I} ssᵀ ∈ End(V), Q_I(r)=rᵀG_Ir=Σ_{s∈Ψ_I}(r,s)².

---

## 1. The intersection Gram operators control all marginals

**Lemma 1 (Marginal formula).** For every I⊆[k] and r∈Φ,
$$U_I(r)=\tfrac12 Q_I(r)-4\,\mathbf 1_{r\in\Psi_I},\qquad
G_I=\sum_j 2h_j\,\mathrm{Proj}_{V_j},$$
where Ψ_I=⊔_j Ψ_{I,j} is the irreducible decomposition, V_j=span Ψ_{I,j},
h_j the Coxeter (=dual Coxeter, simply-laced) number of Ψ_{I,j}.
In particular if Ψ_I is irreducible of maximal rank, G_I=2h_I·Id_V and
U_I(r)=2h_I−4·1_{r∈Ψ_I} depends only on whether r∈Ψ_I; and the plus-degree
inside an irreducible subsystem, for r in component j, is v₊=2h_j−4.

*Proof.* If r∉Ψ_I then (r,s)∉{±2} for s∈Ψ_I (else s=±r∈Ψ_I by symmetry),
and s↦−s pairs the values ±1, so #{s:(r,s)=1}=#{s:(r,s)=−1} and
Q_I(r)=2U_I(r). If r∈Ψ_I, the terms s=±r contribute 4+4 to Q_I, the
±1-terms contribute v₊+v₋=2v₊ (v₋=v₊ by antipode), so Q_I(r)=8+2U_I(r).
Both cases give the formula. For G_I: Σ_{s∈Ψ_{I,j}}ssᵀ commutes with
W(Ψ_{I,j}), whose reflection representation on V_j is irreducible, so it is
λ_j Id on V_j (Schur) and 0 on V_j^⊥; taking traces,
λ_j·rank_j=Σ_s(s,s)=2|Ψ_{I,j}|=2·rank_j·h_j (standard: |Ψ|=rank·h), so
λ_j=2h_j. Components have orthogonal spans. Maximal-rank irreducible:
V_j=V. Plus-degree: U_I(r) with r∈Ψ_I, Q_I(r)=2h_j(r,r)=4h_j. ∎

*Remark.* Lemma 1 is the root-rigidity input that abstract colored graphs
lack: marginal neighbor counts into any intersection are a **quadratic form
in r** (plus a fiber-constant indicator), with spectrum read off the
intersection's component Coxeter numbers.

**Lemma 2 (Block counts ⟺ intersection Gram traces).** The block-count
matrix B=(B_{b,c}) is linearly equivalent (Möbius inversion on the Boolean
lattice, both directions explicit) to the data
$$N_{I,J}:=\sum_{b\supseteq I,\,c\supseteq J}B_{b,c}
=\tfrac12\operatorname{tr}(G_IG_J)-4\,|\Psi_{I\cup J}|,
\qquad I,J\subseteq[k].$$
Hence B is determined by, and determines, the pairwise Gram traces
tr(G_IG_J) together with the intersection sizes |Ψ_I| (the latter also give
fiber sizes n_b by Möbius: n_b=Σ_{I⊇b}(−1)^{|I|−|b|}|Ψ_I|).
If every Ψ_I is maximal-rank with all components of equal Coxeter number
(in particular if every Ψ_I is irreducible maximal-rank), then G_I=2h_I·Id,
tr(G_IG_J)=4h_Ih_J·rank Φ, and **B is determined by the intersection types
alone** (sizes and Coxeter numbers of the Ψ_I).

*Proof.* N_{I,J}=Σ_{r∈Ψ_I}U_J(r) by definition of U_J and B. By Lemma 1,
Σ_{r∈Ψ_I}U_J(r)=½Σ_{r∈Ψ_I}rᵀG_Jr−4|Ψ_I∩Ψ_J|
=½tr(G_J Σ_{r∈Ψ_I}rrᵀ)−4|Ψ_{I∪J}|=½tr(G_JG_I)−4|Ψ_{I∪J}|, using
Ψ_I∩Ψ_J=Ψ_{I∪J}. Conversely B_{b,c}=Σ_{I⊇b,J⊇c}(−1)^{|I|+|J|−|b|−|c|}N_{I,J}
by inclusion–exclusion applied to the exact-pattern indicators
∏_{i∈b}1_{Φ_i}∏_{i∉b}(1−1_{Φ_i}); the transform is triangular with ±1
diagonal, hence invertible. Equal-h maximal rank: G_I scalar by Lemma 1. ∎

**Corollary 2.1 (Quotient energy is intersection data).** The quotient part
E_{b,quot}=Σ_c B_{b,c}²/n_b of M014 Prop. 3.1 is a function of
{tr(G_IG_J), |Ψ_I|} only; in the equal-h maximal-rank-intersection case it
is a function of intersection types only. This explains the M012 census
pattern (quotient energy already 4,451/4,453 distinct): most separation is
carried by intersection data, not by variance.

## 2. Equitability and variance, exactly

**Lemma 3 (Equitability criterion).** The color partition is equitable for
the plus-relation (equivalently for all signed relations, since
n_{t,c}(r) for t≠1 is determined by n(r,·) and the n_c: n_{−1,c}(r)=n(−r,c)
with c(−r)=c(r), n_{2,c}=δ_{c,c(r)}, n_{−2,c}=δ_{c,c(r)},
n_{0,c}=n_c−n_{1,c}−n_{−1,c}−n_{2,c}−n_{−2,c}) **iff** for every I⊆[k] the
quadratic form Q_I is constant on each fiber Φ_b. In that case 1-WL is
stable at round 0 (classes = colors), V_b=0 for all b, and
E_b=E_{b,quot} is determined by {tr(G_IG_J),|Ψ_I|} (Lemma 2).
Sufficient condition: every Ψ_I maximal-rank with equal component Coxeter
numbers. Equitability is therefore a **closed, checkable, non-generic**
condition — it is not the mechanism of M013/M014 separation in general
(there V_b>0 and WL refines), but where it holds, energy separation
collapses to intersection-data separation (see falsification route F2 in
PROOF_ATTEMPT.md).

*Proof.* Möbius inversion on upper sets: n(r,c)=Σ_{I⊇c}(−1)^{|I|−|c|}U_I(r),
and U_I(r)=Σ_{c⊇I}n(r,c). So n(r,·) is constant on Φ_b for all b iff every
U_I is constant on every Φ_b. By Lemma 1, U_I(r)=½Q_I(r)−4·1_{b⊇I} on Φ_b,
and the indicator is fiber-constant. Equitable ⟺ WL-stable at round 0 is
standard (stable partition = coarsest equitable refinement); V_b=0 ⟺
equitable at b is M014 Prop. 3.1. ∎

**Lemma 4 (Variance = covariance of intersection quadratic forms).**
With δ_I^b(r)=U_I(r)−(1/n_b)Σ_{r'∈Φ_b}U_I(r') for r∈Φ_b,
$$V_b=\sum_{I,J\subseteq[k]}(-1)^{|I|+|J|}\,2^{|I\cap J|}\,
\langle\delta_I^b,\delta_J^b\rangle,\qquad
\delta_I^b(r)=\tfrac12\bigl(Q_I(r)-\bar Q_I^{\,b}\bigr).$$
So the full energy E_b=E_{b,quot}+V_b is a function of exactly two kinds of
intersection data: (i) pairwise Gram traces tr(G_IG_J) and sizes |Ψ_I|
(quotient part), and (ii) within-fiber covariances of the quadratic forms
Q_I (variance part). No other feature of 𝒮 enters E.

*Proof.* Deviation of n(r,c) from its fiber mean is, by Möbius as in
Lemma 3, d_c(r)=Σ_{I⊇c}(−1)^{|I|−|c|}δ_I^b(r). Then
V_b=Σ_{r∈Φ_b}Σ_c d_c(r)² (M014 Prop. 3.1) and
Σ_c[Σ_{I⊇c}(−1)^{|I|−|c|}δ_I][Σ_{J⊇c}(−1)^{|J|−|c|}δ_J]
=Σ_{I,J}(−1)^{|I|+|J|}(Σ_{c⊆I∩J}1)δ_Iδ_J
=Σ_{I,J}(−1)^{|I|+|J|}2^{|I∩J|}δ_Iδ_J, summed over r∈Φ_b.
δ_I^b=½(Q_I−mean) by Lemma 1 since the indicator term is fiber-constant. ∎

**Lemma 5 (What E is, formally).** E determines exactly the fiber sums of
the diagonal of ADA: E_b=Σ_{r∈Φ_b}(ADA)_{rr}, (ADA)_{rr}=Σ_c n(r,c)².
Equivalently, with sign diagonals S_T=∏_{i∈T}(2D_i−I) (D_i=projection onto
Φ_i) and σ_T=S_T**1**,
$$D=2^{-k}\sum_{T\subseteq[k]}S_TJS_T,\qquad
(ADA)_{rr}=2^{-k}\sum_T (A\sigma_T)_r^{2}.$$
Support: for irreducible Φ of rank ≥2, E_b>0 iff Φ_b≠∅ (since
Σ_c n(r,c)=v₊(Φ)=2h_Φ−4>0). Parity: E_b is always even
(Σ_c n(r,c)²≡Σ_c n(r,c)=v₊≡0 mod 2), so parity carries no information.

*Proof.* (ADA)_{rr}=Σ_{s,s':c(s)=c(s')}A_{rs}A_{rs'}=Σ_c n(r,c)².
P_c=2^{−k}Σ_Tχ_T(c)S_T (Fourier inversion on {0,1}^k,
χ_T(c)=∏_{i∈T}(2c_i−1)); substituting in D=Σ_cP_cJP_c and using
Σ_cχ_T(c)χ_U(c)=2^kδ_{TU} gives the D identity; then
(AS_TJS_TA)_{rr}=(Σ_sA_{rs}σ_T(s))² by symmetry of A. ∎

## 3. Algebras: ordinary ⊆ coherent ⊆ centralizer, and why traces stop short

Let 𝒜₀=alg{P_b, A_t : b∈{0,1}^k, t∈{2,1,0,−1,−2}} (ordinary algebra;
in E8, A₁ alone generates the A_t since it has 5 distinct eigenvalues —
M012; **not in general**, Lemma 8), 𝒲 the coherent (2-WL) algebra of
{A_t}∪{P_b}, H=Stab_{Aut(Φ)}(𝒮) ordered, 𝒞_H=End_H(ℂ^Φ) its centralizer
algebra.

**Lemma 6 (Dimension-equality criterion, and its limit).**
𝒜₀⊆𝒲⊆𝒞_H. Hence 𝒜₀=𝒲 iff dim 𝒜₀=dim 𝒲, 𝒲=𝒞_H iff
dim 𝒲=dim 𝒞_H=#(H-orbitals on Φ×Φ)=Σ_λ m_λ² (m_λ multiplicities in the
permutation representation), and 𝒜₀=𝒞_H iff dims are equal, in which case
every H-orbital matrix is a word in the generators. **But dimension
equality plus energy (or plus all intersection numbers of 𝒲) does not imply
isomorphism in general**: the Shrikhande graph and the 4×4 rook graph are
non-isomorphic strongly regular graphs with identical parameters
(16,6,2,2), hence identical one-color energy E=16·36, identical coherent
closure (3 relations, same intersection numbers), and dim 𝒜₀=dim 𝒲=3 on
both sides. Any proof of the conjecture must therefore use root/subsystem
rigidity (Lemmas 1–4, Borel–de Siebenthal), not coherent-algebra formalism
alone. This extends M014 sharpness (K₁,₃ vs K₃⊔K₁; C₆ vs 2K₃) to the
coherent-closure level.

*Proof.* 𝒜₀⊆𝒲: 𝒲 is an algebra containing the generators by definition of
coherent closure. 𝒲⊆𝒞_H: H preserves each A_t and each fiber, hence
preserves the canonically constructed closure relations; so every closure
relation matrix commutes with H's permutation matrices. Dimension claims:
inclusion of finite-dimensional spaces; dim 𝒞_H=#orbitals is standard
(double commutant / orbit basis of the commutant), =Σm_λ² by Schur–Weyl
decomposition of the permutation representation. SRG example: standard
parameters; E=Σ_v deg(v)² for one color; the 3-relation scheme of an SRG
has intersection numbers determined by the parameters. ∎

**Proposition 6.1 (All word traces still stop short — Specht obstruction).**
Even equality of tr(w) for **all** words w in {P_b,A_t} between 𝒮 and 𝒮′
would not formally imply 𝒮,𝒮′ conjugate: by the Specht–Procesi theorem
(cited, PRIOR_ART.md) it implies the generator tuples are unitarily
equivalent, i.e. some unitary U with UP_bU*=P′_b and UA_tU*=A_t; but the
commutant of {A_t} is in general strictly larger than the span of
Aut(Φ)-permutation matrices (Lemma 8: already the W(Φ)-orbital algebra can
strictly contain alg{A_t}), so U need not be a signed permutation, need not
preserve Φ rootwise, and Gram rigidity (M014 Lemma 4.1) does not apply.
Energy is a fortiori weaker: by Lemma 5 it is 2^k specific trace words
(tr(P_bADA), with D itself a word in P_c,J), i.e. the fiber-averaged
diagonal of one matrix ADA.

**Lemma 7 (Out-rigidity is necessary).** If ℱ contains 𝒮 and 𝒮′=g𝒮 with
g∈Aut(Φ)\W(Φ) and 𝒮′ not W-conjugate to 𝒮, then E(𝒮)=E(𝒮′) (M014
Prop. 2.1), so W-orbit separation on ℱ is false. Hence the conjecture as
stated in M013/M014 needs the Out-rigidity proviso above (satisfied in the
M014 certificate domains, where zero non-pooled collisions were found; it
is a hypothesis to verify per family, e.g. E₆ and D_n with Out=ℤ/2, D₄
with Out=S₃), or the conclusion must be weakened to Aut(Φ)-orbits.

**Lemma 8 (Correction: the five relations need not form a scheme).**
Outside E₈-type cases, {A_t} need not be an association scheme and A₁ need
not generate a 5-dimensional Bose–Mesner algebra. In D₈: r=e₁−e₂,
r′=e₁+e₂ and r″=e₃−e₄ are both orthogonal to r, but the numbers of common
plus-neighbors are #{s:(s,r)=(s,r′)=1}=12 (s=e₁±e_j, j≥3) versus
#{s:(s,r)=(s,r″)=1}=4 (one sign choice for each index pair
{1,2}×{3,4}); so A₁²∉span{A_t}, W(D₈)-orbits on root pairs are strictly
finer than inner-product classes, and A₁ has 6 distinct eigenvalues
{24,12,8,0,−2,−4}. (Verified by direct enumeration, 112 roots.)
Consequently M013's phrase "5-class Bose–Mesner algebra in each system"
must be scoped: true for E₈ (M012); for D₈ (and any type where pair-orbits
split) the correct ambient algebra is the W(Φ)-orbital algebra, strictly
containing alg{A_t}. The energy definition and M013/M014 separation
certificates are unaffected (they use A₁ and membership only); only the
algebra-generation gloss changes. In 𝒜₀ above we therefore include all
A_t, and even then 𝒜₀ may miss orbital relations.

## 4. Subsystem rigidity inputs

- **Closed subsystems are determined by their root sets**, and a
  Gram-preserving bijection Φ→Φ mapping 𝒮 to 𝒮′ extends to
  g∈Aut(Φ) (M014 Lemma 4.1). Maximal-rank proper closed subsystems are
  classified by Borel–de Siebenthal (extended Dynkin diagram, prime
  coefficients); maximal proper closed subsystems of rank r−1 also occur
  (A₇⊂D₈, A₁⊂A₂) and come from Dynkin's maximal-subalgebra list — so
  "maximal" ≠ "maximal-rank" and span(Φ_i) is V or a hyperplane in the
  cases arising. But **tuples** are not classified by Borel–de Siebenthal:
  𝒮=(w₁Ψ₁⁰,…,w_kΨ_k⁰) modulo diagonal W is a multi-double-coset problem;
  intersection types {type Ψ_I} are invariants of it, and Lemmas 2–4 show E
  factors through Gram-trace/covariance data of the intersections. The
  conjecture is exactly the claim that this factored data still separates
  the double cosets in single-class families.
- **Intersection spans.** G_I determines the component spans of Ψ_I grouped
  by Coxeter number (eigenspaces), but for irreducible maximal-rank Ψ_I,
  G_I is scalar and carries no positional information; positional
  information enters only through reducible or non-maximal-rank
  intersections (tr(G_IG_J) with non-scalar factors = weighted sums of
  squared cosines of principal angles between component spans) and through
  the covariances of Q_I on fibers. Roots in Φ_i lying in no other Φ_j
  (fiber e_i) are invisible to all Ψ_I, |I|≥2, and are detected only via
  fiber sizes/energies.

## 5. Failure-mode classification (proved reduction)

**Proposition 9.** If E(𝒮)=E(𝒮′) with 𝒮,𝒮′ non-conjugate, exactly one of
the following holds:
(i) **Same-B collision:** B=B′ and V=V′ (componentwise), i.e. same
intersection Gram traces/sizes and same Q_I-covariances, non-conjugate
tuples — includes the equitable subcase V=V′=0, where E is a function of
intersection data alone (Lemmas 2–3);
(ii) **Trade-off collision:** B≠B′ but
E_{b,quot}−E′_{b,quot}=V′_b−V_b for every b (M014 Cor. 3.2(iii) made
componentwise).
Conversely either condition with non-conjugacy falsifies the conjecture.
So a proof must rule out both: (i) needs "intersection Gram/covariance data
determine the tuple"; (ii) needs an integrality/rigidity argument that the
2^k trade-off equations have no non-conjugate solutions — no such argument
is currently known, and abstractly trade-offs occur (M014 Prop. 5.1).

**Open.** (a) Does {tr(G_IG_J),|Ψ_I|,Cov_b(Q_I,Q_J)} determine 𝒮 up to
Aut(Φ) in single-class maximal families? (b) Can trade-off collisions be
excluded by size bounds (V_b is typically ≪ quotient gaps? — unproved;
M012 quotient gaps were already decisive except 2 orbits). (c) Out-rigidity
check per family. (d) Rank r−1 maximal components (hyperplane spans):
G_{ {i} } non-scalar, more positional data — plausibly easier, unproved.
