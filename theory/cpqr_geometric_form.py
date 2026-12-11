#!/usr/bin/env python3
"""
CPQR — THE GEOMETRIC FORM
=========================
As far as E8 / FCC geometry goes, with every input labeled and counted.

RULE OF THIS SCRIPT
-------------------
Every number is tagged DERIVED (from geometry alone, no input) or INPUT
(measured, assumed, or fitted — with its source named). Nothing is smuggled.
If a number needs an input, the script says so at the exact line it is used.

SCOPE: the rotation-curve machine (the part that scores). The particle /
EM side (masses, charge, alpha, C44) is listed at the end under THE WALL —
geometry does not reach it, and this script does not pretend otherwise.
UPDATED 2026-12-11: Part 11 adds the two holes filled 2026-12-10 —
hole 11 (Higgs, Crew 570) and hole 6 (cosmology, Crew 619). Both are
published models applied to the holes, NOT CPQR-native derivations, and
the script labels them that way.

INPUTS (declared up front — the whole list, nothing hidden)
-----------------------------------------------------------
INPUT 1: t_age = 13.8 Gyr (measured, Planck) — feeds a0, a0_local, a_base,
         Sigma_char. WITHOUT it, geometry gives dimensionless factors only.
INPUT 2: H0_std = 67.4 km/s/Mpc (measured, Planck) — feeds rho_crit_gal ONLY.
         The vortex law never uses it.
INPUT 3: V = 234 km/s (measured, the Sun's circular speed) — the velocity
         scale of the rotation-curve machine.
INPUT 4: M/L = 0.5 (disk) / 0.7 (bulge) — fixed scoring convention that
         reads baryonic mass from light. One convention, two values.
INPUT 5: beta = 0.887 (measured turn-on exponent, v3.1).
INPUT 6: k = 2/3 (PRINCIPLE, for the 27 fallback galaxies only) — the
         branch fallback. The uniform disk is the I1-maximizing profile
         (seam 6, maximum-capacity principle), but the principle itself
         is a postulate, not derived from the axiom.
BACKGROUND (not counted as theory inputs): G = 6.67430e-11 (measured
         universal constant), c = 299792458 exact, hbar exact (SI).
ALTERNATIVE PATH (not used here): the fitted Gas Law — 4 fitted
         coefficients (-0.015, 0.682, 0.157, -0.318). Counted separately.

INPUT COUNT (rotation-curve machine): 5 (t_age, V, M/L, beta, k=2/3).
  +1 (H0_std) if you want rho_crit. +4 (Gas Law coefficients) if you use
  the fitted law instead of the derived r0. The lattice scale a is NOT
  an input to the rotation-curve machine — the machine never uses it.

Run: python3 cpqr_geometric_form.py — prints to console only, no files.
"""

import math
import itertools
from collections import Counter

import numpy as np

# numpy compat: newer numpy deprecates trapz (use trapezoid); older
# numpy (1.26 here) lacks trapezoid. Pick whichever exists so the
# script runs clean on both — no DeprecationWarning on a phone's
# newer numpy, and it still runs on this machine's older numpy.
_trapz = getattr(np, "trapezoid", np.trapz)

import textwrap
import builtins

WIDTH = 60  # phone-screen width: every printed line fits on Cory's phone

def say(*args, **kwargs):
    """Print, wrapping every line to WIDTH so it reads on a phone screen.
    Blank lines pass through; separator lines are truncated, not wrapped;
    leading indent is preserved as a hanging indent."""
    sep = kwargs.get("sep", " ")
    text = sep.join(str(a) for a in args)
    if not text:
        builtins.print()
        return
    for raw in text.split("\n"):
        if raw == "":
            builtins.print()
            continue
        stripped = raw.lstrip()
        indent = raw[:len(raw) - len(stripped)]
        if stripped and len(set(stripped)) == 1:
            builtins.print(indent + stripped[:max(0, WIDTH - len(indent))])
            continue
        for w in textwrap.wrap(stripped, width=WIDTH,
                               initial_indent=indent, subsequent_indent=indent):
            builtins.print(w)

say("=" * WIDTH)
say("CPQR — THE GEOMETRIC FORM".center(WIDTH))
say("E8 / FCC geometry — every input labeled and counted.".center(WIDTH))
say("=" * WIDTH)
say()

# ============================================================================
# PART 0 — PURE GEOMETRY (ZERO INPUTS)
# ============================================================================
say("PART 0 — PURE GEOMETRY (zero inputs)")
say("-" * WIDTH)
say()

# --- 0a. pi, phi, e from their definitions (DERIVED) ---
def arctan_series(x, n=30):
    result, x_pow = 0.0, x
    for i in range(n):
        term = x_pow / (2 * i + 1)
        if i % 2 == 1:
            term = -term
        result += term
        x_pow *= x * x
    return result

