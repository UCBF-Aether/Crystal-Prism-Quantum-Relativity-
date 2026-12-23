# Crew 5948 preregistration — Breit-Wheeler convergence in the CPQR crystal
Date: 2026-12-23. Written BEFORE computing any number in this crew.

## Cory's vision (as assigned)
Light has no mass until you smash 2 photons; single-point convergence creates mass.
Angle (1): Breit-Wheeler convergence in CPQR crystal. Threshold E >= 2 m_e c^2
(total, head-on equal photons: each E_gamma >= m_e c^2), shell/voxel convergence
point (a = 1.372937e-15 m postulated, 11 shells radii given in theory files),
electron mass from photon-pair geometry — any derivation, or only kinematics identity?

## Novelty grep (done before prereg, CPQR-SOLVED.md + STATUS.md)
- "Breit-Wheeler": 1 hit in CPQR-SOLVED.md — Crew 1132 (hole3 c25s1, NOT SOLVED):
  threshold 0.26112 eV at 1 TeV alpha-blind; sigma_peak 1.7006e-25 cm2 prop alpha^2;
  tau rank1 null4, alpha compensated by n0/L. That crew asked whether BW rates
  derive ALPHA. It did not ask whether crystal geometry selects m_e.
- "photon mass" / "convergence" / "pair production": no additional relevant hit
  beyond the Crew 1132 line (Breit-Wigner hits are a different process, Crew 1895).
- Shells: Crew 165 (NOT SOLVED) derived 11 shells radii
  (0.2814, 0.3249, 0.5257, 0.7255, 0.7435, 0.8507, 0.9867, 1.0000, 1.1920, 1.2030,
  1.3764) x a, resonance condition m c^2/hbar = v_phase/(a r_i); c-speed closest
  shell 11 at 104.42 MeV, miss x204.35. Crew 166/133: a is postulated, not derived;
  E8/FCC geometry is scale-free.
- Genuinely new here, narrowly: (i) invariant-mass angle law for the converging
  pair as the "mass from massless" statement; (ii) voxel-localization energy
  scale vs BW threshold (does confinement to one convergence point SELECT
  E_gamma = m_e c^2, or overshoot/undershoot it?); (iii) required convergence
  length L_req vs a and shell radii. NOT claimed novel: BW threshold itself,
  shell radii, resonance condition.
- Closed routes 5918-5947 (combinatorics/group/fiber/jewel/E9-E11/clock/fractal/
  push/a0 monomials/phonons/tick/entropy/time-gradient/Hooke/mass-overlay
  uniform) are not repeated.

## Hypotheses / routes to test
H1 (identity check): two photons E1=E2=E, angle theta between momenta.
   Invariant mass of pair M_sys c^2 = sqrt(2 E^2 (1-cos theta)) = 2E sin(theta/2).
   Head-on theta=pi: M_sys c^2 = 2E. BW threshold M_sys >= 2 m_e => E >= m_e c^2.
   This uses m_e as INPUT. If that is all that works, grade is identity, not derivation.
H2 (geometry selection, PRIMARY, predeclared single formula): a photon converged
   into shell/voxel i has energy set by the Crew 165 resonance condition at speed c:
   E_i = hbar c / (a r_i), i = 1..11, a = 1.372937e-15 m, r_i as above.
   Prediction uses ONLY a, r_i, hbar, c. m_e enters only as the comparison target
   (0.51099895 MeV). No fitted prefactor, no shell chosen post hoc for the grade:
   the grade uses the CLOSEST shell but the multiplicity (11 shells) is reported
   and a hit would still need a selection rule (see bars).
H3 (diagnostics, NOT graded, no prefactor shopping): E = pi hbar c/(a r_i)
   (half-wave standing mode k=pi/L), E = h c/(a r_i) (full wave k=2pi/L),
   E = hbar c/a (bare voxel), required length L_req = hbar c/(m_e c^2) and
   L_req/a, L_req/(a r_i), photon wavelength at threshold lambda = h c/(m_e c^2)
   in units of a, angle theta_min if E were fixed at crystal scale, and the
   excess-energy factor E_i/(m_e c^2) (kinetic energy left over if pair created).

## Bars (fixed before computing)
- SOLVED: primary H2 closest shell within 1% of m_e c^2 AND a stated selection
  rule picking that shell before seeing values (none exists on disk, so a bare
  numerical hit alone cannot exceed PARTIAL) AND no m_e/alpha/fitted input.
- PARTIAL: primary H2 closest shell within factor 2 of m_e c^2, OR a discrete
  geometric spectrum with a gap/feature exactly at threshold selecting m_e
  structurally even if scale is off by < factor 2.
- NOT SOLVED: otherwise. In particular, H1 alone (threshold identity with m_e
  input) = NOT SOLVED as a derivation, however true the kinematics.
- Selection count: 11 shells (primary); diagnostics add prefactors pi, 2pi and
  are explicitly ungraded so they cannot manufacture a hit.
- Ledger: 84 counted wins (42 SOLVED / 18 DERIVED / 22 VERIFIED / 2 CONSTRUCTED).
  Do not edit ledger/STATUS unless SOLVED-grade; then report only, coordinator indexes.

## Inputs and provenance
a = 1.372937e-15 m (postulated ansatz, Crew 121/133/166 — NOT derived; any hit
inherits this). Shell radii: Crew 165 list above (dimensionless, x a).
Constants: CODATA hbar, c, m_e (target only), eV conversion.
