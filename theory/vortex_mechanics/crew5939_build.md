# Crew 5939 — quartic from dynamics

Date 2026-12-23. Prereg `crew5939_prereg.md` (bars before compute).
Script `crew5939_check.py` exit 0, log `crew5939_check.log`, numbers
`crew5939_summary.json`. Independent verify `crew5939_verify.py`
(seed 777) exit 0, log `crew5939_verify.log`. Geometry reused
5918/5920/5936. Closed 5918–5938 routes not repeated.

## Verdict: PARTIAL (potential quartic derived conditionally; coupling quartic not)
Ledger 84 counted wins (42 SOLVED, 18 DERIVED, 22 VERIFIED,
2 CONSTRUCTED) unchanged, reported not edited. One stated dynamics
— discrete lattice Josephson / vortex phase saturation — derives
the sign and coefficient ratio of the 5936 potential quartic
exactly, and its exact (untruncated) form has the staircase axes as
global minima at fixed |h|. But the identification of the P-row
axes with cubic-lattice cell axes, E_J>0, confinement to row(P),
and fixed |h| are inputs, not CPQR canon; and the same dynamics
applied to the root coupling selects neither target under either
sign. SOLVED bar not met.

## What works: Josephson saturation gives −Σh_a^4/24 (Q4)
F_J = E_J Σ_a[1−cos(h_a)], h_a = phase drop per cell along physical
axis a, E_J>0 (phase locking). Expansion, exact:
F_J/E_J = |h|^2/2 − (1/24)Σ_a h_a^4 + (1/720)Σ_a h_a^6 − …
Quartic anisotropy coefficient is NEGATIVE, ratio to the quadratic
coefficient −1/12; in Landau convention F4=(v/4)Σh_a^4, v=−E_J/6.
Negative is exactly the sign 5936 needed (minimise F ⇔ maximise
Σh_a^4 at fixed |h| ⇔ axes). This is not a truncation artefact:
f(x)=1−cos(√x) is concave in x=h_a^2 on [0,π^2] because
f′(x)=sin(√x)/(2√x) is decreasing there (script: max increase
−1.25e-6 on a 200001-point grid; verify: monotone decreasing),
so by Karamata Σ_a f(h_a^2) at fixed Σh_a^2=ρ^2≤π^2 is minimised
at the extreme points of the simplex — the axes, exactly, for every
ρ in (0,π]. Numbers: ρ=1, F_axis=0.459698 < F_face=0.479511 <
F_diag=0.486265 (diag−axis=0.026567); ρ=π, 2.000 vs 3.722.
Projected-gradient descent on |h|=1 from 1000 isotropic ICs:
1000/1000 endpoints on axes (max axis distance 1.1e-13; verify
seed 777: 1000/1000 at ρ=1 and ρ=2.5). Sphere sampling 200000
points: none below the axis value.
Caveats, load-bearing: (1) unconstrained F_J is minimised at h=0 —
fixed |h| (or an α<0 condensation + stabiliser) is an input;
over g∈S^7, minimising F_J(Pg) lands in ker(P) (F=0), so row(P)
confinement is also an input; (2) P-row axes = cubic cell axes and
h = Pg as a dimensionless phase drop are identifications, not
derived from staircase data; (3) E_J<0 (π-junction) flips every
sign. Given those, direction selection is exact and coefficient
is fixed, no fitted parameter.

## What gives the wrong sign: independent saturation (Q3)
Three channels saturating separately, F=Σ_a[αx_a+(β/2)x_a^2]
+γΣ_{a<b}x_ax_b, x_a=h_a^2, β>0: at fixed Σx,
F4 = const + ((β−γ)/2)Σ_a h_a^4, axis−diag = (β−γ)/3 exactly
(script grid + verify random β,γ). Pure saturation γ=0 gives
coefficient +β/2>0 — minimising Σh_a^4, body diagonals, the
OPPOSITE of 5936. Axes require inter-channel repulsion γ>β,
a quantified extra condition nothing here derives. "Saturation"
alone therefore does not explain the quartic; lattice phase
(periodicity/concavity) does, amplitude saturation does not.

## What is sign-free: continuum Landau / GP / depletion (Q1,Q2,Q6)
Continuum O(3) Landau F=α|h|^2/2+u|h|^4/4: u>0 for stability,
α<0 fixes |h| only, direction fully degenerate — anisotropy
coefficient exactly 0. Cubic Landau F4=u(|h|^2)^2/4+vΣh_a^4/4:
axes iff v<0, diagonals iff v>0 (u=1: v=−0.5 axis 0.125<diag
0.208; v=+0.5 diag 0.292<axis 0.375) — symmetry allows both,
sign is a material parameter. Continuum vortex depletion
ρ_s(v)=ρ0(1−v^2/v_c^2) gives F/ρ0=v^2/2−v^4/(4v_c^2): negative
quartic, but purely isotropic. Only the discrete lattice (Q4)
breaks isotropy with a derived sign.

## Coupling side fails under the same dynamics (Q5)
F_S=E_JΣ_{r∈S}[1−cos(g·r)] = E_J[E2/2−E4/24+E6/720−…]. The
quartic term's sign favours large E4 only if E2 is held fixed;
in full, E2/2 dominates selection. At each staircase axis:
unique D5 F_S=5.448, but minimise-F_S winner is a single other
D5 at 0.211 and maximise-F_S winners are 8 other D5s at 6.012 —
unique wins under neither sign (control: pure E4 score at axes,
unique 8.378 vs best other 8.083, 5936 credited). Row(P) MC
N=20000 seed 5939: unique strict-win 0/20000 (minimise) and
489/20000=0.02445, 0.66x uniform (maximise); rep A2 orbit
0/20000 under both signs. So one Josephson dynamics does NOT
give both quartics: potential quartic yes (conditional),
coupling E4-as-score no — it still needs an E2-cancellation /
projection mechanism (5937's blindness theorem makes E2 constant
for the unique D5 in row(P), but not across competitors), which
no candidate here supplies.

## Grade
**PARTIAL** — prereg PARTIAL bar met twice over: exact conditional
sign+coefficient derivation for (A) with an exact axis theorem,
and an exact wrong-sign threshold theorem for amplitude
saturation. NOT SOLVED: model identification (cubic Josephson
lattice on P axes, E_J>0, row(P) confinement, fixed |h|) is
input, coupling quartic (B) is not derived and its natural
Josephson form actively fails (0 and 0.66x), rep A2 orbit stays
at 0. Future claim needs staircase derivation of the lattice/
phase identification and an E2-cancellation mechanism for the
coupling, plus a joint D5+A2 route (5938's C+U remains the only
joint cell). No mass ratio or hypercharge value derived.
