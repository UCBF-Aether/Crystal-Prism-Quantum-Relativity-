#!/usr/bin/env python3
"""Crew 5995B: Sakharov induced frame dynamics from countable modes.
Stdlib only. All anchored inputs named; no fitted constants."""
import math, random

# Anchored constants (known science / record)
M_P_GEV = 1.2209e19          # Planck mass, GeV
L_P = 1.616255e-35           # Planck length, m
HBARC_EV_M = 1.97327e-7      # hbar*c, eV*m
V0 = 5.253229e-10            # dark-energy density target, J/m^3 (crew 5989)
MG_BOUND_EV = 1.27e-23       # LIGO graviton mass bound, eV (anchored)
A_BOUND = 1e-26              # lattice spacing Fermi-order bound, m (5991C)

print("== 1. Sakharov coefficient: 1/G = N_eff * Lambda^2/(12 pi) ==")
print("   (real scalar heat-kernel a1=R/6; W_R = N Lambda^2 R/(192 pi^2),")
print("    matched to R/(16 pi G). Bosonic modes => positive sign.)")
print(f"{'N_eff':>6} {'Lambda/M_P':>11} {'a_cut [m]':>12}  note")
for N, note in [(1,""),(2,"photon pols (not scalars)"),(3,"thermo acoustic branches"),
                (27,""),(37.699,"Lambda=M_P exactly"),(45,""),(72,"E6 roots"),
                (137,""),(240,"E8 roots"),(248,"E8 dim")]:
    lam = math.sqrt(12*math.pi/N)          # in units M_P
    a = L_P/lam
    print(f"{N:6.3f} {lam:11.4f} {a:12.3e}  {note}")
print("N_eff needed for Lambda = M_P:", round(12*math.pi,3))

print("\n== 2. If cutoff sat at the 5991C bound a=1e-26 m ==")
lam_ev = HBARC_EV_M/A_BOUND
lam_gev = lam_ev/1e9
N_needed = 12*math.pi*(M_P_GEV/lam_gev)**2
print(f"Lambda = {lam_gev:.3e} GeV ; N_eff needed to match G = {N_needed:.3e}")
print("=> matching G forces a ~ Planck scale, far below bound; a is a setting (seam 2).")

print("\n== 3. Induced cosmological term vs observed ==")
# rho_ind = N Lambda^4/(64 pi^2); with Lambda from matching G, N=3
for N in (3, 37.699, 240):
    lam = math.sqrt(12*math.pi/N)*M_P_GEV*1e9   # eV
    rho_ind_ev4 = N*lam**4/(64*math.pi**2)
    rho_obs_ev4 = (2.3e-3)**4                   # (2.3 meV)^4 anchored
    print(f"N={N:7.3f} rho_ind/rho_obs = {rho_ind_ev4/rho_obs_ev4:.3e}")
# cross-check rho_obs from V0 in record
ev_j = 1.602176634e-19
rho_obs2 = V0*(HBARC_EV_M**3)/ev_j   # eV^4: rho[J/m3]*(hbar c)^3 / (J/eV) ... units eV^4
print(f"rho_obs from V0 record: {rho_obs2:.3e} eV^4, fourth root {rho_obs2**0.25*1e3:.3f} meV")

print("\n== 4. Graviton mass: protected only by exact diff invariance ==")
lam_ev = math.sqrt(12*math.pi/3)*M_P_GEV*1e9
eps_max = (MG_BOUND_EV/lam_ev)**2
print(f"natural m_g ~ Lambda = {lam_ev:.3e} eV; bound {MG_BOUND_EV:.2e} eV")
print(f"foliation-breaking epsilon in m_g^2 = eps*Lambda^2 must be < {eps_max:.3e}")
print("=> masslessness derived ONLY if emergent diffeomorphism invariance exact;")
print("   lattice/foliation breaking generically violates by ~102 orders in m^2.")

print("\n== 5. Strain compatibility: h = sym(grad u) carries NO curvature ==")
# random cubic polynomial displacement u_i(x,y,z); linearized Riemann of
# h_ij = d_i u_j + d_j u_i must vanish identically (Saint-Venant).
random.seed(5995)
# u_i = sum_{a,b,c} C[i][a][b][c] x^a y^b z^c, a+b+c<=3 ; store 2nd derivs analytically
C = {}
for i in range(3):
    for a in range(4):
        for b in range(4-a):
            for c in range(4-a-b):
                C[(i,a,b,c)] = random.uniform(-1,1)
def d2u(i,j,k,x,y,z):
    # d_j d_k u_i
    tot=0.0
    for (ii,a,b,c),v in C.items():
        if ii!=i: continue
        p=[a,b,c]; q=[x,y,z]
        coef=v; ok=True
        for d in (j,k):
            if p[d]==0: ok=False; break
            coef*=p[d]; p[d]-=1
        if ok: tot+=coef*q[0]**p[0]*q[1]**p[1]*q[2]**p[2]
    return tot
x,y,z=0.37,-0.61,0.83
# d_k d_l h_ij = d_k d_l d_i u_j + d_k d_l d_j u_i ; need 3rd derivs
def d3u(i,j,k,l):
    tot=0.0
    for (ii,a,b,c),v in C.items():
        if ii!=i: continue
        p=[a,b,c]; q=[x,y,z]; coef=v; ok=True
        for d in (j,k,l):
            if p[d]==0: ok=False; break
            coef*=p[d]; p[d]-=1
        if ok: tot+=coef*q[0]**p[0]*q[1]**p[1]*q[2]**p[2]
    return tot
def D2h(i,j,k,l):
    return d3u(j,i,k,l)+d3u(i,j,k,l)
maxR=0.0
for i in range(3):
    for j in range(3):
        for k in range(3):
            for l in range(3):
                R=0.5*(D2h(i,l,j,k)-D2h(i,k,j,l)-D2h(j,l,i,k)+D2h(j,k,i,l))
                maxR=max(maxR,abs(R))
print(f"max |linearized Riemann| for random cubic u: {maxR:.3e}  (identically zero)")
print("=> composite strain h cannot carry GW curvature; independent h is a premise,")
print("   not a consequence of displacement modes.")

print("\n== 6. Sector-split countermodel ==")
ratio_c = math.sqrt(4/3)   # sqrt(K/C44), FCC 2:1:1 (5990A step 5)
print(f"c_bulk/c_shear = {ratio_c:.4f} (+15.47%); induced coeff ratio if cutoffs")
print(f"set by sector speed: (c_bulk/c_shear)^2 = {ratio_c**2:.4f}")
print("=> modes coupled to sector cones induce sector metrics, not one frame;")
print("   common covariant coupling = single-cone premise in disguise.")

print("\n== 7. Mode-counting fluctuation noise is not a propagator ==")
for L_over_a in (10, 1e3, 1e10):
    Nmodes = L_over_a**3
    print(f"L/a={L_over_a:.0e}: delta h ~ 1/sqrt(N) = {1/math.sqrt(Nmodes):.3e} (white noise, no 1/k^2 pole)")
print("\nDONE")
