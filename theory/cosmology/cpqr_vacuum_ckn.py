#!/usr/bin/env python3
"""
CPQR — VACUUM ENERGY, THE CKN WAY (adapted into our framework)
================================================================
Prior work: Cohen-Kaplan-Nelson 1999. An effective field theory in
a box of size L must not contain states that would collapse into a
black hole. Bound: rho_vac <= M_Pl^2 / L^2 (natural units). With
L ~ 1/H0 (the horizon), this gives the ~(10^-3 eV)^4 scale — the
observed vacuum energy, not 10^120 times too big.
Lisi-style adaptation: take the STRATEGY (an IR cutoff from the
horizon bounds the vacuum energy) and test it against CPQR's own
value V0 = 5.253e-10 J/m^3 (v4.1 P5, currently a setting).

CPQR's basis: aether IS spacetime, one dynamical field. The IR cutoff
is the horizon 1/H0. The UV cutoff is the Planck scale. The test:
does the CKN bound PREDICT V0, or only give its order of magnitude?
A bound that sits ~10x above the value is a scale, not a derivation.

RULE: every number is tagged DERIVED or INPUT. V0 is CPQR's stated
value (INPUT). The CKN bound is computed here (DERIVED).
"""
import math
import textwrap
import builtins

WIDTH = 60  # phone-screen width

def say(*args, **kwargs):
    """Print, wrapping every line to WIDTH."""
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
                               initial_indent=indent,
                               subsequent_indent=indent):
            builtins.print(w)

# INPUTS (measured)
H0_kms_Mpc = 67.4        # [INPUT] Planck H0, km/s/Mpc
V0_cpqr = 5.253e-10      # [INPUT] CPQR V0, J/m^3 (v4.1 P5)
rho_obs = 5.36e-10       # [INPUT] observed vacuum energy, J/m^3
# constants
c = 2.99792458e8         # m/s
hbar_eVs = 6.582119569e-16  # eV s
hbarc_eVm = 1.973269804e-7  # eV m
eV_to_J = 1.602176634e-19   # J per eV
Mpc_m = 3.085677581e22      # m

say("=" * WIDTH)
say("CPQR — VACUUM ENERGY, THE CKN WAY".center(WIDTH))
say("Cohen-Kaplan-Nelson bound vs V0".center(WIDTH))
say("=" * WIDTH)
say()

say("PART 1 — THE CKN BOUND")
say("-" * WIDTH)
say("rho <= M_Pl^2 / L^2, L = 1/H0 (horizon).")
say()
H0_SI = H0_kms_Mpc * 1000.0 / Mpc_m   # s^-1
L_m = c / H0_SI                        # horizon, m
L_eVinv = L_m / hbarc_eVm              # horizon, eV^-1
MPl_eV = 1.22089e28                    # Planck mass, eV
rho_eV4 = MPl_eV ** 2 / L_eVinv ** 2    # bound, eV^4
# 1 eV^4 = (1 eV)^4/(hbar c)^3 in J/m^3
eV4_to_Jm3 = eV_to_J / (hbarc_eVm ** 3 * 1.0) * (eV_to_J ** 3)
# (1 eV)^4/(hbar c)^3 : (eV_to_J)^4 / (hbarc in J m)^3
hbarc_Jm = hbarc_eVm * eV_to_J
eV4_to_Jm3 = (eV_to_J ** 4) / (hbarc_Jm ** 3)
rho_bound_Jm3 = rho_eV4 * eV4_to_Jm3
say(f"  [INPUT] H0 = {H0_kms_Mpc} km/s/Mpc")
say(f"  [DERIVED] Horizon L = c/H0 = {L_m:.3e} m")
say(f"  [DERIVED] CKN bound = {rho_eV4:.3e} eV^4")
say(f"  [DERIVED] CKN bound = {rho_bound_Jm3:.3e} J/m^3")
say(f"  [INPUT] Observed rho_vac = {rho_obs:.3e} J/m^3")
say(f"  [INPUT] CPQR V0 = {V0_cpqr:.3e} J/m^3")
say()
say(f"  [DERIVED] Bound / observed = "
    f"{rho_bound_Jm3 / rho_obs:.1f}x")
say(f"  [DERIVED] Bound / CPQR V0 = "
    f"{rho_bound_Jm3 / V0_cpqr:.1f}x")
say()

say("PART 2 — WHAT IT MEANS")
say("-" * WIDTH)
say("The bound sits above the observed value, so it")
say("is CONSISTENT (nothing collapses). But it is")
say("~12x above the value — it gives the SCALE")
say("(10^-10 J/m^3), not the exact coefficient.")
say("The IR cutoff choice (L = 1/H0 exactly) is")
say("also open: a factor of ~3 in L moves the")
say("bound by ~10x. So CKN explains why rho is")
say("small, not why it is exactly V0.")
say()
if rho_bound_Jm3 > rho_obs:
    say("  [VERIFIED] CKN bound is consistent with")
    say("  the observed value (bound above it).")
else:
    say("  [FAIL] Observed value EXCEEDS the CKN bound.")
say("  [NOT SOLVED] Exact V0 from CKN (coefficient")
say("  off by ~12x, cutoff choice open).")
say("  [PARTIAL] Scale explained (10^-10 J/m^3).")
say()

say("=" * WIDTH)
say("CKN gives the scale of V0, not the value.")
say("V0 stays a setting.")
say("=" * WIDTH)
