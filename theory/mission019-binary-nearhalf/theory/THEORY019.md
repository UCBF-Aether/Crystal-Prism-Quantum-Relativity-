# Mission 019, theory arm — Binary near-half locus: Hist is complete

Crew 6089, 2026-12-28. Theory arm only; the search arm is separate and
nothing here pre-empts its certificates.

**Status labels.** **Theorem/Lemma** = proved here from the stated
hypotheses, citing M016–M018 partition formulas/reduction where named.
**Certificate** = finite exact computation, stated with its domain.
Machinery is classical (Fourier analysis on $(\mathbb Z/2)^k$,
bispectrum/sign-flip reduction, Godsil–McKay switching background);
novelty is conditional on the assembly, and no first/only or physics
claim is made. Ledger stays 84; Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183. No contact.

**Headline.** The M018 near-half obstruction is removable. The point
missed in M018 is not a cleverer choice of exponents $p$ for the full
coordinate set $I=\operatorname{supp}\chi\setminus\{j_0\}$, nor a
replacement character $\eta$ with $|\hat x(\eta)|\notin\{0,2\}$: it is
to use the same character moments for **every proper nonempty subset**
$I\subsetneq\operatorname{supp}\chi$, with $p=(1,\dots,1)$. The
resulting equations for the subcharacter values
$z_{\operatorname{supp}\chi\setminus I}$ are triangular in $|I|$, with
diagonal coefficient $\prod_{i\in I}\alpha_i\ne0$ — bad coordinates
$\alpha_i=\pm2$ are exactly as good as good ones, because no matrix
inversion over $p$ is ever performed. A hypothetical flipped character
would force every proper subcharacter value of size $\ge2$ to vanish,
and then the $|I|=r-1$ moment is a nonzero multiple of
$\prod_{i\in\operatorname{supp}\chi}\alpha_i$, contradiction.

## 1. Setup and statement

Partition families as in M016–M018: pattern table $x$ on
$\{0,1\}^k$, $N=\sum_\alpha x_\alpha$, margins
$s_i=\sum_{\alpha_i=1}x_\alpha$, A-model
$\Phi_i=A_{s_i-1}+A_{N-s_i-1}$, D-model $\Phi_i=D_{s_i}+D_{N-s_i}$;
conjugacy is $x$ up to per-bit flips. Binary case:
$x_\alpha\in\{0,1\}$, $A=\operatorname{supp}x$, $N=|A|$.
Fourier transform
$\hat x(\chi)=\sum_\alpha(-1)^{\chi\cdot\alpha}x_\alpha$,
$\alpha_i:=\hat x(e_i)=N-2s_i$. Coordinate $i$ is *bad* if
$|\alpha_i|=2$ (near-half margin $s_i=(N\pm2)/2$), as in M018.
For $T\subseteq[k]$ write $z_T=\hat x(\sum_{i\in T}e_i)$; thus
$z_{\{i\}}=\alpha_i$, $z_\emptyset=N$.

Histograms in difference coordinates (M016, M018 §1): a root with atom
patterns $(a,b)$, $a\ne b\in A$, $d=a\oplus b$, lies in color fiber
$\mathbf 1-d$ and has histogram vector
$$
v_{a,d}(e)=\mathbf 1_A(a\oplus e)+\mathbf 1_A(b\oplus e)
-2\delta_{e0}-2\delta_{ed}\qquad\text{(A-model).}
$$
Hist is, per fiber $d$, the multiset of these vectors. In the D-model
$h_D=2h_A$ per root ($4$ sign roots $\pm e_u\pm e_v$ per unordered atom
pair $\{u,v\}$, i.e. $2$ per ordered A-model root, all with the same
$v_{a,d}$ up to the factor $2$), and $\mathrm{Hist}_D$ and
$\mathrm{Hist}_A$ determine each other exactly (M018 §1, corrected
Lemma D; RECOVERY018 Lemma D; multiplicity and $h_D=2h_A$ re-verified
by direct counting in §5). Everything below is proved in the A-model
and transfers verbatim to the D-model.

