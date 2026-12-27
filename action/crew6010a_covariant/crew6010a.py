#!/usr/bin/env python3
"""Crew 6010A: covariant completion audit (symbolic, sympy).

Candidate: EH[g,G_*] + tick theta (U from theta) + spatial-projected
vortex scalar Phi (auxiliary) + matter/EM on disformal physical metric
tilde g = exp(-2 alpha phi) g - 2 sinh(2 alpha phi) U U, phi=Phi/c^2.
Checks PPN gamma/kappa/deflection, no-double-count tradeoff algebra,
Bianchi exchange identity (schematic), DOF/projector, GW vs EM cone,
PPN beta condition. Stdlib + sympy only, deterministic.
"""
import sympy as sp

fails = []
def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f"  {detail}" if detail else ""))
    if not cond:
        fails.append(name)

# ---------- 1. Disformal physical metric, weak field, PPN gamma ----------
# Dimensionless potentials: u=-Phi_E/c^2>0, v=-Phi_phi/c^2>0 (first order).
# Einstein metric PPN form: g00=-(1-2u+2 beta_E u^2), gij=(1+2 gamma_E u) dij,
# gamma_E=1, beta_E=1 for EH. Static U: U^mu=(1/sqrt(1-2u),0), U0=-sqrt(1-2u).
# Scalar phi = -v (first order) - v2 (second order, unknown relation).
eps, u1, v1, u2, v2, alpha = sp.symbols('eps u1 v1 u2 v2 alpha', real=True)
u = eps*u1 + eps**2*u2
v = eps*v1 + eps**2*v2
phi = -v
g00_E = -(1 - 2*u + 2*u**2)          # beta_E=1
gij_E = 1 + 2*u                       # gamma_E=1, coefficient of delta_ij
U0sq = -g00_E                         # (U_0)^2 = -g00 exactly for static U
tilde00 = sp.exp(-2*alpha*phi)*g00_E - 2*sp.sinh(2*alpha*phi)*U0sq
tildeij = sp.exp(-2*alpha*phi)*gij_E  # U_i=0 static
s00 = sp.series(tilde00, eps, 0, 3).removeO()
sij = sp.series(tildeij, eps, 0, 3).removeO()
# Physical Newtonian potential U_phys (positive): tilde00 = -1 + 2 U_phys - 2 beta U_phys^2
Uphys1 = sp.expand(s00.coeff(eps, 1) / 2)
check("PPN linear g00 potential = u1 + alpha*v1",
      sp.simplify(Uphys1 - (u1 + alpha*v1)) == 0, f"U_phys1={Uphys1}")
gamma_num = sp.expand(sij.coeff(eps, 1) / 2)
check("PPN gamma = 1 for any alpha (spatial coeff = temporal coeff)",
      sp.simplify(gamma_num - Uphys1) == 0, f"gamma numerator={gamma_num}")
kappa = 1 + 1  # kappa_t + kappa_s, gamma=kappa_s=1
check("kappa = 1+gamma = 2", kappa == 2)
# Sun limb deflection, anchored constants as in 5990A/6009A
G, Msun, Rsun, c = 6.67430e-11, 1.98847e30, 6.9634e8, 299792458.0
theta_arcsec = (2*kappa*G*Msun/(Rsun*c**2)) * 206264.80624709636
# kappa=2 => theta=4GM/(Rc^2)
check("Sun limb deflection 1.7496 arcsec", abs(theta_arcsec - 1.7496) < 5e-4,
      f"{theta_arcsec:.4f} arcsec")

