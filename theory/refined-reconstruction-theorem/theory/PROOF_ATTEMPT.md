# Mission 016 (child B) — Proof attempt, routes, break points, obstruction

Goal was: prove or falsify refined conjecture (E separates maximal-rank
k<=4 single-Weyl-class simply-laced configs, outer proviso), and find the
strongest provable hybrid theorem. **Verdict: falsified, in both readings
of "maximal-rank"** (THEORY_NOTES §0, §5 CE1: A11 MAX quadruple and D12
MR quadruple, E-collision, outer-unfused). The hybrid H=(B,E) separates
that pair but is itself falsified at k=3 (CE2: A15/D16, B and E both
equal). Below: each proof route, where it breaks, and what remains.

## 1. Terminology break (must fix before any claim)

"Maximal-rank" in the preregistration vs operative domains (extended +
simple deletions, ranks r and r-1) are different conjectures, MAX vs MR
(THEORY_NOTES §0). M015's clean E6 counterexample (D5 roles, rank 5<6)
falsifies MAX at k=5, not MR. CE1/CE2 falsify both MAX and MR at k=4/k=3
respectively, via partition families in A_n (MAX) and D_n (MR), so the
distinction no longer rescues the statement — but every future narrowed
claim must state MAX or MR explicitly, with rank bounds if any.

## 2. Routes tried and where each breaks

**(a) Hybrid characterization (succeeds, as characterization).**
H=(B,E)⇔(B,V)⇔(Gram traces, intersection sizes, covariance scalars L_b)
(THEORY_NOTES Theorem 1). H-completeness ⟺ V resolves B-collisions;
trade-offs eliminated by construction (Theorem 2). This is the strongest
general theorem available: it converts the question into B-injectivity /
V-resolution, which are false in general (CE2: same B, same V,
non-conjugate) and true on M012/M015 certificate domains for opposite
reasons (M012: V resolves the sole B-collision; M015 E6: B separates,
E does not). *Break point for completeness: same-B same-V pairs exist
already at k=3.*

**(b) Trade-off exclusion by bounds.** V_b<=n_bv_+² and quotient gaps
>=4/n_b (when fiber sizes agree) are the same granularity as V_b itself
(Lemma 5); V is typically large, not a perturbation. CE1 has
ΔE_quot=ΔV=0 with B≠B' (row entries permuted), so even a perfect bound
V<gap would not exclude it. *Break: quotient map itself is many-to-one
on root-realizable B.*

**(c) Trade-off exclusion by congruences.** Strongest available:
n_b,B_{b,c} even, E_b divisible by 4, Q_I even, tr(G_IG_J) divisible
by 4, V_b∈(2/ν_b)Z (Lemma 5, antipode argument — strengthens M015
"E_b even"). CE1/CE2/M015-E6 satisfy all of them. Walsh–Hadamard
transform of E (M015 Lemma 5 sign diagonals) gives no sign-definite
quantity except Σ_bE_b. *Break: congruences are necessary conditions
that collisions already meet; none changes at k=4 vs k=5.*

**(d) Equitable reduction.** V=0 ⟺ Q_I constant on fibers (M015 Lemma 3);
sufficient: all Ψ_I maximal-rank equal-Coxeter. On the equitable locus
H⇔B but E=E_quot(B) is many-to-one (THEORY_NOTES §4.3 abstract;
CE1 is non-equitable but quot-equal). Equitability is non-generic and
not the separation mechanism in certificates. *Break: reduction to B
does not prove B-injectivity, and E loses information even there.*

**(e) Coherent algebra / WL / trace words.** Unchanged from M015:
𝒜0⊆𝒲⊆𝒞_H, dimension equality does not imply isomorphism
(Shrikhande/rook, same H), Specht–Procesi gives unitary not rootwise
equivalence, discrete-WL reconstruction (M014) is conditional and
rarely engaged. H adds mean histograms + variance to E, still far from
WL histograms. *Break: formalism cannot distinguish CE2-type pairs,
which agree on B itself.*

**(f) Intersection-lattice / double-coset rigidity.** Tuples are
multi-double-cosets; B sees Gram traces of intersections, V sees
Q_I-covariances (Theorem 1). Irreducible maximal-rank Ψ_I has scalar
G_I (no positional data); fiber-e_i roots are invisible to pairwise
intersections. In partition families the double coset is exactly the
pattern table x, B sees its bispectrum, E sees autocorrelation+cubic
correlation (Lemma 4) — and both maps are many-to-one (CE1/CE2).
*Break: relative positions are genuinely finer than Gram/bispectrum
data; no rigidity theorem of the needed form exists in this generality,
because it is false.*

**(g) Dimension/capacity counting.** For fixed k in A_n/D_n, orbit counts
are polynomial in n (pattern tables/contingency), E-capacity is
polynomial of exponent ~4·2^k, B-capacity larger still; counting neither
forces collisions nor proves injectivity. The k=5 E6 failure and k=4
CE1 / k=3 CE2 failures are algebraic (lossy quadratic/cubic compression,
sparse Fourier support), not pigeonhole. There is no intrinsic k<=4
threshold: threshold in partition families is k=3 for H and k=4 for E
in the examples found, driven by bispectrum sign ambiguity
(sign(x̂_{111}) invisible when weight-2 Fourier coefficients vanish).
*Break: "k<=4 special" was an artifact of tested small-rank domains and
caps/budgets skipping large-state configs (CE1's A11 config has state
count far over M015 caps).*

**(h) Partition-model recovery (partial success).** Generic Fourier
support (all x̂(χ)≠0) ⇒ B determines x up to translation, margins fix it
(Corollary 4.1). k=2 partition case: H separates (sign ambiguity in
x̂_{11} occurs only when a margin is N/2, where it is exactly the block
flip). Sparse support is the obstruction, classified in CE2 form:
sign(x̂_χ) invisible if every ψ with ψ,χ+ψ in support is trivial.
*Open: full classification of sign ambiguities. Note CE2 has E equal
too, so E fails at k=3 in partition families (A15/D16); small-N
certificates did not reach these sparse-support tables.*

## 3. Corrected boundary

- E-separation: **false** for k=3 (CE2, A15 MAX / D16 MR) and k=4
  (CE1), hence false as a k<=4 statement in MAX and MR. Finite
  certificates (M012–M015 domains) stand as certificates.
- H-separation: **false** for k=3 (CE2). H is strictly stronger than E
  (M015 E6 certificate; CE1 pair) and strictly stronger than B
  (M012 certificate), but not complete.
- B-separation: **false** for k=3 (CE2, same B).
- Remaining plausible narrowed claims (conjectures, not theorems):
  k<=2 (E and H, general simply-laced, MAX/MR, outer proviso);
  bounded-rank exceptional families beyond certificates; generic-support
  partition families (proved for H, Corollary 4.1); E8 Atlas quadruple
  domain (certificate, frozen).
- Falsification of any narrowed claim: one preserved outer-unfused
  single-class collision inside its stated domain, with config, masks/
  pattern table, E, B, sizes recorded exactly (CE1/CE2 are the template).

## 4. What a future proof would have to supply

1. For k<=2: double-coset analysis W_{Φ1}\W/W_{Φ2} showing Gram traces
   + covariances determine relative position, or a counterexample.
2. For bounded rank: finite certificates with caps/budgets stated, or
   subsystem-relative-position classification (exceptional types).
3. For partition families: Fourier-support sign-ambiguity classification
   deciding exactly when B/E determine x.
No route through congruences, bounds, coherent-algebra formalism, or
capacity counting can work in the un-narrowed generality: CE1/CE2 are
counterexamples to the conclusions those routes would prove.