pi = 4.0 * (4.0 * arctan_series(1.0 / 5.0) - arctan_series(1.0 / 239.0))
phi = (1.0 + math.sqrt(5.0)) / 2.0
e_val = sum(1.0 / math.factorial(n) for n in range(20))
say(f"  [DERIVED] pi  = {pi:.15f}  (Machin)")
say(f"  [DERIVED] phi = {phi:.15f}  ((1+sqrt5)/2)")
say(f"  [DERIVED] e   = {e_val:.15f}  (sum 1/n!)")
say()

# --- 0b. E8 roots, generated from the definition (DERIVED) ---
roots = []
for combo in itertools.combinations(range(8), 2):
    for s1 in (-1.0, 1.0):
        for s2 in (-1.0, 1.0):
            v = [0.0] * 8
            v[combo[0]] = s1
            v[combo[1]] = s2
            roots.append(tuple(v))
for signs in itertools.product((-0.5, 0.5), repeat=8):
    if sum(1 for s in signs if s < 0) % 2 == 0:
        roots.append(tuple(signs))
assert len(roots) == 240, len(roots)
norms2 = [sum(v * v for v in r) for r in roots]
say(f"  [DERIVED] E8 roots: {len(roots)} (112 two-coordinate + 128 half-integer)")
say(f"  [DERIVED] |alpha|^2 = 2 for all roots: {all(abs(n - 2.0) < 1e-12 for n in norms2)}")
say()

# --- 0c. Icosahedral cut-and-project (DERIVED) ---
# The projection is fixed by the icosahedral symmetry: d = sqrt(2 + phi),
# proj = ((x0 + phi*x4)/d, (x1 + phi*x5)/d, (x2 + phi*x6)/d).
d = math.sqrt(2.0 + phi)
proj = [((x[0] + phi * x[4]) / d, (x[1] + phi * x[5]) / d,
         (x[2] + phi * x[6]) / d) for x in roots]
uniq = {tuple(round(v, 12) for v in p) for p in proj}
nonzero = [p for p in uniq if math.sqrt(sum(v * v for v in p)) > 1e-10]
radii = [math.sqrt(sum(v * v for v in p)) for p in nonzero]
cnt = Counter(round(r, 10) for r in radii)
shells = sorted(cnt.items())
say(f"  [DERIVED] projected roots: {len(uniq)} unique points, "
      f"{len(nonzero)} nonzero, {len(shells)} shells")
say("  [DERIVED] shell radii (multiplicity):")
for r, n in shells:
    say(f"      {r:.4f}  ({n})")
say()

# --- 0d. Turn-on width W from the shell spread (DERIVED) ---
# W = std(ln r_shell) over the 11 SHELL RADII (unweighted) — the recorded
# 0.5017. (The std over the 136 points, weighted by multiplicity, is a
# different quantity, 0.4042, and is NOT W.)
ln_shells = np.array([math.log(r) for r, n in shells])
W = float(np.std(ln_shells))
say(f"  [DERIVED] W = std(ln r_shell) = {W:.4f}  (recorded value 0.5017)")
say(f"            W is the turn-on width in f3 = 1/(1+exp(-(lnR-lnr0)/W)).")
say()

# --- 0e. Shell sums and eta0 (DERIVED) ---
ms2 = 5.0 - 2.0 * math.sqrt(5.0)
raw_S2 = sum((r * r) * n for r, n in cnt.items())
raw_S4 = sum((r * r) ** 2 * n for r, n in cnt.items())
S2, S4 = raw_S2 * ms2, raw_S4 * ms2 ** 2
eta0 = S2 * S2 / ((len(nonzero) + 0.5) * S4)
say(f"  [DERIVED] eta0 = {eta0:.6f}  (shell-sum ratio; feeds no galaxy number)")
say()

# --- 0f. Dimensionless factors (DERIVED) ---
say("  [DERIVED] dimensionless factors the chain uses:")
say(f"      136/240 = {136 / 240:.6f}  (nonzero projections / roots)")
say(f"      20/21   = {20 / 21:.6f}  (H0 factor)")
say(f"      1+phi^-5 = {1 + phi ** -5:.6f}  (local H0 factor)")
say(f"      2/sqrt3 = {2 / math.sqrt(3):.6f}  (a_base factor)")
say(f"      12/33   = {12 / 33:.6f}  (Sigma factor)")
say()