**Theorem 1 (binary Hist completeness, no near-half exception).**
Let $x,y$ be binary tables on $\{0,1\}^k$ (any $k$) with equal margins
$s_i$ and $s_i\ne N/2$ for every $i$ (equivalently $\alpha_i\ne0$).
If $\mathrm{Hist}(x)=\mathrm{Hist}(y)$ in the A-model, or in the
D-model, then $x=y$. In particular Hist determines a binary table up
to per-bit flips without fixing margins, and $J^*$ is complete on
binary partition configurations — including the preregistered locus
$k\ge5$ with at least two bad coordinates, flipped character of weight
$\ge4$, no (T3) decomposition, and vanishing full-set moments
$Q_{\chi,j_0}(p)$ in the sense of M018: that locus contains no Hist
collision, because the smaller-subset moments below cannot all vanish.

**Corollary 2 (partition completeness).** Citing RECOVERY018
(non-binary case $\max_\alpha x_\alpha\ge2$, all margins), Hist alone
is complete on partition families with no margin $s_i=N/2$, for every
$k$, in both models; hence so is $J^*$ there. (The non-binary half is
cited, not reproved here; Theorem 1 itself uses only M018
Proposition 1's reduction and the histogram formula. The two cases
cannot cross-collide: the $d=0$ Hist fiber is nonempty iff
$\max_\alpha x_\alpha\ge2$, so Hist-equal tables are both binary or
both non-binary.)

*Remark on hypotheses.* Per character $\chi$ the proof needs only
$\alpha_i\ne0$ for $i\in\operatorname{supp}\chi$. Half margins
$s_i=N/2$ are genuinely excluded: then $e_i\notin S$, the diagonal
coefficient below can vanish, and no claim is made. General subsystem
tuples outside partition families, and detector chirality in $D_{2m}$,
are not addressed. For the up-to-flips formulation: Hist fiber
cardinalities give $N(N-1)$ roots in total and
$s_i(s_i-1)+(N-s_i)(N-s_i-1)$ roots with $d_i=0$, hence $N$ and each
$s_i$ up to complement ($N\ge2$; $N=1$ is flip-trivial, $N=0$ is
excluded by $\alpha_i\ne0$); flipping coordinates of $y$ to match the
margins of $x$ does not change Hist, and Theorem 1 then gives equality
after flips.

## 2. Generalized character moments

For a character $\eta$ write
$L_\eta(v)=\sum_e(-1)^{\eta\cdot e}v(e)$. From the histogram formula,
for a root $(a,d)$, $d\ne0$,
$$
L_\eta(v_{a,d})
=(-1)^{\eta\cdot a}\hat x(\eta)\bigl[1+(-1)^{\eta\cdot d}\bigr]
-2\bigl[1+(-1)^{\eta\cdot d}\bigr],
$$
so $L_\eta(v_{a,d})=0$ if $\eta\cdot d=1$, and
$$
L_\eta(v_{a,d})/2=(-1)^{\eta\cdot a}\beta_\eta-2,
\qquad \beta_\eta:=\hat x(\eta),\quad\text{if }\eta\cdot d=0.
\tag{1}
$$

**Lemma 3 (master moment identity).** Let $E=\{\eta_1,\dots,\eta_m\}$
be any list of characters, $p_\eta\ge1$ integers,
$H_E=\{d:\eta\cdot d=0\ \forall\eta\in E\}$, and $\psi$ any character.
Hist determines
$$
M(E,\psi;p)=\sum_{d\in H_E\setminus\{0\}}(-1)^{\psi\cdot d}
\sum_{\text{roots in fiber }d}\prod_{\eta\in E}
\bigl(L_\eta(v)/2\bigr)^{p_\eta},
$$
since Hist gives the multiset of $v$ in each fiber $d$. Writing
$[s\beta_\eta-2]^{p_\eta}=A_{\eta,p_\eta}+sB_{\eta,p_\eta}$ for
$s=\pm1$, $c_J(p)=\prod_{\eta\in J}B_{\eta,p_\eta}
\prod_{\eta\notin J}A_{\eta,p_\eta}$ for $J\subseteq E$, and
$\theta_J=\bigoplus_{\eta\in J}\eta$, one has the exact identity
$$
M(E,\psi;p)+\sum_{J\subseteq E}c_J(p)\,\hat x(\theta_J)
=2^{-\operatorname{rank}E}\sum_{J\subseteq E}c_J(p)
\sum_{\lambda\in\operatorname{span}E}
\hat x(\psi\oplus\lambda)\,\hat x(\psi\oplus\lambda\oplus\theta_J).
\tag{2}
$$

