#!/usr/bin/env python3
"""Crew 6036 tidal Tc/gamma derivation audit. Stdlib only."""
import math, json, random
random.seed(6036)
checks=[]
def check(name,cond,detail=""):
    checks.append((name,bool(cond),detail)); print(("PASS " if cond else "FAIL ")+name+" "+detail)
# imports / constants
u,v,w=0.184,0.064,-0.824; C=16*u+4*v-2*abs(w)
a0=1.043442e-10; Omega0=4.4592e-16; V=234e3; C44=4.6205e34
AU=1.495978707e11; r0=7539*AU; lam=1e4*AU; c=299792458.0; G=6.67430e-11
Tc=2*a0/r0
Agal,Adom=1/16,1/8
r_gal=-C*Agal**2/2; r_dom=-C*Adom**2/2; dr=r_dom-r_gal
print(f"C={C:.4f} Tc={Tc:.4e} r_gal={r_gal:.6f} r_dom={r_dom:.6f} dr={dr:.6f}")
check("C 6028",abs(C-1.551)<0.002,f"C={C:.4f}")
check("Tc 6033",abs(Tc/1.85e-25-1)<0.01,f"Tc={Tc:.3e}")
# tetrahedral modes
n=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
n=[tuple(x/math.sqrt(3) for x in t) for t in n]
def e_vals(radial):
    # E eigenvalues diag(-T,T/2,T/2) in radial frame; e_a/T = 1/2-3/2 cos^2
    L=math.sqrt(sum(x*x for x in radial)); rh=tuple(x/L for x in radial)
    return [0.5-1.5*sum(a*b for a,b in zip(na,rh))**2 for na in n]
for name,rad,exp in [("[100]",(1,0,0),[0,0,0,0]),
                     ("[110]",(1,1,0),[-0.5,0.5,0.5,-0.5]),
                     ("[111]",(1,1,1),[-1,1/3,1/3,1/3])]:
    e=e_vals(rad); print(name,"e/T=",[round(x,6) for x in e],"sum",sum(e))
    check(f"e {name}",all(abs(a-b)<1e-12 for a,b in zip(sorted(e),sorted(exp))))
# random orientations: sum e =0 always (trace), variance
maxsum=0; vars_=[]
for _ in range(2000):
    rad=[random.gauss(0,1) for _ in range(3)]; e=e_vals(rad)
    maxsum=max(maxsum,abs(sum(e))); vars_.append(sum(x*x for x in e)/4)
print(f"random orient max|sum e/T|={maxsum:.2e} mean Var(e/T)={sum(vars_)/len(vars_):.4f} (analytic 1/5=0.2?)")
check("trace zero all orientations",maxsum<1e-12)
# Landau minimization over x>=0, phase-locked w term -2|w|sqrt(prod x)
def F(x,ra):
    S=sum(x); prod=math.prod(x)
    return sum(r*xi for r,xi in zip(ra,x))+u*S*S+v*sum(xi*xi for xi in x)-2*abs(w)*math.sqrt(max(prod,0))
def minimize(ra):
    # Nelder-Mead in y=log x plus boundary candidates (subsets)
    best=(1e99,None)
    for mask in range(1,16):
        idx=[i for i in range(4) if mask>>i &1]
        # NM on log x_idx
        m=len(idx); x0=[math.log(Agal**2)]*m
        pts=[x0[:]]+[ [x0[j]+(0.5 if j==i else 0) for j in range(m)] for i in range(m)]
        def val(y):
            x=[0.0]*4
            for j,i in enumerate(idx): x[i]=math.exp(max(min(y[j],5),-30))
            return F(x,ra)
        vals=[val(p) for p in pts]
        for _ in range(600):
            order=sorted(range(m+1),key=lambda i:vals[i]); pts=[pts[i] for i in order]; vals=[vals[i] for i in order]
            if max(abs(vals[i]-vals[0]) for i in range(m+1))<1e-14: break
            cent=[sum(pts[i][j] for i in range(m))/m for j in range(m)]
            xr=[cent[j]+(cent[j]-pts[-1][j]) for j in range(m)]; vr=val(xr)
            if vr<vals[0]:
                xe=[cent[j]+2*(cent[j]-pts[-1][j]) for j in range(m)]; ve=val(xe)
                pts[-1],vals[-1]=(xe,ve) if ve<vr else (xr,vr)
            elif vr<vals[-2]: pts[-1],vals[-1]=xr,vr
            else:
                xc=[cent[j]+0.5*(pts[-1][j]-cent[j]) for j in range(m)]; vc=val(xc)
                if vc<vals[-1]: pts[-1],vals[-1]=xc,vc
                else:
                    for i in range(1,m+1):
                        pts[i]=[pts[0][j]+0.5*(pts[i][j]-pts[0][j]) for j in range(m)]; vals[i]=val(pts[i])
        i=min(range(m+1),key=lambda i:vals[i]); x=[0.0]*4
        for j,k in enumerate(idx): x[k]=math.exp(max(min(pts[i][j],5),-30))
        if vals[i]<best[0]: best=(vals[i],x)
    return best
S0=4*Agal**2
for name,rad in [("[100]",(1,0,0)),("[110]",(1,1,0)),("[111]",(1,1,1))]:
    e=e_vals(rad)
    for s in [0.1,0.5,1.0,2.0,3.0]:
        # delta r_a = -gamma*T*e_a ; s = gamma*T/|r_gal|
        ra=[r_gal - s*abs(r_gal)*ei for ei in e]
        f,x=minimize(ra); S=sum(x)
        print(f"{name} s={s}: S/S0={S/S0:.4f} Aeff={math.sqrt(S/4):.4f} x={[round(xi,5) for xi in x]} F={f:.3e}")
