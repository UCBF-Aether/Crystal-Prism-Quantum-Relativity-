# CPQR v4.1 — The Theory With Zero Holes (DRAFT — NOT ADOPTED)

**Rewritten 2026-12-09 from the aether research and all 317 crews,
under Cory's order: "No, you build the theory with zero holes by
filling them with what it needs." This document SUPERSEDES the
v4.1 map draft built earlier today (2026-12-09 08:32, 11 holes,
a map not a solution). That draft is replaced, not edited — its
hole list is the list this version fills. Status: working draft
for Cory's verdict. NOT adopted. NOT SOLVED as a version. A new
version is adopted only on a SOLVED verdict AND Cory's go.**

**What v4.1 is:** a bottom-up construction with ZERO HOLES. Every
hole the data left open is filled with what it needs — and a
"fill" is an explicit POSTULATE / INPUT, counted and stated as
such. Never a derivation pretended, never a label ("friction",
"mechanism TBD") papered over a gap. The one-axiom claim is
GONE: the theory is complete because every needed ingredient is
explicitly postulated. The count is **1 axiom + 15 postulates =
16 inputs**, listed in full at the end. If the theory needs
something, it says so and counts it.

**What v4.1 is built from:** (a) the aether research — every
piece that worked, all in one place
(`research_notes/aether-pieces-that-worked-20261209-1333/report.md`,
24 worked pieces, 14 eras, with sources); (b) all 317 crews, the
rotation-curve audit (2026-12-09), and the verified galaxy side
(v3.1). The rule the research gives the rebuild: **take the
FORMULAS, not the mechanisms.** The elastic solid, the vortex
cells, the condensed aether, the stationary frame all failed.
The formulas lived. This document takes the formulas.

**What v4.1 is not:** it does not DERIVE what it postulates.
Nothing in the postulate list is claimed as a derivation. The
fills are honest about what they are: the theory needs a length,
so it postulates one; it needs charge, so it postulates it; it
needs a mass-giving condensate, so it postulates one on the
verified Higgs precedent. The cost of zero holes is 16 inputs.
The document states the cost on every page.

**The TOE computes end-to-end** — see `cpqr_v4_1_toe.py`, which
recomputes every number live and prints the theory as it
computes, including the postulate list and the filled holes.

## Layer 0 — The axiom

