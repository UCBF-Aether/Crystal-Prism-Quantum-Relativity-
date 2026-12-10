#!/usr/bin/env python3
"""
CPQR v4.1 — The Theory With Zero Holes (DRAFT — NOT ADOPTED, NOT SOLVED)
Hybrid theory script: it TELLS THE THEORY AS IT COMPUTES.

Rewritten 2026-12-09 from the aether research (every piece that
worked) and all 317 crews, under Cory's order: build the theory
with ZERO HOLES by filling them with what it needs. This version
SUPERSEDES the v4.1 map draft built earlier today (11 holes).
A "fill" is an explicit POSTULATE / INPUT, counted and stated as
such — never a derivation pretended. The one-axiom claim is GONE:
the theory is complete because every needed ingredient is
explicitly postulated. Count: 1 axiom + 15 postulates = 16 inputs.

The bottom is the axiom (Cory, 2026-12-07): the aether IS
spacetime. No preferred frame, ever (Michelson-Morley).

Every number below is computed live from the base inputs. The base
inputs are the measured quantities, the E8-chain results (derived
2026-11-19, 31/31 verified), and the POSTULATES (labelled P1-P15
where they enter). The audited scores and the observed photon
energies are RECORDED numbers (audit 2026-12-09; Fermi/LHAASO),
printed as the record, not recomputed here.

Run: python3 cpqr_v4_1_toe.py
"""

import math

# ------------------------------------------------------------------
# BASE INPUTS (measured, or derived in the E8 chain 2026-11-19)
# ------------------------------------------------------------------
h      = 6.62607015e-34      # Planck constant, J s (exact by SI)
hbar   = 1.054571817e-34     # reduced Planck constant, J s
c      = 299792458.0         # speed of light, m/s (exact by SI)
G      = 6.67430e-11         # Newton constant, SI
m_e    = 9.1093837e-31       # electron mass, kg (measured — a SETTING, P3)
m_p    = 1.67262192369e-27   # proton mass, kg (measured — a SETTING, P3)
e      = 1.602176634e-19     # elementary charge, C (exact by SI — a SETTING, P11)
kB     = 1.380649e-23        # Boltzmann constant, J/K (exact by SI)
eps0   = 8.8541878128e-12    # vacuum permittivity, F/m — POSTULATE P4
mu0    = 1.25663706212e-6    # vacuum permeability, H/m — POSTULATE P4
alpha  = 1 / 137.035999084   # fine-structure constant (measured)
Z0     = 376.730313668       # vacuum impedance, ohm — POSTULATE P4

# CPQR measured inputs (galaxy side)
V      = 234000.0            # flat velocity scale, m/s (measured)
kappa  = 0.8614              # (measured)
a0     = 1.043442e-10        # cosmic a0, m/s^2 (E8-derived, 31/31)
a0_loc = 1.1375e-10          # local a0, m/s^2 (different quantity)
G_astro = 4.3009172706e-6    # G in kpc (km/s)^2 / Msun
a0_astro = 3219.73           # a0 in (km/s)^2 / kpc

# E8 shell geometry (E8 chain, 2026-11-19 — dimensionless, derived;
# E8 derives accelerations and densities, never length)
shells = [0.2814, 0.3249, 0.5257, 0.7255, 0.7435, 0.8507,
          0.9867, 1.0000, 1.1920, 1.2030, 1.3764]
mults  = [8, 6, 6, 24, 12, 6, 24, 24, 8, 12, 6]
W      = 0.5017              # std(ln r_shell), E8 shell spread

# ------------------------------------------------------------------
# POSTULATES (the fills — counted, stated, never derivations)
# ------------------------------------------------------------------
a_target = 1.372937e-15      # P1: fundamental length / voxel size — POSTULATED
a_man    = 1.3484e-15        # manifesto spacing (Cory's UCBF work) — INPUT
P_man    = 6.00e34           # manifesto pressure, Pa — INPUT
Ca2      = 5.826750e-31      # C * a^2, m^2 — P2 (C = 0.3091) sets the scale
V0       = 5.253e-10         # P5: measured vacuum energy density, J/m^3 — INPUT
C_link   = 0.3091            # P2: ASR link-test constant — POSTULATED

def say(layer, status, text):
    print(f"[{status}] {layer}: {text}")

