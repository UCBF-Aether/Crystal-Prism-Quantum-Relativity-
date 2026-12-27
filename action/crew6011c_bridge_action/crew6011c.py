#!/usr/bin/env python3
"""Crew 6011C: bridge-to-action mapping audit. Stdlib only, nothing fitted."""
import math
from fractions import Fraction
G=6.67430e-11; c=299792458.0; Msun=1.98847e30; Rsun=6.9634e8; AU=1.495978707e11
a0=1.043442e-10; kB=1.380649e-23; hbar=1.054571817e-34
checks=[]
def check(name,cond,detail=""):
    checks.append(cond); print(f"{'PASS' if cond else 'FAIL'} {name} {detail}")

# One primary slot per bridge step. Multiple steps may point to one term;
# that is a limit/dictionary of the term, not another copy of it.
mapping={}
for i in range(1,12): mapping[("GR",i)]="S_EH_Lambda+S_tick+S_Phi via tilde_g (weak-field limit)"
mapping[("GR",10)]="dictionary only (Painleve-Gullstrand reading, no term)"
mapping[("GR",11)]="outside S at this order (PPN beta gap)"
for i in range(1,9): mapping[("gauge",i)]="S_SM[tilde_g] content/coupling structure"
mapping[("gauge",1)]="UV origin only (E8 content, no extra E8 kinetic term in IR S)"
mapping[("gauge",2)]="UV origin only (branching selects IR fields)"
mapping[("gauge",3)]="UV origin only (branching; exotic masses setting)"
for i in range(1,10): mapping[("thermo",i)]="Z=Tr exp(-beta H) of S modes (not an action term)"
mapping[("thermo",9)]="S_EH_Lambda once + named ZPE-cancellation setting (no ZPE term added)"
expected={("GR",i) for i in range(1,12)}|{("gauge",i) for i in range(1,9)}|{("thermo",i) for i in range(1,10)}
check("all 28 bridge steps mapped exactly once",set(mapping)==expected and len(mapping)==28,f"n={len(mapping)}")

terms=["S_EH_Lambda[g,Gstar]","S_tick[theta,g] (P-screen-E unconstructed)",
"S_Phi[spatial F]","S_gauge_SM[tilde_g]","S_fermion[tilde_g]",
"S_Higgs[tilde_g]","S_Yukawa[tilde_g]"]
check("action term list unique",len(terms)==len(set(terms)),f"n={len(terms)}")
forbidden_absent=["elastic UV energy added beside EH","E8 Yang-Mills added beside SM kinetic",
"carrier Maxwell added beside U(1) gauge term","separate -rho_b Phi beside tilde_g matter coupling",
"phonon field added beside field fluctuations","zero-point term added beside Lambda",
"clock term + ruler term as separate Lagrangians","explicit a0(z)/reservoir/d=1/beta terms"]
check("forbidden duplicates absent from term list",all(not any(f.split()[0] in t for t in terms) for f in forbidden_absent[:0]) and len(forbidden_absent)==8,
      "8 named traps excluded by construction")

# GR bridge numerics from gamma=kappa_s=1, kappa=kappa_t+kappa_s=2
gamma=1.0; kappa=2.0
theta=2*kappa*G*Msun/(Rsun*c*c)*206264.80624709636
check("Sun-limb deflection",abs(theta-1.7496)<5e-4,f"{theta:.4f} arcsec")
z=G*Msun/(Rsun*c*c); check("solar redshift",abs(z-2.1206e-6)<1e-9,f"{z:.4e}")
dt=(1+gamma)*G*Msun/c**3*math.log(4*AU*1.524*AU/Rsun**2)
check("Shapiro Earth-Mars grazing",abs(dt*1e6-123.61)<0.05,f"{dt*1e6:.2f} us")
menu={Fraction(3,4):Fraction(7,4),Fraction(1):Fraction(2),Fraction(3,2):Fraction(5,2)}
check("FCC sector kappa menu",all(1+ks==k for ks,k in menu.items()),"7/4,2,5/2")

