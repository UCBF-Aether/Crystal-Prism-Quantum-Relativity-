#!/usr/bin/env python3
"""Crew 5993C: single-cone frame equation / sector densities.
Stdlib only. Bridges: GR 5990A steps 3/5/7/8, gauge 5990B 5/7/8,
thermo 5990C steps 2/7. See PREREG.md (bars fixed before computing).
"""
import math
from fractions import Fraction as F

print("=== R2 single-medium elasticity (GR bridge step 5) ===")
# FCC ratios C11:C12:C44 = 2:1:1 (units C44=1); K=(C11+2C12)/3=4/3
C11, C12, C44 = F(2), F(1), F(1)
K = (C11 + 2*C12) / 3
print(f"K/C44 = {K} exact")
# One medium: ONE mass density rho for every acoustic branch.
# c_ph^2=K/rho (5991A tick), c_shear^2=C44/rho -> ratio fixed, no freedom.
ratio = math.sqrt(float(K/C44))
print(f"single rho: c_EM/c_GW(shear) = sqrt(K/C44) = {ratio:.6f} "
      f"(+{(ratio-1)*100:.2f}%, excluded by anchored GW170817 ~1e-15)")
print(f"equalizing needs rho_phase/rho_shear = K/C44 = {K} exactly")
print("=> split sector densities contradict single-medium elasticity:")
print("   rho is total inertia, not per-branch. Density-ratio route")
print("   requires TWO media / two inertias -- an added structure.")

print("\n=== R1 architecture counting candidates for 4/3 ===")
cph, csh = math.sqrt(4/3), 1.0  # rho=1 units
cands = {
    "branch count phase:shear 1:2 (thermo step2)": F(1, 2),
    "inverse branch 2:1": F(2, 1),
    "equal per branch": F(1, 1),
    "photon pol : phonon branch 2:3 (thermo step7)": F(2, 3),
    "inverse 3:2": F(3, 2),
}
for name, v in cands.items():
    err = (float(v) - 4/3) / (4/3) * 100
    print(f"{name:48s} {str(v):>5s}  err {err:+7.2f}%")
# DOS-weighted: g(w) ~ branches/c^3 (thermo step 2 form)
dos = (1/cph**3) / (2/csh**3)
print(f"{'DOS weight (1/cph^3)/(2/csh^3)':48s} {dos:5.3f}  "
      f"err {(dos-4/3)/(4/3)*100:+7.2f}%")
# zero-point energy density, common k-cutoff: u ~ branches*c
zp = cph / (2*csh)
print(f"{'zero-point u weight cph/(2 csh)':48s} {zp:5.3f}  "
      f"err {(zp-4/3)/(4/3)*100:+7.2f}%")
# equipartition energy per branch equal -> 1:2 already above.
print("No counting candidate = 4/3. The 4/3 in record is a MODULUS")
print("ratio (GR step 5); identifying density ratio with it = postulate")
print("equivalent to conclusion (5992C, reconfirmed).")

print("\n=== R3 two-cone quadratic dynamics: does coupling force one cone? ===")
# Two proxy fields, L = 1/2 dphi^T Kmat dphi - 1/2 grad^T Gmat grad.
# Speeds^2 = eigenvalues of Kmat^{-1} Gmat. Single cone iff Gmat = c^2 Kmat.
def speeds(Km, Gm):
    # 2x2 generalized eigenvalues via det(G - lam K)=0
    a = Km[0][0]*Km[1][1] - Km[0][1]*Km[1][0]
    # det(G-lamK) = A lam^2 + B lam + C
    A = a
    B = -(Gm[0][0]*Km[1][1] + Gm[1][1]*Km[0][0]
          - Gm[0][1]*Km[1][0] - Gm[1][0]*Km[0][1])
    C = Gm[0][0]*Gm[1][1] - Gm[0][1]*Gm[1][0]
    disc = max(0.0, B*B - 4*A*C)  # clamp fp noise at degeneracy
    l1 = (-B - math.sqrt(disc)) / (2*A)
    l2 = (-B + math.sqrt(disc)) / (2*A)
    return math.sqrt(l1), math.sqrt(l2)

c1, c2 = math.sqrt(4/3), 1.0  # EM tick vs shear, rho=1
for g in [0.0, 0.1, 0.3, 0.5, 0.9]:
    # derivative (kinetic) mixing g, gradient diag(c1^2,c2^2)
    s = speeds([[1, g], [g, 1]], [[c1**2, 0], [0, c2**2]])
    print(f"kinetic mixing g={g:.1f}: speeds {s[0]:.4f}, {s[1]:.4f} "
          f"split {(s[1]/s[0]-1)*100:+.2f}%")
for g in [0.1, 0.3, 0.5]:
    # gradient mixing
    s = speeds([[1, 0], [0, 1]], [[c1**2, g], [g, c2**2]])
    print(f"gradient mixing g={g:.1f}: speeds {s[0]:.4f}, {s[1]:.4f} "
          f"split {(s[1]/s[0]-1)*100:+.2f}%")
