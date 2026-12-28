# Mission 016 (child B) — Hybrid invariant, exact boundary, counterexamples

**Status labels.** **Theorem/Lemma/Proposition** = proved here from stated
hypotheses (standard facts cited in PRIOR_ART.md). **Certificate** = finite
exact computation/input from M012–M015, not a general theorem.
**Conjecture/Open** = not proved. Atlas 1.0 frozen, DOI
10.5281/zenodo.25718183; nothing here revises it. No contact, no Kit.

## 0. Headline: the refined conjecture is false under either reading

The M016 preregistration says "maximal-rank k<=4" but its domains, like
M015's, use **maximal families = extended-diagram deletions (rank r) plus
simple-diagram deletions (rank r-1)**. These are different domains:

- **(MAX)** each Φ_i maximal proper closed, rank r or r-1 (operative
  M014/M015/M016 search domain);
- **(MR)** each Φ_i of rank exactly r (literal "maximal-rank"; vacuous
  proper in A_n, and the M015 E6 five-tuple with D5 roles is MAX, not MR).

**Theorem 0 (counterexamples, proved in §5).**
(i) Full energy E does **not** separate single-Weyl-class ordered
quadruples, even with the outer proviso: explicit collisions in A11
(MAX, types A8+A2, A2+A8, A3+A7, A6+A4) and in D12 (MR, types D9+D3,
D3+D9, D4+D8, D7+D5). Block counts B differ, so the hybrid H=(B,E)
separates this pair.
(ii) The hybrid H does **not** separate single-Weyl-class ordered
triples: explicit collisions with B and E both equal in A15 (MAX,
A5+A9 three times) and D16 (MR, D6+D10 three times).
Hence no arithmetic/congruence/bound argument can prove E-separation for
k<=4 in MAX or MR generality, and H-separation is also false in that
generality. What survives is the exact hybrid characterization below,
conditional completeness criteria, finite certificates on tested domains,
and narrower open problems (k<=2, bounded rank, exceptional types,
generic Fourier support in partition families).

## 1. Setup

Φ irreducible simply-laced, rank r>=2, roots normalized (ρ,ρ)=2,
𝒮=(Φ_1,...,Φ_k) ordered closed subsystems, color c(ρ)∈{0,1}^k membership
pattern, fiber Φ_b, n_b=|Φ_b|, n(ρ,c)=#{σ∈Φ_c:(ρ,σ)=1},
B_{b,c}=Σ_{ρ∈Φ_b}n(ρ,c), E_b=Σ_{ρ∈Φ_b}Σ_c n(ρ,c)^2=tr(P_bADA)
(M012/M014 notation), v_+=2h_Φ-4 the plus-degree,
E_{b,quot}=Σ_c B_{b,c}^2/n_b (0 if n_b=0),
V_b=E_b-E_{b,quot}=Σ_{ρ∈Φ_b}Σ_c(n(ρ,c)-B_{b,c}/n_b)^2>=0.
Hybrid H=(B,E). For I⊆[k], Ψ_I=∩_{i∈I}Φ_i, G_I=Σ_{σ∈Ψ_I}σσᵀ,
Q_I(ρ)=ρᵀG_Iρ. M015 Lemmas 1–4 are used: marginal counts into Ψ_I are
½Q_I minus a fiber-constant term; B is Möbius-equivalent to intersection
Gram traces/sizes; V_b is an explicit quadratic form in within-fiber
covariances of the Q_I.

## 2. Hybrid characterization theorem

**Theorem 1 (what H determines, exactly).** Assume v_+>0. The following
data are mutually determining (explicit formulas both ways):
1. H=(B,E);
2. (B,V), V=(V_b);
3. ( {tr(G_IG_J)}_{I,J}, {|Ψ_I|}_I, (L_b)_b ), where
   L_b=Σ_{I,J}(-1)^{|I|+|J|}2^{|I∩J|}Cov_b(Q_I,Q_J) with
   Cov_b(Q_I,Q_J)=Σ_{ρ∈Φ_b}(Q_I(ρ)-Q̄_I^b)(Q_J(ρ)-Q̄_J^b)/4
   (so L_b=V_b by M015 Lemma 4; the /4 absorbs δ_I=½(Q_I-mean)).

In particular H determines: fiber sizes n_b, intersection sizes |Ψ_I|,
pairwise Gram traces tr(G_IG_J), mean histograms B_{b,c}/n_b, quotient
energies, and one scalar covariance combination L_b per fiber. H does
**not** formally determine: individual Cov_b(Q_I,Q_J), the distribution
of histograms n(ρ,·) beyond mean and total squared deviation, triple Gram
traces tr(G_IG_JG_K), principal angles between component spans beyond the
weighted sums tr(G_IG_J)=Σ_{α,β}λ_αμ_βΣcos²θ (eigenspace decomposition),
intersection types beyond the two spectral moments tr G_I=2|Ψ_I| and
tr G_I², or any WL refinement beyond the variance aggregate.