print("=" * 72)
print("CPQR v4.1 — THE THEORY WITH ZERO HOLES  (DRAFT — NOT ADOPTED)")
print("Rewritten 2026-12-09 from the aether research + 317 crews.")
print("Axiom: the aether IS spacetime. 1 axiom + 15 postulates.")
print("=" * 72)

# ------------------------------------------------------------------
# LAYER 0 — THE AXIOM
# ------------------------------------------------------------------
print("\nLAYER 0 — THE AXIOM")
say("Axiom", "AXIOM", "The aether IS spacetime. One field. (Cory, "
    "2026-12-07.) Not a vortex bolted onto empty space; the lattice "
    "IS the space. Everything below builds on this and nothing else.")
say("Axiom", "AXIOM", "No preferred frame, ever (Michelson-Morley "
    "1887: <1/20 of the expected 0.40-fringe shift; modern limits "
    "~1e-18). The aether is Einstein's 1920 sense — a dynamical "
    "medium with no velocity vector.")
say("Axiom", "AXIOM", "Simulation framing (Cory, 2026-11-30): the "
    "aether is the hardware the code runs on; masses are settings "
    "in the code; light is the signal in it.")

# ------------------------------------------------------------------
# LAYER 1 — WHAT THE AETHER IS MADE OF (structure) + P1
# ------------------------------------------------------------------
print("\nLAYER 1 — WHAT THE AETHER IS MADE OF")
say("Structure", "DERIVED", "E8 shell radii: %s" % shells)
say("Structure", "DERIVED", "Shell multiplicities sum to %d of 240 "
    "roots (136 nonzero projections). W = %.4f." % (sum(mults), W))
say("Structure", "POSTULATE P1", "a = %.6e m is POSTULATED as the "
    "fundamental length / voxel size. The research gives NO "
    "derivation of a length scale — stated, not hidden. E8 rhymes "
    "(proton radius, 11/8, 1/alpha/100) are consistency notes, NOT "
    "derivations." % a_target)
say("Structure", "REJECTED", "a_branch = 0.2934 m is REJECTED as the "
    "fill: WEAKENED (Crew 202), conditionally excluded under the "
    "voxel picture (Crew 314), catastrophically excluded as a light "
    "carrier (Crew 317). Kept only as a DERIVED ALTERNATIVE, solved "
    "live below, so the rejection is checkable.")

# ------------------------------------------------------------------
# LAYER 2 — THE VORTICES (P14 + P15)
# ------------------------------------------------------------------
print("\nLAYER 2 — THE VORTICES")
say("Vortex", "POSTULATE P14", "Circulation Gamma = V * a is "
    "POSTULATED as the vortex strength (Crews 200/201: a premise, "
    "never a result). Gamma_0 = V * a = %.6e m^2/s. No CPQR-native "
    "quantization condition exists on disk — counted, not hidden."
    % (V * a_target))
mstar_t = h / (V * a_target)
say("Vortex", "DERIVED", "Circulation mass m* = h/(V*a) is DEFINED "
    "by the postulated (Gamma, a). At target a: m* = %.6e kg — a "
    "parameter, not an established constituent mass." % mstar_t)
say("Vortex", "POSTULATE P15", "Vortices are TOPOLOGICAL DEFECTS "
    "of the aether, and mechanical modes are TRANSVERSE ONLY. "
    "Precedent: Helmholtz vortex dynamics (1858, verified); "
    "Fresnel's transverse light. Crew 204 withdrew this as a "
    "DERIVATION — so it is a POSTULATE, counted. Cost: the "
    "longitudinal mode is absent by postulate (resolves the GW "
    "conflict, Layer 9). Kelvin's vortex ATOM failed — not used.")

# ------------------------------------------------------------------
# LAYER 3 — THE GALAXY LAYER (VERIFIED)
# ------------------------------------------------------------------
print("\nLAYER 3 — THE GALAXY LAYER (VERIFIED)")
Sigma = (a0 / G) * (136 / 240)
say("Galaxy", "DERIVED", "Sigma = (a0/G)(136/240) = %.15f kg/m^2." % Sigma)
say("Galaxy", "DERIVED", "Sigma * a0 = %.6e Pa (energy-density "
    "scale)." % (Sigma * a0))
tau = V / a0
Om0 = a0 / V
say("Galaxy", "DERIVED", "tau = V/a0 = %.6e s; Omega0 = a0/V = "
    "%.6e Hz." % (tau, Om0))
