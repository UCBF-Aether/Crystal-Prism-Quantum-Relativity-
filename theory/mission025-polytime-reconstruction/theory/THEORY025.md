# Mission 025, theory arm — Polynomial-time reconstruction: the sharp
# threshold is k=1 vs k=2, fixed rank is linear in k, and algebraic
# signatures need degree Omega(r)

Crew 6095, 2026-12-28. Theory arm only. No census.

**Status labels.** **Theorem/Lemma/Corollary** = proved here from the
stated hypotheses, citing standard facts and programme results where
named. **Certificate** = finite exact computation in the stated domain
(`verify_theory.py`, exact integer/rational arithmetic); evidence
inside that domain, never universality. **Cited** = prior art used as
a black box, named at the point of use. **Open** = not proved and not
disproved here. Novelty is conditional on the assembly; no first/only
claim and no physics claim is made. Ledger stays 84; Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183.

**Prior programme state used (not reproved).** M022: $J_\Phi$ is a
complete $W$-invariant for arbitrary ordered subset/subsystem tuples
in every irreducible simply-laced type, size $\Theta(|W|\cdot|\Phi|(k+r))$
naively. M023: chirality loss fiber $f_X=[\mathrm{Out}(\Phi):P_X]$;
minimal supplement has exactly $f_X$ values; single-family detector
$\mathrm{Det}_a$ falsified as complete supplement ($D_6,D_8$, $k=8$).
M024: determinant/sign insufficient; chirality decision, fiber label
and polynomial-size canonical invariant in quasipolynomial time
(Babai canonization of the colored Gram graph $\Gamma(S)$,
$\mathrm{Aut}(\Gamma(S))=\mathrm{Stab}_G(S)$); $W$-conjugacy of
ordered subsystem tuples with $k=3$ in $A_n$ is GI-complete (Levi
partition encoding); split decision polynomial-time status open, with
a swap-parity obstruction to two-half signed-Levi Mathon reductions;
split probe families in $D_{2m}$ classified (even-block signed Levi
partitions) with Fourier/hafnian characterization of chirality-zero;
scoped polynomial domains (diagonal roles, bounded individualization
depth, certified outer automorphisms).

**Headline answers.** The threshold the mission asked to test at
$k\le2$ does not exist at $k=2$; it is one step lower, and it is sharp.

- **$k=1$ subsystems: polynomial canonical form, uniform in rank**
  (Theorem 1). In $A_n$ the invariant is the sorted block-size list of
  the Levi partition. In $D_n$ it is the sorted list of support blocks
  (each a $D$-block or a signed-Levi block, with sizes), the unused
  coordinate count, and — only in split type (all blocks even signed
  Levi, covering all coordinates) — one parity bit. Dynkin type alone
  is **not** complete already at $k=1$ ($A_1+A_1$ and $A_3$ each have
  two $W$-orbits in $D_4$). $E_6,E_7,E_8$ are fixed-rank (Theorem 3).
- **$k=2$ subsystems: GI-complete conjugacy, already in $A_n$ and in
  $D_n$** (Theorem 2). A pair of Levi subsystems is a pair of
  partitions; a pair of partitions is a bipartite graph; incidence
  bipartite graphs encode general graphs. Hence a polynomial-time
  computable complete invariant or canonical form for ordered closed
  subsystem pairs, uniform in rank, would put GI in P. This sharpens
  M024's $k=3$ hardness to the optimal $k=2$, and $k\ge2$ follows by
  padding with empty subsystems. Restricted classes can shift the
  threshold (bounded block size is polynomial, Theorem 8); the
  unrestricted statement is what is sharp.
- **Fixed rank: polynomial — in fact near-linear — in $k$, explicit**
  (Theorem 3). Compress the $k$-bit color of each root to an ID
  ($\le|\Phi|$ distinct), enumerate $W$ once (a constant depending
  only on the type; $|W(E_8)|=696{,}729{,}600$), take the
  lexicographically least ID tuple. Time
  $O(|\Phi|\,k\log|\Phi|+|W|\cdot|\Phi|)$, invariant size
  $O(|\Phi|k)$ bits, and $\Omega(k)$ bits are necessary for subsystem
  tuples ($\Omega(|\Phi|k)$ for subset tuples). The constant is
  theoretical, not practical, for $E_8$.
- **Compact algebraic signatures: fixed degree is incomplete, degree
  $\Omega(r)$ is necessary** (Theorems 4–6). Trace/moment/WL signatures
  are $\mathrm{Aut}$-invariant, hence chirality-blind at every degree.
  For $\mathrm{Aut}$-conjugacy itself: traces of words of length
  $<2L$ in the two subsystem span projections cannot distinguish the
  cycle pair $C_{2L}\sqcup C_{2L}$ vs $C_{4L}$ encoded as a subsystem
  pair in rank $4L-1$, so trace-word degree $\Omega(r)$ is necessary
  and sharp for that family; fixed-dimensional WL is incomplete with
  dimension $\Omega(r)$ necessary in the worst case (CFI, cited, via
  the pair-partition encoding). Detector moments of degree $<m$ in
  $D_{2m}$ vanish identically on the chirality difference (M024);
  more generally **every** anti-invariant polynomial in root-pair
  color variables has degree $\ge m=r/2$, the hafnian attains degree
  $m$ and is (up to color-multiset coefficients) the unique
  degree-$m$ $W$-invariant anti-invariant, while a one-monomial
  anti-invariant exists at degree $m(2m-1)$ (complete product) —
  a degree/sparsity tradeoff, not a size lower bound. Counting gives
  $\Omega(r)$ bits for any complete invariant at $k=2$ subsystems.
- **Chirality discriminator: broader polynomial domains, and the
  split-decision obstruction generalized** (Theorems 7–9). Split
  decision is polynomial for $k\le1$ subsystems in all types, for
  fixed rank at any $k$, and for fixed $k$ with bounded subsystem
  block size in $A_n,D_n$ (doubled-coordinate bounded-degree graph +
  Luks, cited). For general $k=2$ subsystems and $k=1$ subsets split
  decision remains **open** (quasipolynomial by M024): conjugacy is
  GI-complete in both cases, but the standard Mathon reduction to an
  automorphism-existence problem provably cannot work for two-half
  encodings whose roles are balanced signed graphs — a class strictly
  larger than M024's signed-Levi subsystems, covering arbitrary
  balanced subset roles — because any half-swapping automorphism then
  yields a half-preserving automorphism of the same flip parity
  (Theorem 9, with a proof covering non-involutive swaps). A
  GI-hardness proof for split decision, if one exists, must use
  unbalanced signed gadgets, cross-half roots, or a non-Mathon
  reduction. Subsets vs subsystems: conjugacy is GI-complete already
  at $k=1$ for subsets (a subset of $A_n$ roots is a graph), versus
  $k=1$ polynomial / $k=2$ GI-complete for subsystems.

## 1. Setup

