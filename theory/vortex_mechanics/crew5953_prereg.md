# Crew 5953 prereg — JOINT TARGET SELECTION WITHOUT BIT: co-evolutionary annealing
Date: 2026-12-23. Written BEFORE any computation in this crew
(novelty grep + reading closed-crew records only).

## Novelty (grep before compute)
CPQR-SOLVED.md / vortex_mechanics/STATUS.md counts:
co-evolution 0/0, coevolution 0/0, replicator 0/0,
deterministic annealing 0/0, log-sum-exp 0/0, logsumexp 0/0,
mean-field annealing 0/0. "annealing" 1/1 and "hysteresis" 3/2 are
old unrelated crews (recoil t_eff; Lindblad/phase-lock traps), not
selection dynamics. No crew594x/5950 build uses replicator/logsumexp/
co-evolution. Ledger 84 (42 SOLVED 18 DERIVED 22 VERIFIED
2 CONSTRUCTED); report only, do not edit unless SOLVED.

## Given / closed, do not repeat (5918-5950)
- 5938: joint both-target strict win C+U/E6 0.00560 = 42.3x
  independent-uniform, conditional on C+U support; other unions ~0.
- 5940 PARTIAL: rep A2 all energy in C (12,0,0), unique D5 (0,48,32)
  block-complementary; C+U = minority-weight coordinates
  (w_C=0.276393, w_Phi=0.723607, w_U=0); 1 binary input remains.
- 5944 PARTIAL: leakage Gamma=2w-1 history collapses to U (D5 26.8x,
  joint noise); per-coordinate saturation derives C+U support +
  amplitudes, joint 14.4x under assumed fluctuations, ground states
  0/32; bit moved to Gamma/quartic-form/fluctuation inputs.
- 5942 PARTIAL: canonical fixed-density pinning D5 ~7x, joint 0.
This crew does NOT rerun leakage, saturation, level sets, pins, or
subspace scans. Fresh mechanism only (below): the support is never
imposed and w/P never enter the dynamics; g starts isotropic in R8.

## Mechanism under test: candidate co-evolution / deterministic annealing
Families (staircase objects, no target input): all 27 D5s, all 1120 A2s.
Score F_S(g)=sum_{r in S}(g.r)^4 (E4, as 5935-5944), |g|=1.
Objective (mean-field free energy of two candidate populations
co-evolving with g; softmax weights = replicator equilibrium):
  L_beta(g) = (1/beta) log mean_S exp(beta f_S(g))
            + (1/beta) log mean_T exp(beta f_T(g))
Gradient ascent on sphere, beta annealed geometrically 1 -> 200
(40 values, 3 projected-gradient steps each, step 0.05, renormalise).
Maximising is the strict-win selection criterion itself (5938), not
an added sign: the sign-flip control V5 tests exactly this claim.
No w, no P, no block, no support, no threshold, no target in dynamics.
Question: does the D5-pull (Phi+U) vs A2-pull (C) compromise
spontaneously suppress Phi — i.e. minority support C+U emerges from
history — and select the joint targets, or collapse elsewhere?

## Variants (closed list, fixed in advance; robustness = the test)
V1 primary: f = F/|S| per-root, equal family weight. N=4000, seed 5953.
V2 raw: f = F (no per-root), equal family weight. N=2000.
V3 D5-only control (per-root). N=2000. Expect Phi-heavy if mechanism real.
V4 A2-only control (per-root). N=2000. Expect C-heavy.
V5 sign-flip: minimise V1 objective (gradient descent). N=2000.
Initial g isotropic Gaussian normalised in all variants (same seed
stream per variant size). Final scoring: strict-win unique D5 (of 27)
and rep A2 orbit (4 of 1120) under E4 and E6 (H=sum (g.r)^6);
joint enrichment vs independent-uniform (1/27)(4/1120).
Support readout: final block energy fractions (C,Phi,U) medians;
minority-support event = Phi<0.10 and C>0.10 and U>0.05.
Secondary (V1 trajectories): hysteresis — beta 200->1->200 re-anneal,
joint/Phi retention vs first pass; stability — perturb final g by
0.1 rad random tangent, re-anneal at beta=200 (30 steps), fraction
returning to minority-support / joint-win. Analytic control stated,
not computed as result: pure projection-energy flow min |Pg|^2 -> ker(P)
(joint 0, closed cell), so candidate coupling is the new ingredient.

## Bars (fixed before compute)
SOLVED: V1 AND V2 both give joint E6 enrichment >=10x, minority-support
fraction >=0.5, Phi median <0.10, from isotropic starts with no
w/support/sign/threshold input, AND V3/V4 controls pull opposite
(Phi median V3 > C median V3; C median V4 > Phi median V4), AND V5
joint <2x. (Then bit is derived by co-evolution history, ledger +1
reported.) Normalisation-dependence (only one of V1/V2) caps at PARTIAL.
PARTIAL: V1 or V2 joint E6 >=5x with Phi median <0.15 and controls
opposite as above, but SOLVED robustness fails; or joint >=5x with
support emergence weaker (Phi median <0.25). Named inputs remain:
objective form / family weighting / beta schedule / step size.
NOT SOLVED: joint E6 <2x in both V1,V2; or Phi median >=0.25 in both
(no minority support emerges); or controls do not pull opposite
(mechanism story false); or only a tuned variant works with the other
<2x and Phi not suppressed.
Ledger 84 unchanged unless SOLVED; report only, no edit.
Files: crew5953_prereg.md, crew5953_check.py, crew5953_summary.json,
crew5953_build.md; independent rerun crew5953_verify.py (fresh seed
777, direct root-sum scoring of stored final directions / fresh
trajectories, key numbers).