Jcap_pref = (4 * math.pi / 7) * Sigma * math.sqrt(a0)
Jcap_at = Jcap_pref * a_target ** 3.5
R_hbar = (hbar / Jcap_pref) ** (2 / 7)
say("Galaxy", "DERIVED", "Capacity J_cap = (4pi/7) Sigma sqrt(a0) "
    "R^(7/2). J_cap(a_target) = %.6e J s; J_cap = hbar at R_hbar = "
    "%.6e m." % (Jcap_at, R_hbar))
beta = 0.887
say("Galaxy", "DERIVED", "Turn-on exponent 2/7 DERIVED from the "
    "R^(7/2) capacity; measured 0.28 +/- 0.03. beta = %.3f DERIVED "
    "(v3.1); beta = 0.9 measured (v3.0)." % beta)
for r in (1.0, 1.2605, 1.5151):
    f = 1 - math.exp(-(r ** beta))
    print(f"    turn-on V_v/V_f at R/r0 = {r}: {f:.4f}")
say("Galaxy", "VERIFIED", "Vortex law: V^2 = V_bar^2 + V_v^2, "
    "V_v = V_f(1 - exp(-(R/r0)^beta)).")
# Gas Law, sample galaxy (R_HI = 10 kpc, R_disk = 3 kpc, gasfrac = 0.5)
logr0 = -0.015 + 0.682 * math.log10(10) + 0.157 * math.log10(3) - 0.318 * 0.5
say("Galaxy", "VERIFIED", "Gas Law (FROZEN): log10(r0) = -0.015 + "
    "0.682 log10(R_HI) + 0.157 log10(R_disk) - 0.318 gasfrac. "
    "Sample (R_HI=10, R_disk=3, gasfrac=0.5): r0 = %.3f kpc." % (10 ** logr0))
# Derived r0, sample galaxy (astro units)
Mstar, Mgas, Rdisk, RHI, k_small = 1e10, 1e9, 3.0, 10.0, 0.58
I1 = Mstar * 2 * Rdisk + Mgas * k_small * RHI
r0_der = (G_astro * I1 * 234.0 / a0_astro ** 1.5) ** (2 / 7)
say("Galaxy", "DERIVED", "Derived r0 = (G I1 V/a0^(3/2))^(2/7); "
    "I1 = M*<R>* + M_gas<R>gas. Sample galaxy: I1 = %.3e Msun kpc, "
    "r0 = %.3f kpc." % (I1, r0_der))
say("Galaxy", "LIMIT", "27/171 SPARC galaxies have NO branch "
    "solution for k and fall back to k=2/3 (Crews 138, 144-146, "
    "309 — NOT closed). Stated as a DOMAIN LIMIT of the derived "
    "r0, not a hole in the postulates.")
say("Galaxy", "VERIFIED", "BTFR: V_f^4 = G M_bar a0.")
print("    Audited scores (audit 2026-12-09, CF4 + SA-v3, median / "
    "mean-of-medians — RECORDED, not recomputed here):")
print("      SPARC Gas      11.92/18.30 (beta=0.9)  11.85/18.27 (beta=0.887)")
print("      SPARC zero-knob 11.08/18.24 (beta=0.9)  11.13/18.24 (beta=0.887)")
print("      SPARC MOND     11.83/19.21")
print("      Pooled OOS zero-knob 15.62/25.76  vs  MOND 16.23/26.85  (clean win)")
print("      WALLABY Gas    16.15/25.88  vs  MOND 15.41/24.33  (MOND wins)")
print("      Benchmark: 2,135 distinct galaxies; benchmark's own runb 3.42/4.48")
print("      RAR 11.99% (NOT 11.44%). THINGS ~23%, n=5 (NOT 8.79% OOS).")
print("      Crown 'tied all four' NOT SUSTAINED. Score floor ~6%.")
say("Galaxy", "VERIFIED", "19 red low-gas galaxies keep their NFW "
    "halo (one free M200 each, Dec 3 relaxation) — stated as-is, "
    "not a general dark-matter component.")

# ------------------------------------------------------------------
# LAYER 4 — MASSES (P2 + P3)
# ------------------------------------------------------------------
print("\nLAYER 4 — MASSES")
say("Mass", "POSTULATE P3", "The MASS-GIVING CONDENSATE (Higgs "
    "model) is POSTULATED: a space-filling condensate gives mass. "
    "Precedent (VERIFIED): Higgs v ~= 246 GeV, boson ~125 GeV "
    "(ATLAS/CMS 2012). Cost: Yukawa couplings remain unexplained "
    "inputs, and it explains elementary masses, not most proton "
    "mass (QCD binding). Masses are SETTINGS of the condensate.")