# --- 0g. The 2/7 exponent (DERIVED, Crews 118/123) ---
# Capacity: J_cap(R) = (4*pi/7) * Sigma * sqrt(a0) * R^(7/2).
# Derivation of the 7/2: J(R) = int_0^R Sigma * sqrt(a0*r) * r * (2*pi*r dr)
#   = 2*pi*Sigma*sqrt(a0) * int_0^R r^(5/2) dr
#   = 2*pi*Sigma*sqrt(a0) * (2/7) * R^(7/2) = (4*pi/7)*Sigma*sqrt(a0)*R^(7/2).
# Inverting: R ~ J^(2/7). The turn-on radius r0 is the R where the capacity
# matches the baryonic scale, so r0 ~ (scale)^(2/7). The exponent 2/7 is the
# reciprocal of 7/2 — it comes from the capacity integral, not from a fit.
xs = np.linspace(0.0, 1.0, 200001)
integ = float(_trapz(xs ** 2.5, xs))
say("  [DERIVED] the 2/7 exponent:")
say(f"      int_0^1 r^(5/2) dr = {integ:.6f}  (analytic 2/7 = {2 / 7:.6f})")
say("      J_cap(R) = (4*pi/7) * Sigma * sqrt(a0) * R^(7/2)")
say("      => r0 ~ (baryonic scale)^(2/7). The 2/7 is the reciprocal")
say("         of the capacity's 7/2. It is derived, not fitted.")
say()

# --- 0h. FCC shell in the difference lattice (DERIVED) ---
diff = []
for a, b in itertools.combinations(nonzero, 2):
    dd = tuple(a[i] - b[i] for i in range(3))
    if math.sqrt(sum(v * v for v in dd)) > 1e-8:
        diff.append(dd)
        diff.append(tuple(-v for v in dd))
diff_r = Counter(round(math.sqrt(sum(v * v for v in v)), 6) for v in diff)
say(f"  [DERIVED] difference lattice: {len(diff)} vectors")
say("  [DERIVED] smallest difference shells (radius: count):")
for r, n in sorted(diff_r.items())[:6]:
    say(f"      {r:.6f}: {n}")
say(f"  [DERIVED] FCC packing fraction pi/(3*sqrt2) = {math.pi / (3 * math.sqrt(2)):.6f}")
say()

# ============================================================================
# PART 1 — INPUT 1: t_age (measured) -> a0 family
# ============================================================================
say("PART 1 — INPUT 1: t_age = 13.8 Gyr (measured)")
say("-" * WIDTH)
say("  Without this input, geometry gives dimensionless factors only.")
say("  The value of a0 comes from measured time (Crew 329).")
say()
C_SI = 299792458.0
KPC_M, PC_M, MSUN = 3.08567758e19, 3.08567758e16, 1.98847e30
G_SI, GYR_S = 6.67430e-11, 365.25 * 86400.0 * 1e9
T_AGE = 13.8  # [INPUT 1] Gyr, measured (Planck)
H0_si = (20.0 / 21.0) / (T_AGE * GYR_S)
H0_loc_si = H0_si * (1.0 + phi ** -5)
a0 = C_SI * H0_si / (2 * math.pi)
a0_local = C_SI * H0_loc_si / (2 * math.pi)
a_base_si = a0_local * 2.0 / math.sqrt(3.0)
a_base = a_base_si * KPC_M / 1e6
Sigma_si = (a_base_si / (2 * math.pi * G_SI)) * (12.0 / (21.0 + 12.0))
Sigma_char = Sigma_si * PC_M ** 2 / MSUN
say(f"  [INPUT 1] t_age = {T_AGE} Gyr")
say(f"  [DERIVED from INPUT 1] H0 = {H0_si:.4e} /s")
say(f"  [DERIVED from INPUT 1] a0 = {a0:.6e} m/s^2  (recorded 1.0434424043957363e-10)")
say(f"  [DERIVED from INPUT 1] a0_local = {a0_local:.6e} m/s^2  (recorded 1.1375295473059159e-10)")
say(f"  [DERIVED from INPUT 1] a_base = {a_base:.4f} (km/s)^2/kpc  (recorded 4053.0560)")
say(f"  [DERIVED from INPUT 1] Sigma_char = {Sigma_char:.4f} Msun/pc^2  (recorded 54.5376)")
say()

# ============================================================================
# PART 2 — INPUT 2: H0_std (measured) -> rho_crit only
# ============================================================================
say("PART 2 — INPUT 2: H0_std = 67.4 km/s/Mpc (measured)")
say("-" * WIDTH)
say("  Feeds rho_crit_gal ONLY. The vortex law never uses it.")
say()
H0_STD = 67.4  # [INPUT 2] km/s/Mpc, measured (Planck)
H0_std = H0_STD * 1000.0 / 3.08567758e22
rho_crit_gal = (3.0 * H0_std ** 2 / (8 * math.pi * G_SI)) * KPC_M ** 3 / MSUN
say(f"  [INPUT 2] H0_std = {H0_STD} km/s/Mpc")
say(f"  [DERIVED from INPUT 2] rho_crit_gal = {rho_crit_gal:.4f} Msun/kpc^3  (recorded 126.0744)")
say()

