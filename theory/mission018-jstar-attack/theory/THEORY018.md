# Mission 018, arm D — Theory: where J* can and cannot be complete

Crew 6088, 2026-12-28. Theory arm only; search arms A–C are separate and
nothing here pre-empts their certificates.

**Status labels.** **Theorem/Lemma/Proposition** = proved here from the
stated hypotheses (standard facts cited). **Certificate** = finite exact
computation, stated with its domain. **Conjecture/Open** = not proved.
Machinery is classical (Weisfeiler–Leman, Higman, coherent configurations,
bispectrum/trispectrum); novelty is conditional on the assembly and the
certificates, and no first/only or physics claim is made. Ledger stays 84;
Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183.

**Setup (M017 DEFINITIONS).** $\Phi$ irreducible simply-laced,
$\mathcal S=(\Phi_1,\dots,\Phi_k)$ ordered closed subsystems, color
$b\in\{0,1\}^k$ = membership pattern, $n(\rho,c)=\#\{\sigma\in\Phi_c:
(\rho,\sigma)=1\}$. $\mathrm{Hist}$ = per color $b$, the multiset of
histogram vectors $n(\rho,\cdot)$, $\rho\in\Phi_b$. $\mathrm{Step2}$ =
multiset over roots of (color, histogram, neighbor counts into 1-WL
refined classes). $\mathrm{Triple}$ = $T_{abc}=\sum_{\rho\in a,\sigma\in
b,\tau\in c}(\rho,\sigma)(\sigma,\tau)(\tau,\rho)$, Möbius-equivalent to
$\{\operatorname{tr}(G_IG_JG_K)\}$. Detector: multiset over $\Xi$ in a
split $W$-orbit family $\mathcal F_a$ (outer image $\mathcal F_b$) of the
extended color-size vector of $(\mathcal S,\Xi)$. Labels: Weyl class per
role. $J^*=(\text{labels},\mathrm{Hist},\mathrm{Step2},\mathrm{Triple},
\text{Detector where defined})$. M017 certificate: $J^*$ separates all
1,763 M015 energy-collision classes (83 pooled by labels; 301 genuine by
Hist+Step2+Triple, alone 114/120/280; 1,379 outer-fused D6 by detector)
and CE1/CE2 with padding by Hist. General completeness is open. This note
attacks it theoretically.

**Headline results of this arm.**

1. **Recovery theorem (coordinator, `theory/RECOVERY018.md`, cited not
   reproved).** In partition families, if $\max_\alpha x_\alpha\ge2$
   then Hist alone determines $x$ up to per-bit flips, in both A- and
   D-models. The exact remaining partition case is *binary* tables
   ($x_\alpha\in\{0,1\}$, $N\le2^k$). **Theorem 1 below (this arm)**
   then shows Hist is also complete on binary tables unless at least
   two margins are near-half, $|N-2s_i|=2$; the surviving obstruction
   locus is explicit (§1).
2. **Theorem 2 (sign-flip classification).** A Fourier sign flip
   preserving $B$ (hence $H$) is exactly a solution of the triple
   constraints (T3); preserving Triple/trispectrum adds the quadruple
   constraints (T4). With margins fixed, $t_\chi=1$ is forced for every
   $\chi$ in the support of weight $\le 3$ under (T3)+(T4). Nontrivial
   flips invisible to $B$, $E$, and Triple exist for every $k\ge4$
   (explicit CE3 below); Hist and Step2 separate all of them unless both
   tables are binary.
3. **Theorem 3 (detector exists only in $D_{2m}$).** Among irreducible
   simply-laced types, a split $W$-orbit family of subsystems exists if
   and only if $\Phi=D_{2m}$ ($m\ge2$; $D_4$ triality is the richer
   case). In $A_n$, $D_{2m+1}$, $E_6$ the diagram automorphism is $-w_0$,
   so it never fuses subsystem tuples and no detector is defined *or
   needed* for outer fusion; in $E_7,E_8$ Out is trivial.
4. **Proposition 4 (layer redundancy/incomparability).** Step2 determines
   Hist (marginal), so Hist is redundant in $J^*$ as stated; $B,E$ and
   covariance are redundant given Hist. Step2 and Triple are incomparable
   (M017 certificate), and some non-Aut-invariant layer is *necessary* in
   principle wherever outer fusion occurs (theorem, not just certificate).

## 1. Partition families: the binary case is the whole question

Partition setup as in M016: $N$ atoms, blocks $S_i$, $|S_i|=s_i$, pattern
table $x_\alpha=\#\{\text{atoms of pattern }\alpha\}$, $\alpha\in
\{0,1\}^k$, margins $\sum_{\alpha_i=1}x_\alpha=s_i$. A-model
$\Phi_i=A_{s_i-1}+A_{N-s_i-1}$ in $A_{N-1}$; D-model
$\Phi_i=D_{s_i}+D_{N-s_i}$ in $D_N$. With no $s_i=N/2$, $x$ is an exact
$W$-orbit invariant and outer automorphisms do not fuse these orbits
(M016 §5); $x\ne y$ with equal margins are non-conjugate. Histograms are
written in difference coordinates $e$ (neighbor color $\mathbf1-e$); for
a root with atom patterns $(\alpha,\beta)$, $d=\alpha\oplus\beta$,
$$
h_{\alpha,\beta}(e)=x_{\alpha\oplus e}+x_{\beta\oplus e}
-2[e=0]-2[e=d]\qquad\text{(A-model, M016).}
$$

