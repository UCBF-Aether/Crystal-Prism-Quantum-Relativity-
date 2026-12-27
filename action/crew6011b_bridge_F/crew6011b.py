#!/usr/bin/env python3
"""Crew 6011B: gauge+thermo bridges -> sharper F, beta=0.887, screening?
Bridges cited: gauge REPORT steps 6-8 (12 generators, photon 2 pol in
unbroken Cartan, alpha setting); thermo REPORT steps 2,6,7,9 (DOS w^2,
3 acoustic branches, Boltzmann freeze-out exp(-E/kT), phonon/photon
u ratio 1.5, Debye cutoff). Prior: 6010B (mu1 Solar/Q2 failure, mu_n
tradeoff), 6010C (beta_eff=0.566 for mu1, bar +-0.02).
"""
import math, os, sys
import numpy as np
from scipy.optimize import brentq, minimize
sys.path.insert(0, os.path.expanduser('~/workspace/theory/benchmark'))
import score_benchmark as sb

A0=1.043442e-10; GM_SUN=6.67430e-11*1.98847e30; AU=1.495978707e11; KPC=3.08567758e19
US=np.logspace(-1,1,161)

def mu_n(n): return lambda x: x/(1+x**n)**(1.0/n)
CANDS={
 'mu1 (6009)':      (lambda x: x/(1+x), 1),
 'mu_exp thermo6':  (lambda x: 1-math.exp(-x), None),
 'mu2 gauge7/th2':  (mu_n(2), 2),
 'mu3 thermo2/7':   (mu_n(3), 3),
 'mu_3/2 thermo7':  (mu_n(1.5), 1.5),
 'mu_pi/2 explor.': (mu_n(math.pi/2), math.pi/2),
 'mix 1/5+4/5exp':  (lambda x: 0.2*x/(1+x)+0.8*(1-math.exp(-x)), None),
 'mu20 BN-safe':    (mu_n(20), 20),
}

def profile_f(mu):
    fs=[]
    for u in US:
        t=1/u**2; hi=1.0
        while mu(hi)*hi<t: hi*=2
        x=brentq(lambda x: mu(x)*x-t, 1e-14, hi)
        fs.append(math.sqrt(max(u*x-1/u,0.0)))
    return np.array(fs)

def beta_fit(mu):
    fs=profile_f(mu)
    r=minimize(lambda p: np.mean((fs-(1-np.exp(-(US/np.exp(p[1]))**np.exp(p[0]))))**2),
               np.log([0.8,0.5]), method='Nelder-Mead')
    b,k=np.exp(r.x); pred=1-np.exp(-(US/k)**b)
    return b,k,math.sqrt(r.fun),float(np.max(np.abs(fs-pred)))

def dg_earth(mu):
    gN=GM_SUN/AU**2; y=gN/A0; hi=1.0
    while mu(hi)*hi<y: hi*=2
    x=brentq(lambda x: mu(x)*x-y, 1e-14, hi)
    return x*A0-gN

def efe(mu):
    xe=1.9e-10/A0; h=1e-6
    L=(math.log(mu(xe*math.exp(h)))-math.log(mu(xe*math.exp(-h))))/(2*h)
    return xe, mu(xe), L, 1/mu(xe)

# BN2011 Q2 anchors at a0=1.2e-10 (6010B): mu1 3.8, mu2 2.2, mu20 0.21 (1e-26)
# log-log interpolation in n = ESTIMATE only, scaled (a0/1.2e-10)^1.5.
def q2_est(n):
    pts=[(1,3.8e-26),(2,2.2e-26),(20,2.1e-27)]
    if n is None: return float('nan')
    for (n0,q0),(n1,q1) in zip(pts,pts[1:]):
        if n0<=n<=n1:
            q=math.exp(math.log(q0)+(math.log(q1)-math.log(q0))*
                       (math.log(n)-math.log(n0))/(math.log(n1)-math.log(n0)))
            return q*(A0/1.2e-10)**1.5
    return float('nan')

print("=== beta_eff / Solar tail / EFE / Q2-estimate ===")
print(f"{'candidate':18s} {'beta':>7s} {'k=r0/Ra0':>9s} {'rms':>7s} {'dgEarth':>10s} {'mu_e':>6s} {'L_e':>6s} {'Q2est':>10s}")
for name,(mu,n) in CANDS.items():
    b,k,rms,mx=beta_fit(mu); xe,mue,L,geff=efe(mu)
    print(f"{name:18s} {b:7.4f} {k:9.4f} {rms:7.4f} {dg_earth(mu):10.2e} {mue:6.3f} {L:6.3f} {q2_est(n):10.2e}"
          f"  beta-0.887={b-0.887:+.4f}")