# required couplings
gamma_req=abs(dr)/Tc
gamma2_req=abs(dr)/(1.5*Tc**2)  # E:E=3/2 T^2
print(f"gamma_req(uniform linear)={gamma_req:.4e} s^2  gamma2_req(scalar E:E)={gamma2_req:.4e} s^4")
print(f"1/sqrt(gamma_req)={1/math.sqrt(gamma_req):.4e} s^-1 ratio Omega0={1/math.sqrt(gamma_req)/Omega0:.3e}")
cands={
 "tau^2=1/Omega0^2":1/Omega0**2,
 "(lambda_chi/c)^2":(lam/c)**2,
 "(r0/c)^2(calib)":(r0/c)**2,
 "(a_Fermi/c)^2 a=1e-26":(1e-26/c)**2,
 "1/H0^2 H0=67.48km/s/Mpc":1/(67.48e3/3.085677581e22)**2,
}
for k,val in cands.items():
    print(f"gamma cand {k}: {val:.4e} ratio to req {val/gamma_req:.3e} delta_r at Tc={val*Tc:.3e}")
# strain route: gamma=(dr/deps)*L^2/c^2
for Lname,L in [("a=1e-26",1e-26),("lambda",lam),("r0",r0)]:
    eps=Tc*L*L/c**2
    print(f"strain L={Lname}: eps(Tc)={eps:.3e} dr/deps needed={abs(dr)/eps:.3e} (natural 1..{1/abs(r_gal):.0f})")
L_needed=c*math.sqrt(gamma_req/100); L_needed1=c*math.sqrt(gamma_req)
print(f"L needed dr/deps=100: {L_needed:.3e} m={L_needed/3.0857e19:.2f} kpc; =1: {L_needed1:.3e} m")
# scalar elastic route gamma2 = C44 L^4/(f0 A_dom^2 c^4) (order-unity coeff)
for f0 in [2.1e-3,0.1,6.0]:
    L=(gamma2_req*f0*Adom**2*c**4/C44)**0.25
    print(f"scalar elastic f0={f0}: L required={L:.3e} m={L/AU:.3f} AU")
for Lname,L in [("lambda",lam),("r0",r0),("1AU",AU)]:
    for f0 in [2.1e-3,6.0]:
        g2=C44*L**4/(f0*Adom**2*c**4)
        print(f" gamma2 elastic L={Lname} f0={f0}: {g2:.3e} ratio req {g2/gamma2_req:.3e}")
# f0 upper window from galaxy dynamical density
Rgal=8*3.0857e19; rho_dyn=V**2/(4*math.pi*G*Rgal**2)
du_coeff=abs(r_dom*Adom**2-r_gal*Agal**2)
print(f"rho_dyn(8kpc)={rho_dyn:.3e} kg/m3 rho c2={rho_dyn*c*c:.3e} J/m3; Delta(rA2)={du_coeff:.3e} f0<<{rho_dyn*c*c/du_coeff:.3e} for Delta u<<rho c2")
# coupling energy / backreaction at f0 floor
for f0 in [2.1e-3,6.0]:
    uu=f0*abs(dr)*(4*Adom**2); vol=4*math.pi/3*r0**3; E=uu*vol
    print(f"f0={f0}: u_coup={uu:.3e} J/m3 E_dom={E:.3e} J E/(Msun c2)={E/(1.9885e30*c*c):.3e}")
# profile tail mean: source capped inside RT, (RT/R)^(3p) outside
f_fill=2.05e-5; xmax=f_fill**(-1/3)
tail_lin=3*math.log(xmax); tail_quad=3/(6-3)
print(f"tail/core linear p=1 (cutoff xmax={xmax:.1f}): {tail_lin:.2f}; scalar p=2: {tail_quad:.2f}; mean ratio scalar/linear={(1+tail_quad)/(1+tail_lin):.3f}")
print(f"mean chi_gal scalar est = 0.0089*{(1+tail_quad)/(1+tail_lin):.3f} = {0.0089*(1+tail_quad)/(1+tail_lin):.4f} (6033 linear mean, borderline vs 0.0101)")
check("gamma req arithmetic",abs(gamma_req*Tc-abs(dr))<1e-15)
check("gamma2 req arithmetic",abs(gamma2_req*1.5*Tc**2-abs(dr))<1e-15)
check("no natural gamma within factor 3",all(not(1/3<val/gamma_req<3) for k,val in cands.items() if 'calib' not in k))
summary=dict(C=C,Tc=Tc,r_gal=r_gal,r_dom=r_dom,dr=dr,gamma_req=gamma_req,gamma2_req=gamma2_req,
 tail_lin=tail_lin,tail_quad=tail_quad,checks=[c[0] for c in checks if c[1]],npass=sum(c[1] for c in checks),ntot=len(checks))
json.dump(summary,open("summary.json","w"),indent=2)
print(f"CHECKS {summary['npass']}/{summary['ntot']}")

print("--- large-s scan [111]/[110] (chi source needs S/S0=4) ---")
for name,rad in [("[110]",(1,1,0)),("[111]",(1,1,1))]:
    e=e_vals(rad)
    for s in [5,10,20,50]:
        ra=[r_gal - s*abs(r_gal)*ei for ei in e]
        f,x=minimize(ra); print(f"{name} s={s}: S/S0={sum(x)/S0:.4f} x={[round(xi,5) for xi in x]}")
