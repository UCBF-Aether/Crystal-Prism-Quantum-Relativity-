# Mission 021, theory arm — The half-margin locus is empty

Crew 6091, 2026-12-28. Theory arm only.

**Status labels.** **Theorem/Lemma/Corollary** = proved here from the
stated hypotheses, citing M018/M019/M020 where named. **Certificate** =
finite exact computation, stated with its domain. Machinery is classical
(Fourier analysis on $(\mathbb Z/2)^k$, bispectrum sign flips, character
moments of histogram data); novelty is conditional on the assembly, and
no first/only or physics claim is made. Ledger stays 84; Atlas 1.0
frozen, DOI 10.5281/zenodo.25718183. No contact, no GitHub, no package.

**Headline verdict: theorem, no collision, locus empty.** The M020
half-margin locus (L1)–(L8) contains no counterexample at any $k$,
in particular none at $k\ge6$. In fact the argument proves more:
**Hist alone is complete on binary partition tables for every $k$ and
every margin pattern**, including half margins. Hence $J^*$ is
complete on partition families (Step2 determines Hist), and with
RECOVERY018 (non-binary tables) Hist is complete on all partition
families. The point missed in M019/M020 is the choice of moment
characters: M019 used subcharacters $\eta\subsetneq\operatorname{supp}\chi$
of a minimal flipped character, and M020 showed that rescue is
impossible when $b=1$ along that route. The rescuing characters are
not subcharacters of $\chi$ at all — they are the characters of a
**bad relation** itself, used as the moment set $E$, and induction on
the relation length $L$ does the rest. Step2 moments and binary
realizability against the delta-parity marginal are not needed:
Hist moments already forbid bad relations of every length, so the
delta-parity marginal and a bad relation cannot coexist with a second
binary Hist-equal table. This strengthens M020's "$J^*$ needs
$L\ge5$" to "no bad relation of any length $L\ge3$ survives Hist".

## 1. Setup and sign-flip reduction

Partition families as in M016–M020: binary pattern table $x$ on
$\{0,1\}^k$, $A=\operatorname{supp}x$, $N=|A|$, margins
$s_i=\sum_{\alpha_i=1}x_\alpha$, $\alpha_i=\hat x(e_i)=N-2s_i$,
$H=\{i:s_i=N/2\}$, $G=[k]\setminus H$. Hist is per fiber $d$ the
multiset of
$$
v_{a,d}(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d],\qquad b=a^d,
$$
over ordered roots $a,b\in A$, $a\ne b$ (A-model); $h_D=2h_A$ and
$\mathrm{Hist}_D\leftrightarrow\mathrm{Hist}_A$ exactly (M018 §1,
RECOVERY018 Lemma D as corrected there). Everything is proved in the
A-model and transfers to the D-model.

Let $y$ be binary with equal margins and $\mathrm{Hist}(y)=
\mathrm{Hist}(x)$. Hist determines $|\hat x|$ and the bispectrum
(M018 Proposition 1; M020 §1 — the proof uses only that Hist
determines $B$, with no hypothesis on margins). Write
$S=\{\chi:\hat x(\chi)\ne0\}=\{\chi:\hat y(\chi)\ne0\}$ and
$\hat y(\chi)=(-1)^{u_\chi}\hat x(\chi)$, $u_\chi\in\mathbb F_2$, on
$S$. Then $u_0=0$, and $u_{e_i}=0$ for $i\in G$ (equal margins),
$e_i\notin S$ for $i\in H$. Also $y$ is an $H$-flip of $x$
(translation by $\tau$ supported on $H$) iff
$u_\chi=\chi_H\cdot\tau$ for all $\chi\in S$ (M020 §1). A
counterexample is exactly a sign pattern $u$ on $S$ that is not
$H$-linear, realised by a second binary table with equal Hist.

**Definition.** $(T_L)$ is the statement: for every multiset
$\theta_1,\dots,\theta_L\in S$ with
$\theta_1\oplus\cdots\oplus\theta_L=0$ (xor in $\mathbb F_2^k$),
$\sum_i u_{\theta_i}=0$ in $\mathbb F_2$. A **bad relation of length
$L$** is a multiset violating $(T_L)$. M018 Theorem 2 is $(T_3)$
(bispectrum) and $(T_4)$ under Triple; M020 Proposition 7 produces a
bad relation from non-$H$-linearity of $u$, with supports covering
$[k]$, and excludes $L\le3$ for Hist, $L\le4$ for $J^*$.

