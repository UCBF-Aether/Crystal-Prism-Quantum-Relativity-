#!/usr/bin/env python3
"""Crew 5992B: P-strain anisotropy resolve. Reuses 5988C solver functions
by exec-ing its definitions (up to solver section), then new routes."""
import numpy as np
from fractions import Fraction
src=open('/home/hatch/workspace/theory/vortex_mechanics/crew5988c_strain_optic/crew5988c_strain_optic.py').read()
exec(src.split('print("=== 1.')[0])  # definitions: monomials..solve, CUBIC, rng
coeff,exps,r1,r2=solve(9,CUBIC)
print(f"solver resid={r1:.3e} indep={r2:.3e}")
gx,gw=np.polynomial.legendre.leggauss(160); phi=0.5*np.pi*gx; gw=0.5*np.pi*gw

def keff(R,mode):
    m=R.T@np.array([0,0,1.]); t=R.T@np.array([1.,0,0]); p=R.T@np.array([0,1.,0])
    n=np.outer(np.cos(phi),t)+np.outer(np.sin(phi),m)
    E,dE=strain_and_deriv(coeff,n,exps)
    P=np.eye(3)[None]-np.einsum('ni,nj->nij',n,n)
    def scalar(K,dK): # spatial kappa_eff for delta_n = K(n)*s
        g=np.einsum('njk,nk->nj',P,dK)
        th=np.einsum('n,nj->j',gw,g-K[:,None]*n)
        return np.hypot(th@t,th@p)/2
    if mode=='vol': # K=-trE
        return scalar(-np.trace(E,axis1=1,axis2=2),-np.trace(dE,axis1=1,axis2=2))
    if mode=='cell':
        e=m; K=-np.einsum('i,nij,j->n',e,E,e); dK=-np.einsum('i,nijl,j->nl',e,dE,e)
        return scalar(K,dK)
    out=[]
    for e in (t,p):
        K=-np.einsum('i,nij,j->n',e,E,e); dK=-np.einsum('i,nijl,j->nl',e,dE,e)
        out.append(scalar(K,dK))
    return out

rng2=np.random.default_rng(5992); N=384
par=[];perp=[];cell=[];vol=[]
for i in range(N):
    Q,_=np.linalg.qr(rng2.normal(size=(3,3)))
    if np.linalg.det(Q)<0: Q[:,0]*=-1
    a,b=keff(Q,'pol'); par.append(a);perp.append(b)
    cell.append(keff(Q,'cell')); vol.append(keff(Q,'vol'))
par,perp,cell,vol=map(np.array,(par,perp,cell,vol)); avg=0.5*(par+perp); dk=par-perp
def st(x): return f"mean={x.mean():.6f} sd={x.std():.6f} min={x.min():.6f} max={x.max():.6f}"
print("\nC1 unity photoelastic, transverse ID (5988C spatial part):")
print(" spatial avg",st(avg)," conj",Fraction(avg.mean()).limit_denominator(64))
print(" kappa total",1+avg.mean(),"err%",100*(1+avg.mean()-2)/2)
print(" biref dk",st(dk),"mean|dk|",np.abs(dk).mean())
print("\nC1 bulk-ID rescale x4/3 (rho c^2=K=4/3 C44):")
print(" spatial avg",st(avg*4/3),"conj",Fraction(avg.mean()*4/3).limit_denominator(64))
print(" kappa total",1+avg.mean()*4/3,"err%",100*(1+avg.mean()*4/3-2)/2,"Sun arcsec",(1+avg.mean()*4/3)*1.7496/2)
print(" required photoelastic coeff A to reach spatial=1:",1/(avg.mean()*4/3))
print(" biref at that A: mean|dk|",np.abs(dk).mean()*(4/3)/(avg.mean()*4/3),
      "Sun split arcsec",np.abs(dk).mean()*(4/3)/(avg.mean()*4/3)*1.7496/2)
print("\nCell-count spatial (bulk rescale):",st(cell*4/3))
print("\nC2 volumetric scalar K=-trE (transverse ID):",st(vol),
      "conj",Fraction(vol.mean()).limit_denominator(64))
volb=vol*4/3
print(" bulk ID W[-trE] deflection-weighted:",st(volb),
      "conj",Fraction(volb.mean()).limit_denominator(64))
beta=1/volb.mean(); print(f" required beta (kappa_s=beta*W): {beta:.6f}")
print(f"C3 tick EOS beta=-(Gamma-1)/2 => required Gamma=dlnK/dlnrho = {1-2*beta:.6f}")
for G in (0,1,2,3):
    print(f"  Gamma={G}: beta={-(G-1)/2:+.2f} kappa={1-(G-1)/2*volb.mean():.6f}")
print("\nB bypass (scalar constitutive, A=0, frame spatial factor=1):")
print(" kappa=1(clock)+1(frame)=2 exact, dk=0, Sun=1.7496 arcsec, all orientations")
print(" generic coupling: kappa=2+A*(2/7) avg, gamma-1=A*(2/7) [GR bridge step7]")
print(" Cassini |gamma-1|<(2.1+2.3)e-5 (approx 2sig, GR bridge) => |A|<",
      4.4e-5*7/2)
print(" gauge invariance: d_eps_ij E_iE_j term is gauge invariant; cubic allows")
print(" p11,p12,p44 (3 coeffs) -> A=0 NOT forced by symmetry alone")
print("\nVerdict numbers: C1 kappa=9/7 conj (-35.7%), C2 beta~1.75 conj, Gamma~-2.5")