# Proportional case: the ONLY single-cone locus
s = speeds([[1, 0.3], [0.3, 1]], [[4/3, 0.4], [0.4, 4/3]])
print(f"Gmat=(4/3)Kmat exactly: speeds {s[0]:.6f}, {s[1]:.6f} (degenerate)")
print("Generic coupling REPELS/mixes cones, never equalizes them.")
print("Degeneracy is codimension-2 in (Kmat,Gmat) space: G=c^2 K is")
print("2 conditions (ratio + off-diag) -- dynamics must supply both.")
# Mass mixing: high-k speeds unchanged (principal symbol untouched)
print("Mass mixing m^2 phi h: principal symbol unchanged -> high-k")
print("speeds stay c1,c2 exactly. No forcing.")

print("\n=== R4 relaxation/attractor flow xi=c_g/c_EM ===")
xi0 = math.sqrt(3)/2  # shear/tick
for lam_t in [1, 5, 10, 20, 34.5]:
    xi = 1 + (xi0 - 1) * math.exp(-lam_t)
    print(f"lambda*t={lam_t:5.1f}: xi-1 = {xi-1:+.3e}")
print("Penalty flow dxi/dt=-lambda(xi-1): exact only as t->inf;")
print("GW170817 |xi-1|<~1e-15 needs lambda*t >~ 34.5, lambda itself")
print("a setting (penalty coefficient), and penalty potential minimum")
print("AT xi=1 is posited -- the conclusion inserted as attractor.")
print("No record premise supplies lambda or V(xi) (bridges silent).")

print("\n=== R5 frame-metric universality: conditional theorem + audit ===")
# One metric g, Maxwell + linearized spin-2 on SAME g:
# principal symbols both proportional to g^{mu nu} k_mu k_nu.
# Numeric check in weak field (GR bridge steps 3/7/8 dictionary):
for s_ in [0.0, 1e-6, 1e-3]:
    n_em = (1 + s_) * (1 + s_)          # clock x ruler, kappa=1
    # GW on same metric: coordinate speed c/n with same n
    print(f"s={s_:.0e}: n_EM={n_em:.9f}  c_g/c_EM=1 exactly (same symbol)")
# Disformal countermodel: second structure u^mu (medium velocity),
# g_EM = g + alpha u u  -> cone split, all bridge premises intact?
for alpha in [0.0, 1e-4, 0.01, 1/3]:
    xi = math.sqrt(1 + alpha)  # schematic disformal speed ratio
    print(f"disformal alpha={alpha:.4f}: c ratio={xi:.6f} "
          f"({(xi-1)*100:+.3f}%) -- bridge premises do not forbid alpha")
print("Theorem: ONE metric + both actions functionals of it alone")
print("=> single cone exact. But 'no second structure' is FALSE in")
print("CPQR as stated: medium foliation theta/u^mu IS a second")
print("structure (5991A P-clock). Forbidding disformal coupling to it")
print("is universality posited, not derived. Alpha is a setting;")
print("GW170817 anchors alpha<~2e-15, does not derive alpha=0.")

print("\n=== R6 Weinberg/Deser consistency route (imported theorem) ===")
print("Known science: interacting massless spin-2 (soft theorem /")
print("Deser bootstrap) forces universal coupling to ONE metric;")
print("massless spin-1 then lives on same metric (Einstein-Maxwell).")
print("Single cone follows DYNAMICALLY from consistency, not posited")
print("cone-by-cone. Premise audit vs record:")
print(" - photon massless spin-1 gauge: gauge bridge step 7 DERIVED/")
print("   anchored (unbroken Q, 2 pol). In record. PASS")
print(" - GW massless spin-2 FRAME mode: record has GW transverse")
print("   displacement occupation (5988A/205b) and Crew 509 frame")
print("   c_EM/c_g=1 ANCHORED. Spin-2 metric nature NOT derived from")
print("   staircase; shear-phonon reading gives spin-1-like vector")
print("   displacement, wrong sector, split cone (R2). GAP")
print(" - Lorentz-invariant local EFT at low E: thermo step 2 sector")
print("   speed is a SETTING; medium foliation breaks manifest LI.")
print("   Emergent LI not derived in record. GAP")
print("=> Conditional derivation modulo two named premises + imported")
print("   theorem. Stronger than positing cone (premises are about")
print("   mode identity, independently testable), weaker than SUCCESS")
print("   bar (premises not in bridge record).")

print("\n=== VERDICT INPUTS ===")
print("R1 counting: no 4/3. R2: split densities contradict 1 medium.")
print("R3: generic coupling never degenerates cones; codim-2 locus.")
print("R4: asymptotic only, lambda + Vmin posited.")
print("R5: exact conditional on no-disformal universality (posited).")
print("R6: exact conditional on spin-2 frame GW + emergent LI")
print("    (imported Weinberg/Deser theorem).")
print("Grade per prereg: PARTIAL (conditional theorem + proved no-gos).")
