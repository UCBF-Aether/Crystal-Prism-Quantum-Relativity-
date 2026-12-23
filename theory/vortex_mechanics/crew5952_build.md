# Crew 5952 — B<0 + E2 cancellation together: Josephson stability boundary

Date 2026-12-23. Prereg `crew5952_prereg.md` (bars before compute;
novelty grep there: "5952" 0/0 SOLVED/STATUS, washboard/phi-junction/
tricritical/critical-current 0/0, spinodal only 5941's different
heating criterion). Script `crew5952_check.py` exit 0 (~61 s),
log `crew5952_check.log`, numbers `crew5952_summary.json`.
Independent verify `crew5952_verify.py` (seed 777, N=10000, direct
root sums) exit 0, log `crew5952_verify.log`, agrees.
Geometry reused 5918/5920/5935 via 5941 head. Closed 5918-5950
not repeated. Ledger 84 (42 SOLVED / 18 DERIVED / 22 VERIFIED /
2 CONSTRUCTED) unchanged, reported not edited; STATUS untouched.

## Verdict: PARTIAL (exact no-go + quantified together-form; not derived)
Prereg PARTIAL bar met: T1 exact stability no-go, T2 f* D5 5.78x
row(P) at t=1 (>=2x), T3 detuning tolerance quantified; spinodal
|x|^3 also 4.55x. SOLVED not met: the together-form lives at an
UNSTABLE operating point on the sign-flipped harmonic branch;
ratio/branch/saddle-or-driven state/phase scale are inputs no
staircase quantity fixes (T6), rep A2 and joint are exactly 0 in
physical row(P), and joint success needs the underived C+U support
(5940) on top. No mass/alpha number.

## One mechanism, both signs fixed together
Candidate energy E_S=sum_{r in S} f(g.r), minimise, |g|=t,
f=-E1 cos x -E2 cos2x (two-harmonic / phi-junction Josephson):
A=(E1+4E2)/2 [E2 coeff], B=-(E1+16E2)/24 [E4], C=(E1+64E2)/720.
Operating at the stability boundary A=0 (E1=-4E2) kills E2 by
criticality, not subtraction, and fixes B in the same stroke:
- stable-critical branch E1=+1, E2=-1/4: A=0, B=+1/8, C=-1/48,
  f(0)=-3/4 global min. B>0 = anti-selecting sign.
- sign-flipped branch E1=-1, E2=+1/4: A=0, B=-1/8, C=+1/48,
  f*(x)=cos x-(1/4)cos2x, f*(0)=+3/4 global MAX, min -5/4 at pi,
  barrier pi->0 = 2. B<0 selecting, operating point unstable.
Exact fractions script+verify; series err <=6.0e-6 (|x|<=0.5,
through x^6; 6.8e-8 with x^8 coeff -1/640).

## T1 theorem (the new exact piece)
Even analytic f with local min at operating point => A>=0, and
A=0 => B>=0 (Taylor: A=0,B<0 gives f<f(0) nearby). So A=0 with
B<0 together is IMPOSSIBLE at any stable Josephson/vortex
operating point, for any harmonic content — not just two-harmonic.
Grid check on A=0 line (80 pts E2 in [-2,2]\{0}): B<0 & local min
0/80; B<0 & local max 40/80; B>0 & local min 40/80. This sharpens
5943's missing piece: a derived decoupling must be a saddle /
barrier / driven (non-equilibrium) state, or non-analytic, or
candidate-dependent — equilibrium gauge/constraint decoupling at a
stable minimum cannot do it. (5943 C1-C5 were all equilibrium
subtractions/constraints; this explains the pattern.)

