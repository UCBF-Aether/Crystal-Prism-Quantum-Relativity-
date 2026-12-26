# Crew 5987B — Coefficient 2 in n(r) = 1 + 2GM/(r c²) from flow premises

Date: 2026-12-26. Script: `refractive_flow.py` (pure standard library, no RNG).
No C44 / stiffness / crystal / E8 premises used. No exception flagged.

## Preregistration (stated before running, also in script docstring)

- **SOLVED:** coefficient exactly 2 from CPQR vortex/flow premises alone,
  no fitted constants, units balance, no imported GR/Newtonian potential.
- **PARTIAL:** exact 2 conditional on an explicitly named extra premise,
  or correct form n = 1 + k·GM/(r c²) with k a setting.
- **NOT SOLVED:** coefficient imported from the GR weak-field result, or fitted.

## Grade: PARTIAL — exact 2 conditional on one imported premise

The flow picture carries the full measured bending with no fitted constant,
but the one premise that makes the coefficient come out 2 — radial inflow at
free-fall speed, v² = 2GM/r — is imported Newtonian energy, not derived from
CPQR's galaxy vortex law. Conditional on that premise the derivation is exact;
unconditionally it is not a CPQR derivation. Ledger untouched by this crew.

## Premises used

- **P1** Stationary, spherically symmetric medium flow **v**(r), inward.
- **P2** Light moves at c relative to the local medium (tilted null cone;
  Fermat / Gordon optical metric). Travel-time element:
  dt = [−**v**·d**x** + √(|d**x**|² − |**v**×d**x**|²/c²·… )]/(c²−v²)
  in restored units; in G=M=c=1 form used in the script,
  F = [−**v**·d**x** + √(|d**x**|² − |**v**×d**x**|²)]/(1−v²).
- **P3 (imported)** Bernoulli / free-fall energy: ½v² + Φ = const with
  Φ = −GM/r and v→0 at infinity, hence **v² = 2GM/r**. Units: [GM/r] =
  (m³ kg⁻¹ s⁻² · kg)/m = m² s⁻² = [v²] ✓. GM/(r c²) and n are dimensionless ✓.

P1+P2+P3 is the river model: the implied line element
ds² = −c²dt² + |d**x** − **v** dt|² with v = √(2GM/r) inward is exactly
Schwarzschild geometry in Painlevé–Gullstrand form (known identity,
Hamilton–Lisle river model — credited, not claimed as new).

## Results (script output, G=M=c=1)

1. **Isotropic index check.** n = 1 + k/r gives deflection θ = 2k/b exactly
   (numeric integral: k=0.5→θb=1, k=1→2, k=2→4). So k=2 ⟺ θ = 4GM/(b c²),
   the full measured value (1.7496″ at the Sun's limb); k=1 is the half value.
2. **Inflow ray trace.** Null rays integrated in the P1+P2+P3 flow metric:
   θ·b = 4.1999, 4.1132, 4.0668, 4.0408 at b = 100, 200, 400, 800
   (GM/c² units), extrapolating to leading coefficient ≈ 4.015, approaching
   4 from above with the expected second-order term. Finite-baseline flow
   tilt decays only as L^(−1/2), so the ray trace is corroboration; the
   Fermat integral is the exact check.
3. **Perturbative Fermat integral (exact).** Expanding the travel-time
   element to O(v²) for a ray along x at impact parameter b:
   F ≈ 1 − v_x + v_x² + v_y²/2 per unit length. Bending contributions:
   linear drag −v_x: **0** (odd in x, cancels); v_x² term: **θb = +4.0000000000**;
   v_y²/2 term: **0** net. Total θ = 4/b exactly at leading order.
4. **The 1+1 split (isotropic slicing).** In isotropic coordinates the exact
   index is n = (1+GM/2ρc²)³/(1−GM/2ρc²) = 1 + 2GM/(ρc²) + …, and the 2
   splits as **1 (clock)** from 1/√(1−2GM/rc²) ≈ 1 + GM/(rc²) plus
   **1 (ruler)** from the spatial conformal factor (1+GM/2ρc²)² ≈ 1 + GM/(ρc²).
   Script series coefficients: 1.000000 + 1.000000 = 2.000000.
5. **Slicing honesty.** In the flow (PG) slicing itself, space is flat and
   there is no isotropic n at all: transverse index
   n⊥ = 1/√(1−v²/c²) ≈ 1 + GM/(rc²) (coefficient 1 only), while the radial
   index c/(c−|v|) is order √(GM/rc²), anisotropic. The second 1 in the
   deflection is supplied by flow drag/anisotropy of the Fermat functional,
   not by an isotropic index. **n and its coefficient 2 are
   coordinate-representation; the invariant content is θ = 4GM/(b c²).**

## Alternatives that do not give 2

- **Scalar wave-speed only** (c(r) = c(1−GM/rc²), clock effect alone):
  n coefficient 1, half deflection. This is the missing-ruler failure.
- **Tangential vortex flow** at circular speed v² = GM/r: transverse index
  coefficient ½, plus sign-dependent drag (prograde vs retrograde rays bend
  differently) — not symmetric lensing. CPQR's galaxy vortex is tangential
  and a0-set (V_f⁴ = G M_bar a0); it does not by itself give radial inflow
  v² = 2GM/r around a point mass, and any a0 dependence in lensing would be
  an extra scale the coefficient-2 form does not have.
- **Density index** n = 1 + K·δρ (Gladstone–Dale type): K is a material
  setting; landing on k=2 would be fitted, not derived.
- **Continuity sink** ∇·(ρ**v**) = −sink: constant-density sink gives
  v ∝ 1/r², not r^(−1/2). Recovering v ∝ r^(−1/2) needs ρ ∝ r^(−3/2),
  which is itself a setting unless derived.

## Premise audit — where the 2 actually comes from

No constant was fitted. But P3 imports Φ = −GM/r and free-fall energy, which
already encode the Newtonian potential; the 2 in v² = 2GM/r is the ½ of
kinetic energy, and the resulting geometry is Schwarzschild by identity.
So this crew shows the supersolid/flow reading is *mathematically faithful*
— medium language reproduces the full bending, with the 2 splitting cleanly
as clock 1 + ruler 1 — not that CPQR premises *predict* the 2. Deriving
radial inflow v² = 2GM/r (or an equivalent clock+ruler pair) from CPQR
vortex premises alone, with no Newtonian potential imported and no a0
leaking into lensing, is the remaining piece. If that piece is ever solved,
this conditional result becomes unconditional and the theory gets stronger;
until then the honest label is PARTIAL.

## Files

- `refractive_flow.py` — preregistration, isotropic-index integral, inflow
  ray trace, perturbative Fermat integral, 1+1 series split, alternatives.
- `REPORT.md` — this file.