C_t = Ca2 / a_target ** 2
say("Mass", "POSTULATE P2", "C = %.6f (link-test, Crew 177) is "
    "POSTULATED. The (a, C) pair is ONE unknown (ASR degeneracy) — "
    "the fill postulates BOTH." % C_t)
m8 = Ca2 * a0 * shells[7] ** 2 / G
say("Mass", "DERIVED", "ASR law: m = C a0 a^2 r_i^2 / G. At shell 8 "
    "(r = 1.0000): m = %.6e kg vs m_e = %.6e kg, ratio %.6f — "
    "1.000000 BY CONSTRUCTION of P1+P2 (the script says so)."
    % (m8, m_e, m8 / m_e))
print("    ASR shell masses at target a (kg):")
for i, r in enumerate(shells):
    m = Ca2 * a0 * r ** 2 / G
    print(f"      shell {i+1:2d}  r={r:.4f}  m={m:.4e}  m/m_e={m/m_e:9.4f}")
say("Mass", "DERIVED", "ASR DEGENERACY: a -> lambda a, C -> "
    "lambda^-2 C leaves every mass unchanged. (a, C) is ONE unknown, "
    "not two. Nothing on disk separates them — P1+P2 fill both.")
say("Mass", "REJECTED", "Trapped light (Crew 311) bottoms out at "
    "the a hole; the manifesto (Crew 315) is a consistency check "
    "with two inputs; the tau shell-11/8 hit is a RHYME (3 of 121 "
    "pairs fall within 1% by chance). None used as a derivation.")

# ------------------------------------------------------------------
# LAYER 5 — c (P4, Maxwell's formula)
# ------------------------------------------------------------------
print("\nLAYER 5 — c (LIGHT SPEED)")
c_calc = 1.0 / math.sqrt(eps0 * mu0)
say("c", "POSTULATE P4", "eps0 and mu0 (Z0 = %.6f ohm) are "
    "POSTULATED as the medium's constants. Maxwell's formula: "
    "c = 1/sqrt(eps0 mu0) = %.6f m/s, ratio to exact c = %.9f."
    % (Z0, c_calc, c_calc / c))
say("c", "DERIVED", "Precedent (VERIFIED): Maxwell computed c from "
    "the constants, ~1% vs Weber-Kohlrausch; Hertz 1887-89 "
    "generated EM waves at c. Crew 312: deriving c alone proves "
    "nothing (c exact by SI) — the fill is the CONSTANTS, with c "
    "derived from them.")
say("c", "DERIVED", "Since c is exact, eps0 mu0 = 1/c^2 is exact: "
    "deriving eps0 <=> mu0 <=> Z0 <=> alpha is ONE constant — and "
    "this theory POSTULATES it (P4), not derives it.")

# ------------------------------------------------------------------
# LAYER 6 — LAMBDA (P5)
# ------------------------------------------------------------------
print("\nLAYER 6 — LAMBDA")
say("Lambda", "POSTULATE P5", "V0 = rho_Lambda c^2 = %.4e J/m^3 is "
    "POSTULATED as the MEASURED vacuum density (Omega_Lambda ~= "
    "0.68, w ~= -1). Precedent (VERIFIED): 1998 supernovae + CMB + "
    "BAO." % V0)
say("Lambda", "REJECTED", "The naive QFT zero-point sum is FAILED: "
    "it overpredicts rho_Lambda by up to 1e120. The theory does NOT "
    "derive Lambda from zero-point energy and does NOT sum modes "
    "naively. Volovik's resolution is OPEN (candidate, never the "
    "answer); evolving dark energy (DESI 2025, 2.8-4.2 sigma) is "
    "OPEN (a hint, not a discovery).")
say("Lambda", "DERIVED", "V0 per voxel = %.4e J — 44 orders below "
    "the manifesto voxel energy. The density and the voxel energy "
    "are DIFFERENT scales (Crew 316)." % (V0 * a_target ** 3))