## T2 selection (N=20000, seed 5952, strict-win)
row(P): f* minimise D5 enrichment 5.93 (t=0.5), 5.78 (t=1),
5.39 (t=1.5), 4.54 (t=2) — robust in phase scale, near pure-E4
control 5.97, vs plain Josephson minimise 0.0 / maximise 0.67
(5939 control reproduced) and stable-critical minimise 0.0.
Rep A2 0 and joint 0 at every t in row(P) (as in all prior forms).
C+U: f* D5 6.25/6.15/5.96/5.56 (t=0.5/1/1.5/2), A2 24.84
(lambda-independent A2 ordering, 5943), joint 29.86x indep-uniform
(n=79, t<=1.5) vs pure-E4 joint 29.86x — f* essentially IS the
E4 selector with E6+ corrections, now with a named energy function
whose E2 coefficient is exactly zero. Stable-critical/plain
minimise in C+U give D5 4.40/4.42 but A2/joint 0 (min-E4 side).
Verify seed 777: row f* D5 6.01, A2/joint 0; C+U D5 6.02,
A2 25.26, joint 40.82 (n=54/10000, small-count spread vs 29.86).

## T3 detuning: criticality need not be exact, branch must be right
E1=-1+delta, E2=1/4, row(P) t=1, D5 enrichment: delta=-0.5 (A=-0.25)
2.11x; -0.1: 4.52x; -0.02: 5.49x; 0: 5.78x; +0.02: 6.02x;
+0.1 (A=+0.05): 6.81x; +0.5 (A=+0.25): 0.0; +1.0: 0.0.
Window >=2x spans delta in [-0.5,+0.1] at sampled points —
O(0.1-0.5) tolerance in E1 units, not fine-tuning; small A>0 even
helps (unique D5 E2 is the constant 11.578, penalising competitors
above it) before E2 blindness (5937) kills it by delta=0.5.
But landing on the sign-flipped branch near E1=-4E2 at all, rather
than the stable branch or plain Josephson, remains the input.

## T4 spinodal / depinning realisation
Tilted washboard G=-cos th - j th at critical current j=1,
th*=pi/2: curvature exactly 0, G(th*+u)+pi/2 = sin u - u =
-u^3/6+u^5/120 (series err 1.5e-6, |u|<=0.5). A=B=0 forced by
depinning criticality — but leading term is cubic/odd, so root
pairs +/-r cancel identically (numeric max 0.0): unbiased spinodal
selects nothing. Sign-aligned driven reading (bias sign per root,
extra input) score sum|g.r|^3 maximise: row(P) D5 4.55x
(verify 4.70x), A2/joint 0; C+U D5 5.36x, A2 24.84x, joint
24.57x (n=65; verify 31.00x, n=41). Non-analytic |x|^3 is the
driven-state escape from T1's analyticity assumption, quantified.

## T5 barrier reading loses the cancellation
Around f*'s global min pi: f*(pi+u)=-cos u-(1/4)cos2u
= -5/4 + u^2 -5u^4/24 +17u^6/720+... A_pi=1 (not 0), B_pi=-5/24.
Minimise sum f*(g.r+pi) row(P): D5 0.0, A2 2.25x, joint 0 —
ground-state/barrier-height reading is plain-E2-dominated again.
Selection needs the system held AT the saddle (transition state /
driven flux flow), not relaxing from it.

## T6 / what is missing, exactly
No staircase/CPQR quantity on disk fixes E2/|E1|=1/4, the
sign-flipped (pi-junction-like) branch, a saddle/driven operating
state, bias-sign alignment, or phase scale t; 5939's inputs
(P-axes = cell axes, E_J sign, row(P) confinement, fixed |h|)
all carry over. Upgrade path, now sharply posed: derive from
canon a driven/saddle operating state (flux-flow at depinning,
phase-slip transition state, or equivalent) with second-harmonic
content near E1=-4E2 on the unstable branch — T1 says no
equilibrium mechanism can substitute. Until then: A=0+B<0 together
is one named conditional energy function (f*, 5.78x row D5,
29.86x C+U joint) whose operating point is exactly the kind
equilibrium stability forbids.