*Proof.* (1)⇔(2): E_b=E_{b,quot}(B)+V_b, and B determines n_b by row sums
Σ_cB_{b,c}=n_bv_+ (empty fiber: zero row, E_b=V_b=0 by convention).
(2)⇔(3): M015 Lemma 2 gives B⇔{N_{I,J}=½tr(G_IG_J)-4|Ψ_{I∪J}|} by
Möbius inversion; n_b from B gives |Ψ_I|=Σ_{b⊇I}n_b, hence tr(G_IG_J)
separately; conversely traces+sizes give N, hence B. M015 Lemma 4 gives
V_b=L_b. The "does not determine" list is the content of the formulas:
only the stated combinations occur. ∎

**Corollary 1.1 (equitable locus).** V_b=0 iff the histogram n(ρ,·) is
constant on Φ_b; V=0 iff the color partition is equitable (M015 Lemma 3:
iff every Q_I is constant on every fiber), in which case H is equivalent
to B, and E=E_quot(B). Note E need not determine B even on the equitable
locus: the quotient map B↦E_quot is many-to-one abstractly (§4), so H is
strictly stronger than E there in general. Equal-B equitable pairs are
automatic E- and H-collisions.

**Theorem 2 (exact completeness criteria).** Let ℱ be a family of ordered
tuples, 𝒪=ℱ/W (or ℱ/Aut(Φ) if ℱ is Aut-invariant).
(a) H separates 𝒪 iff V separates every B-collision class in 𝒪, i.e. iff
there are no non-conjugate 𝒮,𝒮'∈ℱ with B=B' and V=V'. In particular if
B separates 𝒪 then H separates 𝒪, whatever E does.
(b) E separates 𝒪 iff H separates 𝒪 **and** there is no trade-off pair:
B≠B' with E_{b,quot}-E'_{b,quot}=V'_b-V_b for all b (M015 Prop. 9).
Hybrid failure is exactly same-B same-V failure; trade-off collisions are
eliminated by H by construction.
(c) If ℱ is contained in the equitable locus, H-separation ⟺
B-separation; E-separation is strictly weaker in general.
(d) Conditional reconstruction is unchanged from M014: discrete signed WL
after individualizing a root, with equal stable histograms, gives an
Aut(Φ)-conjugacy. H alone gives only mean histograms plus total variance,
not WL histograms, so H-equality does not formally engage that theorem.

*Proof.* (a),(b) are immediate from Theorem 1 and E=E_quot+V: H-equal
⟺ B-equal and V-equal; E-equal with B≠B' is exactly the trade-off
equation. (c) is Corollary 1.1. (d) is M014 Theorem 3 plus Theorem 1. ∎

**Certificates (input, not reproved).** M015 E6 five-tuple: B separates
all 1,241 orbits, E takes 1,222 values; hence H separates that domain and
E does not — H is strictly stronger on a root-realizable domain.
M012 E8 census: B gives 4,452/4,453, E gives 4,453/4,453; hence the sole
B-collision pair is resolved by V, illustrating Theorem 2(a). Neither
certificate implies H-separation in general (Theorem 0(ii)).

## 3. Outer proviso, exact form

**Proposition 3.** B, E, V, H are Aut(Φ)-invariants. Let ℱ have each role
family a single W-class. W-orbit separation by any Aut-invariant
invariant is possible only if ℱ is **Out-rigid**: no Aut-orbit meets ℱ in
two distinct W-orbits, equivalently g𝒮∈ℱ (g∈Aut(Φ), 𝒮∈ℱ) implies
g𝒮 is W-conjugate to 𝒮. Under Out-rigidity, W-separation on ℱ is
equivalent to Aut-separation on ℱ. Without it, the correct conclusion is
Aut-orbit separation (requires ℱ Aut-invariant even to state).
Single-class roles do **not** imply Out-rigidity (M015: 1,379 outer-fused
collision classes inside single-class families). If some role family is
not Aut-invariant (e.g. one A_{n-1} class in D_{even}), outer images leave
ℱ and Out-rigidity can hold vacuously for that g. A parity/class label
per pooled role resolves only fusion caused by swapping role classes; it
does not resolve outer action inside a single-class family, so
"E+parity separates" is a certificate statement (M014/M015 domains), not a
general theorem. Diagram groups: Out=Z/2 for A_n (n>=2), D_n (n≠4), E6;
S3 for D4 (triality — proviso is correspondingly stronger); trivial for
E7, E8. "Outer-fixed" representatives (outer image in same W-orbit) with
an E-collision certify the collision is not outer fusion, as in M015 E6
and in §5 below.