*Proof.* By (1), for $d\in H_E$ the inner root sum is
$\sum_a x_ax_{a\oplus d}\prod_\eta[(-1)^{\eta\cdot a}\beta_\eta-2]^{p_\eta}$
(ordered roots; binary $x$ gives one root per ordered pair
$a,a\oplus d\in A$). Expanding the product gives
$\sum_Jc_J(p)(-1)^{\theta_J\cdot a}$. The $d=0$ term of the full
$H_E$-sum is $\sum_a x_a\prod_\eta[\cdots]^{p_\eta}$ (binary:
$x_a^2=x_a$), which expands to $\sum_Jc_J(p)\hat x(\theta_J)$; this is
the added sum on the left of (2). For the full sum, use
$\mathbf 1_{H_E}(d)=2^{-\operatorname{rank}E}
\sum_{\lambda\in\operatorname{span}E}(-1)^{\lambda\cdot d}$
(aliasing over $H_E^\perp=\operatorname{span}E$) and, for any
$\phi,\theta$,
$$
\sum_d(-1)^{\phi\cdot d}\sum_a x_ax_{a\oplus d}(-1)^{\theta\cdot a}
=\hat x(\phi)\,\hat x(\phi\oplus\theta),
$$
by substituting $b=a\oplus d$ (so $d=a\oplus b$) and factoring the
double sum. Apply with $\phi=\psi\oplus\lambda$, $\theta=\theta_J$.
$\square$

This is the M018 moment identity with $e_i$ replaced by general
$\eta$; M018 is the case $E=\{e_i:i\in I\}$. Note
$A_{\eta,1}=-2$, $B_{\eta,1}=\beta_\eta$, and the $p\in\{1,2\}$
determinant is $\beta_\eta(4-\beta_\eta^2)$, which is why M018's
full-set argument needed $\beta_\eta\notin\{0,\pm2\}$ to invert over
$p$. The triangular argument below uses only $p=1$ and
$\beta_\eta\ne0$, at the price of using all subsets $I$ — a price
Hist happily pays, since every $M(E,\psi;p)$ is Hist-determined.

## 3. Isolation of a flipped character

Suppose $\mathrm{Hist}(x)=\mathrm{Hist}(y)$, equal margins,
$\alpha_i\ne0$ for all $i$. By M018 Proposition 1,
$|\hat y|=|\hat x|$; write $S=\{\chi:\hat x(\chi)\ne0\}$ and
$t_\chi=\hat y(\chi)/\hat x(\chi)\in\{\pm1\}$ on $S$, with $t_0=1$ and
$t_{e_i}=1$ (margins fix $\hat x(e_i)=\alpha_i$ exactly). It suffices
to show $t_\chi=1$ for all $\chi\in S$. Suppose not, and choose
$\chi\in S$ of minimal weight $r=\mathrm{wt}(\chi)$ with
$t_\chi=-1$; then $r\ge2$ and $t_\theta=1$ for every
$\theta\in S$ of weight $<r$. Put $X=\hat x(\chi)\ne0$, so
$\hat y(\chi)=-X$.

**Lemma 4 (subset moments isolate $X$).** For every nonempty
$I\subsetneq\operatorname{supp}\chi$, let
$E_I=\{e_i:i\in I\}$, $\psi=\chi$, $p=(1,\dots,1)$, and
$M_I=M(E_I,\chi;p)$. Then
$$
M_I=\mathrm{Known}_I+X\,Q_I,\qquad
Q_I=2^{1-|I|}\sum_{\emptyset\ne J\subseteq I}
\Bigl(\prod_{i\in J}\alpha_i\Bigr)(-2)^{|I|-|J|}\,
z_{\operatorname{supp}\chi\setminus J},
\tag{3}
$$
where $\mathrm{Known}_I$ and $Q_I$ take the same values for $x$ and
$y$. Consequently $Q_I=0$ for every such $I$.