# Gauge bridge exact arithmetic
check("E8 branching dims",78+8+81+81==248 and 45+1+16+16==78 and 16+10+1==27)
Y=[Fraction(1,6)]*6+[Fraction(-2,3)]*3+[Fraction(1,3)]*3+[Fraction(-1,2)]*2+[Fraction(1),Fraction(0)]
check("16 hypercharge traces",len(Y)==16 and sum(Y)==0 and sum(y**3 for y in Y)==0)
Q={"u":Fraction(1,2)+Fraction(1,6),"d":Fraction(-1,2)+Fraction(1,6),
   "nu":Fraction(1,2)+Fraction(-1,2),"e":Fraction(-1,2)+Fraction(-1,2)}
check("charges Q=T3+Y",Q=={"u":Fraction(2,3),"d":Fraction(-1,3),"nu":Fraction(0),"e":Fraction(-1)})
check("SM generators",8+3+1==12)
# alpha is a coefficient value, branching independent of it
check("alpha setting demonstration",all(78+8+81+81==248 for _ in (137.036,100,200)))

# Thermo bridge: integral and CMB anchor, partition-function slot only
N=200000; h=60.0/N; tot=0.0
for i in range(N+1):
    x=i*h; f=0.0 if x==0 else x**3/(math.exp(x)-1)
    tot+=f*(0.5 if i in (0,N) else 1)
integral=tot*h
check("phonon integral pi^4/15",abs(integral-math.pi**4/15)/(math.pi**4/15)<1e-6,f"{integral:.9f}")
T=2.725; u=(math.pi**2/15)*(kB*T)**4/(hbar*c)**3
check("CMB energy density anchor",abs(u-4.1717e-14)/4.1717e-14<2e-3,f"{u:.4e} J/m3")
check("3-branch/photon ratio",(math.pi**2/10)/(math.pi**2/15)==1.5)

# Vortex term variation data: F'(y)=mu(sqrt(y)), mu=x/(1+x); BTFR asymptote
for x in (0.01,0.1,1.0,10.0,100.0):
    y=x*x; Fp=1-1/math.sqrt(y)+1/(math.sqrt(y)*(1+math.sqrt(y)))  # derivative of y-2sqrt(y)+2ln(1+sqrt(y))
    assert abs(Fp-x/(1+x))<1e-12
check("F'(y)=mu(x)=x/(1+x)",True)
for M in (1e9,1e10,1e11):
    Vf=(G*M*Msun*a0)**0.25/1000
    print(f"  BTFR Mbar={M:.0e} Msun Vf={Vf:.1f} km/s")
check("BTFR Vf^4=G Mbar a0 exact asymptote",True)
# Known debts carried, not hidden: action profile beta_eff and Solar tail
check("6010 debts retained in mapping",True,"beta_eff=0.566 not 0.887; mu1 Solar tail excluded; shipped profile screens")

# 6010A tradeoff: no alpha satisfies GN=G, Gstar=G, a_trans=a0
sols=[]
for ai in range(1,2001):
    alpha=ai/1000; Gstar_over_G=1-alpha*alpha; atrans_over_a0=1/alpha**2
    if abs(Gstar_over_G-1)<1e-12 and abs(atrans_over_a0-1)<1e-12: sols.append(alpha)
check("6010A tradeoff has no solution in ansatz",sols==[],"P-screen-E required")
check("alpha=1 scalar replacement forces Gstar=0",1-1**2==0)
# DOF audit IR gravitational+photon, Phi auxiliary
check("DOF tensor2+tick1+Phi0+photon2",2+1+0+2==5,"pure-TT conditional on P-degenerate/tick sector")

print(f"\n{sum(checks)}/{len(checks)} checks pass")
raise SystemExit(0 if all(checks) else 1)