**Recovery theorem (coordinator, `theory/RECOVERY018.md`).** If
$\max_\alpha x_\alpha\ge2$, Hist alone determines $x$ up to flips in
both models; $J^*$ is complete on partition configurations with a
repeated pattern, for every $k$ and all margins. We cite this and do not
reprove it. Consequences used below: CE1/CE2 and paddings are separated
by Hist as a theorem; the M017 adversarial search over random tables
($\max x_\alpha\ge2$ with overwhelming probability) could not have found
a Hist collision and says almost nothing about the remaining locus; for
$N>2^k$ Hist is complete on partition families unconditionally.

*Correction to RECOVERY018 Lemma D (conclusion unaffected).* As stated
there, $h_D(e)=2h_A(e)+2[e=d]$, counting the two roots supported on the
same atom pair $\{u,v\}$ other than $\pm\rho$ as plus-neighbors. Those
roots, $s_ue_u-s_ve_v$ and its negative, have inner product $0$ with
$\rho=s_ue_u+s_ve_v$, not $1$, so under the M017 definition
$n(\rho,c)=\#\{\sigma\in\Phi_c:(\rho,\sigma)=1\}$ they do not count.
Direct enumeration (e.g. $N=4$, $x\equiv1$, $d\ne0$: $h_D$ has entries
$4,4$ where $2h_A+2\delta_d$ predicts an extra $2$ at $e=d$) and the
M016 count both give
$$
h_D(e)=2h_A(e)\quad\text{per root,}
$$
with each A-model ordered pair corresponding to $4$ D-model sign roots,
so $\mathrm{Hist}_D$ and $\mathrm{Hist}_A$ determine each other exactly
as RECOVERY018 concludes; only the $+2\delta_d$ term (and the $d=0$
constant $-6[e=0]$, which should be $-8[e=0]$) needs fixing there.
Everything below is stated in the A-model and transfers verbatim.

### The binary case: exact reduction to sign flips

Remaining case: $x_\alpha\in\{0,1\}$ for all $\alpha$, i.e.
$A=\operatorname{supp}x\subseteq\{0,1\}^k$, $N=|A|\le2^k$. Then the
$d=0$ fiber is empty. For $d\ne0$ the fiber $b=\mathbf1-d$ contains, for
each ordered pair $\alpha,\alpha\oplus d\in A$, the vector
$$
v_{\alpha,d}(e)=\mathbf1_A(\alpha\oplus e)+\mathbf1_A(\alpha\oplus d\oplus e)
-2\delta_{e0}-2\delta_{ed},
$$
the sum of two translates of $\mathbf1_A$ at distance $d$. One such
vector determines $B=A\oplus\alpha$ only up to *$d$-switching*: for each
pair $\{e,e\oplus d\}$ it gives $\mathbf1_B(e)+\mathbf1_B(e\oplus d)\in
\{0,1,2\}$, and the value $1$ does not say which endpoint lies in $B$.
This is the Godsil–McKay/Seidel switching ambiguity, one fiber at a
time; the question is whether the simultaneous switching constraints
over all $d$ and all $\alpha\in A\cap(A\oplus d)$, plus fixed margins,
force $A$ up to translation.

**Proposition 1 (reduction).** If binary tables $x\ne y$ with equal
margins ($s_i\ne N/2$) have $\mathrm{Hist}(x)=\mathrm{Hist}(y)$, then
$y$ is obtained from $x$ by a nontrivial Fourier sign flip: with
$\hat x(\chi)=\sum_\alpha(-1)^{\chi\cdot\alpha}x_\alpha$ and
$S=\{\chi:\hat x(\chi)\ne0\}$, one has $|\hat y|=|\hat x|$,
$\hat y(\chi)=t_\chi\hat x(\chi)$ on $S$ for signs $t_\chi\in\{\pm1\}$
with $t_0=1$, $t_{e_i}=1$, $t\not\equiv1$, and $t$ satisfies the triple
constraints (T3) of §2. The same holds with Step2 in place of Hist, and
with Triple added it also satisfies (T4).

*Proof.* Hist determines $B$ (coordinate sums, M017 Theorem 1), $B$ with
sizes is equivalent to the bispectrum
$\hat x(\chi)\hat x(\psi)\hat x(\chi\oplus\psi)$ (M016 Lemma 4), and
$\chi=\psi$, third factor $\hat x(0)=N>0$ gives $|\hat x|$; margins give
$\hat x(e_i)=N-2s_i=\hat y(e_i)\ne0$. The rest is §2. Step2 determines
Hist (Proposition 4), and Triple adds (T4) by §2. $\square$

So partition completeness of $J^*$ is *equivalent* to a concrete
arithmetic statement: **no two distinct binary tables with equal margins
($s_i\ne N/2$) are related by a sign flip satisfying (T3) [Hist], resp.
(T3)+(T4) [Hist+Triple], with equal Hist [resp. Hist and Step2].** Note
(T3) alone does not give Hist equality — Hist is strictly more data than
$B$ — so a binary sign-flip pair satisfying (T3) is necessary but not
sufficient for a counterexample; its Hist must still be checked.

**Certificates (this arm).** (i) Exhaustive binary $k\le4$: all subsets
$A\subseteq\{0,1\}^k$, $k=3,4$, $N\ge2$, no margin $s_i=N/2$, grouped by
$(N,\text{margins},\mathrm{Hist})$ — **zero** Hist collisions between
non-translate tables (36,848 keys at $k=4$); grouping by
$(N,\text{margins},\text{bispectrum})$ also gives zero, so even $B$ is
complete on binary tables at $k\le4$ with these margins. (ii) Quadratic
binary tables at $k=5$: all $2^{16}$ quadratic-plus-affine functions,
zero-sets and one-sets, margins $\ne N/2$ — binary $B$-collisions
(non-translate, equal margins, equal bispectrum) **do** exist at $k=5$
(864 first-representative pairs in each of the zero/one families;
example margins $(6,6,6,6,6)$, $N=16$, $\hat x$ supported on 16
characters with values $\pm4$, sign flips at weights $3,3,3,5$), and
Hist separates every one of them (Hist-equal count $0$). So $B$/$H$
fails on binary tables at $k=5$ while Hist does not, in this family —
consistent with Theorem 1 below, since $|N-2s_i|=4\ne2$ there.

