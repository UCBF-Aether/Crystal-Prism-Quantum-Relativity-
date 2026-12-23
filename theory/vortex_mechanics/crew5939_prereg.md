# Crew 5939 preregistration — QUARTIC FROM DYNAMICS
Date: 2026-12-23. Registered BEFORE any computation in this crew
(novelty grep + reading closed-crew records only).

## Novelty check (grep first, as tasked)
Substring counts CPQR-SOLVED.md / STATUS.md: `crew 5939` 0/0,
`quartic potential` 0/0, `cubic anisotropy` 0/0, `ginzburg` 0/0,
`mexican hat` 0/0, `spontaneous symmetry` 0/0, `nonlinear field` 1/1,
`gross-pitaevskii` 1/0, `landau` 21/26, `supersolid` 0/8,
`saturation` 92/118, `order parameter` 7/4 (all generic prior usage;
none derives the sign/coefficient of the 5936 potential
V=Σ_a((Pg)_a)^4 or of the 5935/5937 coupling Σ_r(g·r)^4 from a
field equation). Ledger 84 counted wins (42 SOLVED, 18 DERIVED,
22 VERIFIED, 2 CONSTRUCTED); report only, do not edit unless
SOLVED-grade.

## Given / closed, do not repeat
- 5935 PARTIAL: E4 coupling, row(P) gradient, unique D5 strict-win
  0.22360 (6.04x); E2 0/60000; rep A2 orbit 0 wins row/ker.
- 5936 PARTIAL: maximising V(g)=Σ_a((Pg)_a)^4 on S^7, global maxima
  exactly the 3 staircase axes (mod sign), ascent 1000/1000 endpoints
  strictly select unique D5 under E4; form, sign, and E4-vs-E2 all
  chosen, rep A2 never selected.
- 5937 PARTIAL: quadratic blindness theorem (Q_u=cI_3, Farkas cert),
  E4 first faithful invariant, generic resummations log/sqrt/exp
  enrich 3.2-3.6x at a=O(1-10), sign/scale unselected.
- 5938 PARTIAL: C+U block gradient, joint D5+A2 strict win 42.3x
  (E6) / 38.9x (E4); subspace+form unselected.
- Closed 5918-5934 and the routes above not reopened. Geometry
  (E8 roots, P, 27 D5s, 1120 A2s, rep orbit, unique D5) reused from
  5918/5920/5935/5936 constructions, credited.

## Question
Two quartics are in play and must not be conflated:
(A) potential quartic Σ_a h_a^4, h=Pg in R3 — 5936 needs it
    MAXIMISED (energy coefficient negative) to land on axes;
(B) coupling quartic Σ_{r in S}(g·r)^4 — 5935 needs it maximised
    as a score to select the unique D5.
Can a nonlinear field equation / supersolid Landau expansion /
vortex saturation derive either quartic, with coefficient and sign,
rather than positing it? Ideally one dynamics gives both signs
consistently.

## Closed candidate list (no additions after numbers)
Q1 Continuum nonlinear field (GP / O(3) Landau):
   F=α|h|^2/2+u|h|^4/4. Quartic structure, stability sign of u,
   direction degeneracy. (Analytic; script checks candidate values.)
Q2 Cubic Landau, general quartic:
   F4=u(|h|^2)^2/4+v Σ_a h_a^4/4. Which sign of v gives axes vs
   body diagonals; stability domain; is sign fixed by symmetry?
Q3 Independent-component saturation (3 supersolid density-wave /
   vortex channels saturating separately + inter-channel coupling):
   F=Σ_a[α x_a+(β/2)x_a^2]+γ Σ_{a<b}x_a x_b, x_a=h_a^2, β>0.
   At fixed Σx: coefficient of Σh_a^4 as function of β,γ; axis-vs-
   diagonal energy difference; threshold for axes. Pure saturation
   is γ=0.
Q4 Discrete lattice Josephson / hopping (vortex phase saturation):
   F_J=E_J Σ_a[1-cos(h_a)], h_a=phase drop per cell along physical
   axis a, E_J>0. Series coefficients through h^6 (sign + ratio to
   quadratic); exact constrained minima at fixed |h|=ρ for
   ρ in (0,π] (axis/face/diag values + seeded sphere sampling +
   projected-gradient descent basin, ρ=1, 1000 ICs); concavity of
   f(x)=1-cos(√x) in x on [0,π^2] (the would-be axis theorem);
   unconstrained minimum (is |h| fixed an input?).
Q5 Root-channel Josephson coupling (same dynamics, coupling side):
   F_S=E_J Σ_{r in S}[1-cos(g·r)], S over 27 D5s and 1120 A2s.
   Series through (g·r)^6. At the 3 staircase axes: winner, unique-D5
   rank/margin under minimise-F_S and under maximise-F_S (sign flip
   control). Row(P) Monte Carlo (seed 5939, N=20000, tie-aware):
   unique-D5 strict-win and rep-A2-orbit strict-win probabilities
   under both signs. Cos form is new (5937 tested log/sqrt/exp).
Q6 Continuum vortex saturation (superfluid-density depletion
   ρ_s(v)=ρ0(1-v^2/v_c^2)): energy series, quartic sign, isotropy.

## Quantitative bars (fixed in advance)
- SOLVED: one dynamics whose premises are already CPQR canon (no new
  identification of P-axes with a cubic Josephson lattice, no imposed
  fixed |g|, no chosen E_J sign) derives BOTH quartic signs/
  coefficients and selects unique D5 + rep A2 orbit with prob >=0.99.
  Ledger would move only then.
- PARTIAL: a stated microscopic dynamics derives the sign (and
  coefficient ratio) of (A) or (B) exactly — e.g. an exact axis
  theorem at fixed |h| — even if the model's identification with
  staircase data / fixed norm remains an input; or a sign/threshold
  theorem showing a natural saturation model gives the WRONG sign
  unless a quantified extra condition holds.
- NOT SOLVED: every candidate leaves sign/coefficient as a free
  parameter with no exact conditional derivation, or gives the
  opposite sign with no quantified rescue condition.
Files: crew5939_prereg.md, crew5939_check.py, crew5939_check.log,
crew5939_summary.json, crew5939_build.md. Independent rerun of
outbound numbers required (fresh seed / direct sums).
