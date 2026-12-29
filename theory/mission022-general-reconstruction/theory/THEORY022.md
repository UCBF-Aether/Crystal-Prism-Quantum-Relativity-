# Mission 022, theory arm — Hostile audit of the Frame invariant $J_\Phi$

Crew 6092, 2026-12-28. Theory arm only. No contact.

**Status labels.** **Theorem/Lemma** = proved here from stated hypotheses
(standard root-system facts cited). **Counterexample** = explicit, checked
by hand or exact finite computation as noted. Machinery is classical
(individualization–refinement / canonical encoding, diagram automorphisms,
Weisfeiler–Leman); novelty is conditional on the assembly, and no first/only
or physics claim is made. Ledger stays 84; Atlas 1.0 frozen,
DOI 10.5281/zenodo.25718183.

## 0. Headline verdict

**The claim as stated is false. A corrected version is true, and its proof
is essentially trivial — completeness is bought by enumerating all bases,
i.e. it is a canonical encoding in disguise, not a WL-type compression.**

Precisely, with $\Phi$ fixed irreducible simply-laced of rank $r$,
$\mathcal S=(\Phi_1,\dots,\Phi_k)$ an ordered tuple, color
$c(\rho)\in\{0,1\}^k$ the membership pattern, and

$$\mathrm{Frame}(\mathcal S)=\Bigl\{\!\!\Bigl\{
\bigl((\alpha_i,\alpha_j)_{i,j},\;
\{\!\!\{(c(\rho),((\rho,\alpha_i))_i):\rho\in\Phi\}\!\!\}\bigr)
:\alpha\in\Phi^r\text{ lin.\ indep.}\Bigr\}\!\!\Bigr\},$$

plus, for $\Phi=D_{2m}$, $\mathrm{DetectorFrame}$ = multiset over
$\Xi\in\mathcal F_a$ (a fixed split $W$-orbit family, outer image
$\mathcal F_b$) of $\mathrm{Frame}(\mathcal S,\Xi)$ with $\Xi$ appended as
role $k+1$:

1. **Frame equality $\iff$ $\mathrm{Aut}(\Phi)$-equivalence**, for arbitrary
   ordered tuples of *subsets*, any $k$. This part is a theorem (§2). It is
   **not** $W$-equivalence in general: Frame is invariant under the full
   automorphism group, so it cannot see outer fusion at all.
2. **Subsets: claim false in $A_n\ (n\ge2)$, $D_{2m+1}$, $E_6$.** Explicit
   counterexample: ordered singleton simple roots vs. their diagram-
   automorphism image (§3). Frame (and every Aut-invariant layer) agrees;
   no $w\in W$ intertwines them. There is no detector in these types to
   rescue this, and none is needed for *subsystems* — but the proposal
   says "subsets/subsystems", and for subsets it fails.
3. **Subsystems: claim true except $D_4$.** If every $\Phi_i$ is a closed
   (negation-symmetric) subsystem, then in $A_n$, $D_{2m+1}$, $E_6$ the
   diagram automorphism acts as $w_0$ on each $\Phi_i$, so
   Aut-equivalence collapses to $W$-equivalence; in $E_7,E_8$ (and $A_1$)
   $\mathrm{Aut}=W$ outright; in $D_{2m}$, $m\ge3$, DetectorFrame breaks
   the remaining $\mathbb Z/2$ (§4). This holds even for arbitrary subsets
   in $E_7,E_8,A_1,D_{2m}\ (m\ge3)$.
4. **$D_4$: claim false with a single detector family.** Triality
   $\mathrm{Aut}/W\cong S_3$ permutes three $A_3$ families
   $\mathcal F_a,\mathcal F_b,\mathcal F_c$; a detector over $\mathcal F_a$
   alone is invariant under the stabilizer of $\mathcal F_a$ in Aut, which
   is strictly larger than $W$ (index 2 over $W$). Explicit collision:
   an $A_3$ subsystem in $\mathcal F_b$ vs. a coordinate $A_3$ in
   $\mathcal F_c$ — Frame equal, $\mathrm{DetectorFrame}_a$ equal, not
   $W$-equivalent (§4.3). Fix: detectors over two (or all three) families,
   or a probe family with trivial stabilizer in $S_3$; then completeness
   is restored (§4.4).
5. **$J^*$ general completeness remains open.** Frame/DetectorFrame
   *refines* every layer of $J^*=(\text{labels},\mathrm{Hist},
   \mathrm{Step2},\mathrm{Triple},\mathrm{Detector})$ (§6), so the
   corrected $J_\Phi$ separates everything $J^*$ separates and more; but
   nothing here proves or disproves that the polynomial-size $J^*$ is
   complete outside partition families. $J_\Phi$ is exponential in rank
   (§5): it settles existence of a complete invariant by brute-force
   individualization, which was never really in doubt, and says nothing
   about low-dimensional invariants. M021's Hist completeness on partition
   families (all margins, freeze hypotheses: partition model, binary +
   RECOVERY018 non-binary) is untouched and is *not* extended by Frame to
   any new Hist-type statement in general (§7).

The rest of this note is the audit trail: proof steps, where each can
break, the Aut-vs-$W$ table, split-family existence, cost bound,
projections, and the explicit counterexamples CE1/CE2/CE3, the $D_8$ $A_7$
outer pair, a detector-size insufficiency example in $D_6$, and the two
genuine counterexamples to the proposal itself (subsets; $D_4$).

## 1. Setup and hidden hypotheses

