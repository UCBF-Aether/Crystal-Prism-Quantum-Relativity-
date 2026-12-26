# Crew 5998C — Local Lorentz invariance from consistency / no extra modes?

**Grade: PARTIAL — LI NOT derived from unitarity + stability + gauge
closure + no-extra-modes added to architecture premises; proven a
setting relative to those premises, minimal extra premise identified
(P-LI = P-frame-dyn C2 / P-TEGR T2, or equivalent forms). Ledger
untouched; SOLVED/STATUS not edited.** Script `crew5998c.py`,
`run.log`, stdlib only, exact rational arithmetic where stated,
rerun identical.

Read: 5997A (TEGR coefficients not from FCC energetics; selector =
local Lorentz invariance, null dims diffeo 3 / Lorentz 1, ray
(1,2,−4)), 5997B (counts do not select; selector is consistency
principle = C2+C3 in torsion language), 5997C (P-TEGR T1+T2+T3
minimal, setting concentrated in T2 ray; special NGR subclasses
evade particular extra modes), 5994A (conditional Weinberg/Deser
theorem: P1 massless spin-2 + P2 interaction + P3 emergent LI EFT
⇒ single cone, α_disformal=0, κ=2; gaps P1, P3).
Imported known science, credited, not CPQR mathematics:
Hayashi–Shirafuji new general relativity, Einstein-aether /
khronometric / k-essence scalar-tensor EFTs, Weinberg/Deser.

## The dimension argument (script S1, S3)

Coefficient space (a,b,c) is 3-dimensional (5997B: determinant 1/4
≠ 0, one free coefficient per torsion channel). The TEGR/LI ray
(a,b,c) ∝ (1,2,−4) is 1-dimensional: **codimension 2**. Script S3
verifies exact: the Lorentz-invariance conditions
M(a,b,c)·g_Lorentz = 0, as linear equations in (a,b,c), have
**rank exactly 2**. Selecting LI therefore requires 2 independent
*equality* conditions. The consistency package supplies none:

- **Stability = inequalities.** Sector coefficients
  (2a+b, 2a−2b, 2a+b+2c) (5997A S1) must be > 0: an open 3D cone.
  Script S1: stable point (½,0,0) has sectors (1,1,1), and all
  27/27 perturbations by ≤1/10 per coordinate stay stable. An open
  cone cannot be cut to a codimension-2 ray by more inequalities
  of the same kind. Worse, the TEGR ray is *outside* the stability
  cone (sectors (1,−½,−1), indefinite in either sign, 5997A) — so
  crystal-form stability does not merely fail to select LI, it
  excludes the LI point on those variables.
- **Unitarity = sign conditions.** Ghost/tachyon freedom is
  positivity of kinetic/mass quadratic forms: again open
  inequality regions in EFT coefficient space, with explicit
  LI-breaking inhabitants (S2 below).
- **Gauge closure = 0 equations.** Script S3: all 15 Lorentz
  generator commutators lie in so(1,3) — the algebra closes for
  every (a,b,c), including LI-breaking ones. Closure of the
  algebra is not invariance of the action. Diffeo invariance
  M·g_diffeo = 0 holds at all 10 sampled (a,b,c) (stable, generic,
  subclass, random): diffeo gauge structure imposes **0 equations**
  on coefficients (5997A S5 null dim 3). Lorentz *action*-invariance
  holds on ray scalings only and fails at every sampled off-ray
  point, including the stable point (½,0,0).

## Countermodels (script S2)

Consistency + architecture premises are satisfied with LI broken,
so they entail neither LI nor its negation:

1. **Disformal/acoustic scalar.** Photon cone c=1 plus healthy
   scalar with c_s²=3/4 (the crystal shear branch), diffeo-covariant
   action with preferred foliation u^μ (5991A P-clock), Maxwell
   sector included. Script: ω²=c_s²k²+m² > 0 and Hamiltonian form
   eigenvalues (ω²,1) > 0 at k²=0,1,100,10000 — real frequencies,
   positive energy, canonical quantisation unitary, diffeo + U(1)
   gauge algebras close. Cone ξ=√3/2=0.866025, ξ−1=−0.133975:
   local LI broken. Gravitational analogues with nonempty stable,
   ghost-free, LI-breaking parameter regions are standard imported
   EFTs (Einstein-aether, khronometric, k-essence scalar-tensor),
   credited, not script-derived.
