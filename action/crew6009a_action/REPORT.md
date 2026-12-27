# Crew 6009A — CPQR action principle

**Grade: PARTIAL / CONSTRUCTED candidate. Ledger untouched (84).**
Cory 2026-12-26: "we need an action principle for my theory".
`PREREG.md` written before checks; `crew6009a.py` + `run.log`, rerun
identical. All preregistered construction bars pass; grade ceiling was
PARTIAL because premises/settings remain and covariant completion is
open. This crew does not edit SOLVED/STATUS.

## The action

    S = S_frame + S_vortex + S_carrier + S_crystal + S_gauge
        + S_matter + S_cosmo

Fields: frame tetrad e^a_mu / metric g (P-frame-dyn), vortex scalar
Phi, carrier gauge field A_mu + tick phase theta, crystal displacement
u^i + phason w^alpha (alpha=1..4, projection tilt sector), E8 gauge
connection + breaking field Sigma, matter psi.

    S_frame   = (c^4/16piG) int R[e] sqrt(-g) d4x      [TT/spin-2 sector;
                see junction gap below]
    S_vortex  = -(a0^2/8piG) int F( |grad Phi|^2/a0^2 ) d3x - int rho Phi d3x
                (nonrelativistic form checked; covariant form schematic)
                F(y) = y - 2 sqrt(y) + 2 ln(1+sqrt(y))
    S_carrier = -(1/4 mu_m) int F_mn F^mn sqrt(-g) d4x - int A_mu J^mu
                + int lambda * (tick constraint on theta)
                eps_m mu_m = 1/c_ph^2, c_ph^2 = K/rho (P-tick)
    S_crystal = int [ (rho/2) u_dot^2 - (1/2) C_ijkl eps_ij eps_kl
                      - phason gradient terms ] d3x dt
                FCC ratios C11:C12:C44 = 2:1:1, K = 4/3 C44
    S_gauge   = int [ -(1/4 g_E8^2) Tr F^2 + |D Sigma|^2 - V(Sigma) ]
    S_matter  = S_matter[psi, g, A]   (universal single-metric coupling)
    S_cosmo   = - int V0 sqrt(-g) d4x

Known-form honesty (declared in prereg): EH/TEGR + Maxwell +
AQUAL-type scalar + elasticity + Yang-Mills/Higgs are known EFT forms.
CPQR content is the field identification, sector split, and settings
boundary — not new field-theory mathematics.

## Variation -> equations (script-checked)

- **delta Phi:** div(mu(|grad Phi|/a0) grad Phi) = 4pi G rho with
  mu(x) = x/(1+x), since F'(y) = sqrt(y)/(1+sqrt(y)) exactly (sympy).
  Newtonian limit mu->1 (mu(1e6)=0.999999); deep limit mu~x gives
  g = sqrt(g_N a0). Spherical asymptote **Vf^4 = G Mbar a0 exact**:
  Mbar=5e10 Msun, cosmic a0 => Vf=162.215 km/s, R_a0=8.173 kpc,
  V^4/(GMa0) = 1.105 / 1.010 / 1.001 at R/Ra0 = 10/100/1000.
  Solar-system deviation 1-mu = 1.76e-8 at Earth (g_sun/a0=5.68e7).
  Sqrt-sum unmerging structure follows as in Crew 6003A.
- **delta A:** Maxwell equations on g; omega = c|k| exact, transverse
  projector trace = 2 (2 polarizations), no A^2 term => m_gamma=0
  exactly. Impedance Z = sqrt(mu_m/eps_m) free at fixed product:
  P-Z = alpha setting (5991A/5992C).
- **delta e / weak field:** metric ds^2 = -(1+2Phi/c^2)c^2dt^2
  + (1-2gamma Phi/c^2)dx^2 with gamma = kappa_s = 1 (bulk/phase
  sector), kappa = kappa_t + kappa_s = 2, n(r) = 1 + 2GM/(r c^2).
  Deflection integral = closed form = **1.7496 arcsec** Sun limb
  (anchored R_sun=6.9634e8 m, same as 5990A/5991A); menu gamma=3/4
  => 1.5309", gamma=3/2 => 2.1870", clock-only 0.8748". Conditional
  on P-frame-dyn/P-LI/P-tick, exactly as prediction packet states.
  GW: TT modes of frame sector, c_g = c_EM by single metric;
  shear-phonon alternative c_g/c_EM = sqrt(3)/2 = 0.866 excluded by
  GW170817, so GW rides frame, not phonon (P-GW).
