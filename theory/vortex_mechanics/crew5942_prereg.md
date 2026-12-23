# Crew 5942 prereg — amplitude pinning (external)

Date 2026-12-23. Angle ONLY: pin amplitude externally — supersolid fixed
density, vortex-core amplitude, cosmological constraint (a0/t_age).
Context given: 5935-5941 PARTIAL; quartic E4 enriches unique D5 6.04x,
joint C+U 42.3x at fixed amplitude; E2 blind (tight frame); quartic sign
conditional (Josephson 5939); amplitude relaxation erases selection
(5941); canonical stability wrong sign. Closed, not repeated: 5918-5941
routes (combinatorics/group/fiber/jewel/E9-E11/clock/fractal/push/a0
monomials/phonons/tick/entropy/gradient anatomy/sign scan).

Novelty grep BEFORE compute (counts, case-insens.):
CPQR-SOLVED.md: "amplitude pin" 0, "supersolid" 0, "vortex core" 13,
"fixed density" 1, "Crew 5942" 0, "cosmological constraint" 0.
STATUS.md: "amplitude pin" 0, "supersolid" 8, "vortex core" 10,
"fixed density" 0, "Crew 5942" 0. Prior supersolid hits are the dead
2/7 routes (potential gating / ang.-momentum / healing length, Dec 4)
and C44!=0 remark — not amplitude pinning for D5/A2 selection. Prior
vortex-core hits are healing-length scaling (dead). Exact angle novel.

## Model fixed in advance
Candidates/geometry as 5941 (27 D5, 1120 A2, unique D5 idx 0, rep A2
orbit 4). E_S(x,g)=A Q_S x + B F_S x^2 (+C H_S x^3), x=t^2>=0,
Q=sum(g.r)^2, F=sum(g.r)^4, H=sum(g.r)^6. Selecting sign A<0,B<0;
fixed-amplitude score Q+lambda F maximised, lambda=(B/A)x>0.
Crossings given: lambda=0.134 (1x), 0.286 (2x) row(P).
Distributions row(P) and C+U, N=20000, seed 5942, strict-win.
Baselines D5 1/27, A2 orbit 4/1120, joint product.

## Tests
T1 Common-x pin (external reservoir fixes same x for every candidate):
   lambda in {0.134,0.286,1} enrichment D5/A2/joint, both spaces.
   Free-parameter count: what exactly must the pin supply?
T2 Supersolid fixed density, two readings:
   (a) occupancy/reservoir fixes order-parameter density rho=|psi|^2,
       hence common x — identical to T1; is rho derived (particle
       number/occupancy in CPQR canon?) or postulated? Audit on disk.
   (b) candidate-normalised density: constraint Q_S x = rho (density
       carried by the candidate's own projections). Then
       E = A rho + B rho^2 F/Q^2: B<0 winner max F/Q^2. Enrichment
       both spaces. Also B>0 (min) reading.
   (c) density vs gradient: supersolid stiffness (rho_s/2m)(grad phi)^2
       pins rho, NOT gradient magnitude t (a velocity). Critical
       velocity gives only an upper bound t<=t_c. State consequence
       for lambda (bound vs value), with t_c/a-scale ratio free?
T3 Vortex core: psi(r)=psi_inf f(r/xi), f(0)=0, f(inf)=1,
   f=tanh(r/(sqrt2 xi)) profile. Integrated quadratic/quartic weights
   give lambda_core = kappa(R) lambda_inf,
   kappa = int_0^R f^4 r dr / int_0^R f^2 r dr, R/xi in {1,2,3,5,10}.
   Required lambda_inf for 2x crossing = 0.286/kappa. Is psi_inf
   derived? psi_inf^2=mu/g_int: mu (chemical potential/reservoir)
   audit — derived in CPQR or input? Core-centre amplitude = 0 noted.
T4 Cosmological pin: a0=1.043442e-10 m/s^2, t_age=13.8 Gyr (5928
   inputs; monomial search CLOSED, not repeated — dimension audit
   only). Pi=a0 t_age/c. If lambda=Pi (illustrative identity, no
   mechanism claimed): enrichment at lambda=Pi both spaces. Drift:
   lambda propto t (a0 const) vs lambda propto 1/t: epoch fraction
   t/t_age at which lambda crosses 0.134/0.286 given lambda_now=Pi.
   Dimension count: does (a0,t_age) fix lambda, or only supply Pi
   with lambda=F(Pi) unspecified?
T5 Consequence audit: parameter count before/after each pin; any
   mass/alpha/scale number derived, or candidate narrowing only?
   Scale a=1.372937e-15 m (settled, stated) used only for audit.

## Bars (fixed before compute)
SOLVED: a pin DERIVED from CPQR canon (supersolid occupancy, vortex
  boundary condition, or cosmology) with NO new free dimensionless
  ratio, fixing lambda_eff>=0.286 (or deterministic selection),
  enrichment >=2x D5 or joint in row(P)/C+U, AND a mass/alpha/scale
  consequence derived. Ledger +1.
PARTIAL: a sharp conditional distinction — a standard pinning class
  (extra input named) preserves >=2x enrichment while another standard
  class destroys it (<2x, both spaces), giving a falsifiable criterion
  for which pin CPQR would need; OR a pin bounds lambda_eff into the
  selecting range from stated CPQR scales. No derived value required.
NOT SOLVED: every pin either postulates the value/free ratio with no
  class distinction, or candidate-normalised pins also preserve
  selection (no distinction), or all pins erase selection.
Ledger 84 counted wins (42 SOLVED 18 DERIVED 22 VERIFIED 2
CONSTRUCTED) unchanged unless SOLVED; reported, not edited.
Independent verify: fresh seed 777, direct criteria, kappa quadrature
by independent grid.