$(T_1)$ and $(T_2)$ are trivial: $L=1$ forces $\theta_1=0$, $u_0=0$;
$L=2$ forces $\theta_1=\theta_2$, so the $u$-sum is $2u_{\theta_1}=0$.
$(T_3)$ is the bispectrum constraint: $\theta_3=\theta_1\oplus
\theta_2\in S$ gives $u_{\theta_1}+u_{\theta_2}+u_{\theta_3}=0$
(M018 Theorem 2), repetitions included.

## 2. Hist moments as xor-zero monomials

For a character $\eta$ write
$L_\eta(v)=\sum_e(-1)^{\eta\cdot e}v(e)$. For a root $(a,d)$,
$d\ne0$, with $\eta\cdot d=0$,
$L_\eta(v_{a,d})/2=(-1)^{\eta\cdot a}\hat x(\eta)-2$, and
$L_\eta(v_{a,d})=0$ if $\eta\cdot d=1$ (M019 §2). Hence for any list
$E=\{\eta_1,\dots,\eta_m\}$ of characters and any character $\psi$,
Hist determines
$$
M(E,\psi)=\sum_{\substack{d\ne0\\ \eta\cdot d=0\ \forall\eta\in E}}
(-1)^{\psi\cdot d}\sum_{\text{roots in fiber }d}
\prod_{\eta\in E}\bigl(L_\eta(v)/2\bigr),
$$
since Hist gives the multiset of $v$ in each fiber $d$. This is
M019 Lemma 3 at exponents $p=(1,\dots,1)$, restated in the form the
induction needs.

**Lemma 1 (monomial expansion).** Let $E=\{\eta_1,\dots,\eta_m\}$,
$\theta_J=\bigoplus_{j\in J}\eta_j$ for $J\subseteq[m]$, and
$c_J=(\prod_{j\in J}\hat x(\eta_j))(-2)^{m-|J|}$. Then
$$
M(E,\psi)=2^{-\operatorname{rank}E}\sum_{J\subseteq[m]}c_J
\sum_{\lambda\in\operatorname{span}E}
\hat x(\psi\oplus\lambda)\,\hat x(\psi\oplus\lambda\oplus\theta_J)
\;-\;\sum_{J\subseteq[m]}c_J\,\hat x(\theta_J).
\tag{1}
$$
Every summand is a constant multiple of a monomial
$\prod_{\theta\in\mathcal F}\hat x(\theta)$ whose factor multiset
$\mathcal F$ xors to $0$: on the right
$\mathcal F=\{\eta_j:j\in J\}\cup\{\psi\oplus\lambda,
\psi\oplus\lambda\oplus\theta_J\}$, of size $|J|+2\le m+2$; on the
left $\mathcal F=\{\eta_j:j\in J\}\cup\{\theta_J\}$, of size
$|J|+1\le m+1$. Under $x\mapsto y$ each monomial is multiplied by
$(-1)^{\sum_{\theta\in\mathcal F}u_\theta}$ (the $\hat x(\eta_j)$
factors inside $c_J$ included), and is $0$ for both tables if any
factor character lies outside $S$.

*Proof.* M019 Lemma 3 with $p=(1,\dots,1)$: there
$A_{\eta,1}=-2$, $B_{\eta,1}=\hat x(\eta)$, and (1) is its identity
(2) rearranged. The xor computations are
$\theta_J\oplus(\psi\oplus\lambda)\oplus
(\psi\oplus\lambda\oplus\theta_J)=0$ and
$\theta_J\oplus\theta_J=0$. Binary $x$ is used exactly where M019
uses it: the $d=0$ correction term, via $x_a^2=x_a$. $\square$

Note what Lemma 1 does **not** require: no relation between $E$,
$\psi$ and any flipped character $\chi$, no subcharacter condition,
no covering condition. The M020 covering principle — a moment
supported inside a proper coordinate set $T$ is determined by the
marginal $\mathrm{Hist}(x_T)$ — is consistent with what follows: a
bad relation cannot be supported inside a proper $T$, because
M020 Lemma 1 makes $u$ $H$-linear on every proper marginal, so the
moment characters chosen below automatically cover $[k]$.

## 3. Induction on relation length: Hist forbids every bad relation

**Theorem 2.** $(T_L)$ holds for every $L\ge1$. Equivalently, there
is no bad relation of any length: whenever
$\theta_1,\dots,\theta_L\in S$ xor to $0$, $\sum u_{\theta_i}=0$.