2. **Epsilon model.** c_s²=1−2e-16: ξ−1=−1.11e-16, passes the
   GW170817 bound |ξ−1|<1e-15, Hamiltonian still positive, LI
   still broken. Observation + consistency give an *inequality*
   |ξ−1|<bound, never ξ=1 exact. Same for Cassini-type bounds
   (5997C: ε⊥≲4e-5 where γ deviation is O(ε⊥)).

## No extra modes (script S4)

Rank/nullity of the linearised quadratic form M(k), k=(2,1,0,1),
exact: TEGR ray rank 6, nullity 10 (= 4 diffeo + 6 Lorentz gauge);
stable (½,0,0) and generic (1,0,0) rank 12, nullity 4 (diffeo
only); subclass point (¼,½,−9/10) rank 9, nullity 7 — special NGR
subclasses evade some extra modes (5997C caveat, reproduced).

- Within the quadratic-torsion family, "antisymmetric tetrad sector
  is pure gauge" ⟺ M annihilates the Lorentz subspace ⟺
  (a,b,c) ∝ (1,2,−4) (S3 + 5997A S5). So sector-restricted
  no-extra-modes is **equivalent in strength to T2/C2**, not a
  derivation of it. It supplies exactly the 2 equalities of S3
  because it *is* the LI premise in mode language.
- Global no-extra-modes is false in CPQR architecture itself:
  3 acoustic branches, gauge sector, defects, thermo modes are
  extra modes beyond the graviton (5994A/5996/5990C). Restricting
  the demand to the frame sector is a new premise, not in record.

## Minimal premise

LI remains a **setting** relative to architecture + consistency
premises. Minimal extra premise, any one of these equivalent-strength
forms (each supplies the 2 equality conditions; dropping it reopens
the S2 countermodels):

- **(i) P-LI:** independent tetrad action invariant under local
  Lorentz rotations (= P-frame-dyn C2, 5995C / P-TEGR T2, 5997C).
- **(ii)** Antisymmetric tetrad sector pure gauge / exactly 2 frame
  DOF within the quadratic-torsion family (equivalent to (i), S4).
- **(iii)** 5994A P1+P3: interacting massless spin-2 frame +
  emergent LI EFT; Weinberg/Deser (imported) then force single
  cone, α_disformal=0, κ=2.

No weaker consistency condition was found: inequalities
(stability/unitarity/observational bounds) and algebra closure
(diffeo 0 equations, Lorentz algebra always closed) cannot fix a
codimension-2 ray.

## Honest labels / caveats

Derived/script-checked: stability cone openness (27/27
perturbations), TEGR indefiniteness restated, countermodel
dispersion/Hamiltonian positivity and ξ values incl. epsilon model,
Lorentz algebra closure (15 commutators), diffeo invariance at 10
sampled points, Lorentz invariance ray-only, rank-2 equality count,
M(k) rank/nullity table (10/4/4/7).
Imported/anchored: NGR family and extra-mode spectrum,
Einstein-aether/khronometric/k-essence healthy LI-breaking regions,
Weinberg/Deser, GW170817/Cassini bounds, FCC menu via 5997.
Caveat stated plainly: full nonlinear ghost classification of every
NGR subclass is imported literature, not re-derived here. A claim
that NGR-internal ghost-freedom *alone* selects the ray would be a
new theorem to prove, not an architecture premise in record — and
it would still grant T1 (independent tetrad) plus restriction to
the quadratic-torsion family as premises, so LI would remain a
setting relative to architecture proper. Settings remaining:
P-LI/C2/T2 (now proven minimal in equality count), T1/C1, T3/C3
universal coupling, G overall scale. Do not reopen averaging/RG
(5994C), density-ratio (5993C), defect kinematics (5996), or
counting (5997B) as LI-selection mechanisms without new ingredient.