*Proof.* Apply Lemma 3 with $E=E_I$. Here
$\operatorname{span}E_I$ is the coordinate subspace on $I$,
$\theta_J=e_J:=\sum_{i\in J}e_i$, $c_J=(\prod_{i\in J}\alpha_i)
(-2)^{|I|-|J|}$ (margins, hence the same for $y$), and
$\operatorname{rank}E_I=|I|$. Every character in (2) is a
subcharacter of $\chi$: $\chi\oplus\lambda$ and
$\chi\oplus\lambda\oplus e_J$ for $\lambda\in\operatorname{span}E_I$,
and $e_J$ in the $d=0$ sum. The factor $\hat x(\chi)$ occurs in the
aliasing sum exactly when $\lambda=0$ (first factor) or
$\lambda=e_J$ (second factor); for $J\ne\emptyset$ these are distinct
terms, each contributing
$c_J\,X\,z_{\operatorname{supp}\chi\setminus J}$ (since
$\chi\oplus e_J$ is the subcharacter on
$\operatorname{supp}\chi\setminus J$), giving the coefficient $Q_I$
in (3) after the factor $2^{-|I|}$. For $J=\emptyset$ the
$\lambda=0$ term is $c_\emptyset X^2$, a magnitude, equal for $y$.
Every remaining aliasing factor is a proper subcharacter of $\chi$,
of weight $<r$, hence has $t=1$ by minimality (or vanishes for both
tables); the $d=0$ terms $\hat x(e_J)$, $J\subseteq I\subsetneq
\operatorname{supp}\chi$, are likewise proper subcharacters. So all
non-$X$-linear terms collect into $\mathrm{Known}_I$, equal for $x$
and $y$; and $Q_I$ is built from $\alpha_i$ and
$z_{\operatorname{supp}\chi\setminus J}$ with
$1\le|\operatorname{supp}\chi\setminus J|\le r-1$, also equal for
$x$ and $y$. Hist equality gives $M_I(x)=M_I(y)$, i.e.
$\mathrm{Known}_I+XQ_I=\mathrm{Known}_I-XQ_I$, and $X\ne0$ gives
$Q_I=0$. $\square$

Note what isolation costs: $\psi=\chi$ and $E$ supported inside
$\operatorname{supp}\chi$ keep every aliasing character a subcharacter
of $\chi$, so no other flipped character (weight $\ge r$) can enter.

**Proposition 5 (generalized $\eta$ rescue criterion).** Let
$E=\{\eta_1,\dots,\eta_m\}$ be independent proper subcharacters of
$\chi$ (so $\mathrm{wt}(\eta_j)<r$ and $t_{\eta_j}=1$ by minimality;
in particular weight $\le3$ is allowed but not required), $p=(1,\dots,1)$,
$\psi=\chi$. Then $M(E,\chi;p)=\mathrm{Known}_E+XQ_E$ with
$\mathrm{Known}_E,Q_E$ equal for $x$ and $y$, where
$$
Q_E=2^{1-m}\sum_{\emptyset\ne J\subseteq E}c_J\,
z_{\operatorname{supp}\chi\setminus\operatorname{supp}\theta_J}
-\sum_{J:\,\theta_J=\chi}c_J,\qquad
c_J=\prod_{j\in J}\beta_{\eta_j}\,(-2)^{m-|J|}.
\tag{4}
$$
Hence a flipped $\chi$ forces $Q_E=0$ for every such $E$; any $E$
with $Q_E\ne0$ rescues (forces $t_\chi=1$). For a pair
$E=\{\eta_1,\eta_2\}$ with $\beta_{\eta_1}\beta_{\eta_2}\ne0$, the
singleton terms in (4) vanish by the $m=1$ case
($\beta_\eta z_{\operatorname{supp}\chi\setminus\operatorname{supp}\eta}=0$,
the no-(T3) pairing), so $Q_E=0$ forces
$z_{\operatorname{supp}\chi\setminus\operatorname{supp}(\eta_1\oplus\eta_2)}=0$
(the case $\eta_1\oplus\eta_2=\chi$ is already excluded by the
singleton pairing, since then
$\operatorname{supp}\chi\setminus\operatorname{supp}\eta_1
=\operatorname{supp}\eta_2$ and $\beta_{\eta_1}\beta_{\eta_2}\ne0$
contradicts $\beta_{\eta_1}z_{\operatorname{supp}\chi\setminus
\operatorname{supp}\eta_1}=0$). No condition $|\beta_\eta|\notin\{0,2\}$ is
needed at $p=1$ once lower-order terms are killed triangularly; that
condition is only what $p$-inversion for a single fixed $E$ would
require. Lemma 4 is Proposition 5 at $\eta_j=e_{i_j}$, and §4 shows
those $E$ already make the rescue-blocked locus empty: there is no
arithmetic configuration — all weight-2/3 subcharacters small or zero
included — in which every $Q_E$ vanishes, because the $e_i$-subset
equations alone are inconsistent with $\alpha_i\ne0$.

