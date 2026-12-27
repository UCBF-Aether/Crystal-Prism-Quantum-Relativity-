import math
G=6.67430e-11; a0=1.043442e-10; V=234e3; Msun=1.98847e30; AU=1.495978707e11; pc=3.085677581e16; kpc=1e3*pc
Q2base=2.2e-26; bound=5.2e-27
print(f"required D <= {bound/Q2base:.3f} suppression {Q2base/bound:.2f}x")
# environments: name, M_enc kg, r m, g_int approx GM/r2 or given
envs=[
 ("Earth-Sun",1.0*Msun,1*AU,None),
 ("Mercury-Sun",1.0*Msun,0.387*AU,None),
 ("Neptune-Sun",1.0*Msun,30*AU,None),
 ("wide binary 10kAU",1.0*Msun,10000*AU,None),
 ("galaxy disk R8kpc Mbar6e10",6e10*Msun,8*kpc,None),
 ("galaxy outer R20kpc",8e10*Msun,20*kpc,None),
 ("cluster R500 6e14",6e14*Msun,1e3*kpc,None),
]
for name,M,r,_ in envs:
    g=G*M/r**2; Ra0=math.sqrt(G*M/a0); H=r/2
    rho=3*M/(4*math.pi*r**3); lam=V/math.sqrt(G*rho)
    DA={gd:1/(1+(g/(gd*a0))**1) for gd in [10,100,1000,1280]}
    DB=min(1,(2*H/Ra0)); DC=1/(1+(r/lam)**2); DCe=math.exp(-r/lam)
    print(f"{name}: g/a0={g/a0:.3g} Ra0/r={Ra0/r:.3g} rho={rho:.3g} lam/r={lam/r:.3g}")
    print(f"  A D(gD10/100/1000/1280)={[f'{v:.3g}' for v in DA.values()]} B D={DB:.3g} C D={DC:.3g} Cexp={DCe:.3g} Q2_A100={Q2base*DA[100]:.3g} Q2_B={Q2base*DB:.3g} Q2_C={Q2base*DC:.3g}")
# robustness A: threshold range where Solar D<0.236 and galaxy D>0.8
gE=G*Msun/AU**2; gG=G*6e10*Msun/(8*kpc)**2
for p in [0.5,1,2]:
    # D<0.236 => gD < gE/( (1/.236-1)^(1/p)); Dgal>0.8 => gD> gG/((1/.8-1)^(1/p))
    hi=gE/((1/0.236-1)**(1/p))/a0; lo=gG/((1/0.8-1)**(1/p))/a0
    print(f"A p={p}: gD/a0 window ({lo:.3g}, {hi:.3g}) width {math.log10(hi/lo):.2f} dex")
# B galaxy retention p scan
for p in [0.5,1,2]:
    vals=[]
    for name,M,r,_ in envs:
        Ra0=math.sqrt(G*M/a0); vals.append(min(1,(r/Ra0)**p))
    print(f"B p={p} D Earth/galaxy/cluster {vals[0]:.3g}/{vals[4]:.3g}/{vals[6]:.3g}")
print("beta: mu_pi/2 unchanged by construction if D multiplies EFE coupling only; galaxy EFE retention = D_galaxy above")