**The aether is spacetime.** (Cory, 2026-12-07: "No wonder we
are off a bit, aether is the true spacetime. I thought you
built OUR aether field theory, not bolt an aether vortex onto
something that is fundamentally nothing.")

One field. The aether is not a thing IN space; it IS the space.
The vortex is not a thing IN spacetime; it is a defect OF
spacetime. That is the whole axiom, and everything below is
built on it and nothing else.

**No preferred frame, ever.** Michelson–Morley (1887) found
less than 1/20–1/40 of the expected 0.40-fringe shift; modern
limits are ~1e-18. No preferred frame has ever been detected.
The theory's aether is Einstein's 1920 sense — a dynamical
medium with no velocity vector (Leiden, 5 May 1920: "space
without ether is unthinkable," a medium "devoid of all
mechanical and kinematical qualities, but [which] helps to
determine mechanical (and electromagnetic) events") — not a
stationary substance. Lorentz invariance is respected (verified
to ~1e-18; no violation found).

**Simulation framing (Cory, 2026-11-30):** the aether is the
hardware the code runs on; masses are settings in the code;
light is the signal in it. This framing is carried as the
architecture of the theory, not as a derivation — it states
what kind of thing each layer is.

## Layer 1 — What the aether is made of

**Status: DERIVED structure + POSTULATE P1.**

What the data constructs:

- **E8 shell geometry (DERIVED, 2026-11-19, 31/31 verified):**
  11 shells, radii (0.2814, 0.3249, 0.5257, 0.7255, 0.7435,
  0.8507, 0.9867, 1.0000, 1.1920, 1.2030, 1.3764),
  multiplicities 8, 6, 6, 24, 12, 6, 24, 24, 8, 12, 6
  (136 nonzero projections of 240 roots). W = 0.5017
  (std of ln r_shell). E8 derives accelerations and densities
  — never length. The geometry is scale-free: it gives the
  ratios, never the size.
- **The voxel picture (Cory, 2026-12-09)** names the unit:
  space is made of voxels — the lattice cells, size = a.
  It does not derive the unit. Voxel size IS the a hole —
  and the hole is filled below, not left open.

**P1 — THE FUNDAMENTAL LENGTH (postulate).** a = 1.372937e-15 m
is POSTULATED as the voxel size, the theory's fundamental
length. **The research gives no derivation of a length scale**
— no worked aether piece supplies one, and the document says
so. The E8 rhymes (sqrt(3/8)·a = 0.84075 fm vs the proton
charge radius 0.841 fm; 11/8 = 1.375 vs r_11 = 1.3764;
(1/alpha)/100 = 1.37036) are consistency notes, NOT
derivations. **a_branch = 0.2934 m is REJECTED as the fill:**
it is WEAKENED (Crew 202, longitudinal-mode conflict),
conditionally excluded under the voxel picture (Crew 314:
branch tick 0.98 ns is 3.96e9× longer than the shortest
measured interval, 247 zs), and catastrophically excluded as
a light carrier (Crew 317: even 1 GHz radio is 1.96× above
its cap; a branch lattice carries only photons below
~511 MHz). The branch is kept in the document only as a
DERIVED ALTERNATIVE, solved live in the script, so the
rejection is checkable — not as a live candidate.

## Layer 2 — The vortices

**Status: POSTULATES P14 + P15 (the premise is now counted).**

- **P14 — GAMMA, the circulation quantum (postulate).**
  Gamma = V·a is POSTULATED as the vortex strength (Crews
  200/201: Gamma was a premise, never a result). Gamma_0 =
  V·a = 3.212673e-10 m²/s at target a. No CPQR-native
  quantization condition exists on disk — the postulate
  counts that absence instead of hiding it.
- **Circulation mass m\* = h/(V·a) (DERIVED from P14 + P1).**
  m\* is a parameter defined by the postulated (Gamma, a),
  not an established constituent mass (Crews 197, 200/201).
  At target a: m\* = 2.062479e-24 kg. At branch a:
  m\* = 9.650608e-39 kg.
- **P15 — VORTICES ARE TOPOLOGICAL DEFECTS, TRANSVERSE ONLY
  (postulate).** Vortices are topological defects OF the
  aether (winding gives the integer — the discreteness Crews
  200–201 sought), and the aether's mechanical modes are
  TRANSVERSE ONLY. Precedent: Helmholtz vortex dynamics
  (1858, verified in fluids and superfluids) for the vortex
  mathematics; Fresnel's transverse light for the transverse
  restriction. Crew 204 withdrew the defect framing as a
  DERIVATION — so it is a POSTULATE here, counted, not a
  derivation claimed. **Cost:** the longitudinal mode is
  absent by postulate. That is what resolves the GW-sector
  conflict (Layer 9): there is no longitudinal mode to
  conflict with the transverse one. Kelvin's vortex ATOM
  (1867) FAILED as a theory of matter — the document does
  NOT rebuild from it; vortices here are defects of the
  aether, not atoms.

## Layer 3 — The galaxy layer (VERIFIED — do not touch)

This is the layer the data DOES construct. It is verified,
audited (2026-12-09), and kept unchanged from v3.1. No new
postulate is needed here.

- **a0 (DERIVED, E8, 31/31):** cosmic a0 = 1.043442e-10 m/s².
  Local a0 = 1.1375e-10 m/s² is a different quantity.
- **Sigma (DERIVED):** Sigma = (a0/G)(136/240) =
  0.885911331525403 kg/m². Sigma·a0 = 9.243971e-11 Pa.
- **tau and Omega0 (DERIVED):** tau = V/a0 = 2.242578e15 s;
  Omega0 = a0/V = 4.459154e-16 Hz.
- **Capacity (DERIVED):** J_cap = (4π/7)·Sigma·sqrt(a0)·
  R^(7/2). J_cap(a_target) = 1.557806e-57 J·s. J_cap = ħ at
  R_hbar = 4.577924e-09 m.
- **Vortex law (VERIFIED):** V² = V_bar² + V_v²,
  V_v = V_f(1 − exp(−(R/r0)^β)), β = 0.887 DERIVED (v3.1),
  β = 0.9 measured (v3.0). Turn-on exponent 2/7 DERIVED from
  the R^(7/2) capacity; measured 0.28 ± 0.03. Turn-on
  V_v/V_f: 0.6321 at R/r0 = 1, 0.7071 at 1.2605, 0.7644 at
  1.5151.
- **Gas Law (FROZEN, VERIFIED):** log10(r0) = −0.015 +
  0.682 log10(R_HI) + 0.157 log10(R_disk) − 0.318 gasfrac.
  Sample (R_HI = 10 kpc, R_disk = 3 kpc, gasfrac = 0.5):
  r0 = 3.827 kpc.
- **Derived r0 (DERIVED, Crew 138, SOLVED with caveats):**
  r0 = (G I1 V/a0^(3/2))^(2/7); I1 = M\*·<R>\* +
  M_gas·<R>gas; <R>\* = 2 R_disk; <R>gas = k R_HI; k from
  Sigma(R_HI) = 1 Msun/pc² (small-h branch). Sample galaxy:
  I1 = 6.580e10 Msun·kpc, r0 = 5.385 kpc. Derived r0 ties
  the fitted Gas Law within 0.5 pp on all six legs (SPARC
  11.44/18.04, pooled OOS 16.11/25.22, PROBES 15.49/23.42).
- **BTFR (VERIFIED):** V_f^4 = G M_bar a0.
- **The 27 fallback galaxies (STATED DOMAIN LIMIT, not a
  hole):** 27/171 SPARC galaxies have NO branch solution
  for k and fall back to k = 2/3. Crews 144–146 and 309 all
  failed to close them; Crew 309 showed no mechanism-stated
  HI profile family covers all 27 with k in [0.63, 1.50].
  The fill here is to state the fallback as a LIMITATION of
  the derived r0 — the theory's r0 law is the derived form,
  and the 27 are its stated domain limit. (Crew 144/145
  variant scores are VOID — wrong dict key, k never applied.)
- **The 19 red low-gas galaxies:** keep their NFW halo (one
  free M200 each, Dec 3 relaxation) — stated as-is, not a
  general dark-matter component. Median 8.41% → 3.29%.

### Audited scores (audit 2026-12-09, CF4 + SA-v3, median / mean-of-medians)

| Set | Gas | Zero-knob | MOND |
|---|---|---|---|
| SPARC (β=0.9) | 11.92/18.30 | 11.08/18.24 | 11.83/19.21 |
| SPARC (β=0.887) | 11.85/18.27 | 11.13/18.24 | 11.83/19.21 |
| Pooled OOS | 16.10/25.50 | **15.62/25.76** | 16.23/26.85 |
| WALLABY | 16.15/25.88 | 16.33/25.57 | 15.41/24.33 |

The clean win: pooled OOS zero-knob beats MOND on both bars
(15.62/25.76 vs 16.23/26.85). SPARC Gas ties MOND on median
and trails by 0.09 pp. MOND wins WALLABY and PHANGS (except
gas-poor PHANGS). Benchmark: 2,135 distinct galaxies;
benchmark's own runb is 3.42/4.48 — Run B 2.56/6.17, NFW
2.58/7.04, and frozen 20.60/23.38 are NOT benchmark numbers.
RAR 11.99% (NOT 11.44%). THINGS ~23%, n=5 (NOT 8.79% OOS).
Crown "tied all four" NOT SUSTAINED. Score floor ~6%; current
~11% sits ~5 pp above it, r0 scatter binding.

## Layer 4 — Masses

**Status: POSTULATES P2 + P3 (the Higgs model as the fill).**

- **P2 — C, THE ASR CONSTANT (postulate).** C = 0.3091
  (link-test, Crew 177 corrected). The (a, C) pair is ONE
  unknown (ASR degeneracy: a → λa, C → λ⁻²C leaves every
  mass unchanged) — and the fill postulates BOTH. With P1
  (a) and P2 (C), the ASR law m = C·a0·a²·r_i²/G gives
  m_e at shell 8 from the shell geometry: m = 9.109383e-31
  kg vs m_e = 9.109384e-31 kg, ratio 1.000000. The ratio is
  1.000000 BY CONSTRUCTION of the postulates — the script
  computes it live and says so. The shell geometry gives
  the RATIOS (shell 11/8 squared = 1.89448); the postulates
  give the SCALE.
- **P3 — THE MASS-GIVING CONDENSATE (postulate).** The
  theory postulates its own mass-giving condensate, modeled
  on the verified Higgs: a space-filling field with a
  non-zero vacuum value gives elementary particles their
  mass. Precedent (VERIFIED): the Higgs condensate,
  v ≈ 246 GeV, boson ~125 GeV (ATLAS/CMS, 4 July 2012,
  Nobel 2013); couplings measured proportional to mass.
  This is the closest thing in established physics to a
  literal "aether that gives matter its properties," and it
  is verified. **Cost, stated honestly:** even the verified
  Higgs leaves the Yukawa couplings as unexplained inputs
  (why the top is heavy and the electron light), and it
  explains elementary masses, not most proton mass (QCD
  binding). The theory's masses are therefore SETTINGS of
  the condensate — m_e, m_μ, m_τ (and m_p) are its
  parameters, postulated, not derived. The tau shell-11/8
  hit (1.89448, +0.038%) is a RHYME, not a derivation:
  3 of 121 shell pairs fall within 1% of tau/proton by
  chance, and it contradicts the ASR electron-at-shell-8
  calibration (Crew 315). The trapped-light route (Crew
  311) bottoms out at the a hole and is not used. The
  manifesto formula (Crew 315) is a consistency check with
  two inputs, not a derivation, and is not used as one.

## Layer 5 — c (light speed)

**Status: POSTULATE P4 (Maxwell's formula as the fill).**

- **P4 — THE MEDIUM'S CONSTANTS (postulate).** eps0 =
  8.8541878128e-12 F/m and mu0 = 1.25663706212e-6 H/m
  (equivalently Z0 = 376.730314 Ω) are POSTULATED as the
  aether's electromagnetic constants. Then c follows from
  Maxwell's own formula: c = 1/sqrt(eps0·mu0) — computed
  live in the script, ratio to the exact c ≈ 1.000000000.
  Precedent (VERIFIED): Maxwell computed c from the vacuum
  constants and agreed with Weber–Kohlrausch to ~1%;
  Hertz (1887–89) generated and detected EM waves at c.
  That is Maxwell's own move, verified. (Crew 312: deriving
  c alone proves nothing, since c is exact by SI — so the
  fill is the CONSTANTS as postulates, with c derived from
  them. Since c is exact, eps0·mu0 = 1/c² is exact, so
  deriving eps0 ⟺ mu0 ⟺ Z0 ⟺ alpha is ONE constant to
  derive — and this theory postulates it rather than
  deriving it.)
- **Cost:** the theory does not derive the medium's
  constants. It postulates them. That is P4, counted.

## Layer 6 — Lambda

**Status: POSTULATE P5 (the measured density as the fill).**

- **P5 — THE VACUUM ENERGY DENSITY (postulate).** V0 =
  ρ_Λ·c² = 5.253e-10 J/m³ is POSTULATED as the measured
  input (Ω_Λ ≈ 0.68, w ≈ −1). Precedent (VERIFIED): the
  accelerated expansion (1998 supernovae, 10–15% fainter
  than a decelerating universe predicts) + CMB flatness +
  BAO, settling on ΛCDM. **Cost, stated honestly:** the
  naive QFT zero-point sum is FAILED — it overpredicts the
  observed ρ_Λ by up to 10¹²⁰, the worst prediction in
  physics. The theory does NOT derive Lambda from zero-point
  energy, and it does NOT sum modes naively. Volovik's
  resolution (a self-sustained vacuum whose internal
  pressure cancels its energy density) is OPEN — cited as a
  candidate mechanism, marked OPEN, never as the answer.
  Evolving dark energy (DESI DR2 2025, 2.8–4.2σ) is a hint,
  not a discovery — cited as OPEN. Strain-as-Lambda models
  lose on all four probes (Crew 95); no lattice-mode
  zero-point form lands on the measured density (Crew 206).
- The vacuum density and the voxel energy are DIFFERENT
  scales: V0 per voxel = 1.3594e-54 J, 44 orders below the
  manifesto voxel energy (Crew 316). The document does not
  conflate them.

## Layer 7 — The EM sector

**Status: POSTULATES P6–P11 (each structure filled, each with
its verified precedent named).**

The EM sector was ENTIRELY MISSING — not just its scale
(Crews 312–314). Six named structures, none on disk. This
version fills all six as postulates:

- **P6 — THE EM FIELD A_μ AND MAXWELL'S EQUATIONS
  (postulate).** The field and its equations, including the
  displacement current (J_d = eps0·∂E/∂t), are POSTULATED.
  Precedent (VERIFIED): Maxwell's equations; Hertz (1887–
  89) generated and detected EM waves at c with reflection,
  refraction, diffraction, interference, and polarisation.
  Crew 205 found no photon construction on disk — so the
  field is postulated, not constructed from the lattice.
- **P7 — THE GAUGE PRINCIPLE (postulate).** The vortex
  phase is a U(1) connection. POSTULATED, not derived.
  No worked aether piece derives a gauge principle — the
  document says so. (Emergent gauge fields in ³He-A
  (Volovik 2003) are the verified precedent for gauge
  symmetry EMERGING from a quantum liquid — but emergence
  in helium is not a derivation for this vacuum, so P7
  stays a postulate.)
- **P8 — THE CHARGE CURRENT j^μ (postulate).** The charged
  matter field / charge current is POSTULATED. Precedent
  (VERIFIED): Lorentz's electron theory — the Zeeman effect
  (1896), spectral lines split in a magnetic field,
  e/m ≈ 1.6e7 emu, Nobel 1902; the Lorentz force law
  F = q(E + v×B) is standard. Lorentz's aether itself is
  OPEN/unfalsifiable (empirically equivalent to SR) — the
  document takes the electron theory, not the rest frame.
- **P9 — THE PHASE FIELD θ(x) WITH STIFFNESS K
  (postulate).** The phase field and its stiffness are
  POSTULATED. **K's value is a free parameter of this
  postulate: no on-disk principle picks it** (Crew 314:
  stiffness candidates span 42 orders at target a). The
  document states the value the theory needs — a stiffness
  consistent with a massless photon — and that K is
  otherwise unconstrained by current data. **Crew 314's
  structural result is carried, not evaded:** alpha is
  INDEPENDENT of the phase stiffness in minimal coupling
  (K sets the photon mass/penetration depth, not alpha),
  so P9 does not set alpha — P11 does. The voxel picture
  supplies a discrete phase field in form (one state per
  voxel) but does not change this structural point.
- **P10 — THE DEFECT CATALOG (postulate).** The defect
  catalog is POSTULATED, from the icosahedral angles:
  disclination angles give discrete charges including
  fractions (2π/5 → e/5, 2π/3 → e/3, π → e/2 — Crew 313).
  The angles are the STRUCTURE; the unit is still e (an
  input, P11). The defect–charge link needs a
  piezoelectric-like coupling that does not exist on disk —
  so the catalog is postulated with its densities as
  parameters, not derived. Cost stated.
- **P11 — THE COUPLING, e AS A SETTING (postulate).** e =
  1.602176634e-19 C is POSTULATED as a setting (like
  masses). Then alpha follows from the postulated
  constants: alpha = e²/(4π·eps0·ħ·c) — computed live in
  the script, ratio to the measured 1/137.036 ≈ 1.000000.
  The only computable alpha from CPQR structure alone is
  V/c = 7.8054e-04, ratio 0.1070 — 9.35× too small, no
  mechanism (Crew 313) — and it is NOT used. The closest
  mechanism-stated coupling coefficient, the voxel-neighbor
  coupling 2πV/c = 4.9043e-03 (ratio 0.6721 of alpha), has
  as its only content V/c again (its 2π factors are
  identities, E = hν — Crew 314) and is NOT used. **Cost:**
  the EM sector is postulated, not derived. The coupling
  theorem the crews sought does not exist on disk — P11
  fills the coupling with the setting, and counts it.

## Layer 8 — Light and the lattice's energy

**Status: POSTULATES P12 + P13 (the Crew 317 result as the fill).**

### Light — P12, the two-aspect postulate

- **Crew 317 (VERIFIED, 2026-12-09) — light is NOT a lattice
  wave.** The Nyquist cap E_max = h·c/(2a) = 451.5291 MeV at
  target a is verified; the Fermi 99.3254 GeV photon (GRB
  221009A) is 220.0× above it and the LHAASO 13 TeV photon is
  28,791× above it. At branch a the cap is 2.112763e-06 eV
  (510.86 MHz) — even 1 GHz radio is 1.96× above it, and
  visible light (~2 eV) is 9.47e5× above it. Dispersion
  fails the same way: with v_0 = c the 1D-chain dispersion
  predicts delays exceeding the GRB 090510 bound (0.859 s)
  by ~16 orders at 100 MeV (1.658e16×) and by more than 1×
  for every photon above ~0.8 eV (threshold 0.7726 eV).
  The a that would admit the observed photons (4.7686e-20 m
  for 13 TeV) is a FIT, not a derivation — the hole wearing
  a new shape — and it is NOT used.
- **P12 — THE TWO-ASPECT POSTULATE.** The EM field is
  CONTINUOUS (not voxelized) while the mechanical lattice is
  DISCRETE. Light is the excitation of the postulated EM
  field (P6), propagating at c = 1/sqrt(eps0·mu0) (P4).
  The voxel tick (c = a/tick) is then a postulate about the
  EM field's propagation on the voxel grid. **The Nyquist
  question, handled honestly:** a discrete field has a
  Brillouin zone too, so a voxelized EM field would face
  the same cap. The fill therefore states explicitly that
  the EM field is NOT voxelized — that is the postulate,
  and it is counted. **Cost:** the theory has two aspects —
  a discrete mechanical lattice carrying vortices and
  gravity, and a continuous EM field carrying light. The
  one-field claim is gone with the one-axiom claim. The
  document does NOT pretend the cap does not apply to a
  voxelized EM field. (Precedent for a continuous field
  living on a discrete structure: the quantum vacuum's
  fields are continuous while condensed-matter analogues
  are discrete — but the analogy is not a derivation, so
  P12 stays a postulate. The 1.73c pulse is REJECTED: it
  IS Crew 202's superluminal longitudinal mode, breaks the
  voxel light cone (1.73 voxels/tick), and is excluded as
  an entanglement mechanism by the Salart 2008 bound
  (≥10,000c, ~5,800× above 1.73c).)

### The lattice's energy — P13, the quantum-vacuum model

- **P13 — THE LATTICE-ENERGY MECHANISM (postulate).** The
  mechanism that puts energy in a voxel is the quantum
  vacuum's verified structure: zero-point energy per mode
  (½ħω), with the scale set by the postulated a. Precedent
  (VERIFIED, the strongest block in the research): the
  Casimir effect (Lamoreaux 1997, 5%, now ~1%; ~1 atm at
  10 nm), the Lamb shift (1,058 MHz; Bethe ~1,040 MHz),
  electron g−2 (Fan et al. 2023, 0.13 ppt), vacuum
  polarisation. **Cost, stated honestly:** the closest CPQR
  number is the h·c/a family — E2 = 1.446859e-10 J =
  0.9836 of the manifesto voxel energy (1.64% off on CPQR's
  own a; 0.15% only on the manifesto's input a) — with NO
  mechanism for "one photon per voxel" (Crew 316). The
  manifesto's P and a satisfy P·a⁴ ≈ h·c to 0.15%
  (0.998503) — a relation between two inputs, not a
  derivation. On-disk voxel energies sit 33–45 orders below
  the manifesto energy (Sigma·a0·a³ = 2.39e-55 J, Omega0
  zero-point = 1.48e-49 J, v_T zero-point = 1.24e-42 J);
  the vortex kinetic per voxel is 5.65e-14 J (3.84e-04 of
  the manifesto energy — the lattice's motion is too slow
  to power the voxel); the strain candidate swings by
  9.76e42× between the two a values. **The mode sum is NOT
  done naively** — the naive sum overpredicts Lambda by
  1e120, so the theory takes the measured vacuum density
  as input (P5) and the per-mode structure as the mechanism
  (P13). The two postulates are distinct and both counted.
  If every energy source were an input with no mechanism,
  the answer would be the initial condition (a setting,
  Cory's call) — P13 is the mechanism fill instead, and
  the initial condition is not needed for the energy.
- **Voxel numbers (relations, computed live):** volume
  a³ = 2.587926e-45 m³; tick = a/c = 4.579625e-24 s at
  target a (9.787343e-10 s at branch a); Nyquist cap
  451.5291 MeV at target a; manifesto voxel energy
  1.470982e-10 J at manifesto a (1.552756e-10 J at target a,
  ratio 1.05559 — the a-difference overshoot, Crew 315).

## Layer 9 — The a fork and the GW sector

**The fork, computed live.** The script solves branch a from
{circulation, v_T = c, ASR}: a_branch = 0.293417165934354 m
(derived, not asserted — the solve reproduces c at branch a,
a real check). At branch a: m\* = 9.650608e-39 kg;
link-test C = 6.767922e-30 (30 orders from O(1)). At target
a: C = 0.309119 (O(1)); m\* = 2.062479e-24 kg. The ASR
product C·a² = 5.826750e-31 m² is preserved at both — the mass
spectrum is IDENTICAL at both, so the galaxy side cannot tell
them apart.

**The fork is DECIDED in this version: target a is the fill
(P1); the branch is REJECTED.** The reasons are counted in
Layer 1 (Crew 202 conflict, Crew 314 conditional tick
exclusion, Crew 317 catastrophic cap exclusion). The branch
solve is kept live in the script so the rejection is
checkable, not asserted.

**GW sector: FILLED by the axiom (DERIVED, not a hole).**
Gravitational waves are the metric's transverse waves at c
— a consequence of the axiom (the aether IS spacetime, a
dynamical medium, GR's metric field), verified by LIGO
(2015, speed = c). The lattice's slow transverse mode
(v_T = 1.716691e-24 m/s at target a, v_T/c = 5.726e-33)
is a SEPARATE, phonon-like mode of the mechanical lattice —
a PREDICTION of the theory, not the observed GW. The
longitudinal mode does not exist (P15, transverse only),
so there is no two-speeds-two-spacings conflict: the old
map draft's GW hole is closed by P15 + the axiom, and the
document says so. **Cost:** the theory's GWs are GR's GWs
(the axiom's metric sector), not a lattice-derived wave —
and the slow lattice mode at 1.7e-24 m/s is an untested
prediction, stated as such.

### Decision matrix for a (updated from v4.0 and the map draft)

| | Target 1.372937e-15 m | Branch 0.2934 m |
|---|---|---|
| Status | POSTULATED (P1) — the fill | REJECTED (derived alternative, kept for check) |
| C | 0.3091, O(1) | 6.768e-30, 30 orders off |
| Proton rhyme | 0.03% (consistency note) | Lost (×2.14e14) |
| GW speed (transverse, lattice) | 1.7e-24 m/s (slow mode) | c by construction |
| GW speed (observed, metric) | c (axiom, LIGO) | c (axiom, LIGO) |
| Longitudinal mode | Absent by postulate (P15) | CONFLICTS (0.205–0.274 m) |
| Voxel tick vs 247 zs | 53,935× shorter (consistent) | 3.96e9× longer (excluded IF voxel holds) |
| Nyquist cap | 451.5 MeV (light is not a lattice wave, P12) | 2.1e-6 eV (no visible light) |
| Voxel photon cap (317) | EXCLUDED as lattice-wave carrier; filled by P12 | EXCLUDED catastrophically |

## The postulate list — 1 axiom + 15 postulates = 16 inputs

| # | Postulate | What it fills | Verified precedent | Cost |
|---|---|---|---|---|
| AXIOM | The aether IS spacetime (one dynamical field, no velocity vector, no preferred frame) | The foundation | Einstein 1920/GR (verified) | — (the axiom) |
| P1 | a = 1.372937e-15 m (fundamental length / voxel size) | a | None — no research piece derives a length scale | E8 rhymes are consistency notes only |
| P2 | C = 0.3091 (ASR constant) | The mass scale (with P1) | ASR law (derived form; scale calibrated) | Ratio to m_e is 1.000000 BY CONSTRUCTION |
| P3 | Mass-giving condensate (Higgs model); masses are its settings | Masses | Higgs v ≈ 246 GeV, boson 125 GeV (2012, verified) | Yukawa couplings unexplained inputs; not most proton mass |
| P4 | eps0, mu0 (Z0 = 376.73 Ω) as the medium's constants; c = 1/sqrt(eps0·mu0) follows | c | Maxwell c from constants (~1%); Hertz 1887–89 | Constants not derived |
| P5 | V0 = 5.253e-10 J/m³ (measured vacuum density) | Lambda | 1998 SNe + CMB + BAO (Ω_Λ ≈ 0.68) | Naive zero-point sum fails by 1e120 — not used |
| P6 | EM field A_μ + Maxwell's equations (displacement current) | EM structure 1/6 | Maxwell/Hertz (verified) | Field postulated, not constructed from lattice |
| P7 | Gauge principle (U(1) connection) | EM structure 2/6 | Emergent gauge in ³He-A (Volovik, verified as analogue) | Postulate, not derivation |
| P8 | Charge current j^μ / charged matter field | EM structure 3/6 | Lorentz electron theory; Zeeman 1896 (Nobel 1902) | Lorentz's rest frame NOT taken (OPEN) |
| P9 | Phase field θ(x) with stiffness K | EM structure 4/6 | Voxel picture (discrete phase field in form) | K is a free parameter; no principle picks it |
| P10 | Defect catalog (icosahedral angles; e/5, e/3, e/2) | EM structure 5/6 | Defect angles (Crew 313, structure only) | Unit is e (P11); densities are parameters |
| P11 | e as a setting; alpha = e²/(4π·eps0·ħ·c) follows | EM structure 6/6 (coupling) | e, eps0, ħ, c all measured | Coupling theorem does not exist on disk |
| P12 | Two aspects: EM field continuous, mechanical lattice discrete | Light / Nyquist cap | Continuous fields on discrete structures (analogy, not derivation) | One-field claim gone with one-axiom claim |
| P13 | Lattice-energy mechanism: zero-point per mode (½ħω), scale set by P1 | Lattice energy | Casimir, Lamb shift, g−2 (verified) | h·c/a is 1.64% off; no "one photon per voxel" mechanism; no naive mode sum |
| P14 | Gamma = V·a (circulation quantum) | Vortex strength | None on disk (Crews 200/201) | Premise counted, not hidden |
| P15 | Vortices are topological defects; mechanical modes transverse only | Vortex nature; GW conflict | Helmholtz vortex dynamics (1858, verified); Fresnel transverse light | Longitudinal mode absent by postulate |

**What could NOT be filled (honest remainder):** nothing is left
as an open hole under the fill-as-postulate rule — every hole
from the map draft is filled above. What remains is (a) the
27-galaxy DOMAIN LIMIT of the derived r0 (a stated limitation,
not a postulate); (b) free parameters inside postulates (K in
P9; the Yukawa couplings inside P3; the defect densities in
P10) — counted as parameters of the postulates, not hidden;
(c) the branch, REJECTED rather than filled; (d) the cost:
16 inputs, and the one-axiom claim is gone. If a future crew
DERIVES any postulate, the count drops by one — and the
document says which postulate each derivation would remove.

## Falsification criteria (v4.1)

- If a derivation of a is found, P1 becomes derived and the
  count drops to 15 inputs.
- If the EM field is shown to be voxelized AND the Nyquist
  cap applies to it, P12 fails — the light layer breaks, and
  the theory must supply a new account of light.
- If a longitudinal GW mode is observed, P15 fails.
- If the phase stiffness K is measured and contradicts a
  massless photon, P9 fails.
- If a CPQR-native quantization condition for Gamma is found,
  P14 becomes derived.
- If a vacuum-energy form lands on the measured density, P5
  becomes derived.
- If a mass derivation is found, P3's settings become derived.
- If a coupling theorem derives alpha from CPQR structure,
  P11 becomes derived.
- If the 1.73c entanglement mechanism is taken as a claim, it
  is already excluded by the Salart 2008 bound (≥10,000c).
- Galaxy side: the frozen Gas Law is falsified if a new
  galaxy sample breaks it beyond the dual bar (median and
  mean-of-medians each improving at least 0.5 pp, each
  paired-significant).
- The branch is dead as a fill on three independent grounds
  (Crew 202 conflict, Crew 314 tick exclusion, Crew 317 cap
  exclusion) — a branch revival would have to answer all three.

## What v4.1 changes from v4.0 and from the map draft

- From v4.0 (top-down synthesis of 202 crews): direction is
  bottom-up from the axiom; data is 317 crews + the audit +
  the aether research; the EM hole is now six filled
  structures; the a fork is DECIDED (target postulated,
  branch rejected); the GW sector is filled by the axiom +
  P15; the voxel/light layer is filled by P12 (Crew 317).
- From the map draft (built 2026-12-09 08:32, 11 holes):
  every hole is now filled by a counted postulate — 1 axiom
  + 15 postulates = 16 inputs. The map draft is SUPERSEDED
  by this document. The voxel/light layer is no longer
  conditional (Crew 317 landed: NOT SOLVED, and its verdict
  IS the fill). The GW sector is no longer a conflict
  (P15 + the axiom). The c layer is no longer "input, hole
  as a derivation" — it is Maxwell's formula with the
  constants postulated (P4). The Lambda layer is the
  measured density as input with the naive sum explicitly
  rejected (P5). The lattice-energy layer is the
  quantum-vacuum mechanism (P13).
- Kept, untouched: the axiom; the galaxy side (v3.1); the
  ASR spectrum; the branch construction (as a derived
  alternative, for checkability); Lambda by hand (now P5);
  all scores.

## The live script

`cpqr_v4_1_toe.py` computes the whole chain live and prints
it, layer by layer: Sigma, tau, Omega0, J_cap, R_hbar, the
turn-on fractions, the Gas Law sample (r0 = 3.827 kpc), the
derived r0 sample (5.385 kpc), the ASR spectrum (m_e exact
at shell 8 — ratio 1.000000 BY CONSTRUCTION of P1+P2),
Maxwell's c from the postulated eps0/mu0 (P4, ratio to exact
c ≈ 1.000000000), alpha from the postulated e (P11, ratio to
measured alpha ≈ 1.000000), the branch a solved live from
{circulation, v_T = c, ASR} (0.293417165934354 m — the solve
reproduces c at branch a, a real check; the branch is
REJECTED as the fill), the GW speeds at both a values, the
voxel numbers (volume, tick, Nyquist cap, manifesto energy,
h·c/a, the P·a⁴ relation), the Crew 317 cap comparison
(Fermi 99.3254 GeV at 220.0× the cap, LHAASO 13 TeV at
28,791×, the 1 GHz and visible-light branch exclusions, the
dispersion threshold 0.7726 eV), the postulate list with its
count (15 postulates + 1 axiom = 16 inputs), and the filled
holes. Every number recomputed, none copied — except the
audited scores and the observed photon energies, which are
RECORDED numbers, printed as the record and labelled as
such. Run it: `python3 cpqr_v4_1_toe.py`. Log:
`cpqr_v4_1_toe.log`.

## What v4.1 is NOT

- Not adopted. Adoption is Cory's verdict.
- Not SOLVED as a version. The fills are POSTULATES, not
  derivations — the theory has zero holes only under the
  fill-as-postulate rule, and the document says so on every
  page. A postulate is not a derivation, and no postulate
  here is claimed as one.
- Not a claim that the branch is right. The branch is
  rejected, on three independent grounds, and the rejection
  is checkable in the script.
- Not a rerun of any crew. It synthesizes 317 crews and the
  aether research; it does not re-test their closed routes.
- Not a forced construction. Where the data does not build
  a link, the link is a counted postulate. Cory's framing —
  that the data should allow constructing exactly what is
  needed — is answered layer by layer: the data constructs
  the galaxy side, the shell ratios, the branch a, and the
  voxel numbers as relations, and the aether research
  supplies the verified precedents for every fill. What the
  data does NOT construct is supplied as a postulate, and
  counted.

## The record behind it

317 crews, parent-verified, recorded exactly once each in
`CPQR-SOLVED.md` and `vortex_mechanics/STATUS.md`. Ledger:
81 counted wins — 39 SOLVED, 18 DERIVED, 22 VERIFIED, 2
CONSTRUCTED. None of the 81 are failures. NOT SOLVED crews
are outside the 81. 104,754,495 combinations counted through
Crew 167. The aether research: 24 worked pieces across 14
eras, with sources
(`research_notes/aether-pieces-that-worked-20261209-1333/report.md`).
The theory now has zero holes — 1 axiom, 15 postulates, 16
inputs — and the document counts them all.
