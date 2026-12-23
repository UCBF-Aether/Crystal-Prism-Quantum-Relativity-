# Crew 5948 — Breit-Wheeler convergence in the CPQR crystal: NOT SOLVED

Vision tested: light massless until 2 photons smash; single-point convergence
creates mass. Question: does CPQR crystal geometry (a = 1.372937e-15 m
postulated, 11 Crew-165 shells) SELECT E_gamma = m_e c^2, deriving m_e from
photon-pair geometry — or is it only the kinematics identity?

## Answer plainly
Only the identity. The kinematics is exactly as Cory pictured, and the crystal
geometry does not select the electron mass — it overshoots it by x204.

## Numbers (script-checked, independent rerun identical)
- H1 identity: M_sys c^2 = 2E sin(theta/2) for two equal photons (0 at theta=0,
  0.7071x2E at 90 deg, 2E head-on). Threshold E_gamma = m_e c^2 = 0.510999 MeV
  each, 1.021998 MeV total. m_e is an INPUT here — identity, not derivation.
- H2 primary (predeclared E_i = hbar c/(a r_i), no m_e/alpha/fitted prefactor):
  shells give 510.75 down to 104.42 MeV. Closest = shell 11 (r=1.3764):
  104.4218 MeV, ratio 204.348 to m_e c^2. (Matches Crew 165 c-speed shell 11,
  104.42 MeV, miss x204.35 — same scale, now read as BW convergence energy.)
- Bare voxel hbar c/a = 143.7262 MeV (x281.265). Diagnostics pi and 2pi
  prefactors only go higher (328.05, 656.10 MeV at r_max).
- Required convergence length L_req = hbar/(m_e c) = 3.861593e-13 m
  = 281.265 a = 204.348 a*r_max. Threshold photon wavelength
  2.426310e-12 m = 1767.2 a. The convergence point would need to be ~281
  voxels wide (reduced-Compton scale), not one voxel.
- Shell span r_max/r_min = 4.8913, vs 281.3 needed: no shell, and no shell
  ratio, reaches threshold. If E were fixed at the closest crystal scale,
  threshold angle is only 0.5608 deg — virtually any crossing angle creates
  pairs, with ~99.5% of the energy left as kinetic excess. Convergence
  creates mass (true), but the crystal point does not quantize HOW MUCH:
  m_e is not selected, it is swamped.
- a itself remains postulated (Crew 133/166), so even a hit would inherit that.

## Grade vs prereg bars
NOT SOLVED. SOLVED needed <=1% + pre-stated shell selection rule; PARTIAL
needed ratio <=2. Got x204.35. Selection count 11 shells; pi/2pi diagnostics
ungraded by prereg. Ledger 84 (42/18/22/2) unchanged; ledger/STATUS not edited.

## Novelty / differentiation
Breit-Wheeler per se: Crew 1132 (alpha-from-rates, NOT SOLVED). Shells/
resonance: Crew 165. New here only: invariant-mass convergence framing +
voxel-localization vs threshold + required-length ratios. Closed routes
5918-5947 not repeated.

## What would change it
A derived length ~281 a (reduced Compton scale) from crystal geometry with a
selection rule, or a mechanism that sheds/quantizes the x204 excess down to
exactly 2 m_e c^2 at the convergence point. Neither exists on disk.

Files: crew5948_prereg.md, crew5948_check.py/.log, crew5948_verify.py/.log,
crew5948_summary.json, this build file.
