# Crew 5995A — independent frame dynamics from E8→4-plane projection

**Grade: PARTIAL — projection supplies independent kinematic variables
(not determined by displacement), but does NOT derive a dynamical
massless spin-2 h. Two new named premises replace the vague gap:
P-identification (J: internal→physical) and P-kinetic (massless
Fierz–Pauli kinetic term). Ledger untouched.**
Script `crew5995a.py`, `run.log`, 12/12 checks pass, deterministic.

Prior: 5994A conditional theorem (P1 dynamical massless spin-2 +
P3 emergent LI ⇒ α_disformal=0, κ=2), countermodel 1 composite
h=sym(∂u); 5994B background 1 scalar, response channels 2–3,
P-response A=0; 5993A no invariant direction, signature (8,0,0),
E9 grading candidate. Bridges: GR steps 2–4 clock/ruler frame,
7–8 γ=κ_s, n=1+2s; gauge step 7 photon frame sector.

## What projection actually gives (script-checked)

- **Tilt variables exist and are independent of u.** Rank-4 projector
  P in R⁸, Grassmannian Gr(4,8) tangent dim **16** exact (36 sym
  coords − rank-20 constraints), = off-diagonal block B (4×4).
  Equivalently 8D displacement splits u∥(4) + phason w⊥(4):
  quasicrystal elasticity's independent phason field. B/w are not
  functions of physical displacement — independence is kinematically
  real, not assumed.
- **TT modes are not composite.** Composite image {sym(k⊗ξ)} is
  4-dim (the gauge orbit) inside h-space 10; e+, e× are TT and
  orthogonal to every composite. If h were an independent field,
  its 2 helicities could not be ∂u in disguise — 5994A's fork is
  a genuine either/or, decided by dynamics, not kinematics.

## Why it still does not derive h (three blocks)

1. **No canonical h from B — P-identification.** Under
   SO(4)_phys×SO(4)_int, B transforms as (4,4); orbit of generic B
   spans all 16, no invariant subspace, hence no canonical
   symmetric part. Extracting h (10) + frame rotations (6) requires
   an identification J: internal→physical, breaking to diagonal
   SO(4). Script: same B, J=I vs J=diag(1,1,1,−1) give different h
   (|Δh|=1.87). Nothing in E8/staircase supplies J (cf. 5994B:
   invariant tensors = 1 scalar; 5993A: no invariant direction).
   J is a setting, or must be derived from the specific H4
   projection geometry — not in record.
2. **Phason metric is second order.** Induced metric on tilted
   slice g = I + (∇w)ᵀ(∇w): linear term exactly 0 (script scaling
   |g−I|/ε → 0). The honest projected-geometry route gives 4 scalar
   phasons and NO linear spin-2 — a countermodel, not a derivation.
3. **Kinematics ≠ dynamics — P-kinetic.** Identical projection
   data are compatible with five dynamics: composite acoustic
   (DOF 3, +15.47% split), massless FP h (DOF 2 = 10−4 gauge−4
   constraints), massive spin-2 (DOF 5), auxiliary h (DOF 0),
   phason scalars (DOF 4). Projection/staircase contain no kinetic
   term, no masslessness, no Bianchi constraints, and signature is
   (8,0,0) Euclidean (5993A) — diffeomorphism gauge h→h+∂ξ+∂ξ is
   imported with the Lorentzian frame, not read off the lattice.
   Cell relabeling ≠ spacetime diffeomorphism until J + foliation
   identification (5993A premises) are granted.

## Meaning / sharpened fork

5994A P1 splits into three independently attackable premises:
**P-identification** (derive J from H4 projection geometry),
**P-kinetic** (derive massless FP kinetic term + gauge from
statistical vacuum / thermo bridge, not posit it), **P3 emergent
LI** (5994C: averaging/RG cannot do it; only spin-2 identity
forces α=0). Grant all three and 5994A's theorem closes κ=2,
α=0, same cone. Deny any and a countermodel above satisfies every
bridge premise. Prediction unchanged: pure ±2 GW polarizations,
zero vacuum birefringence, κ=2; extra polarizations or cone split
kill the route. Honest label: independence of tilt/phason variables
DERIVED (kinematics); independent dynamical spin-2 frame NOT
derived. No ledger move.