# ------------------------------------------------------------------
# LAYER 7 — THE EM SECTOR (P6-P11)
# ------------------------------------------------------------------
print("\nLAYER 7 — THE EM SECTOR (FILLED: P6-P11)")
say("EM", "POSTULATE P6", "The EM field A_mu + Maxwell's equations "
    "(displacement current) are POSTULATED. Precedent (VERIFIED): "
    "Maxwell/Hertz. Crew 205 found no photon construction on disk — "
    "so the field is postulated, not constructed from the lattice.")
say("EM", "POSTULATE P7", "The GAUGE PRINCIPLE is POSTULATED: the "
    "vortex phase is a U(1) connection. No worked aether piece "
    "derives a gauge principle — stated, not hidden. (Emergent "
    "gauge in 3He-A is a verified analogue, not a derivation.)")
say("EM", "POSTULATE P8", "The CHARGE CURRENT j^mu is POSTULATED. "
    "Precedent (VERIFIED): Lorentz's electron theory — the Zeeman "
    "effect (1896), e/m ~ 1.6e7 emu, Nobel 1902. Lorentz's rest "
    "frame is NOT taken (OPEN/unfalsifiable).")
say("EM", "POSTULATE P9", "The PHASE FIELD theta(x) with stiffness "
    "K is POSTULATED. K is a FREE PARAMETER of this postulate: no "
    "on-disk principle picks it (Crew 314: candidates span 42 "
    "orders). The value needed is one consistent with a massless "
    "photon. Alpha is INDEPENDENT of K in minimal coupling (Crew "
    "314) — P9 does not set alpha; P11 does.")
say("EM", "POSTULATE P10", "The DEFECT CATALOG is POSTULATED, from "
    "the icosahedral angles: fractions e/5, e/3, e/2 (Crew 313). "
    "The angles are the STRUCTURE; the unit is e (P11); densities "
    "are parameters, not derived.")
alpha_calc = e ** 2 / (4 * math.pi * eps0 * hbar * c)
say("EM", "POSTULATE P11", "e is POSTULATED as a SETTING (like "
    "masses). Then alpha = e^2/(4 pi eps0 hbar c) = %.9e, ratio to "
    "measured alpha = %.9f." % (alpha_calc, alpha_calc / alpha))
say("EM", "REJECTED", "The only computable alpha from CPQR alone, "
    "V/c = %.6e (ratio %.4f, 9.35x too small, no mechanism — Crew "
    "313), is NOT used. The voxel-neighbor coupling 2pi V/c = "
    "%.6e (ratio %.4f of alpha) has as its only content V/c again "
    "(Crew 314) and is NOT used." % (V / c, (V / c) / alpha,
    2 * math.pi * V / c, 2 * math.pi * V / c / alpha))
say("EM", "POSTULATE", "Cost: the EM sector is POSTULATED, not "
    "derived. The coupling theorem the crews sought does not exist "
    "on disk — P11 fills the coupling with the setting, and counts it.")

# ------------------------------------------------------------------
# LAYER 8 — LIGHT AND THE LATTICE'S ENERGY (P12 + P13)
# ------------------------------------------------------------------
print("\nLAYER 8 — LIGHT AND THE LATTICE'S ENERGY")
tick_t = a_target / c
vox_vol_t = a_target ** 3
E_man = P_man * a_man ** 3
E_man_t = P_man * a_target ** 3
cap_t = h * c / (2 * a_target)
say("Light", "POSTULATE P12", "TWO ASPECTS: the EM field is "
    "CONTINUOUS (not voxelized) while the mechanical lattice is "
    "DISCRETE. Light is the excitation of the postulated EM field "
    "(P6), at c = 1/sqrt(eps0 mu0) (P4). The voxel tick (c = a/tick) "
    "is a postulate about the EM field's propagation on the voxel "
    "grid. Cost: the one-field claim is gone with the one-axiom claim.")
say("Light", "VERIFIED", "Crew 317 — light is NOT a lattice wave. "
    "Nyquist cap E_max = h c/(2a) = %.6e J = %.4f MeV at target a."
    % (cap_t, cap_t / e / 1e6))
# Recorded observed photon energies (Fermi / LHAASO — RECORDED, not recomputed)
E_fermi = 99.3254e9 * e
E_lhaaso = 13e12 * e
say("Light", "VERIFIED", "Fermi 99.3254 GeV (GRB 221009A) is %.1f x "
    "above the cap; LHAASO 13 TeV is %.0f x above it. (RECORDED "
    "observations, Crew 317.)" % (E_fermi / cap_t, E_lhaaso / cap_t))
