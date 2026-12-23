# Crew 5951 prereg — candidate-local fixed norm, small background
Date 2026-12-23. Context (given, not re-derived): quadratic blind;
quartic+canonical fixed-density Q_S x=rho, B<0 gives unique D5
6.98x row(P)/7.51x C+U (5942), joint 42.3x conditional 1-bit/sign,
E2 cancellation missing, amplitude ensemble canonical/magnitude-free.
Open inputs from 5942: why candidate-local, why Qb<<Q_unique=11.58,
why only quadratic-density pinning works.
Closed 5918-5950 not repeated (combinatorics/group/fiber/jewel/
E9-E11/clock/fractal/push/a0/phonons/tick/entropy/time-gradient
basic/quartic-sign/C+U support/sign/amplitude ensemble/E2 variants/
mass overlay/Hooke/photon). Fresh angle ONLY: alternative-sector
conditional normalisation + Jordan-von Neumann uniqueness of p=2.

Novelty grep BEFORE compute (case-insens. counts):
CPQR-SOLVED.md: candidate-local 0, parallelogram 5, rayleigh
quotient 3, conditional normal* 0, alternative sector 0, trial
state 0, born rule 0, state normali* 0, Crew 5951/crew5951 0,
fixed norm 1. STATUS.md: 0,3,0,0,0,0,0,0,0/0,1 resp. Prior
parallelogram/Rayleigh/fixed-norm hits are not this argument
(no candidate-local/conditional-normalisation hit in either).

## Hypothesis fixed in advance
Candidates are mutually exclusive alternative embeddings/sectors,
not simultaneous subsystems. A norm/density constraint on a state
applies per alternative (each trial/eigenstate normalised to rho),
exactly as a Rayleigh quotient; it is NOT divided among, or shared
with, the other alternatives or a root-counting background.
Hence Qb=0 exactly by conditional normalisation, not Qb small by
tuning. If instead density is simultaneous/root-counting, natural
background (complement roots) is O(Q_total) >> 11.58 and kills it.
Density must be quadratic: a norm on a linear amplitude space
comes from an inner product iff parallelogram law holds
(Jordan-von Neumann); p=4,6 functionals fail it, so Fx^2=rho /
Hx^3=rho cannot be state-norm constraints (only |psi|^2-type).

## Tests (geometry/candidates as 5942; N=20000 seed 5951, rowP+C+U)
T1 Alternatives overlap: root multiplicity across 27 D5s (and A2
   count), pairwise |intersection| unique-vs-other, union size.
   Simultaneous sharing double-counts iff multiplicity >1.
T2 Parallelogram: for random unit g,h in rowP and C+U, candidate
   functionals Np(S,g)=(sum_{r in S}|g.r|^p)^(1/p), p=2,4,6:
   defect |Np(g+h)^2+Np(g-h)^2-2Np(g)^2-2Np(h)^2|/(2Np(g)^2+2Np(h)^2)
   median/max, unique D5 and mean over D5s. p=2 must be ~0.
T3 Background threshold: constraint x(Q_S+Qb)=rho, A=B=-1,rho=1,
   score Q_S/(Q_S+Qb)+F_S/(Q_S+Qb)^2 (5942 T2d form), Qb grid
   log-spaced 0..100; enrichment rowP/C+U; interpolate Qb at
   enrich=5,2,1. Also full-background variant score
   (F_S+Fb)/(Q_S+Qb)^2 with isotropic Fb=c Qb^2, c=F/Q^2 unique
   mean (stated), same thresholds. Natural scales: Q_unique mean,
   Q_all240 mean, Q_complement=Q_all-Q_unique, per-root Q_unique/40,
   Qb threshold in root-equivalents. Qb=0 must reproduce ~7x.
T4 Conditional-normalisation bookkeeping: if 27 alternatives each
   normalised rho, simultaneous sum would be 27rho (vs rho shared);
   enrichment under per-alternative (Qb=0) vs shared-total reading
   modelled as Qb=Q_all-Q_unique (complement) — contrast stated.
   Audit: is "candidates are alternative states/sectors with a
   linear amplitude" in CPQR canon on disk, or an added postulate?
   (grep counts above + stated reasoning; no new search route.)

## Bars (fixed before compute)
SOLVED: CPQR canon itself (not added postulate) makes candidates
  alternative linear states, forcing per-candidate quadratic norm
  Qb=0, enrichment >=2x rowP, AND mass/alpha/scale consequence.
  Ledger +1 (report only, coordinator indexes).
PARTIAL: all three sharp facts script-verified — (i) p=2 uniquely
  inner-product (defect <1e-10) while p=4,6 median defect >1e-3;
  (ii) alternatives overlap (mean multiplicity >1, not a partition),
  so simultaneous sharing double-counts and per-alternative
  normalisation is the standard reading, giving Qb=0 and >=2x;
  (iii) natural root background Q_complement exceeds the enrich=2
  Qb threshold (kills <2x), so small-but-nonzero physical Qb is
  implausible — exact-zero conditional norm is the only route.
  Remaining input named (alternative-state postulate / sign B).
NOT SOLVED: any of (i)-(iii) fails, or Q_complement below threshold,
  or candidates partition roots.
Ledger 84 (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged unless SOLVED; do not edit ledger/STATUS.
Independent rerun: fresh seed 777, N=4000, headline enrichments
Qb=0 and Qb=Q_complement, parallelogram medians.
