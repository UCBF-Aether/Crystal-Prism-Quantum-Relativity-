# Mission 023, theory arm — Chirality loss, minimal restoration, detector status

Crew 6093, 2026-12-28. Theory arm only.

**Status labels.** **Theorem/Lemma/Corollary** = proved here from the
stated hypotheses, citing standard root-system facts and programme
results where named. **Certificate** = finite exact computation, stated
with its domain; it is evidence inside that domain, never universality.
**Open** = not proved and not disproved here. Machinery is classical
(diagram automorphisms, orbit–stabilizer / double cosets,
individualization–refinement canonization, Weisfeiler–Leman); novelty is
conditional on the assembly. No first/only claim and no physics claim is
made. Ledger stays 84; Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183.

**Prior programme state used (not reproved).** M021: Hist is complete on
partition families under its frozen hypotheses (all margins; binary
tables by the bad-relation moment induction, non-binary by
RECOVERY018). M022: the frame invariant $J_\Phi$ — the multiset over
$w\in W$ of encodings of the configuration against $w\Delta$, $\Delta$ a
fixed ordered simple basis — is a complete $W$-invariant for arbitrary
ordered subsystem tuples (indeed arbitrary subset tuples) in every
irreducible simply-laced type, with no efficiency claim. Hist, Step2,
and Triple are $\mathrm{Aut}(\Phi)$-invariant and therefore fail on
every outer-fused pair. A single-family DetectorFrame fails in $D_4$
(triality); Detector-size alone fails already in $D_6$. Detector
chirality in $D_{2m}$ is open: in the searched domains reported to this
mission (M018: 190 outer pairs, 0 chirality-zero; M022: a weak 0/1
check) no chirality-zero split pair was found, and that is a scoped
certificate, not a theorem.

This note separates three questions that are easy to conflate:

- **(a) Chirality loss.** Exactly what does passing from $W$-orbits to
  $\mathrm{Aut}(\Phi)$-orbits forget? (§2–§3: a fiber of size
  $[\mathrm{Out}(\Phi):P_X]$, nothing else.)
- **(b) Minimal restoration.** Exactly how much extra data, beyond a
  *complete* $\mathrm{Aut}$-invariant, restores $W$-separation — and is
  one bit enough? (§4: the label must have exactly fiber-many values;
  one bit suffices iff the fiber has size $\le2$; $D_4$ needs up to 6
  values; $E_7,E_8,A_1$ need none. Canonicity forces an extra choice.)
- **(c) Detector status.** For each type and configuration class, is
  the (size) detector complete, partial, redundant, or insufficient —
  alone, and as a supplement to a complete $\mathrm{Aut}$-invariant?
  (§5, classified explicitly in Table 3. Headline: in $D_{2m}$, $m\ge3$,
  Detector-size as a supplement is **partial / conjecturally complete,
  not proved**; DetectorFrame is **complete** there; single-family
  detection in $D_4$ is **insufficient**; where there is no chirality
  loss for subsystems the detector is **redundant**, and for subset
  tuples in those types it is **insufficient / undefined**.)

## 1. Setup and exact hypotheses

Fix one irreducible simply-laced root system $\Phi$ in a Euclidean
space $V$, roots normalized $(\rho,\rho)=2$. The classification used
throughout, with ranges pinned down:

$$A_n\ (n\ge1),\qquad D_n\ (n\ge4),\qquad E_6,\ E_7,\ E_8.$$

($D_3=A_3$ and $D_2=A_1\times A_1$ are excluded as duplicates/reducible;
nothing below is asserted for reducible $\Phi$ or for non-simply-laced
types.) Let $W=W(\Phi)$ be the Weyl group and
$\mathrm{Aut}(\Phi)$ the group of orthogonal maps of $V$ preserving
$\Phi$. Write

$$Q=\mathrm{Out}(\Phi):=\mathrm{Aut}(\Phi)/W,$$

the canonical quotient; $W\triangleleft\mathrm{Aut}(\Phi)$.

A **configuration** is an ordered tuple $X=(\Phi_1,\dots,\Phi_k)$,
$k\ge0$ fixed, in one of two classes, always named:

- **subset tuples:** each $\Phi_i\subseteq\Phi$ arbitrary;
- **subsystem tuples:** each $\Phi_i$ a closed subsystem,
  $\Phi_i=\Phi\cap\operatorname{span}\Phi_i$; in particular
  $\Phi_i=-\Phi_i$ (negation-symmetric). A tuple of positive roots of
  subsystems is a subset tuple, not a subsystem tuple.

$\mathrm{Aut}(\Phi)$ and $W$ act componentwise; role permutations are
not identified unless realized by the group. The color of
$\rho\in\Phi$ is its membership pattern $c(\rho)\in\{0,1\}^k$. Both
configuration classes are finite for fixed $\Phi,k$ and stable under
$\mathrm{Aut}(\Phi)$. Orbit splitting (§3) is proved for an arbitrary
$\mathrm{Aut}(\Phi)$-set, hence for both classes and any $k$; where a
maximum or example depends on the class or on $k$ being unrestricted,
that dependence is stated.

Invariants referenced, with M017/M018/M022 definitions: Hist, Step2,
Triple (all $\mathrm{Aut}$-invariant); **Frame$_{\mathrm{all}}$**, the
multiset over all ordered root bases $\alpha$ of
$((\alpha_i,\alpha_j)_{i,j},\{\!\{(c(\rho),((\rho,\alpha_i))_i)\}\!\})$,
which M022 proves is a complete $\mathrm{Aut}$-invariant;
$J_\Phi$, the multiset over $w\in W$ of encodings against the fixed
ordered simple basis $\Delta$ transported by $w$, which M022 proves is
a complete $W$-invariant; **Detector-size** $\mathrm{Det}_a$ and
**DetectorFrame**$_a$, defined in §5.1 where a split probe family
$\mathcal F_a$ exists. "Labels" means per-role conjugacy class; the
distinction between $W$-class labels and $\mathrm{Aut}$-class labels
matters and is flagged where used (§5.4).

## 2. (a) The outer group: $\mathrm{Aut}(\Phi)=W\rtimes\Gamma$

**Theorem 1 (classical; Bourbaki IV–VI, Humphreys §12).** Fix an ordered
simple basis $\Delta$. Let $\Gamma_\Delta\le\mathrm{Aut}(\Phi)$ be the
subgroup permuting $\Delta$ (the diagram automorphisms for this
$\Delta$). Then

$$\mathrm{Aut}(\Phi)=W\rtimes\Gamma_\Delta,\qquad
Q=\mathrm{Aut}(\Phi)/W\cong\Gamma_\Delta,$$