- **delta u:** elastic wave equation; c_L/c_T = sqrt2 = 1.4142,
  c_bulk/c_T = sqrt(4/3) = 1.1547, kappa menu 1+M_sector/K =
  7/4 (C44), 2 (K), 5/2 (C11) reproduced.
- **delta theta:** Lagrange-multiplier constraint => theta
  nondynamical, 0 extra modes (P-clock). Dynamical theta would add
  a scalar; excluded variant (5991A).
- **delta Sigma / gauge:** E8 Yang-Mills + breaking; staircase
  branching to SM generation/charges exact per gauge bridge 5990B.
  V(Sigma), breaking scale/pattern, and alpha are settings, not
  derived here.
- **delta psi:** geodesic motion in g + Lorentz force from A.
  Universal coupling is the Weinberg/Deser conditional route
  (5993C/5994A), premise named, not derived.
- **Noether:** gauge invariance => charge conservation exact.
  Diffeomorphism invariance => stress-energy conservation *if*
  covariant completion exists (open, below). Crystal translation
  broken by lattice => momentum conserved modulo reciprocal lattice.

## DOF count (premises stated)

Graviton TT 2 + photon 2 + vortex scalar 1 + phonons 3 + phasons 4
+ tick 0 = 12 propagating (excl. E8 gauge/matter). **Flag:** Phi
scalar and phasons are extra modes vs GR+SM. Screening, mass, or
decoupling mechanism is NOT supplied by this action.

## Honest gaps (quantified, not hidden)

1. **Junction / double-counting:** naive Einstein-Hilbert + Phi
   double-counts the Newtonian potential. Consistent reading used
   here: Phi replaces the EH scalar mode (weak-field metric ansatz
   above), frame action carries TT sector. Full covariant completion
   with Bianchi identity proven is OPEN. This is the action's
   central unfinished joint.
2. **Scalar fifth force:** relativistic Phi propagates and couples
   to rho; PPN/solar-system screening beyond the 1-mu=1.76e-8
   nonrelativistic estimate is not demonstrated. External-field
   effect is implied by nonlinear Poisson (testable, unscored here).
3. **Profile:** action rotation curve vs shipped vortex profile
   Vv=Vf(1-exp(-(R/r0)^beta)), beta=0.887: max deviation 7.05%
   (r0=R_a0), 4.02% (r0=6.286 kpc gas-law example), median ~2.7%
   over R/Ra0 in [0.1,10]. Beta and r0 gas law are effective/fitted
   settings, NOT derived from this action.
4. **Not in the action yet:** a0(z) evolution (6005C conditional),
   coherence d=1 (6003A setting), reservoir kernel (6006C),
   cluster transition (6007C). Candidate extensions, none derived.
5. **PPN beta / s^2 coefficient** unfixed (5990A gap stands).
6. **E8 breaking potential V(Sigma)** unspecified; projection
   J: internal->physical choice is a setting (5995A).

## Settings inventory (named, not derived)

G, a0 value, c via tick K/rho (P-tick), hbar, alpha/Z (P-Z), particle
masses/Yukawas, V0/Lambda, C44 value, lattice spacing a, beta=0.887,
r0 gas-law coefficients, coherence d=1, P-frame-dyn, P-LI, P-clock,
P-GW, E8 breaking scale/pattern, projection J, sign/bit choices.
Architecture (E8 staircase, branching, FCC ratios, shell structure)
is derived/anchored per prior crews; furnishing stays input —
Settings Theorem boundary unchanged by writing the action.

## Verdict / upgrade

CPQR now has one explicit action whose variations reproduce BTFR,
Newtonian limit, kappa=2 deflection, Maxwell carrier, elastic menu,
and gauge branching, with every premise named in one place. It is a
CONSTRUCTED candidate EFT assembly, PARTIAL grade: settings remain
settings, covariant junction and scalar screening are open, beta/r0
profile is effective not derived. Ledger 84 unchanged; WALLABY
dual-bar loss unchanged; predictions pure-TT / dk=0 / kappa=2 remain
conditional as frozen in prediction packet.

Upgrade paths: (1) covariant completion proving Bianchi/conservation
without double-counting; (2) scalar screening or mass from crystal
sector; (3) derive beta/r0 profile or replace shipped profile with
action profile and rescore galaxies blind; (4) specify V(Sigma)
breaking from staircase; (5) phason decoupling/mass.
