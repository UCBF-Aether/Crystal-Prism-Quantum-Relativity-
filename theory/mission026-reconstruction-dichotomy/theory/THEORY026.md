# Mission 026 Theory — The General Reconstruction Dichotomy
Crew 6096, 2026-12-28. Ledger 84. Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183.

## 0. Domain and mechanism
Ordered pair S=(Psi1,Psi2) of closed subsystems in A_n or D_n, rank growing
unless fixed rank is stated. Input by root masks or equivalent block data
(polynomially interconvertible, M025 Lemmas 1.1-1.2). A_n: Psi = Levi
partition of n+1 coordinates. D_n: support blocks, each D-block (all roots
+-ei+-ej on its support) or signed-Levi block (+-(eps_i ei-eps_j ej)), plus
unused coordinates. Profile: block (kind,size) multiplicities m_{kind,s};
c=#blocks incl. singletons/unused, b=max block size.
Pair conjugacy = isomorphism of the bipartite incidence multigraph between
the two block sets (edge multiplicity = intersection size; D sign data as
coordinate colors: relative sign eps1_i eps2_i where both roles are Levi),
plus, in D_n, the W-vs-Aut fiber position (M023: f_X=[Out:P_X]).
Mechanism: hardness needs many interchangeable large blocks. One subsystem
has no incidence graph (M025 k=1 poly); two subsystems are a bipartite
incidence structure, and graph isomorphism lives exactly in its
interchangeable large-degree part.

Lemma (tractability lemma, cited machinery). If for some fixed B,M every
block of size >B has (kind,size)-multiplicity <=M in both roles, pair
conjugacy is polynomial. Proof sketch: incidence graph vertices are blocks
(colored role/kind/size) and coordinates (degree 2, sign colors). Large
blocks lie in bounded color classes; all other vertices have degree
<=max(B,2). Canonization for such colored graphs is polynomial by
Babai-Luks bounded-color-multiplicity / Luks Gamma_d string isomorphism
applied to the large-block color classes with the bounded-degree remainder
canonized by Luks bounded-degree canonization; the algorithm returns
automorphism generators, so the D_n fiber parity is decidable in polynomial
time as in M024. Cited, not reproved: Luks 1982; Babai-Luks 1983;
Babai-Kantor-Luks 1983. Everything else below is proved here or cited
explicitly.

## 1. Cap dichotomy (necessary and sufficient for cap classes)
Theorem 1. Class of A_n (resp. D_n) subsystem pairs defined by caps
c1<=C1, c2<=C2, b1<=B1, b2<=B2 (caps finite or infinite):
- Polynomial if min(C1,C2) finite, or max(B1,B2) finite, or min(B1,B2)<=1.
- GI-complete if C1=C2=infinite, B1,B2>=2, and max(B1,B2)=infinite.
Proof. Bounded c one side: contingency matrix, try C! permutations of the
bounded side, sort the other side lexicographically; canonical, O(C! N log N).
Bounded b both sides: incidence graph max degree max(B1,B2,2), Luks.
min b<=1: one partition is singletons, pair determined by other block sizes.
Hard: incidence encoding (M025 Thm 2): coordinates=incidences, role1 blocks
=vertex stars (size=degree, unbounded), role2 blocks=edge pairs (size2);
c1,c2 unbounded. Swap roles if B1 infinite. D_n: Levi blocks in A encoding,
D-blocks also work (support partition determines subsystem, flips free).
Membership in GI: colored Gram graph (M024 Lemma 3.1). QED.
Corollary (necessary conditions). A GI-hard pair family (unless GI in P)
escapes every tractability bound: c1,c2 unbounded; b>=2 both roles and
max(b1,b2) unbounded; and for every B,M some instance has a (kind,size)
class with size>B and multiplicity>M in some role (else Lemma applies
uniformly). One-sided bounded block size does NOT tame: b2=2 is the hard
encoding itself.

## 2. Same-type profile dichotomy
Theorem 2. Fix a type sequence T_n (block (kind,size) multiset, both roles
same type, A_n Levi or D_n). Pair conjugacy within type T_n is:
- GI-complete if some (kind,size) class has size s_n and multiplicity m_n
  both unbounded along a subsequence;
- polynomial otherwise (exists B,M: every class size>B has multiplicity
  <=M, uniformly in n).
Proof. Hard: region isolation. Selected class blocks are identifiable by
(kind,size). Build instances where selected blocks of both roles span a
common coordinate region R, |R|=m s, rest of coordinates carry the remaining
type identically in both roles. On R, pair = s-regular bipartite multigraph
(blocks=vertices, coordinates=edges, intersections=multiplicities); simple
s-regular bipartite graph isomorphism is GI-complete (Booth-Colbourn 1977,
cited). Levi selected blocks: eps=+1 throughout, relative signs +; D-blocks:
support determines subsystem, coordinate flips free, parity adjustable.
Conjugacy preserves selected class and R, hence restricts to bipartite
iso; converse by coordinate permutation. Poly: Lemma. QED.
Examples. Type (A_{s-1})^s in A_{s^2-1}: GI-complete (regular bipartite).
Type with distinct component sizes: polynomial (blocks labeled by size;
contingency matrix with labeled rows/columns). Type (A1)^m: polynomial
(bounded block). Type A_{n-1}+A1: polynomial (bounded c). Fixed finite type:
polynomial (bounded support; brute force on support union, constant size).
Fixed type pattern is therefore neither automatically tractable nor hard:
the size-multiplicity profile decides.

