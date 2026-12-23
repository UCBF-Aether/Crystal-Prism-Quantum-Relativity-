# Crew 5965 prereg — alpha/charge single-state: Wyler D5 under canonical pinning
Date 2026-12-23. Context given, not re-derived: Wyler
1/alpha=137.03608245 (+0.61 ppm), why-D5 open; unique D5 19-position
signature (4,0,0,0,0,0,24,0,0,0,12,0), 1/27; canonical fixed-density
pinning enrichment 6.98x row(P), 7.32x at Qb=0 in the stated variant
(5942 row(P) 6.98x; do not conflate variants); Crew 5962 charge
Kapitza correction identically 0, sin2thetaW unreachable by driven
alternation, exact SM charge only single-state. Closed 5918-5962 not
repeated (no pinning-variant, Kapitza, drive, sign, joint, clock,
mass, or volume-substitution rerun; 5942 geometry/score reused only
as the stated selection input).

Novelty grep BEFORE compute (case-insensitive substring counts):
CPQR-SOLVED.md: winner entropy 0, posterior odds 0, Bayes factor 2,
mutual information 3, label collision 1, single-state 0,
winner distribution 0, effective number of candidates 0,
alpha variance 0, Crew 5965/crew5965 0.
STATUS.md: 0,0,2,0,1,0,0,0,0,0 resp.
Prior Bayes/mutual-information/label-collision hits are generic /
Crew 377's D^IV(5) warning, not this winner-distribution accounting.
Fresh angle ONLY: single-state winner distribution + information
content of alpha about which D5 won.

## Hypothesis / distinction fixed in advance
Canonical pinning is winner-take-all per gradient draw: the realised
state is ONE of 27 abstractly-D5 subsystems. Two readings exhaust it:
(R-type) Wyler alpha depends only on abstract D5 type (rank 5,
40 roots) => alpha identical for every winner; selection outcome
cannot explain alpha's value, and observing alpha gives zero
information about which embedding won (Bayes factor 1, I=0 bits).
(R-unique) alpha/charge anchor depends on the unique embedding =>
success probability per draw = p_unique only; enrichment is a
likelihood ratio, not identification, unless p_unique ~ 1.
Either way why-D5 is not closed by enrichment alone. Charge link:
5962 exactness needs single-state; a winner-mixture (ensemble
average over draws) is not single-state, so exact charge + Wyler
alpha jointly require conditioning on the realised winner, whose
unique-probability this crew quantifies.

## Tests (geometry/score as 5942: row(P), Qb=0, score F/Q^2 max,
## B<0; N=40000 seed 5965; C+U as robustness, same N/seed stream)
T1 Winner distribution over all 27: p_i, p_unique, enrichment,
   posterior odds unique:other, entropy (bits), effective candidate
   count 2^H and 1/sum p_i^2, top competitor p, rank of unique.
T2 Invariance: every candidate root count, rank (SVD of its roots),
   signature multiplicity; Wyler value recomputed from formula;
   alpha variance across winner states under R-type (=0 check);
   I(alpha; winner) under R-type; under R-unique success/failure
   probabilities and enrichment thresholds for p=0.5/0.9/0.99.
T3 Mixture vs single-state: ensemble weights p_i as mixture;
   unique weight, mixture entropy; stated consequence via 5962
   (exact charge only at a realised single winner, not mixture).
   No Kapitza/drive recomputation.
Controls: uniform winner (p=1/27, H=log2 27) and B>0 sign flip
(min F/Q^2) winner distribution, same draws.

## Bars fixed in advance
SOLVED (why-D5/alpha): p_unique>=0.99 under stated pinning with no
new input, OR a mechanism deriving Wyler's formula from CPQR.
PARTIAL: enrichment>=2 reproduced AND T2 invariance/information
result exact, with p_unique<0.99 (sharp: enrichment != identification;
alpha carries no which-D5 information under R-type).
NOT SOLVED: enrichment<2 or invariance fails.
Ledger 84 unchanged unless SOLVED-grade; ledger/STATUS not edited.
