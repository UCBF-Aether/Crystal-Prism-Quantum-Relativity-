#!/usr/bin/env python3
"""Crew 6009A — CPQR action principle: symbolic/numeric variation checks.
Stdlib + sympy. No fitted constants; anchored values named in REPORT.
"""
import math
import sympy as sp

print("=== 1. Vortex scalar: F -> mu -> nonlinear Poisson -> BTFR ===")
# S_vortex = -(a0^2/8piG) int F(|grad Phi|^2/a0^2) d3x - int rho Phi d3x
# delta Phi: div(F'(y) grad Phi) = 4pi G rho, y=|grad Phi|^2/a0^2
# Want F'(y)=mu(x), x=sqrt(y)=|grad Phi|/a0, mu=x/(1+x) (Crew 6003A)
y = sp.symbols('y', positive=True)
x = sp.sqrt(y)
F = y - 2*sp.sqrt(y) + 2*sp.log(1 + sp.sqrt(y))
Fp = sp.simplify(sp.diff(F, y))
print("F(y)  = y - 2 sqrt(y) + 2 ln(1+sqrt(y))")
print("F'(y) =", Fp, " target mu = sqrt(y)/(1+sqrt(y))")
assert sp.simplify(Fp - x/(1+x)) == 0
mu = lambda t: t/(1+t)
print(f"mu(1e6)={mu(1e6):.9f} ->1 Newtonian; mu(1e-6)/1e-6={mu(1e-6)/1e-6:.6f} ->1 deep mu~x")
# Spherical: mu(g/a0)*g = GM/r^2 = gN. x=g/a0: x^2/(1+x)=gN/a0=q
# x = (q + sqrt(q^2+4q))/2 ; deep q<<1: x~sqrt(q) => g=sqrt(gN a0)
for q in [1e-8, 1e-4, 1.0, 1e4]:
    xx = (q + math.sqrt(q*q + 4*q))/2
    print(f" q=gN/a0={q:g}: g/a0={xx:.6g}, deep approx sqrt(q)={math.sqrt(q):.6g}, "
          f"Newton approx q={q:g}")
# BTFR numeric: Mbar=5e10 Msun, cosmic a0 (anchored setting)
G = 6.67430e-11; Msun = 1.98847e30; a0 = 1.043442e-10
M = 5e10*Msun
Vf = (G*M*a0)**0.25
Ra0 = math.sqrt(G*M/a0)
print(f"Mbar=5e10 Msun: Vf=(G M a0)^1/4 = {Vf/1e3:.3f} km/s; "
      f"R_a0=sqrt(GM/a0) = {Ra0/3.085677581e19:.3f} kpc")
# asymptote check V^4/(GMa0) -> 1 as R/Ra0 -> inf, V^2 = R*g(R)
for s in [1, 10, 100, 1000]:
    R = s*Ra0; q = G*M/R**2/a0
    g = a0*(q + math.sqrt(q*q+4*q))/2
    print(f" R/Ra0={s}: V={math.sqrt(R*g)/1e3:.3f} km/s, V^4/(GMa0)={(R*g)**2/(G*M*a0):.6f}")
# Solar-system deviation: g_sun at Earth
gE = G*Msun/(1.495978707e11)**2
print(f"g_sun(Earth)={gE:.5f} m/s^2, x=g/a0={gE/a0:.3g}, 1-mu={1-mu(gE/a0):.3g}")

print("\n=== 2. Action profile vs shipped vortex profile (honest gap) ===")
beta = 0.887
def V_action(s):  # s=R/Ra0, units of Vf ; Vbar^2/Vf^2 = 1/s
    q = 1.0/s**2
    xx = (q + math.sqrt(q*q+4*q))/2   # g/a0 ; V^2=R g, Vf^2=Ra0*a0
    return math.sqrt(s*xx)
def V_ship(s, r0_over_Ra0):
    return math.sqrt(1.0/s + (1-math.exp(-(s/r0_over_Ra0)**beta))**2)
ss = [10**(-1+2*i/200) for i in range(201)]  # 0.1..10
for r0r in [1.0, 6.286/ (Ra0/3.085677581e19)]:
    dev = [abs(V_ship(s, r0r)-V_action(s))/V_action(s) for s in ss]
    print(f"r0/Ra0={r0r:.3f}: max |Vship-Vact|/Vact={max(dev)*100:.2f}% "
          f"median={sorted(dev)[100]*100:.2f}% over R/Ra0 in [0.1,10]")
# best r0 scale (diagnostic only, labelled fitted-for-comparison)
best = min((max(abs(V_ship(s,r)-V_action(s))/V_action(s) for s in ss), r)
           for r in [0.05*i for i in range(1, 80)])