## 3. Structural restrictions
Theorem 3 (irreducible pair: polynomial, explicit). Each Psi_i irreducible
(one support block). A_n: invariant (s1,s2,|supp1 cap supp2|), complete.
D_n: decision algorithm O(n): kinds/sizes and four region sizes
(I, A\B, B\A, outside) must match; if both Levi, relative-sign counts on I
match up to global toggle; flip parity is then either adjustable (free
coordinate: outside both supports, or D-block coordinate outside the Levi
support, or both D-blocks) or a determined F2 quantity (sum of eps bits on
determined regions mod 2, independent of matching since xor=sum mod 2),
which must vanish for some role toggles t1,t2. Correctness: conjugacy maps
regions to regions; coordinate flips normalize eps except relative sign on
I; parity bookkeeping as stated. Counterexample to naive parameters:
D2-block + full Levi A3 in D4 splits into two orbits (eps product on the
D2 support), caught by parity term, missed by (kind,size,intersection).
Theorem 4 (maximal proper pair: polynomial). Maximal proper closed
subsystems have <=2 support blocks (A_n: A_{n-1} or A_a+A_{n-1-a};
D_n: D_{n-1}, A_{n-1} split classes, D_a+D_{n-a}, A_a+A_{n-1-a} forms;
Borel-de Siebenthal, cited for the list). Bounded c=2: Theorem 1 algorithm
plus D sign/parity finite check as in Theorem 3 generalized to <=2 blocks
per role (region/sign counts + F2 parity feasibility, constant cases).
Theorem 5 (maximal rank: A poly, D GI-complete). Maximal rank = rank
r or r-1. A_n: rank=n+1-c, so c<=2, polynomial. D_n: every partition of
coordinates into D-blocks has rank n (maximal), so maximal-rank pairs
contain all partition pairs: GI-complete by Theorem 1 encoding with
D-blocks. Explicit same-type nonconjugate maximal-rank pair in D12:
D-block pair partitions from C6+C6 vs C12 incidence (type (A1+A1)^6 each
role, rank 12), contingency canonical forms differ (checked).
Theorem 6 (k>=2 padding and irreducible tuples). Restrictions closed under
padding with empty/full subsystems inherit k=2 hardness for every fixed
k>=2. Irreducible k-tuples, fixed k: A_n invariant = Venn region sizes
(2^k numbers), polynomial; D_n polynomial by region/sign counts + F2 parity
feasibility over finitely many region types (fixed k). Growing k in D_n
sign canonicalization: open here. Fixed rank (any k): near-linear in k,
M025 Thm 3; E8 constant |W|=696,729,600 theoretical, not practical.
Growing rank is where every hardness statement above lives.

## 4. What is not sufficient
Profile counts alone do not classify arbitrary families: distinct-size
type (c,b both ~s, polynomial) vs regular type (A_{s-1})^s (c=b=s,
GI-complete) have comparable c,b growth; multiplicity of large classes is
the separating parameter. Conversely the necessary condition of Theorem 1
corollary is not sufficient for arbitrary families with extra structure
(e.g. laminar/nested block systems with regular profile can be tractable);
sufficiency holds for cap classes (Thm 1) and type/profile classes closed
under region isolation (Thm 2). Split decision at k=2 in D_n remains open
(quasipolynomial M024) even where conjugacy is GI-complete; joint detector
completeness open (M023-M024). GI-hardness does not claim GI outside P.

## 5. Proved / checked / open
Proved here: Thm 1 cap dichotomy (bounded-b side modulo cited Luks),
Thm 2 profile dichotomy (regular bipartite GI-completeness cited
Booth-Colbourn; poly side modulo Lemma cited Babai-Luks/Luks), Thm 3
irreducible algorithm, Thm 4 modulo cited maximal list, Thm 5, Thm 6.
Checked: brute-force orbit enumeration vs algorithms (search026.py):
A bounded-c and distinct-size canonical forms, A/D irreducible decision,
regular bipartite encoding, maximal-rank D cycle pair. Corroboration only.
Open: split decision k=2, joint detector completeness, growing-k D sign
canonicalization, practical E8 canonization, profile classes with
function caps b(n),c(n) growing slowly (intermediate complexity).
Prior art classical: Booth-Colbourn 1977, Luks 1982, Babai-Luks 1983,
Borel-de Siebenthal/Dynkin subsystem lists, M017-M025 programme.
Novelty conditional on assembly; no first/physics claim. Ledger 84.