where the quotient $Q$ is canonical but the splitting
$\Gamma_\Delta$ depends on $\Delta$ (different choices are
$W$-conjugate). Every $g\in\mathrm{Aut}(\Phi)$ is uniquely $w\gamma$,
$w\in W$, $\gamma\in\Gamma_\Delta$. The groups are:

| Type | $Q=\mathrm{Out}(\Phi)$ | Diagram action | Representative / $w_0$ relation |
|---|---|---|---|
| $A_1$ | $1$ | — | $\mathrm{Aut}=W$, $w_0=-1$ |
| $A_n$, $n\ge2$ (incl. $A_2$) | $\mathbb Z/2$ | reversal $i\mapsto n+1-i$ | $\tau=-w_0$; $w_0\alpha_i=-\alpha_{n+1-i}$ |
| $D_4$ | $S_3$ | permutes the three outer nodes $\alpha_1,\alpha_3,\alpha_4$, fixes central $\alpha_2$ (triality) | transpositions and 3-cycles; $w_0=-1$ |
| $D_n$, $n\ge5$ odd | $\mathbb Z/2$ | swaps the two spin nodes $\alpha_{n-1},\alpha_n$ | $\tau=-w_0$ = odd sign flip $e_n\mapsto-e_n$ |
| $D_n$, $n\ge6$ even | $\mathbb Z/2$ | swaps the two spin nodes | $\tau$ = odd sign flip $e_n\mapsto-e_n$; $w_0=-1$, so $\tau\ne\pm w_0$ |
| $E_6$ | $\mathbb Z/2$ | diagram flip | $\tau=-w_0$ |
| $E_7$ | $1$ | — | $\mathrm{Aut}=W$, $w_0=-1$ |
| $E_8$ | $1$ | — | $\mathrm{Aut}=W$, $w_0=-1$ |

*Proof sketch.* $g\Delta$ is an ordered simple basis; $W$ acts simply
transitively on chambers (positive systems), so a unique $w\in W$ has
$w\Delta=g\Delta$ as sets, and $w^{-1}g$ permutes $\Delta$, i.e. lies in
$\Gamma_\Delta$. Uniqueness: $W\cap\Gamma_\Delta=1$ since a Weyl element
preserving the positive system is $1$. The table is the standard list
of Dynkin diagram automorphism groups; the $w_0$ column is the standard
formula $w_0\alpha_i=-\alpha_{\tau(i)}$ for the diagram automorphism
$\tau$ when $\tau$ is the unique nontrivial one, giving $\tau=-w_0$
exactly when $w_0\ne-1$ and $Q=\mathbb Z/2$ ($A_n$, $n\ge2$; $D_n$ odd;
$E_6$), while $w_0=-1$ for $A_1$, $D_n$ even (including $D_4$), $E_7$,
$E_8$. In $D_n$ coordinates $\Phi=\{\pm e_i\pm e_j\}$, $W$ is permutations
with an even number of sign flips, and one odd sign flip swaps the spin
nodes and fixes the other simple roots, representing $\tau$ for all
$n\ge5$ and one transposition in $D_4$. $\square$

Two consequences used repeatedly. First, $-1\in\mathrm{Aut}(\Phi)$
always, and $\pi(-1)\in Q$ (for $\pi:\mathrm{Aut}(\Phi)\to Q$ the
projection) is: trivial iff $-1\in W$ iff $w_0=-1$ ($A_1$, $D_n$ even,
$E_7$, $E_8$); the nontrivial element of $\mathbb Z/2$ in the
$\tau=-w_0$ types ($A_n$, $n\ge2$; $D_n$ odd; $E_6$), since there
$-1=w_0\tau$ up to the splitting. Second, in the $\tau=-w_0$ types,
$\tau$ acts on every negation-symmetric set $\Phi_i$ as $w_0$ does:
$\tau\Phi_i=-w_0\Phi_i=w_0\Phi_i$. Hence outer fusion of *subsystem*
tuples does not occur in $A_n$ ($n\ge2$), $D_n$ odd, $E_6$ (M018
Theorem 3, M022 §3), while outer fusion of *subset* tuples does
(§6, CE-A). In $E_7,E_8,A_1$ there is no outer fusion of anything,
because $\mathrm{Aut}=W$.

## 3. (a) Orbit splitting: the exact fiber

**Theorem 2 (orbit-splitting formula).** Let $G=\mathrm{Aut}(\Phi)$,
$H=W$, $Q=G/H$, $\pi:G\to Q$, and let $X$ be any configuration (either
class, any $k$). Let $S=\mathrm{Stab}_G(X)$ and
$P_X=\pi(S)\le Q$. Then the $G$-orbit of $X$ is the disjoint union of
exactly

$$f_X=[Q:P_X]=\frac{|Q|}{|P_X|}$$

$H$-orbits, all of the same cardinality. Equivalently, for the quotient
maps $q_W:\mathcal C\to\mathcal C/W$, $q_{\mathrm{Aut}}:\mathcal
C\to\mathcal C/G$ on a configuration space $\mathcal C$, $q_{\mathrm{Aut}}$
factors as $q_{\mathrm{Aut}}=\bar\pi\circ q_W$ where
$\bar\pi:\mathcal C/W\to\mathcal C/G$, and the fiber
$\bar\pi^{-1}(\bar\pi([X]_W))$ has exactly $f_X$ points. Moreover $Q$
acts on $\mathcal C/W$ by $\gamma\cdot[X]_W=[gX]_W$ ($g$ any lift of
$\gamma$), the $Q$-orbit of $[X]_W$ is exactly that fiber, and the
stabilizer of $[X]_W$ in $Q$ is exactly $P_X$.