# ============================================================================
# PART 3 — INPUT 3: V (measured) -> velocity scale
# ============================================================================
say("PART 3 — INPUT 3: V = 234 km/s (measured)")
say("-" * WIDTH)
say("  The Sun's circular speed. Measured, not derived (Crew 338).")
say()
V = 234.0  # [INPUT 3] km/s
V_SI = V * 1000.0
tau = V_SI / a0
Omega0 = a0 / V_SI
say(f"  [INPUT 3] V = {V:.0f} km/s")
say(f"  [DERIVED from INPUTS 1+3] tau = V/a0 = {tau:.4e} s  (recorded 2.2426e15)")
say(f"  [DERIVED from INPUTS 1+3] Omega0 = a0/V = {Omega0:.4e} Hz  (recorded 4.4592e-16)")
say()

# ============================================================================
# PART 4 — INPUT 4: M/L (fixed convention) -> baryonic mass
# ============================================================================
say("PART 4 — INPUT 4: M/L = 0.5 disk / 0.7 bulge (fixed)")
say("-" * WIDTH)
say("  One scoring convention, two values. It reads baryonic mass")
say("  from light. No galaxy is scored without it, and it is not")
say("  fitted per galaxy. V_bar^2 = V_gas^2 + 0.5*V_disk^2 + 0.7*V_bulge^2.")
say()

# ============================================================================
# PART 5 — INPUT 5: beta (measured) -> turn-on exponent
# ============================================================================
say("PART 5 — INPUT 5: beta = 0.887 (measured)")
say("-" * WIDTH)
say("  The turn-on exponent in V_v = V_f*(1-exp(-(R/r0)^beta)).")
say("  Measured (v3.1). A derived beta was tried (Crew 208) and does")
say("  not match the real turn-on radii, so beta stays an input.")
say()
BETA = 0.887  # [INPUT 5]
say(f"  [INPUT 5] beta = {BETA}")
say()

# ============================================================================
# PART 6 — THE VORTEX LAW (form: DERIVED; numbers: from INPUTS 1,3,4,5)
# ============================================================================
say("PART 6 — THE VORTEX LAW")
say("-" * WIDTH)
say("  Form (DERIVED from the capacity + the turn-on):")
say("    V^2 = V_bar^2 + V_v^2")
say("    V_v = V_f * (1 - exp(-(R/r0)^beta)),  beta = 0.887 [INPUT 5]")
say("    V_f^4 = G * M_bar * a0   (BTFR — from INPUT 1 + background G)")
say("    f3 = 1/(1+exp(-(lnR-lnr0)/W)),  W = 0.5017 [DERIVED, Part 0]")
say("    J_cap = (4*pi/7) * Sigma * sqrt(a0) * R^(7/2)  [DERIVED, Part 0]")
say()
say("  The derived turn-on radius (zero fitted coefficients):")
say("    r0 = (G * I1 * V / a0^(3/2))^(2/7)")
say("    I1 = M_*<R>_* + M_gas<R>_gas,  <R>_* = 2*R_disk,")
say("    <R>_gas = k*R_HI,  k from Sigma(R_HI) = 1 Msun/pc^2")
say("    (the branch equation — a DEFINITION of R_HI, not an input).")
say()
Sigma_kg = (a0 / G_SI) * (136.0 / 240.0)
say(f"  [DERIVED from INPUT 1] Sigma = (a0/G)*(136/240) = {Sigma_kg:.6f} kg/m^2")
say("                         (recorded 0.8859113315254035)")
say()

# --- INPUT 6: k = 2/3 for the 27 (ASSUMED) ---
say("  [INPUT 6] k = 2/3 (PRINCIPLE, for the 27 fallback galaxies only)")
say("    27/171 SPARC galaxies have no branch solution and fall back")
say("    to k = 2/3. J[uniform disk] = J_cap EXACTLY (Crew 357), and a")
say("    uniform disk's mean radius is EXACTLY 2/3 R_HI — so 2/3 follows")
say("    from the capacity's definition. Seam 6 (2026-12-09): the")
say("    uniform disk is the I1-MAXIMIZING physical profile, so k=2/3")
say("    follows from a maximum-capacity principle — 'when the")
say("    exponential cannot reach r0_free, the vortex takes the")
say("    I1-maximizing profile.' But the principle itself is a")
say("    postulate, not derived from the axiom; gravity alone favors")
say("    concentration, so it is not an energy-minimization result.")
say("    A thin linear edge repairs the R_HI definition (Crew 358).")
say("    Full closure needs a mechanism or acceptance. Crew 360")
say("    (the sector builder) was cancelled when the lab stopped.")
say()

