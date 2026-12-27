#!/usr/bin/env python3
"""Crew 6009C minimal action: dimensional + coefficient checks. Stdlib only."""
import math

# --- dimension vectors (M, L, T, Q) SI ---
def add(*ds): return tuple(sum(x) for x in zip(*ds))
def mul(d, n): return tuple(n*x for x in d)
M,L,T,Q = (1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)
ZERO=(0,0,0,0)
E_DENSITY = (1,-1,-2,0)  # J/m^3 = kg m^-1 s^-2
c_dim = add(L, mul(T,-1))
G_dim = (-1,3,-2,0)
hbar_dim = (1,2,-1,0)
kB_dim = (1,2,-2,0)  # per kelvin; temperature treated as energy via kB*T
a0_dim = add(L, mul(T,-2))
rho_dim = (1,-3,0,0)
Phi_dim = (0,2,-2,0)  # gravitational potential m^2/s^2
R_dim = (0,-2,0,0)
Lambda_dim = (0,-2,0,0)
Efield_dim = (1,1,-2,-1)
Bfield_dim = (1,0,-1,-1)
eps0_dim = (-1,-3,2,2)
mu0_dim = (1,1,0,-2)
C_dim = E_DENSITY  # elastic modulus Pa
strain_dim = ZERO

checks=[]
def check(name, dim, target=E_DENSITY):
    ok = dim==target
    checks.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} dim {name}: {dim} target {target}")

# 1 Einstein-Hilbert: c^4/(16 pi G) * R
check("EH c^4 R/G", add(mul(c_dim,4), mul(G_dim,-1), R_dim))
# 2 cosmological: c^4 Lambda/(16 pi G)
check("Lambda c^4 Lambda/G", add(mul(c_dim,4), mul(G_dim,-1), Lambda_dim))
# 3 EM carrier: eps_m E^2 ; (1/mu_m) B^2 ; eps_m c_ph^2 B^2 same
check("EM eps E^2", add(eps0_dim, mul(Efield_dim,2)))
check("EM B^2/mu", add(mul(Bfield_dim,2), mul(mu0_dim,-1)))
check("EM eps c^2 B^2", add(eps0_dim, mul(c_dim,2), mul(Bfield_dim,2)))
# eps*mu = 1/c^2 consistency
check("eps*mu*c^2 dimensionless", add(eps0_dim, mu0_dim, mul(c_dim,2)), ZERO)
# 4 vortex AQUAL: (a0^2/(8 pi G)) F(y), y=(grad Phi)^2/a0^2 dimensionless
gradPhi_dim = add(Phi_dim, mul(L,-1))
check("y=(gradPhi)^2/a0^2 dimensionless", add(mul(gradPhi_dim,2), mul(a0_dim,-2)), ZERO)
check("vortex a0^2/G", add(mul(a0_dim,2), mul(G_dim,-1)))
check("vortex coupling rho Phi", add(rho_dim, Phi_dim))
# 5 elastic UV: C eps^2
check("elastic C strain^2", add(C_dim, mul(strain_dim,2)))
# 6 phonon free energy density: (kT)^4/(hbar c_s)^3
check("phonon (kT)^4/(hbar c)^3", add(mul(kB_dim,4), mul(add(hbar_dim,c_dim),-3)))
# 7 matter kinetic (SI schematic): rho v^2
check("matter rho v^2", add(rho_dim, mul(c_dim,2)))

# --- natural units (hbar=c=1): Lagrangian density mass^4 ---
print("\nNatural-unit mass dimensions (target 4):")
nat = {"gauge F^2 (A:1,F:2)":4, "fermion psibar D psi (psi:3/2)": 1.5+1+1.5,
       "Higgs |DH|^2 (H:1)":4, "Higgs lambda|H|^4":4, "Yukawa y psibar H psi":1.5+1+1.5,
       "EH M_Pl^2 R":2+2, "vortex a0^2/G (a0:1,G:-2)":2+2}
for k,v in nat.items():
    ok = v==4; checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {k} = {v}")

