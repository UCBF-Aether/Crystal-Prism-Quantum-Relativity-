#!/usr/bin/env python3
"""Crew 5988A: which elastic sector carries light? Counting/elimination only.
Measured deflection is never used as a selector; kappa values are consequences."""
from fractions import Fraction as F

print("T1 mode/polarization counting per wavevector k")
carriers = {
    "scalar phase phi":            {"modes": 1, "transverse": 0, "longitudinal": 1},
    "displacement vector u":       {"modes": 3, "transverse": 2, "longitudinal": 1},
    "gauge vector A_mu (4-2)":     {"modes": 2, "transverse": 2, "longitudinal": 0},
    "photon (observed, anchored)": {"modes": 2, "transverse": 2, "longitudinal": 0},
}
for name, c in carriers.items():
    print(f"  {name:32s} modes={c['modes']} T={c['transverse']} L={c['longitudinal']}")
assert carriers["gauge vector A_mu (4-2)"]["modes"] == 2
# displacement transverse pair is exactly the GW pair: no third transverse mode
print("  displacement T-pair = GW sector (Crew 205b); photon != GW (charge vs mass coupling)")
print("  => photon is not a displacement mode; transversality is gauge polarization,")
print("     not elastic shear displacement. Category error in the 7/4 argument.")

print("\nT2/T3 FCC sector menu (exact rationals, C11:C12:C44=2:1:1)")
C11, C12, C44 = F(2), F(1), F(1)
K = (C11 + 2*C12) / 3
print(f"  K = {K} (units C44), K/C11 = {K/C11}")
for name, mod in [("transverse C44", C44), ("bulk/phase K", K), ("longitudinal C11", C11)]:
    # rho c^2 = modulus if c identified with that sector speed; kappa_s = rho c^2/K
    ks = mod / K
    kappa = 1 + ks
    print(f"  c = sqrt({name}/rho): kappa_s={ks} kappa={kappa}={float(kappa):.4f} "
          f"err_vs_2={float(kappa/2-1)*100:+.2f}%  [consequence only]")

print("\nT4 E8 counting")
print(f"  adjoint 248 = 240 roots + {248-240} Cartan; photon = Cartan combo (Crew 509), not a root")
print(f"  transverse plane dimension in 3D projection = {3-1} = photon polarizations")
print("  (counting consistency only; no root numerology used as selector)")

print("\nElimination summary (no deflection import):")
print("  longitudinal C11: 1 longitudinal mode != photon (2T,0L)  EXCLUDED by P5")
print("  transverse C44 displacement: identical to GW pair       EXCLUDED by P3")
print("  bulk/phase K: phase-wave speed sqrt(K/rho) by definition;")
print("    polarization supplied by gauge/frame sector (P2), speed by phase sector (P1)")
print("  => sector = bulk/phase, kappa = 2, CONDITIONAL on premise P1")
print("Grade per prereg: PARTIAL (forced given P1; P1 itself is a stated setting,")
print("Crews 205/314: no photon/phase-field construction derived on disk).")
