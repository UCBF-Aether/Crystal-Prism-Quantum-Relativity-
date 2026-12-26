# Crew 5992B — P-strain anisotropy resolve

**Grade: PARTIAL** (per PREREG.md bars). **Number: κ = 2 exact, dk = 0,
all orientations — conditional on one newly named premise P-frame
(spatial factor from frame/tick, strain-optic coupling A = 0). Corrected
tensor response does NOT restore 2: κ = 1.287 (conjecture 9/7, −35.6%).**
Ledger untouched; SOLVED/STATUS not edited.

Script `crew5992b_anisotropy_resolve.py`, log `run.log` (5988C solver reused).

## Bridge steps used (explicit premises/labels)
- **GR bridge step 4** ruler/hydrostatic κ_s = ρc²/K — the contested step;
  **step 7** γ = κ_s; **step 8** n = (1+κ_s s)(1+κ_t s); steps 1–2 anchored
  1/r profile and clock κ_t = 1. Cassini γ bound from GR bridge numeric checks.
- **Gauge bridge step 7** photon = unbroken Q generator, Cartan/frame sector,
  2 gauge polarizations (not elastic shear); step 8 α setting (impedance side).
- **Thermo bridge step 2** sector speed c_s is a setting; step 7 photon
  2-polarization branch. Neither fixes strain coupling.
- 5991A scalar constitutive product ε_m μ_m = ρ/K; 5988C strain tensor E(n).

## Route B — bypass: tension dissolved, premise relocated
5991A's Lagrangian contains scalar constitutive ε_m, μ_m only — no
Δε_ij(ε_kl) strain-optic term. If spatial factor (1+s) comes from the
frame/tick optical metric (gauge step 7 carrier) rather than cell-count
strain, then 5988C's tensor simply does not enter Maxwell's equations:
κ = 1 (clock, GR step 2) + 1 (frame) = 2 exact, γ = 1 (GR step 7),
dk = 0, Sun limb 1.7496″, orientation-independent. This also matches
5991C's zero-birefringence prediction.

Honest boundary: this is **not forced**. (i) Original κ_s mechanism
(cell count, 5987A/GR step 4) is dead under anisotropy — cell-count
spatial contribution is exactly 0.000000 over 384 orientations (total
derivative, 5988C), bulk rescale included. Bypass abandons that mechanism;
κ_s = ρc_ph²/K survives only as algebraic identity, not strain magnitude.
(ii) Gauge invariance does not forbid Δε_ij E_iE_j coupling; cubic symmetry
allows p11, p12, p44. A = 0 is sector-separation premise, not theorem.
(iii) If frame base gives κ = 2, generic coupling shifts γ−1 = A·(2/7)
(GR step 7), so Cassini bounds |A| < 1.5e-4 — A must be essentially exact
zero, a sharp named setting. **P-strain is replaced by P-frame**, separable
and attackable, not eliminated.

## Route C — corrected response: fails exact, coefficients relocated
- **C1 photoelastic, bulk ID** (ρc² = K = 4/3 C44 rescale of 5988C unity
  response): spatial 0.287 ± 0.009 (conjecture 2/7), κ = 1.287
  (conjecture 9/7), −35.6%, Sun 1.126″. Reaching spatial 1 needs
  photoelastic A = 3.48 (conjecture 7/2), fitted setting, with birefringence
  mean |dk| = 0.085, Sun split 0.074″ — excluded-style signature vs bypass dk=0.
- **C2 volumetric scalar** κ_s = β·W[−trE]: deflection-weighted
  W = 0.573 ± 0.018 bulk ID (conjecture 4/7; transverse 0.430, conjecture 3/7).
  Required β = 1.745 (conjecture 7/4), a named setting, orientation spread
  ±3% remains (κ not exact per orientation).
- **C3 tick EOS** c_ph² = K(ρ)/ρ: β = −(Γ−1)/2, Γ = dlnK/dlnρ, requires
  Γ = −2.49 (conjecture −5/2) — bulk modulus collapsing under compression,
  no architecture premise supplies it; Γ = 0,1,2 give κ = 1.287, 1.000, 0.713.
  Note Γ = 0 reproduces C1's 9/7 — same volumetric physics, not independent.

## Verdict
Anisotropy tension is **dissolved conditional on P-frame**, not derived:
carrier bypasses strain-optic tensor iff sector separation A = 0 and frame
supplies spatial factor. Every strain-coupled correction misses 2 by
35%+ or relocates coefficient to A = 7/2 / β = 7/4 / Γ = −5/2 settings
(conjectures labelled). Upgrade path: derive A = 0 from frame/Cartan
sector structure (gauge step 7) — e.g. show constitutive product depends
only on tick scalar θ, not displacement strain — or derive P-frame spatial
factor from tick geometry. Either removes the named premise; until then
κ = 2 remains conditional, now with anisotropy caveat converted to one
sharp, bounded premise (|A| < 1.5e-4 by Cassini if frame base holds).