# --- vortex F(y): F'(y)=mu(sqrt(y)), mu=x/(1+x) ---
def F(y):
    u=math.sqrt(y); return y - 2*u + 2*math.log1p(u)
def mu(x): return x/(1+x)
print("\nVortex function checks:")
for y in [1e-6,1e-3,0.01,0.25,1,4,100,1e4]:
    h=1e-6*max(y,1e-3)
    dF=(F(y+h)-F(y-h))/(2*h)
    err=abs(dF-mu(math.sqrt(y)))/mu(math.sqrt(y))
    ok=err<1e-5; checks.append(ok)
    print(f"y={y:g} F'={dF:.8f} mu={mu(math.sqrt(y)):.8f} relerr={err:.2e} {'PASS' if ok else 'FAIL'}")
# limits: deep x<<1 mu~x -> g^2/a0=gN ; newton x>>1 mu~1
for x in [1e-4,1e-2,1,100]:
    print(f"x=g/a0={x:g} mu={mu(x):.6f} mu/x={mu(x)/x:.6f} (deep->1, newton mu->1)")
# BTFR numeric: Vf^4 = G M a0
G=6.67430e-11; a0=1.043442e-10; Msun=1.98847e30
for Mbar in [1e9,1e10,1e11]:
    Vf=(G*Mbar*Msun*a0)**0.25/1e3
    print(f"Mbar={Mbar:.0e} Msun Vf={Vf:.1f} km/s")

# --- coefficients numeric ---
c=299792458.0
print(f"\nEH coeff c^4/(16piG) = {c**4/(16*math.pi*G):.4e} J/m (x R[1/m2] -> J/m3)")
print(f"vortex coeff a0^2/(8piG) = {a0**2/(8*math.pi*G):.4e} J/m3 (cosmic a0)")
V0=5.253229e-10
print(f"Lambda from V0: Lambda=8piG V0/c^4 = {8*math.pi*G*V0/c**4:.4e} 1/m2")
print(f"C44 = 4.6205e34 Pa; ratio C44/(a0^2/G) = {4.6205e34/(a0**2/G):.3e} (UV/IR stiffness gap)")

# --- carrier kappa ---
# FCC ratios C11:C12:C44=2:1:1 -> K=(C11+2C12)/3=4/3 C44 (units C44=1)
C11,C12,C44=2,1,1; K=(C11+2*C12)/3
print(f"\nFCC K/C44={K/C44:.6f} (4/3={4/3:.6f})")
for name,mod in [("C44 shear",C44),("K bulk/phase",K),("C11 long",C11)]:
    # kappa_s = rho c_sector^2/K, c_sector^2=modulus/rho -> kappa_s=modulus/K (5990A menu 3/4,1,3/2)
    ks=mod/K; print(f"{name}: kappa_s={ks:.4f} kappa=1+kappa_s={1+ks:.4f} gamma={ks:.4f}")
theta=2*(1+1)*G*1.98847e30/(6.957e8*c**2)*206265
print(f"Sun limb deflection gamma=1: {theta:.4f} arcsec")

# --- thermo CMB anchor ---
kB=1.380649e-23; hbar=1.054571817e-34; Tcmb=2.725
u_photon=(math.pi**2/15)*(kB*Tcmb)**4/(hbar*c)**3
u_phonon3=(math.pi**2/10)*(kB*Tcmb)**4/(hbar*c)**3
print(f"\nCMB u_photon={u_photon:.4e} J/m3  u_3branch/u_photon={u_phonon3/u_photon:.4f} (3/2)")
print(f"phonon f=-u/3, P=u/3, w=1/3 by construction of radiation-like DOS")

# --- gauge counts ---
print(f"\nGauge generators SU3xSU2xU1 = {8+3+1}; E8 248=78+8+81+81 -> {78+8+81+81}; 27=16+10+1 -> {16+10+1}")

print(f"\nALL PASS" if all(checks) else "\nSOME FAIL", f"({sum(checks)}/{len(checks)})")
assert all(checks)
