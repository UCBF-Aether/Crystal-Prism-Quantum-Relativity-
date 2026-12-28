# Mission 014 — General reconstruction theorem for ordered subsystem configurations

**Status labels.** Statements marked **Theorem / Proposition / Lemma** are proved
below (modulo standard facts cited). Statements marked **Observation (M012/M013)**
are the computational inputs supplied in the mission brief; they are *not*
promoted to theorems here. Statements marked **Conjecture / Open** are not proved.
Atlas E8 is frozen at DOI 10.5281/zenodo.25718183; nothing here revises it.

---

## 1. Setup and definitions

Let $\Phi\subset V$ be a finite simply-laced root system (types $A,D,E$,
possibly reducible unless stated), roots normalized by $(r,r)=2$. Hence for
$r,s\in\Phi$,
$$(r,s)\in\{2,1,0,-1,-2\},$$
with $(r,s)=2\iff r=s$ and $(r,s)=-2\iff s=-r$.

A **closed subsystem** is $\Psi\subseteq\Phi$ which is itself a root system and
is closed under root addition inside $\Phi$: $r,s\in\Psi$, $r+s\in\Phi$
$\Rightarrow r+s\in\Psi$ (equivalently $\Psi=\Phi\cap\operatorname{span}\Psi$
in the cases used here). An **ordered maximal subsystem configuration** is a
tuple
$$\mathcal S=(\Phi_1,\dots,\Phi_k)$$
of maximal proper closed subsystems (maximal by inclusion; in the maximal-rank
case these are the Borel–de Siebenthal subsystems, §7). The reconstruction
theorems below use maximality only to delimit the family being separated;
rigidity itself needs no maximality.

The **initial color** of a root is its membership pattern
$$c_{\mathcal S}(r)=\bigl(\mathbf 1_{r\in\Phi_1},\dots,\mathbf 1_{r\in\Phi_k}\bigr)
\in\{0,1\}^k .$$
Write $\Phi_b=c_{\mathcal S}^{-1}(b)$ for the fiber over $b$, $P_b$ for the
diagonal projection onto $\Phi_b$, and $n_b=|\Phi_b|$. Note $c_{\mathcal S}(-r)=
c_{\mathcal S}(r)$ since subsystems are symmetric.

The **signed relation matrices** are, for $t\in\{2,1,0,-1,-2\}$,
$$(A_t)_{r,s}=\mathbf 1_{(r,s)=t}.$$
They partition $\Phi\times\Phi$, satisfy $A_t^{\mathsf T}=A_t$,
$A_2=I$, $A_{-t}=A_t J_{-}$ where $J_{-}$ is the antipode permutation
$r\mapsto -r$, and $\sum_t A_t=J$ (all-ones). The pair
$(\Phi,\{A_t\},\{P_b\})$ is the **signed colored root graph** of $\mathcal S$.
The unsigned adjacency $A_1+A_{-1}$ is strictly weaker data (Remark 4.3).

