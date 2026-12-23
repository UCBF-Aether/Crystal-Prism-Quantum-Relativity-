# Crew 5944 prereg — SIGN/BIT: leakage boundary condition, saturation history, A>0 sign forcing

Date 2026-12-23. Angle ONLY: fix B<0 / sign / 1-bit minority choice from
arrow, stability, history/hysteresis, boundary condition; test mass/alpha
consequence if fixed. Derived not chosen.
Context (given, not novelty): 5935-5941 PARTIAL; C+U support narrowed to
1-bit minority-vs-majority (5940: C={1,2,3} w=0.276393, Phi={5,6,7}
w=0.723607, U={4,8} w=0, w_i=||P e_i||^2, C+U={w<1/2}); canonical
stability fixes wrong sign lambda<0 vs needed >0 (5941, A free to go
negative, uniform amplitude relaxation); arrow criterion F^2/(HQ)
enriches D5 2.72x in C+U, joint 0; no mass/alpha consequence even if
sign granted.
Closed, do not repeat 5918-5941: ker(P)/row(P) scans, generic hysteresis
(5935/5936), direction/form/subspace scans, static level-set narrowing
(5940), Landau/sextic relaxed-amplitude + cooling/heating arrow (5941).
Novelty grep before compute: crew5944 absent from CPQR-SOLVED.md and
STATUS.md; leakage/radiation-BC survival, per-coordinate saturation
minima with derived amplitudes, and A>0-fixed boundary-condition sign
forcing not in 5935-5941 builds (checked by grep).

## New mechanisms under test (inputs named in advance)
M1 Leakage/radiation BC + history: coordinate mode i has physical weight
w_i, internal weight 1-w_i. Net leakage rate Gamma_i = w_i-(1-w_i)
=2w_i-1 (zero exactly at w=1/2, the P/Q equality point — threshold not
tuned). Linear history: g_i(t)=g_i(0) exp(-Gamma_i t), direction
normalised. Question: does asymptotic/intermediate support = C+U, or
collapse to U (fastest-growing w=0 modes)?
M2 Saturation: per-coordinate Landau E=sum_i[(2w_i-1)g_i^2 + s g_i^4],
s>0 canonical saturation sign. Minima: g_i=0 if w_i>1/2;
g_i^2=(1-2w_i)/(2s) if w_i<1/2. Support and relative amplitudes derived
(no dimension input, no t). Discrete sign minima (2^5) scored exactly;
anisotropic-Gaussian version (variances prop. (1-2w_i)_+) MC-scored.
Control: isotropic quartic s||g||^4 instead of per-coordinate — minima
set is ker(P) sphere (analytic), i.e. quartic-form choice is itself a
bit; quantify how much of M2's result that bit carries.
M3 Sign forcing by boundary condition: quadratic coefficient A>0 FIXED
(uncondensed vacuum / g->0 at infinity / positive kinetic term), not a
free Landau parameter that cools through zero (5941's assumption).
Claim to test: nontrivial condensed minimum exists iff B<0<C
(first-order/subcritical); B>0 gives only trivial minimum, no selection.
Then relaxed-amplitude winner criterion at fixed A>0 as function of
dimensionless ratio kappa=AQcH/(b^2F^2) scale: enrichment D5/A2/joint
in C+U and row(P), interpolating F^3/H^2 (A->0) and F^2/(HQ)
(threshold) limits.
M4 Consequence: if bit (M2) and/or sign (M3) fixed, what number follows?
Score ratios at derived minima reported; a mass/alpha claim requires a
derived mapping, not a ratio that merely exists.

Geometry reused 5918/5920/5935 via 5941 head. Scores: E4 F_S(g)=
sum_{r in S}(g.r)^4 strict-win, D5 unique of 27, A2 rep orbit 4/1120,
joint product baseline. MC N=20000, seed 5944 unless stated.

## Bars (fixed before compute)
SOLVED: zero-free-input principle fixes minority bit AND B<0 (no invented
Gamma form, no quartic-form bit, no A-sign assumption beyond staircase
data), deterministic or >=10x joint selection, mass/alpha number derived.
Ledger +1.
PARTIAL: a conditional mechanism with named extra input(s) DERIVES C+U
support (not assumed as subspace) with derived amplitudes/timing, and
joint enrichment >=2x or D5 >=2x, beyond 5940 static narrowing and
5941 arrow criterion; or A>0 BC sign-forcing shown with a >=2x
conditional criterion not already in 5941.
NOT SOLVED: support collapses to U/ker(P), joint and D5 <2x under every
derived-amplitude variant, mechanism equivalent to assuming the bit, or
sign forcing rests on an A-sign input staircase data does not fix with
no new >=2x criterion.
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2 CONSTRUCTED)
unchanged unless SOLVED; reported, not edited. Do not edit ledger/STATUS.
Independent verify: fresh seed 777, direct root sums, key numbers.