### Hist character moments: binary completeness off a near-half locus

The switching ambiguity is resolved by moments of Hist, not by any
single vector. For a character $\chi$ write
$L_\chi(v)=\sum_e(-1)^{\chi\cdot e}v(e)$. For binary $x$ and a root
vector $v_{\alpha,d}$ with $\chi\cdot d=0$,
$$
L_\chi(v_{\alpha,d})
=2\bigl[(-1)^{\chi\cdot\alpha}\hat x(\chi)-2\bigr],
$$
directly from the histogram formula (the two translates contribute
$(-1)^{\chi\cdot\alpha}\hat x(\chi)$ each when $\chi\cdot d=0$; the
corrections contribute $-4$). Hence Hist determines, for every
$I\subseteq[k]$ and exponents $p_i\ge1$, the moment
$$
M(I,\psi;p)=\sum_{d\in H_I\setminus\{0\}}(-1)^{\psi\cdot d}
\sum_\alpha x_\alpha x_{\alpha\oplus d}
\prod_{i\in I}\bigl[(-1)^{\alpha_i}\hat x(e_i)-2\bigr]^{p_i},
\qquad H_I=\{d:d_i=0\ \forall i\in I\},
$$
as $\sum_{d}(-1)^{\psi\cdot d}\sum_{\text{roots in fiber }d}
\prod_{i\in I}(L_{e_i}(v)/2)^{p_i}$ (ordered roots; empty fibers
contribute $0$). Expanding
$[s\alpha_i-2]^{p_i}=A_{i,p_i}+sB_{i,p_i}$ ($s=\pm1$,
$\alpha_i=\hat x(e_i)=N-2s_i$) and Fourier-transforming over $H_I$
(aliasing over $\operatorname{span}\{e_i:i\in I\}$) gives the exact
identity, verified numerically on random binary tables,
$$
M(I,\psi;p)+\sum_{J\subseteq I}c_J(p)\,\hat x(e_J)
=2^{-|I|}\sum_{J\subseteq I}c_J(p)
\sum_{\theta\in\operatorname{span}(e_I)}
\hat x(\psi\oplus\theta)\,\hat x(\psi\oplus\theta\oplus e_J),
$$
where $c_J(p)=\prod_{i\in J}B_{i,p_i}\prod_{i\in I\setminus J}A_{i,p_i}$
and the added sum is the $d=0$ term. Now fix $\chi\in S$ of weight
$r\ge3$, $j_0\in\operatorname{supp}\chi$, $I=\operatorname{supp}\chi
\setminus\{j_0\}$, $\psi=\chi$. Every character appearing on the right
is a sub-character of $\chi$; a factor equals $\chi$ only for
$(\theta,J)=(0,J\ne\emptyset)$ or $(e_J,J\ne\emptyset)$, and all other
factors have weight $<r$. So, inductively assuming $t_\theta=1$ for all
sub-characters $\theta$ of $\chi$ of weight $<r$ (base: weights $\le2$
by (T3), since Hist determines $B$), the identity reads
$$
M(I,\chi;p)=\text{(known from }|\hat x|,\text{ margins, lower signs)}
+\hat x(\chi)\,Q_{\chi,j_0}(p),
$$
$$
Q_{\chi,j_0}(p)=2^{1-|I|}\sum_{\emptyset\ne J\subseteq I}
c_J(p)\,\hat x(\chi\oplus e_J).
$$
If $Q_{\chi,j_0}(p)\ne0$ for some $p$, Hist equality forces
$\hat y(\chi)=\hat x(\chi)$, i.e. $t_\chi=1$. The coefficient vectors
$c(p)$, $p\in\{1,2\}^I$, form the Kronecker product over $i\in I$ of
the $2\times2$ matrices $(A_{i,p},B_{i,p})_{p=1,2}$, whose determinant
is $\alpha_i(4-\alpha_i^2)$. Since $\alpha_i\ne0$ (no margin $N/2$),
this is invertible iff $\alpha_i\ne\pm2$ for every $i\in I$; and then
$Q_{\chi,j_0}(p)=0$ for all $p$ would force
$\hat x(\chi\oplus e_J)=0$ for all $J\ne\emptyset$, contradicting the
$J=I$ term $\hat x(e_{j_0})=\alpha_{j_0}\ne0$. Therefore:

**Theorem 1 (binary Hist completeness, margin-generic).** Let $x,y$ be
binary tables with equal margins, $s_i\ne N/2$, and
$\mathrm{Hist}(x)=\mathrm{Hist}(y)$ (A- or D-model). Call coordinate
$i$ *bad* if $|N-2s_i|=2$ (margin $(N\pm2)/2$). Then $t_\chi=1$ for
every $\chi\in S$ whose support contains at most one bad coordinate
(weight induction on sub-characters, as above; weights $\le3$ are in
fact unconditional: at weight $3$, either a weight-2 sub-character lies
in $S$ and (T3) forces $t_\chi=1$, or the $p=(1,\dots,1)$ moment has
$Q$ equal to a product of margins, nonzero). In particular, **if no
margin satisfies $|N-2s_i|=2$, Hist determines a binary table exactly**
(given margins; up to flips without), and with RECOVERY018, Hist is
complete on all partition families with no near-half margin.

