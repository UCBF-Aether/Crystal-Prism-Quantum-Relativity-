# Crew 5987A — Refractive coefficient 2 from supersolid strain

**Grade: PARTIAL** (per preregistered bars in `PREREG.md`)
**Number: κ = 2 exactly, conditional** — κ = 1 (phase/temporal) + 1 (lattice/spatial),
where the spatial unit holds iff c is identified with the bulk/phase-sector
speed √(K/ρ). The other two FCC sector identifications give κ = 7/4 (−12.5%)
and κ = 5/2 (+25%). No GR metric was imported; no continuous constant was fitted.
The coefficient is relocated to one discrete setting: which elastic sector sets c.
**Meaning:** the supersolid two-sector picture produces the right *form*
n = 1 + κ·GM/(r c²) with κ on a discrete menu {7/4, 2, 5/2} fixed by FCC
elastic ratios, and the measured value 2 is the bulk/phase entry. That is a
mechanism with a named setting, not yet a derivation of 2.

Script: `crew5987a_refractive_strain.py` (run log: `run.log`).
SOLVED index and STATUS not edited, per brief.

## Setup and honest labels

- s ≡ GM/(r c²), dimensionless (units checked in script §1).
  **Anchored inputs:** G, M (measured), and the Newtonian 1/r potential profile.
  Elasticity alone does NOT give a 1/r strain: a point defect (centre of
  dilation) gives strain ∝ r⁻³ and a Kelvin point force gives ∝ r⁻²
  (script §6). The 1/r profile enters through the gravitational field
  equation / body-force balance, i.e. it is anchored, not derived here.
- **Model premise (stated, not derived):** light is a phase wave hopping
  lattice cells, so travel time over fixed coordinate distance =
  (cells crossed) × (tick period). This is what makes the two sectors
  distinct contributions rather than double counting. If light were instead
  an elastic lattice wave, only the wave-speed shift counts and every
  variant below misses (κ ≤ 3/2, script §4–5). CPQR must own this premise
  explicitly for the κ = 2 route to stand.

## Temporal sector: κ_t = 1 (anchored, not crystal-derived)

Phase/clock shift from energy conservation in a static potential:
a quantum of energy E climbing through ΔU = GM/r shifts by
ΔE/E = −ΔU/c² = −s, so the tick period stretches by (1 + s).
This uses equivalence/energy bookkeeping (m_eff = E/c²), **not** the GR
metric — but it is also not derived from crystal architecture. Label:
**anchored** (it is the measured gravitational redshift coefficient).
κ_t = 1 exactly under that anchor.

## Spatial sector: κ_s = ρc²/K (derived, sector-dependent)

Elastic equilibrium under the medium's own body force: stress balance
dσ/dr ~ ρ_med·GM/r² integrates to σ ~ ρ_med·GM/r, so hydrostatic strain
ε = σ/K = (ρ_med c²/K)·s. Lattice compression ε < 0 means more cells per
coordinate distance by the factor (1 + |ε|), contributing κ_s = ρ_med c²/K.

FCC central-force elastic constants, exact bond sum (script §3, rational
arithmetic, zero-pressure harmonic springs):
C11 : C12 : C44 = 2 : 1 : 1, K = (C11 + 2C12)/3, K/C11 = 2/3.

ρ_med c² is fixed by which elastic speed is identified with c — a discrete
setting, three named options (script §4):

| Sector identified with c | ε/s = κ_s | κ = 1 + κ_s | Error vs 2 | Sun-limb deflection |
|---|---|---|---|---|
| Transverse √(C44/ρ) | 3/4 | 7/4 = 1.75 | −12.5% | 1.5309″ |
| **Bulk/phase √(K/ρ)** | **1** | **2** | **0%** | **1.7496″** |
| Longitudinal √(C11/ρ) | 3/2 | 5/2 = 2.50 | +25.0% | 2.1870″ |

The bulk entry is not arbitrary: a superfluid phase wave is compressional,
and its speed is √(K/ρ) by the compressibility definition, so *if* c is the
phase-sector speed, κ_s = 1 follows with no fitting. The counterweight is
equally plain: electromagnetic light is transverse, which points at the
C44 entry and κ = 7/4, a −12.5% near miss. Which sector carries light in
CPQR is the open setting this crew isolated; it is not settled here.

## Baselines and near misses (script §2, §5)

Deflection θ = κ·2GM/(bc²), numeric integral verified against closed form
(ratio 1.000000000000) at the Sun's limb; κ = 2 gives 1.7496″.

- κ = 0 (no medium response): 0″, −100%.
- κ = 1/2: 0.4374″, −75%. κ = 1 (either sector alone): 0.8748″, −50%.
- κ = 3/2 (density-only wave speed, modulus fixed, ρ ∝ a⁻³): 1.3122″, −25%.
- Central-force wave speed alone (modulus ∝ k/a ⇒ v ∝ a, given ε = −s): κ = 1, −50%.
- Modulus ∝ ρ (v constant): κ = 0. Elastic-wave-only readings of §4: κ = 3/4, 1, 3/2.
- Two-sector near misses: 7/4 (−12.5%, transverse ID), 5/2 (+25%, longitudinal ID).

## What is derived, anchored, setting

- **Derived:** the form n = 1 + κs with κ = κ_t + κ_s; κ_s = ρc²/K from
  body-force equilibrium; FCC ratios 2:1:1 and K/C11 = 2/3 exact; the
  discrete menu {7/4, 2, 5/2}; deflection integral and values.
- **Anchored:** G, M, 1/r potential profile, κ_t = 1 (redshift/equivalence).
- **Setting:** sector identification for c (bulk/phase gives the target);
  the premise that light is a phase wave hopping cells (needed to avoid
  double counting); hydrostatic/isotropic strain (real strain near a mass
  is anisotropic — tensor photoelastic response not computed here; the
  isotropic n is the averaged/coordinate statement and the deflection
  integral is the robust observable).

## Verdict against preregistered bars

Not SUCCESS: κ_t is anchored rather than crystal-derived, and κ_s = 1
requires the bulk/phase sector identification, which the transverse nature
of light contests (7/4). Not NOT-SOLVED: no GR import, no fitted continuous
constant, mechanism yields the form and a discrete κ menu with 2 as the
phase-sector entry. **PARTIAL** — coefficient relocated to one named,
discrete, physically arguable setting. Next step that could upgrade:
derive from CPQR architecture which sector carries light (phase/bulk vs
transverse/shear), or compute the full anisotropic strain-optic tensor for
the FCC lattice and check whether polarization averaging moves 7/4 → 2.