Fix one ambient $\Phi$ (the claim is meaningless for tuples in two
different root systems until an identification is chosen; Frame equality
across $\Phi,\Phi'$ of the same type gives an isometry $\Phi\to\Phi'$
carrying one tuple to the other, and "$W$-equivalent" then depends on the
identification). Roots normalized $(\rho,\rho)=2$, so inner products lie
in $\{-2,-1,0,1,2\}$. $W$ = Weyl group, $\mathrm{Aut}(\Phi)$ = orthogonal
maps of $V=\operatorname{span}\Phi$ preserving $\Phi$. Ordered tuples:
role permutations are *not* identified unless $W$ realizes them; colors
are ordered $k$-bit patterns, which is exactly right for this. $k$ is
arbitrary, including $k=0$ (trivial) and empty/full roles (colors still
well-defined). Frames exist (simple roots). $\mathcal F_a$ in $D_{2m}$ is
*extra data*: swapping the names $a\leftrightarrow b$ gives a different
(also complete, for $m\ge3$) invariant $\mathrm{DetectorFrame}_b$;
$J_\Phi$ is not canonical from $\Phi$ alone in $D_{2m}$, and equality must
be tested with the same fixed $\mathcal F_a$ on both sides.

Two hypotheses the proposal leaves implicit and the audit must pin down:

- **"Subsystem" must mean negation-symmetric** ($\Phi_i=-\Phi_i$, e.g.
  $\Phi_i=\Phi\cap V_i$). A tuple of *positive* roots of subsystems is a
  tuple of subsets and falls under counterexample 2 above.
- **DetectorFrame appends $\Xi$ as an extra role.** If $\Xi$ instead
  replaced or pooled with an existing role, the proof in §4.2 breaks.

## 2. Frame = Aut-equivalence: proof and stress test

**Lemma 1 (one entry already determines the Aut-class).** Fix a frame
$\alpha$ (ordered basis of $V$ consisting of roots) with Gram matrix $G$.
The profile map $\rho\mapsto v(\rho)=((\rho,\alpha_i))_i$ is injective on
$\Phi$, and $\rho=\sum_j (G^{-1}v(\rho))_j\,\alpha_j$. Hence the single
entry $(G,\{\!\!\{(c(\rho),v(\rho))\}\!\!\})$ reconstructs the colored
root set $(\Phi,c)$ up to the unique linear map sending $\alpha$ to any
chosen realization.

*Proof.* $\alpha$ is a basis of the $r$-dimensional $V$ (linear
independence of $r$ roots is the whole point of depth $r$); $G$ is
invertible over $\mathbb R$ — no lattice condition on $\alpha$ is needed,
coordinates are rational in general, and that is fine. $\square$

