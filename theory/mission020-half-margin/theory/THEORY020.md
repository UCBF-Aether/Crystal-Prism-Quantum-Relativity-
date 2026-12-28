# Mission 020, theory arm — Binary half margins: exact remaining locus

Crew 6090, 2026-12-28. Theory arm only; the search arm is separate and
nothing here pre-empts its certificates.

**Status labels.** **Theorem/Lemma/Proposition** = proved here from the
stated hypotheses, citing M018/M019 where named. **Certificate** =
finite exact computation, stated with its domain. Machinery is
classical (Fourier analysis on $(\mathbb Z/2)^k$,
bispectrum/trispectrum sign flips, Godsil–McKay switching background);
novelty is conditional on the assembly, and no first/only or physics
claim is made. Ledger stays 84; Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183. No contact.

**Headline verdict.** Neither a full proof nor a collision is claimed.
What is proved is a scoped narrowing with an exact necessary locus:
a minimal binary half-margin Hist counterexample (equal margins,
Hist equal, not related by flipping half coordinates) must satisfy
all of (L1)–(L8) in Theorem 6 below. In particular the cases
$b=0$, $r=k$, and $a\ge1$ with binary projection to
$\operatorname{supp}\chi$ are closed; subcharacter-$\eta$ rescue is
impossible when $b=1$ and decomposition-free when $b\ge2$; the
projection to $\operatorname{supp}\chi$ must carry a nonzero parity
component; and for $J^*$ the bad sign relation must have length
$\ge5$ after adding non-half singletons, with Step2 equality as an
extra condition and the detector provably giving no help on
partition families. Exhaustive computation closes $k\le4$, so a
counterexample has $k\ge5$.

## 1. Setup, normalisation, minimal counterexample

Partition families as in M016–M019: binary pattern table $x$ on
$\{0,1\}^k$, $A=\operatorname{supp}x$, $N=|A|$, margins
$s_i=\sum_{\alpha_i=1}x_\alpha$, $\alpha_i=\hat x(e_i)=N-2s_i$,
$z_T=\hat x(\sum_{i\in T}e_i)$ for $T\subseteq[k]$. Hist is per fiber
$d$ the multiset of
$$
v_{a,d}(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d],\qquad b=a^d,
$$
over ordered roots $a,b\in A$, $a\ne b$ (A-model); $h_D=2h_A$ and
$\mathrm{Hist}_D\leftrightarrow\mathrm{Hist}_A$ exactly (M018 §1,
RECOVERY018 Lemma D as corrected there). Everything is proved in the
A-model and transfers to the D-model. Non-binary tables
($\max_\alpha x_\alpha\ge2$) are complete for all margins
(RECOVERY018), and binary tables with no half margin are complete
(M019 Theorem 1). The live case is binary with
$$
H=\{i:s_i=N/2\}=\{i:\alpha_i=0\}\ne\emptyset,\qquad
G=[k]\setminus H.
$$
Flipping a coordinate $i\in H$ preserves margins and Hist; flipping
$i\in G$ changes the margin. Conjugacy within equal margins is
therefore translation by a vector $\tau$ supported on $H$
(an **$H$-flip**). A **counterexample** is binary $x\ne y$ with equal
margins, $\mathrm{Hist}(x)=\mathrm{Hist}(y)$, $y$ not an $H$-flip of
$x$. Assume one exists and choose $k$ minimal.

Hist determines $|\hat x|$ and the bispectrum (M018 Proposition 1;
the proof uses only that Hist determines $B$, and margins fix
$\hat x(e_i)=\alpha_i$, which is $0$ for $i\in H$). Write
$S=\{\chi:\hat x(\chi)\ne0\}$, $\hat y(\chi)=t_\chi\hat x(\chi)$,
$t_\chi=(-1)^{u_\chi}\in\{\pm1\}$ on $S$. Then $u_0=0$ and
$u_{e_i}=0$ for $i\in G$; $e_i\notin S$ for $i\in H$. Also
$y$ is an $H$-flip of $x$ iff $u_\chi=\chi_H\cdot\tau$ for all
$\chi\in S$ for some $\tau$ supported on $H$ (Fourier inversion;
$\chi_H=\operatorname{supp}\chi\cap H$ as a vector in
$\mathbb F_2^H$).