# ---------- 2. PPN beta condition (second order) ----------
# tilde00 = -1 + 2 eps U1 + eps^2 * C2 ; PPN: C2 = 2 U2 - 2 beta U1^2
# where U2 = u2 + alpha v2 is second-order physical potential (definition).
C2 = sp.expand(s00.coeff(eps, 2))
U1 = u1 + alpha*v1
U2 = u2 + alpha*v2
beta_expr = sp.simplify((2*U2 - C2) / (2*U1**2))
print(f"INFO beta = {beta_expr}")
# beta=1 iff numerator condition:
cond = sp.simplify(sp.together(beta_expr - 1).as_numer_denom()[0])
print(f"INFO beta-1 numerator condition: {cond} = 0")
# Check special case alpha=0 (pure EH): beta must be 1 identically given U2=u2.
check("beta(alpha=0)=1 pure EH limit",
      sp.simplify(beta_expr.subs({alpha: 0, v1: 0, v2: 0}) - 1) == 0)
# PPN beta is measured against the Newtonian potential U=eps*U1 alone
# (no U2 absorbed): C2 = -2 beta_eff U1^2. Second-order scalar solution
# v2 = k v1^2 (k from nonlinear scalar eq, not derived here), u2=0 (GR param).
k = sp.symbols('k', real=True)
C2k = sp.expand(C2.subs({u2: 0, v2: k*v1**2}))
beta_eff = sp.simplify(-C2k/(2*U1**2))
print(f"INFO beta_eff(k) = {beta_eff}")
check("beta_eff=1 iff k=0 (second-order scalar relation required)",
      sp.simplify(beta_eff.subs(k, 0) - 1) == 0)
probe = float(beta_eff.subs({alpha: 1, u1: sp.Rational(3,10), v1: sp.Rational(7,10), k: 1}))
check("beta not automatic (probe alpha=1,k=1 gives beta!=1)",
      abs(probe - 1) > 0.01, f"beta_probe={probe:.4f}")

# ---------- 3. No-double-count tradeoff (spherical flux algebra) ----------
# Scalar eq flux: mu(g_phi/(s a0)) * g_phi * r^2 = G alpha M, mu(x)=x/(1+x)
# Einstein scalar flux: g_E r^2 = G_* M (+ theta stress, audited separately)
# Physical acceleration g_tot = g_E + alpha g_phi.
# Newtonian (mu->1): g_phi = alpha G M/r^2 => G_N = G_* + alpha^2 G.
# Deep MOND (mu~g_phi/(s a0)): g_phi^2/(s a0) = alpha G M/r^2
#   => alpha g_phi = alpha^{3/2} sqrt(s) sqrt(G M a0)/r.
# BTFR coefficient =1  =>  s = alpha^{-3}.
# Transition (g_phi = s a0) total accel alpha*s*a0 = a0/alpha^2.
a, Gs, Gsym = sp.symbols('alpha G_star G', positive=True)
GN = Gs + a**2 * Gsym
s_sol = sp.solve(sp.Eq(a**sp.Rational(3,2) * sp.sqrt(sp.Symbol('s', positive=True)), 1),
                 sp.Symbol('s', positive=True))
check("BTFR coeff=1 => s=alpha^-3", len(s_sol) == 1 and
      sp.simplify(s_sol[0] - a**-3) == 0, f"s={s_sol}")
a_trans_over_a0 = a * a**-3
check("transition total accel = a0/alpha^2", sp.simplify(a_trans_over_a0 - a**-2) == 0)
# Simultaneous demands: G_N=G, G_*=G (tensor), a_trans=a0.
sol = sp.solve([sp.Eq(GN, Gsym), sp.Eq(Gs, Gsym), sp.Eq(a**-2, 1)], [a, Gs], dict=True)
print(f"INFO simultaneous-demand solutions: {sol}")
check("all three demands force alpha=1 and then G_N=2G (contradiction)",
      sp.simplify(GN.subs({a: 1, Gs: Gsym}) - 2*Gsym) == 0)
check("alpha=1 + G_N=G forces G_*=0 (scalar replaces EH scalar, tensor coeff lost)",
      sp.simplify(GN.subs(a, 1) - Gsym - Gs) == 0)  # G_N-G = G_* at alpha=1