print("Park2026 Q2=(1.6+-1.8)e-27, 2sig upper 5.2e-27. Q2est=BN log-log interp, order estimate.")

print("\n=== F(y) forms, F'=mu(sqrt y) ===")
print("mu_exp: F=y-2+2(1+sqrt y)exp(-sqrt y)  [thermo freeze-out identification x=E/kT = premise]")
print("mu_n:   F=int mu_n(sqrt y)dy, deep F~(2/3)y^1.5 (BTFR), large F~y-const; n=new exponent")
# verify F_exp derivative + deep/large limits numerically
for y in (1e-4,1.0,100.0):
    x=math.sqrt(y); F=y-2+2*(1+x)*math.exp(-x)
    print(f" y={y:g} F_exp={F:.6g} F/(2/3 y^1.5)={F/((2/3)*y**1.5):.4f} F/y={F/y:.4f}")

print("\n=== numerology census: bridge numbers as exponent n ===")
# counts/ratios available in bridges: 2 pol,3 branches/gen,5 modes,8 Cartan,
# 12 generators,16,27,45,72,78,248; ratios incl 3/2, pi/2, 8/5,5/3,12/7...
menu={'3/2':1.5,'pi/2':math.pi/2,'8/5':1.6,'5/3':5/3,'12/7':12/7,'2':2,'sqrt3':math.sqrt(3),
      '7/4':1.75,'9/5':1.8,'3':3,'5/2':2.5,'4/3':4/3,'sqrt2':math.sqrt(2),'ln5':math.log(5)}
hits=0
for lab,n in menu.items():
    b,k,rms,mx=beta_fit(mu_n(n)); hit=abs(b-0.887)<=0.02; hits+=hit
    print(f" n={lab:6s}={n:.4f} beta={b:.4f} {'HIT' if hit else ''}")
print(f"menu hits {hits}/{len(menu)} within +-0.02 -> post-hoc selection weak evidence")
# random control: n log-uniform [1,3], beta monotonic in n; find n-window
blo=brentq(lambda n: beta_fit(mu_n(n))[0]-0.867,1.01,3)
bhi=brentq(lambda n: beta_fit(mu_n(n))[0]-0.907,1.01,3)
print(f"n-window for beta 0.887+-0.02: [{blo:.4f},{bhi:.4f}]; random log-uniform[1,3] hit frac "
      f"{math.log(bhi/blo)/math.log(3):.3f}")

print("\n=== galaxy rescore (pure, CF4, cosmic a0; lab-seen, diagnostic) ===")
def generic_pred(mu):
    def pred(g):
        vb2=np.maximum(g['Vbar']**2,0.0)
        y=np.maximum(vb2*1e6/np.maximum(g['R']*KPC,1e-10)/A0,1e-30)
        out=np.empty_like(y)
        for i,yi in enumerate(y):
            hi=1.0
            while mu(hi)*hi<yi: hi*=2
            x=brentq(lambda x: mu(x)*x-yi,1e-14,hi)
            out[i]=math.sqrt(max(vb2[i]*x/yi,0.0))
        return out
    return pred
laws={}
for lab,mu in [('mu_3/2',mu_n(1.5)),('mu_pi/2',mu_n(math.pi/2)),('mu2b',mu_n(2)),
               ('mu_exp',lambda x:1-math.exp(-x)),
               ('mix15',lambda x:0.2*x/(1+x)+0.8*(1-math.exp(-x)))]:
    sb.register_law(lab,0,predict_fn=generic_pred(mu)); laws[lab]=mu
for f in ['sparc171.csv','oos.csv','wallaby188.csv']:
    res=sb.score_file(os.path.expanduser('~/workspace/theory/benchmark/'+f),
                      ['gaslaw','mond_cosmic']+list(laws),modes=('pure',),distances='cf4')
    print(f"-- {f}: "+"  ".join(f"{ln} {res[(ln,'pure')][0]:.2f}/{res[(ln,'pure')][1]:.2f}"
                                for ln in ['gaslaw','mond_cosmic']+list(laws)))
print("\nDONE")