a_13TeV = h * c / (2 * E_lhaaso)
say("Light", "REJECTED", "The a that would admit 13 TeV, %.4e m, "
    "is a FIT, not a derivation — the hole wearing a new shape — "
    "and is NOT used." % a_13TeV)
say("Light", "REJECTED", "The 1.73c pulse is REJECTED: it IS Crew "
    "202's superluminal longitudinal mode, breaks the voxel light "
    "cone (1.73 voxels/tick), and is excluded as an entanglement "
    "mechanism by the Salart 2008 bound (>=10,000c, %.0f x above "
    "1.73c)." % (10000 / math.sqrt(3)))
say("Energy", "POSTULATE P13", "The LATTICE-ENERGY MECHANISM is "
    "POSTULATED: zero-point energy per mode (1/2 hbar omega) puts "
    "energy in a voxel, scale set by P1. Precedent (VERIFIED, the "
    "strongest block in the research): Casimir (Lamoreaux 1997), "
    "Lamb shift 1,058 MHz, electron g-2 (0.13 ppt). The mode sum is "
    "NOT done naively (P5 is the density input).")
say("Energy", "DERIVED", "Voxel volume at target a: a^3 = %.6e m^3; "
    "tick = a/c = %.6e s. Manifesto voxel energy (CONTROL, P and a "
    "both inputs): %.6e J at manifesto a; %.6e J at target a "
    "(ratio %.5f — the a-difference overshoot, Crew 315)."
    % (vox_vol_t, tick_t, E_man, E_man_t, E_man_t / E_man))
say("Energy", "DERIVED", "Closest energy structure: h c/a = %.6e J "
    "= %.4f of the manifesto energy (1.64%% off on CPQR's own a; "
    "0.15%% only on the manifesto's input a) — no mechanism for "
    "'one photon per voxel' (Crew 316)." % (h * c / a_target,
    h * c / a_target / E_man))
say("Energy", "DERIVED", "Manifesto relation: P a^4 / (h c) = %.6f "
    "at manifesto a — a relation between two inputs, not a "
    "derivation (Crew 316)." % (P_man * a_man ** 4 / (h * c)))
say("Energy", "DERIVED", "On-disk voxel energies sit 33-45 orders "
    "below the manifesto energy: Sigma a0 a^3 = %.2e J; Omega0 "
    "zero-point = %.2e J; v_T zero-point = %.2e J; vortex kinetic "
    "= %.2e J (3.84e-04 of manifesto). The lattice's motion is too "
    "slow to power the voxel (Crew 316)." % (
    Sigma * a0 * a_target ** 3, 0.5 * h * Om0,
    3 * 0.5 * h * (1.716691e-24 / a_target), 0.5 * h * V / a_target))
say("Energy", "DERIVED", "Strain candidate swings by %.2e x between "
    "the two a values (Crew 316)." % (
    (0.5 * 4.6205e34 * 0.2934171659343543 ** 3) /
    (0.5 * 4.6205e34 * a_target ** 3)))

# ------------------------------------------------------------------
# LAYER 9 — THE a FORK (derived live) + GW
# ------------------------------------------------------------------
print("\nLAYER 9 — THE a FORK AND THE GW SECTOR")
# Branch a derived live from {circulation, v_T = c, ASR} (Crew 194):
# v_T = a sqrt(5 pi Sigma sqrt(a0) V a^(5/2) / (tau h)); set v_T = c.
a_branch = (c ** 2 * tau * h / (5 * math.pi * Sigma * math.sqrt(a0) * V)) ** (2 / 9)
mstar_b = h / (V * a_branch)
C_b = Ca2 / a_branch ** 2
tick_b = a_branch / c
cap_b = h * c / (2 * a_branch)
say("Fork", "DERIVED", "Branch a SOLVED live from {circulation, "
    "v_T = c, ASR}: a_branch = %.15f m." % a_branch)
say("Fork", "DERIVED", "At branch a: m* = %.6e kg; link-test C = "
    "%.6e (30 orders from O(1)); tick = %.6e s; Nyquist cap = "
    "%.6e eV (%.2f MHz)." % (mstar_b, C_b, tick_b, cap_b / e,
    cap_b / h / 1e6))
say("Fork", "DERIVED", "At target a: C = %.6f (O(1)); m* = %.6e "
    "kg; tick = %.6e s." % (C_t, mstar_t, tick_t))