Choose $\tau$ supported on $H$ maximising
$r(\tau)=\min\{\mathrm{wt}\,\chi:\chi\in S,\ u_\chi\ne\chi_H\cdot\tau\}$
($\infty$ if none; finite since $y$ is not an $H$-flip). Flipping
$y$ by $\tau$ preserves the counterexample property, so assume
$\tau=0$: $u_\chi=0$ for $\mathrm{wt}\,\chi<r$, and $\chi\in S$ is a
**minimal flipped character**, $\mathrm{wt}\,\chi=r$, $u_\chi=1$,
$X=\hat x(\chi)\ne0$. Put
$$
R=\operatorname{supp}\chi,\qquad
a=|R\setminus H|,\qquad b=|R\cap H|,\qquad r=a+b.
$$
$r\ge2$: $r=1$ means $\chi=e_i$, impossible since $u_{e_i}=0$ for
$i\in G$ and $e_i\notin S$ for $i\in H$.

**Lemma 1 (marginal projection).** For $T\subseteq[k]$, Hist$(x)$
determines Hist$(x_T)$, where $x_T$ is the marginal table on $T$
(summing over coordinates outside $T$). Hence, by minimality of $k$
and RECOVERY018, for every proper $T\subsetneq[k]$,
$y_T$ is an $H_T$-flip of $x_T$, where $H_T=H\cap T$.

*Proof.* Project each histogram vector by summing slices over
$e$ outside $T$: $w(e_T)=\sum_{e_{[k]\setminus T}}v(e)$. For a root
with patterns $(a,b)$, $d=a^b$, $w(e_T)=x_T[a_T^{e_T}]+
x_T[b_T^{e_T}]-2[e_T=0]-2[e_T=d_T]$, exactly the histogram vector of
the projected ordered atom pair in the marginal table (the two
correction terms land in slices $e_T=0$ and $e_T=d_T$ respectively,
including the case $d_T=0$, $d\ne0$, where they give $-4[e_T=0]$ as
required for a same-pattern pair in $x_T$). Grouping fibers by $d_T$
gives Hist$(x_T)$. Marginals $x_T,y_T$ have equal margins
($N$ and $s_i$, $i\in T$) and equal Hist. If $\max x_T\ge2$ or
$\max y_T\ge2$, RECOVERY018 gives $y_T$ a flip of $x_T$, and equal
margins restrict the flip to $H_T$. If both are binary and
$|T|<k$, minimality of $k$ gives the same conclusion. $\square$

## 2. Closed cases: $b=0$ and $r=k$

**Proposition 2.** $b\ge1$ and $r<k$.

*Proof.* If $b=0$, every $\alpha_i$, $i\in R$, is nonzero. M019
Lemma 4 gives, for every nonempty $I\subsetneq R$,
$Q_I=2^{1-|I|}\sum_{\emptyset\ne J\subseteq I}
(\prod_{i\in J}\alpha_i)(-2)^{|I|-|J|}z_{R\setminus J}=0$,
and the triangular argument of M019 §4 (induction on $|I|$ forcing
$z_T=0$ for proper $T\subset R$, $|T|\ge2$, then
$I=R\setminus\{j_0\}$ giving $Q_I=2^{2-r}\prod_{i\in R}\alpha_i\ne0$)
contradicts $u_\chi=1$. This is exactly M019's per-character
hypothesis $\alpha_i\ne0$ on $R$.

If $r=k$, $\chi$ is the all-ones character and every flipped
character has weight $\ge k$, so $d=x-y$ has Fourier support
$\{\chi\}$: $d_\alpha=c(-1)^{\sum\alpha_i}$ with
$c=2^{-k}\hat d(\chi)$. Since $d$ is a difference of binary tables,
$c\ne0$ integer-valued forces $|c|=1$ and $x$ the indicator of a
parity hyperplane, $y$ the opposite one. For $k\ge2$ all margins are
half, $H=[k]$, and $y$ is an $H$-flip of $x$, contradiction. $\square$

## 3. Subset moments and generalised $\eta$ rescue