## 4. Sharpness: abstract counterexamples (proved by inspection)

These bar any formal-only completeness proof for E or H; root structure
must be used, and §5 shows even root structure does not save the general
statement.

1. **Same H, non-isomorphic:** C6 vs 2K3, one color: B=[12], E=24, V=0.
   Also Shrikhande vs 4×4 rook graph: B=[96], E=576, V=0, identical
   coherent closure/intersection numbers (M015 Lemma 6).
2. **B-collision resolved by V:** P4 vs K1,3, one color: B=[6] both,
   E=10 vs 12, V=1 vs 3. H separates, B does not.
3. **Equitable E-collision, H separates:** three color classes of size 6,
   quotient matrices Q=[[0,3,3],[3,0,3],[3,3,0]] and
   Q'=[[1,1,4],[1,4,1],[4,1,1]] (realized by cyclic-shift biregular
   bipartite graphs between classes and a matching inside classes for Q';
   no within-class edges for Q). Both equitable, row sums 6, row norm²
   18, so E_b=108 for all b both sides, V=0, but B=6Q≠6Q'. Hence
   E_quot is many-to-one and Corollary 1.1 is sharp.
4. **Trade-off:** example 3 is quot-equal/V-equal with B≠B'; M015 E6 and
   §5 CE1 are root-realizable trade-offs with quot and V separately equal
   and B row entries permuted.

## 5. Partition families: exact formulas and the counterexamples

Classical types contain **partition tuples**, where everything is
computable from a pattern table. This is where E and H provably fail.

**Setup.** Fix N atoms and distinguished blocks S_i⊆[N], |S_i|=s_i,
1<=s_i<=N-1. Pattern table x_α=#{atoms with membership pattern α∈{0,1}^k
in (S_1,...,S_k)}, margins Σ_{α_i=1}x_α=s_i.
- **A_{N-1} model:** Φ_i=A_{s_i-1}+A_{N-s_i-1}, roots e_u-e_v in Φ_i iff
  u,v lie in the same block of {S_i,S_i^c}. Maximal proper closed
  (rank N-2). W=S_N permutes atoms.
- **D_N model** (s_i,N-s_i>=2): Φ_i=D_{s_i}+D_{N-s_i}, roots ±e_u±e_v
  (u≠v) in Φ_i iff u,v lie in the same block. Maximal-rank (rank N),
  maximal proper closed. W=signed permutations with even sign flips;
  sign flips fix each Φ_i setwise, permutations permute atoms.

In both models the W-orbit is determined by x modulo flipping coordinate
i when s_i=N/2 (block swap); if no s_i=N/2, x is an exact orbit
invariant. Outer automorphisms do not fuse these orbits: in D_N the
outer sign flip fixes each Φ_i; in A_{N-1} the diagram automorphism
e_u-e_v↦e_{N+1-v}-e_{N+1-u} sends a partition tuple to the tuple of
reversed blocks, which is W-conjugate via the reversal permutation.
Hence distinct x (no equal margins) give distinct W- and Aut-orbits.

Define autocorrelation A_d=Σ_αx_αx_{α⊕d}, cubic correlation
T_d=Σ_αx_α²x_{α⊕d}, triple correlation
U_{d,e}=Σ_αx_αx_{α⊕d}x_{α⊕e} (d,e∈{0,1}^k), S2=A_0=Σx_α².

**Lemma 4 (partition formulas).** Color index b∈{0,1}^k, d=1-b
(componentwise; root pattern difference), e=1-c for neighbor colors.
In the A-model:
- n_b=A_d if d≠0; n_{(1,...,1)}=A_0-N.
- If d≠0: E_b=A_d(2S2+2A_d+8)-16T_d.
  E_{(1,...,1)}=Σ_αx_α(x_α-1)(4S2+16-16x_α).
- B_{b,c}=2U_{d,e}-2([e=0]+[e=d])n_b-[d=0]·2A_e.
In the D-model, with the same x: E^D=8E^A and B^D=4B^A componentwise.
Consequently E factors through (A_d,T_d), and (B,sizes) is equivalent to
U_{d,e}; by Fourier inversion on {0,1}^k, U is equivalent to the
bispectrum x̂(χ)x̂(ψ)x̂(χ+ψ) (χ,ψ∈{0,1}^k), where
x̂(χ)=Σ_α(-1)^{χ·α}x_α, and A_d is equivalent to x̂(χ)².

