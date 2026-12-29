# Mission 024, theory arm — Efficient chirality restoration: what is
# provably cheap, what is GI-hard, and what remains open

Crew 6094, 2026-12-28. Theory arm only.

**Status labels.** **Theorem/Lemma/Corollary** = proved here from the
stated hypotheses, citing standard facts and programme results where
named. **Certificate** = finite exact computation in the stated domain
(`verify_theory.py`, exact integer/rational arithmetic, reconstructing
the identities below rather than matching stored output); evidence
inside that domain, never universality. **Open** = not proved and not
disproved here. Machinery is classical (diagram automorphisms,
subsystem classification, graph isomorphism / Babai quasipolynomial
canonization, Weisfeiler–Leman, Fourier analysis on the sign cube);
novelty is conditional on the assembly. No first/only claim and no
physics claim is made. Ledger stays 84; Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183.

**Prior programme state used (not reproved).** M021: Hist complete on
partition families under its frozen hypotheses. M022: $J_\Phi$ (multiset
over $w\in W$ of encodings against $w\Delta$) is a complete
$W$-invariant for arbitrary ordered subset/subsystem tuples in every
irreducible simply-laced type, with no efficiency claim; DetectorFrame
over one split family is complete in $D_{2m}$, $m\ge3$, and over two
families in $D_4$. M023: the exact chirality loss is the fiber
$f_X=[\mathrm{Out}(\Phi):P_X]$, $P_X$ the projection of
$\mathrm{Stab}_{\mathrm{Aut}(\Phi)}(X)$; the minimal supplement beyond
a complete $\mathrm{Aut}$-invariant has exactly $f_X$ values (one bit
iff split $\mathbb Z/2$ case; up to $6$ values in $D_4$; zero bits for
$A_1,E_7,E_8$ and for subsystem tuples in $A_n$ ($n\ge2$), $D_n$ odd,
$E_6$); and the single-family size detector $\mathrm{Det}_a$ over the
$A_{2m-1,a}$ probes is **falsified** as a complete supplement by
chirality-zero split pairs in $D_6$ and $D_8$ at $k=8$ with repeated
outer-invariant role types ($\mathrm{Det}_a(S)=\mathrm{Det}_b(S)$
exactly, $S$ not $W$-conjugate to $\tau S$, Hist/Step2/Triple/labels
equal: $J^*$ collisions). A second split-probe detector separated
every pair in the M023 data (8,968/8,968 exhaustive $D_6+D_8$ pairs and
both counterexamples); its completeness was left open, as were
polynomial-size complete invariants and efficient canonization.

**Question.** Can minimal chirality restoration — the fiber label
$f_X=[\mathrm{Out}:P_X]$, one bit in split $\mathbb Z/2$ cases, $3/6$
values in $D_4$ — be encoded or computed without $|W|$ enumeration?
Four angles are evaluated rigorously: (1) determinant/sign of an
intertwiner; (2) second-probe and joint split-probe detectors;
(3) polynomial-size complete invariants, counting, and GI-hardness;
(4) scoped efficient restoration (diagonal roles, bounded
individualization depth, certified outer automorphisms).

**Headline answers.**

- **Determinant/sign: provably insufficient** (Theorem 2). In
  $D_{2m}$ the characters of $\mathrm{Aut}(\Phi)$ are exactly
  $1$, $\mathrm{sgn}(\text{permutation})$, outer parity, and their
  product $=\det$. Only outer parity separates the cosets, and reading
  it off an intertwiner is the original problem. A split example and a
  fused example attain exactly the same determinant and sign values on
  their intertwiners.
- **Without $|W|$ enumeration: yes, quasipolynomially** (Theorem 3).
  Chirality decision is the outer-automorphism (coset) problem for the
  colored Gram graph of $S$; Babai canonization computes its
  automorphism group generators in quasipolynomial time in the input
  size, and the parity of the generators decides split vs. fused.
  $|W|=\exp(\Theta(r\log r))$ enumeration is therefore not intrinsic.
  Polynomial time is **open**, and is not implied by anything here.
- **Polynomial-size complete invariant: exists trivially, efficiently
  computable iff GI is easy** (Theorems 5–6). A lexicographically least
  orbit representative has input size; counting gives only a polynomial
  lower bound on bits ($\Omega(r^2)$ for subset tuples, matching input
  size), so counting never obstructs polynomial size. But
  $W$-conjugacy of ordered subsystem tuples with $k=3$ in $A_n$ is
  **GI-complete** (Levi partition encoding), so a polynomial-time
  computable complete invariant for subsystem tuples would put GI in P.
  The chirality bit alone is weaker: a polynomial-time detector label
  would put split decision in P, but GI-hardness of split decision is
  **open**, and the standard pair-encoding reduction provably fails for
  two-half sign encodings (Lemma 7, swap-parity obstruction).
- **Second/joint probe detector: classified, characterized, still
  open** (Theorems 8–9). Split subsystem probe families in $D_{2m}$
  are exactly the signed Levi partitions into even blocks
  ($D_6$: $A_5$, $A_3+A_1$, $A_1^3$; $D_8$: $A_7$, $A_5+A_1$, $A_3+A_3$,
  $A_3+A_1+A_1$, $A_1^4$); there is no $D_{2m-1}+A_1$ closed-subsystem
  probe family. For each such family, chirality-zero is equivalent to
  the vanishing of explicit parity-Fourier / hafnian matching
  coefficients of the color data. Joint completeness over all split
  families is equivalent to those coefficients vanishing only for fused
  $S$; this is **open** — neither proved nor counterexampled here.
  $\mathrm{Det}$ over all families is in any case exponential-size in
  rank, so even if complete it is not an efficient restoration.
- **Scoped efficiency is real** (Theorem 10): diagonal roles,
  nonzero hafnian coefficient, bounded individualization depth after
  refinement (in particular discrete refinement, which certifies
  maximal splitting), and explicitly certified outer automorphisms
  (single sign flip, block flips) all decide chirality in polynomial
  time in their domains. Fixed-dimensional Weisfeiler–Leman type
  invariants, by contrast, are incomplete in general (CFI obstruction
  transported through the Levi encoding).

## 1. Setup, encoding, and what "efficient" means

