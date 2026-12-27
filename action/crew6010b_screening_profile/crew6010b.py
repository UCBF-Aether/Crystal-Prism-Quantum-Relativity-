#!/usr/bin/env python3
"""Crew 6010B: scalar screening / fifth force / EFE / Solar System /
action-profile galaxy rescore. Stdlib + numpy (benchmark scorer).
Action input (6009A/C): mu(x)=x/(1+x), x=g/a0, cosmic a0.
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.expanduser('~/workspace/theory/benchmark'))
import score_benchmark as sb

G=6.67430e-11; MSUN=1.98847e30; AU=1.495978707e11; KPC=3.08567758e19
A0=1.043442e-10; A0_LOCAL=1.1375e-10; GM_SUN=G*MSUN
print("=== 1. Solar System: spherical action profile (no EFE) ===")
print("mu(x)=x/(1+x); 1-mu~1/x tail; g=gN+a0 asymptotically (delta g->a0)")
planets=[("Mercury",0.387,0.241),("Venus",0.723,0.615),("Earth",1.0,1.0),
         ("Mars",1.524,1.881),("Jupiter",5.20,11.86),("Saturn",9.54,29.45),
         ("Uranus",19.2,84.0),("Neptune",30.1,164.8)]
for name,au,per in planets:
    r=au*AU; gN=GM_SUN/r**2; y=gN/A0
    # solve x^2/(1+x)=y  (x=g/a0)
    x=0.5*(y+math.sqrt(y*y+4*y)); g=x*A0; dg=g-gN
    eps=dg/gN
    # constant radial accel perihelion rate approx -eps*n (near-circular)
    prec_as_cy=-eps*(2*math.pi/per)*100*206265
    print(f"{name:8s} r={au:6.3f}AU gN={gN:.3e} gN/a0={y:.3e} 1-mu={1/(1+x):.3e} "
          f"dg={dg:.3e} m/s2 dg/gN={eps:.3e} dperi~{prec_as_cy:+.3f} arcsec/cy")
rM=math.sqrt(GM_SUN/A0)
print(f"Sun MOND radius rM=sqrt(GM/a0)={rM/AU:.0f} AU; Vf_sun={(GM_SUN*A0)**0.25:.1f} m/s")
print(f"Q2 scale sqrt(a0^3/GM)={math.sqrt(A0**3/GM_SUN):.3e} s^-2")
# Blanchet&Novak 2011 mu1 (=y/(1+y), exactly ours): Q2=3.8e-26, q2=0.33
# at a0=1.2e-10, ge=1.9e-10 (eta=1.58). Scale sqrt(a0^3) to CPQR cosmic;
# q2(eta) variation not recomputed -> order estimate, labeled.
for a0,lab in [(A0,'cosmic'),(A0_LOCAL,'local')]:
    q2=3.8e-26*(a0/1.2e-10)**1.5
    print(f"Q2(mu1 scaled,{lab} a0) ~ {q2:.2e} s^-2  vs Park2026 (1.6+-1.8)e-27: "
          f"excess {(q2-1.6e-27)/1.8e-27:.1f} sigma, {q2/5.2e-27:.1f}x 2sig upper; "
          f"vs Hees2014 (3+-3)e-27: {(q2-3e-27)/3e-27:.1f} sigma")
print("BN2011 table (a0=1.2e-10): mu1 3.8e-26, mu2 2.2e-26, mu20 2.1e-27,")
print("  mu_exp 3.0e-26, mu_TeVeS 4.1e-26 s^-2. Only mu20 passes Park 2sig.")

print("\n=== 2. Shipped vortex profile screening (point-mass Sun, diagnostic) ===")
print("Vv=Vf(1-exp(-(R/r0)^beta)), dg=Vv^2/R; r0=R_a0 assumed (gas law N/A Sun)")
Vf=(GM_SUN*A0)**0.25
for beta in (0.887,0.9):
    for name,au,per in planets[::2]:
        R=au*AU; Vv=Vf*(1-math.exp(-(R/rM)**beta)); dg=Vv**2/R
        print(f" beta={beta} {name:8s} Vv={Vv:.4f} m/s dg={dg:.3e} m/s2 dg/a0={dg/A0:.2e}")
print("Inner dg->0 as R^(2beta-1): turn-on screens; action mu does not.")

print("\n=== 3. Fifth-force scalar-tensor reading vs Cassini gamma ===")
# gamma-1 = -2 alpha^2/(1+alpha^2); Cassini gamma-1=(2.1+-2.3)e-5
for bound in (2.3e-5, 2.1e-5+2*2.3e-5):
    # 2a^2/(1+a^2)=bound
    a=math.sqrt(bound/(2-bound))
    print(f"|gamma-1|<{bound:.1e} -> alpha<{a:.4f}, alpha^2<{a*a:.2e}; "
          f"galaxy boost O(1) needs screening suppression >{1/(a*a):.1e}x "
          f"between galaxy outskirts and Solar System if alpha~1 there")
print("AQUAL reading avoids gamma fifth force only if Phi IS the metric")
print("potential (6009 junction); then Q2/perihelion above apply instead.")

print("\n=== 4. External field effect (AQUAL linearization) ===")
print("mu_e=xe/(1+xe), L_e=dlnmu/dlnx=1/(1+xe), G_eff~G/mu_e (perp),")
print("anisotropy stretch sqrt(1+L_e); internal Newtonianized when ge>>g_int")
for xe in (0.1,0.5,1.0,1.82):
    mu=xe/(1+xe); L=1/(1+xe)
    print(f" ge/a0={xe:4.2f} mu_e={mu:.3f} L_e={L:.3f} G_eff/G={1/mu:.3f} "
          f"sqrt(1+L)={math.sqrt(1+L):.3f} BTFR Vf suppressed x{mu**0.25:.3f} (deep limit)")
ge=1.9e-10
print(f"Sun: ge=1.9e-10, ge/a0_cosmic={ge/A0:.2f}, ge/a0_local={ge/A0_LOCAL:.2f}")
print("Shipped vortex law: NO EFE term (r0 gas law + BTFR only) -> action")
print("implies EFE, shipped profile does not. Named inconsistency.")

print("\n=== 5. Galaxy rescore: action profile vs shipped (pure, 0 knobs) ===")
def nu_simple_pred(a0):
    return lambda g: sb.mond_pred(g, a0)
def mu_n_pred(n, a0=A0):
    def pred(g):
        vb2=np.maximum(g['Vbar']**2,0.0)
        y=np.maximum(vb2*1e6/np.maximum(g['R']*KPC,1e-10)/a0,1e-30)  # gN/a0
        # solve x^2/(1+x^n)^(1/n)=y for x=g/a0, Newton in log x
        lx=0.5*np.log(y)  # deep guess
        for _ in range(60):
            x=np.exp(lx); xn=x**n
            f=2*lx-(1.0/n)*np.log1p(xn)-np.log(y)
            df=2-xn/(1+xn)
            lx=lx-f/df
        x=np.exp(lx)
        return np.sqrt(np.maximum(vb2*(x/np.maximum(y,1e-30)),0.0))
    return pred
sb.register_law('action_mu1_local',0,predict_fn=nu_simple_pred(A0_LOCAL))
for n in (1,2,5,10,20):
    sb.register_law(f'mu{n}',0,predict_fn=mu_n_pred(n))
# sanity: mu1 must equal mond_cosmic
files=['sparc171.csv','oos.csv','apertif333.csv','wallaby188.csv']
laws=['gaslaw','zeroknob','mond_cosmic','action_mu1_local','mond_textbook','rar']
for f in files:
    res=sb.score_file(os.path.expanduser('~/workspace/theory/benchmark/'+f),laws,modes=('pure',),distances='cf4')
    print(f"-- {f}")
    for ln in laws:
        med,mean,n=res[(ln,'pure')]
        print(f"   {ln:18s} n={n} median={med:.2f} mean={mean:.2f}")
print("\n-- sharpness tradeoff mu_n (cosmic a0), pure")
for f in ['sparc171.csv','oos.csv','wallaby188.csv']:
    res=sb.score_file(os.path.expanduser('~/workspace/theory/benchmark/'+f),[f'mu{n}' for n in (1,2,5,10,20)],modes=('pure',),distances='cf4')
    line=f"-- {f}: "
    for n in (1,2,5,10,20):
        med,mean,nn=res[(f'mu{n}','pure')]
        line+=f"n={n} {med:.2f}/{mean:.2f}  "
    print(line)
print("\nDONE")
