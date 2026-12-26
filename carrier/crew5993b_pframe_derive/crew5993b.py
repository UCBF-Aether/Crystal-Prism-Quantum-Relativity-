"""Crew 5993B: P-frame derivation audit. Countermodels + conditional conformal route."""
from fractions import Fraction as F

# 1. Conditional conformal tick geometry: ds2 = Omega^2(-c2dt2+dx2), Omega=1+s
# clock stretch (GR step2, anchored) fixes Omega; spatial factor (1+s)^2 => gamma=1, kappa=2
gamma_conf = F(1); kappa_conf = 1 + gamma_conf
print(f"conformal premise: gamma={gamma_conf} kappa={kappa_conf} dk=0 (conditional)")

# 2. Countermodel family: PPN metric gamma free, all bridge steps 1-3,7-8 form
# satisfied for any gamma; gauge step7 photon Cartan, step8 alpha setting unchanged.
print("\ncountermodels (bridge premises satisfied, kappa != 2):")
for g in [F(0), F(3,4), F(1,2), F(3,2), F(2)]:
    print(f" gamma={float(g):.3f} kappa={float(1+g):.3f} deflection ratio vs GR={float((1+g)/2):.3f}")

# 3. A coupling: gauge-invariant operator d_eps_ij E_i E_j, strain singlet under
# U(1)_em, cubic allows p11,p12,p44 (5992B). Shift gamma-1 = A*2/7.
print("\nA coupling shift gamma-1 = 2A/7:")
for A in [0, 1e-4, 1e-3, 0.01, 1.0]:
    print(f" A={A:g} gamma-1={2*A/7:.3e}")
print(f"Cassini |gamma-1|<~4.4e-5 (2sigma-ish) => |A| < {4.4e-5*7/2:.2e}")

# 4. Operator audit: quantum numbers
ops = [
 ("E^2 (constitutive scalar)", "gauge singlet", "allowed"),
 ("deps_ij( strain) E_i E_j", "gauge singlet x singlet", "allowed - A!=0 not forbidden"),
 ("A_mu A^mu mass", "gauge variant", "forbidden - photon massless (gauge step7)"),
 ("theta E^2 tick scalar", "gauge singlet", "allowed - conformal route"),
]
print("\noperator audit:")
for o in ops: print(" ", o)
print("\nVERDICT: kappa=2 conditional on conformal/single-cone premise (=P-frame);")
print("countermodels satisfy bridges with kappa!=2; A=0 not symmetry-forced.")