*Proof of Proposition 5.* Identical term analysis to Lemma 4:
aliasing characters are subcharacters of $\chi$; $X$ occurs exactly
for $\lambda=0$ and $\lambda=\theta_J$ ($J\ne\emptyset$, so
$\theta_J\ne0$ by independence), contributing
$2^{1-m}c_JXz_{\operatorname{supp}\chi\setminus\operatorname{supp}\theta_J}$;
the $d=0$ sum contributes $-c_JX$ exactly when $\theta_J=\chi$, and
proper-subcharacter values otherwise; $c_J$ is built from
$\beta_{\eta_j}$, equal for $y$ since $t_{\eta_j}=1$. $\square$

## 4. Triangular vanishing and contradiction

**Proof of Theorem 1.** Keep $\chi,r,X$ as above, so $Q_I=0$ for all
nonempty $I\subsetneq\operatorname{supp}\chi$ by Lemma 4.

*Claim.* $z_T=0$ for every $T\subsetneq\operatorname{supp}\chi$ with
$|T|\ge2$.

Indeed, induct on $j=|I|$ for $1\le j\le r-2$ (vacuous if $r=2$) to
show $z_{\operatorname{supp}\chi\setminus I}=0$. For $|I|=j$, equation
$Q_I=0$ in (3) is a sum over nonempty $J\subseteq I$. Terms with
$J\subsetneq I$ involve $z_{\operatorname{supp}\chi\setminus J}$ with
$|J|<j\le r-2$, which vanish by the induction hypothesis (for $j=1$
there are no such terms). The remaining term $J=I$ has coefficient
$2^{1-j}\prod_{i\in I}\alpha_i\ne0$, since every $\alpha_i\ne0$ —
bad coordinates included. Hence
$z_{\operatorname{supp}\chi\setminus I}=0$. As $I$ ranges over subsets
of size $1,\dots,r-2$, $\operatorname{supp}\chi\setminus I$ ranges
over proper subsets $T$ of size $r-1,\dots,2$, proving the claim.

Now take $I=\operatorname{supp}\chi\setminus\{j_0\}$ for any
$j_0\in\operatorname{supp}\chi$ (so $|I|=r-1\ge1$). In $Q_I$, every
term with $J\subsetneq I$, $J\ne\emptyset$, involves
$z_{\operatorname{supp}\chi\setminus J}$ with
$2\le|\operatorname{supp}\chi\setminus J|\le r-1$, hence vanishes by
the Claim (if $r=2$ there are no such terms). The term $J=I$ is
$$
2^{1-(r-1)}\Bigl(\prod_{i\in I}\alpha_i\Bigr)z_{\{j_0\}}
=2^{2-r}\prod_{i\in\operatorname{supp}\chi}\alpha_i\ne0.
$$
Thus $Q_I\ne0$, contradicting Lemma 4. So no minimal flipped $\chi$
exists: $t_\chi=1$ for all $\chi\in S$, $\hat y=\hat x$, and $x=y$ by
Fourier inversion. $\square$

**Where M018's obstruction went.** M018 fixed
$I=\operatorname{supp}\chi\setminus\{j_0\}$ and varied $p$; at a bad
coordinate $B_{i,p}/A_{i,p}=-\alpha_i/2$ for all $p$, so that system
loses rank and $Q_{\chi,j_0}(p)=0$ for all $p$ is a genuine possible
equation. But $Q_I=0$ must hold simultaneously for **all** proper
nonempty $I$, and those equations are triangular: $Q_{\{i\}}=0$ forces
$z_{\operatorname{supp}\chi\setminus\{i\}}=0$ (the old no-(T3)
pairing, since $\alpha_i\ne0$); $Q_{\{i,j\}}=0$ then forces
$z_{\operatorname{supp}\chi\setminus\{i,j\}}=0$ (a (T4)-type vanishing
obtained from Hist alone, with no Triple input and no condition on
$\alpha_i,\alpha_j$ beyond nonzero); and so on up to the final
nonzero diagonal. In rescue language: a rescue-blocked arithmetic
configuration — every weight-2/3 subcharacter of $\chi$ small or zero,
no good $\eta$ available — is irrelevant, because the rescuing
characters are the $e_i$ themselves, used one subset at a time.
Parseval, projection, Step2, Triple/(T4) are not needed for the
binary partition locus; Step2 and Triple remain relevant outside
partition families, where this Fourier isolation is unavailable.