M019 Lemma 4 holds verbatim with $\alpha_i=0$ allowed: for nonempty
$I\subsetneq R$, $Q_I=0$ with $Q_I$ as above, and only terms with
$J\cap H=\emptyset$ contribute.

**Proposition 3 (vanishing).**
(i) If $a\ge1$, then $z_{R\setminus J}=0$ for every nonempty
$J\subseteq R\setminus H$. In particular every proper subcharacter
$U\subsetneq R$ with $U\supseteq R\cap H$ has $z_U=0$; if $b\ge2$
then $z_{R\cap H}=0$ nontrivially.
(ii) If $a=0$, no partition $R=U\sqcup V$ into nonempty parts has
$z_Uz_V\ne0$ (the (T3) pairing).

*Proof.* (i) Take $I\subseteq R\setminus H$ nonempty; $I\subsetneq R$
since $b\ge1$ (Proposition 2). Induct on $|I|$: in $Q_I=0$ the terms
$J\subsetneq I$ involve $z_{R\setminus J}=0$ by induction, and the
diagonal term has coefficient $2^{1-|I|}\prod_{i\in I}\alpha_i\ne0$,
forcing $z_{R\setminus I}=0$. (ii) If $z_U,z_V\ne0$ then
$U,V\in S$ have weight $<r$, so $u_U=u_V=0$, but (T3) for the triple
$(U,V,R)$ (Hist determines the bispectrum, M018 Theorem 2) requires
$u_U+u_V+u_R=0$, contradicting $u_R=1$. $\square$

**Proposition 4 (subcharacter rescue obstruction).** Let
$\eta_1,\dots,\eta_m$ be independent proper subcharacters of $\chi$
with $\hat x(\eta_j)\ne0$, $\theta_J=\bigoplus_{j\in J}\eta_j$.
If $\theta_J\ne\chi$ for every nonempty $J$, then
$z_{R\setminus\operatorname{supp}\theta_J}=0$ for every nonempty
$J$. If $\theta_J=\chi$ for some $J$ and all proper-subset
complements vanish, then $N=2^{|J|-1}$.

*Proof.* M019 Proposition 5 applied to each subset
$E_J=\{\eta_j:j\in J\}$ (proper subcharacters, so
$t_{\eta_j}=1$ by minimality) gives $Q_{E_J}=0$ with
$Q_{E_J}=2^{1-|J|}\sum_{\emptyset\ne L\subseteq J}
c_Lz_{R\setminus\operatorname{supp}\theta_L}
-\sum_{\theta_L=\chi}c_L$, $c_L=\prod_{j\in L}\hat x(\eta_j)
(-2)^{|J|-|L|}$. Induct on $|J|$: proper terms vanish by induction,
leaving the diagonal term
$2^{1-|J|}(\prod_{j\in J}\hat x(\eta_j))
z_{R\setminus\operatorname{supp}\theta_J}$ if $\theta_J\ne\chi$
(coefficient nonzero), resp.
$(\prod_{j\in J}\hat x(\eta_j))(2^{1-|J|}N-1)$ if $\theta_J=\chi$.
$\square$

**Corollary 5.** (a) There is no decomposition
$R\setminus\{j_0\}=\operatorname{supp}\theta_{[m]}$ with $j_0\in
R\setminus H$ and $\eta_j$ as in Proposition 4 (the diagonal
complement would be $z_{\{j_0\}}=\alpha_{j_0}\ne0$; no subset xor
equals $\chi$ since every $\eta_j$ misses $j_0$).
(b) If $b=1$ and $a\ge1$, subcharacter rescue is impossible in
principle: every proper subcharacter in $S$ misses the unique
$h\in R\cap H$ (Proposition 3(i)), so every $\theta_J$ misses $h$
and every complement $R\setminus\operatorname{supp}\theta_J$
contains $h$ and is proper or empty, hence has $z=0$ already.
(c) If $b\ge2$ and $a\ge1$, a rescuing decomposition would need
every $\eta_j$ to miss at least one coordinate of $R\cap H$
(Proposition 3(i)) while the $\eta_j$ jointly cover $R\cap H$ oddly;
the obstruction locus is exactly the absence of such a
decomposition. (d) If $a=0$, the obstruction is the absence of
$\eta_j$ as above with complement $U=R\setminus
\operatorname{supp}\theta_{[m]}$ satisfying $z_U\ne0$, $U$ nonempty
proper, apart from the special case $\theta_J=\chi$,
$N=2^{|J|-1}$.

