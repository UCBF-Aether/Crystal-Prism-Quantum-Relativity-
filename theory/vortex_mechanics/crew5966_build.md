# Crew 5966 build — LARGER-STRUCTURE DYNAMICS (E9/E10/E11 flow)
Grade: **PARTIAL** (quantitative no-go anatomy; scale NOT set).
Ledger: 84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED,
2 CONSTRUCTED) UNCHANGED. Prereg: crew5966_prereg.md (novelty grep
first: Kac-Moody/null root/affine Weyl/Weyl chamber = 0 in both
ledgers; prior E9-E11 = closed combinatorics only).

## What was tested
T_{2,3,r} Cartan A=2I-adjacency: r=5 E8, 6 E9, 7 E10, 8 E11.
Weight coords alpha_i(x)=x_i, B=A^{-1}, Weyl s_i(x)=x-x_i A e_i,
Toda V=sum exp(-q_i), B-gradient flow dq/dt=A exp(-q).

## Numbers (crew5966_check.py -> crew5966_summary.json)
- Signatures/det (exact Bareiss): E8 det +1, (8+,0,0);
  E9 det 0, (8+,1 zero,0); E10 det -1, (9+,0,1-), eig_min -0.006594;
  E11 det -2, (10+,0,1-), eig_min -0.010756.
- E9 null marks (branch-first) [6,3,4,2,5,4,3,2,1], sum h=30,
  A@marks=0 exact. Level k=marks.q is conserved by the flow
  (d/dt check 6.0e-14): k is an input, not an output.
- Toda fixed points: A y=0, y=exp(-q)>0. E8/E10/E11 invertible =>
  NONE (runaway, no finite breaking equilibrium). E9 only: critical
  LINE exp(-q)=c*marks, Hessian PSD rank 8 (1 zero eig, max 20.48),
  c=exp(-(k+S)/30), S=sum d log d. At k=0: c=0.27025, sqrt(c)=0.51985
  (6.1x sqrt(alpha)). sqrt(c) scans continuously with k:
  k=-30:0.8571, 0:0.5199, 30:0.3153, 60:0.1912; hitting
  sqrt(alpha)=0.085425 needs k*=108.355 — a tuned input, exactly the
  setting relocated into the affine level (= radius R in disguise).
  Transverse ratios ARE fixed by marks; overall magnitude is not.
- Hyperbolic chamber flow (geodesic on B(x,x)=-1 folded by Weyl
  reflections; rho^2_B: E8 +620, E10 -1240, E11 -819.5):
  E10: 607-623 wall folds by T=10 (5 seeds), alpha_i sampled in
  [0.00010, 0.468], alpha_mean(t) std 0.006-0.010 — perpetual
  collisions, no convergence; alpha needed for L is 4.920, never
  approached (breaking proxy exp(-alpha/2) stays ~0.79-1.00).
  E11: 394-560 folds by T=10, alpha_max seed-dependent up to 36.5
  (escape in infinite-volume chamber possible) — seed-dependent
  runaway, no selected finite magnitude either.
- Canonical-number scan (closed list: 1/|det|, eig ratios, 1/h,
  sqrt(1/h), c0, sqrt(c0), mark ratio): NONE within 1% of
  sqrt(alpha) or alpha. Closest sqrt(alpha) miss is >60% off
  (1/h=0.0333, -61%).

## Independent rerun (crew5966_verify.py, PASS)
Exact Fraction determinants 1/0/-1/-2 match; A9@marks=0, sum 30;
c0 reproduced exactly; sqrt_c(k*)=sqrt(alpha) to 1e-12 (tuning
identity, not a prediction); event-driven billiard vs folding at
T=2: 114 hits both, position diff 5.6e-15.

## Honest reading
Enlarging the structure does not set L/R/breaking magnitude; it
relocates the setting: E9 into the conserved affine level k
(continuous 1-parameter family, transverse ratios fixed by marks —
the one real gain), E10 into perpetual chaotic chamber flow with
no attractor, E11 into seed-dependent escape. L=sqrt(alpha),
masses, alpha, scale remain settings. PARTIAL per prereg bar
(no-go/anatomy verified); NOT SOLVED for scale-setting.
Files: crew5966_prereg.md, crew5966_check.py/.log,
crew5966_verify.py/.log, crew5966_summary.json, crew5966_build.md.