For $r\in\Phi$, $c\in\{0,1\}^k$, $t$ as above, the **block counts** are
$$n_{t,c}(r)=\#\{s\in\Phi_c:(r,s)=t\},\qquad
B^{(t)}_{b,c}=\sum_{r\in\Phi_b} n_{t,c}(r)
=\#\{(r,s)\in\Phi_b\times\Phi_c:(r,s)=t\}.$$
The **full color energy** (Mission 012 form, now summed over signed relations
or restricted to a chosen relation set $T$) is
$$E_b^{(T)}=\sum_{r\in\Phi_b}\sum_{t\in T}\sum_c n_{t,c}(r)^2
=\bigl\|M^{(b,T)}\bigr\|_F^2,\qquad M^{(b,T)}_{r,(t,c)}=n_{t,c}(r).$$
For $T=\{1\}$ and $A=A_1$ this is $E_b=\operatorname{tr}(P_b A D A)$ where
$D=\bigoplus_c J_{|\Phi_c|}$ is the block all-ones matrix of the color
partition: indeed $(ADA)_{r,r}=\sum_{s,s':\,c(s)=c(s')}A_{r,s}A_{r,s'}
=\sum_c n_{1,c}(r)^2$. This is exactly the M012 identity
$E_b=\sum_{r\in b}\sum_c n(r,c)^2=\operatorname{tr}(P_bADA)$ with $D$ so
interpreted. The **energy key** is the vector $(E_b)_b$ (M012: eight integers,
five generators, in that instance; M013: full 16-color energy).

**1-WL / color refinement.** Starting from $c^0=c_{\mathcal S}$, iterate
$$c^{m+1}(r)=\operatorname{hash}\Bigl(c^m(r),\,
\bigl(\{\!\{c^m(s):(r,s)=t\}\!\}\bigr)_{t\in T}\Bigr)$$
with an injective hash, **synchronized** across all configurations being
compared (equivalently, refine the disjoint union with one shared encoding).
The stable coloring is $c^\infty$; its **histogram** is the multiset
$\{\!\{c^\infty(r):r\in\Phi\}\!\}$. Refinement is **discrete** if every stable
class is a singleton. Including $c^m(r)$ in the hash makes refinement monotone
and makes $c^\infty$ refine $c_{\mathcal S}$.

**Coherent closure / 2-WL.** The coherent closure of $\{A_t\}\cup\{P_b\}$ is
the smallest coherent configuration (partition of $\Phi\times\Phi$ closed
under transpose, containing the diagonal relations of the fibers, with constant
intersection numbers $p_{ij}^{\ell}$) refining all $A_t$ and the fiber
relations; equivalently the stable coloring of *pairs* under 2-WL. Its relation
matrices span a **coherent algebra** containing the $A_t$ and $P_b$; in the
homogeneous commutative case this is a Bose–Mesner algebra (§7).

**Stabilizer orbitals.** $H=\operatorname{Stab}_{\operatorname{Aut}(\Phi)}
(\mathcal S)$ (ordered: each $\Phi_i$ preserved setwise). The $H$-orbits on
$\Phi\times\Phi$ are its **orbitals**; they form a Schurian coherent
configuration.

$\operatorname{Aut}(\Phi)=\{g\in O(V):g\Phi=\Phi\}\cong W(\Phi)\rtimes
\operatorname{Out}(\Phi)$, where $\operatorname{Out}$ is the Dynkin diagram
automorphism group ($E_8$: trivial; $D_n$, $n\ge5$: $\mathbb Z/2$; $D_4$:
$S_3$; $A_n$: $\mathbb Z/2$; $E_6$: $\mathbb Z/2$).

---

## 2. Invariance and the outer-automorphism obstruction

**Proposition 2.1 (Invariance).** For $g\in\operatorname{Aut}(\Phi)$ and
$\mathcal S'=g\mathcal S=(g\Phi_1,\dots,g\Phi_k)$:
$c_{\mathcal S'}(gr)=c_{\mathcal S}(r)$ for all $r$; hence block counts,
energies $E_b^{(T)}$, synchronized WL histograms at every round, coherent
closure (up to the relabeling $g$), and stabilizer orbital structure of
$\mathcal S'$ equal those of $\mathcal S$. Permuting the tuple order permutes
the bits of $b$ and correspondingly permutes the energy key.

*Proof.* $g$ preserves inner products, so $(gr,gs)=(r,s)$, and
$gr\in g\Phi_i\iff r\in\Phi_i$. Every listed quantity is defined from the
signed colored root graph, which $g$ maps isomorphically to that of
$\mathcal S'$. $\square$

**Corollary 2.2 (Outer obstruction — sharp).** No invariant defined solely
from the signed colored root graph — energy key, WL histogram, block counts,
coherent closure, stabilizer orbitals — can separate two configurations in the
same $\operatorname{Aut}(\Phi)$-orbit but different $W(\Phi)$-orbits. In
particular such invariants separate at best $\operatorname{Aut}$-orbits, never
$W$-orbits inside an $\operatorname{Out}$-fused class.

*Proof.* Immediate from Proposition 2.1 applied to $g\in\operatorname{Aut}
\setminus W$. $\square$

**Observation (M013), explained.** The two $W(D_8)$-classes of $A_7$
subsystems fused by $\operatorname{Out}(D_8)\cong\mathbb Z/2$ are exactly the
Corollary 2.2 situation: energy (and every intrinsic colored-graph invariant)
is $\operatorname{Aut}$-invariant, so the failure to separate them is a
theorem, not a defect of the key. Separating them requires extra data that is
$W$-invariant but not $\operatorname{Aut}$-invariant — e.g. a choice of
half-spin chirality / orientation, a marking of the two outer Dynkin nodes of
$D_8$, or an embedding datum in a larger system in which the two classes cease
to be fused. Note the level matters: inside $E_8$,
$\operatorname{Aut}(E_8)=W(E_8)$, so there is no ambient outer obstruction;
the $D_8$ obstruction is internal to a $D_8$ subsystem considered on its own.

---

## 3. Equitable partitions and the variance decomposition of energy

The color partition is **equitable** (for relations $T$) if $n_{t,c}(r)$
depends only on $b=c_{\mathcal S}(r)$, $c$, $t$; write the common value
$q^{(t)}_{b,c}$. Then $B^{(t)}_{b,c}=n_b q^{(t)}_{b,c}$, the quotient matrices
$Q_t=(q^{(t)}_{b,c})$ satisfy $A_t$ preserves the subspace of fiber-constant
vectors, and $\operatorname{spec}(Q_t)\subseteq\operatorname{spec}(A_t)$
(standard equitable-partition theory). The stable 1-WL partition is the
coarsest equitable partition refining the initial colors.

**Proposition 3.1 (Variance decomposition).** For every $b,c,t$,
$$\sum_{r\in\Phi_b} n_{t,c}(r)^2
=\frac{\bigl(B^{(t)}_{b,c}\bigr)^2}{n_b}
+\sum_{r\in\Phi_b}\Bigl(n_{t,c}(r)-\frac{B^{(t)}_{b,c}}{n_b}\Bigr)^2 .$$
Consequently
$$E_b^{(T)}=E_{b,\mathrm{quot}}^{(T)}+V_b^{(T)},\qquad
E_{b,\mathrm{quot}}^{(T)}=\sum_{t\in T,c}\frac{(B^{(t)}_{b,c})^2}{n_b},
\quad V_b^{(T)}\ge0,$$
and $V_b^{(T)}=0$ iff $n_{t,c}$ is constant on $\Phi_b$ for all $t\in T$, $c$
(equitability at the fiber $b$).

*Proof.* Mean–variance identity for the numbers $n_{t,c}(r)$, $r\in\Phi_b$,
whose mean is $B^{(t)}_{b,c}/n_b$. $\square$

**Corollary 3.2 (What energy can and cannot certify).**
(i) Given the block totals $B^{(t)}_{b,c}$, $E_b^{(T)}$ is minimized iff the
partition is equitable at $b$, and the excess $V_b^{(T)}$ is exactly the total
squared deviation from equitability.
(ii) If two configurations have the same block totals and the same energy, and
one of them is equitable at $b$ (equivalently, attains the quotient lower
bound), then both are equitable at $b$ with the same quotient counts.
(iii) Without fixing block totals, equality of energies implies neither equal
block totals, nor equitability, nor equal variance: the quotient term and the
variance term can trade off against each other and across $(t,c)$ summands.

---

## 4. Reconstruction: WL discrete + histogram equality

**Lemma 4.1 (Signed rigidity).** Let $\varphi:\Phi\to\Phi$ be a bijection
preserving all signed relations, i.e. $(\varphi r,\varphi s)=(r,s)$ for all
$r,s$. Then $\varphi$ extends uniquely to an orthogonal map $g\in O(V)$ with
$g\Phi=\Phi$, i.e. $g\in\operatorname{Aut}(\Phi)$. It suffices that
$\varphi$ preserve the relation $t=1$ and commute with the antipode map
$r\mapsto-r$ (then $t=-1$ is preserved via antipodes, $t=\pm2$ via
equality/antipode, and $t=0$ is the remainder).

*Proof.* Choose roots $r_1,\dots,r_n$ forming a basis of $V$ (e.g. simple
roots). The Gram matrix of $\varphi r_i$ equals that of $r_i$; hence
$r_i\mapsto\varphi r_i$ extends to an isometry $g$ of $V$. For any root $r$,
$g r$ and $\varphi r$ have the same inner products with the basis
$\varphi r_i$ (using preservation), so $gr=\varphi r$. Thus $g\Phi=\Phi$. $\square$

**Remark 4.2 (Exact extra hypotheses).** Lemma 4.1 needs signed data.
Preserving only unsigned adjacency $|(r,s)|=1$ does **not** suffice: any
sign-flip $r\mapsto\varepsilon(r)r$ preserves $|(r,s)|$ and every subsystem
membership color, but is generally not linear. Likewise, working with root
*lines* $\{\pm r\}$ determines subsystems as sets of lines but a line-graph
isomorphism need not lift to a coherent choice of signs. The clean hypotheses
are: (a) signed relations $A_t$ (all $t$, or $t=1$ plus antipode), (b)
synchronized WL encoding, (c) initial colors included in refinement.

**Theorem 4.3 (Conditional reconstruction).** Let $\mathcal S,\mathcal S'$ be
ordered subsystem configurations in the same $\Phi$ (same $k$), with signed
1-WL refinement (relations $T$ containing $t=1$, plus antipode, or all $t$)
synchronized between them. Suppose

1. refinement of $\mathcal S$ is **discrete** (stable classes singletons) — note this requires breaking antipode symmetry, e.g. individualizing one root $\alpha$ and $-\alpha$ as distinct initial colors, since membership colors satisfy $c(-r)=c(r)$ and unmarked refinement can at best be pair-discrete (stable classes exactly $\{\pm r\}$), and
2. the stable **histograms are equal**:
   $\{\!\{c^\infty_{\mathcal S}(r)\}\!\}=\{\!\{c^\infty_{\mathcal S'}(r)\}\!\}$
   as multisets under the synchronized encoding.

Then refinement of $\mathcal S'$ is also discrete, the unique color-matching
bijection $\varphi:\Phi\to\Phi$ ($c^\infty_{\mathcal S'}(\varphi r)=
c^\infty_{\mathcal S}(r)$) is an isomorphism of signed colored root graphs,
$\varphi$ preserves each $\Phi_i$ (i.e. $\varphi\Phi_i=\Phi_i'$), and by
Lemma 4.1 $\varphi=g|_\Phi$ for some $g\in\operatorname{Aut}(\Phi)$ with
$g\mathcal S=\mathcal S'$. Hence $\mathcal S,\mathcal S'$ lie in the same
$\operatorname{Aut}(\Phi)$-orbit (and, by Corollary 2.2, no stronger
$W$-orbit conclusion is available from this data in general).

*Proof.* Equal histograms and discreteness on one side give the same number of
stable classes, $|\Phi|$, on both sides, each class a singleton; $\varphi$ is
well-defined. The stable color $c^\infty(r)$ encodes, by the refinement rule,
the multiset of stable colors of the $t$-neighbors of $r$ for each $t\in T$
(the last refinement round's signature is a function of the stable color,
since stability means the signature partition equals the color partition and
the hash is injective and synchronized). Since stable colors are unique per
vertex, that multiset is exactly the set of colors of $t$-neighbors; equality
of $c^\infty_{\mathcal S}(r)$ and $c^\infty_{\mathcal S'}(\varphi r)$ therefore
gives: $s$ is a $t$-neighbor of $r$ iff $\varphi s$ is a $t$-neighbor of
$\varphi r$. So $\varphi$ preserves all relations in $T$, hence (hypothesis on
$T$) all signed relations. Monotone refinement gives $c_{\mathcal S}$ is a
function of $c^\infty_{\mathcal S}$, similarly for $\mathcal S'$, with the same
decoding by synchronization; hence $c_{\mathcal S'}(\varphi r)=c_{\mathcal S}(r)$,
i.e. $\varphi\Phi_i=\Phi_i'$ for each $i$. Lemma 4.1 finishes. $\square$

**Corollary 4.4 (Separation criterion, finite certificate).** Fix $\Phi$, $k$,
and a finite family $\mathcal F$ of ordered maximal subsystem configurations
(e.g. all ordered $k$-tuples of maximal closed subsystems of given types). If
a computation verifies that (a) signed 1-WL with one individualized root is discrete on every
$\mathcal S\in\mathcal F$ and (b) stable histograms are distinct for
configurations in distinct $\operatorname{Aut}(\Phi)$-orbits, then the WL
histogram is a complete invariant of $\operatorname{Aut}$-orbits on
$\mathcal F$. This is a *certificate* statement: the theorem is the implication;
(a)–(b) must be verified per family and do not follow from general principles
(§5, §8).

**Remark 4.5 (Coherent closure / orbitals version).** The same argument with
2-WL: if the coherent closure of $\{A_t\}\cup\{P_b\}$ is discrete on pairs
(every pair relation a singleton) and two configurations have equal pair-color
histograms under synchronized encoding, the color-matching bijection preserves
all $A_t$ and fibers, and Theorem 4.3's conclusion holds. In general the
coherent closure is coarser than the stabilizer orbital partition: $H$
preserves the initial relations, hence preserves their closure, so each closure
relation is a union of $H$-orbitals; equality holds iff the closure is
Schurian with group $H$ (not automatic — the automorphism group of a coherent
configuration can be strictly larger than the stabilizer that generated the
data). Abstract equality of intersection numbers $p_{ij}^{\ell}$ alone, without
a relation-preserving bijection, implies nothing about orbits.

---

## 5. Why scalar energy alone cannot imply WL equality in general

**Proposition 5.1.** Equality of the energy key $(E_b)_b$ does not in general
imply equality of WL histograms, of block counts, or of orbits — already for
abstract colored graphs, hence no proof using only the formal properties of
energy can exist. Root-system constraints may rescue separation in specific
finite families, but only as a verified certificate (Corollary 4.4 style), not
as a general theorem.

*Proof.* The energy is a sum of squares of the count vectors
$(n_{t,c}(r))_{t,c}$; the map from count multisets to sums of squares is
many-to-one. Explicitly, with one color and ordinary adjacency,
$E=\sum_v\deg(v)^2$. The star $K_{1,3}$ (degrees $3,1,1,1$) and the disjoint
union of a triangle with an isolated vertex (degrees $2,2,2,0$) both have
$E=12$, but different degree multisets, hence different 1-WL histograms after
one round, and they are non-isomorphic. Even $E$ plus the full 1-WL histogram
does not imply isomorphism in general: $C_6$ and two disjoint triangles are
both 2-regular ($E=24$, identical WL histograms) and non-isomorphic — which is
why Theorem 4.3 needs discreteness, not merely histogram equality. Embedding
the one-color examples into multi-color keys (extra colors empty or filled with
identical isolated gadgets) gives the same conclusion for $(E_b)_b$. $\square$

**Observation (M012/M013), correctly scoped.** That the eight-integer key
separates the M012 family (five generators) and the full 16-color energy
separates the M013 quadruples in $E_6$ (204), $E_7$ (103), $D_8$ (17) is a
finite computational separation certificate for those families. By
Proposition 5.1 it cannot be upgraded to a general implication
"energy equality $\Rightarrow$ WL equality $\Rightarrow$ same orbit" without
the discreteness/histogram hypotheses of Theorem 4.3 or a per-family
verification. The reported failure of the outside-8 energy in $E_6/E_7$ is
consistent with Proposition 5.1: coarsening the color set merges fibers,
enlarges the variance/quotient trade-off space of Corollary 3.2(iii), and can
create collisions.

---

## 6. Strongest defensible general statement

**Theorem 6.1 (General reconstruction, defensible form).** Let $\Phi$ be
simply-laced, $\mathcal S,\mathcal S'$ ordered $k$-tuples of closed subsystems
(maximal or not). With signed relations and synchronized refinement:

1. **Invariance/obstruction.** All of {block counts, energy key, WL histograms,
   coherent closure, stabilizer orbitals} are $\operatorname{Aut}(\Phi)$-
   invariants of the ordered configuration; none can separate $W$-orbits fused
   by $\operatorname{Out}(\Phi)$ (Prop. 2.1, Cor. 2.2).
2. **Energy = quotient + variance.** $E_b^{(T)}=E_{b,\mathrm{quot}}^{(T)}+
   V_b^{(T)}$ with $V_b^{(T)}\ge0$ the exact non-equitability defect
   (Prop. 3.1); energy certifies equitability only relative to fixed block
   totals attaining the quotient bound (Cor. 3.2).
3. **Reconstruction.** Signed 1-WL discreteness (antipode symmetry broken by individualization) on one side + equal stable
   histograms $\Rightarrow$ signed colored-graph isomorphism $\Rightarrow$
   $g\in\operatorname{Aut}(\Phi)$ with $g\mathcal S=\mathcal S'$
   (Thm. 4.3); likewise for discrete coherent closure (Rem. 4.5).
4. **Sharpness.** Scalar/vector energy equality alone implies none of WL
   equality, block-count equality, or orbit equality in general (Prop. 5.1);
   unsigned adjacency or root lines alone do not give rigidity (Rem. 4.2);
   histogram equality without discreteness does not give isomorphism
   (Prop. 5.1, $C_6$ vs $2K_3$).

This is the strongest statement provable from the formal structure alone.
Anything stronger for a specific $(\Phi,k,\mathcal F)$ is a finite certificate
(Corollary 4.4) or a conjecture (§8).

---

## 7. Prior art

- **Color refinement / WL.** Weisfeiler–Leman (1968) introduced the refinement
  of partitions of pairs (2-WL / coherent configurations); 1-WL is classical
  color refinement, whose stable partition is the coarsest equitable partition
  refining the initial colors. $k$-WL and its limits: Babai; Cai–Fürer–Immerman
  (1992) constructed graphs indistinguishable by $k$-WL for each fixed $k$ —
  the general reason histogram equality without discreteness cannot imply
  isomorphism. Surveys: Grohe, *Descriptive Complexity, Canonisation, and
  Definable Graph Structure Theory* (2017); Kiefer, "The Weisfeiler–Leman
  algorithm: an exploration of its power" (2020). 1-WL equivalence =
  fractional isomorphism / common equitable partition: standard form in
  Godsil–Royle, *Algebraic Graph Theory* (2001), Ch. 6 (equitable
  partitions, quotient matrices, spectrum inclusion).
- **Coherent configurations / Bose–Mesner.** Higman (1970) defined coherent
  configurations from orbitals of permutation groups; Bose–Mesner (1959)
  association schemes and their commutative Bose–Mesner algebras; Delsarte
  (1973) linear programming / schemes. Modern treatment: Muzychuk–Ponomarenko,
  *Algebraic Combinatorics* / coherent configurations; Evdokimov–Ponomarenko on
  Schurian vs non-Schurian configurations (closure need not equal orbitals of
  its automorphism group — Remark 4.5). Orbital $\Rightarrow$ coherent
  configuration and stabilizer-orbit correspondence: standard, e.g.
  Cameron, *Permutation Groups* (1999).
- **Subsystems.** Dynkin (1952) classified maximal semisimple subalgebras;
  Borel–de Siebenthal (1949) classified maximal closed subsystems / maximal-rank
  subgroups via the extended Dynkin diagram: delete a node with prime
  coefficient $m_i$ (full-rank semisimple) or coefficient $1$ (rank $r-1$ plus
  torus). Hence maximal *rank* closed subsystems have finitely many
  $W$-classes read off the extended diagram — but ordered *tuples* of maximal
  subsystems, their intersections, and their joint stabilizers are not
  classified by Borel–de Siebenthal; that joint problem is what the
  color/WL machinery addresses. References: Bourbaki, *Lie Groups and Lie
  Algebras*, Ch. VI; Humphreys, *Introduction to Lie Algebras and
  Representation Theory*, §12; Carter, *Finite Groups of Lie Type* /
  *Lie Algebras of Finite and Affine Type*.
- **Aut vs W.** $\operatorname{Aut}(\Phi)/W(\Phi)\cong$ diagram automorphisms:
  Bourbaki Ch. VI §1; Humphreys §12.2. The $D_8$ $A_7$ fusion is the standard
  outer-automorphism action swapping the two spinor classes.

Novelty note: the energy $E_b=\operatorname{tr}(P_bADA)$, its use as a key for
ordered maximal-subsystem configurations in $E_8$ and below, and the specific
separation counts are the Atlas/M012/M013 contribution. The surrounding
framework (WL, equitable partitions, coherent closure, orbitals,
Borel–de Siebenthal) is classical and is cited as such; Theorem 6.1 is an
assembly of classical implications with the exact hypotheses made explicit,
not a claim of a new general theory.

---

## 8. Open boundary / conjectures (not proved)

**Conjecture 8.1 (WL separation for maximal tuples).** For simply-laced
$\Phi$ and ordered $k$-tuples of maximal closed subsystems with $k$ in the
range arising in M012/M013, signed 1-WL with one individualized root is discrete, or its histogram at least
separates $\operatorname{Aut}(\Phi)$-orbits. *Status:* open in general;
verified only where computed. Failure mode to test: configurations with large
stabilizers forcing non-singleton stable classes (symmetric tuples), where
2-WL/coherent closure or individualization of one root may be needed.

**Conjecture 8.2 (Energy separation threshold).** There is a color-count
threshold (between the failing outside-8 and the separating full-16 in
$E_6/E_7$) at which the energy key separates $\operatorname{Aut}$-orbits for
the quadruple families, explained by the variance term $V_b$ becoming
orbit-determining once fibers are small. *Status:* heuristic only;
Proposition 5.1 bars a general proof, so any instance is a certificate.

**Open 8.3.** (a) Minimal $T$ and minimal color coarsening preserving
separation, per type. (b) Whether coherent closure is always Schurian for
stabilizers of maximal-subsystem tuples (if yes, orbitals = closure and
Remark 4.5 upgrades). (c) A $W$-refined key for $\operatorname{Out}$-fused
classes using chirality/spinor data, with its own invariance proof under $W$
only. (d) Extension beyond simply-laced: root lengths add colors/relations
($B,C,F,G$), signed rigidity should persist with length-marked relations, but
maximal-subsystem classification and energy normalization need redoing.
(e) Complexity: discreteness would give a polynomial-time orbit test for these
families via synchronized refinement; no such claim is made without
Conjecture 8.1.

---

## 9. Proof skeleton (one page)

1. Signed colored root graph encodes configuration; $\operatorname{Aut}$ acts
   by graph isomorphisms $\Rightarrow$ all derived invariants are
   $\operatorname{Aut}$-invariant; $\operatorname{Out}$-fused $W$-classes are
   inseparable by them (D8/$A_7$). [Prop. 2.1, Cor. 2.2]
2. Energy splits as quotient (block-total) term + variance (non-equitability)
   term; equality of energies without fixed block totals is a trade-off, not a
   certificate. [Prop. 3.1, Cor. 3.2]
3. Discrete stable WL colors (after individualization breaking antipode symmetry) name each root; equal synchronized histograms
   then name a unique bijection; stable signatures force it to preserve signed
   relations and fibers; Gram preservation extends it to
   $g\in\operatorname{Aut}(\Phi)$ mapping $\mathcal S$ to $\mathcal S'$.
   [Lemma 4.1, Thm. 4.3]
4. Each hypothesis is necessary in general: unsigned/lines lose sign rigidity;
   non-discrete histograms admit $C_6$ vs $2K_3$; scalar energy admits
   $K_{1,3}$ vs $K_3\sqcup K_1$ with equal $E$ and different WL histograms.
   [Rem. 4.2, Prop. 5.1]
5. Therefore: general theorem = Theorem 6.1; specific separations (M012
   eight-integer key, M013 $E_6$ 204 / $E_7$ 103 / $D_8$ 17, outside-8 failure)
   are finite certificates or observations, and the general separation
   question for maximal tuples is Conjecture 8.1, open.


## 10. Mission 014 computation correction (2026-12-28)
Exhaustive search over 133 configurations / 3,108 orbit representatives in
A7, A8, D6, D7, D8, E6, E7 (search/results.json): full energy has zero
collisions in every non-pooled single-Weyl-class domain; the only collisions
are pooled outer-automorphism classes in D6/D8, exactly 2-to-1. Unmarked WL
was pair-discrete only in E6 (48 reps including pooled duplicates; 27 in
non-pooled E6 quadruple domains) and nowhere else, so discreteness is not
the mechanism of observed energy separation. Energy separation on these
domains is a finite certificate; the general statement remains conjecture.
