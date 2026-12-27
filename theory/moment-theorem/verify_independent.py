#!/usr/bin/env python3
"""Crew 6035 independent verifier. No shared code with generator:
roots re-derived from E8 lattice definition (x2 integer vectors, all
coordinates equal parity, coordinate sum divisible by 4, norm^2=8) by
bounded enumeration; arithmetic in Q(sqrt5), d2 = U/2 + (s/10)sqrt5.
Usage: verify_independent.py [certificate.json]  (explicit path skips
manifest check, for adversarial tests)."""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import comb
import itertools as it, json, os, sys, hashlib

HERE=os.path.dirname(os.path.abspath(__file__))
fails=[]
def check(name,cond):
    print(("PASS " if cond else "FAIL ")+name)
    if not cond: fails.append(name)

if len(sys.argv)>1:
    cert=json.load(open(sys.argv[1]))
else:
    cert=json.load(open(os.path.join(HERE,"certificate.json")))
    man=open(os.path.join(HERE,"manifest.sha256")).read().split()[0]
    h=hashlib.sha256(open(os.path.join(HERE,"certificate.json"),"rb").read()).hexdigest()
    check("manifest",h==man)

# roots from lattice definition
roots=[v for v in it.product(range(-2,3),repeat=8)
       if sum(x*x for x in v)==8
       and len({x%2 for x in v})==1
       and sum(v)%4==0]
check("240 lattice roots",len(roots)==240)

PAIRS=[(0,4),(1,5),(2,6)]
fib=defaultdict(int)
for r in roots:
    fib[tuple((r[a],r[b]) for a,b in PAIRS)]+=1
positions=sorted(fib); mult=[fib[p] for p in positions]
check("137 positions fiber census",
      len(positions)==137 and Counter(mult)==Counter({1:60,2:64,4:13}))

def US(p,q):
    U=F(0); s=F(0)
    for (a1,b1),(a2,b2) in zip(p,q):
        da=F(a1-a2,2); db=F(b1-b2,2)
        U+=da*da+db*db; s+=-da*da+4*da*db+db*db
    return U,s

types={}
for i,j in it.combinations(range(len(positions)),2):
    U,s=US(positions[i],positions[j])
    assert s.denominator==1
    e=types.setdefault((U,int(s)),[0,0]); e[0]+=1; e[1]+=mult[i]*mult[j]
cert_types={(F(t["U"]),t["s"]):[t["count"],t["W"]] for t in cert["types"]}
check("76 (U,s) types exact",types==cert_types and len(types)==76)
check("s-symmetry (Galois)",
      all(types[(U,-s)]==v for (U,s),v in types.items()))
check("totals",cert["totals"]=={"roots":240,"positions":137,"types":76,
      "pairs":9316,"weighted_pairs":28538})

# Q(sqrt5): (a,b)=a+b sqrt5
def mul(x,y): return (x[0]*y[0]+5*x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def pw(x,n):
    r=(F(1),F(0))
    for _ in range(n): r=mul(r,x)
    return r
def d2(U,s): return (U/2, F(s,10))

moments={}; unweighted={}
for k in range(1,8):
    m=(F(0),F(0)); u=(F(0),F(0))
    for (U,s),(c,w) in types.items():
        p=pw(d2(U,s),k)
        m=(m[0]+p[0]*w,m[1]+p[1]*w); u=(u[0]+p[0]*c,u[1]+p[1]*c)
    moments[k]=m; unweighted[k]=u
check("weighted moments rational exact",
      all(moments[k]==(F(cert["moments"][str(k)]),F(0)) for k in range(1,8)))
check("unweighted moments exact + denominators",
      all(unweighted[k]==(F(cert["unweighted_moments"][str(k)]),F(0))
          for k in range(1,8))
      and [unweighted[k][0].denominator for k in range(1,8)]
          ==[1,5,5,100,16,8000,32000])
check("moment denominators [1,1,1,5,1,2,5]",
      [moments[k][0].denominator for k in range(1,8)]==[1,1,1,5,1,2,5])

# fiber-root identity via root pairs
rm={k:(F(0),F(0)) for k in range(1,8)}
coord={k:F(0) for k in range(1,8)}
ip=Counter()
for r,t in it.combinations(roots,2):
    U,s=US(tuple((r[a],r[b]) for a,b in PAIRS),
           tuple((t[a],t[b]) for a,b in PAIRS))
    d=d2(U,int(s))
    for k in range(1,8):
        p=pw(d,k); rm[k]=(rm[k][0]+p[0],rm[k][1]+p[1])
    v=sum(F(r[i]-t[i],2)**2 for i in range(3))
    for k in range(1,8): coord[k]+=v**k
    ip[F(sum(a*b for a,b in zip(r,t)),4)]+=1
check("fiber-root identity k=1..7",all(rm[k]==moments[k] for k in range(1,8)))
check("inner-product census",
      {str(v):c for v,c in sorted(ip.items())}==cert["inner_product_counts"])

def Aval(a,b): return sum(w*(U**a)*(s**b) for (U,s),(c,w) in types.items())
ok=True
for key,val in cert["A_table"].items():
    a,b=(int(x) for x in key.split(","))
    if Aval(a,b)!=F(val) or F(val).denominator!=1: ok=False
check("A table integer exact",ok)
ok=True
for k in range(1,8):
    tk=[F(comb(k,2*mm),2**k*5**mm)*Aval(k-2*mm,2*mm)
        for mm in range(k//2+1)]
    if [str(t) for t in tk]!=cert["terms"][str(k)] or sum(tk)!=moments[k][0]:
        ok=False
check("expansion terms exact",ok)

S={k:sum(c*(4-2*v)**k for v,c in ip.items()) for k in range(1,8)}
def iso(k,d=3):
    f=F(1)
    for i in range(k): f*=F(d+2*i,8+2*i)
    return S[k]*f
delta={k:moments[k][0]-iso(k) for k in range(1,8)}
check("S/iso/delta exact",
      all(str(S[k])==cert["S"][str(k)] and str(iso(k))==cert["iso"][str(k)]
          and str(delta[k])==cert["delta"][str(k)] for k in range(1,8)))
check("design isotropy k=1..3, deviations k=4..7",
      delta[1]==delta[2]==delta[3]==0
      and delta[4]==F(4536,5) and delta[5]==16632
      and delta[6]==F(382041,2) and delta[7]==F(8915454,5))
cdelta={k:coord[k]-iso(k) for k in range(1,8)}
check("coord3 projector exact + 55/3 relation both projectors",
      all(str(coord[k])==cert["coord3_moments"][str(k)]
          and str(cdelta[k])==cert["coord3_delta"][str(k)]
          for k in range(1,8))
      and delta[5]==F(55,3)*delta[4] and cdelta[5]==F(55,3)*cdelta[4]
      and cdelta[1]==cdelta[2]==cdelta[3]==0)

print("ALL CHECKS PASS" if not fails else f"FAILURES: {fails}")
sys.exit(0 if not fails else 1)
