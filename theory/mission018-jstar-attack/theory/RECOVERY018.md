# Mission 018 recovery theorem (partition families)
Notation: pattern table x on (Z/2)^k, x[a]=#atoms with membership pattern a,
N=sum x, margins m_i=sum_{a_i=1} x[a]. A-model: Phi_i=A_{m_i-1}+A_{N-m_i-1}
in A_{N-1}; D-model: Phi_i=D_{m_i}+D_{N-m_i} in D_N. Ordered tuple; per-bit
flip a->a^s (complementing blocks) gives the same tuple of subsystems.
Conjugacy class = x up to flips (M016). Color of a root = agreement pattern
of its two atom indices; d=a^b is the disagreement pattern, color=~d.
Histograms written in difference coordinates e (neighbor color ~e).

Lemma A (M017 formula). A-model root (u,v), patterns a,b, d=a^b:
  h_A(e) = x[a^e] + x[b^e] - 2[e=0] - 2[e=d].
Lemma D. D-model root s_u e_u + s_v e_v, patterns a,b, d=a^b:
  h_D(e) = 2[x[a^e] + x[b^e]] - 4[e=0] - 4[e=d] = 2 h_A(e).
Proof D: plus-neighbors share exactly one index: s_u e_u +- e_w and
+- e_w + s_v e_v for w not in {u,v} (2 sign choices each). Roots on the
same pair {u,v} other than +-rho have inner product 0 with rho, not 1.
Counting w by pattern c=a^e resp. b^e and excluding w=u,v gives formula.
(4 sign roots per A-model ordered pair, each with h_D=2h_A.)
Corollary: Hist_D and Hist_A determine each other (color, hence d, known).

Theorem (Hist recovery, non-binary partition tables).
If max_a x[a] >= 2, then Hist alone determines x up to flips, in both
A- and D-models, for every k and all margins. Hence J* is complete on
partition configurations with a repeated pattern.
Proof: color all-ones (d=0) is nonempty iff some x[a]>=2 (root with both
indices of pattern a). For such a root, h_A(e)=2x[a^e]-4[e=0], so
x[a^e]=(h_A(e)+4[e=0])/2: the histogram vector is exactly the translate
T_a x. Hist therefore contains a translate of x; x is recovered up to
translation=flips, which is exactly conjugacy. D-model: h_D(e)=
4x[a^e]-8[e=0], same conclusion (or use Hist equivalence). QED.

Boundary: binary tables (all x[a]<=1) are the exact remaining partition
case: color all-ones is empty, no root reveals a translate directly.
CE1/CE2 padded by t>=2 fall under the theorem; unpadded CE2 (max=4) too.
Margins=N/2 cause no extra ambiguity: flip ambiguity = same subsystems.