## 4. The marginal parity component

**Theorem 6 (delta-parity structure).** Let $x_R$ be the marginal
on $R$ ($r<k$ by Proposition 2). Then $y_R$ is the flip of $x_R$ by
some $t\subseteq R\cap H$ with $|t|$ odd, $\hat x_R(\theta)=0$ for
every $\theta\subsetneq R$ with $\theta\cdot t=1$, and
$$
x_R-T_tx_R=c\cdot(-1)^{\sum_{i\in R}\alpha_i},\qquad
c=X2^{1-r}\ne0\ \text{integer},
$$
where $T_t$ is translation by $t$ on $\{0,1\}^R$. Consequently:
(i) if $x_R$ is binary then $a=0$, $x_R$ is a parity coset on $R$,
and $N=2^{r-1}$; (ii) if $a\ge1$ then $x_R$ is non-binary,
$N\ge2^{r-1}|c|>2^{r-1}$ unless $|c|=1$ and $N=2^{r-1}$ is excluded
by (i), so in fact $N>2^{r-1}$; (iii) $|c|<2^{k-r}$.

*Proof.* Lemma 1 with $T=R$: $y_R$ is an $(H\cap R)$-flip of $x_R$,
say by $t\subseteq R\cap H$. Fourier at $\chi$:
$\hat y_R(R)=(-1)^{|t|}\hat x_R(R)$, but $\hat y(\chi)=-\hat x(\chi)$,
so $|t|$ is odd. For proper $\theta\subsetneq R$ in $S$,
$\mathrm{wt}\,\theta<r$ gives $u_\theta=0$, while the flip form
gives $u_\theta=\theta\cdot t$; hence $\theta\cdot t=0$, i.e.
$\hat x_R(\theta)=0$ if $\theta\cdot t=1$, $\theta\ne R$. Then
$d_R=x_R-T_tx_R$ has
$\hat d_R(\theta)=\hat x_R(\theta)(1-(-1)^{\theta\cdot t})$, nonzero
only at $\theta=R$, where it equals $2X$ (since $R\cdot t=|t|$ is
odd). Fourier inversion gives the displayed formula with
$c=X2^{1-r}=d_R(0)\in\mathbb Z\setminus\{0\}$.

(i) Binary $x_R$ gives $d_R$ values in $\{-1,0,1\}$, so $|c|=1$ and
$d_R$ nowhere zero: $x_R$ is the indicator of one parity class on
$R$, $N=2^{r-1}$, and every margin on $R$ is half ($r\ge2$), so
$a=0$. (ii) For each pattern $\alpha$,
$x_R(\alpha)+x_R(\alpha^t)\ge|x_R(\alpha)-x_R(\alpha^t)|=|c|$;
summing over $\alpha$ gives $2N\ge2^r|c|$. If $a\ge1$, (i) excludes
$x_R$ binary, and $N=2^{r-1}$ would force $|c|=1$ and equality
throughout, i.e. $x_R$ a parity coset, again $a=0$; hence
$N>2^{r-1}$. (iii) $d_R(\alpha)=\sum_{\text{outside }R}d$ over a
fiber of size $2^{k-r}$ with $|d|\le1$, so $|c|\le2^{k-r}$.
Equality forces $d$ constant on each fiber with sign
$\mathrm{sgn}(c)(-1)^{\sum_R\alpha_i}$, i.e. $x$ depends only on
parity on $R$, all margins are half, and $y$ is the flip of $x$ by
$t$, contradicting the counterexample assumption (and $a\ge1$).
Hence strict. $\square$

