#!/usr/bin/env python3
"""Crew 6000A: derive cluster memory lag tau 43-98 Myr (5999C).
No fitting: constants frozen from record. a0 cosmic, V lattice 234 km/s.
Candidate tau=V/a0 pre-exists as scaffold tau (crew177/181, 5989c audit:
tau=V/a0, Omega0=a0/V) BEFORE cluster lag target. Census + random controls.
"""
import math, random, itertools
Myr=365.25*86400*1e6; kpc=3.0856775814913673e19
a0=1.043442e-10; a0_loc=1.1375e-10; V=234e3; c=299792458.0
G=6.67430e-11
lo,hi=43.0,98.0
def myr(s): return s/Myr
print(f"target tau {lo}-{hi} Myr (200 kpc at 4500-2000 km/s, 5999C)")
tau=V/a0
print(f"\nPRIMARY tau=V/a0 = {tau:.4e} s = {myr(tau):.2f} Myr  in-band={lo<=myr(tau)<=hi}")
print(f" local a0: {myr(V/a0_loc):.2f} Myr")
print(f" Omega0=a0/V={a0/V:.4e} Hz; 1/Omega0 same tau")
for v in (2000,3000,4500):
    print(f" lag distance v={v} km/s: {v*1e3*tau/kpc:.1f} kpc")
print(f" geometric centre target {math.sqrt(lo*hi):.1f} Myr; ratio tau/centre={myr(tau)/math.sqrt(lo*hi):.3f}")

# Principled candidate menu (declared, no scan-to-fit)
sigma=1000e3; vmerge=3000e3; R=500*kpc; offset=200*kpc
Mbar=2e14*1.98847e30; Vf=(G*Mbar*a0)**0.25
cands=[
 ("V/a0 (scaffold tau)",V/a0),("V/(2pi a0)",V/(2*math.pi*a0)),("2pi V/a0",2*math.pi*V/a0),
 ("c/a0",c/a0),("sigma/a0",sigma/a0),("vmerge/a0",vmerge/a0),("Vf_cluster/a0",Vf/a0),
 ("R/sigma",R/sigma),("R/vmerge",R/vmerge),("offset/vmerge CIRCULAR",offset/vmerge),
 ("sqrt(R/a0)",math.sqrt(R/a0)),("sqrt(offset/a0)",math.sqrt(offset/a0)),
 ("V^2/(a0*c)?? dim time",V*V/(a0*c)),("sqrt(V*R)/a0? no",0),
]
print("\nCANDIDATES")
hits=0
for n,t in cands:
    if t<=0: continue
    h=lo<=myr(t)<=hi; hits+=h
    print(f" {n:28s} {myr(t):12.2f} Myr {'HIT' if h else ''}")
print(f" hits {hits}/{sum(1 for _,t in cands if t>0)} (incl circular)")

# Census: dimensionally valid monomial times from scales, prefactor menu
vels={'V':V,'c':c,'sigma':sigma,'vmerge':vmerge,'Vf':Vf}
lens={'R':R,'offset':offset,'V^2/a0':V*V/a0,'c^2/a0':c*c/a0}
accs={'a0':a0,'sigma^2/R':sigma**2/R,'vmerge^2/R':vmerge**2/R}
prefs=[1,0.5,2,1/(2*math.pi),2*math.pi,1/math.sqrt(2),math.sqrt(2)]
forms=[]
for (vn,v),(an,a) in itertools.product(vels.items(),accs.items()): forms.append((f"{vn}/{an}",v/a))
for (ln,l),(vn,v) in itertools.product(lens.items(),vels.items()): forms.append((f"{ln}/{vn}",l/v))
for (ln,l),(an,a) in itertools.product(lens.items(),accs.items()): forms.append((f"sqrt({ln}/{an})",math.sqrt(l/a)))
tot=hit=0; hitnames=[]
for n,t in forms:
    for p in prefs:
        tot+=1
        if lo<=myr(p*t)<=hi: hit+=1; hitnames.append(f"{p:.3g}*{n}")
print(f"\nCENSUS forms={len(forms)} x prefs={len(prefs)} trials={tot} hits={hit} rate={hit/tot:.3f}")
print(" hit examples:",hitnames[:20])

# Random controls: shuffle each scale log-uniform +-1 dex around true, same census
rng=random.Random(6000); rates=[]
for trial in range(2000):
    def sh(x): return x*10**rng.uniform(-1,1)
    vv={k:sh(x) for k,x in vels.items()}; ll={k:sh(x) for k,x in lens.items()}; aa={k:sh(x) for k,x in accs.items()}
    ff=[]
    for v in vv.values():
        for a in aa.values(): ff.append(v/a)
    for l in ll.values():
        for v in vv.values(): ff.append(l/v)
        for a in aa.values(): ff.append(math.sqrt(l/a))
    h=sum(1 for t in ff for p in prefs if lo<=myr(p*t)<=hi)
    rates.append(h/(len(ff)*len(prefs)))
rates.sort()
print(f"RANDOM controls hit-rate median={rates[len(rates)//2]:.3f} mean={sum(rates)/len(rates):.3f} "
      f"frac>=observed {sum(1 for r in rates if r>=hit/tot)/len(rates):.3f}")
# Probability a single predeclared scale V/a0 lands in band if V log-uniform 10-1000 km/s
print(f"P(V/a0 in band | V logU 10-1000 km/s) = {math.log10(hi/lo)/2:.3f}")
print("\nVERDICT PARTIAL candidate: tau=V/a0=71 Myr pre-existing scaffold, in band,")
print("lag 145/218/327 kpc at 2000/3000/4500 km/s. Identification memory=relaxation")
print("at Omega0 not derived from field equation; census hit-rate high => band alone weak.")
