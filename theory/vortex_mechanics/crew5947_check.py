import json, numpy as np
from scipy.special import i0,i1,k0,k1
rng=np.random.default_rng(5947)
beta,a0=0.887,1.043442e-10
G=6.67430e-11; c=299792458.0; g=9.81

def cluster(K,D):
    # b=4 children, offset ratio q=4^(1/D) => R~N^(1/D), leaf r=1
    q=4**(1.0/D); pos=np.zeros((1,3))
    for level in range(K):  # smallest offset first
        off=1.3*q**level; n=len(pos)
        # random orthonormal-ish tetra dirs per parent via random rotation of fixed tetra
        tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
        A=rng.normal(size=(n,3,3)); Q,_=np.linalg.qr(A)
        dirs=np.einsum('nij,kj->nki',Q,tet)  # n,4,3
        pos=(pos[:,None,:]+off*dirs).reshape(-1,3)
    return pos

def a_exp(pos,r_leaf=1.0,npts=8000):
    proj=pos[:,:2]; Rb=np.max(np.linalg.norm(proj,axis=1))+r_leaf
    # uniform disk MC
    u=rng.random(npts); th=rng.random(npts)*2*np.pi
    pts=np.c_[Rb*np.sqrt(u)*np.cos(th),Rb*np.sqrt(u)*np.sin(th)]
    hit=np.zeros(npts,bool)
    for s in range(0,npts,1000):
        d2=((pts[s:s+1000,None,:]-proj[None,:,:])**2).sum(-1)
        hit[s:s+1000]=(d2<=r_leaf**2).any(1)
    return float(hit.mean()*np.pi*Rb**2), float(Rb), float(np.max(np.linalg.norm(pos,axis=1))+r_leaf)

T1={}
for D in [1.5,2.0,2.5,3.0]:
    rows=[]
    for K in [3,4,5,6]:
        pos=cluster(K,D); A,Rb,L=a_exp(pos); N=len(pos)
        rows.append(dict(K=K,N=N,A_exp=A,R_bound=Rb,L=L,A_per_N=A/N,
                         tau_proj=N/A if A>0 else None))
        print(f"D={D} N={N} A_exp={A:.3f} L={L:.2f} A/N={A/N:.5f}")
    Ns=np.array([r['N'] for r in rows],float); As=np.array([r['A_exp'] for r in rows])
    alpha=float(np.polyfit(np.log(Ns),np.log(As),1)[0])
    T1[str(D)]=dict(rows=rows,alpha_fit=alpha,alpha_pred=min(1.0,2.0/D))
    print(f" D={D} alpha={alpha:.3f} pred={min(1,2/D):.3f}")

# composition: r_leaf x2 at N=1024
comp={}
for D in [1.5,2.0,2.5,3.0]:
    pos=cluster(5,D); A1,_,_=a_exp(pos,1.0); A2,_,_=a_exp(pos,2.0)
    comp[str(D)]=dict(A_r1=A1,A_r2=A2,ratio=A2/A1)
    print("comp",D,A1,A2,A2/A1)

# T2 eta variation across full grid
etas1=[];etas3=[];Ls=[]
for D,v in T1.items():
    for r in v['rows']:
        etas1.append(r['A_exp']/r['N']); etas3.append(1.0/r['L']); Ls.append(r['L'])
etas1=np.array(etas1);etas3=np.array(etas3)
T2=dict(I1_eta_maxmin=float(etas1.max()/etas1.min()),
        I2_eta_maxmin=1.0,  # exact by construction: m_g,m_i both prop A_exp
        I3_eta_maxmin=float(etas3.max()/etas3.min()),
        L_range=[float(min(Ls)),float(max(Ls))],
        comp_A_ratio_range=[float(min(v['ratio'] for v in comp.values())),
                            float(max(v['ratio'] for v in comp.values()))])
print("T2",T2)

# T3 wake-lag consistency, c_field=c stated
T3={}
for eps in [0.5,1e-2,1e-4,1e-6]:
    T3[str(eps)]=dict(tau_w_s=eps*c/g)
T3['eps_for_tau_1e-3s']=g*1e-3/c
T3['eps_for_tau_1s']=g/c
print("T3",T3)

# T4 point mass mu + BTFR
def f(x): return 1-np.exp(-x**beta)
T4pm={}
for x in [0.1,0.5,1,2,5,10]:
    abar=1/x**2; aobs=abar+f(x); T4pm[str(x)]=dict(f=float(f(x)),aobs_over_a0=float(aobs),mu=float(abar/aobs))
print("T4pm",T4pm)
# BTFR: Vf^2=a0*r_M=sqrt(G M a0) => dlnVf/dlnM
Ms=np.logspace(8,12,9)*1.98847e30; Vf=(G*Ms*a0)**0.25
btfr_slope=float(np.polyfit(np.log(Ms),np.log(Vf),1)[0])

# extended exp disk mu scatter at fixed a_obs/a0
kpc=3.085677581e19; Msun=1.98847e30
recs=[]
for M in [1e9,3e9,1e10,3e10,1e11]:
    for Rd in [1,2,3.5,5]:
        r=np.logspace(np.log10(0.3),np.log10(60),240)*kpc; Rdm=Rd*kpc
        y=r/(2*Rdm); Sig0=M*Msun/(2*np.pi*Rdm**2)
        V2=4*np.pi*G*Sig0*Rdm*y**2*(i0(y)*k0(y)-i1(y)*k1(y))
        abar=V2/r; rM=np.sqrt(G*M*Msun/a0); aobs=abar+a0*f(r/rM)
        mu=abar/aobs
        for ao,m in zip(aobs/a0,mu): recs.append((ao,m,M,Rd))
recs=np.array(recs); bins={}
for lo,hi in [(0.3,0.5),(0.5,0.8),(0.8,1.2),(1.2,2),(2,4),(4,10)]:
    sel=recs[(recs[:,0]>=lo)&(recs[:,0]<hi)]
    if len(sel)>10:
        bins[f"{lo}-{hi}"]=dict(n=int(len(sel)),mu_min=float(sel[:,1].min()),
            mu_max=float(sel[:,1].max()),maxmin=float(sel[:,1].max()/sel[:,1].min()),
            rel_std=float(sel[:,1].std()/sel[:,1].mean()))
print("disk bins",bins)
# differential compact vs diffuse at N=1024 (K=5), I1
aN=lambda D: [r['A_per_N'] for r in T1[str(D)]['rows'] if r['N']==1024][0]
diff=dict(N=1024,A_per_N_D3=aN(3.0),A_per_N_D15=aN(1.5),
          I1_eta_ratio_D3_over_D15=aN(3.0)/aN(1.5),I2_eta_ratio=1.0)
print("diff",diff)

summary=dict(crew=5947,beta=beta,a0=a0,T1=T1,composition=comp,T2=T2,T3=T3,
             T4_pointmass=T4pm,BTFR_slope=btfr_slope,T4_disk_bins=bins,
             differential=diff,
             grade="PARTIAL-conditional (see build log)")
with open(__file__.replace("_check.py","_summary.json"),"w") as fh:
    json.dump(summary,fh,indent=1)
print("DONE")