**The surviving obstruction locus (exact).** A binary Hist collision
with equal margins $s_i\ne N/2$ must have a sign flip $t_\chi=-1$ at
some $\chi\in S$ of weight $r\ge4$ whose support contains **at least
two bad coordinates**, with no (T3) decomposition
$\chi=a\oplus b$, $a,b\in S$ of lower weight (else (T3) + induction
forces $t_\chi=1$), and with $Q_{\chi,j_0}(p)=0$ for every
$j_0\in\operatorname{supp}\chi$ and every exponent vector $p$ — the
moment equations are necessary conditions, and at a bad coordinate
$\alpha_i=\pm2$ one has $B_{i,p}/A_{i,p}=-\alpha_i/2$ for all $p$, so
the Kronecker system genuinely loses rank there. For $J^*$ one needs in
addition (T4) (no quadruple decomposition either) and Step2 equality.
Whether Step2 kills this locus is open: Step2 determines strictly more
moments (neighbor counts into refined classes give three-root
correlation data with more coefficient freedom than the
$L_{e_i}$-moments above), but no proof is claimed. Likewise, replacing
a bad coordinate $e_i$ in the moment by a weight-2 character
$e_i\oplus e_\ell$ with $\hat x(e_i\oplus e_\ell)\notin\{0,\pm2\}$
restores rank in some cases; a binary counterexample must avoid all
such rescues and still realize both tables as $0/1$ — a strong
arithmetic condition, but not yet an impossibility.

**Conjecture P (narrowed).** Hist is complete on binary partition
tables in general; equivalently the locus above is empty. Evidence:
RECOVERY018 (non-binary), Theorem 1 (binary, no near-half margins),
$k\le4$ exhaustive (even for $B$), $k=5$ quadratic family ($B$ fails,
Hist separates all 1,728 first-representative collision pairs).
Falsifier: two binary tables, equal margins with at least two
near-half coordinates in the flipped support, equal Hist (plus Step2
and (T4) to falsify $J^*$ in the A-model, where no detector exists).
Arm A/B searches should target near-half margins
$s_i=(N\pm2)/2$ at $k\ge5$; generic-margin binary search is now
provably futile for Hist collisions.

## 2. Sparse Fourier sign flips: exact constraint classification

Let $x,y$ be tables (not necessarily binary) with equal $N$ and margins,
$s_i\ne N/2$, $|\hat y|=|\hat x|$, support $S$, sign ratio
$t_\chi=\hat y(\chi)/\hat x(\chi)\in\{\pm1\}$ on $S$. Then $t_0=1$ and
$t_{e_i}=1$ for all $i$ (margins fix $\hat x(e_i)=N-2s_i\ne0$ exactly,
not just in magnitude). Write $u_\chi\in\mathbb F_2$, $t_\chi=(-1)^{u_\chi}$.

**Theorem 2 (constraint classification).**

- **(T3) $B$/$H$ level.** $B(x)=B(y)$ iff
  $t_\chi t_\psi t_{\chi\oplus\psi}=1$ whenever
  $\chi,\psi,\chi\oplus\psi\in S$; equivalently
  $u_\chi+u_\psi+u_{\chi\oplus\psi}=0$ for all such triples. Any such
  flip also preserves $E$, hence $H$: $E$ factors through autocorrelation
  (magnitudes) and cubic correlation $T_d$, and
  $\widehat T_\chi=\hat x(\chi)\,2^{-k}\sum_\psi\hat x(\psi)
  \hat x(\chi\oplus\psi)$, whose every nonzero term
  $\hat x(\chi)\hat x(\psi)\hat x(\chi\oplus\psi)$ is (T3)-invariant.
- **(T4) Triple/trispectrum level.** Given $|\hat y|=|\hat x|$, the
  trispectrum $\hat x(\chi)\hat x(\psi)\hat x(\xi)
  \hat x(\chi\oplus\psi\oplus\xi)$ is preserved iff
  $t_\chi t_\psi t_\xi t_{\chi\oplus\psi\oplus\xi}=1$ whenever all four
  characters lie in $S$. In the partition model this is the condition
  for preserving the Triple layer, by the M017 expansion identifying
  Triple-type data with 4-point correlation/trispectrum (used here as a
  cited lemma; the sign condition itself is exact for the trispectrum).
- **Hist/Step2 level.** If $\max x_\alpha\ge2$ or $\max y_\alpha\ge2$
  and Hist (hence Step2) agrees, then $t\equiv1$ and $x=y$
  (RECOVERY018).
  A nontrivial sign flip preserving Hist or Step2 must have **both
  tables binary** and satisfy (T3); by Theorem 1 the flipped character
  must moreover have weight $\ge4$ and contain at least two near-half
  coordinates $|N-2s_i|=2$. Preserving $J^*$ in the A-model requires in
  addition (T4) and equal Step2.
- **Low weights are forced.** Under (T3), $t_\chi=1$ for every
  $\chi\in S$ of weight $\le2$ ($e_i\oplus e_j$ relation). Under
  (T3)+(T4), $t_\chi=1$ for every $\chi\in S$ of weight $\le3$
  ($e_i\oplus e_j\oplus e_\ell$ relation). A flip invisible to $B$ and
  Triple must therefore be supported on characters of weight $\ge4$
  whose short relations avoid $S$: precisely, $u$ is a nonzero vector in
  the kernel of the (T3)+(T4) relation system on $S$ with
  $u_0=u_{e_i}=0$ — a finite $\mathbb F_2$-linear condition on $S$ alone,
  decidable before any table is constructed.

*Proof sketch.* (T3): $B$ $\Leftrightarrow$ bispectrum (M016 Lemma 4);
equality of bispectra with equal magnitudes is exactly the displayed
sign condition (terms with a zero factor vanish on both sides). (T4) is
the same argument one order up. Low weights: apply (T3) to
$(e_i,e_j)$ and (T4) to $(e_i,e_j,e_\ell)$ using $t_{e_i}=1$. $\square$