print(f"best-fit r0/Ra0={best[1]:.2f} still max dev {best[0]*100:.2f}% "
      f"(diagnostic fit, NOT a derivation of beta/r0)")

print("\n=== 3. Carrier: Maxwell on frame metric ===")
# Plane wave, Lorenz gauge: (-omega^2/c^2 + k^2) A = 0 each component;
# gauge+Gauss remove scalar+longitudinal. Eigen-check transverse projector.
import itertools
kvec = [0.3, -0.7, 1.1]; kn = math.sqrt(sum(v*v for v in kvec))
kh = [v/kn for v in kvec]
P = [[(1.0 if i == j else 0.0) - kh[i]*kh[j] for j in range(3)] for i in range(3)]
tr = sum(P[i][i] for i in range(3))
idem = max(abs(sum(P[i][m]*P[m][j] for m in range(3)) - P[i][j])
           for i, j in itertools.product(range(3), repeat=2))
print(f"transverse projector trace={tr:.1f} (=2 pol), idempotence err={idem:.2e}")
print("dispersion omega=c|k| exact by construction of Maxwell term on g;")
print("no A^2 term => m_gamma=0 exactly; Z=sqrt(mu_m/eps_m) free (P-Z=alpha)")

print("\n=== 4. Weak-field metric: kappa=2, deflection ===")
c = 299792458.0
kappa_t, kappa_s = 1.0, 1.0   # clock anchored; ruler rho c^2/K=1 by P-tick c^2=K/rho
kappa = kappa_t + kappa_s
print(f"kappa = kappa_t+kappa_s = {kappa_t}+{kappa_s} = {kappa} (gamma=kappa_s=1)")
# n(r)=1+kappa*GM/(r c^2); deflection integral theta = kappa*2GM/(b c^2)... 
# standard: theta=2(1+gamma)GM/(bc^2); numeric integral of grad_perp n
GM_sun = G*Msun; Rsun = 6.9634e8  # anchored, same as 5990A/5991A
def deflect(gamma, b=Rsun):
    # theta = int (2GM/c^2)(1+gamma) b/(b^2+z^2)^(3/2) dz  (weak field)
    N = 200000; L = 200*b; dz = 2*L/N; tot = 0.0
    for i in range(N):
        z = -L + (i+0.5)*dz
        tot += b/(b*b+z*z)**1.5
    return (GM_sun/c**2)*(1+gamma)*tot*dz  # int b/(b^2+z^2)^3/2 dz = 2/b
for gam, lab in [(1.0, "gamma=1 bulk/phase"), (0.75, "gamma=3/4 C44"),
                 (1.5, "gamma=3/2 C11"), (0.0, "clock only")]:
    th = deflect(gam)*206264.806
    print(f" {lab}: theta={th:.4f} arcsec")
print(f"closed form gamma=1: {4*GM_sun/(Rsun*c**2)*206264.806:.4f} arcsec")

print("\n=== 5. Crystal elasticity: speeds + kappa menu ===")
# FCC central-force ratios C11:C12:C44 = 2:1:1 (5987A), K=(C11+2C12)/3
C11, C12, C44 = 2.0, 1.0, 1.0
K = (C11 + 2*C12)/3
print(f"K/C44={K/C44:.4f} (=4/3), c_L/c_T=sqrt(C11/C44)={math.sqrt(C11/C44):.4f}, "
      f"c_bulk/c_T=sqrt(K/C44)={math.sqrt(K/C44):.4f}, c_T/c_bulk={math.sqrt(C44/K):.4f}")
# kappa_s = M_sector/K (5987A/5990A menu: gamma=3/4,1,3/2):
for name, Mod in [("C44 shear", C44), ("K bulk/phase", K), ("C11 longitudinal", C11)]:
    print(f" sector {name}: kappa=1+{name.split()[0]}/K={1+Mod/K:.4f}")
print("shear-phonon GW would give c_g/c_EM=sqrt(3)/2=0.8660: excluded by")
print("GW170817 => GW must ride frame metric (P-GW/P-frame-dyn), not phonon.")

print("\n=== 6. DOF count under premises ===")
dof = {"frame graviton (TT)": 2, "photon (transverse)": 2,
       "vortex scalar Phi (relativistic completion)": 1,
       "crystal phonons u^i": 3, "phason w^alpha": 4,
       "tick theta (constrained, Lagrange multiplier)": 0}
for k, v in dof.items():
    print(f" {k}: {v}")
print(f" total propagating (excl. E8 gauge/matter): {sum(dof.values())}")
print(" FLAG: Phi scalar + phasons are extra modes vs GR+SM; screening /")
print(" mass / decoupling NOT supplied by this action. Named gap, not hidden.")

print("\nALL CHECKS DONE")
