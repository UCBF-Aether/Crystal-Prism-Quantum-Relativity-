# Crew 5944 — SIGN/BIT: leakage BC, saturation history, A>0 sign forcing

Date 2026-12-23. Prereg `crew5944_prereg.md` (bars before compute).
Script `crew5944_check.py` exit 0, log `crew5944_check.log`, numbers
`crew5944_summary.json`. Independent rerun `crew5944_verify.py`
(fresh seed 777, direct root sums, exit 0) agrees. Geometry reused
5918/5920/5935 via 5941 head. Closed 5918-5941 not repeated.
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2
CONSTRUCTED) unchanged, reported not edited; ledger/STATUS untouched.

## Verdict: PARTIAL (conditional bit-derivation + conditional sign necessity; neither derived free)
PARTIAL earned per prereg: M2 derives C+U support AND relative
amplitudes from a named conditional mechanism (not assumed subspace)
with joint enrichment 14.4x; M3 shows B<0 is necessary (not merely
allowed) once A>0 is fixed by boundary condition. SOLVED not met:
Gamma form, per-coordinate quartic form, fluctuation distribution,
and A>0 are all inputs staircase data does not fix; the mechanism's
own discrete ground states select neither target (0/32); relaxed
energy selection gives A2/joint exactly 0; no mass/alpha number.

## M1 Leakage history: D5 selected asymptotically, A2 killed, joint noise
Gamma_i=2w_i-1: C -0.4472, Phi +0.4472, U -1 (zero at w=1/2, the P/Q
equality point). Linear history g_i(t)=g_i(0)e^{-Gamma_i t} from
isotropic R8, normalised, N=20000: D5 enrichment rises monotonically
1.05x (t=0) -> 5.38x (t=1) -> 13.1x (t=2) -> 26.8x (t=10, ~always
wins), because direction collapses onto U (energy frac U 0.25->1.0,
C 0.38->0, Phi 0.38->0) where unique D5 wins outright (5938).
A2 enrichment peaks 2.45x at t=1.5 then dies (0 at t=10); joint
counts are 0-5 events at every t (max 1.89x at t=2, n=5; verify
seed 777 joint 0 at t=1,2,5) — noise, not selection. History alone
trades the joint cell for deterministic D5: the asymptotic support
is U, not C+U, exactly the collapse risk named in prereg. A stopping
time t~1-2 would be a tuned history input.

## M2 Saturation: support+amplitudes derived; ground state fails, fluctuations work
Per-coordinate Landau E=sum_i[(2w_i-1)g_i^2 + s g_i^4], s>0 canonical:
minima g_i^2=(1-2w_i)_+/(2s) — support exactly C+U={1,2,3,4,8}
(dimension 5 emerges, no transversal/dimension input, answering
5940's extra bit conditionally), amp^2 profile C 0.4472 (=1/sqrt5),
U 1, Phi 0; amp2 ratio U/C = sqrt5 = 2.236.
- Discrete sign minima (all 32, exact): D5 0/32, A2 0/32, joint 0.
  Unique D5 F=5.0150 at every minimum (verify direct root sum
  5.014972 matches); winners are other D5s. The derived ground
  state does NOT select the targets — stated plainly.
- Fluctuating direction (anisotropic Gaussian, variances prop.
  amp^2 profile): D5 8.98x, A2 11.86x, joint 14.36x (n=38/20000;
  verify seed 777: D5 9.01x, A2 11.2x, joint 20.8x, n=11/4000).
  Robust to profile power: variances prop. amp^4 joint 7.56x,
  prop. sqrt(amp^2) joint 22.3x. But the Gaussian fluctuation model
  (zero-mean, variance=amp^2) is an assumed distribution around a
  ground state that itself fails — temperature/fluctuation input,
  not derived.
- Quartic-form bit: isotropic saturation s||g||^4 instead of
  per-coordinate gives minima = ker(P) sphere (eigs of 2P^TP-I:
  -1 x5, +1 x3 exactly), the closed ker(P) cell with joint 0.
  So M2 replaces 5940's minority bit with a quartic-form bit
  (axis-aligned vs isotropic nonlinearity) plus Gamma form. The
  bit is moved and made dynamical, not eliminated.

## M3 A>0 boundary condition: B<0 necessary, magnitude window, joint still 0
5941 let A cool through zero; fix A>0 instead (uncondensed vacuum /
g->0 at infinity). Sign table (E=AQx+BFx^2+CHx^3, Q,F,H>0): with
A>0, B>0 never has a nontrivial minimum (only trivial g=0, no
selection); bounded nontrivial condensation requires B<0<C —
sign(B) is forced by existence of a condensed state + A>0 BC, the
reverse of 5941's canonical-stability wrong sign. Caveats: A>0 is
itself the input (staircase data does not fix sign(A); A<0<B remains
the canonical Landau alternative), and B<0 is necessary not
sufficient — condensation also needs alpha=A c/b^2 below threshold
(max F^2/(4QH)~0.25; at alpha>=0.3 no candidate condenses, all
enrichments 0). Relaxed-amplitude winner (argmin E*) vs alpha:
C+U D5 peaks 2.09x at alpha=0.2 (verify 1.91x), row(P) max 0.22x,
M2-direction D5 2.89x at alpha=0.2; A2 and joint exactly 0 at every
alpha in every distribution (A2 E* depends only on projection
magnitude, strict win impossible — same obstruction as 5941).
Sign forcing, even granted, selects D5 weakly and joint never.

## M4 Mass/alpha consequence if bit+sign fixed: none
Ratios at derived minima exist — amp_U/amp_C=1.495, amp2 ratio
sqrt5, F_D5/F_A2rep=4.375 exactly at all 32 minima — but no derived
mapping from score/amplitude ratios to a mass ratio or alpha, and
the minima carrying those ratios select neither target. Candidate
narrowing only (joint prob 0.19% under M2 fluctuations), as in 5941
S6. No observable derived.

## Grade
**PARTIAL** — (i) leakage/saturation history derives minority support
C+U with derived amplitudes (amp2 C:U = 1/sqrt5:1) and joint 14.4x
under assumed fluctuations, removing 5940's dimension/transversal
input at the price of Gamma form + per-coordinate quartic form +
fluctuation model; (ii) A>0 boundary condition makes B<0 necessary
for any condensed selection, reversing 5941's sign obstruction
conditionally; (iii) linear leakage history alone collapses to U,
selecting D5 deterministically (26.8x) while killing A2/joint.
NOT SOLVED: discrete ground states 0/32 both targets; isotropic
quartic control falls back to ker(P) joint 0; A>0, Gamma, quartic
form, alpha magnitude, and fluctuation distribution are inputs;
relaxed-energy A2/joint exactly 0; no mass/alpha consequence.
Future claim needs staircase derivation of axis-aligned saturation
(or Gamma) and of sign(A), plus a fluctuation/temperature principle
— or acceptance that selection is a fluctuating-direction effect
whose ground state does not select.
