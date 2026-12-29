# Mission 021 Report — The Half-Margin Locus Is Empty
Crew 6091, 2026-12-28. Grade: SOLVED as scoped completeness theorem + zero-collision corroboration. Ledger 84 pending Cory grading. Atlas 1.0 frozen, DOI 10.5281/zenodo.25718183. Nobody contacted.

## Verdict
The Mission 020 half-margin locus (L1)-(L8) is empty at every k. Hist alone is complete on partition families, half margins included; hence J* is complete there. On partition families, J_Phi(X)=J_Phi(Y) iff X and Y are Weyl-equivalent (same ordered tuple up to per-bit complementation), half-margin case proved. NOT proved: general subsystem tuples outside partition families, J* completeness there, detector chirality in D_{2m}. The partition theorem is one proved component of the larger reconstruction programme, not the larger theorem.

## Proved (theorem, not computation)
- Lemma 1: Hist moment M(E,psi) expands into xor-zero Fourier monomials degree <= |E|+2 (Mission 019 Lemma 3 at exponent 1).
- Theorem 2: no bad relation of any length L>=1. Induction on L; E taken from the bad relation itself; lower relations invariant-ize lower monomials and force shifted characters psi xor lambda out of Fourier support; two main terms flip sign; M_y-M_x=-2^{4-L} prod xhat(theta_i) nonzero.
- Corollary 3: sign pattern u linear. Theorem 4: binary equal-margin Hist-equal => H-flip, every k, all margins.
- Corollary 5: + Mission 018 non-binary recovery => Hist/J* complete on partition families, A- and D-models.
Full proof: theory/THEORY021.md; paper statement: PAPER.md Sections 2-5.

## Checked (computation, corroboration only)
Zero collisions in searched domains cannot prove completeness in an infinite domain; it only fails to falsify. Theory verify ALL CHECKS PASSED (moment identity 240, monomials 20,824, explicit L=4 pair moment 160 vs -96 diff -256, induction algebra 48,000, sign linearity 7,869). Independent verifier 10/10 PASS (brute-force Hist, no shared code; exhaustive k=4 N=8: 12,870 tables/870 classes/0 non-translate collisions; random half-margin k=6,7 flips). Adversarial 6/6 PASS (empty/singleton/full/complement, all-half flips, D-model factor 2 brute, non-binary d=0 separation). Search zero collisions: structured k=6,7,8 half-margin pools 183,575+176,065+106,226=465,866 tables, Hist checking completed, skipped 0; sign flips tested 668,198+14,836,056+2,850,385=18,354,639, binary non-translate flips never Hist-equal; exhaustive k=6 slices N=2,4,6,58,60,62 (N=6: 1,072,339 canonical reps, all singleton groups; N>=8 not exhaustive, disclosed); pair anneal 36 runs best exact Hist distance 228; sparse anneal 6 configs objective 0, no collision. Caps/reruns: search/README021.md.

## Hostile audit checklist
- Definitions/hypotheses: PAPER.md Section 2; binary essential to Lemma 1 d=0 correction; equal margins used only in Theorem 4 last step (without them: flip by arbitrary tau).
- Cited, not reproved: Mission 018 Proposition 1 (Hist determines |hat|, bispectrum), Mission 018 recovery (non-binary), Mission 019 Lemma 3, Step2 determines Hist, Hist_D=2Hist_A.
- Falsifier: distinct binary equal-margin Hist-equal non-H-flip pair.
- Novelty conditional, machinery classical, no first/physics claim.
- Reproduce: python3 verify_independent.py; python3 test_adversarial.py; python3 theory/verify_theory.py; search stages in search/ with SUMMARY021.log.
