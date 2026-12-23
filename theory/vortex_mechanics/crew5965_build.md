# Crew 5965 — alpha/charge single-state: Wyler D5 under canonical pinning
Date 2026-12-23. Prereg crew5965_prereg.md (bars before compute;
novelty grep there: winner-entropy/posterior-odds/single-state/
winner-distribution 0/0 in CPQR-SOLVED.md and STATUS.md).
Scripts crew5965_check.py + crew5965_verify.py (independent: fresh
seed 777, direct per-candidate root sums) both exit 0, verify PASS.
Summary crew5965_summary.json, logs crew5965_check.log /
crew5965_verify.log. Ledger/STATUS untouched. Closed 5918-5962 not
repeated; 5942 geometry/score reused as stated input only.

## Verdict: PARTIAL (sharp accounting) — NOT SOLVED for why-D5/alpha
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED) unchanged. Canonical pinning enriches the unique D5
but does not identify it, and Wyler alpha cannot identify it either:

1. Winner distribution (row(P), Qb=0, max F/Q^2, N=40000 seed 5965):
   p_unique=0.268625, enrichment 7.25x (cf. given 7.32x Qb=0 variant;
   5942's 6.98x is its A=B=-1 score variant — not conflated),
   posterior odds unique:other = 0.367, unique is rank-1 winner,
   second candidate p=0.09025. Entropy 3.561 bits (uniform log2 27
   =4.755), effective candidates 11.81 (2^H). C+U robustness:
   p=0.28165, 7.60x, H=3.299 bits, eff 9.84. Verify seed 777 N=6000:
   p=0.26767, 7.23x, H=3.570 — agrees. B>0 control: p_unique=0
   (sign input still load-bearing, as known).
2. R-type (alpha depends on abstract D5 type): all 27 candidates
   have 40 roots, rank 5 (8 signature classes, unique multiplicity
   1, sig (4,0,0,0,0,0,24,0,0,0,12,0)). Wyler recomputed:
   1/alpha=137.0360824481643, +0.608 ppm vs 137.035999084 (the
   Wyler expression itself is alpha; its inverse is the quoted
   number). Alpha variance across winner states = 0 (machine
   8.1e-28), Bayes factor for which-D5 from alpha = 1,
   I(alpha; winner)=0 bits. Selection outcome cannot explain
   alpha's value under this reading; the D5 family itself is the
   input, and Wyler's D^IV(5) label collision (Crew 377) stands.
3. R-unique (alpha/charge anchor needs the unique embedding):
   success per single-state draw = p_unique = 0.269 row(P)
   (0.282 C+U), failure 0.731. Enrichment needed for p=0.5/0.9/0.99
   is 13.5x/24.3x/26.73x vs realised 7.25x. Enrichment is a
   likelihood ratio, not identification: the realised single state
   is a non-unique D5 ~73% of draws.
4. Charge link (5962, not recomputed): exact SM charge only at a
   realised single winner; the ensemble mixture over draws has
   unique weight only 0.269 and entropy 3.561 bits, so exact
   charge + unique-anchor alpha jointly require conditioning on
   the realised winner — a 1-in-3.72 conditioning (1/0.269),
   not a derivation. Kapitza correction to charge remains
   identically 0 and sin2thetaW unreachable by drive (5962).

## Honest scope
No mechanism deriving Wyler's formula from CPQR is offered or
claimed; sign(B)<0, candidate-local quadratic density, and the
D5 candidate family remain inputs (5942/5951). What is new is only
the winner-distribution/information accounting: under either
reading, canonical-pinning enrichment alone cannot close why-D5.
Next pass needs a mechanism that either raises p_unique toward 1
(>13.5x just for majority) or derives alpha from the embedding
signature so alpha actually carries which-D5 information.
No SOLVED-grade claim; nothing added to ledger.