vT_t = a_target * math.sqrt(5 * math.pi * Sigma * math.sqrt(a0) * V
                            * a_target ** 2.5 / (tau * h))
vT_b = a_branch * math.sqrt(5 * math.pi * Sigma * math.sqrt(a0) * V
                            * a_branch ** 2.5 / (tau * h))
say("GW", "DERIVED", "Lattice transverse speed v_T at target a = "
    "%.6e m/s (v_T/c = %.3e); at branch a = %.6e m/s — c, by "
    "construction (the solve sets it)." % (vT_t, vT_t / c, vT_b))
say("GW", "DERIVED", "Gravitational waves are the METRIC's "
    "transverse waves at c — a consequence of the AXIOM (the aether "
    "IS spacetime, a dynamical medium, GR's metric field), verified "
    "by LIGO (2015, speed = c). The lattice's slow mode (v_T = "
    "%.2e m/s) is a SEPARATE phonon-like mode — a PREDICTION, not "
    "the observed GW." % vT_t)
say("GW", "POSTULATE P15", "No longitudinal mode exists (P15, "
    "transverse only) — so there is no two-speeds-two-spacings "
    "conflict. The old map draft's GW hole is closed by P15 + the "
    "axiom, stated here.")
say("Fork", "REJECTED", "Branch tick vs the shortest measured "
    "interval (247 zs = 2.47e-19 s): branch tick is %.2e x LONGER; "
    "target tick is %.0f x SHORTER. IF the voxel picture holds, the "
    "branch is excluded by experiment (Crew 314). Branch cap vs "
    "1 GHz radio: %.2f x above it; vs visible light (~2 eV): %.2e "
    "x above it (Crew 317). Three independent grounds — the branch "
    "is REJECTED as the fill." % (tick_b / 2.47e-19,
    2.47e-19 / tick_t, h * 1e9 / cap_b, 2 * e / cap_b))
say("Fork", "DERIVED", "ASR check: C a^2 is preserved at both a "
    "values (%.6e m^2), so the mass spectrum is IDENTICAL at both "
    "— the galaxy side cannot tell them apart." % Ca2)
# Dispersion (Crew 317, recorded bound)
dt_100MeV = 1.4246e16
say("Light", "VERIFIED", "Dispersion (Crew 317, RECORDED): with "
    "v_0 = c the 1D-chain dispersion predicts a 100 MeV delay of "
    "%.4e s — %.3e x the GRB 090510 bound (0.859 s) — and exceeds "
    "the bound for every photon above ~0.8 eV (threshold 0.7726 eV)."
    % (dt_100MeV, dt_100MeV / 0.859))

# ------------------------------------------------------------------
# THE POSTULATE LIST — 1 axiom + 15 postulates = 16 inputs
# ------------------------------------------------------------------
print("\n" + "=" * 72)
print("THE POSTULATE LIST — 1 axiom + 15 postulates = 16 inputs")
print("=" * 72)
posts = [
    ("AXIOM", "The aether IS spacetime (one dynamical field, no "
     "velocity vector, no preferred frame). Precedent: Einstein "
     "1920 / GR (verified)."),
    ("P1", "a = 1.372937e-15 m (fundamental length / voxel size). "
     "No research piece derives a length scale."),
    ("P2", "C = 0.3091 (ASR constant). With P1 fills the mass scale; "
     "ratio to m_e is 1.000000 BY CONSTRUCTION."),
    ("P3", "Mass-giving condensate (Higgs model); masses are its "
     "settings. Precedent: Higgs v ~= 246 GeV, boson 125 GeV "
     "(2012). Cost: Yukawa couplings unexplained inputs."),
    ("P4", "eps0, mu0 (Z0 = 376.73 ohm) as the medium's constants; "
     "c = 1/sqrt(eps0 mu0) follows. Precedent: Maxwell (~1%); "
     "Hertz 1887-89."),
    ("P5", "V0 = 5.253e-10 J/m^3 (measured vacuum density). "
     "Precedent: 1998 SNe + CMB + BAO. Naive zero-point sum FAILED "
     "by 1e120 — not used."),
    ("P6", "EM field A_mu + Maxwell's equations (displacement "
     "current). Precedent: Maxwell/Hertz (verified)."),
    ("P7", "Gauge principle (U(1) connection). No worked piece "
     "derives it — postulate."),
    ("P8", "Charge current j^mu. Precedent: Lorentz electron "
     "theory; Zeeman 1896 (Nobel 1902)."),
    ("P9", "Phase field theta(x) with stiffness K. K is a FREE "
     "PARAMETER — no principle picks it (42 orders)."),
    ("P10", "Defect catalog (icosahedral angles; e/5, e/3, e/2). "
     "Unit is e (P11); densities are parameters."),
    ("P11", "e as a setting; alpha = e^2/(4 pi eps0 hbar c) "
     "follows. Coupling theorem does not exist on disk."),
    ("P12", "Two aspects: EM field continuous, mechanical lattice "
     "discrete. Cost: one-field claim gone with one-axiom claim."),
    ("P13", "Lattice-energy mechanism: zero-point per mode "
     "(1/2 hbar omega), scale set by P1. Precedent: Casimir, Lamb "
     "shift, g-2 (verified). No naive mode sum."),
    ("P14", "Gamma = V*a (circulation quantum). Premise counted, "
     "not hidden (Crews 200/201)."),
    ("P15", "Vortices are topological defects; mechanical modes "
     "transverse only. Precedent: Helmholtz (1858); Fresnel. "
     "Longitudinal mode absent by postulate."),
]
for tag, what in posts:
    print(f"\n  {tag} — {what}")