**CE2 revisited.** $k=3$, $S=\{0,e_1,e_2,e_3,111\}$, $t_{111}=-1$:
(T3) holds because $111\oplus e_i$ has weight 2, outside $S$; (T4)
fails via $(e_1,e_2,e_3,111)$. So Triple/trispectrum sees the CE2 sign
(M017), and Hist sees it because $\max x_\alpha=4\ge2$.

**CE3 (new explicit example; Triple-blind sign flip, $k=4$).** Support
$S=\{0,e_1,e_2,e_3,e_4,1111\}$, $t_{1111}=-1$, all other $t=1$. (T3)
holds ($1111\oplus e_i$ has weight 3 $\notin S$; $e_i\oplus e_j$ has
weight 2 $\notin S$) and (T4) holds (a relation
$\chi\oplus\psi\oplus\xi=1111$ with $\chi,\psi,\xi\in S$ needs either
three distinct $e_i$'s, summing to weight 3, or a repeated $1111$,
giving $t_{1111}^2=1$). The first spectrum order that detects
$t_{1111}$ is $k+1=5$, via $(1111,e_1,e_2,e_3,e_4)$. Realization with
$N=48$, margins $s_i=20$ (so $\hat x(e_i)=8$), $\hat x(1111)=\pm16$:
tables depending only on weight $w=|\alpha|$,
$$
x:\ [6,3,4,1,2]\quad\text{by weight }w=0,1,2,3,4;\qquad
y:\ [4,5,2,3,0],
$$
i.e. $x_\alpha=2^{-4}\bigl[48+8\sum_i(-1)^{\alpha_i}
+16(-1)^{\sum\alpha_i}\bigr]$ and $y$ with $-16$. Verified exactly
(M017 partition layer code): equal sizes, $B$, $E$, bispectrum and
trispectrum; Hist and Step2 differ, as RECOVERY018 requires
($\max x_\alpha=6$). In root terms this is a $B$/$E$/Triple collision of
partition quadruples in $A_{47}$ (types $A_{19}+A_{27}$ four times) and
in $D_{48}$ ($D_{20}+D_{28}$ four times, maximal-rank), separated by
Hist/Step2. Padding $x+t\mathbf1$ gives infinite families. The same
support $\{0,e_1,\dots,e_k,\mathbf1\}$ works for every $k\ge4$ at the
sign level; realizability by nonnegative integer tables is a separate
arithmetic check per $k$ (done above for $k=4$).

**Realizability is the real constraint.** Theorem 2 classifies sign
patterns, not tables. A sign flip produces a table iff the inverse
transform $y_\alpha=2^{-k}\sum_\chi t_\chi\hat x(\chi)(-1)^{\chi\cdot
\alpha}$ is a nonnegative integer for every $\alpha$; parity
($\hat x(\chi)\equiv N\bmod 2$), Parseval
($\sum_\chi\hat x(\chi)^2=2^k\sum_\alpha x_\alpha^2$; for binary $x$,
$=2^kN$), and $|\hat x(\chi)|\le N$ all constrain sparse supports.
In particular a *binary* table with $e_i\in S$ for all $i$ and a second
binary table related by a (T3)+(T4) flip is a strong arithmetic object:
Boolean functions with sparse Fourier support are rigid (dictator- and
subspace-like examples all have some margin $N/2$, which is excluded).
Classifying binary sparse-support tables with all $e_i\in S$ is the
cleanest theoretical route to Conjecture P, and its failure — one
explicit binary pair — is the cleanest falsification route for $J^*$ on
partition families. Arm B's sign-flip search should be read against
exactly this dichotomy.

## 3. Detector: where it exists, what it adds, how it can collide

Recall $\mathcal F_a$ is a single $W$-orbit of subsystems $\Xi$ (of some
fixed type) whose image under an outer automorphism $\tau$ is a
*different* $W$-orbit $\mathcal F_b=\tau\mathcal F_a$, and
$D_a(\mathcal S)$ is the multiset over $\Xi\in\mathcal F_a$ of the
extended color-size vector of $(\mathcal S,\Xi)$ — equivalently the joint
distribution, over $\Xi\in\mathcal F_a$, of
$(|\Phi_b\cap\Xi|)_{b\in\{0,1\}^k}$.

**Theorem 3 (split families exist iff $\Phi=D_{2m}$).** Let $\Phi$ be
irreducible simply-laced. A split $W$-orbit family of closed subsystems
exists if and only if $\Phi=D_{2m}$ for some $m\ge2$.