*Proof.* Induction on $L$. $L\le3$ is §1. Fix $L\ge4$, assume
$(T_j)$ for all $j<L$, and suppose
$\theta_1,\dots,\theta_L\in S$ xor to $0$ with
$\sum_i u_{\theta_i}=1$ (a bad relation of length $L$).

*Step 1: $\eta_1,\dots,\eta_m$ are independent*, where
$m=L-2$ and $\eta_j=\theta_j$ for $j\le m$. Otherwise some nonempty
$J\subseteq[m]$ has $\bigoplus_{j\in J}\eta_j=0$. The sub-multiset
$J$ and its complement in $\{\theta_1,\dots,\theta_L\}$ are then
both xor-zero relations, of lengths $<L$, whose $u$-sums add to $1$;
one of them has $u$-sum $1$. Its length is not $1$ or $2$ (those
$u$-sums are always $0$, §1), so it is a bad relation of length
between $3$ and $L-1$, contradicting the induction hypothesis.

*Step 2: the moment.* Put $E=\{\eta_1,\dots,\eta_m\}$,
$\psi=\theta_{L-1}$, so $\theta_L=\psi\oplus\theta_{[m]}$ by the
xor-zero hypothesis. Apply Lemma 1 to $M(E,\psi)$; by Step 1,
$\operatorname{rank}E=m$ and $\lambda\in\operatorname{span}E$
corresponds bijectively to subsets $\Lambda\subseteq[m]$ via
$\lambda=\bigoplus_{j\in\Lambda}\eta_j$. Hist equality gives
$M(E,\psi)$ the same value for $x$ and $y$. We compare the monomial
expansions term by term.

*Step 3: monomials of degree $<L$ are invariant.* A monomial of
degree $d<L$ with all factor characters in $S$ has factor multiset
xoring to $0$ (Lemma 1), so its sign multiplier is
$(-1)^{\sum u}=1$ by $(T_d)$ — trivially for $d\le2$, by hypothesis
for $3\le d<L$. Monomials with a factor outside $S$ vanish for both
tables.

*Step 4: monomials of degree $L$.* By Lemma 1 these are exactly the
right-hand terms with $J=[m]$:
$$
2^{-m}\Bigl(\prod_{j=1}^m\hat x(\eta_j)\Bigr)
\hat x(\psi\oplus\lambda)\,\hat x(\psi\oplus\lambda\oplus\theta_{[m]}),
\qquad \lambda\in\operatorname{span}E.
$$
For $\lambda=0$ and $\lambda=\theta_{[m]}$ the factor multiset is
$\{\theta_1,\dots,\theta_L\}$ (in some order): two equal **main
terms**, each $2^{-(L-2)}\prod_{i=1}^L\hat x(\theta_i)\ne0$, with
sign multiplier $(-1)^{\sum u_{\theta_i}}=-1$.

For $\lambda=\bigoplus_{j\in\Lambda}\eta_j$ with $\Lambda$ nonempty
and proper, the term vanishes, because
$\hat x(\psi\oplus\lambda)=0$. Indeed, suppose
$A:=\psi\oplus\lambda\in S$. Two lower relations pass through $A$:
$$
\{\eta_j:j\in\Lambda\}\cup\{\psi,A\},
\qquad
\{\eta_j:j\notin\Lambda\}\cup\{\theta_L,A\},
$$
both xor to $0$ — for the second,
$(\theta_{[m]}\oplus\lambda)\oplus\theta_L\oplus A
=(\theta_{[m]}\oplus\lambda)\oplus(\psi\oplus\theta_{[m]})
\oplus(\psi\oplus\lambda)=0$ — and their lengths are
$|\Lambda|+2$ and $L-|\Lambda|$, both in $[3,L-1]$ since
$1\le|\Lambda|\le m-1=L-3$. By $(T_{|\Lambda|+2})$ and
$(T_{L-|\Lambda|})$,
$$
\sum_{j\in\Lambda}u_{\eta_j}+u_\psi+u_A=0,
\qquad
\sum_{j\notin\Lambda}u_{\eta_j}+u_{\theta_L}+u_A=0.
$$
Adding gives $\sum_{i=1}^L u_{\theta_i}=0$, contradicting the bad
relation. Hence $A\notin S$ and every shifted degree-$L$ monomial
is $0$ for both tables. (This is the eta-isolation step: the
shifted characters are not merely sign-controlled, they are forced
out of the Fourier support by the lower relations. No hypothesis on
$\hat x$ at shifted characters is needed.)

