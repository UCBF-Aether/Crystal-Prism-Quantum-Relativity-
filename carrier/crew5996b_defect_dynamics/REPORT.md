# Crew 5996B — Defect dynamics E8/FCC: Burgers, density, kinetic term, gauge

**Grade: PARTIAL — defects give real kinematic independence (weakened C1),
but derive 0 of 3 P-frame-dyn clauses fully. Cone stays shear, gauge
emergence is Kalb–Ramond scalar not diffeomorphism. Ledger untouched.**
Script `crew5996b.py`, `run.log`, stdlib only, exact counts.
Prior: 5995B defects named as upgrade route (a); 5995C P-frame-dyn
C1 independent h, C2 reparam gauge, C3 IR LI/no disformal; 5994A
conditional theorem. Kleinert world-crystal / Nye / Frank imported
known science, credited.

## Exact counts (script §§1–2,6)
- FCC perfect Burgers b=(a/2)⟨110⟩: **12 vectors, 6 axes, |b|²=a²/2**.
  Shockley partials (a/6)⟨112⟩: **24 vectors, 12 axes, |b|²=a²/6**,
  Frank energy ratio partial/perfect = **1/3** per partial; ordered
  dissociations b=p₁+p₂: 48 total, **4 per perfect** — dissociation
  into partials + stacking fault is energetically open, extra scalar
  fault DOF generic (dk≠0 countermodel channel).
- Slip systems {111}⟨110⟩: **12** (4 planes × 3 axes, checked in-plane).
- E8 roots as 8D Burgers: **240, all |b|²=2 exact** — Frank energy
  degenerate in 8D. Coordinate 3D projection: 27 distinct shadows,
  |b_proj|² ∈ {0:40, 3/4:128, 1:60, 2:12}; **40 roots project to zero**
  (pure internal Burgers, invisible in physical strain). Projected
  Frank energies split 0–2, so physical defect energetics are NOT
  E8-degenerate; which projection (5995A P-identification J) decides
  the menu — J still a setting. (Coordinate projection is a census
  example, not the H4 projection of record.)
- FCC disclination Frank axes ⟨111⟩: **4 axes / 8 vectors**.

## What defects genuinely give (script §3)
Incompatibility is real independence: discrete plaquette flux of
∇u around a core = **exactly 1.0 b**, away = **0.0**. Smooth strain
has Riemann ≡ 0 (5995B); defect strain does not. Nye tensor
α=curl βᵖ: 9 components, div α=0 (3 constraints) → **6 independent**
dislocation-density DOF not determined by u. This is weakened C1:
independent curvature-*like* variables exist in the crystal ontology,
no extra field postulated. But α is torsion-like; in Kleinert's
world crystal **curvature = disclinations, torsion = dislocations**.
Riemann-carrying defects are Frank disclinations, whose elastic
energy grows ~KΩ²R² with system size — isolated disclinations are
energetically suppressed/confined in 3D crystals, unlike dislocations.
So the cheap defects give torsion, the expensive ones give curvature.

## Density is a setting (script §4)
α~b·ρ_line. Order-of-magnitude ρ needed: Earth tidal curvature
~4.5e14 m⁻² at a=1e-26 m (spacing 4.7e-8 m), GW h=1e-21@100Hz
~9.4e9 m⁻², Sun-limb gradient ~1.1e19 m⁻²; all scale as 1/a.
No premise fixes equilibrium ρ: thermal ρ~exp(−E_core/kT)/a² is
T-dependent, and **T→0 vacuum ρ→0 is a countermodel** (defect-free
crystal = composite branch). A frozen-in ρ is a new setting beside
a (seam 2), not a derivation. Numbers are scaling estimates, α~√κ
assumed — labelled as such, not scored.

## Kinetic term / cone: not fixed (script §5)
Dislocation line tension T~μb²ln(R/r₀)/4π with mass/length ~ρ_m b²
gives line waves at order **c_T** (known result: c_T is the limiting
velocity for dislocation motion; prefactors model-dependent, script
ln factors are order-of-magnitude only). With FCC menu K=4C44/3:
c_T/c_bulk=√(3/4)=**0.866025, ξ−1=−0.133975** — the same excluded
composite cone (5995C), vs GW170817 |ξ−1|<1e-15. Defect dynamics is
elastic dynamics; it does not move the GW cone to the frame cone.
ξ=1 requires tuning tension/mass (core/density setting). **C3 not
derived; defect GW carrier excluded same as phonon.**

## Gauge emergence: wrong gauge (script §6)
Real but wrong kind: βᵖ→βᵖ+∇ξ (3 functions) leaves α invariant —
emergent gauge redundancy exists. Its dual is Kalb–Ramond 2-form,
massless DOF in 4D = **1 (scalar)**, vs spin-2 h DOF = 10−4−4 = **2**.
Incompatibility η: 6−3 = 3 independent. Nothing here is
diffeomorphism gauge h→h+∂ξ+∂ξ; masslessness of a TT mode is not
protected by defect gauge redundancy. **C2 not derived.**

## Countermodels (script §7, all satisfy bridges+FCC+E8)
Defect-free (ρ=0, composite); pinned defects (static curvature, mass
gap, no propagating h); mobile dislocations (shear cone, vector
modes); partial dissociation (fault scalar, dk generic); disclination
gas (curvature but confined/divergent energy); tuned line tension
(ξ=1 by setting).

## Honest labels / verdict
Derived/script-checked: all counts above, plaquette flux 1/0,
ξ arithmetic, DOF counts 6/3/1 vs 2. Imported: Frank/Nye/Kleinert,
c_T limiting velocity, GW170817. Estimates: §4 densities, §5
prefactors. Settings remaining: J, ρ (or E_core/T), line-tension
tuning for ξ, disclination un-confinement, P-frame-dyn C2+C3 whole.
**Advance:** C1's kinematic half is now ontology-internal — crystal
*can* carry independent incompatible DOF without new fields; fork
sharpens to: torsion-cheap vs curvature-confined, and cone/gauge
both wrong-kind. Next attack if any: disclination screening pairs
(dipoles = dislocation-like) and whether screened curvature waves
can be TT — expect shear cone again. Do not reopen density-ratio/
averaging routes.