# ============================================================================
# PART 7 — ALTERNATIVE PATH: fitted Gas Law (4 fitted inputs, NOT used here)
# ============================================================================
say("PART 7 — ALTERNATIVE PATH: the fitted Gas Law (NOT used above)")
say("-" * WIDTH)
say("  log10(r0) = -0.015 + 0.682*log10(R_HI) + 0.157*log10(R_disk)")
say("              - 0.318*gasfrac")
say("  Four fitted coefficients. They reproduce the data, but they are")
say("  fitted to SPARC, not derived from geometry. The derived-r0 path")
say("  in Part 6 is the geometric one (zero fitted coefficients).")
say()

# ============================================================================
# PART 8 — THE WALL: what geometry CANNOT give
# ============================================================================
say("PART 8 — THE WALL: what geometry CANNOT give")
say("-" * WIDTH)
say("  a (lattice scale): E8/FCC is scale-free. a never enters it.")
say("    The script that types a = sqrt(3*pi/5) x 1e-15 puts the")
say("    femtometer scale in by hand. Crew 329 (Buckingham pi wall):")
say("    zero derived dimensional scales with no measured input.")
say("  Masses: ASR m = C*a0*a^2*r_i^2/G needs C (unknown, order 1)")
say("    AND a. No rule picks the three masses with no fitting and")
say("    no fourth. Masses are settings, not derivations. BOUND")
say("    (2026-12-09): mu/e = 206.768, tau/e = 3477.44, but no E8")
say("    geometric quantity spans it — shell radii squared max 23.93x,")
say("    5D perp radii squared max 18.95x, shell counts max 12x.")
say("    Power-law shell fits exist but are numerology (multiple")
say("    incompatible assignments, exponents 5.63/8.47 not meaningful,")
say("    electron shell contradicts ASR r=1.0). Koide holds exactly")
say("    (0.666661 vs 2/3) but is a constraint, not a derivation.")
say("  Charge / alpha / e: no geometric derivation on disk. The")
say("    fixed-point alpha in the pasted script is tuned to its own")
say("    starting value (137.036 in, 137.036 out). CHECKED (2026-12-09):")
say("    no E8 quantity gives alpha^-1 = 137.036. 136 nonzero")
say("    projections give 136.0; 136+1 = 137.0 is Eddington's rhyme,")
say("    off 0.026%, with no E8 meaning for the 0.036 correction.")
say("    e / alpha is a setting, like the masses and like the")
say("    Standard Model's own inputs. (The quantization FRAME is now")
say("    DERIVED — Crew 421, 2026-12-10, see Part 10. Only the VALUE")
say("    of e stays a setting.)")
say("  C44: a property (4.6205e34 Pa), not a derivation target. The")
say("    pasted script hardcodes it as c44_target and derives it")
say("    from itself.")
say("  r0 per galaxy for the 27: the machine's form is geometric, but")
say("    r0 for a given fallback galaxy still needs INPUT 6 (k = 2/3")
say("    assumed) or the fitted Gas Law. That is the open hole.")
say("  Consciousness: the pasted script's own rule fails by 21 orders")
say("    (C = 1.3e-18 vs threshold 980.7). Not derived.")
say("  Clusters: still open. The static vortex failed Falsification")
say("    #11 (Bullet). CMB, BAO, structure formation not covered.")
say("    The cosmic SNe leg is now filled (Crew 619, Part 11) — by a")
say("    published model, not by geometry. The Bullet leg stands.")
say()