**Remaining locus.** None within the hypotheses: binary tables, equal
margins, $\alpha_i\ne0$ on $\operatorname{supp}\chi$ (in particular
all $s_i\ne N/2$), A- or D-model. Explicitly not covered: half margins
$s_i=N/2$; non-binary tables (RECOVERY018, cited); general subsystem
tuples outside partition families; detector chirality in $D_{2m}$
(M018 §3, still open). **Falsifier:** two distinct binary tables with
equal margins, no $s_i=N/2$, and equal Hist in either model — by the
proof, such a pair would have to violate the histogram formula, the
M018 reduction $|\hat y|=|\hat x|$ with $t_{e_i}=1$, or the
Hist$_D$/Hist$_A$ equivalence, so any claimed example should be
checked against those three inputs first.

## 5. Numeric verification

`theory/verify019.py` (seed 6089, exact integer/Fraction arithmetic,
~20 s) checks every identity used above; it verifies the algebra, and
is not a substitute for the proof. All checks passed:

- **Histogram formula and (1):** $v_{a,d}$ against direct A-model
  neighbor counting (inner product $=1$) on random binary tables at
  $k=4$: 2,536 roots; $L_\eta$ formula for all $\eta$: 40,576 checks.
- **Master identity (2):** 288 random choices of general $E$ (arbitrary
  characters, not only $e_i$), exponents $p_\eta\in\{1,2,3\}$, and
  $\psi$, over 24 random binary tables ($k=5$–$8$), including 5
  near-half tables with three bad coordinates
  ($|\alpha_i|=2$, $i=0,1,2$; all $\alpha_i\ne0$) at
  $(k,N)=(5,16),(6,20),(6,32),(7,34),(8,60)$. For the 12 tables with
  $k\le6$, the moment computed from Hist fibers equals the root-sum
  form in all 144 cases, confirming Hist-determination as used.
- **Lemma 4:** $Q_I$ formula (3) against the coefficient of $X$
  extracted from the aliasing expression by finite difference in
  $z_{\operatorname{supp}\chi}$, for all proper nonempty
  $I\subsetneq\operatorname{supp}\chi$ over random $\chi$:
  1,718 checks. Triangular final step (proper subcharacter values of
  size $\ge2$ set to $0$ $\Rightarrow$
  $Q_{\operatorname{supp}\chi\setminus\{j_0\}}
  =2^{2-r}\prod\alpha_i\ne0$): 71 checks. Note $Q_I$ need not vanish
  for a single table; vanishing is forced only under the flipped-pair
  assumption, which is exactly the contradiction.
- **D-model transfer:** $h_D=2h_A$ by direct sign-root neighbor
  counting at $k=4$: 2,192 roots over 20 tables; D-root multiplicity
  per fiber is exactly $2\times$ the A-model ordered-root count in
  all 20 tables, so $\mathrm{Hist}_D$ determines $\mathrm{Hist}_A$.
- **Collision sanity (not proof):** exhaustive binary $k=3$, equal
  margins, no $s_i=N/2$: 128 (margins, Hist) keys, zero collisions
  (M018 already certifies $k\le4$); 60 random near-half equal-margin
  pairs at $(k,N)=(6,20),(7,34)$ with $\ge2$ bad coordinates: Hist
  differs in every case.

## References

Fourier analysis on $(\mathbb Z/2)^k$; bispectrum/trispectrum sign
flips (Jaming–Kolountzakis; Bendory–Edidin–Kreymer); Godsil–McKay
switching (1982); Weisfeiler–Leman (1968). Programme: M016 partition
formulas, M017 $J^*$ certificate, M018 THEORY018 (Proposition 1,
Theorem 1, §2 (T3)/(T4)) and RECOVERY018 (non-binary recovery, Lemma D
Hist$_D$/Hist$_A$ equivalence). E8 Structural Atlas 1.0,
DOI 10.5281/zenodo.25718183. Prior art is classical throughout;
novelty conditional.
