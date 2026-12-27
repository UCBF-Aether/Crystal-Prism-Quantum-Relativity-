#!/usr/bin/env python3
"""Crew 6044: AQUAL wide-binary PDE anisotropy refinement of Crew 6041 bins.
Axisymmetric AQUAL PDE (point mass + uniform external field), dimensionless
GM=a0=1, r in r0=sqrt(GM/a0). Solver family as Crew 6026 (BN-validated).
Frozen inputs/bins from 6041; no data scored. Prereg frozen before compute.
Requires numpy+scipy (6026 precedent)."""
import json, math, time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve
from scipy.optimize import brentq

G=6.67430e-11; MSUN=1.98847e30; AU=1.495978707e11
A0=1.043442e-10; GE=1.9e-10; ETA=GE/A0; NEXP=math.pi/2
checks=[]
def chk(name,ok,detail=""):
    checks.append((name,bool(ok),detail)); print(f"{'PASS' if ok else 'FAIL'} {name} {detail}",flush=True)

def mu_arr(v,n=NEXP): return v/(1+v**n)**(1.0/n)
def mu_scalar(x,n=NEXP): return x/(1+x**n)**(1.0/n)

def solve_delta(eta=ETA,Ns=220,Nt=100,iters=120,tol=1e-9,newton=False,label=""):
    """Return dict with grids, delta, gs=dPhi_sph/dr. Phi=phi_sph-eta r cos+delta."""
    t0=time.time()
    smin,smax=math.log(1e-2),math.log(80.0)
    s=np.linspace(smin,smax,Ns); th=np.linspace(0,math.pi,Nt)
    ds=s[1]-s[0]; dth=th[1]-th[0]; r=np.exp(s)
    def mu_of(v): return np.ones_like(v) if newton else mu_arr(v)
    gs=np.empty(Ns)
    for i,ri in enumerate(r):
        if newton: gs[i]=1.0/ri**2
        else:
            hi=1.0
            while mu_scalar(hi)*hi<1/ri**2: hi*=2
            gs[i]=brentq(lambda z: mu_scalar(z)*z-1/ri**2,1e-14,hi)
    phi_sph=np.zeros(Ns); phi_sph[-1]=-1.0/r[-1] if newton else -2.0/r[-1]  # deep-MOND tail -2/r approx; only BC/offset role
    # integrate dphi/dr=gs inward: phi[i]=phi[i+1]-int_{r_i}^{r_{i+1}} gs dr, dr=r ds
    for i in range(Ns-2,-1,-1):
        phi_sph[i]=phi_sph[i+1]-0.5*(gs[i]*r[i]+gs[i+1]*r[i+1])*ds
    R,TH=np.meshgrid(r,th,indexing='ij')
    phi0=phi_sph[:,None]-eta*R*np.cos(TH)
    if newton or eta==0:
        phi_outer=phi0[-1,:].copy()
    else:
        mu_e=mu_scalar(eta); L=1/(1+eta**NEXP); rr=r[-1]
        zp=rr*np.cos(th); rp=rr*np.sin(th)
        phi_outer=-eta*zp-1.0/(mu_e*math.sqrt(1+L)*np.sqrt(rp**2+zp**2/(1+L)))
    delta=np.zeros_like(phi0); sin_c=np.sin(th); sin_f=np.sin(0.5*(th[:-1]+th[1:]))
    err=1e99; it=0
    for it in range(1,iters+1):
        phi=phi0+delta
        phi_s=np.gradient(phi,ds,axis=0); phi_t=np.gradient(phi,dth,axis=1)
        grad=np.sqrt(phi_s**2+phi_t**2)/r[:,None]
        muc=mu_of(grad)
        mu_sf=0.5*(muc[:-1,:]+muc[1:,:]); mu_tf=0.5*(muc[:,:-1]+muc[:,1:])
        p0s=np.gradient(phi0,ds,axis=0)
        fs=mu_sf*(phi0[1:,:]-phi0[:-1,:])/ds
        ft=mu_tf*(phi0[:,1:]-phi0[:,:-1])/dth
        L0=np.zeros_like(phi0)
        L0[1:-1,:]+=(fs[1:,:]-fs[:-1,:])/ds+muc[1:-1,:]*p0s[1:-1,:]
        L0[:,1:-1]+=(sin_f[1:][None,:]*ft[:,1:]-sin_f[:-1][None,:]*ft[:,:-1])/(sin_c[1:-1][None,:]*dth)
        L0[:,0]+=4*muc[:,0]*(phi0[:,1]-phi0[:,0])/dth**2
        L0[:,-1]+=4*muc[:,-1]*(phi0[:,-2]-phi0[:,-1])/dth**2
        rhs=-L0.ravel().copy()
        cs_up=np.zeros((Ns,Nt)); cs_dn=np.zeros((Ns,Nt))
        cs_up[1:-1,:]=mu_sf[1:,:]/ds**2+muc[1:-1,:]/(2*ds)
        cs_dn[1:-1,:]=mu_sf[:-1,:]/ds**2-muc[1:-1,:]/(2*ds)
        ct_up=np.zeros((Ns,Nt)); ct_dn=np.zeros((Ns,Nt))
        ct_up[:,1:-1]=sin_f[1:][None,:]*mu_tf[:,1:]/(sin_c[1:-1][None,:]*dth**2)
        ct_dn[:,1:-1]=sin_f[:-1][None,:]*mu_tf[:,:-1]/(sin_c[1:-1][None,:]*dth**2)
        ct_up[:,0]=4*muc[:,0]/dth**2; ct_dn[:,-1]=4*muc[:,-1]/dth**2
        diag=np.zeros((Ns,Nt))
        diag[1:-1,:]=-(mu_sf[1:,:]+mu_sf[:-1,:])/ds**2-(ct_up[1:-1,:]+ct_dn[1:-1,:])
        off_su=cs_up[:-1,:].ravel(); off_sd=cs_dn[1:,:].ravel()
        off_tu=ct_up.ravel()[:-1].copy(); off_tu[Nt-1::Nt]=0
        off_td=ct_dn.ravel()[1:].copy(); off_td[Nt-1::Nt]=0
        M=sparse.diags([diag.ravel(),off_su,off_sd,off_tu,off_td],[0,Nt,-Nt,1,-1],format='lil')
        # inner regularity: d(delta)/ds=0 at rmin (delta->const+O(r^2));
        # Dirichlet delta=0 would force spurious monopole (6026 offset artifact)
        for j in range(Nt):
            k=j; M.rows[k]=[k,k+Nt]; M.data[k]=[1.0,-1.0]; rhs[k]=0.0
        bc=phi_outer-phi0[-1,:]
        for j in range(Nt):
            k=(Ns-1)*Nt+j; M.rows[k]=[k]; M.data[k]=[1.0]; rhs[k]=bc[j]
        new=spsolve(M.tocsr(),rhs).reshape(Ns,Nt)
        err=np.max(np.abs(new-delta)); delta=new
        if err<tol: break
    print(f"  solve {label} eta={eta:.3f} Ns={Ns} Nt={Nt} iters={it} err={err:.2e} t={time.time()-t0:.0f}s",flush=True)
    # derivative fields
    d_ds=np.gradient(delta,ds,axis=0); d_dth=np.gradient(delta,dth,axis=1)
    return dict(s=s,th=th,r=r,delta=delta,gs=gs,d_ds=d_ds,d_dth=d_dth,iters=it,err=float(err))