*Step 5: contradiction.* Therefore
$$
M_y(E,\psi)-M_x(E,\psi)
=-2\cdot\Bigl(2\cdot2^{-(L-2)}\prod_{i=1}^L\hat x(\theta_i)\Bigr)
=-2^{\,4-L}\prod_{i=1}^L\hat x(\theta_i)\ne0,
$$
contradicting Hist equality. So no bad relation of length $L$
exists, completing the induction. $\square$

**Remark (where M019/M020 stopped).** M019's triangular argument is
the case analysis of Lemma 1 with $E$ ranging over subsets of
$\operatorname{supp}\chi$; it closes $b=0$ and, per M020, cannot
close $b\ge1$ because every proper subcharacter in $S$ misses the
half coordinate when $b=1$. Theorem 2 instead takes $E$ from a bad
relation, whose characters are typically **outside**
$\operatorname{supp}\chi$ and cover $[k]$ (M020 Proposition 7).
The induction replaces M019's triangular vanishing of subcharacter
values: lower relations $(T_j)$, $j<L$, simultaneously make all
lower-degree monomials invariant and force the shifted characters
$\psi\oplus\lambda$ out of $S$. Step2 moments are not needed —
Step2 equality implies Hist equality (M018 Proposition 4), so the
theorem applies a fortiori — and neither is binary realizability
against the delta-parity marginal: the marginal structure of M020
Theorem 6 can occur for a single table (§5), but Theorem 2 shows no
second binary table with equal Hist can realise the accompanying
bad relation, at any length.

## 4. Completeness

**Corollary 3 ($u$ is linear).** There is $\tau\in\mathbb F_2^k$ with
$u_\chi=\chi\cdot\tau$ for all $\chi\in S$.

*Proof.* Choose a basis of $\operatorname{span}S$ from elements of
$S$ and let $\phi$ be the linear functional on
$\operatorname{span}S$ matching $u$ on the basis. For
$\chi\in S$, $\chi$ xor the basis elements in its expansion is an
xor-zero multiset in $S$; if its length is $1$ then $\chi=0$, if
$2$ then $\chi$ is a basis element, and if $\ge3$ then Theorem 2
gives $u_\chi=\phi(\chi)$. Extend $\phi$ to $\mathbb F_2^k$;
$\phi(\chi)=\chi\cdot\tau$ for some $\tau$. $\square$

**Theorem 4 (binary Hist completeness, all margins).** Let $x,y$ be
binary tables on $\{0,1\}^k$, any $k$, with equal margins and
$\mathrm{Hist}(x)=\mathrm{Hist}(y)$ (A- or D-model). Then $y$ is the
flip of $x$ by a vector $\tau$ supported on the half-margin set $H$.
In particular, if $H=\emptyset$ then $x=y$ (M019 Theorem 1), and if
$H\ne\emptyset$ the M020 locus (L1)–(L8) is empty: no minimal
counterexample exists at $k\ge6$, or at any $k$.

*Proof.* By Corollary 3, $\hat y(\chi)=(-1)^{\chi\cdot\tau}
\hat x(\chi)$ on $S$, and both transforms vanish off $S$; Fourier
inversion gives $y_\alpha=x_{\alpha\oplus\tau}$ for all $\alpha$.
The margin of $y$ at coordinate $i$ is $s_i$ if $\tau_i=0$ and
$N-s_i$ if $\tau_i=1$; equal margins with $s_i\ne N/2$ force
$\tau_i=0$ for $i\in G$. $\square$

**Corollary 5 (partition completeness of Hist and $J^*$).** Hist is
complete on partition families for every $k$ and all margins, in
both models; hence so is $J^*$ there.

*Proof.* Binary tables: Theorem 4 (equal margins up to flips are
recovered from Hist fiber sizes, M019 Theorem 1 remark; the two
cases cannot cross-collide since the $d=0$ fiber is nonempty iff
$\max_\alpha x_\alpha\ge2$). Non-binary tables
($\max_\alpha x_\alpha\ge2$): RECOVERY018, cited. $J^*$: Step2
determines Hist (M018 Proposition 4), so $J^*$-equality implies
Hist-equality on partition families; Triple's $(T_4)$ sign
constraint is now a corollary of Hist alone (Theorem 2 at $L=4$),
and the detector is identically zero on partition families
(M020 §5) and in any case unnecessary there. $\square$