$\Phi$ irreducible simply-laced, rank $r$: $A_r$, $D_r$ ($r\ge4$),
$E_6,E_7,E_8$; roots normalized $(\rho,\rho)=2$; $W=W(\Phi)$,
$G=\mathrm{Aut}(\Phi)$, $\mathrm{Out}=G/W$ as in M023/M024.
A **closed subsystem** is $\Psi=\Phi\cap\mathrm{span}(\Psi)$
(equivalently $\Psi=\Phi\cap V$ for a subspace $V$; $\emptyset$ and
$\Phi$ included). A configuration $S=(\Phi_1,\dots,\Phi_k)$ is an
ordered tuple of closed subsystems, or of arbitrary subsets where
stated. Input: $k$ bitmasks over $\Phi$, size $N=k|\Phi|$,
$|\Phi|=\Theta(r^2)$ in the $A_r,D_r$ families. "Polynomial" means
polynomial in $N$ with $r,k$ part of the input unless a parameter is
explicitly fixed. Three problems, as in M024 §1: complete invariant /
canonical form for $W$-conjugacy; chirality label $\lambda$ separating
$S$ from $\tau S$ when split; split decision ($\tau S\in W\cdot S$?).
Coordinates: $A_n$ roots $\pm(e_i-e_j)$, $i,j\in[n+1]$, $W=S_{n+1}$;
$D_n$ roots $\pm e_i\pm e_j$, $i<j\le n$, $W=$ signed permutations
with an even number of sign flips, $G=$ all signed permutations,
$\tau=$ flip of $e_n$ (odd flip) when $n$ is even the outer
representative of M023.

## 2. Target (1): the sharp threshold is $k=1$ vs $k=2$

### 2.1 $k=1$: polynomial canonical form

**Lemma 1.1 ($A_n$ subsystems are partitions).** A closed subsystem
$\Psi\subset A_n$ is exactly a Levi subsystem
$\Psi_P=\{\pm(e_i-e_j):i,j\text{ in a common block of }P\}$ for a
unique partition $P$ of $[n+1]$ (singleton blocks = unused
coordinates). $W$-conjugacy is determined by the sorted block-size
list.

*Proof.* Graph on $[n+1]$ with edge $ij$ iff $e_i-e_j\in\Psi$. If
$e_i-e_j,e_j-e_k\in\Psi$ then $e_i-e_k$ is in the span, hence in
$\Psi$ by closedness: adjacency is transitive, components are
cliques, $P$ is the component partition, and $\Psi=\Psi_P$ since a
root $e_i-e_j$ lies in $\mathrm{span}(\Psi_P)$ (vectors with
coordinate sum $0$ on each block) iff $i,j$ share a block.
$S_{n+1}$ is transitive on partitions with given block sizes.
$\square$

**Lemma 1.2 ($D_n$ subsystems are block decompositions).** Let
$\Psi\subset D_n$ be closed. Let $\sim$ be connectivity in the graph
on $[n]$ with edge $ij$ iff some root $\pm e_i\pm e_j\in\Psi$. Each
$\sim$-class $B$ with $|B|=s\ge2$ is of exactly one of two kinds:

- **$D$-block:** $\Psi$ contains all $2s(s-1)$ roots $\pm e_i\pm e_j$,
  $i,j\in B$;
- **signed-Levi block:** for a sign pattern
  $\varepsilon\in\{\pm1\}^B$, unique up to overall toggle, $\Psi$
  contains exactly the $s(s-1)$ roots
  $\pm(\varepsilon_ie_i-\varepsilon_je_j)$, $i,j\in B$.

Classes of size $1$ are unused coordinates. Conversely every such
block data (disjoint blocks, kinds, sign patterns) arises from a
closed subsystem.

*Proof.* Fix a class $B$, $V=\mathrm{span}(\Psi\cap\{\text{roots
supported in }B\})$; roots of $\Psi$ supported in $B$ are
$\Phi_B\cap V$ where $\Phi_B$ is all $\pm e_i\pm e_j$, $i,j\in B$,
since $\Psi$ is closed and roots supported outside $B$ are orthogonal
to $B$-coordinates... precisely, $\Psi=\Phi\cap\mathrm{span}(\Psi)$
and $\mathrm{span}(\Psi)$ is the direct sum of the spans of the
block root sets (disjoint coordinate supports), so
$\Psi\cap\Phi_B=\Phi_B\cap V$.
For $i,j\in B$, a path $i=i_0,\dots,i_t=j$ with roots
$\pm e_{i_{a}}\pm e_{i_{a+1}}\in\Psi$ telescopes: a signed sum gives
$\pm e_i\pm e_j\in V$ for some sign combination, hence in $\Psi$:
at least one of the two root-pair types
$\{\pm(e_i-e_j)\}$, $\{\pm(e_i+e_j)\}$ occurs.
If both types occur for some pair $i,j$, then $e_i,e_j\in V$
(sum and difference of $e_i-e_j,e_i+e_j$ up to signs); along any
path from $i$, if $e_{i_a}\in V$ and $\pm e_{i_a}\pm e_{i_{a+1}}\in V$
then $e_{i_{a+1}}\in V$; connectivity gives $e_t\in V$ for all
$t\in B$, so $V$ contains the coordinate subspace on $B$ and
$\Psi\cap\Phi_B=\Phi_B$: a $D$-block.
Otherwise exactly one type occurs per pair. Fix a spanning tree and
define $\varepsilon$ by $\varepsilon_{i_0}=+1$ and
$\varepsilon$ changing across a tree edge iff the occurring type is
the sum type; telescoping along the tree shows
$\pm(\varepsilon_ie_i-\varepsilon_je_j)\in V$ for every pair $i,j$,
and uniqueness of type forces this to be the occurring root pair:
a signed-Levi block. The converse is a direct span computation
($D$-block span = coordinate subspace on $B$; Levi span = vectors
with $\sum_{i\in B}\varepsilon_ix_i=0$; a root $\pm e_i\pm e_j$ lies
in the total span iff $i,j$ share a block and the type matches).
$\square$

Call $\Psi\subset D_n$ **split type** if there are no unused
coordinates, no $D$-blocks, and every signed-Levi block has even size
(so $n$ is even). Then $p(\Psi)=\prod_i\varepsilon_i\in\{\pm1\}$ is
well-defined: toggling $\varepsilon$ on a block multiplies the
product by $(-1)^{|B|}=+1$. This recovers M024 Theorem 8's split
families as the split-type single subsystems, with $p$ the $a/b$
label.

**Theorem 1 ($k=1$ canonical form in polynomial time).** A complete
$W$-invariant, and an explicit canonical representative, for a single
closed subsystem $\Psi$ in any irreducible simply-laced $\Phi$ are
computable in time polynomial in $|\Phi|$ (in fact
$O(|\Phi|+r\log r)$ for $A_n,D_n$):

- $A_n$: sorted block sizes of $P$ (Lemma 1.1); representative:
  interval blocks of those sizes.