# ============================================================================
# PART 9 — THE FULL LADDER: E8 to galaxies, EVERYTHING IN BETWEEN
# ============================================================================
# The 5-input count above is the rotation-curve MACHINE — the subset that
# actually feeds the galaxy scores. The full ladder, every rung from E8 to
# galaxies, is wider. Here it is, rung by rung, using the ladder's own
# rungs (E8 -> A5 -> 3+5 -> FCC -> Constants -> Particles -> C44 ->
# Galaxies). A rung is DERIVED (0 inputs), INPUT (counted), or GAP
# (no derivation AND no input — missing, not counted).
say("PART 9 — THE FULL LADDER: E8 to galaxies, everything in between")
say("-" * WIDTH)
say("  The 5-input count is the MACHINE. The full ladder is wider.")
say()
ladder = [
    ("E8", "DERIVED", 0,
     "240 roots, 136 projections, 11 shells, W, eta0, factors."),
    ("A5 -> 3+5", "DERIVED", 0,
     "CLOSED 2026-12-09 (seam 1, cpqr_clean_chain.py). The Nov 19 "
     "projection is orthogonal: P3 = M^T M is the 3D projector, and "
     "P5 = I - P3 is the orthogonal 5D complement — determined by "
     "the projection, not random numbers. Verified: P3, P5 idempotent "
     "to 1e-16, traces 3 and 5, P3+P5 = I, P3*P5 = 0, every root "
     "reconstructs as 3D+5D to 1e-16. The pasted script's random B5 "
     "is replaced by the true perpendicular space."),
    ("FCC", "INPUT", 1,
     "Structure DERIVED (12-vector innermost difference shell, packing "
     "pi/(3*sqrt2)); scale INPUT — a = 1.372937e-15 m. Without a, the "
     "lattice is scale-free."),
    ("Constants", "INPUT", 4,
     "t_age (a0, Sigma), H0_std (rho_crit only), V (velocity scale), "
     "Z0 (EM constants; does not feed the galaxy law)."),
    ("Particles", "INPUT", 4,
     "STRUCTURE DERIVED (seam 4, 2026-12-09, cpqr_seam4_*.py): colour "
     "SU(3) is an A2 subsystem (8 of 1120 A2s pass shell-grouping); "
     "centralizer E6; triality gives 3 generations exactly; D4 splits "
     "D2xD2 + 16 frame-Higgs; hypercharge Y = <f,w_R> + B-L gives exact "
     "SM values 1/3, 4/3, -2/3; full 240-root label table built. "
     "Charge quantization frame SOLVED (Crew 421, 2026-12-10): the four "
     "w_R are a single W(D5) orbit (|W(D5)| = 1920), so the hypercharge "
     "frame is unique up to symmetry. VALUES are settings: m_e, m_mu, "
     "m_tau (3) and charge e (1). ASR's C is an OPEN UNKNOWN, not a "
     "closed input."),
    ("C44", "SIDE PROPERTY", 0,
     "CLOSED as a rung 2026-12-09 (seam 5). Measured property "
     "(4.6205e34 Pa), stated but not a step the chain walks through. "
     "It does not feed the galaxy law (freed up 2026-12-05). Not "
     "counted as a ladder input."),
    ("Galaxies", "INPUT", 3,
     "M/L (convention), beta (measured), k = 2/3 (principle, 27 only)."),
]
total_inputs = 0
for rung, status, n, note in ladder:
    total_inputs += n
    say(f"  {rung:12s} [{status:7s}] inputs: {n}")
    say(f"      {note}")
    say()
say(f"  FULL LADDER: {total_inputs} inputs + 0 GAPS.")
say("  (Was 13 inputs + 1 GAP: seam 1 closed the 3+5 gap, seam 5")
say("  moved C44 to a side property. Seam 4 derived the particle")
say("  structure; only the mass and charge VALUES remain inputs.)")
say("  The 5-input machine is the subset that feeds the galaxy scores:")
say("    t_age, V, M/L, beta, k. The other 7 (a, H0_std, Z0, m_e,")
say("    m_mu, m_tau, e) are rungs the ladder states but the")
say("    machine does not use.")
say("  Cross-check: v4.1's count for the FULL TOE is 1 axiom + 15")
say("    postulates = 16. Different scope (v4.1 adds the EM field,")
say("    gauge, phase field, defect catalog, clusters, consciousness)")
say("    and a different counting rule (v4.1 counts C as a postulate;")
say("    here C is an open unknown, not a closed input).")
say()