The structure is non-vacuous for a single table: e.g. $r=3$,
$R\cap H=\{0\}$, $x_R=[3,2,1,2,1,2,2,1]$ (patterns
$\alpha_0+2\alpha_1+4\alpha_2$) has
$\hat x_R=[14,0,2,0,2,0,2,4]$, half margin at coordinate $0$ only,
and $x_R-T_{\{0\}}x_R$ equal to the parity function ($c=1$);
verified in §7. What is missing is a second binary table $y$ with
the same Hist realising the flip.

## 5. Bad relations, Step2/Triple, detector

**Proposition 7 (bad relation).** There is a minimal
$\Theta\subseteq S$ with $\sum_{\theta\in\Theta}\theta_H=0$ in
$\mathbb F_2^H$ and $\sum_{\theta\in\Theta}u_\theta=1$. Any such
minimal $\Theta$ satisfies: $m=|\Theta|\le|H|+1$;
$\theta_H\ne0$ for all $\theta\in\Theta$; and
$\bigcup_{\theta\in\Theta}\operatorname{supp}\theta=[k]$
(every coordinate, in particular every $h\in H$, appears).
If $|H|=1$, $\Theta=\{\theta,\theta'\}$ with both characters
containing the unique half coordinate, $u_\theta\ne u_{\theta'}$,
and $\operatorname{supp}\theta\cup\operatorname{supp}\theta'=[k]$.

*Proof.* $u$ is not of the form $\chi\mapsto\chi_H\cdot\tau$
(§1), so by linear algebra duality some relation among the
$\theta_H$ has odd $u$-sum. Minimality gives: proper subsets of
$\{\theta_H\}$ are independent (a dependent proper subset either
is itself bad or its complement is), so $m-1\le|H|$;
$\theta_H\ne0$ (else removing $\theta$, or $\{\theta\}$ alone, is a
smaller bad relation; $m=1$ is impossible since $\theta_H=0$ cannot
cover $H\ne\emptyset$ in the union statement below, and directly:
$m=1$ gives $\theta_H=0$, $u_\theta=1$, but deleting any
$i\notin\operatorname{supp}\theta$ if one exists, resp.
$\theta$ all-ones with $\theta_H=H\ne0$ if none exists, contradicts
Lemma 1 resp. $\theta_H=0$). If some coordinate $i$ is missing from
every $\operatorname{supp}\theta$, Lemma 1 with $T=[k]\setminus\{i\}$
gives $u_\theta=\theta_H\cdot\sigma^{(i)}$ for all
$\theta\in\Theta$, summing to $0$, contradiction. The $|H|=1$ case
is $m\le2$, $m\ne1$. $\square$

**Triple/(T4).** Let $\gamma=\sum_{\theta\in\Theta}\theta_G\in
\mathbb F_2^G$. Adjoining singletons $e_j$, $j\in\operatorname{supp}
\gamma$ (in $S$ since $\alpha_j\ne0$, $u_{e_j}=0$, distinct from
$\Theta$ since $\theta_H\ne0$) gives a relation of length
$L=m+|\gamma|$ of characters in $S$ summing to $0$ with $u$-sum $1$.
$L\ne2$ (that forces two equal characters). (T3) excludes $L=3$
for Hist; (T4) (M018 Theorem 2, the Triple/trispectrum sign
constraint) excludes $L=4$ for $J^*$. Hence a $J^*$
counterexample has $L\ge5$; for $|H|=1$ this says the two bad
characters differ in at least three non-half coordinates
($|\gamma|\ge3$).

**Step2.** Step2 determines Hist (marginalisation, M018
Proposition 4), so every condition above applies to a Step2
counterexample, and Step2 equality is an additional requirement
beyond Hist equality. No sign constraint beyond (T3)/(T4) and the
Hist moments of §3 is proved for Step2 in this arm; whether Step2
neighbour-class moments kill the locus below is open here.

**Detector.** On partition families the detector gives nothing.
In $D_N$ ($N$ even since $H\ne\emptyset$), a probe
$\Xi_\varepsilon=\{\varepsilon_ue_u-\varepsilon_ve_v:u\ne v\}$,
$\varepsilon$ in either sign-parity class, contains exactly two
roots supported on each unordered atom pair $\{u,v\}$, and the
colour of such a root (agreement pattern of the two atom patterns)
depends only on the pair of patterns, not on $\varepsilon$. Hence
both detector classes give the identical colour-size vector,
determined by unordered pair pattern counts, which Hist fiber sizes
already determine. Detector chirality is therefore identically zero
on partition configurations; it cannot rescue $J^*$ here (contrast
genuine $D_6$ classes in M017, which are not partition families).

## 6. Main narrowing theorem and case split

**Theorem 8 (exact remaining locus, minimal counterexample).**
A minimal-$k$ binary half-margin Hist counterexample, normalised as
in §1 with minimal flipped $\chi$, $R=\operatorname{supp}\chi$,
$a=|R\setminus H|$, $b=|R\cap H|$, $r=a+b$, must satisfy:

- (L1) $k\ge5$ (Certificate §7: exhaustive $k\le4$), $H\ne\emptyset$,
  $b\ge1$, $2\le r<k$;
- (L2) $u_\theta=0$ for $\mathrm{wt}\,\theta<r$, $u_\chi=1$, and
  $\tau=0$ is maximal: flipping $\tau$ by any $h\in R\cap H$ does
  not increase $r$, so for each such $h$ either a character of
  weight $<r$ containing $h$ is matched (pinning $\tau_h$), or a
  matched character of weight $r$ containing $h$ exists, or another
  flipped character of weight $r$ exists;
- (L3) vanishing of Proposition 3: if $a\ge1$,
  $z_{R\setminus J}=0$ for all nonempty $J\subseteq R\setminus H$;
  if $a=0$, no partition of $R$ has both parts in $S$;
- (L4) decomposition-freeness of Corollary 5: no independent proper
  subcharacters in $S$ xor to $R\setminus\{j_0\}$, $j_0\in
  R\setminus H$ (vacuous rescue when $b=1$; $B$-splitting
  decomposition absent when $b\ge2$), apart from the special
  $\theta_J=\chi$, $N=2^{|J|-1}$ case;
- (L5) delta-parity marginal of Theorem 6: $x_R-T_tx_R=c\cdot$
  parity$_R$, $t\subseteq R\cap H$ odd, $c=X2^{1-r}$ nonzero
  integer, $|c|<2^{k-r}$; if $a\ge1$ then $x_R$ is non-binary and
  $N>2^{r-1}$; if $x_R$ is binary then $a=0$ and $x_R$ is a parity
  coset with $N=2^{r-1}$;
- (L6) a bad relation $\Theta$ as in Proposition 7:
  $m\le|H|+1$, $\theta_H\ne0$, supports covering $[k]$;
- (L7) for $J^*$: additionally $L=m+|\gamma|\ge5$ (T4), Step2
  equality holds, and the detector is automatically equal
  (no rescue);
- (L8) every proper marginal $y_T$ is an $H_T$-flip of $x_T$
  (Lemma 1), so the failure of $H$-linearity of $u$ is invisible to
  every proper marginal.

Outside this locus Hist (resp. $J^*$ with (L7)) is complete on
binary half-margin partition tables: $b=0$ by M019, $r=k$ by parity,
$a\ge1$ with binary $x_R$ by Theorem 6(i), decomposition present by
Corollary 5, bad relation of length $L\le3$ (resp. $L\le4$) by
(T3) (resp. (T4)).

**Case split.**
- $a\ge1$, $b=1$: the core case. Subcharacter rescue is impossible
  (Corollary 5(b)); $x_R$ is a non-binary table with a parity
  component in the unique half coordinate of $R$; $N>2^{r-1}$.
  If moreover $|H|=1$, the bad relation is a pair
  $\{\theta,\theta'\}$ both containing $h$, covering $[k]$, with
  $|\gamma|\ge3$ under $J^*$. Hist pair moments alone give only
  arithmetic relations here, e.g. for $r=2$, $\chi=\{h,i\}$,
  blocking $\theta'=\{h,j\}$ with $\hat x(\theta')\ne0$, the
  $E=\{e_i,e_j\}$ moment forces
  $\hat x(\{h,j\})(\alpha_j\hat x(\chi)-2\hat x(\{h,i,j\}))=0$
  (direct expansion of M019 Lemma 3), which is satisfiable by
  single tables — (T4) is what
  excludes the blocking character outright.
- $a\ge1$, $b\ge2$: as above, plus $z_{R\cap H}=0$ and absence of a
  $B$-splitting subcharacter decomposition of $R\setminus\{j_0\}$.
- $a=0$, $b=r\ge2$: $R\subseteq H$; proper subcharacters in $S$ lie
  in the hyperplane $\theta\cdot t=0$ for odd $t\subseteq R$
  (Theorem 6); $x_R$ is a parity coset ($N=2^{r-1}$, projection
  injective) or a non-binary parity-component table. The bad
  relation and (L7) still apply with $G$ the non-half coordinates
  outside $R$.

**Falsifier / search target.** Two binary tables, equal margins
with $H\ne\emptyset$, equal Hist, not $H$-flips, at $k\ge5$,
satisfying (L1)–(L8) (plus Step2 and $L\ge5$ to falsify $J^*$).
Equivalently a sign flip $u$ on $S$, not $H$-linear, satisfying
(T3) (and (T4) for $J^*$), the moment vanishing of §3, and
realised by a second binary table. No such pair is exhibited here;
the locus conditions are necessary, not sufficient, and are
non-vacuous at the level of a single table (§4 example; quadratic
pairings in §7 show Hist separating tables that margins and fiber
sizes do not).

## 7. Numeric verification

`theory/verify020.py` (seed 6090, exact integer arithmetic,
$\approx$55 s; log `theory/verify020.log`) checks the identities
used above; it verifies algebra and finite cases, and is not a
substitute for the proof. All checks passed:

- **Marginal projection (Lemma 1):** projected Hist equals Hist of
  marginal table for all $T$, 1,090 checks on random binary tables,
  $k=4,5,6$.
- **Moment identity and $Q_I$ half-vanishing (§3):** M019 Lemma 3
  identity for $E=\{e_i:i\in I\}$, $\psi=\chi$, $p=1$, and
  $Q_I$ unchanged when terms $J\cap H\ne\emptyset$ are dropped:
  1,990 checks on 328 half-margin tables at $k=5$.
- **Delta-parity (Theorem 6):** the §4 example
  ($x_R=[3,2,1,2,1,2,2,1]$, $\hat x_R=[14,0,2,0,2,0,2,4]$, $c=1$)
  and 200 constructed $t$-invariant-plus-parity tables.
- **Detector (§5):** $\varepsilon$-independence of detector colour
  counts on random partition atom-pattern lists, 50 checks.
- **Bad-relation duality (Proposition 7):** $u$ not $H$-linear iff
  a relation $\sum\theta_H=0$, $\sum u=1$ exists, 200 brute-force
  checks.
- **Exhaustive $k\le4$:** all binary tables with a half margin,
  grouped by $(N,\text{margins},\mathrm{Hist})$: $k=3$, 67 groups;
  $k=4$, 10,187 groups; zero non-$H$-flip collision groups.
- **Graph of balanced $f$ on 4 variables, $k=5$, all margins half:**
  all 12,870 tables; marginal canonical keys (Hist-determined by
  Lemma 1 plus $k=4$ marginal recovery) give 555 groups, each a
  single $H$-flip class; zero collisions.
- **Quadratic pairings $k=5$:** $x_1x_2+x_3x_4$ vs $x_1x_3+x_2x_4$
  supports ($x_5$ free): equal margins $(8,8,8,8,6)$, identical
  Hist fiber sizes, Hist differs.

## References

Fourier analysis on $(\mathbb Z/2)^k$; bispectrum/trispectrum sign
flips (Jaming–Kolountzakis; Bendory–Edidin–Kreymer); Godsil–McKay
switching (1982); Weisfeiler–Leman (1968). Programme: M016 partition
formulas, M017 $J^*$ certificate, M018 THEORY018 (Proposition 1,
Theorems 1–3, Proposition 4) and RECOVERY018 (non-binary recovery,
Lemma D), M019 THEORY019 (Lemma 4, Proposition 5, Theorem 1).
E8 Structural Atlas 1.0, DOI 10.5281/zenodo.25718183. Prior art is
classical throughout; novelty conditional. Ledger 84.