*Proof.* The $G$-orbit is $G/S$; its $H$-orbits are the double cosets
$H\backslash G/S$. Claim: $gX$ and $g'X$ lie in the same $H$-orbit iff
$\pi(g')\in\pi(g)P_X$. Indeed, $g'X=hgX$ for some $h\in H$ iff
$g^{-1}h^{-1}g'\in S$ after rearranging — precisely, $g'=hgs$ for some
$h\in H$, $s\in S$ — which implies $\pi(g')=\pi(g)\pi(s)\in\pi(g)P_X$.
Conversely, if $\pi(g')=\pi(g)\pi(s)$ for $s\in S$, then
$g's^{-1}g^{-1}\in\ker\pi=H$, so $g'=hgs$ with $h\in H$, and
$g'X=hgX$. Hence $H$-orbits in $G\cdot X$ are in bijection with the
cosets $\pi(g)P_X\subseteq Q$, i.e. with $Q/P_X$, giving $f_X=[Q:P_X]$.
Equal size: $\mathrm{Stab}_H(gX)=g\,\mathrm{Stab}_H(X)\,g^{-1}$ because
$H\triangleleft G$, so all $H$-orbits in $G\cdot X$ have cardinality
$|H|/|\mathrm{Stab}_H(X)|$. The statements about $\bar\pi$ and the
$Q$-action are restatements: $\gamma\cdot[X]_W=[X]_W$ iff $gX=wX$ for
some $w\in W$ iff $w^{-1}g\in S$ iff $\pi(g)\in P_X$. $\square$

**Corollary 3 (reading the formula).**

1. The $G$-orbit of $X$ does not split ($f_X=1$) iff $P_X=Q$, i.e. iff
   $\mathrm{Stab}_G(X)$ meets every outer coset. It splits maximally
   ($f_X=|Q|$) iff $P_X=1$, i.e. iff
   $\mathrm{Stab}_G(X)=\mathrm{Stab}_W(X)$: $X$ has no outer symmetry
   at all.
2. $f_X$ divides $|Q|$. For $Q=\mathbb Z/2$: $f_X\in\{1,2\}$. For
   $D_4$, $Q=S_3$: $f_X\in\{1,2,3,6\}$ according as
   $|P_X|\in\{6,3,2,1\}$.
3. An invariant is $G$-invariant iff it factors through
   $q_{\mathrm{Aut}}=\bar\pi\circ q_W$; hence every $G$-invariant is
   constant on each fiber of $\bar\pi$, and a *complete*
   $G$-invariant (e.g. Frame$_{\mathrm{all}}$, M022) identifies
   exactly the points of each fiber and nothing else. **That fiber —
   the position of $[X]_W$ inside its $Q$-orbit $Q/P_X$ in
   $\mathcal C/W$ — is exactly, and all, that $G$-invariant invariants
   lose.** Hist/Step2/Triple, being $G$-invariant but not known complete
   as $G$-invariants in general, may lose more (genuine collisions
   inside a $G$-orbit); that further loss is the separate open
   $J^*$-completeness question, not chirality loss.

**Maximal fibers, by type and class.** Since $f_X\le|Q|$, and the bound
is attained or not depending on class:

| Type | $|Q|$ | max $f_X$, subset tuples | max $f_X$, subsystem tuples | Attaining / near examples |
|---|---|---|---|---|
| $A_1$ | 1 | 1 | 1 | — |
| $A_n$, $n\ge2$ | 2 | **2** | **1** | subsets: ordered singleton simple roots $(\{\alpha_1\},\dots,\{\alpha_n\})$, stabilizer trivial, $P_X=1$. Subsystems: $-1\in\mathrm{Stab}_G(X)$ and $\pi(-1)=\tau$, so $P_X=Q$ always |
| $D_4$ | 6 | **6** | **6** | subsets: singleton simple roots, $k=4$. Subsystems: ordered triple $(\Xi_a,\Xi_b,\Xi_c)$, one $A_3$ from each triality family (§5.1), $k=3$: any $g$ fixing it componentwise preserves each family, so $\pi(g)=1$, $P_X=1$. Near: single $A_3$ $\Xi_a$, $k=1$, $P_X$ = order-2 stabilizer of family $a$, $f_X=3$ |
| $D_n$, $n\ge5$ odd | 2 | **2** | **1** | as $A_n$: $\tau=-w_0$, $-1$ forces $P_X=Q$ for subsystems |
| $D_{2m}$, $m\ge3$ | 2 | **2** | **2** | single $A_{2m-1,a}$ subsystem $\Xi_a$, $k=1$: $\tau\Xi_a=\Xi_b$ in the other $W$-orbit, so $P_X=1$, $f_X=2$ |
| $E_6$ | 2 | **2** | **1** | as $A_n$ |
| $E_7$, $E_8$ | 1 | 1 | 1 | $\mathrm{Aut}=W$ |

Remarks on the table. (i) The maxima for subset tuples use $k$ up to the
rank; no claim is made that the maximum is attained at $k=1$ in every
type (in $D_{2m}$ it is, by $\Xi_a$; in $D_4$ at $k=1$ the $A_3$ example
gives $f_X=3$). (ii) In $D_4$ all four values $1,2,3,6$ occur for subset
tuples: $6,3,1$ by the subsystem examples above (a subsystem tuple is
also a subset tuple), and $2$ by a finite-check example: with
$\sigma$ a triality 3-cycle, $w:(x_1,x_2,x_3,x_4)\mapsto(x_2,x_4,x_3,x_1)
\in W$, $g=w\sigma$, let $X$ be the ordered tuple of the four $g$-orbits
on $\Phi$ (each of size 6) as roles; then $g$ fixes $X$, so
$A_3\le P_X$, and exact enumeration over the 192 elements of $W(D_4)$
shows $\tau X$ is not $W$-equivalent to $X$ for $\tau$ a transposition
representative, so $P_X=A_3$ and $f_X=2$ (certificate, this note).
Whether $f_X=2$ occurs for *subsystem* tuples in $D_4$ is not asserted
here. (iii) $A_2$ is not exceptional: $Q=\mathbb Z/2$,
$(\{\alpha_1\},\{\alpha_2\})$ vs. $(\{\alpha_2\},\{\alpha_1\})$ is an
outer-fused subset pair ($f=2$), while every subsystem tuple has
$f=1$ (e.g. $\tau\{\pm\alpha_1\}=\{\pm\alpha_2\}=w_0\{\pm\alpha_1\}$).

## 4. (b) Minimal restoration beyond a complete $\mathrm{Aut}$-invariant

Fix a complete $G$-invariant $I_0$ (Frame$_{\mathrm{all}}$ is one).
Question: what is the least extra data $\lambda(X)$ such that
$(I_0,\lambda)$ is a complete $W$-invariant? Test one-bit sufficiency;
do not assume it.

**Theorem 4 (fiber-label optimality).** Let $\lambda$ be any
$W$-invariant label such that $(I_0,\lambda)$ separates $W$-orbits.
Then for every $G$-orbit $\mathcal O$ with fiber size $f$ (Theorem 2),
$\lambda$ takes at least $f$ distinct values on $\mathcal O$. And $f$
values suffice on $\mathcal O$: choosing a base $W$-orbit
$[X_0]_W$ in the fiber, the label "$\gamma P_{X_0}$, where
$X$ is $W$-equivalent to $gX_0$ for a lift $g$ of $\gamma\in Q$" is
well-defined, $W$-invariant, takes exactly $f$ values, and
$(I_0,\lambda)$ separates the fiber. Consequently a label with a fixed
alphabet separates all of $\mathcal C$ iff its alphabet has at least
$\max_X f_X$ symbols (maximum over the class in question), and that
many symbols suffice ($\mathcal C$ is finite; choose a basepoint in
each fiber). In bits, the per-orbit minimum is $\lceil\log_2 f\rceil$
and the global fixed-length minimum is $\lceil\log_2\max_X f_X\rceil$.

*Proof.* Lower bound: $I_0$ is constant on $\mathcal O$, which contains
$f$ distinct $W$-orbits; if $\lambda$ took fewer than $f$ values on
$\mathcal O$, two of those $W$-orbits would share $(I_0,\lambda)$ by
pigeonhole. Sufficiency: the fiber is the $Q$-orbit of $[X_0]_W$ with
stabilizer $P_{X_0}$ (Theorem 2), so $[X]_W$ in the fiber is
$\gamma\cdot[X_0]_W$ for a coset $\gamma P_{X_0}$ unique by
orbit–stabilizer; that coset is the label. It is $W$-invariant by
construction (it depends only on $[X]_W$ and the chosen basepoint), and
distinct points of the fiber get distinct cosets. $\square$

**Corollary 5 (one bit: where it suffices, where it provably does
not).**

- $Q=1$ ($A_1,E_7,E_8$): $f_X=1$ always. **Zero bits** needed; $I_0$ is
  already $W$-complete. Any chirality label is redundant.
- Subsystem tuples in $A_n$ ($n\ge2$), $D_n$ odd, $E_6$: $f_X=1$ always
  (§3 table). **Zero bits** needed beyond a complete $G$-invariant.
- $Q=\mathbb Z/2$ with split fibers occurring — subset tuples in $A_n$
  ($n\ge2$, including $A_2$), $D_n$ odd, $E_6$; subset and subsystem
  tuples in $D_{2m}$, $m\ge3$: max $f_X=2$. **Exactly one bit** is
  necessary (on a split fiber) and sufficient (as an abstract label).
- $D_4$: fibers of size $3$ (single $A_3$) and $6$ (ordered triple of
  families; singleton simple roots) occur already for subsystem tuples.
  **One bit does not suffice**: a 2-valued label cannot separate 3, let
  alone 6, $W$-orbits in one $G$-orbit (Theorem 4). The label needs
  $f_X$ values on that orbit — $3$ or $6$ in the examples, i.e.
  $\lceil\log_2 6\rceil=3$ bits fixed-length globally — and its natural
  form is a coset in $S_3/P_X$, not a sign. In particular the sign
  homomorphism $S_3\to\{\pm1\}$ (the only "one-bit" quotient) identifies
  the three $A_3$ families' $W$-orbits into at most two classes and
  cannot separate them.

So one-bit sufficiency is a theorem exactly in the $\mathbb Z/2$ split
cases, false in $D_4$, and vacuous (zero bits) where $f_X\equiv1$. Note
the distinction between *abstract* sufficiency and a *structured
realization* of the bit: Theorem 4's label is defined by choosing
basepoints. Whether a given structured statistic (detector, §5)
realizes the separating label is a further question, and in $D_{2m}$
that is precisely the open chirality problem.

**Canonicity: the label is a torsor point, not a canonical value.**
The fiber $\bar\pi^{-1}(\bar\pi([X]_W))$ is a $Q$-set isomorphic to
$Q/P_X$, but it has no canonical origin: identifying it with the coset
space $Q/P_X$ requires choosing a basepoint $[X_0]_W$ in the fiber, and
changing the basepoint by $\gamma$ relabels every point by the $Q$
action. There are two grades of choice:

1. *Per-orbit choice.* Choose a base $W$-orbit in each fiber
   independently (a section of $\bar\pi$). This achieves the minimal
   alphabet of Theorem 4 but is incoherent: flipping the basepoint in
   one $\mathbb Z/2$ fiber flips the bit there and nowhere else. The
   resulting label is a complete supplement with no structural meaning.
2. *Coherent choice.* Fix extra structure on $\Phi$ once, and let it
   label all fibers simultaneously. Two programme instances:
   - **A $W$-orbit of ordered simple bases.** Ordered simple bases are
     $g\Delta$, $g\in G$, with trivial stabilizer, so they form a
     $G$-torsor; their $W$-orbits are indexed by $W\backslash G\cong Q$
     — there are $|Q|$ of them (2 in the $\mathbb Z/2$ types, 6 in
     $D_4$, 1 in $E_7,E_8,A_1$). Choosing one $W$-orbit of bases is the
     chirality datum behind $J_\Phi$: $J_\Phi$ is the multiset of
     encodings against bases in the chosen $W$-orbit, it is
     $W$-complete (M022 Theorem 5), and replacing $\Delta$ by
     $\gamma\Delta$ replaces $J_\Phi(X)$ by the corresponding encoding
     of $\gamma^{-1}X$ — the labels are permuted by the $Q$-action,
     globally and coherently. The *collection*
     $\{J_{\gamma\Delta}:\gamma\in Q\}$ is canonical; any single member
     depends on the choice.
   - **A detector family $\mathcal F_a$** (§5.1): the pair
     $\{\mathcal F_a,\mathcal F_b\}$ is canonical in $D_{2m}$; choosing
     which one is "$a$" is the orientation choice, and swapping it
     swaps $\mathrm{Det}_a\leftrightarrow\mathrm{Det}_b$.

**Proposition 6 (no canonical separating label).** If $f_X\ge2$ for some
$X$, there is no label $\lambda$ that is simultaneously $W$-invariant,
separating on the fiber of $X$, and $G$-invariant (i.e. defined from
$\Phi$ alone with no extra choice, in the sense
$\lambda(gX)=\lambda(X)$ for all $g\in G$). Any separating supplement
must break the $G$-symmetry by an extra choice as above.

*Proof.* $G$-invariance forces $\lambda$ constant on the $G$-orbit of
$X$, in particular equal on the $f_X\ge2$ distinct $W$-orbits in its
fiber, contradicting separation. $\square$

This is the precise sense in which chirality is *relative*: the fiber
and its $Q$-action are canonical, the identity of "which point is
$0$" is not. $J_\Phi$ and DetectorFrame are structured, coherent,
complete realizations of the supplement (in their domains, §5) at the
cost of carrying far more than the minimal $f_X$ values; the minimal
label of Theorem 4 is a cardinality bound, not an algorithm, and no
efficiency claim attaches to computing it (choosing/comparing
basepoints is a canonization problem; M022's $J_\Phi$ uses $|W|$
encodings).

## 5. (c) Detector: criterion, and status classified

### 5.1 Definitions and where a split family exists

A **split probe family** is a $W$-orbit $\mathcal F_a$ of closed
subsystems $\Xi$ such that $\mathcal F_b:=\tau\mathcal F_a\ne\mathcal
F_a$ for $\tau$ representing a nontrivial outer coset. By M018
Theorem 3 (reproved in M022 §4.1), among irreducible simply-laced types
a split family of subsystems exists **iff $\Phi=D_{2m}$** ($m\ge2$):
in $A_n$ ($n\ge2$), $D_n$ odd, $E_6$, $\tau=-w_0$ fixes every subsystem
$W$-orbit; in $A_1,E_7,E_8$, $Q=1$. The programme family is the
$A_{2m-1}$ subsystems
$\Xi_\varepsilon=\{\varepsilon_u e_u-\varepsilon_v e_v:u\ne v\}$,
$\varepsilon\in\{\pm1\}^{2m}$, split by the parity of
$\#\{u:\varepsilon_u=-1\}$ (well-defined since $\varepsilon\sim-\varepsilon$
and $2m$ is even; $W$ preserves parity, an odd sign flip reverses it).
For $m\ge3$ these are exactly two $W$-orbits $\mathcal F_a,\mathcal
F_b$, each of size $2^{2m-2}$ ($D_6$: 16; $D_8$: 64), swapped by $\tau$.
For $D_4$ there are **three** $A_3$ families
$\mathcal F_a,\mathcal F_b,\mathcal F_c$, each of size 4 — $\mathcal
F_a,\mathcal F_b$ as above and $\mathcal F_c$ the coordinate subsystems
$\{\pm e_i\pm e_j:i,j\ne t\}$ — forming one $G$-orbit, permuted
faithfully by $Q=S_3$ (triality); the odd sign flip is the transposition
$(\mathcal F_a\,\mathcal F_b)$ fixing $\mathcal F_c$.

For a configuration $S$ with color fibers $\Phi_c$, $c\in\{0,1\}^k$, and
a probe family $\mathcal F$, define

$$\mathrm{Det}_{\mathcal F}(S)=
\Bigl\{\!\!\Bigl\{\bigl(|\Phi_c\cap\Xi|\bigr)_{c\in\{0,1\}^k}
:\Xi\in\mathcal F\Bigr\}\!\!\Bigr\},$$

the multiset of extended color-size vectors (equivalently the joint
distribution of fiber intersection sizes against probes), and
$\mathrm{DetectorFrame}_{\mathcal F}(S)=
\{\!\{\mathrm{Frame}_{\mathrm{all}}(S,\Xi):\Xi\in\mathcal F\}\!\}$ with
$\Xi$ appended as role $k+1$. Write $\mathrm{Det}_a,\mathrm{Det}_b$ for
$\mathcal F_a,\mathcal F_b$. $\mathrm{Det}_a$ is a projection of
DetectorFrame$_a$ (read color sizes off each Frame entry), and
DetectorFrame$_a$ determines Frame$_{\mathrm{all}}(S)$ (forget the last
role in each entry; every entry yields the same Frame$_{\mathrm{all}}(S)$
up to the $|\mathcal F_a|$ multiplicity). The converse projections do
not hold (§6, CE-D).

### 5.2 The detector criterion

**Theorem 7 (detector criterion).** Let $\Phi=D_{2m}$ ($m\ge2$),
$\tau$ an odd sign flip, $\mathcal F_b=\tau\mathcal F_a$. For every
configuration $S$ (either class):

1. $\mathrm{Det}_a(wS)=\mathrm{Det}_a(S)$ and
   $\mathrm{Det}_b(wS)=\mathrm{Det}_b(S)$ for $w\in W$;
2. $\mathrm{Det}_a(\tau S)=\mathrm{Det}_b(S)$ and
   $\mathrm{Det}_b(\tau S)=\mathrm{Det}_a(S)$;
3. hence $\mathrm{Det}_a$ separates the outer pair $\{S,\tau S\}$ iff
   $\mathrm{Det}_a(S)\ne\mathrm{Det}_b(S)$. Call $S$
   **chirality-zero** (for this probe family) if
   $\mathrm{Det}_a(S)=\mathrm{Det}_b(S)$, **chirality-nonzero**
   otherwise;
4. if $f_S=1$ (i.e. $\tau S$ is $W$-equivalent to $S$; equivalently
   $P_S$ contains the $\tau$ coset), then $S$ is chirality-zero
   automatically. Contrapositively, chirality-nonzero implies
   $f_S=2$ in $D_{2m}$, $m\ge3$: the pair genuinely splits and the
   detector sees it.

*Proof.* The entry of $\mathrm{Det}_a(gS)$ at probe $\Xi$ is
$(|(g\Phi_c)\cap\Xi|)_c=(|\Phi_c\cap g^{-1}\Xi|)_c$, so
$\mathrm{Det}_a(gS)=\mathrm{Det}_{g^{-1}\mathcal F_a}(S)$ for any
$g\in G$. For $g=w\in W$, $w^{-1}\mathcal F_a=\mathcal F_a$ since
$\mathcal F_a$ is a $W$-orbit, giving (1); for $g=\tau$,
$\tau^{-1}\mathcal F_a=\mathcal F_b$, giving (2). (3) is (2) restated.
(4): if $\tau S=wS$, then $\mathrm{Det}_b(S)=\mathrm{Det}_a(\tau S)
=\mathrm{Det}_a(wS)=\mathrm{Det}_a(S)$ by (2) then (1). $\square$

The same computation gives the general invariance principle: for any
probe family $\mathcal F$ (a $W$-orbit of probe configurations),
$\mathrm{Det}_{\mathcal F}$ and $\mathrm{DetectorFrame}_{\mathcal F}$
are invariant under $\mathrm{Stab}_G(\mathcal F)$, the stabilizer of
the family in $G$. A necessary condition for such a detector to be a
complete supplement (with $I_0$) is therefore that
$\mathrm{Stab}_G(\mathcal F)$ act on configurations no more coarsely
than $W$ does — in split cases, $\mathrm{Stab}_G(\mathcal F)=W$. It is
not in general sufficient for the *size* detector, because
$\mathrm{Det}$ is an aggregate projection (§5.3, §6 CE-D).

**When the detector provably works.** Beyond Theorem 7(4)'s
contrapositive, a usable sufficient condition is a **diagonal /
extremal entry**: if some intersection pattern
$(|\Phi_c\cap\Xi|)_c$, $\Xi\in\mathcal F_a$, is realized by no probe in
$\mathcal F_b$, then $\mathrm{Det}_a(S)\ne\mathrm{Det}_b(S)$ as
multisets. In particular, if some role $\Phi_i$ itself lies in
$\mathcal F_a$ (e.g. $S=(\Xi_a)$, an $A_{2m-1,a}$ role), the probe
$\Xi=\Phi_i$ gives the entry with $|\Phi_c\cap\Xi|=|\Phi_c|$ for
$c_i=1$ and $0$ for $c_i=0$; any $\Xi'\in\mathcal F_b$ realizing the
same entry would satisfy $|\Xi'\cap\Phi_i|=|\Phi_i|=|\Xi'|$, hence
$\Xi'=\Phi_i$, contradicting $\mathcal F_a\cap\mathcal F_b=\emptyset$.
So such $S$ is chirality-nonzero and $\mathrm{Det}_a$ separates
$\{S,\tau S\}$ (M022 §8.4 computes the $D_8$ $A_7$ instance exactly).
More generally any union of color fibers equal to a probe in
$\mathcal F_a$ gives a diagonal entry by the same argument.

**DetectorFrame provably works where the size detector is only
conjectured to.** For $D_{2m}$, $m\ge3$, Frame$_{\mathrm{all}}$ +
DetectorFrame$_a$ (indeed DetectorFrame$_a$ alone, since it determines
Frame$_{\mathrm{all}}(S)$) is a complete $W$-invariant for arbitrary
subset tuples (M022 Theorem 3). The proof uses what the size projection
throws away: a matching Frame entry
$\mathrm{Frame}_{\mathrm{all}}(S,\Xi_a)=
\mathrm{Frame}_{\mathrm{all}}(S,\Xi_b)$ produces an intertwining
$L'\in G$ fixing $S$ and carrying $\Xi_a$ to $\Xi_b$; with only two
outer cosets, $L'\in\tau W$, forcing $\tau S$ to be $W$-equivalent to
$S$. Size vectors determine no such $L'$, so completeness does **not**
descend from DetectorFrame to $\mathrm{Det}_a$. Likewise $J_\Phi$ is
complete in all types (M022 Theorem 5) with no probe family at all,
the chirality datum being the chosen $W$-orbit of bases (§4). The
three complete structured supplements — $J_\Phi$, DetectorFrame$_a$
($D_{2m}$, $m\ge3$), two-family DetectorFrame ($D_4$, §5.3) — are all
coherent choices in the sense of §4; none is canonical from $\Phi$
alone, and none is minimal in cardinality or claimed efficient.

### 5.3 The $D_4$ triality obstruction

In $D_4$, $\mathrm{Stab}_G(\mathcal F_a)$ projects onto the transposition
in $S_3$ fixing $a$ and swapping $b\leftrightarrow c$; it is strictly
larger than $W$ (index 2 over $W$, index 3 in $G$). By the invariance
principle, $\mathrm{Det}_a$ and DetectorFrame$_a$ are invariant under
that transposition coset, so **a single-family detector in $D_4$ is
insufficient, even as a supplement to a complete $G$-invariant**: for
$\Xi_b\in\mathcal F_b$, $\Xi_c\in\mathcal F_c$ related by that
transposition, Frame$_{\mathrm{all}}$, $\mathrm{Det}_a$, and
DetectorFrame$_a$ all agree on $(\Xi_b)$ and $(\Xi_c)$, but they lie in
different $W$-orbits (M022 §4.3; §6, CE-C). What $\mathrm{Det}_a$ does
see in $D_4$ is the partition $\{\{a\},\{b,c\}\}$ of the three families:
it separates $(\Xi_a)$ from $(\Xi_b)$ by the diagonal entry, and is
blind between $b$ and $c$. This is exactly the one-bit failure of
Corollary 5 in detector form: one family choice is one bit of
orientation, but $S_3$ fibers need up to 6 values.

Repairs, with their exact status: ordered DetectorFrame over two
families, $(\mathrm{DetectorFrame}_a,\mathrm{DetectorFrame}_b)$, or a
pair-probe DetectorFrame over $\mathcal F_a\times\mathcal F_b$, is
complete in $D_4$ (M022 §4.4; the matching argument now pins the family
permutation to the identity). The ordered *size* pair
$(\mathrm{Det}_a,\mathrm{Det}_b)$ removes the group obstruction
(its invariance group projects trivially to $S_3$) and separates the
three $A_3$ families, but its completeness as a supplement in general
is **not proved** — the aggregate-collision question remains, as in
$D_{2m}$, $m\ge3$. $J_\Phi$ needs no repair in $D_4$.

### 5.4 Status classification

Terminology, fixed for Table 3. **Complete**: separates all $W$-orbits
in the stated class (as supplement to a complete $G$-invariant $I_0$
where so marked; "alone" means without $I_0$). **Partial**: separates
some split pairs, provably or by certificate, but completeness is open
or it sees only part of the fiber structure. **Redundant**: no
chirality loss exists in that class ($f_X\equiv1$), so no supplement is
needed. **Insufficient**: provably fails to separate some pair it would
need to separate (counterexample in §6), or is undefined for the class.

**Table 3. Detector status by type and class.**

| Type / class | Chirality loss ($f_X$) | $\mathrm{Det}_a$ (size) as supplement to $I_0$ | $\mathrm{Det}_a$ alone | DetectorFrame$_a$ | Minimal abstract supplement |
|---|---|---|---|---|---|
| $A_1$, $E_7$, $E_8$, any class | none, $f\equiv1$ | **redundant** (no split family; none needed) | redundant | redundant | 0 bits |
| $A_n$ ($n\ge2$, incl. $A_2$), $D_n$ odd, $E_6$; **subsystems** | none, $f\equiv1$ | **redundant** (no split family exists; $\tau=-w_0$) | redundant | redundant | 0 bits |
| $A_n$ ($n\ge2$), $D_n$ odd, $E_6$; **subsets** | $f\le2$, split occurs | **insufficient / undefined**: no split subsystem family; any $\tau$-stable probe statistic is $G$-invariant and blind to the split (CE-A). $J_\Phi$ is the complete structured supplement | insufficient | undefined (no $\mathcal F_a$) | 1 bit |
| $D_{2m}$, $m\ge3$; subsets & subsystems | $f\le2$, split occurs | **partial / conjecturally complete, open**: separates $\{S,\tau S\}$ iff chirality-nonzero (Thm 7); diagonal cases proved; no chirality-zero split pair known, none proved impossible | **insufficient** (CE-D: equal $\mathrm{Det}_a$, not even $G$-equivalent) | **complete** (M022 Thm 3) | 1 bit |
| $D_4$; subsets & subsystems | $f\in\{1,2,3,6\}$ | **insufficient** (single family; CE-C). Ordered pair $(\mathrm{Det}_a,\mathrm{Det}_b)$: **partial / open** | insufficient | single family **insufficient** (CE-C); two-family / pair-probe **complete** (M022 §4.4) | up to 6 values (3 bits); 1 bit insufficient |

Two label caveats belong in this classification. First, per-role
$W$-class labels in $D_{2m}$ already carry chirality when a role itself
lies in a split class ($A_{2m-1,a}$ vs. $A_{2m-1,b}$): such labels are
not $G$-invariant, and they separate the diagonal examples without any
detector. The detector's distinctive work is *relative* chirality —
splitting of the tuple when every role class is $\tau$-stable — and
statements of the form "Hist/Step2/Triple/labels are blind" are exact
only with $\mathrm{Aut}$-class labels. Second, in the $\tau=-w_0$ types
an averaged probe statistic over a $\tau$-stable family can still be
defined and might add genuine-separation power, but it is a
$G$-invariant layer, not a chirality detector, and is not part of
$J^*$ as defined.

**Open, stated precisely.** Fix $m\ge3$ and the $A_{2m-1,a}$ probe
family $\mathcal F_a$ in $D_{2m}$ (other split probe families, or all
split families jointly, are different questions with the same shape).
*Detector chirality question:* for every ordered subsystem tuple $S$ in
$D_{2m}$ (any $k$) with $S$ not $W$-equivalent to $\tau S$, is
$\mathrm{Det}_a(S)\ne\mathrm{Det}_b(S)$? Equivalently: does a
chirality-zero split pair exist? By Theorem 7 this is exactly the
question whether $\mathrm{Det}_a$ is a complete supplement to a
complete $G$-invariant in $D_{2m}$, and, since Hist/Step2/Triple are
$G$-invariant, exactly whether $J^*$ separates outer pairs in $D_{2m}$
(up to the label caveat). **This is open.** Evidence is finite
certificates in searched domains only (M018: 190 outer pairs, 0
chirality-zero, as reported to this mission; M022: weak 0/1); no proof
of completeness is claimed here, and DetectorFrame's completeness does
not imply it (§5.2). A single chirality-zero split pair would falsify
$J^*$ completeness in $D_{2m}$ outright, since every other $J^*$ layer
agrees on an outer pair by invariance. The $D_4$ size-pair analogue
$(\mathrm{Det}_a,\mathrm{Det}_b)$ completeness is likewise open;
single-family $D_4$ detection is not open but disproved (CE-C).

## 6. Counterexamples for the failed layers

Each row is explicit; "equal" means the named layers take the same
value on the pair, and the pair is not $W$-equivalent (not even
$G$-equivalent where stated), so those layers cannot separate it.

| # | Pair | Layers that agree (fail) | Why not $W$-equivalent | What separates |
|---|---|---|---|---|
| CE-A | $A_n$ ($n\ge2$; $A_2$ included), $D_n$ odd, or $E_6$: $S=(\{\alpha_1\},\dots,\{\alpha_r\})$ ordered singleton simple roots vs. $\tau S=(\{\alpha_{\tau(1)}\},\dots)$ (subset tuples) | Hist, Step2, Triple, Frame$_{\mathrm{all}}$, every $G$-invariant | A $w\in W$ with $wS=\tau S$ would permute the simple roots, preserving the positive system, so $w=1\ne\tau$ (M022 §3) | $J_\Phi$; abstract 1-bit label. No subsystem detector exists |
| CE-B | $D_{2m}$, $m\ge3$ (e.g. $D_8$): $S=(\Xi_a)$, $\Xi_a\in\mathcal F_a$ an $A_{2m-1}$ subsystem, vs. $\tau S=(\Xi_b)$ | Hist, Step2, Triple, Frame$_{\mathrm{all}}$, $\mathrm{Aut}$-class labels | $\mathcal F_a,\mathcal F_b$ are distinct $W$-orbits; $f_S=2$ | $\mathrm{Det}_a$ (diagonal entry, Thm 7; exact $D_8$ values in M022 §8.4), DetectorFrame$_a$, $J_\Phi$, $W$-class label $A_{2m-1,a/b}$ |
| CE-C | $D_4$: $S=(\Xi_b)$, $\Xi_b\in\mathcal F_b$, vs. $S'=(\Xi_c)$, $\Xi_c\in\mathcal F_c$ a coordinate $A_3$, related by the transposition fixing $\mathcal F_a$ | Frame$_{\mathrm{all}}$, $\mathrm{Det}_a$, DetectorFrame$_a$ (single family) | Three distinct $W$-orbits $\mathcal F_a,\mathcal F_b,\mathcal F_c$; $f_S=3$ (M022 §4.3) | Two-family DetectorFrame, $(\mathrm{Det}_a,\mathrm{Det}_b)$ on this pair, $J_\Phi$; abstract label needs 3 values here |
| CE-D | $D_6$, $k=2$: $Y=\{\pm e_i\pm e_j:i,j\in\{1,2,3\}\}$, $S=(\{\pm(e_1+e_4),\pm(e_2+e_3)\},Y)$ vs. $S'=(\{\pm(e_2-e_3),\pm(e_4-e_5)\},Y)$ | $\mathrm{Det}_a$ (size) alone: identical multisets over the 16 $A_{5,a}$ probes (exact values in M022 §8.5); same color sizes $(46,10,2,2)$ | Not even $G$-equivalent: Hist differs (color-$(1,0)$ neighbor counts $(12,4,0,0)$ vs. $(16,0,0,0)$) | Hist, Frame$_{\mathrm{all}}$, DetectorFrame$_a$, $J_\Phi$. Shows $\mathrm{Det}_a$ alone is insufficient and completeness does not descend from DetectorFrame to size |
| CE-E | Partition quadruples, $k=4$, $N=48$, margins $(20,20,20,20)$, weight tables $x=[6,3,4,1,2]$, $y=[4,5,2,3,0]$ (CE3 of M018/M022) | Triple, block counts $B$, energy $E$, bispectrum and trispectrum | Non-conjugate partition configurations; Fourier sign flip at $1111$ invisible to spectra of order $\le4$ | Hist, Step2 (M021: Hist complete on partition families), Frame$_{\mathrm{all}}$, $J_\Phi$ |
| CE-F | Partition triples, $k=3$, $N=16$, margins $(6,6,6)$, $x=[4,2,2,2,2,2,2,0]$, $x'=[3,3,3,1,3,1,1,1]$ (CE2) | $H=(B,E)$: sizes, block counts, energy | Non-conjugate; sign flip at $111$ invisible to $|\hat x|$ and bispectrum | Hist, Triple/trispectrum, Frame$_{\mathrm{all}}$, $J_\Phi$ |

Reading of the table: CE-A/CE-B are pure chirality loss (Theorem 2,
$f=2$): the failing layers are $G$-invariant, so their failure is
forced by invariance, not by weakness of the statistic. CE-C is the
$S_3$ version ($f=3$) plus the single-family detector obstruction.
CE-D is the opposite failure: the detector statistic is too coarse as
an aggregate, losing genuine ($G$-orbit) information. CE-E/CE-F are
genuine-collision failures of individual $J^*$ layers inside a
$G$-orbit, on partition families where Hist is now known complete
(M021); they bound Triple and $H$ below Hist and are unaffected by
chirality. No explicit genuine Hist/Step2 collision outside partition
families is asserted; general $J^*$ completeness there remains open.

## 7. Complexity and generality

Cardinality minimality (Theorem 4) is not computational efficiency, and
no efficiency is claimed for any complete invariant here. Sizes, for
rank $r$, $k$ roles, $|\Phi|\sim r^2$ ($A_r$: $r(r+1)$; $D_r$:
$2r(r-1)$; $E_8$: 240):

- **Minimal abstract label:** $f_X$ values on the orbit of $X$
  ($\le2$ in $\mathbb Z/2$ types, $\le6$ in $D_4$, $1$ where redundant);
  $\lceil\log_2 f_X\rceil$ bits. Computing it requires deciding which
  point of the fiber $X$ occupies — a canonization/comparison task
  whose cost is not bounded here.
- **$J_\Phi$:** $|W|$ encodings, each $|\Phi|$ colored profiles of
  $k$ bits and $r$ inner products: $O(|W|\cdot|\Phi|(k+r))$ bits naive
  ($|W(E_8)|=696{,}729{,}600$). Individualization depth $r$,
  branching $|W|$; a completeness ceiling, not an algorithm (M022 §5,
  §11).
- **Frame$_{\mathrm{all}}$:** $\le|\Phi|^r$ entries (ordered independent
  root bases), each $O(|\Phi|(k+r))$ bits:
  $O(|\Phi|^{r+1}(k+r))$ bits naive, $\exp(O(r\log r))$ entries.
- **$\mathrm{Det}_a$ ($D_{2m}$):** $|\mathcal F_a|=2^{2m-2}$ entries,
  each a vector of $2^k$ intersection sizes: exponential in rank
  ($2^{r-2}$ probes) even before the $2^k$ color factor.
  DetectorFrame$_a$ multiplies a Frame entry cost by $|\mathcal F_a|$.
- **Hist/Step2/Triple:** polynomial in $|\Phi|$ at fixed $k$
  (Hist $O(|\Phi|2^k)$ entries, Triple $8^k$ entries independent of
  $|\Phi|$); their general completeness is open, and on outer pairs
  they are blind at any cost by invariance.

Generality: Theorems 2, 4, 6 are group-theoretic and hold for any
finite group $G$ with normal subgroup $W$ acting on any configuration
set, with $Q=G/W$; the root-system input is exactly Theorem 1 (the
table of $Q$, including $A_2$ in the $\mathbb Z/2$ row and $D_4$ as the
unique $S_3$ case), the subsystem collapse in $\tau=-w_0$ types, the
split-family classification (iff $D_{2m}$), and the explicit attaining
examples. Nothing here extends as stated to reducible $\Phi$ (where
$Q$ also permutes isomorphic components), to non-simply-laced types
(where diagram automorphisms interact with root lengths), to unordered
tuples (role permutations change stabilizers and fibers), or across
different ambient $\Phi$ without a chosen identification. Within the
stated scope — irreducible simply-laced, ordered tuples, fixed $k$,
subset vs. subsystem class named — the loss, the minimal supplement,
and the detector classification are exact as stated, with the single
open point being detector chirality in $D_{2m}$ (and its $D_4$ size-pair
analogue).

## 8. Proved vs. open, separated

**Proved here** (from stated hypotheses, standard facts and named
programme results cited): Theorem 1 ($Q$ table with ranges,
$\mathrm{Aut}=W\rtimes\Gamma_\Delta$, $A_2$ and $D_4$ included);
Theorem 2 (fiber size $f_X=[Q:P_X]$, $Q$-action on $\mathcal C/W$,
exact characterization of chirality loss); Corollary 3 and the maximal
fiber table by type and class, with attaining examples (singleton
simple roots; $A_{2m-1,a}$ in $D_{2m}$; ordered triple of triality
families and single $A_3$ in $D_4$; $-1$ forcing $f\equiv1$ for
subsystems in $\tau=-w_0$ types); Theorem 4 (fiber-label optimality,
lower bound and sufficiency); Corollary 5 (one bit necessary and
sufficient exactly in split $\mathbb Z/2$ cases, insufficient in $D_4$,
zero bits in $A_1,E_7,E_8$ and for subsystems in $\tau=-w_0$ types);
Proposition 6 (no canonical $G$-invariant separating label; coherent
choices = $W$-orbit of bases, detector family); Theorem 7
($\mathrm{Det}_a(\tau S)=\mathrm{Det}_b(S)$, separation iff
chirality-nonzero, chirality-zero automatic when $f_S=1$, diagonal
sufficient condition); the $D_4$ single-family obstruction and Table 3
classification, using M022's DetectorFrame completeness ($D_{2m}$,
$m\ge3$), two-family $D_4$ completeness, and $J_\Phi$ completeness,
and M021's partition completeness of Hist. Counterexamples CE-A–CE-F
as tabulated (CE-D/CE-E/CE-F exact values as computed in M018/M022;
the $D_4$ $f_X=2$ subset example by exact enumeration over
$|W(D_4)|=192$, this note).

**Open.** (1) Detector chirality in $D_{2m}$, $m\ge3$, for the
$A_{2m-1,a}$ probe family (equivalently $\mathrm{Det}_a$ as a complete
supplement there; equivalently $J^*$ on outer pairs in $D_{2m}$):
no chirality-zero split pair known in searched domains, none proved
impossible. Variants — other split families, all split families
jointly, the $D_4$ ordered size pair — are open in the same sense.
(2) General completeness of $J^*$ (Hist+Step2+Triple+Detector+labels)
outside partition families, and existence of a polynomial-size complete
$W$-invariant there. (3) Whether $f_X=2$ occurs for subsystem tuples in
$D_4$ (not asserted either way here). Efficiency of every complete
invariant named is unclaimed.

## References

Bourbaki, *Lie Groups and Lie Algebras*, Ch. IV–VI (root systems,
diagram automorphisms, $w_0$). Humphreys, *Reflection Groups and
Coxeter Groups*, §12. Weisfeiler–Leman 1968; Higman 1970 (coherent
configurations); Cai–Fürer–Immerman / Grohe (WL dimension,
individualization–refinement canonization). Borel–de Siebenthal 1949
(maximal-rank subsystems). Programme: M016 partition formulas and
CE1/CE2; M017 $J^*$ definitions and certificate; M018 THEORY018
(detector exists iff $D_{2m}$, layer invariance, CE3) and RECOVERY018;
M019–M020 moment machinery; M021 THEORY021 (Hist complete on partition
families, all margins); M022 THEORY022 (Frame$_{\mathrm{all}}$ =
$\mathrm{Aut}$-equivalence, subset counterexample, DetectorFrame in
$D_{2m}$ and its $D_4$ failure and two-family repair, $D_6$
Detector-size insufficiency, $J_\Phi$ complete $W$-invariant).
E8 Structural Atlas 1.0, DOI 10.5281/zenodo.25718183. Prior art is
classical throughout; novelty conditional. Ledger 84.