*Proof.* Subsystems are negation-symmetric: $-\Xi=\Xi$. The longest
element $w_0$ acts on simple roots by $w_0(\alpha_i)=-\alpha_{\tau(i)}$
where $\tau$ is the diagram automorphism; hence $-w_0$ represents $\tau$
whenever $\tau$ is nontrivial and $w_0\ne-1$, namely for $A_n$ ($n\ge2$),
$D_{2m+1}$, and $E_6$. For those types $\tau(\Xi)=-w_0(\Xi)=w_0(\Xi)$ for
every subsystem $\Xi$, so every subsystem $W$-orbit is $\tau$-stable: no
split family. The same argument applied role-by-role shows
$\tau(\mathcal S)$ is $W$-conjugate to $\mathcal S$ for *every* ordered
subsystem tuple in $A_n$, $D_{2m+1}$, $E_6$ — outer fusion of subsystem
configurations does not occur there at all, so no detector is needed.
For $E_7,E_8$ (and $A_1$) Out is trivial and $w_0=-1$. Remaining:
$D_{2m}$, where $w_0=-1$ and $\tau$ is the odd sign flip. There
$A_{2m-1}$ subsystems $\Xi_\varepsilon=\{\varepsilon_ue_u-
\varepsilon_ve_v:u\ne v\}$, $\varepsilon\in\{\pm1\}^{2m}$, fall into two
$W$-orbits distinguished by the parity of $\#\{u:\varepsilon_u=-1\}$
(well-defined since $\varepsilon$ and $-\varepsilon$ give the same
$\Xi$ and $2m$ is even; $W$ = even sign flips + permutations preserves
parity, $\tau$ reverses it). Each orbit has $2^{2m-2}$ members (D6:
$16$, matching M017's $A5_a$ family). $D_4$ is included, with Out $=S_3$
(triality) permuting three $A_3$ families. $\square$

**Consequences and limits.**

- **Where undefined, and why that is fine.** In $A_n$, $D_{2m+1}$, $E_6$,
  $E_7$, $E_8$ the detector is undefined *as a chirality*: there is no
  $\mathcal F_b\ne\mathcal F_a$. But by Theorem 3 there is also no outer
  fusion to detect (in $E_7/E_8$ because Aut $=W$ up to the central $-1$,
  which fixes every subsystem). The outer proviso of M014–M016 is
  therefore *exactly* a $D_{2m}$ phenomenon for subsystem tuples, not a
  uniform caveat across types. Genuine (non-outer) collisions in
  $E_6/E_7/E_8/A_n$ must be separated by labels/Hist/Step2/Triple alone;
  no detector rescue is available or definable there. (An averaged probe
  over a $\tau$-stable family could still be defined in those types and
  might add genuine-separation power, but it would be an Aut-invariant
  layer, not the M017 detector, and it is not part of $J^*$.)
- **What it adds beyond labels.** Labels record the $W$-class of each
  role $\Phi_i$ separately; if a role itself lies in a split class
  ($A_{2m-1,a}$ vs $A_{2m-1,b}$), the label already carries that role's
  chirality. The detector carries the chirality of the *relative
  position* of the whole tuple when every role class is $\tau$-stable:
  $D_a(\tau\mathcal S)=D_b(\mathcal S)$ (M017 Theorem 2), so the detector
  separates the outer pair $\{\mathcal S,\tau\mathcal S\}$ if and only if
  $D_a(\mathcal S)\ne D_b(\mathcal S)$ — the intersection-size
  distribution of the color fibers against $\mathcal F_a$ probes differs
  from that against $\mathcal F_b$ probes. It is a joint statistic over
  all fibers simultaneously, not a per-role label, and M017's certificate
  shows it also separates genuine D6 classes (all 207 tested), i.e. it is
  not *only* a chirality bit.
- **Family dependence is a definitional gap in $J^*$ as stated.**
  "$\text{Detector where defined}$" does not specify the probe type.
  In $D_{2m}$ many subsystem types split (any type whose $W$-orbit is
  moved by the odd sign flip), and different probe families give
  different detectors of different strength and cost
  ($|\mathcal F_a|=2^{2m-2}$ for $A_{2m-1,a}$, exponential in rank:
  $16$ at D6, $2^{14}$ at D16). A completeness claim must either fix the
  family (e.g. $A_{2m-1,a}$ in $D_{2m}$, as M017 did at D6) or take the
  tuple over *all* split families, which is canonical up to the $a/b$
  naming convention per family and strictly stronger. We recommend the
  latter be named explicitly (say $J^*_{\mathrm{all}}$) before any
  completeness statement is attempted; M017's certificate is for the
  single-family version at D6 only.
- **Detector collisions: possible in principle, none certified.**
  The detector separates an outer pair iff chirality
  $D_a(\mathcal S)\ne D_b(\mathcal S)$ is nonzero. A *chirality-zero*
  outer pair — $\mathcal S$ not $W$-conjugate to $\tau\mathcal S$ but
  $D_a(\mathcal S)=D_b(\mathcal S)$ — would be a detector collision, and
  nothing in the definition forbids it: $D_a$ is an aggregate
  distribution (its moments are
  $\sum_{\Xi\in\mathcal F_a}\prod_b|\Phi_b\cap\Xi|^{p_b}$, determined by
  counts of root tuples in the fibers by $W$-orbit type), and aggregates
  can coincide. M017 certifies no chirality-zero pair among the 1,379
  outer-fused D6 classes tested, for the $A5_a$ probe. Whether
  chirality-zero outer pairs exist in larger $D_{2m}$ or at larger $k$,
  and whether enlarging the probe set (all split families) kills them,
  is **open**. This is the detector analogue of Conjecture P and the
  most concrete falsification route for $J^*$ inside $D_{2m}$: one
  chirality-zero outer pair whose other layers also agree (they
  automatically agree across an outer pair, being Aut-invariants) would
  falsify $J^*$ completeness outright. Note the asymmetry: for outer
  pairs, *every* other layer of $J^*$ is blind by invariance, so the
  detector is not one layer among equals there — it is the whole
  invariant. Its completeness on outer pairs in $D_{2m}$ is therefore
  equivalent to: *every* outer pair in $D_{2m}$ has nonzero chirality
  for the chosen probe family. That is a strong, clean, falsifiable
  statement, currently supported only by the D6 certificate.

## 4. Coherent configurations and Weisfeiler–Leman: what $J^*$ is

**$J^*$ in WL terms.** Color the roots by $b\in\{0,1\}^k$ and join
$\rho\sim\sigma$ when $(\rho,\sigma)=1$ (plus-graph). Since antipodes
preserve colors, $n(\rho,\cdot)$ also determines the counts of
$\sigma\in\Phi_c$ with $(\rho,\sigma)=-1$ (equal to the $+1$ count), with
$(\rho,\sigma)=\pm2$ (the single roots $\pm\rho$), and hence with
$(\rho,\sigma)=0$ (fiber size minus the rest): Hist is the distribution
of *full inner-product profiles* into color classes, i.e. the 1-WL color
distribution after one refinement step from the membership coloring,
for the complete graph edge-colored by inner product. Step2 is exactly
the second refinement step's distribution (neighbor counts into
(color, histogram) classes). Two cautions follow. First, $J^*$ truncates
1-WL at two steps; the stable 1-WL distribution (Step$\infty$) is a
natural strictly stronger Aut-invariant layer not in $J^*$, and in
general graphs two-step equality does not imply stable equality.
Second, Step2 is *not* 2-WL: 2-WL colors ordered *pairs* of roots and
its stable form is the coherent closure (Higman). $J^*$ contains no
pair-coloring data except through Triple, which is trace-word data
$\operatorname{tr}(G_IG_JG_K)$ — length-$\le3$ words in the intersection
Gram matrices ($B$/Hist give length $\le2$). By Specht–Procesi, *all*
trace words in the $G_I$ would determine the tuple $(G_I)$ up to unitary
equivalence; $J^*$ keeps only words of length $\le3$, and unitary
equivalence of Gram tuples is in any case weaker than $W$-conjugacy of
subsystem tuples.

