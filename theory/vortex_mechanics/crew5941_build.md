# Crew 5941 — sign selection: stability / arrow / energy minimization

Date 2026-12-23. Prereg `crew5941_prereg.md` (bars before compute).
Script `crew5941_check.py` exit 0, log `crew5941_check.log`, numbers
`crew5941_summary.json`. Geometry reused 5918/5920/5935 via 5938 head.
Closed 5918-5938 not repeated: no direction scan, no lambda>=0
fixed-amplitude scan as novelty (control only), no subspace scan.

## Verdict: PARTIAL (conditional arrow criterion only; sign NOT fixed)
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2
CONSTRUCTED) unchanged, reported not edited.
PARTIAL earned per prereg by S4: first-order cooling/heating
criterion enriches unique D5 2.72x in C+U, magnitude-free.
SOLVED not met: stability's canonical sign is the anti-selecting
one at fixed amplitude in C+U, amplitude relaxation kills selection
at every coupling ratio, sign(B) remains an input, A2/joint never
selected by any energy-minimised criterion, no mass/alpha number.

## S1/S2 Stability fixes a sign — the wrong one, and relaxation kills it
E_S(x)=A Q x + B F x^2 + C H x^3, x=amplitude^2, Q/F/H>0.
No sextic: bounded below with nontrivial minimum iff A<0<B
(numeric: selecting sign A<0,B<0,C=0 gives E(t=100)=-1.6e9 at e5,
unbounded). In 5937 score terms lambda=(a4/a2)x with B=-a4, so
canonical Landau stability forces lambda<0. Consequences at fixed
amplitude (N=20000): row(P) lambda=-0.286 enriches D5 2.11x
(p=0.0783; -0.134: 1.01x; -1: 0.018x — a narrow window, mirror of
the positive side 0.99x/1.98x at +0.134/+0.286), but C+U lambda<0
gives D5 exactly 0 at -0.134/-0.286 and joint 0 — the 5938 joint
cell needs lambda>0 (joint 6.05x at +0.134, 17.0x at +3).
Worse: minimising over amplitude (true energy minimization,
E*=-A^2Q^2/4BF, winner max Q^2/F) gives D5 enrichment exactly
0/20000 in BOTH row(P) and C+U, A2 0 (Q^2/F=4 exactly for every
A2, std 9e-16 — strict win impossible), joint 0. Selection in
5935-38 is a fixed-amplitude effect; a relaxed amplitude erases it.

## S3 Sextic rescue: sign allowed, magnitude free, still erased
C=gamma>0 permits B<0 (selecting sign). But gamma=c/b^2 is a free
dimensionless ratio: lambda_eff=x* median for unique D5 runs
78.3 (gamma=0.01) to 0.081 (gamma=100) in row(P), crossing 0.286
near gamma=10 with nothing fixing gamma there. And minimised-energy
winner enrichment is 0 at EVERY gamma in row(P) (C+U: 0.64x best,
gamma=0.01, falling to 0) — even where lambda_eff is deep in the
fixed-amplitude selecting range. Limit criteria confirm: sextic
limit max F^3/H^2 gives 0x row / 0.68x C+U. Stability bounds
nothing into the selecting range; it only permits it at a price
(extra sextic term + tuned ratio + pinned amplitude).

## S4 Arrow: first-order criterion is magnitude-free, C+U only
Cooling (r=A falling) with B=-b<0<C: first candidate to condense
maximises F^2/(HQ) (r_c=b^2F^2/4cHQ; b,c cancel in ordering);
heating spinodal r_sp=b^2F^2/3cHQ — last to melt, same criterion.
Arrow direction does not fix sign(B): B>0 cooling gives Q^2/F (0x,
S2), B<0 gives F^2/(HQ). Conditional on B<0: C+U D5 p=0.1007,
2.72x enrichment; row(P) p=0.0335, 0.90x (physical space fails);
A2 rep 0/20000 both, joint 0. So the arrow supplies a
magnitude-free D5 criterion only inside the already-chosen C+U
subspace and only given the first-order sign input. (Exploratory,
not the PARTIAL basis: fixed-amplitude lambda=-3 in C+U gives
D5 3.09x, joint 9.45x, n=25 — anti-alignment regime, A2 score
decreasing in m^2; no stability principle pins lambda=-3.)

## S5 Local stability picks no sign
F_u(h) on row(P) S^2: max 8.3777 at axes, min 6.9814 at body
diagonals, ratio 1.2000; tangent-Hessian eigs (-8.378,-8.378) at
max, (+5.585,+5.585) at min; gradient-flow basin fraction 1.0 to
extremal value for E=-lambda F_u at BOTH signs (symmetry-equivalent
attractors). Both signs are locally stable; they just park the
direction on axes vs diagonals. Canonical e4/e5: unique D5 strict
win iff lambda>0 (score 20.576 vs max 20.576 at +0.286; 11.424 vs
12.282 at -0.286); A2 rep never wins there at either sign.

## S6 Mass/alpha consequence if sign were selected
None numeric. Even granting lambda>0.286 + C+U + direction, what
follows is candidate narrowing (unique D5 enriched, joint prob
0.085% at lambda=0.286 rising to 0.225% at lambda=3 in C+U), not a
hypercharge value, alpha, or mass ratio — those need the embedding
value/volume route already closed in 5920 and a generation
mechanism. Sign selection alone derives no observable.

## Independent verification (fresh seed 777, direct root sums, N=4000)
`crew5941_verify.py` exit 0, log `crew5941_verify.log`: row(P)
lambda=-0.286 D5 2.214x (main 2.113x); Landau 0 row and C+U;
gamma=1 minimised 0 row; C+U first-order 2.484x (main 2.719x);
C+U lambda=-3 D5 3.139x, joint p=0.00075 (main 3.090x, 0.00125);
F_u axis/diag 8.3777/6.9814 ratio 1.2000. Matches within MC error.

## Grade
**PARTIAL** — mechanism anatomy: (i) canonical stability sign is
lambda<0, incompatible with the C+U joint cell; (ii) amplitude
relaxation erases D5/A2/joint selection for every sign and ratio
(0/20000 Landau and all-gamma sextic in row(P)); (iii) first-order
arrow criterion F^2/(HQ) is magnitude-free and enriches D5 2.72x
in C+U conditional on B<0 input. NOT SOLVED: sign(B), gamma,
amplitude pinning, and C+U support are all inputs; row(P) fails
the arrow criterion (0.90x); A2/joint unselected by every
energy-minimised criterion. Future claim needs a dynamics that
pins amplitude externally (time-field gradient magnitude not
relaxed) AND fixes B<0 — or drops energy minimization as the
selection principle entirely.