print("\n  COUNT: 1 axiom + 15 postulates = 16 inputs.")

# ------------------------------------------------------------------
# THE FILLED HOLES — every hole from the map draft, and its fill
# ------------------------------------------------------------------
print("\n" + "=" * 72)
print("THE FILLED HOLES — every hole from the map draft, and its fill")
print("=" * 72)
filled = [
    ("a (lattice spacing)", "P1 — postulated (1.372937e-15 m). "
     "Branch REJECTED on three grounds (202, 314, 317)."),
    ("m* (circulation mass)", "DERIVED from P14 + P1: m* = h/(V*a). "
     "A parameter defined by postulates, not a constituent mass."),
    ("Gamma (circulation)", "P14 — postulated and counted."),
    ("Masses", "P3 + P2 — Higgs-model condensate; masses are its "
     "settings; ASR gives m_e at shell 8 from P1+P2."),
    ("c (light speed)", "P4 — Maxwell's formula with the constants "
     "postulated; c derived from them (ratio ~1.000000000)."),
    ("Lambda", "P5 — measured density as input; naive sum REJECTED."),
    ("GW sector", "P15 + AXIOM — transverse only; GWs are the "
     "metric's waves at c (LIGO); slow lattice mode is a separate "
     "prediction."),
    ("EM sector (six structures)", "P6-P11 — field, gauge, current, "
     "phase+K, defects, coupling (e as a setting). Each with its "
     "verified precedent named."),
    ("Lattice energy", "P13 — quantum-vacuum mechanism (zero-point "
     "per mode), scale set by P1; no naive mode sum."),
    ("Voxel / light", "P12 — light is NOT a lattice wave (Crew 317); "
     "EM field continuous, lattice discrete; two aspects."),
    ("Derived r0 (27 galaxies)", "STATED DOMAIN LIMIT — the fallback "
     "k=2/3 is a limitation of the derived r0, not a hole in the "
     "postulates."),
]
for name, fill in filled:
    print(f"\n  FILLED — {name}\n    {fill}")

print("\n" + "=" * 72)
print("CHAIN VERDICT")
print("=" * 72)
print("  ZERO HOLES under the fill-as-postulate rule: every hole")
print("  from the map draft is filled by a counted postulate (P1-P15)")
print("  or derived from one (m*, GWs, c, alpha, the branch solve).")
print("  The cost is 16 inputs — 1 axiom + 15 postulates — and the")
print("  one-axiom claim is GONE. No postulate here is claimed as a")
print("  derivation. If a future crew DERIVES any postulate, the")
print("  count drops by one.")
print("  CLOSED (constructed from the data): the axiom; the E8 shell")
print("  geometry and W; Sigma; J_cap; the 2/7 exponent; beta = 0.887;")
print("  the vortex law; the frozen Gas Law; the derived r0 (except")
print("  the 27, stated as a domain limit); the ASR spectrum ratios;")
print("  the branch a from the GW construction (REJECTED as the fill);")
print("  the voxel numbers as relations; the Crew 317 cap exclusion.")
print("  DRAFT ONLY — not adopted, NOT SOLVED as a version. Adoption")
print("  needs a SOLVED verdict plus Cory's go.")
print("=" * 72)