- $D_n$: sorted list of (kind, size) over blocks of size $\ge2$,
  unused count $u$, and $p(\Psi)$ if split type, else $*$;
  representative: consecutive coordinate blocks of the listed kinds
  and sizes, $\varepsilon\equiv+1$ except one sign flipped if
  $p=-1$, unused coordinates last.
- $E_6,E_7,E_8$: lexicographically least mask in the $W$-orbit
  (fixed rank, Theorem 3; $|\Phi|\le240$).

In particular Dynkin type is not complete at $k=1$: in $D_4$,
$\{\pm(e_1-e_2),\pm(e_1+e_2)\}$ ($D_2$-block, type $A_1+A_1$) and
$\{\pm(e_1-e_2),\pm(e_3-e_4)\}$ (two Levi $A_1$ blocks) are
non-conjugate, as are the $D_3$-block on $\{1,2,3\}$ and the Levi
$A_3$ block on $\{1,2,3,4\}$ (both type $A_3$, support sizes $3$
vs $4$).

*Proof.* $A_n$ is Lemma 1.1. $D_n$: the invariant is read off
Lemma 1.2 in $O(|\Phi|)$ (support graph components; kind by root
count $2s(s-1)$ vs $s(s-1)$; $\varepsilon$ from root types against a
reference coordinate in each block). It is $W$-invariant: signed
permutations permute coordinates, hence blocks, preserving kinds,
sizes, $u$; an even flip set $F$ sends $\varepsilon_i\mapsto
(-1)^{[i\in F]}\varepsilon_i$ on Levi blocks, so in split type
$p\mapsto(-1)^{|F|}p=p$.
Completeness: given $\Psi,\Psi'$ with equal invariants, match blocks
of equal (kind, size) and unused coordinates; let $\pi$ be any
coordinate permutation realizing the matching. We choose a flip set
$F$ so $(\pi,F)\in W$ (i.e. $|F|$ even) maps $\Psi$ to $\Psi'$.
On a $D$-block any $F$ works. On a Levi block $B\to B'$ we need
$(-1)^{[i\in F]}\varepsilon_i=\eta_B\,\varepsilon'_{\pi i}$ for
$i\in B$, some toggle $\eta_B\in\{\pm1\}$: $F\cap B$ is determined
up to complement. On unused coordinates $F$ is free.
Parity bookkeeping: for a Levi block,
$\prod_{i\in B}(-1)^{[i\in F]}=
\bigl(\prod_{i\in B}\varepsilon_i\bigr)
\bigl(\prod_{i\in B}\varepsilon'_{\pi i}\bigr)\eta_B^{|B|}$.
If $\Psi$ is split type, every $|B|$ is even, so
$|F|\bmod2$ is forced and equals $0$ iff $p(\Psi)=p(\Psi')$, which
holds by equal invariants. If not split type, there is a parity
adjustment: an odd Levi block (complementing $F\cap B$ toggles
$|F|$), a $D$-block (flip one coordinate in it; the block is
preserved), or an unused coordinate (flip it) — in each case
toggling $|F|$ without disturbing $\Psi\mapsto\Psi'$. Hence an even
$F$ exists iff invariants agree. The representative is by
construction a subsystem with the given invariant. $\square$

**Corollary 1.3 ($k=1$ split decision is polynomial).** A single
closed subsystem is split iff $\Phi=D_{2m}$ and $\Psi$ is split
type, in which case $p(\Psi)$ is the chirality label; in all other
types every single subsystem is fused. In particular this is
decidable in $O(|\Phi|)$ for $A_n,D_n$ and $O(1)$ for $E$ types.

*Proof.* Split iff invariant$(\Psi)\ne$invariant$(\tau\Psi)$.
$A_n$: $\tau=-w_0$ preserves block sizes. $D_n$: $\tau$ is an odd
flip; by Theorem 1's proof it changes the invariant iff split type,
where it flips $p$; split type forces $n$ even. $E_7,E_8$:
$\mathrm{Out}=1$. $E_6$: fixed rank check (Theorem 3), consistent
with M023's zero-bits statement for subsystem tuples in $E_6$.
$\square$

### 2.2 $k=2$: GI-complete

**Theorem 2 ($k=2$ conjugacy is GI-complete; threshold sharp).**
Deciding $W$-conjugacy of ordered pairs of closed subsystems is
GI-complete uniformly in $A_n$ ($n$ part of input) and uniformly in
$D_n$. Hence: (i) a polynomial-time computable complete invariant or
canonical form for subsystem pairs in either family implies
$\mathrm{GI}\in\mathrm P$; (ii) the same holds for every fixed
$k\ge2$ (pad with $\emptyset$); (iii) combined with Theorem 1, the
polynomial/GI-complete threshold for unrestricted ordered closed
subsystem tuples is exactly $k=1$ vs $k=2$, improving M024's $k=3$
hardness by one and showing it optimal.

*Proof.* Membership in GI: colored Gram graph isomorphism
(M024 Lemma 3.1, cited).
Hardness: encode a simple graph $G$ as a pair of Levi subsystems.
Given graphs $G,H$: if $|V|,|E|$, or the number of isolated vertices
differ, they are non-isomorphic; output a fixed non-conjugate pair
(e.g. $(\emptyset,\emptyset)$ vs $(\{\pm(e_1-e_2)\},\emptyset)$ in
$A_2$, resp. $D_4$). Otherwise delete isolated vertices from both
(isomorphism preserved, counts checked), add the same number $t$ of
disjoint triangles to both if needed so that $N:=2|E|\ge4$
(component-multiset cancellation: $G\sqcup tK_3\cong H\sqcup tK_3$
iff $G\cong H$); now minimum degree $\ge1$ and $|V|,|E|$ agree.
Let $\mathcal I=\{(v,e):v\in e\}$ be the incidences, $|\mathcal I|=N$,
coordinates indexed by $\mathcal I$. Two partitions of $\mathcal I$:

- $P$: blocks $B_v=\{(v,e):e\ni v\}$, $v\in V$ (size $\deg v\ge1$);
- $Q$: blocks $B_e=\{(u,e),(w,e)\}$, $e=uw\in E$ (size $2$).

Let $S_G=(\Psi_P,\Psi_Q)$ be the Levi subsystems for $P,Q$ in
$A_{N-1}$ (Lemma 1.1), resp. the signed-Levi subsystems with
$\varepsilon\equiv+1$ for $P,Q$ in $D_N$ (Lemma 1.2; closed by the
converse there). $S_G$ is computable in polynomial time
(mask size $2|\Phi|=O(N^2)$).

Claim: $S_G$ is $W$-conjugate to $S_H$ iff $G\cong H$.
The partitions are recoverable from the subsystems: blocks of size
$\ge2$ are the support components (Lemmas 1.1–1.2), remaining
coordinates are singleton blocks; so $P$ (including its singleton
blocks, the degree-$1$ vertices) and $Q$ are determined. A pair of
partitions $(P,Q)$ of $\mathcal I$ is the same data as a bipartite
graph with parts $\{P\text{-blocks}\}$, $\{Q\text{-blocks}\}$ and
edge set $\mathcal I$ (edge $x$ joins its $P$-block to its $Q$-block):
here the incidence bipartite graph of $G$, sides ordered
($P$-side $=V$, $Q$-side $=E$). Side-preserving isomorphism of
incidence bipartite graphs is equivalent to $G\cong H$ ($Q$-nodes
have degree $2$ and join their two $P$-neighbors; isolated vertices
were deleted and counted).
In $A_{N-1}$, $W=S_N$ permutes $\mathcal I$, so conjugacy of pairs
is exactly side-preserving isomorphism of the bipartite graphs.
In $D_N$, a signed permutation conjugating $S_G$ to $S_H$ has
underlying permutation mapping support blocks to support blocks,
hence $P\mapsto P'$, $Q\mapsto Q'$ as partitions, giving the
bipartite isomorphism; conversely a bipartite isomorphism is a
coordinate permutation with no flips, which lies in $W(D_N)$.
(i)–(iii) follow: a polynomial complete invariant decides
$I(S_G)=I(S_H)$, hence GI. $\square$

**Scope remarks.** (a) The encoding uses Levi subsystems whose
blocks cover all coordinates (singleton blocks allowed as $A_0$):
hardness holds even for maximal-rank Levi pairs in $D_N$ in that
sense. Requiring every block to have size $\ge2$, or every subsystem
irreducible, or of a fixed type, is a different restricted problem;
the threshold there is **open** here except bounded block size
(Theorem 8, polynomial) and fixed rank (Theorem 3, polynomial).
(b) $E$ types have bounded rank, so $k=2$ there is polynomial by
Theorem 3; uniformity in rank is essential to Theorem 2.
(c) Theorem 2 is about conjugacy/complete invariants. It does not
make split decision GI-hard (§5).

## 3. Target (2): fixed rank, polynomial in $k$ explicitly

**Theorem 3 (fixed rank is near-linear in $k$).** Fix the type
$\Phi$ (hence $r$, $M=|\Phi|$, $W$). For ordered tuples $S$ of length
$k$ of subsets (in particular closed subsystems) of $\Phi$:

1. A complete $W$-invariant of size $O(Mk)$ bits is computable in
   time $O(Mk\log M+|W|\cdot M)$: color each root by its membership
   pattern $c(\rho)\in\{0,1\}^k$, compress the $M$ patterns to IDs
   ($d\le\min(M,2^k)$ distinct, sorting $M$ strings of length $k$),
   enumerate the permutations of $\Phi$ induced by $W$ (precomputed
   once per type), and output (sorted pattern dictionary,
   lexicographically least ID tuple over the $W$-orbit). The
   canonical representative tuple is recovered from the dictionary.
   Split decision and the chirality label are computed the same way
   (compare canonical forms of $S$ and $\tau S$; enumerate $G$ for
   the $\mathrm{Aut}$-invariant).
2. Explicit constants: $|W(A_r)|=(r+1)!$, $|W(D_r)|=2^{r-1}r!$,
   $|W(E_6)|=51{,}840$, $|W(E_7)|=2{,}903{,}040$,
   $|W(E_8)|=696{,}729{,}600$ (products of degrees
   $2,5,6,8,9,12$ / $2,6,8,10,12,14,18$ / $2,8,12,14,18,20,24,30$).
   For $E_8$: $M=240$, time $O(240\,k\log 240+696{,}729{,}600\cdot240)$,
   i.e. linear in $k$ with a large type-dependent constant. This is
   a complexity bound, not a practical $E_8$ algorithm; orbit BFS
   over distinct colorings (generators = simple reflections) replaces
   $|W|$ by the orbit size, often far smaller, same worst case.
3. Optimality in $k$: any complete invariant needs $\Omega(k)$ bits
   worst-case for subsystem tuples (choose each role $\emptyset$ or a
   fixed $A_1$ subsystem: $2^k$ tuples, orbits $\ge2^k/|W|$, so
   $\ge k-\log_2|W|$ bits; for $E_8$, $\log_2|W|<29.4$) and
   $\Omega(Mk)$ bits for subset tuples ($(2^k)^M$ colorings, orbits
   $\ge2^{Mk}/|W|$). So the $O(Mk)$-bit invariant is order-optimal,
   and the time is linear in the input size $Mk$ up to the
   type-dependent constant and the $\log M$ sorting factor.

*Proof.* $W$ acts on colorings $c:\Phi\to\{0,1\}^k$ by permuting
$\Phi$; two tuples are $W$-conjugate iff their colorings are in one
orbit. ID compression is injective on patterns, so orbit comparison
on ID tuples plus the dictionary is faithful. Enumeration and
lexicographic minimum are as stated. Counting bounds as stated.
$\square$

Note the two regimes are complementary: Theorem 2 says the
$|W|$-enumeration constant $\exp(\Theta(r\log r))$ cannot be removed
uniformly in $r$ already at $k=2$ (unless GI$\in$P), while Theorem 3
says at fixed $r$ nothing worse than linear in $k$ is ever needed —
$J_\Phi$'s $|W|$ factor is a constant in $k$, and color compression
removes it from the $k$-dependent term entirely.

## 4. Target (3): compact algebraic signatures — degree lower bounds

A **signature** is a vector of numbers computed from $S$; it is
complete (for $W$- or $\mathrm{Aut}$-conjugacy) if equality of
signatures is equivalent to conjugacy. We bound three natural
compact classes. First, a blindness observation: any signature built
from the colored Gram graph $\Gamma(S)$ up to isomorphism — spectra,
trace words in Gram/color operators, WL colors, Hist/Step2/Triple
layers, probe ext distributions over a full $\mathrm{Aut}$-orbit
family — is $G$-invariant, hence takes equal values on $S$ and
$\tau S$: **chirality-blind at every degree**. Such signatures can at
best be complete for $\mathrm{Aut}$-conjugacy; chirality requires an
anti-invariant supplement (§4.3), whose degree is also bounded below.

### 4.1 Trace words: degree $\Omega(r)$ necessary, sharp on cycles

For a subsystem pair $S=(\Phi_1,\Phi_2)$ in $A_{N-1}$ let $A_i$ be
the orthogonal projection onto $\mathrm{span}(\Phi_i)$ in
$\mathbb R^N$ (coordinates = partition elements). For Levi
$\Phi_i=\Psi_{P_i}$, $A_i=I-P_i$ where $P_i$ is block-averaging for
partition $P_i$.

**Theorem 4 (trace-word lower bound).** For each $L\ge2$ there are
non-conjugate subsystem pairs $S,S'$ in $A_{4L-1}$ (rank $r=4L-1$)
such that $\mathrm{tr}(w(A_1,A_2))=\mathrm{tr}(w(A_1',A_2'))$ for
every word $w$ of length $<2L$, while
$\mathrm{tr}((P_1P_2)^L)\ne\mathrm{tr}((P_1'P_2')^L)$. Hence any
complete signature consisting of traces of words in $A_1,A_2$ must
use word length $\Omega(r)$ in the worst case; length $2L=\Theta(r)$
distinguishes this family, so the bound is sharp up to constants.

*Proof.* Encode bipartite graphs $B=C_{2L}\sqcup C_{2L}$ and
$B'=C_{4L}$ (even cycles, sides $X,Y$) as partition pairs as in
Theorem 2: elements = edges of $B$ ($N=4L$), $P_1$-blocks = stars at
$X$-vertices, $P_2$-blocks = stars at $Y$-vertices; all blocks have
size $2$ ($B$ is $2$-regular). $S,S'$ are non-conjugate since $B,B'$
are non-isomorphic (component structure), by Theorem 2's recovery.
Write $P=P_1$, $Q=P_2$ block-averaging projections.
Words in $A_1=I-P$, $A_2=I-Q$ expand to words in $P,Q$ of no greater
length; using $P^2=P$, $Q^2=Q$ and cyclicity of trace, every word in
$P,Q$ of length $\ell$ has trace $\mathrm{tr}((PQ)^j)$ for some
$j\le\ell/2$, or $\mathrm{tr}(P)$, $\mathrm{tr}(Q)$, or $N$
($\mathrm{tr}(P(QP)^j)=\mathrm{tr}((PQ)^j)$ since
$P(QP)^j=(PQ)^jP$ and $\mathrm{tr}((PQ)^jP)=\mathrm{tr}(P(PQ)^j)
=\mathrm{tr}((PQ)^j)$; similarly for $Q$). Here
$\mathrm{tr}(P)=\mathrm{tr}(Q)=2L$ and $N=4L$ for both.
For $j\ge1$: $P=U_XD_X^{-1}U_X^{\mathsf T}$ with $U_X$ the
element–$X$-block incidence and $D_X=2I$; hence
$\mathrm{tr}((PQ)^j)=4^{-j}\mathrm{tr}((A_{XY}A_{YX})^j)
=\mathrm{tr}(A_B^{2j})/2^{2j+1}$, where $A_B$ is the adjacency
matrix of $B$ with bipartite block $A_{XY}$.
$\mathrm{tr}(A_B^{2j})$ counts closed walks of length $2j$. For
$j<L$: on a cycle component of length $\ge2L>2j$, a closed walk has
net displacement a multiple of the component length with
$|\text{net}|\le2j<2L$, so net $0$; the count per vertex is
$\binom{2j}{j}$ (choose the $+1$ steps), total
$4L\binom{2j}{j}$ for both $B,B'$. Thus traces agree for
$\ell<2L$. For $j=L$: on $C_{2L}$ components there are additionally
the two winding walks (all $+1$, all $-1$) per vertex; on $C_{4L}$
net $\pm4L$ is impossible in $2L$ steps. So
$\mathrm{tr}(A_B^{2L})-\mathrm{tr}(A_{B'}^{2L})=4L\cdot2>0$ and the
$(PQ)^L$ traces differ. $\square$

The same family shows fixed-degree **moments** of walk type are
incomplete, and 1-WL/color refinement is blind on it (regular).
Degree growth does not imply size growth: one number
$\mathrm{tr}((PQ)^L)$ of $O(r\log r)$ bits distinguishes the pair.
What is ruled out is bounded degree, not compactness per se.

### 4.2 WL dimension and counting size

**Theorem 5 (WL and size lower bounds).** (a) *Cited:* for each fixed
$t$, $t$-dimensional Weisfeiler–Leman on $\Gamma(S)$ is not complete
for subsystem pairs in $A_n$, and $t=\Omega(r)$ is necessary in the
worst case. (b) Any complete invariant for subsystem pairs in $A_n$
needs $\Omega(r)$ bits worst-case. (c) Detector moments in $D_{2m}$:
the chirality difference of probe ext distributions has vanishing
moments of total degree $<m$ (M024 Theorem 9, cited), so fixed-degree
moments are chirality-blind for large $m$ even before the
$\mathrm{Aut}$-invariance obstruction.

*Proof.* (a) By Theorem 2's encoding, $S$ determines and is
determined by a bipartite graph $B$ with $|E(B)|=N=r+1$; $\Gamma(S)$
is first-order interpretable in $B$ with constant tuple-dimension
multiplier (roots are ordered pairs of distinct elements of
$\mathcal I=E(B)$; color records sharing an $X$-block, a $Y$-block,
or neither; Gram labels are determined by these data), and elements
of $E(B)$ are adjacent $X$–$Y$ pairs in $B$. WL dimension is
monotone under first-order interpretations up to constant factors
(Grohe, cited), and Cai–Fürer–Immerman pairs of non-isomorphic
bounded-degree graphs with WL dimension $\Omega(n)$ exist (cited;
M024 §3 already recorded the $k=3$ version). Bounded degree gives
$N=O(n)$, i.e. $r=O(n)$, so $t=\Omega(r)$ is necessary.
(b) Count bipartite graphs with parts $m+m$, exactly
$N=\lfloor m^2/2\rfloor$ edges, and a fixed perfect matching present
(so no isolated vertices): $\binom{m^2-m}{N-m}$ graphs, hence at
least $\binom{m^2-m}{N-m}/(m!)^2=\exp(\Omega(m^2))$
side-preserving isomorphism classes, each
giving a distinct $W$-orbit of subsystem pairs in $A_{N-1}$ by
Theorem 2's recovery, with $r=N-1=\Theta(m^2)$. Hence
$\Omega(r)$ bits. (c) is M024. $\square$

### 4.3 Anti-invariant polynomials: degree $\ge m$, hafnian optimal

Work in $D_{2m}$. Variables $y_{ij,c}^{+},y_{ij,c}^{-}$ ($i<j$,
$c\in\{0,1\}^k$): indicator that root pair $\{\pm(e_i-e_j)\}$ resp.
$\{\pm(e_i+e_j)\}$ has color $c$ in $S$. A polynomial $f$ in these
variables is **anti-invariant** if
$f\circ\mathrm{flip}_F=(-1)^{|F|}f$ for every flip set $F$
($\mathrm{flip}_F$ swaps $y_{ij,c}^{+}\leftrightarrow y_{ij,c}^{-}$
iff $F$ separates $i,j$). $W$-invariant + $\tau$-anti-invariant
implies anti-invariant (odd flip $=\tau\cdot$ even flip), and
anti-invariant + permutation-invariant implies $W$-invariant and
$\tau$-anti-invariant: exactly the algebraic chirality
discriminators. Write $B_{c,ij}=y_{ij,c}^{+}-y_{ij,c}^{-}$ (M024's
$B_c$).

**Theorem 6 (anti-invariant degree lower bound and classification).**
1. Every nonzero anti-invariant polynomial in the $y$ variables —
   indeed every anti-invariant *function* on the subset-tuple domain,
   measured by minimum polynomial degree of a representative — has
   degree $\ge m=r/2$.
2. Degree $m$ is attained by the (joint) hafnians
   $\mathrm{haf}(B_c)$ and their colored analogues, and these are
   all: a $W$-invariant anti-invariant polynomial of degree exactly
   $m$ is a linear combination of joint hafnians
   $\sum_{\text{perfect matchings }M}\prod_{\{i,j\}\in M}B_{c_{ij},ij}$
   with coefficient depending only on the color multiset
   $\{c_{ij}\}$.
3. Sparsity tradeoff: $\prod_{i<j}B_{c,ij}$ is $W$-invariant
   anti-invariant, a single monomial of degree $m(2m-1)$, nonzero
   iff every $B_{c,ij}\ne0$. So there is no monomial-count lower
   bound without a degree bound; minimal degree forces
   $(2m-1)!!$ matching monomials (for one color), maximal sparsity
   forces high degree and a tiny nonvanishing domain.
4. Coordinate model: a polynomial in $x_1,\dots,x_{2m}$ invariant
   under $W(D_{2m})$ and anti-invariant under $\tau$ is divisible by
   $x_1\cdots x_{2m}$, hence has degree $\ge2m=r$, sharp.

*Proof.* (1) The flip group $(\mathbb Z/2)^{2m}$ permutes monomials.
A monomial $M$ of degree $d<m$ involves root pairs forming a graph
$H$ on $[2m]$ with $\le d$ edges (repeated pairs only help). $H$ has
a component of odd size: otherwise every component is even; isolated
vertices are odd components, so no isolated vertices, each component
has $\ge2$ vertices and $\ge(\text{size}-1)$ edges if connected with
size $\ge3$... directly: if all components are even and none is a
singleton, the number of components is $\le m$ and edges
$\ge\sum(\text{size}-1)=2m-\#\text{components}\ge m>d$,
contradiction; a singleton component is odd. Flipping an odd
component $F$ separates no edge of $H$, hence fixes every variable
in $M$, hence fixes $M$, while $(-1)^{|F|}=-1$: the flip-orbit of $M$
does not support the anti-invariant character. So formal polynomials
of degree $<m$ have no anti-invariant component. Evaluation on the
domain is flip-equivariant, and representations of a finite group
over $\mathbb R$ are semisimple, so the image (functions of degree
$<m$) also has no anti-invariant component.
(2) $\mathrm{haf}(B_c)$: under $\mathrm{flip}_F$,
$B_{c,ij}\mapsto-B_{c,ij}$ iff $F$ separates $i,j$; a perfect
matching term acquires $(-1)^{\#\text{separated pairs}}=(-1)^{|F|}$
(each vertex of $F$ is in exactly one matched pair, and separated
pairs are counted with the same parity as $|F|$); permutation
invariance is clear. Conversely, a monomial of degree $m$ whose
flip-orbit supports anti-invariance has no odd component (else as
in (1) an odd flip fixes it) and no isolated vertex; with $m$ edges
on $2m$ vertices, average degree $1$, no isolated vertices forces a
perfect matching (a repeated edge or a component with $\ge3$
vertices and $\ge2$ edges leaves some vertex isolated or creates an
odd component: formally components are even, sizes sum to $2m$,
edges sum to $m$, each component with $s$ vertices and no isolated
vertex has $\ge s/2$ edges with equality only for $K_2$). For a
fixed matching and colors, the anti-invariant combination over the
sign choices $y^{\pm}$ is $\prod(y_{ij,c_{ij}}^{+}-y_{ij,c_{ij}}^{-})
=\prod B_{c_{ij},ij}$ up to scalar (flip group acts transitively on
sign choices with stabilizer acting by the character). Permutation
invariance identifies coefficients across matchings with the same
color multiset.
(3) Under $\mathrm{flip}_F$ the product acquires
$(-1)^{\#\text{pairs separated by }F}=(-1)^{|F|(2m-|F|)}=(-1)^{|F|}$
since $2m-|F|\equiv|F|\pmod2$; permutation invariance clear; degree
$\binom{2m}{2}=m(2m-1)$.
(4) Monomial $x^a$ invariant under flipping any pair $\{i,j\}$
forces $a_i\equiv a_j\pmod2$ for all $i,j$; anti under a single flip
forces $a_i$ odd; hence every monomial is divisible by
$\prod x_i$. $\square$

Remarks. (i) Nonvanishing of an anti-invariant polynomial certifies
split and its sign is a chirality label on its nonvanishing domain;
vanishing certifies nothing (M023: hafnian coefficients vanish on
some split $S$). Degree optimality (Theorem 6) and completeness are
different properties; joint detector completeness remains open
(M024). (ii) Hafnian evaluation is #P-hard for general matrices
(Valiant, cited); whether the $B_c$ from subsystem tuples admit
polynomial evaluation is open (M024). The complete product evaluates
in polynomial time but detects only when all $B_{c,ij}\ne0$.
(iii) Pfaffian of the skew version of $B_c$ is anti-invariant under
flips but transforms by $\mathrm{sgn}(\pi)$ under permutations, so
it is not $W$-invariant: compact determinant formulas do not
directly give chirality discriminators.

## 5. Target (4): chirality discriminator — polynomial domains and the split obstruction

**Theorem 7 (polynomial split decision: $k\le1$ and fixed rank).**
Split decision and chirality label are polynomial-time for
(a) single closed subsystems in all types (Corollary 1.3, label
$p(\Psi)$ in $D_{2m}$ split type); (b) arbitrary $k$ at fixed rank
(Theorem 3). Contrast conjugacy: $k=2$ subsystems and $k=1$ subsets
are GI-complete (Theorems 2, 10), so split decision is strictly
easier than conjugacy in domain (a) unless GI$\in$P — the one-bit
problem is not the whole orbit problem.

**Theorem 8 (bounded block size: polynomial at fixed $k,b$).**
Fix $k$ and $b$. For ordered subsystem $k$-tuples in $A_n$ or $D_n$
($n$ variable) in which every support block of every subsystem has
size $\le b$, a complete $W$-invariant, canonical form, split
decision and chirality label are computable in polynomial time in
$n$ (hence in $N$).

*Proof.* $D_n$ case via a bounded-degree doubled-coordinate graph.
Vertices: coordinate-sign nodes $(i,\sigma)$, $i\in[n]$,
$\sigma\in\{\pm1\}$ (color: coordinate); pair nodes $p_i$ joined to
$(i,+),(i,-)$ (color: pair); root nodes $q_{r,\rho}$ for each role
$r$ and each root $\rho=\alpha e_i+\beta e_j\in\Phi_r$ (color:
role $r$), joined to $(i,\alpha)$ and $(j,\beta)$. Degrees:
root/pair nodes degree $2$; $(i,\sigma)$ is incident to $p_i$ and to
root nodes for roots in role $r$ with coefficient $\sigma$ at $i$,
at most $2(b-1)$ per role (block size $\le b$; Levi block: one root
per other block member; $D$-block: two), so degree
$\le1+2k(b-1)=:\Delta$, fixed. Automorphisms of this colored graph
are exactly signed permutations preserving every $\Phi_r$:
pair nodes force $(i,\pm)\mapsto(\pi i,\pm)$ or $(\pi i,\mp)$
uniformly per $i$, i.e. a signed permutation $(\pi,F)$ with
$F_i=1$ iff the signs swap; root nodes of color $r$ force
$(\pi,F)\Phi_r=\Phi_r$; conversely every such $(\pi,F)$ induces an
automorphism. Bounded-degree colored graph automorphism generators
and canonization are polynomial for fixed $\Delta$ (Luks 1982;
Babai–Luks, cited). From generators of
$\mathrm{Stab}_G(S)$: split iff no generator has odd $|F|$
(flip parity is a homomorphism on the stabilizer), label from the
canonical labeling's induced signed permutation parity modulo the
stabilizer parity subgroup, as in M024 Theorem 3's label argument;
canonical graph form plus parity label is a complete $W$-invariant.
$A_n$ case: incidence graph of coordinates and role blocks (block
node colored by role, joined to its coordinates; singleton blocks
included), degree $\le\max(k,b)$; automorphisms are exactly
$\pi\in S_{n+1}$ preserving all partitions; canonization as above;
split decision is vacuous for subsystems in $A_n$ (Corollary 1.3
generalizes: M023 zero bits), label trivial. $\square$

This strictly extends M024 Theorem 10's domains (diagonal roles,
bounded individualization depth, certified outer automorphisms,
which remain valid) to a uniform bounded-local-complexity class at
any fixed $k$, including $k=2$ where unrestricted conjugacy is
GI-complete. Bounded treewidth of the same incidence/doubled graph
is another polynomial domain by cited bounded-treewidth GI; not
needed here.

**Theorem 9 (balanced two-half obstruction, generalized).** Let
coordinates split as $X\sqcup Y$, $|X|=|Y|$, in $D_{2m}$
($2m=|X|+|Y|$). Let $S$ be an ordered tuple of subset roles, no root
crossing between $X$ and $Y$, such that each role on each half is a
**balanced signed graph**: for some unsigned graph $H_r^X$ on $X$ and
signs $\varepsilon_r^X:X\to\{\pm1\}$, the role's root pairs on $X$
are $\{\pm(\varepsilon_r^X(i)e_i-\varepsilon_r^X(j)e_j)\}$ for
$ij\in H_r^X$, and similarly on $Y$. (Signed-Levi subsystems are the
case $H_r$ a disjoint union of cliques; $D$-blocks, where both root
types occur for a pair, are also allowed if read as imposing no sign
constraint — see proof.) If every half-preserving automorphism of
$S$ (signed permutation preserving $S$ and each of $X,Y$) has even
flip parity, then every half-swapping automorphism also has even
flip parity. Consequently no encoding of graph pairs $(G,H)$ in this
class with half-preserving automorphisms always even can reduce GI
to split decision via "odd automorphism exists iff $G\cong H$":
the swap automorphism Mathon's argument needs is forced into $W$.

*Proof.* Let $(\pi,F)$ preserve $S$ and swap halves,
$\varphi=\pi|_X:X\to Y$. Build an involutive swap: $\pi_0$ swaps
$i\leftrightarrow\varphi(i)$ for $i\in X$; $F_0=F_X\cup\varphi(F_X)$
where $F_X=F\cap X$, so $|F_0|=2|F_X|$ is even. Claim
$(\pi_0,F_0)$ preserves $S$. Support: $\pi$ maps $H_r^X$ to $H_r^Y$
(root pairs to root pairs), so $\varphi$ is an isomorphism
$H_r^X\to H_r^Y$ and $\pi_0$ maps edges to edges both ways. Signs:
for $ij\in H_r^X$, $(\pi,F)$ preserving the role gives the relative
sign identity
$(-1)^{[i\in F]+[j\in F]}\varepsilon_r^X(i)\varepsilon_r^X(j)
=\varepsilon_r^Y(\varphi i)\varepsilon_r^Y(\varphi j)$
(the image root pair must be the role's pair on
$\varphi i,\varphi j$). For $(\pi_0,F_0)$ on the same edge,
$[i\in F_0]=[i\in F]$, $[j\in F_0]=[j\in F]$, so the same identity
gives preservation $X\to Y$. For an edge $\varphi i\,\varphi j$ in
$Y$ mapping to $ij$ in $X$: $[\varphi i\in F_0]=[i\in F]$,
$[\varphi j\in F_0]=[j\in F]$, and the required identity is the
same equation read backwards. $D$-block pairs (both types present)
are preserved under any flips and any block-preserving $\pi$, and
$\varphi$ maps blocks to blocks since $\pi$ does. Hence
$(\pi_0,F_0)\in\mathrm{Stab}_G(S)$ with even parity.
Then $(\pi_0,F_0)^{-1}(\pi,F)$ preserves $S$, preserves each half
($\pi_0^{-1}\pi:X\to Y\to X$), and has flip parity
$|F|+|F_0|\equiv|F|\pmod2$ (flip parity is a homomorphism
$G\to\mathbb Z/2$). By hypothesis it is even, so $|F|$ is even.
$\square$

Theorem 9 strictly generalizes M024 Lemma 7 (signed-Levi roles,
$H_r$ disjoint cliques) to arbitrary balanced signed-graph subset
roles, and the involution construction covers non-involutive swap
automorphisms, which the earlier block-toggle computation did not
explicitly address. Escape routes for a hypothetical GI-hardness
proof of split decision are therefore exactly: unbalanced signed
roles (a cycle with an odd number of sum-type edges, not
representable by vertex signs $\varepsilon$), roots crossing the
halves, half-preserving odd automorphisms whose existence itself
encodes isomorphism, or a reduction not of two-half Mathon form.
None is ruled out; split decision for $k=2$ subsystems in $D_{2m}$
and for $k=1$ subsets in $D_{2m}$ remains **open**, in
quasipolynomial time by M024 Theorem 3. This mirrors graph
automorphism decision (nontrivial automorphism), which reduces to GI
but is not known GI-complete, while automorphism *generators* are
GI-equivalent (Mathon 1979, cited) — split decision is a
character-nontriviality question about $\mathrm{Stab}_G(S)$, a priori
weaker than computing its generators.

**Theorem 10 (subsets vs subsystems threshold).** $W$-conjugacy of
ordered subset tuples is GI-complete already at $k=1$, in $A_n$ and
in $D_n$. Hence the subsystem restriction is exactly what buys the
$k=1$ polynomial case: thresholds are $k=1$ poly / $k=2$ GI-complete
for subsystems, $k=1$ GI-complete for subsets.

*Proof.* $A_n$: subset $S_G=\{\pm(e_i-e_j):ij\in E(G)\}\subset A_{n-1}$
for a graph $G$ on $[n]$; $S_n$-conjugacy is graph isomorphism
directly (pad/check $|V|,|E|$ as in Theorem 2). $D_n$: same
$S_G\subset D_n$ ($n\ge4$ after padding with triangles as before).
A signed permutation mapping $S_G$ to $S_H$ sends each difference
root $e_i-e_j$, $ij\in E(G)$, to a root supported on
$\{\pi i,\pi j\}$ lying in $S_H$, so $\pi i\,\pi j\in E(H)$ (and
$F$ does not separate $i,j$); with $|E(G)|=|E(H)|$ this gives
$\pi$ a graph isomorphism. Converse: graph isomorphism as
permutation with no flips. Membership in GI by Gram graph
(M024 Lemma 3.1). $\square$

| Problem | $k=1$ subsystems | $k=2$ subsystems | $k=1$ subsets | fixed rank, any $k$ | fixed $k$, block $\le b$ |
|---|---|---|---|---|---|
| Conjugacy / complete invariant | **P** (Thm 1) | **GI-complete** (Thm 2) | **GI-complete** (Thm 10) | **P**, linear in $k$ (Thm 3) | **P** (Thm 8, cited Luks) |
| Split decision / label | **P** (Cor 1.3) | open, quasipoly (M024) | open, quasipoly (M024) | **P** (Thm 3) | **P** (Thm 8) |
| Fixed-degree algebraic signature complete? | — | No: degree $\Omega(r)$ (Thms 4–6) | No (same) | degree $\le$ const in $r$, poly in $k$ | — |

## 6. Proved vs checked vs cited vs open

**Proved here.** Theorem 1 + Corollary 1.3 ($k=1$ canonical form and
split decision, elementary block decomposition for $D_n$, no heavy
subsystem classification needed; Dynkin type insufficient);
Theorem 2 ($k=2$ GI-completeness in $A_n$ and $D_n$ via pair of
partitions = incidence bipartite graph; sharp threshold $1$ vs $2$,
improving M024 $k=3$); Theorem 3 (fixed rank near-linear in $k$,
explicit $E_8$ constant, $\Omega(k)$/$\Omega(Mk)$ bit lower bounds);
Theorem 4 (trace-word degree $\Omega(r)$ lower bound, cycle family,
sharp); Theorem 5(b) ($\Omega(r)$-bit counting bound at $k=2$);
Theorem 6 (anti-invariant polynomial degree $\ge m$, hafnian
classification at degree $m$, complete-product tradeoff, coordinate
degree $\ge2m$); Theorem 7 (polynomial split domains $k\le1$, fixed
rank); Theorem 8 modulo cited Luks (bounded block size polynomial,
doubled-coordinate encoding); Theorem 9 (balanced two-half
swap-parity obstruction, generalizing M024 Lemma 7, non-involutive
swaps included); Theorem 10 (subset $k=1$ GI-completeness).

**Checked** (`verify_theory.py`, exact arithmetic, 13 checks):
all closed subsystems of $A_4$ (52 subsystems, 7 orbits) and $D_4$
(72 subsystems, 11 orbits) enumerated by root pairs and closedness
$\Psi=\Phi\cap\mathrm{span}(\Psi)$ — invariant partition equals
$W$-orbit partition in both; Dynkin-type counterexamples in $D_4$;
$D_6$ split-type parity ($A_5,A_3+A_1,A_1^3$ $a\ne b$; unused/odd
blocks fused); $k=2$ pair-partition encoding brute-force conjugacy
$=$ graph isomorphism in $A$ and $D$ on test graphs including
isolated vertices; subset $k=1$ $D_4$ encoding brute force;
$|W(E_6/E_7/E_8)|$ from degrees; trace cycle identity
$\mathrm{tr}((PQ)^j)$ equal for $j<L$, different at $j=L$,
$L=3,4,5$, with closed-walk formula for $1\le j<L$; monomial
odd-component property for degree $<m$, $m=2,3,4$; hafnian
anti-invariance/permutation invariance and complete-product
anti-invariance on random integer matrices; coordinate monomial
parity forcing degree $\ge2m$; balanced two-half obstruction
construction on 200 random instances (involutive swap + quotient
half-preserving, same parity); counting bound
$\log_2(\text{orbits})>r/2$ at $m=10,20,40$. Finite-domain
certificates for the identities used, not universality.

**Cited (prior art, used as black boxes).** Babai quasipolynomial
canonization and Gram-graph encoding (via M024); Cai–Fürer–Immerman
WL-dimension lower bound + Grohe monotonicity under interpretations
(Theorem 5(a)); Luks bounded-degree automorphism generators /
canonization (Theorem 8); Mathon automorphism generators
GI-equivalence vs automorphism decision status (§5); Valiant hafnian
#P-hardness (remark); Weyl group orders / degrees for $E$ types;
M022 $J_\Phi$, M023 fiber label and detector falsification, M024
quasipolynomial restoration, split-family classification,
hafnian moment vanishing. Subsystem standard forms
(Borel–de Siebenthal/Dynkin) are *not* needed for Theorem 1
(Lemma 1.2 is elementary) but are the classical context.

**Open.** (1) Polynomial-time split decision / chirality label for
$k=2$ subsystems in $D_{2m}$ (and general $k$, subset tuples):
quasipolynomial upper bound, no GI-hardness known here, Theorem 9
blocks balanced two-half reductions. (2) Joint detector completeness
$\mathrm{Det}_{\mathrm{all}}$ (M024), exponential size regardless.
(3) Restricted subsystem classes where the $k=2$ threshold might move:
irreducible subsystems, fixed subsystem types, blocks of size $\ge2$
with maximal rank — not settled here. (4) Polynomial evaluation of
hafnian coefficients for subsystem $B_c$, or #P-hardness in that
class. (5) Practical $E_8$ canonization constants (Theorem 3 is a
complexity bound). No polynomial complete invariant for $k\ge2$
unrestricted subsystems is claimed; by Theorem 2 that would settle
GI$\in$P.

## References

Bourbaki, *Lie Groups and Lie Algebras*, Ch. IV–VI. Humphreys,
*Reflection Groups and Coxeter Groups*. Borel–de Siebenthal (1949);
Dynkin, subsystem classification. Babai, "Graph isomorphism in
quasipolynomial time" (2016). Luks, "Isomorphism of graphs of bounded
valence can be tested in polynomial time" (1982). Cai–Fürer–Immerman
(1992); Grohe, Weisfeiler–Leman dimension. Mathon (1979), graph
automorphism generators. Valiant (1979), hafnian/permanent
#P-hardness. Programme: M022 THEORY022 ($J_\Phi$); M023 THEORY023
(fiber label, detector falsification); M024 THEORY024
(quasipolynomial restoration, $k=3$ GI-completeness, split families,
hafnian characterization, swap-parity obstruction for signed-Levi
roles). E8 Structural Atlas 1.0, DOI 10.5281/zenodo.25718183.
Ledger 84.