*Proof.* A-model roots are ordered atom pairs (u,v), u≠v, patterns
α,β, color difference d=α⊕β. Plus-neighbors are (u,q),(q,v), q≠u,v.
Histogram at neighbor difference e:
h_{α,β}(e)=x_{α⊕e}+x_{β⊕e}-2[e=0]-2[e=d] (the subtractions exclude
q=u,v; for d=0,e=0 this gives 2x_α-4, correct).
Σ_e h²=2S2+2A_d-8(x_α+x_β)+8 for d≠0, since
Σ_e(x_{α⊕e}+x_{β⊕e})²=2S2+2A_d and the correction hits e=0,d with
values x_α+x_β each. Summing over ordered pairs with weight x_αx_β,
β=α⊕d, and using Σ_αx_αx_{α⊕d}(x_α+x_{α⊕d})=2T_d gives E_b.
d=0: Σ_eh²=4S2+16-16x_α, weight x_α(x_α-1). For B, sum h over ordered
pairs: main term Σ_αx_αx_{α⊕d}(x_{α⊕e}+x_{α⊕d⊕e})=2U_{d,e}
(reindex second sum), corrections as stated; d=0 needs the extra -2A_e
from pair weight x_α(x_α-1) vs x_α². D-model: each unordered atom pair
{u,v} carries 4 roots, all of one color, with histogram 2h_{α,β}
(plus-neighbors share one coordinate with matching sign: 2 choices of
sign for the free coordinate, for each of the two shared-coordinate
types). Hence B^D=4·2·Σ_unordered h=4B^A (B^A=2Σ_unordered h) and
E^D=4·Σ_unorderedΣ_e(2h)²=8E^A. Fourier claims: direct computation,
Σ_{d,e}(-1)^{χ·d+ψ·e}U_{d,e}=x̂(χ)x̂(ψ)x̂(χ+ψ) and
Σ_d(-1)^{χ·d}A_d=x̂(χ)². ∎

**Corollary 4.1 (generic recovery, conditional).** In partition families,
if x̂(χ)≠0 for every χ, then B (hence H) determines x up to translation
α↦α⊕a; fixed margins with s_i≠N/2 then determine x exactly, so H
separates such tuples. If Fourier support is sparse, sign ambiguities in
x̂ can be invisible to the bispectrum — CE2 below.

