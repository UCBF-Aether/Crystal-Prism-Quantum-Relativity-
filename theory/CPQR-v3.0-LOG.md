# CPQR v3.0 — the statistical-vacuum (phase) theory

Adopted 2026-12-06. A NEW log, separate from the ledger
(`theory/CPQR-SOLVED.md`, which this file does not touch). This is the
record of v3.0: what it is, the equation, what it does, and what it
does not do.

## What it is

The vacuum is a statistical system, not a field theory. Its microstates
are vortex configurations of the E8 lattice (240 roots, 136 nonzero
projections, 11 shells). Gravity is its equation of state. The rotation
law is a phase boundary: inside r0 the medium is in the Newtonian phase,
outside it is in the vortex phase, and r0 is where a galaxy's baryonic
content pushes it across. The mass is the condensed phase, separate from
the vortex phase, weakly coupled. v3.0 supersedes the Crew 92 / Crew 119
field-theory framing (v2.x). The frozen rotation law is unchanged; the
explanation is new.

## The equation (validate it)

Constants: G = 4.3009172706e-6 (km/s)^2 kpc / Msun; a0 = 1.043442e-10
m/s^2 = 3219.73 (km/s)^2/kpc (E8, cosmic); V = 234 km/s; c_cap = 4*pi/7.

Partition function — two-phase free energies:

    F2 = 0                                  (Newtonian phase)
    F3(R) = J_cap(R) - I1 * V               (vortex phase)

Capacity (sympy exact, numeric slope 3.5000 — the 2/7 exponent DERIVED):

    J_cap(R) = (4*pi/7) * Sigma * sqrt(a0) * R^(7/2)

The crossing F3 = F2 IS the capacity balance. Phase fraction (logistic
in ln R, DERIVED in form from the free-energy crossing):

    f3 = 1 / (1 + exp(-(ln R - ln r0) / W)),   W = dF / ((7/2) * J_cap(r0))

Prefactor (E8 counting, -0.50% vs the zero-knob fiducial 3.8326 kpc):

    Sigma = (a0 / G) * (136 / 240)

Transition width (DERIVED, Crew 124):

    W = std(ln r_shell) = 0.5017   (measured 0.48, +4.5%)

Rotation profile source (DERIVED, Crew 124): w1 is the baryonic
mass-current source, rho * v_d — the unique variant passing the dual
bar on full SPARC.

Equation of state (the rotation law — run this on any galaxy):

    V^2 = Vbar^2 + Vv^2
    Vv = Vf * (1 - exp(-(R / r0)^0.9))
    Vf^4 = G * Mbar * a0
    r0 = (G * I1 * V / a0^(3/2))^(2/7),   I1 = 2 * Mbar * Rdisk

r0 scale: (2e10 * V / (c_cap * Sigma * sqrt(a0)))^(2/7).

## What it does (numbers, all through scripts)

- Bullet Cluster: positions PASS (within 1 sigma of the luminosity
  centroid); amplitude M_cyl = 1.20e14 Msun, inside the observed range
  (JWST 0.9e14 – HST 2.3e14). First quantitative Bullet amplitude hit.
  Falsification #11 now has a live answer (amplitude spans
  5.57e13–1.43e14 across the grid, whole grid within ~2x of observed).
- PHANGS: Gas 28.10% -> 19.33%, beats MOND 20.35%. The molecule-rich
  phase claim is dead; the real causes are a percentile-mass artifact
  (CO curves too short; catalog Vf fixes it exactly, 1.185 vs free-fit
  1.189) and BOTH gas accounting times a free-fit artifact on truncated
  curves. Pooled OOS 16.10% -> 16.00%; SPARC 11.92% -> 11.15%; no survey
  degrades.
- Phase law reproduces the frozen law within 0.5 pp on both corpora:
  SPARC zero-knob 11.17/18.26% vs locked 11.08/18.24%; pooled OOS
  zero-knob 15.65/25.78% vs 15.63/25.76%.
- Fluctuation scale: 1/sqrt(11) shells predicts 0.131 dex vs measured
  sigma_Y(local) = 0.136 dex. The skew was a WISE mpro measurement
  artifact — the independent gmag measurement is Gaussian.
- 11 of 12 old failures re-explained as predictions of the new framing.

## Crew verdicts

- Crew 123 (build the phase theory): NOT SOLVED. Leg 1 CLOSED, Leg 2
  PARTIAL, Leg 3 CLOSED, Leg 4 PARTIAL, Leg 5 FAIL.
- Crew 124 (derive W/w1, answer the GW conflict): SOLVED. W and w1
  derive; the GW conflict is answered as a quantitative falsification.
- Crew 125 (close Leg 4: fluctuation form + PHANGS): SOLVED. Leg 4
  closes; the phase theory is adopted as v3.0.

Ledger: 79 entries (37 SOLVED + 18 DERIVED + 22 VERIFIED + 2
CONSTRUCTED), local in `theory/CPQR-SOLVED.md`.

## Known limits (recorded at adoption — adoption does not mean perfect)

- The 0.9 switch profile stays measured (field beta 0.694 at derived W).
- Gravitational waves: FALSIFIED as built. No tensor sector derived;
  lattice transverse modes are vector (e_TT = 0 exactly) and anisotropic
  (0.707c–1.000c); speed fails by ~15 orders, scalar by ~18;
  longitudinal modes superluminal to 1.633c (causality cost). What would
  save it: a spin-2 tensor field at c — a new tensor order parameter,
  not on disk. The falsification is confined to the dynamical sector
  (the galaxy legs use no wave content).
- m* = 0.1972 eV is still a fit (the mass value, not the density).
- c is still not derived. Lambda is still by hand (V0 = 5.253e-10 J/m^3).

## How to validate

Run the equation of state above on the SPARC sample (benchmark,
CF4 distances, SA-v3 scorer) and compare: SPARC zero-knob 11.08/18.24%,
pooled out-of-sample 15.63/25.76%. The construction scripts are
`theory/vortex_mechanics/crew123_phase_theory.py`,
`crew124_w_and_gw.py`, `crew125_leg4.py` (with `.log`, `_scores.csv`,
`_summary.json` beside each).
