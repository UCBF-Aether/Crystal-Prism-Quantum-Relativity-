# Mission 017 theory
Setup as M016: Phi simply-laced, ordered closed subsystems S=(Phi_1..Phi_k),
color b in {0,1}^k, n(rho,c)=#{sigma in Phi_c:(rho,sigma)=1}.
Layers: labels (Weyl-class/parity per role); B block counts;
Hist = per color multiset of histogram vectors n(rho,.) (full 1-WL
histogram distribution); Step2 = multiset over roots of
(color, histogram, neighbor counts into 1-WL refined classes);
Triple = tensor T_abc=sum_{rho in a,sigma in b,tau in c}(rho,sigma)
(sigma,tau)(tau,rho), Moebius-equivalent to {tr(G_I G_J G_K)};
Detector_D = multiset over Xi in a split W-orbit family F_a (outer image
F_b) of extended color-size vector of (S,Xi), where defined.
J* = (labels, Hist, Step2, Triple, Detector where defined).
(B and E omitted: determined by Hist.)

Theorem 1 (refinement). Hist determines sizes, B, E, V, hence H.
Proof: sizes = row counts; B_bc = sum of c-coordinates of histograms in
fiber b; E_b = sum of squared norms. QED.
Corollary: J* separates every domain E or H separated: Atlas E8
quadruples (4453), M013 full-energy domains, M014 nonpooled domains.
M013 outside-only collisions are separated since J* uses full colors.

Theorem 2 (invariance). Labels, Hist, Step2, Triple are Aut(Phi)-
invariants; Detector is W-invariant and tau(Detector_Fa(S)) =
Detector_Fb(tau S) for outer tau swapping F_a,F_b. Hence Detector can
separate W-orbits fused by tau, which no Aut-invariant can (M014/M016).
Proof: all constructions from membership colors, inner products, and
summation over a full W-orbit family. QED.

Theorem 3 (partition sign recovery). Partition model, pattern table x,
Fourier xhat on {0,1}^k. B determines bispectrum (M016 Lemma 4);
trispectrum xhat_chi xhat_psi xhat_xi xhat_{chi+psi+xi} is determined
by 4-point correlation, equivalently by Triple-type data in partition
model (direct expansion). If x,x' same margins, |xhat|=|xhat'|,
bispectrum and trispectrum equal, sign ratio t_chi on support S obeys
t_chi t_psi t_{chi+psi}=1 and t_chi t_psi t_xi t_{chi+psi+xi}=1
whenever all factors nonzero. In CE2, S={0,e1,e2,e3,111}, margins fix
t_ei=1, trispectrum (e1,e2,e3) gives t_111=1: sign recovered.
Hist also separates CE2 directly (certificate): distribution sees what
mean+variance (H) cannot. Generic support: M016 Cor 4.1 already.
Open: full sparse-support sign classification; J* completeness in
general (no proof; adversarial search bounds it).

Certificate (M015 domains). All 1763 E-collision classes in expanded
rows: pooled 83 separated by labels; genuine 301 separated by J*
(B 75, Hist 114, Cov 112, Step2 120, Triple 280 alone; Step2 covers
boundary E6/A8 where Triple fails, Triple covers D6 genuine where
Hist/Step2 fail); outer-fused 1379 separated by Detector (D6 A5_a).
Detector alone separates all 207 D6 genuine + 1379 outer classes in
tested configs. Minimality: no single layer separates all genuine;
Hist+Step2+Triple jointly do (with labels/detector for outer).
Complexity: Hist O(|Phi| 2^k) entries; Step2 similar; Triple
(2^k)^3 entries; Detector |F_a| extended size vectors.
Prior art: WL/coherent separability classical (Weisfeiler-Leman,
Higman, Evdokimov-Ponomarenko); bispectrum/trispectrum recovery
classical (phase retrieval / triple correlations). Novelty conditional:
assembly + certificates on subsystem domains, no first claim.