**Theorem 2.** $\mathrm{Frame}(\mathcal S)=\mathrm{Frame}(\mathcal S')$
iff some $g\in\mathrm{Aut}(\Phi)$ has $g\mathcal S=\mathcal S'$
componentwise. This holds for arbitrary subsets, any $k$, every type.

*Proof.* ($\Leftarrow$) $g$ permutes frames, preserves Gram matrices,
inner products, and transports colors; the multiset is unchanged. Note
this direction already shows Frame is an **Aut-invariant**, hence blind to
every outer fusion — the first hostile observation.

($\Rightarrow$) Pick any frame $\alpha$ for $\mathcal S$. Its entry occurs
in $\mathrm{Frame}(\mathcal S')$, so some frame $\alpha'$ for
$\mathcal S'$ has the same Gram matrix and the same profile multiset.
Define $L:V\to V$ by $L\alpha_i=\alpha'_i$. Equal Gram matrices $\Rightarrow$
$L$ is an orthogonal isometry. For each $\rho\in\Phi$, profile-multiset
equality gives $\rho'\in\Phi$ with $c'(\rho')=c(\rho)$ and
$v'(\rho')=v(\rho)$; by Lemma 1 applied on both sides (same $G$),
$\rho'=L\rho$. Injectivity of $v$ makes this a bijection, so
$L\Phi=\Phi$, i.e. $L\in\mathrm{Aut}(\Phi)$, and $c'(L\rho)=c(\rho)$ for
all $\rho$ means $L\Phi_i=\Phi_i'$ for every role $i$. $\square$

Stress points, all checked: multiplicities in the profile multiset are
$1$ per profile value (injectivity), so multiset equality is set equality
of profiles — no counting loophole. Permuting frame coordinates is
counted as a distinct frame with permuted Gram/profile; harmless.
Antipodes: $v(-\rho)=-v(\rho)$, and $c(-\rho)$ may differ from $c(\rho)$
for subsets; both are recorded, which is exactly why subsets work at the
Aut level. The extension isometry $L$ lands in $\mathrm{Aut}(\Phi)$, and
**nothing in the argument promotes $L$ to $W$** — that promotion is a
separate, type-dependent step, and it is where the proposal overclaims.

## 3. Aut vs $W$: the table, and the subset counterexample

Standard (Bourbaki, *Lie Groups and Lie Algebras* IV–VI; Humphreys §12):
$\mathrm{Aut}(\Phi)=W\rtimes\Gamma$, $\Gamma$ = Dynkin diagram
automorphisms: $\mathbb Z/2$ for $A_n\ (n\ge2)$, $D_n\ (n\ge5)$, $E_6$;
$S_3$ for $D_4$ (triality); trivial for $A_1,E_7,E_8$. The longest element
satisfies $w_0(\alpha_i)=-\alpha_{\tau(i)}$ for the diagram automorphism
$\tau$; $-1\in W$ iff $\tau$ is trivial or $\Phi=D_{2m}$ (where
$w_0=-1$ and $\tau$ is the odd sign flip, not $\pm w_0$).

| Type | $\Gamma$ | $\tau$ representative | Aut$\Rightarrow W$ for subsystems? | for subsets? |
|---|---|---|---|---|
| $A_1$ | $1$ | — | yes | yes |
| $A_n$, $n\ge2$ | $\mathbb Z/2$ | $-w_0$ | **yes** | **no** |
| $D_{2m+1}$, $m\ge2$ | $\mathbb Z/2$ | $-w_0$ = odd sign flip | **yes** | **no** |
| $E_6$ | $\mathbb Z/2$ | $-w_0$ | **yes** | **no** |
| $E_7,E_8$ | $1$ | — ($\mathrm{Aut}=W$) | yes | yes |
| $D_{2m}$, $m\ge3$ | $\mathbb Z/2$ | odd sign flip, $w_0=-1$ | no (needs detector) | no (detector fixes) |
| $D_4$ | $S_3$ | triality | no (single detector insufficient) | no |

**Why subsystems collapse in $A_n,D_{2m+1},E_6$.** Here $\tau=-w_0$. If
$\Phi_i=-\Phi_i$ then $\tau\Phi_i=-w_0\Phi_i=w_0\Phi_i$. So for
$L\in\mathrm{Aut}$, $L=w$ or $w\tau$, either way $L\mathcal S$ is
$W$-equivalent to $\mathcal S$ (M018 Theorem 3, same argument). Outer
fusion of subsystem tuples simply does not occur in these types; no
detector exists (every subsystem $W$-orbit is $\tau$-stable) and none is
needed.

**Counterexample (subsets, $A_n/D_{2m+1}/E_6$).** Let
$\mathcal S=(\{\alpha_1\},\dots,\{\alpha_r\})$, ordered singleton simple
roots, and $\mathcal S'=\tau\mathcal S=(\{\alpha_{\tau(1)}\},\dots)$.
$\tau\in\mathrm{Aut}$ so $\mathrm{Frame}(\mathcal S)=
\mathrm{Frame}(\mathcal S')$ by Theorem 2. If $w\in W$ had
$w\mathcal S=\mathcal S'$, then $w\alpha_i=\alpha_{\tau(i)}$ for all $i$;
$w$ permutes the simple roots, hence preserves the positive system,
hence $w=1$ ($W$ acts simply transitively on chambers) — but
$\tau\ne\mathrm{id}$ ($A_2$: swap $\alpha_1,\alpha_2$; $D_{2m+1}$: swap
the two spin nodes; $E_6$: the diagram flip). So $\mathcal S,\mathcal S'$
are Frame-equal, not $W$-equivalent, at $k=r$. The same pair defeats
*every* Aut-invariant invariant, so this is not a defect of Frame's
construction; it is a defect of the claim's scope. **Corrected scope:**
subsystems in these types, or subsets only in $A_1,E_7,E_8$ (and
$D_{2m}$, $m\ge3$, with detector).

## 4. The detector in $D_{2m}$: existence, proof, and the $D_4$ failure

### 4.1 Split family exists iff $D_{2m}$

M018 Theorem 3, reproved in one paragraph because the audit needs the
$D_4$ refinement. Subsystems are negation-symmetric, so in
$A_n,D_{2m+1},E_6$ every subsystem $W$-orbit is $\tau$-stable
($\tau=-w_0$); in $E_7,E_8,A_1$, $\Gamma=1$. In $D_{2m}$,
$\Xi_\varepsilon=\{\varepsilon_u e_u-\varepsilon_v e_v:u\ne v\}$,
$\varepsilon\in\{\pm1\}^{2m}$, is an $A_{2m-1}$ subsystem; $\varepsilon$
and $-\varepsilon$ give the same $\Xi$ and $2m$ is even, so the parity of
$\#\{u:\varepsilon_u=-1\}$ is well-defined; $W$ (even sign flips +
permutations) preserves it, $\tau$ (odd sign flip) reverses it. This gives
two $W$-orbits $\mathcal F_a,\mathcal F_b$, each of size $2^{2m-2}$
($D_6$: 16, the M017 $A5_a$ family; $D_8$: 64), swapped by $\tau$. For
$m\ge3$ these are the two $A_{2m-1}$ orbits. **For $D_4$ there is a third
$A_3$ family** $\mathcal F_c$: coordinate subsystems
$\{\pm e_i\pm e_j:i,j\ne t\}$, $t=1,\dots,4$ (roots supported off one
coordinate). Each family has 4 members; they are three distinct
$W$-orbits (support pattern: $\mathcal F_c$ members miss a coordinate,
$\mathcal F_a/\mathcal F_b$ members meet every coordinate; parity splits
the latter), one Aut-orbit, and triality $S_3$ permutes the three
families faithfully (the three outer nodes of the $D_4$ diagram). The odd
sign flip is the transposition $(\mathcal F_a\,\mathcal F_b)$ fixing
$\mathcal F_c$; the other transpositions and 3-cycles are the rest of
triality. The proposal's phrase "outer swaps $\mathcal F_a/\mathcal F_b$"
silently assumes $\Gamma=\mathbb Z/2$; in $D_4$ that is false.

### 4.2 $D_{2m}$, $m\ge3$: DetectorFrame works (subsets included)

**Theorem 3.** For $\Phi=D_{2m}$, $m\ge3$, $\mathcal F_a$ as above:
$\mathrm{Frame}(\mathcal S)=\mathrm{Frame}(\mathcal S')$ and
$\mathrm{DetectorFrame}_a(\mathcal S)=
\mathrm{DetectorFrame}_a(\mathcal S')$ iff $\mathcal S,\mathcal S'$ are
$W$-equivalent, for arbitrary ordered tuples of subsets, any $k$.

*Proof.* ($\Leftarrow$) $w\in W$ permutes $\mathcal F_a$ (it is a
$W$-orbit) and $\mathrm{Frame}(w\mathcal S,w\Xi)=
\mathrm{Frame}(\mathcal S,\Xi)$ by Theorem 2; reindex.

($\Rightarrow$) By Theorem 2, $\mathcal S'=L\mathcal S$,
$L\in\mathrm{Aut}$. If $L\in W$, done. Else $L\in\tau W$ (only two
cosets, $m\ge3$), and $\mathcal S'$ is $W$-equivalent to $\tau\mathcal S$
($W\triangleleft\mathrm{Aut}$); DetectorFrame is $W$-invariant, so it
suffices to derive a contradiction-or-collapse from
$\mathrm{DetectorFrame}_a(\mathcal S)=
\mathrm{DetectorFrame}_a(\tau\mathcal S)$. Now
$\mathrm{Frame}(\tau\mathcal S,\Xi)=
\mathrm{Frame}(\mathcal S,\tau^{-1}\Xi)$ (apply $\tau^{-1}$, Theorem 2),
and $\Xi\mapsto\tau^{-1}\Xi$ maps $\mathcal F_a$ onto $\mathcal F_b$; so
the hypothesis says the multisets
$\{\!\!\{\mathrm{Frame}(\mathcal S,\Xi):\Xi\in\mathcal F_a\}\!\!\}$ and
$\{\!\!\{\mathrm{Frame}(\mathcal S,\Xi):\Xi\in\mathcal F_b\}\!\!\}$ are
equal. Pick $\Xi_a\in\mathcal F_a$; its Frame equals
$\mathrm{Frame}(\mathcal S,\Xi_b)$ for some $\Xi_b\in\mathcal F_b$. By
Theorem 2 some $L'\in\mathrm{Aut}$ carries the extended tuple
$(\mathcal S,\Xi_a)$ to $(\mathcal S,\Xi_b)$: $L'$ fixes every role of
$\mathcal S$ and $L'\Xi_a=\Xi_b$. Since $\mathcal F_a,\mathcal F_b$ are
distinct $W$-orbits, $L'\notin W$, so $L'\in\tau W$, say $L'=\tau w$.
Then $\mathcal S=L'\mathcal S=\tau w\mathcal S$, so
$w\mathcal S=\tau^{-1}\mathcal S=\tau\mathcal S$ ($\tau$ an involution):
$\tau\mathcal S$ is $W$-equivalent to $\mathcal S$, and hence so is
$\mathcal S'$. $\square$

Note what the proof uses: Frame of an *extended* tuple determines its
Aut-class (Lemma 1), and there are only two cosets. Both fail to be
automatic in $D_4$.

### 4.3 $D_4$: explicit counterexample to the single-family detector

$\mathrm{DetectorFrame}_a$ is invariant under
$\mathrm{Stab}_{\mathrm{Aut}}(\mathcal F_a)$, not just $W$: if
$g\mathcal F_a=\mathcal F_a$ then
$\mathrm{DetectorFrame}_a(g\mathcal S)=
\{\!\!\{\mathrm{Frame}(\mathcal S,g^{-1}\Xi):\Xi\in\mathcal F_a\}\!\!\}
=\mathrm{DetectorFrame}_a(\mathcal S)$. In $D_4$,
$\mathrm{Stab}(\mathcal F_a)/W$ is the transposition fixing
$\mathcal F_a$ and swapping $\mathcal F_b\leftrightarrow\mathcal F_c$ —
strictly larger than $W$. Take $g$ in that coset and
$\mathcal S=(\Xi_b)$, $\Xi_b\in\mathcal F_b$ (e.g.
$\varepsilon=(-,-,-,+)$: roots $\varepsilon_u e_u-\varepsilon_v e_v$).
Then $\mathcal S'=g\mathcal S$ lies in $\mathcal F_c$, so $\mathcal S'$ is
$W$-equivalent to a coordinate $A_3$, e.g.
$\{\pm e_i\pm e_j:i,j\in\{1,2,4\}\}$. Frame agrees (Aut-equivalence),
$\mathrm{DetectorFrame}_a$ agrees ($g$ stabilizes $\mathcal F_a$), but
$\mathcal S,\mathcal S'$ lie in different $W$-orbits
$\mathcal F_b\ne\mathcal F_c$: **not $W$-equivalent.** This is a
subsystem tuple at $k=1$; the claim fails in $D_4$ even in its subsystem
scope. (Exact finite check, crew 6092 probe: $|\mathrm{Aut}(D_4)|=1152$,
$|W|=192$, three $A_3$ families of 4, one Aut-orbit, and the displayed
pair has equal Frame and equal $\mathrm{DetectorFrame}_a$; the argument
above is the proof, the computation is a sanity check.)

General principle the audit extracts: **a detector over $\mathcal F_a$
breaks Aut down to $\mathrm{Stab}(\mathcal F_a)$, and completeness needs
$\mathrm{Stab}(\mathcal F_a)=W$.** True for $D_{2m}$, $m\ge3$
($\Gamma=\mathbb Z/2$, $\tau$ swaps the families); false in $D_4$.

### 4.4 $D_4$ fix

Use ordered detectors over two families,
$(\mathrm{DetectorFrame}_a,\mathrm{DetectorFrame}_b)$, or equivalently a
probe orbit with trivial stabilizer, e.g. ordered pairs
$(\Xi_a,\Xi_b)\in\mathcal F_a\times\mathcal F_b$ appended as two extra
roles. For the pair version the §4.2 argument generalizes: if
$\mathcal S'=g\mathcal S$ and the pair-detector agrees, matching one
entry gives $L'\in\mathrm{Aut}$ fixing $\mathcal S$ and carrying a probe
pair to a probe pair in $(g^{-1}\mathcal F_a,g^{-1}\mathcal F_b)$; then
$L'^{-1}g^{-1}$ preserves both $\mathcal F_a$ and $\mathcal F_b$, hence
$\mathcal F_c$, hence lies in $W$ (family permutation trivial); writing
$g^{-1}=L'w$ gives $g^{-1}\mathcal S=L'w\mathcal S$, and
$L'w=(L'wL'^{-1})L'$ with $L'wL'^{-1}\in W$ and $L'\mathcal S=\mathcal S$,
so $g^{-1}\mathcal S$ is $W$-equivalent to $\mathcal S$. The two-detector
ordered pair also works, via the subgroup argument: the matching
elements induce family permutations $\pi_a,\pi_b$ in the up-to-$W$
stabilizer of $\mathcal S$ with $\pi_a(a)=g^{-1}(a)$,
$\pi_b(b)=g^{-1}(b)$; if $g$ has order 3 this forces the stabilizer to
contain $g^{\pm1}$ (a single transposition cannot satisfy both), and the
transposition cases are similar. Either fix is a *different invariant*
from the one proposed; the proposal must be amended, not just re-proved.

## 5. Cost: finite refinement bound, and triviality

Frame is individualization–refinement with **individualization depth
exactly $r$** and branching $\le|\Phi|$ per level: choose ordered roots
$\alpha_1,\dots,\alpha_r$ (linear independence prunes, but the bound
doesn't need it), after which refinement is discrete in one step — the
profile $v(\rho)$ *is* the coordinate vector of $\rho$, so every root is
its own class (Lemma 1). Counts:

- entries $\le|\Phi|^r$ (ordered independent $r$-tuples);
- each entry: Gram $r^2$ values in $\{-2,\dots,2\}$ plus $|\Phi|$
  profiles of $k$ color bits and $r$ values in $\{-2,\dots,2\}$:
  $O(|\Phi|(k+r))$ bits;
- total $O(|\Phi|^{r+1}(k+r))$ bits naive; DetectorFrame multiplies by
  $|\mathcal F_a|=2^{2m-2}$ in $D_{2m}$ ($r=2m$: an extra $2^{r-2}$).

Since $|\Phi|\sim r^2$ ($A_r$: $r(r+1)$; $D_r$: $2r(r-1)$; $E_8$: 240),
the entry count is $\exp(O(r\log r))$ — super-polynomial in rank, versus
$J^*$'s polynomial-in-$|\Phi|$ layers at fixed $k$ (Hist
$O(|\Phi|2^k)$, Step2 similar, Triple $8^k$, Detector-size
$|\mathcal F_a|2^{k+1}$, the last already exponential in rank but with no
$r$-fold individualization).

**Is Frame a canonical form in disguise? Yes, in the precise sense that
matters.** By Lemma 1 a *single* entry is already a complete encoding of
the Aut-class; the multiset over all frames is just the orbit of
encodings, i.e. "try every coordinate system and keep all the answers."
Sorting the multiset gives a complete invariant; the lexicographically
least entry is a canonical *encoding* of the Aut-orbit (not quite a
canonical *representative* inside $\Phi$: several frames can realize the
least entry and they need not yield the same tuple, only Aut-equivalent
ones). Likewise sorted DetectorFrame is a complete $W$-invariant by
enumeration over probes $\times$ frames. The one genuinely root-theoretic
input is that depth $r$ suffices — a basis of $V$ is a complete
coordinate system, where general graph canonization has no such dimension
bound. But there is no compression, no WL-type insight, and no path from
$J_\Phi$'s completeness to $J^*$'s: $J_\Phi$ answers "does a complete
invariant exist?" (yes, brute force), not "does a *small* invariant
suffice?" (open). Any presentation of $J_\Phi$ as a strengthening *in the
spirit of* $J^*$ would be misleading; it is a ceiling, not a layer.

## 6. Projections: $J^*$ factors through $J_\Phi$

From any single Frame entry, Lemma 1 reconstructs $(\Phi,c)$ up to Aut,
hence the full colored Gram data $(\rho,\sigma)$ for all root pairs with
colors. Therefore the following are functions of Frame (apply the
construction to any entry; well-defined on the image of Frame since all
entries come from one $\mathcal S$; extend arbitrarily off the image):

- **color sizes and Aut-class labels** per role (fiber sizes
  $|\Phi_c|$; the Aut-orbit of each $\Phi_i$). Caveat: the $W$-class
  label in $D_{2m}$ ($A_{2m-1,a}$ vs $A_{2m-1,b}$ as a role) is **not** a
  function of Frame — Aut swaps them — it is a function of DetectorFrame
  (diagonal entry, §8.4). If $J^*$'s "labels" mean $W$-classes, labels
  factor through $J_\Phi$ as a whole, not through Frame alone.
- **Hist**: $n(\rho,c)=\#\{\sigma\in\Phi_c:(\rho,\sigma)=1\}$ read off
  the reconstructed colored Gram matrix, grouped by color of $\rho$.
- **Step2**: one more 1-WL refinement step on the same reconstructed
  colored inner-product graph.
- **Triple**: $T_{abc}=\sum_{\rho\in a,\sigma\in b,\tau\in c}
  (\rho,\sigma)(\sigma,\tau)(\tau,\rho)$, and equally
  $\operatorname{tr}(G_IG_JG_K)$ in any of its Gram-matrix forms — all
  determined by colored Gram data.
- **Detector (size version)**: from DetectorFrame, take color-size
  vectors of the extended tuples: entry $\mathrm{Frame}(\mathcal S,\Xi)$
  determines $|\Phi_c\cap\Xi|$ for all $c$ (extended color counts), and
  the multiset over $\Xi\in\mathcal F_a$ is exactly M017's Detector.
  Detector is **not** a function of Frame alone in $D_{2m}$ (§8.4: Frame
  equal, Detector different) — it is a function of DetectorFrame, which
  is the whole point of the detector.

Conversely $J^*$ does not obviously determine Frame, and whether it
separates the same orbits (general completeness) is exactly the open
question M017–M021 left. $J_\Phi$ is at least as strong as $J^*$ as an
orbit partition (corrected scope), strictly stronger than each individual
layer (§8), and possibly strictly stronger than $J^*$ jointly — unknown.

## 7. Why the M021 Hist proof does not generalize, and Frame doesn't help it

M021 proved Hist complete on **partition families** for all margins
(freeze hypotheses: A/D partition models, binary tables by the
bad-relation moment induction, non-binary by RECOVERY018; conclusion up
to flips supported on half-margin coordinates, which are $W$-conjugacies
in the partition model). The proof's engine is structure that general
subsystem tuples do not have:

- **Atom pairs.** Partition roots are ordered atom pairs $(u,v)$; a root's
  histogram vector is a sum of two translates of the pattern table $x$ on
  $(\mathbb Z/2)^k$. General colors $\Phi_c$ are just fibers of a
  membership map; there are no atoms, no translates, and Hist is not a
  function of the fiber-size table $x_c=|\Phi_c|$ alone — it carries
  genuine relative geometry of the $\Phi_i$ that $x_c$ forgets.
- **Fourier / sign flips.** Hist $\Rightarrow$ block counts
  $\Rightarrow$ bispectrum of $\hat x$ reduces a Hist collision to a sign
  pattern $u$ on Fourier support $S\subset(\mathbb Z/2)^k$, and character
  moments $L_\eta$ of histogram vectors become xor-zero monomials in
  $\hat x$ whose signs are controlled by relations $(T_L)$. In general
  there is no group indexing the colors *as a group* (the index set
  $\{0,1\}^k$ has no reason to interact with root addition), no
  bispectrum, no sign-flip reduction, no bad relations. Block counts are
  just a $2^k\times2^k$ matrix.
- **What Hist is in general:** the distribution of 1-WL colors after one
  refinement step from the membership coloring (M018 §4). Step2 is step
  two; Triple is length-$\le3$ trace words. Fixed low WL dimension +
  short trace words cannot be proved complete by general coherent-
  configuration formalism (nonseparable configurations, CFI pairs exist
  abstractly); completeness would have to use root-system realizability,
  and the partition families are the one locus where realizability is
  fully parametrized (by $x$). Outside it, the realizability gap cuts
  both ways: no known CFI-style gadget as a subsystem tuple, and no proof
  none exists.

Frame sidesteps all of this by individualizing a basis — it does not
extend the Fourier argument, repair Hist, or bound the WL dimension
needed in general. The honest summary: **partition completeness of Hist
(M021) is a theorem about a parametrized locus; general completeness of
$J^*$ is open; general completeness of $J_\Phi$ (corrected) is a theorem
about brute-force encoding.** These are three different statements and
must not be conflated in any write-up.

## 8. Explicit counterexamples and separations

CE1–CE3 are partition-family examples from M016–M018; they bound the
*individual layers* below Hist. Since Hist is a projection of Frame (§6)
and M021 makes Hist complete on partition families, Frame separates all
of them — no tension. They are included because the audit was asked to
check Frame against each known failure mode.

### 8.1 CE1: $E$ fails, $B$/$H$/Hist/Frame separate

$k=4$, $N=12$, margins $(9,3,4,7)$, pattern tables (binary order)
$x=[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0]$,
$x'=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]$.
Autocorrelations $A_d$ and triple correlations $T_d$ agree, so color
energy $E$ agrees in $A_{11}$ (types $A_8{+}A_2,A_2{+}A_8,A_3{+}A_7,
A_6{+}A_4$) and $D_{12}$; block counts $B$ differ ($B_{1,3}=24$ vs $12$),
so $H=(B,E)$, Hist, and Frame separate. Non-conjugate, outer-unfused
(no half margins). Padding $x+t\mathbf1$ gives infinite families.

### 8.2 CE2: $H=(B,E)$ fails, Hist/Frame separate

$k=3$, $N=16$, margins $(6,6,6)$,
$x=[4,2,2,2,2,2,2,0]$, $x'=[3,3,3,1,3,1,1,1]$.
$\hat x$ supported on $\{0,e_1,e_2,e_3,111\}$ with $\hat x_{111}=\pm4$;
the sign is invisible to $|\hat x|$ and the bispectrum (any triple
product involving it needs a weight-2 character, which vanishes), so
sizes, $B$, $E$, $H$ agree in $A_{15}$/$D_{16}$. Hist separates
($\max x_\alpha=4\ge2$, RECOVERY018; also trispectrum sees the sign via
$(e_1,e_2,e_3,111)$). Frame separates via Hist projection.

### 8.3 CE3: Triple (and $B,E$) fail, Hist/Frame separate

$k=4$, $N=48$, margins $(20,20,20,20)$, weight tables
$x=[6,3,4,1,2]$, $y=[4,5,2,3,0]$ by pattern weight.
Fourier support $\{0,e_1,e_2,e_3,e_4,1111\}$, sign flip at $1111$ only;
(T3) and (T4) both hold vacuously on the flipped character, so sizes,
$B$, $E$, bispectrum and trispectrum/Triple agree; Hist and Step2 differ
($\max x_\alpha=6$). First detecting spectrum order is $5$. Frame
separates via Hist. Moral: Triple is not a function of Hist/Step2 nor
vice versa (M017 certificate: Triple alone 280/301 genuine classes,
Step2 120/301, joint with Hist 301/301) — Frame dominates both only by
containing the whole colored Gram matrix.

### 8.4 Outer-fused $D_8$ $A_7$ pair: Aut-invariant layers blind, detector sees

$\Phi=D_8$, $k=1$, $\mathcal S=(\Xi_a)$, $\Xi_a\in\mathcal F_a$ an
$A_7$ subsystem (56 roots), $\mathcal S'=(\Xi_b)=\tau\mathcal S$,
$\Xi_b\in\mathcal F_b$. Labels-as-Aut-class, Hist, Step2, Triple, and
Frame all agree (Aut-invariance; Theorem 2). Detector-size already
separates: exact computation (crew 6092 probe; color order
$(00,01,10,11)$ for $(\mathcal S,\Xi)$, $\Xi$ ranging over
$\mathcal F_a$, $|\mathcal F_a|=64$):

$$\mathrm{Detector}_a(\mathcal S):\ (24,32,32,24)^{\times35},\
(32,24,24,32)^{\times28},\ (56,0,0,56)^{\times1};$$
$$\mathrm{Detector}_a(\mathcal S'):\ (26,30,30,26)^{\times56},\
(42,14,14,42)^{\times8}.$$

The $(56,0,0,56)$ entry is the diagonal probe $\Xi=\Xi_a$; no probe in
$\mathcal F_a$ equals $\Xi_b$, so $\mathcal S'$ has no diagonal entry.
DetectorFrame separates by the same diagonal argument at Frame level
(an entry with extended colors only in $\{00,11\}$ and $|\Xi|=|\Phi_1|$
forces $\Xi=\Phi_1$). Caveat on labels: if $J^*$'s label records the
$W$-class $A_{7,a}$ vs $A_{7,b}$, labels alone separate this pair — the
detector's real work is relative chirality when every role class is
$\tau$-stable (M018 §3), and §8.4 should be cited as "Aut-invariant
layers blind", not "all of $J^*$ blind".

### 8.5 Detector-size alone is insufficient (even where it exists)

$\Phi=D_6$, $\mathcal F_a$ the 16 $A_{5,a}$ probes, $k=2$,
$Y=\{\pm e_i\pm e_j:i,j\in\{1,2,3\}\}$ (coordinate $D_3=A_3$, 12 roots),
$$\mathcal S=(\{\pm(e_1+e_4),\pm(e_2+e_3)\},\,Y),\qquad
\mathcal S'=(\{\pm(e_2-e_3),\pm(e_4-e_5)\},\,Y),$$
both first roles $2A_1$ subsystems (disjoint supports), same color sizes
$(46,10,2,2)$ in order $(00,01,10,11)$. Exact computation: Detector-size
multisets over $\mathcal F_a$ are **identical**,
$(22,24,4,6,2,0,2,0)^{\times4},(22,24,6,4,2,0,0,2)^{\times4},
(24,22,4,6,0,2,2,0)^{\times4},(24,22,6,4,0,2,0,2)^{\times4}$
(extended colors $(\Phi_1,Y,\Xi)$ in binary order), yet Hist differs:
the color-$(1,0)$ roots $\pm(e_1+e_4)$ in $\mathcal S$ have neighbor
counts $(12,4,0,0)$ into colors $(00,01,10,11)$, while
$\pm(e_4-e_5)$ in $\mathcal S'$ have $(16,0,0,0)$. Hence
$\mathcal S,\mathcal S'$ are not even Aut-equivalent; Frame and
DetectorFrame separate them, Detector-size does not. Detector-size is a
genuine projection with genuine loss (§6), and chirality-zero outer
pairs for Detector-size in $D_{2m}$ remain open in general (M018 §3) —
DetectorFrame's completeness (Theorem 3) does **not** descend to
Detector-size, because the matching step needs Frame of the extended
tuple to produce the intertwining $L'$, and size vectors do not
determine an Aut-class.

## 9. Corrected statement (what can actually be claimed)

**Theorem 4 (corrected $J_\Phi$).** Fix $\Phi$ irreducible simply-laced,
ordered tuples of length $k$ arbitrary.

- (a) $\mathrm{Frame}$ equality $\iff$ Aut-equivalence (subsets or
  subsystems, all types).
- (b) If every role is a negation-symmetric subsystem and
  $\Phi\notin\{D_{2m}\}$, Frame equality $\iff$ $W$-equivalence.
  If roles are arbitrary subsets, same conclusion iff
  $\Phi\in\{A_1,E_7,E_8\}$; false in $A_n\ (n\ge2),D_{2m+1},E_6$
  (simple-root singletons vs diagram image).
- (c) $\Phi=D_{2m}$, $m\ge3$: Frame + $\mathrm{DetectorFrame}_a$
  equality $\iff$ $W$-equivalence, subsets included.
- (d) $\Phi=D_4$: Frame + single-family DetectorFrame is **not**
  complete (subsystem counterexample §4.3); Frame + ordered detectors
  over two $A_3$ families (or pair-probe detector) is complete.

Cost $O(|\Phi|^{r+1}(k+r))$ bits ($2^{r-2}$ more in $D_{2m}$);
individualization depth $r$, branching $\le|\Phi|$. $J^*$'s layers factor
through $J_\Phi$ (§6, with the label caveat); $J^*$ general completeness
outside partition families remains open, as does Detector-size chirality
in $D_{2m}$. M021 partition completeness of Hist is unaffected and
unextended.

## 10. Gaps / required amendments before any claim is made

1. **Scope:** replace "subsets/subsystems, any $k$" with Theorem 4(b)–(d)
   scope. The subset counterexample and $D_4$ counterexample are fatal
   to the statement as proposed, not edge cases to footnote.
2. **Definitions to freeze:** negation-symmetric subsystems; $\Xi$
   appended as extra role; fixed choice of $\mathcal F_a$ (orientation
   data) named in the invariant; same ambient $\Phi$ on both sides.
3. **Honesty vs $J^*$:** $J_\Phi$ must be presented as a brute-force
   ceiling / canonical encoding (depth-$r$ individualization), not as a
   WL-layer strengthening. It neither proves nor suggests $J^*$
   completeness; the interesting question — polynomial-size complete
   invariant outside partition families — is exactly as open as M018
   left it.
4. **No descent to Detector-size:** Theorem 3's proof needs Frame-level
   extended data. Chirality-zero pairs for size-detector: still open
   (and §8.5 shows size-detector alone loses even Aut information).
5. **Labels:** state whether labels are $W$-classes or Aut-classes;
   Frame determines only the latter in $D_{2m}$.

## References

Bourbaki, *Lie Groups and Lie Algebras*, Ch. IV–VI (root systems,
diagram automorphisms, $w_0$). Humphreys, *Reflection Groups and Coxeter
Groups* §12. Weisfeiler–Leman 1968; Higman 1970 (coherent
configurations); Cai–Fürer–Immerman / Grohe (WL dimension,
individualization–refinement canonization). Godsil–McKay 1982
(switching). Programme: M016 partition formulas/CE1/CE2, M017 $J^*$
certificate and definitions, M018 THEORY018 (detector existence iff
$D_{2m}$, layer projections/incomparability, CE3) and RECOVERY018,
M019–M020 moment machinery, M021 THEORY021 (Hist complete on partition
families, all margins). E8 Structural Atlas 1.0,
DOI 10.5281/zenodo.25718183. Prior art classical throughout; novelty
conditional. Ledger 84.

## 11. Final $J_\Phi$: frame over one $W$-orbit (supersedes §9 scope)

The audit above kills Frame over *all* independent bases (Aut-invariant)
and single-family DetectorFrame in $D_4$. The repair is to take frames
from a single $W$-orbit, not the Aut-orbit. Fix an ordered simple basis
$\alpha^0=(\alpha^0_1,\dots,\alpha^0_r)$ of $\Phi$. For a configuration
$S$ with color map $c_S:\Phi\to\{0,1\}^k$ and $w\in W(\Phi)$ put
$$E_w(S)=\{\!\{(c_S(\rho),((\rho,w\alpha^0_i))_{i=1}^r):\rho\in\Phi\}\!\},
\qquad J_\Phi(S)=\{\!\{E_w(S):w\in W(\Phi)\}\!\}.$$

**Theorem 5 (general reconstruction, declared domain).** For $\Phi$
irreducible simply-laced, any $k\ge0$, and ordered tuples $S,S'$ of
closed subsystems (indeed arbitrary subsets) of $\Phi$:
$J_\Phi(S)=J_\Phi(S')\iff \exists w\in W(\Phi),\,S'=wS$.

*Proof.* ($\Leftarrow$) reindex $w$. ($\Rightarrow$) A common encoding
value $E_u(S)=E_v(S')$ gives a color-preserving bijection
$\rho\mapsto\rho'$ of $\Phi$ with $(\rho',v\alpha^0_i)=(\rho,u\alpha^0_i)$
for all $i$; since $u\alpha^0$ is a basis, $\rho'$ is determined by
$\rho$, and $v u^{-1}\in W$ has the same inner products against the
basis $v\alpha^0$, hence $\rho'=vu^{-1}\rho$ for all $\rho$. So
$S'=vu^{-1}S$. $\square$

No detector, no type case-split, no negation-symmetry hypothesis is
needed: the frame orbit itself carries the chirality that
Hist/Step2/Triple (Aut-invariant) and Detector-size (projection) lose.
One encoding already reconstructs the colored Gram graph exactly:
$(\rho,\sigma)=u^{\mathsf T}G^{-1}v$ with $G$ the Cartan Gram matrix,
$u_i=(\rho,\alpha_i)$; hence Hist/Step2/Triple/labels/Detector-size all
factor through $J_\Phi$ (compute them from any single $E_w$ plus, for
Detector, the reconstructed tuple up to $W$).

**Honesty / cost.** This is individualization–refinement canonization:
depth exactly $r$, branching $|W(\Phi)|$ encodings of $|\Phi|$ colored
profiles each — finite and exactly computable, super-polynomial in
general ($|W(E_8)|=696{,}729{,}600$). It is a completeness ceiling, not
an efficient algorithm and not a WL-layer strengthening. Whether $J^*$
(Hist+Step2+Triple+Detector-size+labels) is complete for general tuples,
whether a polynomial-size complete invariant exists, and detector-size
chirality in $D_{2m}$ remain open. M021 partition completeness of Hist
is frozen with its exact hypotheses and is neither weakened nor
broadened by Theorem 5. Prior art classical (WL/IR canonization,
coherent configurations); novelty conditional.