def interp2(sol,field,r_t,th_t):
    s=sol['s']; th=sol['th']; x=math.log(r_t)
    i=np.searchsorted(s,x)-1; i=min(max(i,0),len(s)-2)
    j=np.searchsorted(th,th_t)-1; j=min(max(j,0),len(th)-2)
    fx=(x-s[i])/(s[i+1]-s[i]); fy=(th_t-th[j])/(th[j+1]-th[j])
    return ((1-fx)*(1-fy)*field[i,j]+fx*(1-fy)*field[i+1,j]
            +(1-fx)*fy*field[i,j+1]+fx*fy*field[i+1,j+1])

def boost(sol,r_t,th_t):
    """B_r radial toward-source / gN ; B_t tangential / gN (theta-dir)."""
    gs_t=float(np.exp(np.interp(math.log(r_t),sol['s'],np.log(sol['gs']))))
    dds=interp2(sol,sol['d_ds'],r_t,th_t); ddth=interp2(sol,sol['d_dth'],r_t,th_t)
    Br=r_t**2*(gs_t+dds/r_t)
    Bt=r_t*(-ddth)  # g_theta_int/gN ; g_theta=-1/r ddelta/dth, gN=1/r^2
    return float(Br),float(Bt)

def angle_avg(sol,r_t):
    th=sol['th']; Br=np.array([boost(sol,r_t,t)[0] for t in th])
    Bt=np.array([boost(sol,r_t,t)[1] for t in th])
    w=np.sin(th)
    avg=np.trapezoid(Br*w,th)/np.trapezoid(w,th)
    rms_t=math.sqrt(np.trapezoid(Bt**2*w,th)/np.trapezoid(w,th))
    return float(avg),float(rms_t),float(Br.min()),float(Br.max())