# ============================================================================
# PART 10 — THE FULL TOE: Lisi's E8 as the particle lead + the count
# ============================================================================
# The galaxy side is derived (Parts 0-9). The particle STRUCTURE is now
# derived too (seam 4, 2026-12-09, in OUR OWN E8 basis — E6xSU(3), not
# Lisi's F4xG2 coordinates). The mass and charge VALUES remain settings.
# This part states what is derived, what stays a setting, the Lisi
# caution, and the whole-TOE count.
say("PART 10 — THE FULL TOE: Lisi's E8 as the particle lead")
say("-" * WIDTH)
say("  Lisi's E8 (arXiv:0711.0770, 2007) is a DIFFERENT E8 from ours:")
say("    Lisi: the E8 LIE GROUP (248-dim algebra) carries particle")
say("          quantum numbers. Ours: the E8 ROOT LATTICE (240 roots)")
say("          projected to 3D gives geometry. Same name, different math.")
say()
say("  What is DERIVED in our own basis (seam 4, 2026-12-09):")
say("    - Colour: SU(3) is an A2 root subsystem. 8 of 1120 A2s pass")
say("      shell-grouping exactly (81 in the 3, 81 in the 3-bar,")
say("      6 gluons, 72 singlets). Centralizer is E6 — the E6xSU(3)")
say("      route, not Lisi's F4xG2. The two gluon-shell families are")
say("      the phi-partner pair: one colour embedding up to symmetry.")
say("    - Generations: triality PASSED exactly. The 48 leptons match")
say("      2x(8_V + 8_S+ + 8_S-) exactly — three generations, each")
say("      twice (leptons + antileptons). The vector 8_V (gen3) is")
say("      shell-distinct, as in Lisi's Table 9.")
say("    - Hypercharge: Y = <f,w_R> + B-L gives exact SM quark values")
say("      1/3, 4/3, -2/3 in every generation (all four w_R candidates).")
say("      Leptons give -1, -2, 0 up to the particle/antiparticle")
say("      labelling convention. Naive SU(5) route: 0/72 pass (closed).")
say("    - Charge quantization (7a, Crew 421, 2026-12-10): the four")
say("      w_R are a single W(D5) orbit in all three D5 subsystems")
say("      extending the best D4 (|W(D5)| = 1920, verified by")
say("      permutation closure). The hypercharge frame is unique up to")
say("      symmetry — the frame choice is closed. Scope: B-L = 1/3")
say("      itself still rests on Crew 380's triality-character theorem;")
say("      the D4/A2 choice and 2x multiplicity are untouched.")
say("    - Labels: full 240-root table built (shell, colour,")
say("      generation, D4, D2). 192 roots carry a generation (64 each);")
say("      48 generation-None exactly accounted for (6 gluons + 24 D4")
say("      bosons + 18 xPhi). xPhi are the only D4-singlet fermions.")
say("    - Lisi's STRATEGY (subgroup decomposition) is what worked,")
say("      in OUR basis. His coordinates were NOT imported — direct")
say("      alignment is blocked (metric residual 0.727, scale-invariant).")
say()
say("  What stays a SETTING (not derived):")
say("    - Mass values: bounded OUT of E8 geometry (mu/e = 206.768,")
say("      tau/e = 3477.44; no E8 quantity spans it). Settings, as in")
say("      the Standard Model (whose Yukawas are inputs too).")
say("    - Charge VALUE e / alpha: no E8 quantity gives alpha^-1 =")
say("      137.036 (136+1 = 137 is Eddington's rhyme, off 0.026%).")
say("      The quantization FRAME is now derived (above); only the")
say("      VALUE of e stays a setting.")
say("  Lisi caution (Distler-Garibaldi, 2009) — applies to HIS")
say("    embedding, not ours: his model cannot embed all three")
say("    generations without extra particles, and is nonchiral. Our")
say("    route is E6xSU(3) in the standard E8 root basis, not his")
say("    F4xG2 coordinates. His E8 says nothing about galaxies.")
say()
say("  WHOLE-TOE COUNT (carried from v4.1, grounded by the Nov 19 chain):")
say("    1 axiom (aether is spacetime) + 15 postulates = 16 inputs.")
say("    The Nov 19 derivation grounds the galaxy side; it does not")
say("    reduce the count, because the postulates are about what")
say("    geometry cannot derive.")
say("  STATUS: DRAFT, NOT SOLVED as a version, not adopted.")
say("  CLEAN CHAIN (2026-12-10): 5 of 8 seams closed (1: 3+5, 3: a0/time,")
say("    4: particles as structure, 5: C44 side property, 7: wiring V2).")
say("    Charge quantization frame (7a) SOLVED 2026-12-10 (Crew 421).")
say("    Seam 6 (the 27) narrowed by the maximum-capacity principle.")
say("    Open: seam 2 (lattice scale a), seam 8 (clusters/consciousness).")
say("  CLUSTERS: not covered (Bullet, Falsification #11).")
say("  CONSCIOUSNESS: not derived (pasted script's own rule fails")
say("    by ~21 orders). COSMIC SIDE: SNe leg filled 2026-12-10")
say("    (Crew 619, Part 11); CMB/BAO/structure still not covered.")
say()

# ============================================================================
# PART 11 — TWO HOLES FILLED (2026-12-10): published models, labeled as such
# ============================================================================
# Both fills are published models APPLIED to CPQR holes. Neither is a
# CPQR-native derivation, and neither reduces the v4.1 input count.
# Each was confirmed by an independent second crew (570R, 619R).
say("PART 11 — TWO HOLES FILLED (2026-12-10)")
say("-" * WIDTH)
say("  Both are published models applied to the holes, NOT CPQR")
say("  derivations. Each confirmed by an independent second crew.")
say()
say("  HOLE 11 (Higgs / mass condensate) — SOLVED, Crew 570:")
say("    NMSSM singlet tree-level term (Ellwanger, Hugonie &")
say("    Teixeira 2010) + Crew 558's 1-loop machinery:")
say("    m_h^2 <= m_Z^2 cos^2(2beta) + (lambda_S^2/2) v^2 sin^2(2beta)")
# Tree level computed live; the 1-loop result is cited as recorded.
M_Z, V_EW = 91.1876, 246.22  # measured (PDG), GeV
for lam_s, tan_b in [(0.7, 2.0), (0.6, 3.0), (0.5, 2.0), (0.7, 10.0)]:
    cos2b = (1.0 - tan_b ** 2) / (1.0 + tan_b ** 2)
    sin2b = 2.0 * tan_b / (1.0 + tan_b ** 2)
    m_tree = math.sqrt(M_Z ** 2 * cos2b ** 2
                       + (lam_s ** 2 / 2.0) * V_EW ** 2 * sin2b ** 2)
    say(f"      lambda_S={lam_s}, tan(beta)={tan_b:.0f}: tree m_h = {m_tree:.2f} GeV")