**Boundaries, stated plainly.** (i) Equal margins are used only in
the last step of Theorem 4; without them the conclusion is $y$ a
flip of $x$ by an arbitrary $\tau$, i.e. Hist determines a binary
table up to per-bit flips. (ii) Binary is essential to Lemma 1
(the $d=0$ correction); the non-binary case is RECOVERY018's, not
reproved here. (iii) Nothing is claimed outside partition families:
general subsystem tuples, detector chirality in $D_{2m}$, and
$J^*$-completeness there remain as M018 left them. (iv) The
delta-parity marginal, subset-moment vanishing, and
decomposition-freeness of M020 (L3)–(L5) are not contradicted as
single-table structure; what Theorem 2 excludes is their
coexistence with a bad relation realised by a second binary
Hist-equal table. (L6)–(L7) are superseded: bad relations of length
$4$ and $5$ are excluded by Hist moments directly, not only by
Triple/Step2, and likewise every $L\ge6$.

## 5. Numeric verification

`theory/verify_theory.py` (seed 6091, exact integer/Fraction
arithmetic, $\approx$32 s) checks the identities used above; it
verifies algebra and finite cases, and is not a substitute for the
proof. All checks passed:

- **Moment identity (Lemma 1):** $M(E,\psi)$ computed from Hist
  fibers equals the monomial expansion, 240 checks on random binary
  tables at $k=6$, $|E|\in\{1,2,3,4\}$; all 20,824 monomials have
  xor-zero factor multisets of degree $\le|E|+2$.
- **Length-4 bad relation, explicit pair:** quadratic tables
  $A=\{6,7,10,11,12,13,14,15,17,19,21,22,25,26,28,30\}$,
  $B=\{3,5,6,7,10,12,14,15,17,22,25,26,27,28,29,30\}$ at $k=5$,
  equal margins $(8,10,10,10,8)$ (half margins at coordinates
  $0,4$), $|\hat x|=|\hat y|$, $(T_3)$ holds, Hist differs, $B$ not
  a translate of $A$. Bad relation $(2,8,18,24)$; shifted characters
  $16,26$ have $\hat x=0$ as Step 4 forces; moment
  $M(\{2,8\},18)$ is $160$ for $A$ and $-96$ for $B$, difference
  $-256=-\prod\hat x(\theta_i)$, exactly the Step 5 formula at
  $L=4$.
- **Induction algebra:** for $L=4,\dots,9$, random independent $E$
  and $\psi$, every proper nonempty $\Lambda$: both lower relations
  through $A=\psi\oplus\lambda$ xor to $0$ with lengths in
  $[3,L-1]$; 48,000 checks.
- **Sign linearity:** flips give $u_\chi=\chi\cdot\tau$ on $S$ and
  satisfy $(T_L)$, $L\le6$, 7,869 random relation checks at
  $k=6,7$; 60 random all-half-margin graph-table pairs at $k=7$
  (20 deliberate flips) have Hist equal exactly for the flips.
- **Step2/delta-parity sanity:** Step2 marginalises to Hist on 20
  random partition tables; the M020 delta-parity table
  $x_R=[3,2,1,2,1,2,2,1]$, $\hat x_R=[14,0,2,0,2,0,2,4]$, $c=1$,
  confirming single-table non-vacuity of (L5).

Consistency with prior certificates: exhaustive zero collisions at
$k\le5$ (M020 search arm) and annealed zero at $k=6,7$ are what
Theorem 4 predicts; the quadratic $B$-collisions of M018 are
separated by Hist because they carry length-4 bad relations, as the
explicit pair above shows.

## References

Fourier analysis on $(\mathbb Z/2)^k$; bispectrum/trispectrum sign
flips (Jaming–Kolountzakis; Bendory–Edidin–Kreymer); Godsil–McKay
switching (1982); Weisfeiler–Leman (1968). Programme: M016 partition
formulas, M017 $J^*$ certificate, M018 THEORY018 (Proposition 1,
Theorem 2, Proposition 4) and RECOVERY018 (non-binary recovery,
Lemma D), M019 THEORY019 (Lemma 3 moment identity, Theorem 1),
M020 THEORY020 (Lemma 1 marginal projection, Proposition 7 bad
relation, Theorem 6 delta-parity, Theorem 8 locus (L1)–(L8)).
E8 Structural Atlas 1.0, DOI 10.5281/zenodo.25718183. Prior art is
classical throughout; novelty conditional. Ledger 84.
