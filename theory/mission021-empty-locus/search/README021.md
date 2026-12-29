# Mission 021 search arm — checkpoint

Scope: binary tables on {0,1}^k, k>=6 (k<=5 closed exhaustively in
M020), >=1 half margin, equal margins, Hist (A-model), conjugacy =
H-flips; J* = Hist + Step2 + Triple. Target locus: M020 Theorem 8
(L1)-(L8) with k>=6. No contact, no GitHub, no package.

## Stages (all checkpointed JSON + log in this directory)
- stage0_verify: core primitives vs M019/M020 definitions.
- stage1_structured: structured pools k=6,7,8 (quad/cubic/threshold/
  affine/product/lift/mux/random-half/MCMC/switching; caps in
  families021.CAPS), grouped by digest(|alpha|,|hat|^2), Hist sketch
  inside multi groups, translate-clustering, exact check of
  non-translate sketch-equal rep pairs. Result: every sketch subgroup
  was a single translate cluster; 0 rep pairs, 0 collisions,
  hist_check_completed=true, skipped=0 for all k.
- stage2_signflip: T3/T4 kernel analysis of sparsest stratified
  half-margin tables (caps per k in JSON). Excess_dim = T3 dim minus
  H-flip rank >0 for many tables, but excess_t4 = 0 for every
  analyzed table; binary non-translate flips (k7/k8) were never
  sketch-equal to x. 0 collisions. Excess examples and near misses
  preserved (25 each per k) in stage2_signflip.json.
- stage3_anneal: (a) pair anneal, smooth spectral objective, 36 runs
  k=6,7,8; exact Hist distance saturated at maximum except k6
  kminus1 (best 228, smooth 1.79e-08). (b) sparse/vanishing anneal,
  6 configs, objective reached 0 in all; sign-flip analysis of best
  walkers. 0 collisions.
- stage4_exhaustive_k6: complete slice k=6, N in {2,4,6,58,60,62}:
  canonical translate reps grouped by exact (|alpha|, autocorrelation)
  key; all groups singleton (N=6: 1,072,339 reps/groups). 0 collisions.
  N>=8 not exhaustive.
- SUMMARY021.json/.log aggregates; collisions.json = [] (empty,
  preserved as the collision record).

## Cap / rerun disclosures
Logs retain aborted attempts; JSON contains only completed cases.
Stage1 k8 rerun with min-dist cap 500 (k6/k7: 3000), seed 609109.
Stage2 k7 rerun hist_cap=50, k8 flip_cap=1024 (k6: 4096/200),
seeds 609102+k for k7/k8. Flip enumeration sampled (not exhaustive)
when 2^dim-1 > flip_cap; exhaustive-table counts in JSON.

## Verdict (search only)
Zero Hist/J* collisions in all searched domains. No universality
from search alone: general k>=6 case remains M020 locus (L1)-(L8)
minus the slices above.