say("    Recorded with 1-loop (M_S = 1 TeV, X_t = 0): best benchmark")
say("    (0.6, 3) -> m_h = 125.73 GeV, +0.49% vs 125.11 GeV measured,")
say("    inside the 0.6% bar. Control lambda_S=0 gives 120.92 GeV.")
say("    CAVEATS: lambda_S, tan(beta), M_S, X_t are INPUTS — NMSSM")
say("    predicts m_h given the singlet sector, not the inputs.")
say("    Prescription-fragile: running m_t moves the winner to")
say("    122.46 GeV (PARTIAL). CPQR picks no value for lambda_S.")
say()
say("  HOLE 6 (cosmology, no dark matter, no Lambda) — SOLVED, Crew 619:")
say("    Conformal (Weyl) gravity cosmology (Mannheim 2006) on the")
say("    Lane/Seifert re-reduced Pantheon+ sample (P+1690), published")
say("    parameters as-is, no fitting: q0 = -0.37, H0 = 72 km/s/Mpc")
say("    (Omega_Lambda = 0.37, Omega_K = 0.63, Omega_M = 0).")
# Formula checks computed live; the chi-squared is cited as recorded.
q0 = -0.37
om_l = -q0
om_k = 1.0 + q0
say(f"      [CHECK] q0 = {q0}, Omega_Lambda = -q0 = {om_l}, "
    f"Omega_K = 1+q0 = {om_k}")
say(f"      [CHECK] atanh(sqrt(0.37)) = {math.atanh(math.sqrt(0.37)):.4f} "
    f"(recorded 0.7062)")
say("    Recorded: chi^2 = 6161.88 vs LambdaCDM control 6144.60,")
say("    +0.28%, inside the 0.6% bar — first candidate ever inside")
say("    the bar on this sample. Control reproduced exactly first;")
say("    H0-invariance verified; confirmed by Crew 619R.")
say("    CAVEATS: published model, not CPQR mechanism. SNe leg only.")
say("    Bullet leg catastrophic overshoot stands (+4216.85% /")
say("    +5711.87%, Crew 612). High-z GRB/quasar tension untested;")
say("    age and q0 legs untouched. The theory is one theory.")
say()

# ============================================================================
# SUMMARY — INPUT COUNT
# ============================================================================
say("=" * WIDTH)
say("SUMMARY — INPUT COUNT".center(WIDTH))
say("=" * WIDTH)
say()
say("  ROTATION-CURVE MACHINE: 5 inputs")
say("    1. t_age = 13.8 Gyr (measured) ............ a0, a0_local, a_base, Sigma_char")
say("    2. V = 234 km/s (measured) ............... velocity scale, tau, Omega0")
say("    3. M/L = 0.5 / 0.7 (fixed) ............... baryonic mass from light")
say("    4. beta = 0.887 (measured) ............... turn-on exponent")
say("    5. k = 2/3 (principle, 27 only) ............ branch fallback")
say("  +1 if you want rho_crit: H0_std = 67.4 (measured).")
say("  +4 if you use the fitted Gas Law instead of the derived r0.")
say("  Background (not counted): G (measured constant), c, hbar (exact).")
say("  NOT needed for rotation curves: the lattice scale a.")
say()
say("  WHAT GEOMETRY GIVES (no input):")
say("    E8 roots 240, projections 136, 11 shells, W = 0.5017,")
say("    eta0, the 2/7 exponent, the capacity form, the 136/240")
say("    prefactor, the turn-on shape, the FCC packing.")
say("  WHAT GEOMETRY NEVER GIVES:")
say("    Any length, mass, time, or charge scale. One measured time")
say("    buys a0 and the densities. One measured velocity buys the")
say("    rotation curves. Everything else needs its own input.")
say()
say("  SCORES (audit-verified, cited — not recomputed here):")
say("    SPARC zero-knob 11.13/18.24, pooled OOS zero-knob 15.62/25.76.")
say("    Zero-knob beats MOND on SPARC and pooled out-of-sample.")
say("    The 27 fallback galaxies are the one open hole in the machine.")
say()
say("=" * WIDTH)
say("Geometry gives FORM. Inputs give SCALE.".center(WIDTH))
say("=" * WIDTH)