*Proof.* Two tables with same B,sizes,margins have same |x̂| and same
triple products. Sign ratio t_χ=sign(x̂_χ/x̂'_χ) satisfies
t_χt_ψt_{χ+ψ}=1 for all χ,ψ, i.e. t_{χ+ψ}=t_χt_ψ: a character
t_χ=(-1)^{a·χ}, which is exactly translation of x. Margins
s_i=(N-x̂_{e_i})/2 fix a_i=0 whenever s_i≠N/2. ∎

**Counterexample CE1 (E fails at k=4; H separates).** N=12, margins
s=(9,3,4,7), pattern tables in binary order α=0000,...,1111:
x =[2,1,0,0, 0,0,0,0, 1,2,1,2, 0,2,1,0],
x'=[2,0,0,1, 0,0,0,0, 1,2,1,2, 1,2,0,0].
Both have margins s (direct check), no s_i=6, x≠x', so non-conjugate in
both models, outer-unfused by the Setup paragraph. Exact computation:
A_d and T_d agree for all d (values, d in binary with bit i = coordinate
i: A=[20,8,10,4,10,8,10,4,12,10,8,8,12,10,8,2],
T=[36,12,18,6,18,12,18,6,18,18,12,16,18,18,12,2] for both), so by
Lemma 4 E agrees: in A11 (types A8+A2,A2+A8,A3+A7,A6+A4),
E=[72,320,392,576,256,320,392,576,128,392,320,392,128,392,320,512]
(color index Σb_i2^i), sizes [2,8,10,12,8,8,10,12,4,10,8,10,4,10,8,8];
in D12 (types D9+D3,D3+D9,D4+D8,D7+D5, maximal-rank) E^D=8E.
But B differs, e.g. B_{1,3}=24 vs 12 in A11 (color indices as above), so
H separates the pair. Quotient and variance are separately equal
(row entries of B are permuted): a trade-off collision in the broad
sense of Theorem 2(b), with ΔE_quot=ΔV=0.

**Counterexample CE2 (H fails at k=3).** N=16, margins s=(6,6,6),
x =[4,2,2,2,2,2,2,0] (by pattern weight: 4,2,2,0),
x'=[3,3,3,1,3,1,1,1] (by weight: 3,3,1,1), α=000,...,111.
Fourier coefficients: x̂_0=16, x̂_{100}=x̂_{010}=x̂_{001}=4,
x̂_{111}=+4 for x and -4 for x', all other x̂_χ=0. Hence |x̂| and all
triple products x̂(χ)x̂(ψ)x̂(χ+ψ) agree (any triple involving the sign of
x̂_{111} with a second nonzero factor has third factor x̂ of a weight-2
character, which is 0; x̂_{111}²x̂_0 is sign-blind). By Lemma 4, U, B,
sizes, and E all agree. Explicitly in A15 (A5+A9 three times):
sizes [24,32,32,32,32,32,32,24],
E=[2496,3584,3584,3584,3584,3584,3584,3072], and B is the same matrix
for both (row 0: [48,96,96,96,96,96,96,48], etc.; full matrix
reproducible from Lemma 4). In D16 (D6+D10 three times, maximal-rank)
E^D=8E, B^D=4B. Margins 6≠8, x≠x': non-conjugate, outer-unfused.
So H=(B,E) does not separate triples in MAX or MR generality. The
mechanism is sparse Fourier support: the bispectrum cannot see
sign(x̂_{111}).

**Infinite families.** Padding x↦x+t·1 (t>=0 integer) preserves the
collisions: A_d,T_d,U_{d,e} differences depend only on N,A_d (expand),
which agree. CE1 gives E-collisions in A_{11+16t} and D_{12+16t} at
k=4; CE2 gives H-collisions in A_{15+8t} and D_{16+8t} at k=3.

## 6. Arithmetic/congruence/bound facts (proved, but they cannot exclude trade-offs)

**Lemma 5.** Antipode ρ↦-ρ preserves fibers and histograms
(n(-ρ,c)=n(ρ,c), since σ↦-σ preserves Φ_c). Hence every n_b and every
B_{b,c} is even, and E_b is divisible by 4 (antipode pairs contribute
2Σ_cn(ρ,c)² with Σ_cn(ρ,c)²≡v_+≡0 mod 2). Also Q_I(ρ) is even,
tr(G_IG_J) is divisible by 4 (M015 Lemma 2: N_{I,J} even), V_b∈(2/ν_b)Z
with n_b=2ν_b when n_b>0 (E_b∈4Z, E_{b,quot}=2Σ_cβ_{b,c}²/ν_b for
B=2β), and 0<=V_b<=n_bv_+², E_{b,quot}<=E_b with equality iff equitable
at b. If n_b=n'_b and E_{b,quot}≠E'_{b,quot} then
|E_{b,quot}-E'_{b,quot}|>=4/n_b — the same granularity as V_b, so no
scale separation. CE1/CE2 and M015 E6 satisfy all of these congruences
(they are root configurations), so no congruence or bound valid for all
k, or monotone in k, can exclude trade-offs at k<=4; and CE1 shows the
trade-off actually occurs at k=4. Any future exclusion must use extra
hypotheses (bounded rank, exceptional type, k<=2, genericity) in an
essential way.

## 7. What is proved / certificate / open

**Proved:** Theorem 1 (H characterization), Theorem 2 (completeness
criteria; trade-off elimination by H), Proposition 3 (outer proviso),
§4 sharpness, Lemma 4 (partition formulas, bispectrum), Corollary 4.1
(generic-support recovery), CE1/CE2 + infinite families (E fails k=4,
H fails k=3, MAX and MR), Lemma 5 (congruences/bounds and their
insufficiency).
**Certificate:** M012/M013/M014/M015 finite separation domains and the
E6 k=5 counterexample; H-separation on those domains follows only where
B or E already separated (Theorem 2), pending M016 search-child hybrid
runs on B-collision domains.
**Open:** (i) k<=2 separation by E or H in general (partition case:
H separates by Corollary 4.1 argument adapted to sparse support —
sign ambiguity is exactly block flips; E at k=2 open in general);
(ii) bounded-rank/exceptional k=3,4 separation (E6/E7/E8, D_n small n)
beyond certificates; (iii) B-separation in general (CE2 shows B fails
too, at k=3 partition families); (iv) classification of Fourier-support
sign ambiguities for partition families; (v) relative-position rigidity
for exceptional maximal subsystems (double cosets vs Gram traces).
**Falsification conditions for remaining claims:** one preserved
collision in the narrowed domain (k<=2, or stated bounded-rank family,
outer-unfused, single-class) falsifies that narrowed claim; CE1/CE2
already falsify the un-narrowed refined conjecture and its hybrid
analogue.