**Separability and schurity (the obstruction route).** A coherent
configuration is *separable* if every algebraic isomorphism (preserving
intersection numbers) is induced by a combinatorial isomorphism, and
*Schurian* if it is the orbital configuration of a group action
(Higman; Evdokimov–Ponomarenko; Muzychuk–Ponomarenko). Nonseparable
coherent configurations are classical: the Shrikhande and $4\times4$
rook graphs are strongly regular with identical parameters, hence
algebraically isomorphic coherent closures, but non-isomorphic — already
used in M016 §4 as abstract sharpness for $E$/$H$. Likewise Cai–Fürer–
Immerman / Grohe: for each fixed WL dimension there are non-isomorphic
graphs it cannot separate. $J^*$ is, in graph terms, a fixed low
dimension invariant (two 1-WL steps + length-3 trace words + labels +
detector), so **no completeness proof for $J^*$ can go through general
WL/coherent formalism alone**; it must use root-system realizability.
Conversely, the standard obstruction route — realize a nonseparable
coherent configuration or a CFI pair as the color configuration of a
subsystem tuple — has a genuine realizability gap: subsystem color
partitions of a root system are far more rigid than arbitrary equitable
partitions, and no CFI-style gadget is known to be realizable as
$(\Phi_1,\dots,\Phi_k)$ in a simply-laced $\Phi$. The partition families
are the one place where realizability is fully understood, and there the
switching ambiguity of §1 is the exact analogue of Godsil–McKay
switching for coherent configurations; RECOVERY018 says switching is
killed by a single repeated pattern, and Theorem 1 kills it on binary
tables off the near-half locus.
The stabilizer $W_{\mathcal S}$ acting on roots gives a Schurian orbital
configuration refining everything $J^*$ sees; $J^*$-completeness would
follow if (i) $J^*$ determined that orbital configuration's algebraic
type and (ii) that type were separable. Neither is known, and (ii) is
false for coherent configurations in general. M014's conditional
reconstruction (discrete signed WL after individualizing one root) shows
what individualization buys; $J^*$ has no individualization, and the
detector is best understood as an averaged, un-individualized probe —
which is precisely why chirality-zero collisions (§3) cannot be ruled
out formally.

**Incomparability is already certified.** M017: Triple separates D6
genuine classes where Hist and Step2 fail, and Step2 separates boundary
E6/A8 classes where Triple fails. So Triple is not a function of 1-WL
data and Step2 is not a function of trace words, on root-realizable
configurations. Any future strengthening should expect to need both a
WL-type and a trace-word-type layer, or a pair-coloring (2-WL/coherent
closure) layer that subsumes both — at correspondingly higher cost.

## 5. Minimal-layer tradeoffs (M017 numbers)

Genuine classes: 301. Alone: $B$ 75, Hist 114, covariance 112, Step2 120,
Triple 280; Hist+Step2+Triple jointly 301. Pooled: 83, all by labels.
Outer-fused: 1,379, all by detector (D6, $A5_a$ probe); detector alone
also separates all 207 D6 genuine classes tested.

**Proposition 4 (redundancies and necessities).**

- Step2 determines Hist: marginalize the Step2 multiset
  $(\text{color},\text{histogram},\text{neighbor counts})$ over the third
  coordinate and group by color. Hence **Hist is redundant in $J^*$ as
  stated**; the minimal form is
  $J^*=(\text{labels},\text{Step2},\text{Triple},\text{Detector})$.
  (Hist remains the right layer to *state* partition results with, by
  RECOVERY018 + Theorem 1, and is cheaper than Step2.)
- $B$, $E$, $H$, covariance are redundant given Hist (M017 Theorem 1:
  coordinate sums and squared norms), hence given Step2.
- Some non-Aut-invariant layer is **necessary in principle** wherever
  outer fusion occurs: labels/Hist/Step2/Triple are Aut-invariants and
  outer pairs agree on all of them (M017 Theorem 2). By Theorem 3 this
  necessity is confined to $D_{2m}$.
- Step2 is necessary given Triple+Detector, on the M017 certificate:
  boundary E6/A8 genuine classes where Triple fails and no detector is
  defined (Theorem 3) are separated by Step2.
- Triple's necessity *given Step2+Detector* is **not** certified by the
  M017 numbers: the classes where Step2 fails and Triple succeeds are
  D6 genuine, where the detector also succeeds. Triple is necessary
  given Step2 alone (280 vs 120, joint 301), and it is the only
  non-WL layer available outside $D_{2m}$; whether Step2+Detector
  already separates every known class is a question the published
  counts do not answer and arm C can settle from preserved masks.
- Labels' necessity is likewise not certified by the counts (the 83
  pooled classes might or might not be separated by Step2/Triple without
  labels); labels are $O(k)$ data and remove a whole fusion mechanism
  (role-class pooling) by fiat, so keeping them is cheap insurance, but
  "minimal" claims should not list them as proved-necessary.

