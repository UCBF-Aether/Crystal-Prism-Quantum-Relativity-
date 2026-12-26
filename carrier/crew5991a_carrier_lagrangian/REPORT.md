# Crew 5991A — Construct the light carrier (hybrid gauge + phase-tick)

**Grade: PARTIAL** (per preregistered bars in `PREREG.md`)
**Number: explicit Lagrangian constructed; ω = c_ph|k| with c_ph² = K/ρ,
2 transverse polarizations, m_γ = 0 exactly, κ = 2 exactly as consequence
— conditional on named premises below. All script checks PASS, rerun identical.**

Script: `crew5991a_carrier_lagrangian.py`, log `run.log`.
SOLVED/STATUS not edited. Ledger unchanged.

## The construction

Fields: gauge potential A_μ (Cartan/frame sector, Crew 509), phase/clock
field θ defining the medium foliation (tick), charged current J^μ.
Medium-rest-frame Lagrangian:

    L = (ε_m/2) [ E² − c_ph² B² ] − ρ_q φ + J·A,
    E = −∇φ − ∂A/∂t,   B = ∇×A,   c_ph² := K/ρ.

Covariant reading: Maxwell action on an optical metric whose null cone is
set by the tick, equivalently constitutive product ε_m·μ_m = ρ/K.
Coupling −A_μJ^μ. Equations of motion: Gauss ∇·E = ρ_q/ε_m,
Ampère–Maxwell ∇×B = (1/c_ph²)∂E/∂t + μ_mJ, Faraday ∇×E = −∂B/∂t,
∇·B = 0. Polarization is supplied by the gauge sector (4−1 gauge−1 Gauss
= 2 transverse, 0 longitudinal propagating); propagation speed/tick is
supplied by the phase sector √(K/ρ), the compressibility definition.
This is exactly the hybrid carrier Crew 5988A named but did not build.
Known-form honesty: the action is Maxwell-in-a-medium / optical-metric
EFT form; the CPQR content is the tick identification and sector split,
not new field-theory mathematics.

## Verified (script, T1–T7)

- **T1 Dispersion:** ω = c_ph|k| exact over 200 random k × 2 polarizations
  (max err 1.1e-14); mass intercept 0 — massless, not tuned small.
- **T2 Modes:** 2 transverse propagating; longitudinal eigenvalue exactly 0
  (gauge/constraint). θ nondynamical (no kinetic term) adds 0 modes.
  Dynamical θ would add a propagating scalar (3 total) — excluded variant,
  quantified in script.
- **T3 Gauge invariance:** F[A+dλ] = F[A] numeric (err 1.1e-10 finite-diff);
  no A² term, so Crew 334 photon-mass bound is satisfied identically.
- **T4 Coupling:** −A_μJ^μ, charge coupling, current conservation required
  by gauge invariance; no direct mass-energy coupling at this order
  (distinct from GW sector, per 5988A coupling argument).
- **T5 κ consequence:** κ_t = 1 (clock, anchored 5987A), κ_s = ρc_ph²/K = 1
  exactly (rational), κ = 2; menu 7/4 (−12.5%) C44, 5/2 (+25%) C11;
  Sun-limb deflection 1.7496″ as consequence only, never selector.
- **T6 Impedance audit:** varying Z = √(μ_m/ε_m) over 0.1–376.73 at fixed
  product ε_mμ_m = ρ/K leaves speed and κ unchanged exactly. Product is
  fixed by tick premise; ratio Z is a free setting (α-side, consistent
  with gauge bridge Crew 5990B: architecture fixes structure, not α).
- **T7 Flags (reported, not hidden):** (i) GW speed — literal shear-phonon
  √(C44/ρ) is √3/2 = 0.866 of tick speed, a 13.4% c_g ≠ c_EM split excluded
  by GW170817; construction requires GW propagation set by frame/tick
  (Crew 509 c_EM/c_g = 1), transverse displacement supplying polarization
  occupation only. (ii) Anisotropy — κ = 2 uses hydrostatic strain reading;
  Crew 5988C anisotropic strain-optic κ_eff = 1.214 is NOT resolved by
  this construction.

## Honest labels

- **Derived (given premises):** dispersion, polarization count, masslessness,
  gauge invariance, κ = 2 consequence, impedance independence.
- **Anchored:** FCC ratios C11:C12:C44 = 2:1:1, K = 4/3 C44; κ_t = 1;
  photon 2T/0L; Crew 509 frame photon, Crew 205b GW occupation (cited).
- **Settings/premises remaining (named exactly):**
  - **P-tick:** c_ph² = K/ρ posited as identification, not derived from
    architecture. This is 5988A's P1 made explicit and mechanical
    (travel time = cells × tick), but still a premise.
  - **P-clock:** θ nondynamical foliation by constraint. A dynamical phase
    field adds a scalar mode and reopens Crew 314/334 issues; why θ is
    constrained is not derived here. (Metric reading: tick cone defines
    local light cone; constitutive reading: medium rest frame. Choice
    between readings is part of this premise.)
  - **P-Z:** impedance ratio free (α-side setting).
  - **P-strain:** hydrostatic strain reading for κ_s (5988C caveat).
  - **P-GW:** GW speed from frame/tick, not shear phonon.

## Verdict

Not SUCCESS: P-tick and P-clock are posited, not forced from architecture,
so κ = 2 remains conditional — now on an explicit, checkable carrier
instead of an open sector choice. Not NOT-SOLVED: the hybrid carrier
exists as an action with correct dispersion, polarizations, masslessness,
charge coupling, no extra modes, and κ = 2 exact as consequence; the
transverse objection stays removed (5988A) and Crew 334's bound is met
identically. Premise count went from one vague P1 to five named, separable
premises, each independently attackable.

Upgrade paths: derive tick c_ph² = K/ρ from crystal phase stiffness/density
definitions in architecture; derive θ constraint from frame sector;
resolve 5988C anisotropy (strain-optic tensor) so κ_s = 1 survives
anisotropic reading; frame equation giving GW tick speed.