Fix an irreducible simply-laced $\Phi$ of rank $r$:
$A_r\ (r\ge1)$, $D_r\ (r\ge4)$, $E_6,E_7,E_8$, roots normalized
$(\rho,\rho)=2$. $W=W(\Phi)$, $G=\mathrm{Aut}(\Phi)$,
$Q=\mathrm{Out}(\Phi)=G/W$ as in M023 Theorem 1 ($1$ for $A_1,E_7,E_8$;
$\mathbb Z/2$ for $A_r$, $r\ge2$, $D_r$, $r\ge5$, $E_6$; $S_3$ for $D_4$).
A configuration $S=(\Phi_1,\dots,\Phi_k)$ is an ordered tuple of closed
subsystems, or of arbitrary subsets where stated; color
$c(\rho)\in\{0,1\}^k$ is the membership pattern. $\tau$ denotes a fixed
representative of a nontrivial outer coset where one exists (odd sign
flip $e_r\mapsto-e_r$ in $D_r$; $-w_0$ in $A_r$, $D_r$ odd, $E_6$).

**Input encoding.** $S$ is given by $k$ bitmasks over $\Phi$, input
size $N=k|\Phi|$ bits, $|\Phi|=\Theta(r^2)$ in the $A_r,D_r$ families
($E$ types have bounded rank and are asymptotically trivial; all
complexity statements are about the families $A_r,D_r$ with $r\to\infty$,
$k$ part of the input unless fixed). "Efficient" means polynomial in
$N$; "without $|W|$ enumeration" means subexponential in
$\log|W|=\Theta(r\log r)$ is already a separation, and quasipolynomial
in $N$ is $\exp(O(\log^4 r))$ at fixed $k$, vastly below $|W|$.

Three different objects must not be conflated:

1. a **complete invariant** $I(S)$, $I(S)=I(S')\iff S'\in W\cdot S$;
2. a **chirality label** $\lambda(S)$, $W$-invariant, with
   $\lambda(S)\ne\lambda(\tau S)$ whenever $S$ is split
   ($f_S=2$ in $\mathbb Z/2$ cases; the $D_4$ analogue has up to $6$
   values), i.e. a structured realization of M023's minimal supplement;
3. the **split decision** problem: given $S$, decide whether
   $\tau S\in W\cdot S$, equivalently whether
   $\mathrm{Stab}_G(S)$ meets the outer coset $\tau W$
   (M023 Theorem 2: $f_S=1\iff P_S=Q$).

A polynomial-time $\lambda$ gives polynomial-time split decision
(compare $\lambda(S),\lambda(\tau S)$). The converse is not formal:
a decision oracle does not by itself produce a label consistent across
all $W$-orbits. A polynomial-time complete invariant gives both.
$J_\Phi$ is a complete invariant of size $\Theta(|W|\cdot|\Phi|(k+r))$
naively; $\mathrm{Det}_a$ in $D_{2m}$ has $2^{2m-2}$ probe entries.
Neither size is intrinsic, as §4 shows.

## 2. Angle 1: determinant/sign of an intertwiner cannot work

Given $S$ and $\tau S$, an **intertwiner** is $g\in G$ with
$gS=\tau S$; $\tau$ itself is one. The set of intertwiners is the coset
$\tau\,\mathrm{Stab}_G(S)$. Split vs. fused is the question whether
this coset meets $W$, i.e. whether some intertwiner has outer parity
$0$. The proposal is to read the answer off $\det g$ or a sign of $g$
for an intertwiner produced somehow without canonization.

**Theorem 2 (character obstruction).** Let $\Phi=D_{2m}$, $m\ge2$, so
$G$ is the full signed permutation group $B_{2m}$ (permutations of
$2m$ coordinates with arbitrary sign flips), $W$ the even-flip subgroup,
outer parity $=$ flip parity. Then:

1. The abelianization of $G$ is $(\mathbb Z/2)^2$, generated by
   $\mathrm{sgn}(\pi)$ (permutation sign) and outer parity
   $\mathrm{par}(g)=(-1)^{\#\text{flips}}$. The determinant is the
   product character $\det=\mathrm{sgn}\cdot\mathrm{par}$. Hence the
   only characters $G\to\{\pm1\}$ are $1,\mathrm{sgn},\mathrm{par},
   \det$, and $\det$ and $\mathrm{sgn}$ are each independent of the
   outer coset: both values occur in $W$ and in $\tau W$
   (identity, a transposition, $\tau$, $\tau\cdot$transposition).
2. There are a split $S$ and a fused $S'$ whose intertwiner cosets
   attain exactly the same determinant values and the same sign
   values, namely $\{\pm1\}$ in both cases: $S=(\Xi_a)$, a single
   $A_{2m-1,a}$ subsystem (split, $f_S=2$, diagonal case of M023), and
   $S'=(\emptyset)$ (fused). Indeed $\mathrm{Stab}_G(S)$ contains the
   reflection $s_{e_1-e_2}\in W$ (determinant $-1$, odd permutation)
   and the identity, so $\det$ and $\mathrm{sgn}$ on
   $\tau\,\mathrm{Stab}_G(S)$ attain both values; for $S'$ the
   intertwiner coset is all of $G$.
3. Consequently no function of $\det g$, $\mathrm{sgn}\,g$, or the set
   of values they attain on intertwiners, together with
   $G$-invariant data that does not already determine the fiber,
   decides split vs. fused. The unique character that decides is
   $\mathrm{par}$ itself: $\mathrm{par}$ attains $\{1\}$ on
   intertwiners iff $S$ is split and $\{0,1\}$ iff fused — which is
   the definition of the problem, not a shortcut.

*Proof.* (1) $B_{2m}=(\mathbb Z/2)^{2m}\rtimes S_{2m}$; abelianizing,
$S_{2m}$ contributes $\mathrm{sgn}$ ($2m\ge2$) and the flip group
contributes the coinvariants of $(\mathbb Z/2)^{2m}$ under permutation,
which is $\mathbb Z/2$ via flip parity. $\det$ of a signed permutation
is $\mathrm{sgn}(\pi)(-1)^{\#\text{flips}}$. The four named elements
realize all (coset, $\det$) and (coset, $\mathrm{sgn}$) combinations.
(2) $\Xi_a$ is preserved by reflections in its own roots, which lie in
$W$ and have determinant $-1$; $s_{e_1-e_2}$ is the transposition
$(1\,2)$ with no flips. Hence $\tau$ and $\tau s_{e_1-e_2}$ are
intertwiners of opposite determinant and opposite permutation sign,
while no intertwiner lies in $W$ because $\mathcal F_a,\mathcal F_b$
are distinct $W$-orbits (M023). For $S'=(\emptyset)$ every $g$ is an
intertwiner. (3) is immediate from (1)–(2): a decision rule seeing
only those values sees identical data in a split and a fused case.
$\square$

**Remarks.** (i) The same mixing occurs in the other $\mathbb Z/2$
types. In $A_r$, $r\ge2$, $G=W\times\{\pm1\}$ ($-1$ central,
$-1\notin W$, $\tau=-w_0$), characters are $\mathrm{sgn}$ of
$S_{r+1}$ and the central sign $=$ outer parity, and
$\det=\mathrm{sgn}\cdot\mathrm{par}^{\,r}$: for even $r$ determinant
carries no outer information at all, for odd $r$ it mixes the two.
In $E_6$ likewise $\det$ is a product of permutation-type sign data
with parity. In $D_4$ the only character is the sign of the $S_3$
outer action composed with inner sign data, and M023 already showed
one bit cannot separate fibers of size $3$ and $6$. (ii) An algorithm
that *finds* an intertwiner $g$ with $\mathrm{par}(g)=0$ certifies
fused; finding one with $\mathrm{par}(g)=1$ certifies nothing, since
$\tau$ is always such. Determinant/sign do not upgrade the second
outcome. (iii) What would work is an intertwiner in a subgroup where
parity is determined by determinant, e.g. intertwiners constrained to
a fixed chamber type — but producing such an intertwiner is
canonization (§3), at which point parity is read off directly.

## 3. Upper bound: quasipolynomial chirality decision and canonization

**Lemma 3.1 (colored Gram graph).** Let $\Gamma(S)$ be the complete
graph on vertex set $\Phi$ with edge label
$(\rho,\sigma)\in\{-2,-1,0,1,2\}$ and vertex color $c(\rho)$.
Then $\mathrm{Aut}(\Gamma(S))=\mathrm{Stab}_G(S)$ as permutation
groups on $\Phi$, and $S,S'$ are $G$-conjugate iff
$\Gamma(S)\cong\Gamma(S')$ as colored graphs. Moreover the outer
parity (in $D_{2m}$: flip parity; in general the class in
$Q=G/W$) of an element of $\mathrm{Stab}_G(S)$ is computable in
polynomial time from its permutation of $\Phi$.

*Proof.* $G$ acts on $\Phi$ preserving inner products and colors of
$S$ iff it stabilizes $S$. Conversely a permutation of $\Phi$
preserving all inner products extends to a linear map: choose a basis
of roots $\rho_1,\dots,\rho_r$; their images have the same Gram matrix,
so the linear map sending $\rho_i$ to its image is orthogonal, and it
sends every root $\rho$ to the unique root with the same inner
products against the basis images, i.e. to its permuted image; hence
it lies in $G$, and color preservation says it stabilizes $S$.
For parity: $g\Delta$ is an ordered simple basis for the fixed ordered
simple basis $\Delta$; the unique $w\in W$ with $w\Delta=g\Delta$ as
sets is found by standard chamber algorithms polynomial in $r,|\Phi|$
(in classical coordinates: sort signed permutation data; in general:
reflection descent on the positive system $g\Phi^+$), and
$w^{-1}g$ permutes $\Delta$, giving the class in
$Q\cong\Gamma_\Delta$ (M023 Theorem 1). $\square$

**Theorem 3 (quasipolynomial restoration).** Split decision, the
fiber label $f_X$ together with the position of $[S]_W$ in its fiber
relative to a fixed coherent choice (e.g. the $W$-orbit of ordered
bases behind $J_\Phi$), and a complete $W$-invariant of polynomial
size (canonical representative), are all computable in
quasipolynomial time in the input size $N=k|\Phi|$, uniformly for
irreducible simply-laced $\Phi$. In particular none of them requires
$|W|$ enumeration: at fixed $k$ the running time is
$\exp(O(\log^4 r))$ against $|W|=\exp(\Theta(r\log r))$.

*Proof.* By Lemma 3.1, $\mathrm{Stab}_G(S)$ is the automorphism group
of the colored graph $\Gamma(S)$ on $|\Phi|$ vertices with colors from
the input. Babai's graph isomorphism algorithm computes a canonical
form and automorphism group generators for colored graphs in
quasipolynomial time in the input size. Given generators of
$\mathrm{Stab}_G(S)$, compute each generator's class in $Q$
(Lemma 3.1, polynomial): $S$ is fused iff some generator has nontrivial
class in the relevant outer coset direction — precisely, the subgroup
$P_S\le Q$ generated by the classes is the projection of the
stabilizer, $f_S=[Q:P_S]$, and split/fused and the $D_4$ fiber size
are read off. (If all generators lie in $W$ then
$\mathrm{Stab}_G(S)\le W$; if some generator is outer, the stabilizer
meets that coset.) For the label and complete invariant, use the coset form of the
same algorithm. Babai canonization gives a canonical representative
$S_0$ of the $G$-orbit of $S$ and an isomorphism $g$ with $gS=S_0$
(Lemma 3.1). The outer class of $g$ modulo $P_S$ is independent of
choices: replacing $S$ by $wS$, $w\in W$, replaces $g$ by $gw^{-1}$,
same class; replacing $g$ by $hg$ with $h\in\mathrm{Stab}_G(S_0)$
multiplies the class by an element of $P_{S_0}$, the conjugate of
$P_S$ in $Q$. Hence the class of $g$ in the fiber
$Q/P_S$ (a coset in the $\mathbb Z/2$ cases; the corresponding point
of the $Q$-set fiber in $D_4$) is a well-defined label, it changes by
the $Q$-action when $S$ is replaced by $\tau S$, and it separates
the points of the fiber. The pair (canonical $G$-orbit representative
$S_0$, fiber label) is therefore a complete $W$-invariant of size
$O(N)$, computed quasipolynomially — the same information $J_\Phi$
carries, obtained by canonization rather than by enumerating $W$.
Equivalently, $W$-conjugacy of $S,S'$ is decided by computing one
isomorphism $g_0:\Gamma(S)\to\Gamma(S')$ if it exists and checking
whether the coset of outer classes $\mathrm{class}(g_0)P_S$ contains
the identity. All steps are quasipolynomial in $N$. $\square$

**Individualization depth.** $J_\Phi$ and Frame$_{\mathrm{all}}$ are
individualization–refinement (IR) with depth $r$ and branching $|W|$
resp. $\le|\Phi|^r$ (M022). Theorem 3 replaces that branching by
Babai–Luks group-theoretic recursion. The depth cannot in general be
reduced to a constant for pure IR/WL methods: by the Levi encoding of
§4, $d$-dimensional Weisfeiler–Leman on $\Gamma(S)$ for subsystem
tuples in $A_n$ captures $d$-WL on incidence graphs of general graphs,
and CFI graphs have WL dimension $\Omega(n)$ (Grohe), so no invariant
factoring through fixed-dimensional WL — in particular no fixed finite
package of Hist/Step2/Triple-type layers at fixed $k$ — is complete in
general. This obstructs WL-type polynomial invariants, not polynomial
invariants in general, and not the quasipolynomial canonization above.
Whether split decision or canonization for these configurations is in
P is **open**; §4 shows canonization in P would imply GI in P, while
split decision might a priori be easier.

## 4. Angle 3: polynomial-size invariants, counting, GI-hardness

**Theorem 4 (counting does not obstruct polynomial size).** A complete
$W$-invariant of polynomial size exists for every configuration class:
the lexicographically least bitmask tuple in the $W$-orbit of $S$ has
size $N=k|\Phi|$. Counting gives a matching-order lower bound and
nothing stronger: for subset tuples with $k=1$ in $A_r$ there are at
least $2^{r(r+1)}/(r+1)!$ orbits, so some complete invariant values
need $\Omega(r^2)$ bits — the input size order, not superpolynomial.
Hence there is no counting obstruction to polynomial-size complete
invariants; the entire difficulty is computational.

*Proof.* Orbit count $\le$ configuration count $=2^{N}$ gives the
canonical representative size; for $k=1$ subsets of $A_r$,
$|\Phi|=r(r+1)$ and $|W|=(r+1)!$, so orbits
$\ge2^{r(r+1)}/(r+1)!$ and
$\log_2$ of that is $r(r+1)-\Theta(r\log r)=\Omega(r^2)$. $\square$

**Theorem 5 (general conjugacy is GI-complete; polynomial complete
invariant $\Rightarrow$ GI $\in$ P).** Deciding $W$-conjugacy of
ordered subsystem tuples with $k=3$ in $A_n$ ($n$ part of the input)
is GI-complete. Consequently, if a complete $W$-invariant for
subsystem tuples (already at $k=3$, type $A_n$) were computable in
polynomial time, then graph isomorphism would be in P. The same holds
for subset tuples a fortiori.

*Proof.* Membership in GI is Lemma 3.1 (colored Gram graph
isomorphism; $W$-conjugacy in $A_n$ is $S_{n+1}$-conjugacy, and the
Gram encoding is polynomial). For hardness, encode a graph $G$ as a
triple of Levi subsystems. Padding first: check $|V|,|E|$ and the number of isolated vertices
agree for the two graphs, else they are non-isomorphic; delete
isolated vertices (the empty remaining graph is a trivial instance).
Adding the same number of disjoint triangles to both graphs preserves
isomorphism; choose that number from the common parameters
$n_v=|V|$, $m_e=|E|$ and $\max(\Delta(G),\Delta(H))$ so that after
padding minimum degree is $\ge1$, $n_v,m_e\ge7$, and
$m_e>\Delta+1$ for both graphs, where $\Delta$ is maximum degree. Let the element set be
$\mathcal E=V\sqcup E\sqcup I$, $I=\{(v,e):v\in e\}$ incidences,
$N=|\mathcal E|=n_v+3m_e$, coordinates of $A_{N-1}$ indexed by
$\mathcal E$, $W=S_N$. Three partitions of $\mathcal E$:

- $P_V$: blocks $B_v=\{v\}\cup\{(v,e):e\ni v\}$ for $v\in V$, and one
  block $E$;
- $P_E$: blocks $B_e=\{e\}\cup\{(v,e),(u,e)\}$ for $e=uv\in E$, and
  one block $V$;
- $P_T$: blocks $V$, $E$, $I$.

All blocks have size $\ge2$ ($|B_v|=\deg v+1\ge2$, $|E|=m_e\ge7$,
$|B_e|=3$, $|V|=n_v\ge7$, $|I|=2m_e$). For a partition $P$ let
$\Psi_P=\{\pm(e_i-e_j):i,j\text{ in a common block}\}$, the Levi
subsystem; it is closed, since its span is the vectors with coordinate
sum $0$ on each block, and a root $\pm(e_i\pm e_j)$ lies in that span
iff $i,j$ share a block and the signs are opposite. Set
$S_G=(\Psi_{P_V},\Psi_{P_E},\Psi_{P_T})$, computable in polynomial time
from $G$ (mask size $3|\Phi(A_{N-1})|=O(N^2)$).

$\Psi_P$ determines $P$: its irreducible components are exactly the
block subsystems $A_{s-1}$ on blocks of size $s\ge2$, and the
coordinate support of a component is its block. Hence a permutation
conjugating $S_G$ to $S_H$ maps the partition triple of $G$ to that of
$H$, and conversely. It remains that the partition triple determines
$G$ up to isomorphism. Element types are recovered from block sizes:
an element $x$ has $(|P_V\text{-block}|,|P_E\text{-block}|)$ equal to
$(\deg v+1,n_v)$ if $x=v\in V$, $(m_e,3)$ if $x=e\in E$, and
$(\deg v+1,3)$ if $x=(v,e)\in I$. By the padding,
$\deg v+1<m_e$ and $n_v\ne3$, so the three types are distinguished
($V$ vs $I$ by second coordinate, $E$ vs $I$ by first, $V$ vs $E$ by
either). Then incidence is recovered: $(v,e)\in I$ lies in the
$P_V$-block $B_v$ and the $P_E$-block $B_e$, so the bipartite
incidence, hence $G$, is determined. A graph isomorphism conversely
induces an element permutation mapping partition triples. Therefore
$S_G$ is $W$-conjugate to $S_H$ iff $G\cong H$.

If $I$ were a polynomial-time computable complete invariant, deciding
$I(S_G)=I(S_H)$ would decide GI in polynomial time. $\square$

**Corollary 6.** $J_\Phi$'s exponential size is not optimal
(Theorem 4: polynomial size exists; Theorem 3: quasipolynomial-time
computable), and polynomial-time computability of any complete
invariant is exactly as hard as GI at least in the forward direction
above. (The converse — GI in P gives polynomial canonization — is the
standard canonization/GI equivalence for colored graphs via
individualization with a GI oracle; it is cited, not reproved, and is
not needed for the obstruction.)

**The chirality bit is weaker, and its hardness is open.** A
polynomial-time chirality label $\lambda$ would put split decision in
P (§1), but Theorem 5 does not imply split decision is GI-hard: in
$A_n$ subsystem tuples never split, and the encoding above is about
conjugacy $S_G\sim S_H$ for two independent configurations, not about
$S\sim\tau S$. The standard reduction of GI to an automorphism problem
(Mathon: nontrivial automorphism, via disjoint union $G\sqcup H$ with
gadgets forcing a component swap) does not transport naively, for a
parity reason that is itself a theorem in the natural encoding class:

**Lemma 7 (swap-parity obstruction).** Consider encodings of a pair
$(G,H)$ as a subsystem tuple $S_{G,H}$ in $D_{2m}$ built from two
coordinate halves $X,Y$ of equal size, $G$ encoded on $X$ and $H$ on
$Y$ by signed Levi partition roles (partitions $P_r^X,P_r^Y$ with all
blocks of size $\ge2$, sign patterns $\varepsilon_r$ per role), with
any sign-pattern asymmetry between the halves. If every
half-preserving automorphism of $S_{G,H}$ is even (flip parity $0$),
then every half-swapping automorphism, if one exists, is also even.
Hence outer automorphism existence in such an encoding cannot be
equivalent to $G\cong H$: the swap that Mathon's reduction needs is
forced into $W$.

*Proof.* A signed permutation automorphism is $(\pi,F)$, $\pi$ a
coordinate permutation, $F$ the flip set; outer means $|F|$ odd.
Let $(\pi,F)$ swap the halves, $\varphi=\pi|_X:X\to Y$. Since blocks
have size $\ge2$, each role subsystem determines its block partition
(component supports), so $\pi(P_r^X)=P_r^Y$ for every role $r$.
Write $E_r^X,E_r^Y$ for the minus-sign sets of $\varepsilon_r$ on the
halves and $F_X,F_Y$ for the flip sets. The automorphism condition
for role $r$ is
$$F_X\triangle E_r^X=\varphi^{-1}(E_r^Y)\triangle T_r^X,
\qquad F_Y\triangle E_r^Y=\varphi(E_r^X)\triangle T_r^Y,$$
where $T_r^X$ is a union of $P_r^X$-blocks and $T_r^Y$ a union of
$P_r^Y$-blocks (sign pattern preserved up to block toggles). Set
$D=F_X\triangle\varphi^{-1}(F_Y)\subseteq X$. Substituting the two
equations, the sign-pattern terms cancel in pairs:
$D=T_r^X\triangle\varphi^{-1}(T_r^Y)$ for every $r$. Hence $D$ is a
union of $P_r^X$-blocks for every role $r$ simultaneously. Therefore
the flip-only map with flip set $D$ on $X$ and $\emptyset$ on $Y$
normalizes every role (each sign pattern changes by a union of its
blocks), i.e. it is a half-preserving automorphism, so $|D|$ is even
by hypothesis. But $|D|\equiv|F_X|+|F_Y|=|F|\pmod2$. Hence $|F|$ is
even. $\square$

Lemma 7 is an obstruction to a class of reductions, not a proof that
split decision is easy. **Open:** is split decision for subsystem
tuples in $D_{2m}$ (equivalently, existence of an outer automorphism
of a colored root configuration) polynomial-time, GI-hard, or
intermediate? It is in quasipolynomial time (Theorem 3). The same
question for subset tuples in $A_r,D_r,E_6$ is open in the same sense.
Note the asymmetry this creates: complete invariant computation is
GI-hard (Theorem 5), while the one-bit restoration beyond a complete
$\mathrm{Aut}$-invariant might still be polynomial — M023's minimality
is about label cardinality, and nothing here or there bounds the
computation of the bit below quasipolynomial or above polynomial.

## 5. Angle 2: second-probe and joint split-probe detectors

### 5.1 Classification of split probe families

Recall a split probe family is a $W$-orbit $\mathcal F_a$ of closed
subsystems with $\tau\mathcal F_a=\mathcal F_b\ne\mathcal F_a$ in
$D_{2m}$ (the only type with split subsystem families, M018/M023).
M023's second probe was $A_3+A_1$ in $D_6$ and $A_5+A_1$ in $D_8$.
The task asks about $D_{2m-1}+A_1$ and other families; the complete
list is as follows.

**Theorem 8 (split families classified).** Up to $W$-conjugacy, the
split subsystem orbits in $D_{2m}$ are exactly the signed Levi
subsystems
$$\Xi_{P,\varepsilon}=\{\pm(\varepsilon_i e_i-\varepsilon_j e_j):
i,j\text{ in a common block of }P\},$$
where $P$ is a partition of the $2m$ coordinates into even-sized
blocks and $\varepsilon\in\{\pm1\}^{2m}$, with $W$-orbit determined by
the block-size multiset of $P$ and the parity
$\prod_i\varepsilon_i$ (the $a$/$b$ label; $\varepsilon$ is defined up
to toggling each block, which preserves parity since blocks are even).
Components are $A_{s-1}$ for blocks of size $s$, i.e. all components
are $A_{\text{odd}}$. In particular:

- $D_6$: $A_5$ ($16+16$ probes), $A_3+A_1$ ($120+120$), $A_1^3$
  ($60+60$);
- $D_8$: $A_7$, $A_5+A_1$, $A_3+A_3$, $A_3+A_1+A_1$, $A_1^4$;
- there is **no** $D_{2m-1}+A_1$ closed-subsystem family: an $A_1$
  component root $\alpha$ has orthogonal complement in $\Phi$ of type
  $A_1+D_{2m-2}$ (for $\alpha=e_1+e_2$: roots $\pm(e_1-e_2)$ and
  $\pm e_i\pm e_j$, $i,j\ge3$), never $D_{2m-1}$, so no closed
  subsystem has components $D_{2m-1}+A_1$. A $D_{2m-1}$ coordinate
  subsystem alone is fused (flip the unused coordinate).

*Proof.* Use the standard form for subsystems of $D_n$
(Borel–de Siebenthal / Dynkin classification, cited as prior art):
up to $W$-conjugacy a closed subsystem is determined by a partition
of a subset of coordinates into blocks, each block carrying either a
coordinate $D$-block (all roots $\pm e_i\pm e_j$ in the block,
including $D_2=A_1+A_1$, $D_3=A_3$) or a signed Levi $A$-block
(roots $\pm(\varepsilon_i e_i-\varepsilon_j e_j)$ in the block), blocks
disjoint. The orbit is split iff the normalizer in $G$ contains no
odd-flip element (M023 Theorem 7 criterion: $\tau\Xi$ is
$W$-conjugate to $\Xi$ iff some outer element normalizes $\Xi$).
Case analysis on the standard form: if some coordinate is unused,
flipping it fixes $\Xi$ and is odd. If some block is a $D$-block of
size $\ge2$, flipping one coordinate in it normalizes the block
(it permutes its roots) and fixes other blocks: odd normalizer. If
some $A$-block has odd size $s$, flipping all $s$ coordinates of the
block sends $\varepsilon$ to its block-toggle, hence normalizes
$\Xi$, and is odd. Conversely, if all coordinates are used and every
block is an $A$-block of even size, any normalizing signed
permutation $(\pi,F)$ must permute blocks of equal size and, within
each block, satisfy $\varepsilon\triangle F=\varepsilon\circ\pi^{-1}$
up to block toggle; $|F|$ restricted to a block has parity
$|\varepsilon\triangle(\varepsilon\circ\pi^{-1})|$ or its complement
in the block, both even (the two patterns have the same number of
minus signs, and the block is even), so $|F|$ is even: no odd
normalizer, and $\prod\varepsilon_i$ is a $W$-invariant changed by
$\tau$, giving exactly the two orbits $a,b$ per block-size type.
The $D_{2m-1}+A_1$ claim is the orthogonal-complement computation
stated, checked exactly in $D_6$ by the verifier. $\square$

For a split family $\mathcal F=\mathcal F_a$ write
$\mathrm{Det}_{\mathcal F}(S)$ for the multiset over
$\Xi\in\mathcal F_a$ of ext vectors
$(|\Phi_c\cap\Xi|)_{c\in\{0,1\}^k}$ (M023 §5.1), and
$\mathrm{Det}_{\mathrm{all}}(S)=(\mathrm{Det}_{\mathcal F}(S))_{\mathcal F}$
over all split families of Theorem 8. By M023 Theorem 7,
$\mathrm{Det}_{\mathcal F}$ separates $\{S,\tau S\}$ iff
$\mathrm{Det}_{\mathcal F}(S)\ne\mathrm{Det}_{\mathcal F}(\tau S)$,
i.e. iff $S$ is chirality-nonzero for $\mathcal F$.

### 5.2 Fourier/hafnian characterization of chirality-zero

Fix an even-block partition $P$ and consider probes
$\Xi_{P,\varepsilon}$ as $\varepsilon$ ranges over sign patterns with
$\prod\varepsilon_i=+1$ ($a$) or $-1$ ($b$), modulo block toggles
(which do not affect $\Xi$ or parity). For a color class $\Phi_c$ put
$Q_c(\varepsilon)=|\Phi_c\cap\Xi_{P,\varepsilon}|$.

**Theorem 9 (detector difference = parity Fourier coefficients).**
With $B_{c,ij}=\mathbf 1[c(e_i-e_j)=c]-
\mathbf 1[c(e_i+e_j)=c]$ for $i<j$ in a common block of $P$
($c(\rho)$ the color pattern, negation-symmetric for subsystem
tuples) and $\alpha_c$ the number of root pairs
$\{\pm(e_i\pm e_j)\}$, $i,j$ in a common block, lying in $\Phi_c$:

1. $Q_c(\varepsilon)=\alpha_c+\sum_{i<j\text{ same block}}
   B_{c,ij}\,\varepsilon_i\varepsilon_j$ exactly.
2. For every function $f$ of the ext vector,
   $\mathbb E_a[f]-\mathbb E_b[f]
   =2\,\mathbb E_\varepsilon\bigl[(\prod_i\varepsilon_i)\,
   f(Q(\varepsilon))\bigr]$,
   expectations over uniform $\varepsilon$ conditioned on parity
   ($a$/$b$) resp. unconditioned. Hence $S$ is chirality-zero for the
   family $P$ iff all parity Fourier coefficients
   $\mathbb E[(\prod\varepsilon_i)\prod_c Q_c^{t_c}]$ vanish
   ($t_c\ge0$; finite support, moments determine the distribution).
3. The first possibly nonzero coefficients are matching sums: e.g.
   for $P=[2m]$ (the $A_{2m-1}$ family) in $D_6$,
   $\mathbb E[(\prod\varepsilon_i)Q_c^3]=6\,\mathrm{haf}(B_c)$,
   the hafnian (sum over perfect matchings of coordinates of the
   product of $B_c$ over matched pairs); in general
   $\mathbb E[(\prod\varepsilon_i)\prod_c Q_c^{t_c}]$ with
   $\sum t_c=m$ is $m!$ times a joint hafnian-type matching sum in
   the $B_c$, and it vanishes for $\sum t_c<m$ when $m\ge2$ by degree
   (a product of $<m$ pair monomials cannot equal $\prod\varepsilon_i$).
   In particular if some (joint) hafnian coefficient is nonzero,
   $\mathrm{Det}_P$ separates $\{S,\tau S\}$.

*Proof.* (1) A root pair $\{\pm(e_i-e_j)\}$ ($i,j$ same block) lies in
$\Xi_{P,\varepsilon}$ iff $\varepsilon_i=\varepsilon_j$, contributing
$2\cdot\tfrac{1+\varepsilon_i\varepsilon_j}{2}$ roots if its color is $c$;
$\{\pm(e_i+e_j)\}$ lies in $\Xi$ iff $\varepsilon_i\ne\varepsilon_j$,
contributing $2\cdot\tfrac{1-\varepsilon_i\varepsilon_j}{2}$ roots if
color $c$. Summing over coordinate pairs gives $\alpha_c$ plus the
stated quadratic form; root
pairs across blocks never lie in $\Xi$. (2) Conditioning on
$\prod\varepsilon_i=\pm1$:
$\mathbb E_a[f]-\mathbb E_b[f]
=\mathbb E[(1+\prod\varepsilon_i)f]-\mathbb E[(1-\prod\varepsilon_i)f]$
up to the common normalization, since $\prod\varepsilon_i$ is uniform
$\pm1$ and independent of the conditioning in this identity; the
factor $2$ is as stated with uniform expectations. Vanishing for all
$f$ is equality of the two ext distributions; polynomial moments
$\prod Q_c^{t_c}$ span functions on the finite ext support.
(3) Expand $Q_c^3=(\alpha_c+\text{quadratic})^3$; against
$\prod\varepsilon_i$ (degree $6$ in $D_6$), expectation of a monomial
is nonzero only if the monomial equals $\prod\varepsilon_i$ exactly.
Terms with $<3$ quadratic factors have degree $<6$ after cancelling
squares and cannot equal it; three pair monomials multiply to
$\prod\varepsilon_i$ iff the pairs form a perfect matching, with
$3!$ orderings. The general case is identical degree bookkeeping.
$\square$

**Status of joint completeness.** $\mathrm{Det}_{\mathrm{all}}$
separates $\{S,\tau S\}$ iff some split family $P$ has a nonzero
parity coefficient in Theorem 9. Fused $S$ has all coefficients zero
(M023 Theorem 7(4)). The converse — split $S$ implies some coefficient
nonzero, over all even-block partitions $P$ jointly — is **open**.
What is known: for the single family $P=[2m]$ the converse is false
(M023 $k=8$ counterexamples in $D_6,D_8$: all coefficients for that
$P$ vanish, $S$ split, via repeated outer-invariant role types
forcing cancellation in the matching sums). Adding the second family
($A_3+A_1$ in $D_6$, $A_5+A_1$ in $D_8$) separated all M023 data.
No proof is known here that the joint system of hafnian equations
over all $P$ implies fused, and no joint chirality-zero split example
is known here; random joint-zero tuples tested in exploration for
this mission were fused, which is evidence only. Two structural
warnings against expecting completeness cheaply: (a) the equations
are polynomial cancellation conditions in the $B_c$ of degree $m$,
and M023 shows such cancellations are achievable with split $S$ by
repetition/averaging over role types — the joint system is more
equations, but $k$ (hence the pattern space $\{0,1\}^k$ and the
$B_c$) grows with the construction, so a dimension count does not
close the question in either direction; (b) even if
$\mathrm{Det}_{\mathrm{all}}$ were complete, its size is exponential
in rank (the $A_1^m$ family alone has
$\frac{(2m)!}{2^m m!}2^{m-1}$ probes in $\mathcal F_a$, each ext
vector of dimension $2^k$), so it would not be an efficient
restoration. The hafnian coefficients themselves are polynomial-size
summaries at fixed $k$ (values bounded by $\exp(O(m\log m))$), but
hafnian computation for general matrices is #P-hard (Valiant), and no
polynomial algorithm for these $B_c$ hafnians is claimed; the
$O(2^m)$-type hafnian algorithms are still exponential in rank,
though far below $|W|$ and below probe enumeration.

**$D_4$ analogue.** Single-family detection is insufficient
(triality, M023 CE-C); ordered two-family size detector
$(\mathrm{Det}_a,\mathrm{Det}_b)$ removes the group obstruction and
separates the three $A_3$ families, but its completeness is open in
exactly the same hafnian-cancellation sense. Two-family
DetectorFrame is complete (M022) at exponential size. The label needs
up to $6$ values regardless (M023 Corollary 5); no detector statistic
changes that cardinality bound.

## 6. Angle 4: scoped efficient restoration

**Theorem 10 (polynomial-time domains).** Each of the following
decides split vs. fused (and, where stated, computes the separating
label value) in polynomial time in $N=k|\Phi|$, in its stated domain:

1. **No chirality loss.** $A_1,E_7,E_8$ (any tuples) and subsystem
   tuples in $A_r$ ($r\ge2$), $D_r$ odd, $E_6$: $f_S\equiv1$, zero
   bits, nothing to compute (M023).
2. **Diagonal role.** In $D_{2m}$, if some role $\Phi_i$, or some
   union of color fibers, equals a split probe $\Xi\in\mathcal F_a$
   (more generally lies in a split family), then $S$ is split and
   $\mathrm{Det}_{\mathcal F}$ separates $\{S,\tau S\}$ by the
   diagonal ext entry (M023 §5.2); checking the hypothesis is
   polynomial (compare masks against the role/fiber, read off its
   standard form and parity by Theorem 8). The label is the $a/b$
   family of that role. Relative chirality — all role types
   outer-invariant, as in the M023 counterexamples — is exactly where
   this fails.
3. **Nonzero hafnian coefficient.** In $D_{2m}$, if a joint hafnian
   coefficient of Theorem 9(3) is nonzero, $\mathrm{Det}_P$
   separates. Computing $B_c$ is polynomial; evaluating the hafnian
   is $O(2^m)$-type exponential in rank in general (not polynomial,
   not $|W|$), so this is an intermediate-efficiency certificate,
   useful when $m$ is moderate or $B_c$ is sparse/low-rank
   (hafnian of a rank-$<2m$ or block-decomposed $B_c$ vanishes or
   factors, checkable in polynomial time).
4. **Bounded individualization depth.** If, after color refinement
   (1-WL) on $\Gamma(S)$, individualizing some ordered $t$-tuple of
   roots makes the coloring discrete, then chirality decision and
   canonization take $O(|\Phi|^t\cdot\mathrm{poly}(N))$ time:
   enumerate candidate image tuples in $\Gamma(\tau S)$ with matching
   refined colors and Gram matrix, each determines at most one
   intertwiner (Lemma 3.1), test it and its parity. For fixed $t$
   this is polynomial. Special case $t=0$: discrete refinement
   implies $\mathrm{Stab}_G(S)=1$, hence $P_S=1$ and $S$ is maximally
   split ($f_S=|Q|$; $2$ in $\mathbb Z/2$ types, $6$ in $D_4$),
   certified in polynomial time. Generic tuples with sufficiently
   asymmetric roles fall here; repeated-type tuples (M023) do not,
   which is the same phenomenon from the other side.
5. **Certified outer automorphism (large stabilizer).** If an outer
   element normalizing $S$ is found in a polynomially searchable set,
   $S$ is fused. Polynomially checkable sufficient conditions
   include: $\tau S=S$ exactly; a single coordinate flip $e_i\mapsto
   -e_i$ preserving every role in $D_{2m}$ (test all $2m$ flips);
   more generally any flip set $F$ that is a union of blocks in the
   standard forms of all roles simultaneously with $|F|$ odd, when
   such $F$ is found by linear algebra over $\mathbb F_2$ on the
   block-union constraints (the signed-Levi case of Lemma 7: fused
   iff the block-union lattice contains an odd set, for tuples of
   signed Levi roles with a common coordinate partition refinement).
   These conditions are sufficient, not necessary: relative
   chirality can be fused via a normalizer with nontrivial
   permutation part that no flip-only test sees.

*Proof.* (1) M023. (2) Diagonal entry argument, M023 §5.2; standard
form/parity read-off is Theorem 8. (3) Theorem 9(3). (4) An
automorphism preserving a discrete coloring is the identity on
vertices, hence on $\Phi$; with $t$ individualized roots, an
intertwiner is determined by their images (refinement then propagates
uniquely: each remaining root is the unique root with its refined
color and Gram row against individualized roots — if two roots shared
both, refinement would not be discrete), so enumerating
$|\Phi|^t$ image tuples and testing the resulting linear map
(Lemma 3.1) decides existence of intertwiners in each coset.
(5) Direct verification of a normalizing outer element; the
$\mathbb F_2$ statement is the flip-only automorphism condition of
Lemma 7 with $\pi=\mathrm{id}$: $F$ normalizes a signed Levi role
iff $F$ is a union of its blocks, so the set of such $F$ for all
roles is an $\mathbb F_2$-linear subspace, and containing an odd-weight
vector is decidable by linear algebra. $\square$

**Complexity summary.**

| Object | Size | Compute time | Status |
|---|---|---|---|
| Minimal label (abstract) | $f_S\le2$ values ($6$ in $D_4$) | quasipoly (Thm 3); poly open | cardinality optimal (M023) |
| Canonical representative / complete invariant | $O(N)$ bits | quasipoly; poly $\Rightarrow$ GI$\in$P (Thm 5) | size optimal up to constants |
| $J_\Phi$ | $\Theta(|W|\cdot|\Phi|(k+r))$ | same order | complete, inefficient |
| $\mathrm{Det}_a$ ($A_{2m-1}$) | $2^{2m-2}$ entries $\times\,2^k$ | same order | **incomplete** (M023) |
| Second probe / $\mathrm{Det}_{\mathrm{all}}$ | exponential in $r$ | exponential | separates M023 data; completeness **open** |
| Hafnian coefficients (fixed $k$) | poly in $r$ bits | $O(2^m)$-type; #P-hard in general | nonzero $\Rightarrow$ separates |
| Fixed-dim WL layers (Hist/Step2/Triple type) | poly at fixed $k$ | poly | incomplete in general (CFI, §3); blind on outer pairs by invariance |
| Determinant/sign of intertwiner | 1 bit | — | **insufficient** (Thm 2) |

## 7. Proved vs. checked vs. conjectured/open

**Proved here** (standard facts and named programme results cited):
Theorem 2 (character/determinant obstruction, with split/fused
examples attaining identical determinant/sign data); Lemma 3.1 and
Theorem 3 (colored Gram graph, quasipolynomial split decision, fiber
label, and polynomial-size canonical invariant via Babai; no $|W|$
enumeration needed); Theorem 4 (counting bound is polynomial, no
size obstruction); Theorem 5 (GI-completeness of $W$-conjugacy for
$k=3$ subsystem tuples in $A_n$ via Levi partition encoding;
polynomial-time complete invariant $\Rightarrow$ GI in P);
Lemma 7 (swap-parity obstruction to two-half Mathon-type reductions
for split decision); Theorem 8 (split probe families in $D_{2m}$
classified as even-block signed Levi partitions; no
$D_{2m-1}+A_1$ family; $D_6$/$D_8$ lists); Theorem 9
(Fourier/hafnian characterization of chirality-zero per family);
Theorem 10 (scoped polynomial-time domains: no-loss types, diagonal
roles, bounded individualization depth incl. discrete refinement
certifying maximal splitting, certified outer automorphisms /
$\mathbb F_2$ flip lattice).

**Checked** (`verify_theory.py`, exact arithmetic, $D_6$ unless
stated): probe family counts $16/120/60$ per parity side for
$A_5/A_3{+}A_1/A_1^3$, $\tau$ swapping sides, disjointness;
orthogonal complement of a root has components $A_1+D_4$ (no
$D_5+A_1$); character table of $G(D_6)$: $\det$ and $\mathrm{sgn}$
independent of outer parity (equal fiber counts over all $46080$
signed permutations), split example $(\Xi_a)$ stabilizer contains no
outer element but attains both determinants/signs on intertwiners,
fused $(\emptyset)$ attains both; $Q_c(\varepsilon)$ quadratic-form
identity and parity-Fourier moment identity for explicit subsystem
tuples, including $\mathbb E[(\prod\varepsilon_i)Q_c^3]
=6\,\mathrm{haf}(B_c)$ in $D_6$; Levi encoding identities (closedness,
component supports recover blocks, type-distinguishing block sizes
after padding) on explicit graphs; counting inequality
$\log_2(2^{r(r+1)}/(r+1)!)=\Omega(r^2)$ numerically at several $r$
with exact integers. These are finite-domain certificates for the
identities used in the proofs, not universality claims.

**Conjectured / open.** (1) Polynomial-time split decision /
chirality label for subsystem tuples in $D_{2m}$ (and subset tuples
in $\mathbb Z/2$ types): in quasipolynomial time, GI-hardness open,
Lemma 7 blocks the standard reduction. (2) Joint detector
completeness: $\mathrm{Det}_{\mathrm{all}}$ (equivalently vanishing
of all hafnian coefficients over all even-block partitions implies
fused), and the $D_4$ ordered size-pair analogue: open, no
counterexample known here, exponential size regardless.
(3) Polynomial-time complete invariant: equivalent in difficulty to
GI at least in the forward direction (Theorem 5); no polynomial
invariant is claimed. (4) Whether hafnian coefficients for the
specific $B_c$ arising from subsystem tuples admit polynomial
evaluation, or are #P-hard already in this class: open.
Efficiency claims are exactly those in Theorem 10's domains and
Theorem 3's quasipolynomial bound; nothing stronger is asserted.

**Prior art / novelty.** Diagram automorphisms, $w_0$, subsystem
standard forms: Bourbaki, Humphreys, Borel–de Siebenthal, Dynkin.
Graph isomorphism quasipolynomial canonization: Babai (2016), Luks.
WL dimension / CFI: Cai–Fürer–Immerman, Grohe. Automorphism-problem
reductions: Mathon. Hafnian #P-hardness: Valiant. Detector, fiber
label, $J_\Phi$, chirality-zero counterexamples: programme
M017–M023. The assembly — character obstruction, quasipolynomial
restoration bound, GI-completeness of general conjugacy vs. openness
of the one-bit problem with swap-parity obstruction, split-family
classification with Fourier/hafnian detector characterization — is
the contribution; novelty conditional, no first/only claim.

## References

Bourbaki, *Lie Groups and Lie Algebras*, Ch. IV–VI. Humphreys,
*Reflection Groups and Coxeter Groups*, §12. Borel–de Siebenthal
(1949), maximal-rank subsystems; Dynkin, subsystem classification.
Babai, "Graph isomorphism in quasipolynomial time" (2016). Luks,
isomorphism of bounded color classes. Cai–Fürer–Immerman (1992);
Grohe, Weisfeiler–Leman dimension and CFI graphs. Mathon (1979),
graph automorphism problem. Valiant (1979), hafnian/permanent
#P-hardness. Programme: M021 THEORY021 (Hist partition completeness);
M022 THEORY022 ($J_\Phi$, DetectorFrame); M023 THEORY023 + search
package (fiber label, detector falsification at $k=8$, second-probe
data). E8 Structural Atlas 1.0, DOI 10.5281/zenodo.25718183.
Ledger 84.