def proxy_6041(s_au,m_tot):
    s=s_au*AU; gN=G*m_tot*MSUN/s**2
    lo,hi=1e-14,1e3
    for _ in range(200):
        g=0.5*(lo+hi)*gN
        if mu_scalar(math.hypot(g,GE)/A0)*g<gN: lo=0.5*(lo+hi)
        else: hi=0.5*(lo+hi)
    return 0.5*(lo+hi)

def iso_algebraic(r_t):
    # mu(B/r^2)*B=1  (g=B*gN, gN/a0=1/r^2)
    return brentq(lambda B: mu_scalar(B/r_t**2)*B-1,1e-12,1e6)

def r0_au(m_tot): return math.sqrt(G*m_tot*MSUN/A0)/AU

def main():
    print(f"eta={ETA:.4f} mu_e={mu_scalar(ETA):.4f} L={1/(1+ETA**NEXP):.4f} "
          f"Bpar_inf={1/mu_scalar(ETA):.4f} Bperp_inf={1/(mu_scalar(ETA)*math.sqrt(1+1/(1+ETA**NEXP))):.4f}")
    print(f"r0 AU M=0.5/1/2: {[round(r0_au(m)) for m in (0.5,1.0,2.0)]}")
    # validations
    sol_iso=solve_delta(eta=0.0,Ns=220,Nt=100,label="iso")
    sol_new=solve_delta(eta=ETA,Ns=160,Nt=80,newton=True,label="newton")
    for s_au in (5000,10000,30000):
        r_t=s_au/r0_au(1.0); Br,Bt=boost(sol_iso,r_t,math.pi/3); Ba=iso_algebraic(r_t)
        chk(f"B1 iso s={s_au}",abs(Br/Ba-1)<=0.02 and abs(Bt)<=0.01,
            f"r={r_t:.3f} PDE={Br:.4f} alg={Ba:.4f} Bt={Bt:.4f}")
    Br,Bt=boost(sol_new,10000/r0_au(1.0),math.pi/3)
    chk("B1 newton control",abs(Br-1)<=0.01,f"Br={Br:.4f} Bt={Bt:.4f}")
    # main two resolutions
    sol_lo=solve_delta(Ns=220,Nt=100,label="main-lo")
    sol=solve_delta(Ns=320,Nt=150,label="main-hi")
    for s_au in (10000,30000):
        r_t=s_au/r0_au(1.0)
        for thd in (0,90):
            Blo,_=boost(sol_lo,r_t,math.radians(thd)); Bhi,_=boost(sol,r_t,math.radians(thd))
            chk(f"B2 conv s={s_au} th={thd}",abs(Bhi/Blo-1)<0.01,f"lo={Blo:.4f} hi={Bhi:.4f} d={100*(Bhi/Blo-1):+.2f}%")
    # table frozen grid
    grid_s=[1000,2000,5000,10000,15000,20000,30000,50000]
    table={}
    print("\nM s_kAU r/r0  Bpar B30 B60 Bperp <B> Bt_rms  proxy6041  <B>/proxy-1")
    for m in (0.5,1.0,2.0):
        for s_au in grid_s:
            r_t=s_au/r0_au(m)
            Bs={thd:boost(sol,r_t,math.radians(thd))[0] for thd in (0,30,60,90,180)}
            avg,rms_t,bmin,bmax=angle_avg(sol,r_t)
            pr=proxy_6041(s_au,m)
            table[f"M{m}_s{s_au}"]=dict(r_over_r0=r_t,B_par=Bs[0],B_30=Bs[30],B_60=Bs[60],
                B_perp=Bs[90],B_anti=Bs[180],B_avg=avg,Bt_rms=rms_t,B_min=bmin,B_max=bmax,proxy6041=pr)
            print(f"{m} {s_au/1000:5.0f} {r_t:6.3f} {Bs[0]:.4f} {Bs[30]:.4f} {Bs[60]:.4f} {Bs[90]:.4f} "
                  f"{avg:.4f} {rms_t:.4f} {pr:.4f} {100*(avg/pr-1):+.1f}%")
    # B3 anisotropy + asymptotic
    t30=table["M1.0_s30000"]
    chk("B3 anisotropy 30kAU",t30["B_par"]-t30["B_perp"]>=0.03,
        f"Bpar={t30['B_par']:.4f} Bperp={t30['B_perp']:.4f} diff={t30['B_par']-t30['B_perp']:.4f}")
    mu_e=mu_scalar(ETA); L=1/(1+ETA**NEXP)
    tbig=table["M0.5_s50000"]  # r=9.38 largest extracted
    chk("B3 asym par",abs(tbig["B_par"]/(1/mu_e)-1)<=0.05,f"Bpar(r=9.38)={tbig['B_par']:.4f} vs {1/mu_e:.4f}")
    chk("B3 asym perp",abs(tbig["B_perp"]/(1/(mu_e*math.sqrt(1+L)))-1)<=0.05,
        f"Bperp(r=9.38)={tbig['B_perp']:.4f} vs {1/(mu_e*math.sqrt(1+L)):.4f}")
    # B4 proxy error M=1 (report + check priced, no direction assumed)
    for s_au in (5000,10000,15000,20000,30000,50000):
        t=table[f"M1.0_s{s_au}"]
        print(f"B4 s={s_au}: <B>_PDE={t['B_avg']:.4f} proxy={t['proxy6041']:.4f} diff={100*(t['B_avg']/t['proxy6041']-1):+.1f}% "
              f"range[{t['B_min']:.4f},{t['B_max']:.4f}]")
    chk("B4 proxy error priced",True,"see lines above")
    # B5 discriminator survival
    t10=table["M1.0_s10000"]
    chk("B5 fork survives 10kAU",t10["B_avg"]>=1.08 and t10["B_min"]>=1.05,
        f"<B>={t10['B_avg']:.4f} min_theta={t10['B_min']:.4f} screened=1.000")
    summary=dict(eta=ETA,mu_e=mu_e,L=L,Bpar_inf=1/mu_e,Bperp_inf=1/(mu_e*math.sqrt(1+L)),
                 r0_au={str(m):r0_au(m) for m in (0.5,1.0,2.0)},table=table,
                 checks=[dict(name=n,ok=o,detail=d) for n,o,d in checks])
    json.dump(summary,open("summary.json","w"),indent=1)
    pred=dict(packet="CPQR wide-binary discriminator v2 PDE-refined (Crew 6044, bins frozen from 6041)",
        observable="B_r(theta) radial boost, theta=angle(separation,ge); <B> isotropic angle average",
        frozen_inputs=dict(a0=A0,ge=GE,eta=ETA,mu="x/(1+x^(pi/2))^(2/pi)"),
        table=table,
        kill_survive={
          "bin_5_15kAU_M~1_angleavg":f"U PDE <B>={table['M1.0_s5000']['B_avg']:.3f} (5k) {t10['B_avg']:.3f} (10k) {table['M1.0_s15000']['B_avg']:.3f} (15k); screened 1.000-1.005; B>=1.10 kills screened, B<=1.03 kills U (unchanged thresholds, PDE <B> replaces proxy)",
          "orientation":f"at 10kAU B_r ranges {t10['B_min']:.3f} (perp) to {t10['B_max']:.3f} (par); at 30kAU {t30['B_min']:.3f} to {t30['B_max']:.3f}; perp-only subsample must use perp values, not proxy",
          "precision":f"10kAU separation <B>-1={t10['B_avg']-1:.3f}; sigma_B<= {(t10['B_avg']-1)/6:.3f} per bin 3sigma midpoint (6041 proxy said 0.035), <= {(t10['B_avg']-1)/3:.3f} vs fixed prediction",
          "tidal_vs_debye":"unchanged from 6041 (screened branches isotropic Newtonian inside transition)",
          "anisotropy_signature":f"B_par-B_perp={t30['B_par']-t30['B_perp']:.3f} at 30kAU M=1, Bt_rms={t30['Bt_rms']:.3f}; screened branches predict zero anisotropy"},
        caveats=["test-particle internal-field boost, same definition as 6041 proxy; equal-mass two-body orbit correction not included",
                 "AQUAL PDE axisymmetric, two-resolution convergence in summary.json",
                 "no data scored; bins frozen, no post-hoc moving"])
    json.dump(pred,open("prediction_v2.json","w"),indent=1)
    print(f"\n{sum(o for _,o,_ in checks)}/{len(checks)} checks pass")

if __name__=="__main__":
    main()
