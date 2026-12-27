#!/usr/bin/env python3
"""6011A P-screen-E from GR bridge steps. Stdlib, no fit."""
import math
G=6.67430e-11; c=299792458.0; Msun=1.98847e30; AU=1.495978707e11
a0=1.043442e-10; C44=4.6205e34; K=4/3*C44  # bridge step5 FCC K/C44=4/3
print("Bridge steps cited: 1 profile anchored,2 clock kt=1,4 ruler sigma=rho GM/r eps=sigma/K,5 FCC ratios,6 bulk ks=1,7 gamma=ks,8 n,9 Newtonian,11 beta gap")
print(f"K={K:.3e} Pa rho_med=K/c^2={K/c**2:.3e} kg/m3 (step4+6: ks=rho c^2/K=1)")
print(f"UV/IR gap K/(a0^2/G)={K/(a0*a0/G):.3e}")
# Required screening (6010A)
for alpha in (0.1,0.5,0.9,1.0):
    print(f"alpha={alpha}: gE flux Newtonian coeff 1-a^2={1-alpha**2:.3f} -> deep 0; screening delta coeff {alpha**2:.3f} -> 1 (x GM)")
# Literal bridge stress as Einstein source: u=0.5 K eps^2, eps=s=GM/(r c^2)
# M_enc(<r) ~ int u/c^2 4pi r^2 dr (from ~0, integrand const) =2pi K (GM)^2 r/c^6? check: u/c2=0.5K G2M2/(r2 c6); *4pi r2 dr=2pi K G2M2/c6 dr
# delta flux = G M_enc ; ratio to GM = 2pi K G M r / c^6 *? G*2pi K G2M2 r/c6/(GM)=2pi K G2 M r/c6
for name,M,r in [("Sun@1AU",Msun,AU),("galaxy 5e10Msun@10kpc",5e10*Msun,10*3.085677581e19)]:
    ratio=2*math.pi*K*G**2*M*r/c**6
    s=G*M/(r*c*c)
    print(f"{name}: s={s:.3e} literal strain-energy screening ratio delta_flux/(GM)={ratio:.3e} sign=+ (adds mass, anti-screen)")
    # first-order density perturbation drho=rho*eps even larger, background-subtraction dependent
    print(f"  drho=rho*s={K/c**2*s:.3e} kg/m3 vs mean source density M/(4/3pi r^3)={M/(4/3*math.pi*r**3):.3e}")
# a0-scale tick stress u~(a0^2/G)F: delta flux ratio at transition
for Vf in (162e3,234e3):
    print(f"a0-scale stress under-screen ratio ~Vf^2/c^2={Vf**2/c**2:.3e} at transition (need O(1))")
# Candidate constraint-mixing f(g) chosen by design (NOT derived): f=(1-a^2)*x/(1+x), x=g_tot/a0
# total g = f*gN + alpha*gPhi ; scalar: mu(gPhi/(s a0))gPhi=alpha gN, s=a^-3
# solve numeric vs simple-nu MOND g=nu(gN/a0)gN, nu=0.5+sqrt(.25+a0/gN)
def solve(alpha,gN):
    s=alpha**-3; lo,hi=0,10*math.sqrt(gN*a0)+10*gN
    for _ in range(200):
        g=(lo+hi)/2
        # gPhi from flux: mu(y) y s a0 = alpha gN, y=gPhi/(s a0); mu=y/(1+y)
        # y^2/(1+y)=alpha gN/(s a0)=alpha^4 gN/a0
        q=alpha**4*gN/a0; y=(q+math.sqrt(q*q+4*q))/2; gPhi=y*s*a0
        f=(1-alpha**2)*(g/a0)/(1+g/a0)
        val=f*gN+alpha*gPhi
        if val<g: hi=g
        else: lo=g
    return (lo+hi)/2
for alpha in (0.5,0.9):
    for gN in (100*a0,a0,0.01*a0):
        g=solve(alpha,gN); nu=0.5+math.sqrt(0.25+a0/gN)
        print(f"candidate f alpha={alpha} gN/a0={gN/a0:g}: g/gN={g/gN:.4f} simple-nu={nu:.4f} ratio={g/(nu*gN):.4f}")
print("alpha=1: f_N=0 singular (6010A); khronometric coeff O(1) for O(1) screening => alpha1/alpha2 generically O(1) vs bounds ~1e-4/1e-7 unless tuned hypersurface")
print("Double-count: bridge step4-7 ruler strain already IS spatial metric gamma; adding its T_munu to EH counts ruler twice, same junction as 6009A")