**Cost tradeoff.** For fixed $k$: labels $O(k)$; Hist $O(|\Phi|\,2^k)$
entries with $\le|\Phi|$ distinct vectors; Step2 $O(|\Phi|\cdot R)$,
$R$ = number of refined classes $\le|\Phi|$; Triple $(2^k)^3=8^k$
entries, *independent of $|\Phi|$* — the cheapest layer at large rank
and small $k$, and empirically the strongest single genuine layer
(280/301); detector $|\mathcal F_a|\cdot2^{k+1}$ entries with
$|\mathcal F_a|=2^{2m-2}$ for the $A_{2m-1,a}$ probe in $D_{2m}$ —
exponential in rank, the most expensive layer, and the only one that
sees outer fusion. A rational minimal invariant for large rank, small
$k$, outside $D_{2m}$ is (labels, Step2, Triple); inside $D_{2m}$ the
detector's cost is the price of chirality, and reducing probe size
(smaller split families, or sampling with exact verification) is a
concrete engineering question arm C can inform.

## 6. Open boundary, conjectures, falsification routes

**Proved here.** Theorem 1 (binary Hist completeness off the near-half
locus, via character moments; weights $\le3$ unconditional),
Proposition 1 (binary reduction to sign flips), Theorem 2
((T3)/(T4) classification, low-weight forcing, Hist/Step2 flips must be
binary with at least two near-half coordinates in the flipped support),
CE3 (explicit $B$/$E$/Triple-blind sign flip at $k=4$ with infinite
padding families), Theorem 3 (split families iff $D_{2m}$; outer fusion
of subsystem tuples is a $D_{2m}$ phenomenon), Proposition 4 (Hist
redundant given Step2; detector-type layer necessary in principle
exactly in $D_{2m}$). Non-binary partition completeness is
RECOVERY018 (coordinator), cited; its Lemma D needs the $+2\delta_d$
correction noted in §1, conclusion unchanged.

**Certified here.** Binary $k\le4$ exhaustive: Hist and even $B$
complete (no margin $N/2$). Quadratic binary $k=5$: $B$-collisions exist
(1,728 first-representative pairs), Hist separates all. Moment identity
verified numerically on random binary tables. Everything else
computational is M017's certificate, quoted with its domain.

**Open, in order of concreteness.**

1. **Conjecture P (narrowed)**: binary partition Hist completeness on
   the near-half locus (§1): flipped character of weight $\ge4$
   containing at least two coordinates with $|N-2s_i|=2$, no (T3)
   decomposition, all moment coefficients $Q_{\chi,j_0}(p)=0$.
   Falsifier: two such binary tables with equal Hist (+ Step2 and (T4)
   to falsify $J^*$ itself in the A-model). Proof routes: Step2 moments
   (three-root correlations) to restore the rank lost at bad
   coordinates; weight-2 character moments $L_{e_i\oplus e_\ell}$;
   or arithmetic classification of binary tables with several near-half
   margins and sparse low-weight Fourier support.
2. **Chirality-zero outer pairs in $D_{2m}$** (§3): does every outer
   pair have $D_a\ne D_b$ for the $A_{2m-1,a}$ probe? For all split
   probes jointly? Falsifier: one chirality-zero outer pair (other
   layers agree automatically) — this alone would falsify $J^*$
   completeness in $D_{2m}$.
3. **Genuine completeness outside partition families**: non-conjugate
   tuples with equal Step2 and Triple (and detector in $D_{2m}$).
   Routes: longer trace words $\operatorname{tr}(G_{I_1}\cdots G_{I_m})$,
   $m\ge4$, as a separating test on candidate pairs; Step$\infty$
   (stable 1-WL) and 2-WL/coherent closure as stronger layers whose
   separation or failure on candidates locates $J^*$ exactly;
   nonseparable coherent configurations / CFI pairs *if* a realizability
   construction as subsystem tuples is found (none known).
4. **Definitional**: fix the detector probe family or adopt
   $J^*_{\mathrm{all}}$ (all split families) before stating completeness;
   drop Hist from the stated tuple (redundant given Step2) or keep it
   explicitly as the cheap partition-complete layer.

**What would change the verdict.** One preserved non-conjugate pair with
equal $J^*$ in any stated domain falsifies general completeness and
bounds $J^*$ exactly as CE1/CE2 bounded $E$/$H$; the two cheapest places
to look are (1) and (2) above. No collision in searched domains is a
scoped certificate only, never universality (M018 preregistration).

## References

Weisfeiler and Leman 1968 (color refinement). Higman 1970 (coherent
configurations). Bose and Mesner 1959; Delsarte 1973. Evdokimov and
Ponomarenko, separability and schurity of coherent configurations;
Muzychuk and Ponomarenko, *Algebraic Combinatorics* (coherent
configurations, separability). Cai, Fürer and Immerman 1992 (CFI);
Grohe, *Descriptive Complexity, Canonisation, and Definable Graph
Structure Theory* (WL dimension). Godsil and McKay 1982 (switching).
Shrikhande 1959 (SRG parameters vs rook graph). Specht 1940; Procesi
1973 (trace words). Borel and de Siebenthal 1949 (maximal-rank
subsystems); Douglass, Pfeiffer and Röhrle 2013 (subsystem conjugacy
tables). Jaming and Kolountzakis, reconstruction from triple
correlations; Bendory, Edidin and Kreymer, high-order spectra
(bispectrum/trispectrum). Missions 013–017 programme packages, esp.
M016 partition formulas/CE1/CE2 and M017 $J^*$ certificate. E8 Structural
Atlas 1.0, DOI 10.5281/zenodo.25718183. Prior art is classical
throughout; novelty conditional.