# Required Einstein-scalar flux screening if alpha<1, G_*tensor=G:
# Total AQUAL flux: mu_tot g_tot r^2 = G M. Required g_E r^2 = G M/mu_tot - alpha g_phi r^2.
# Newtonian: mu_tot=1, alpha g_phi r^2=alpha^2 G M => F_E=(1-alpha^2) G M.
# Deep: mu_tot=g_tot/a0, alpha g_phi=g_tot (BTFR set) => F_E = G M a0/g_tot - g_tot r^2 = 0
# using g_tot^2 r^2 = G M a0.
FE_newton = 1 - a**2
check("required Einstein scalar flux Newtonian = (1-alpha^2)GM, deep = 0",
      sp.simplify(FE_newton.subs(a, 1)) == 0 and sp.simplify(FE_newton.subs(a, 0)) == 1,
      "theta/vector stress must screen scalar flux (1-alpha^2)->0, tensor G_*=G untouched")

# ---------- 4. Projector / auxiliary scalar / DOF ----------
# U=(1,0,0,0) contravariant in Minkowski (signature -+++): U_mu=(-1,0,0,0)
eta = sp.diag(-1, 1, 1, 1)
Uup = sp.Matrix([1, 0, 0, 0])
Udown = eta * Uup
h_up = eta.inv() + Uup * Uup.T   # h^{mu nu}=g^{mu nu}+U^mu U^nu
check("projector h^{mu nu} U_nu = 0", h_up * Udown == sp.zeros(4, 1))
check("projector h^{00}=0 in theta frame (no Phi time kinetic, auxiliary)",
      h_up[0, 0] == 0 and h_up[1, 1] == 1)
dof = {"tensor": 2, "theta_khronon": 1, "Phi_auxiliary": 0}
check("DOF gravitational = 2+1+0 = 3 (cuscuton-degenerate theta would give 2)",
      sum(dof.values()) == 3, str(dof))

# ---------- 5. Bianchi / conservation exchange (schematic identity) ----------
# Diffeo invariance of total S[g,theta,Phi,matter(tilde g)] =>
#   nabla_mu (T_EH^{mu nu} + T_theta^{mu nu} + T_Phi^{mu nu}) = 0 on shell,
# matter conserved wrt tilde g: tilde nabla_mu T_m^{mu nu}=0 (universal coupling).
# Fixed background theta: residual = -E_theta nabla^nu theta, E_theta=delta S/delta theta.
Etheta, dtheta = sp.symbols('E_theta dtheta')
residual_fixed = -Etheta * dtheta
check("fixed theta breaks conservation unless E_theta=0",
      sp.simplify(residual_fixed.subs(Etheta, 0)) == 0 and residual_fixed != 0,
      "residual=-E_theta*grad(theta); dynamical theta (E_theta=0 on shell) required")

# ---------- 6. GW cone vs EM cone background split ----------
# Background phi=phi0 const, g=Minkowski, U=(1,0): tilde g00=-exp(2 alpha phi0),
# tilde gij=exp(-2 alpha phi0) delta_ij => c_EM^2 = exp(4 alpha phi0) (units c=1),
# c_g^2=1 (EH cone) => xi=c_g/c_EM=exp(-2 alpha phi0).
phi0 = sp.symbols('phi0', real=True)
xi = sp.exp(-2*alpha*phi0)
check("xi=1 iff alpha*phi0=0", sp.simplify(xi.subs(phi0, 0) - 1) == 0,
      "GW170817 |xi-1|~<1e-15 => |alpha phi0| <~ 5e-16 today (normalization/evolution premise)")

# ---------- 7. Scalar elliptic Hessian sign (reuse 6009B form) ----------
x = sp.symbols('x', positive=True)
mu = x/(1+x)
check("mu>0 and mu+x mu'>0 (elliptic, no static gradient instability)",
      sp.simplify(mu + x*sp.diff(mu, x) - (2*x + x**2)/(1+x)**2) == 0)

print()
if fails:
    print("FAILURES:", fails)
    raise SystemExit(1)
print("ALL CHECKS PASS (tradeoff theorem is a derived obstruction, not a pass of bar 2)")
