#!/usr/bin/env python3
"""Crew 6035 generator: moment-integrality mechanism certificate.
Exact arithmetic only (Q(phi) for d2, Fractions elsewhere). Stdlib only.
Roots x2 integers; positions = retained pairs x2.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from math import comb
import itertools as it, json, os, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))

def qadd(x,y): return (x[0]+y[0], x[1]+y[1])
def qmul(x,y): return (x[0]*y[0]+x[1]*y[1], x[0]*y[1]+x[1]*y[0]+x[1]*y[1])
def qpow(x,n):
    r=(F(1),F(0))
    for _ in range(n): r=qmul(r,x)
    return r

roots=[]
for i,j in it.combinations(range(8),2):
    for si,sj in it.product((2,-2),repeat=2):
        v=[0]*8; v[i],v[j]=si,sj; roots.append(tuple(v))
roots += [s for s in it.product((1,-1),repeat=8)
          if sum(x<0 for x in s)%2==0]
assert len(roots)==240 and all(sum(x*x for x in r)==8 for r in roots)

PAIRS=[(0,4),(1,5),(2,6)]
fibers=defaultdict(list)
for idx,r in enumerate(roots):
    fibers[tuple((r[a],r[b]) for a,b in PAIRS)].append(idx)
positions=sorted(fibers); mult=[len(fibers[p]) for p in positions]
assert len(positions)==137
assert Counter(mult)==Counter({1:60,2:64,4:13})

def pair_US(p,q):
    U=F(0); s=F(0)
    for (a1,b1),(a2,b2) in zip(p,q):
        da=F(a1-a2,2); db=F(b1-b2,2)
        U += da*da+db*db
        s += -da*da+4*da*db+db*db
    return U,s

def chord2_from_US(U,s):
    # d2=(U+s/sqrt5)/2 in Q(phi): sqrt5=2phi-1, 1/sqrt5=(2phi-1)/5
    # d2 = U/2 + s(2phi-1)/10 = (U/2 - s/10) + (s/5) phi
    return (U/2 - F(s,10), F(s,5))

types={}   # (U,s) -> [count, W]
for i,j in it.combinations(range(len(positions)),2):
    U,s = pair_US(positions[i],positions[j])
    assert s.denominator==1 and (2*U).denominator==1
    e=types.setdefault((U,int(s)),[0,0]); e[0]+=1; e[1]+=mult[i]*mult[j]
assert len(types)==76
for (U,s),(c,w) in types.items():
    assert types[(U,-s)]==[c,w], "Galois s-symmetry"

def A(a,b):
    return sum(w*(U**a)*(s**b) for (U,s),(c,w) in types.items())

moments={}; unweighted={}; terms={}
for k in range(1,8):
    m=(F(0),F(0)); u=(F(0),F(0))
    for (U,s),(c,w) in types.items():
        p=qpow(chord2_from_US(U,s),k)
        m=qadd(m,(p[0]*w,p[1]*w)); u=qadd(u,(p[0]*c,p[1]*c))
    assert m[1]==0 and u[1]==0
    moments[k]=m[0]; unweighted[k]=u[0]
    tk=[]
    for mm in range(k//2+1):
        aval=A(k-2*mm,2*mm)
        assert aval.denominator==1
        tk.append(F(comb(k,2*mm),2**k*5**mm)*aval)
    assert sum(tk)==moments[k]
    terms[k]=tk

# B1 fiber-root identity, root-pair route in Q(phi)
root_moments={k:(F(0),F(0)) for k in range(1,8)}
for r,s_ in it.combinations(roots,2):
    p=tuple((r[a],r[b]) for a,b in PAIRS)
    q=tuple((s_[a],s_[b]) for a,b in PAIRS)
    U,s = pair_US(p,q)
    d=chord2_from_US(U,s)
    for k in range(1,8):
        pw=qpow(d,k); root_moments[k]=qadd(root_moments[k],pw)
for k in range(1,8):
    assert root_moments[k]==(moments[k],F(0)), k

# inner-product census and isotropic prediction
ip=Counter()
for r,s_ in it.combinations(roots,2):
    ip[F(sum(a*b for a,b in zip(r,s_)),4)]+=1
# |r-s|^2 = 4-2<r,s>
S={k:sum(c*(4-2*v)**k for v,c in ip.items()) for k in range(1,8)}
def iso(k,d=3):
    f=F(1)
    for i in range(k): f*=F(d+2*i,8+2*i)
    return S[k]*f
delta={k:moments[k]-iso(k) for k in range(1,8)}
assert delta[1]==delta[2]==delta[3]==0
assert delta[5]==F(55,3)*delta[4]

# independent coordinate rank-3 projector check of the 55/3 relation
coord={k:F(0) for k in range(1,8)}
for r,s_ in it.combinations(roots,2):
    v=sum(F(r[i]-s_[i],2)**2 for i in range(3))
    for k in range(1,8): coord[k]+=v**k
cdelta={k:coord[k]-iso(k) for k in range(1,8)}
assert cdelta[1]==cdelta[2]==cdelta[3]==0
assert cdelta[5]==F(55,3)*cdelta[4]

cert={
 "theorem":"Moment-integrality mechanism (Crew 6035)",
 "conventions":{
   "roots_x2":"integer vectors norm^2=8",
   "projection":"P(x)_k=(x_k+phi x_{k+4})/sqrt(2+phi), k=0,1,2",
   "U":"retained squared difference norm, rational string",
   "s":"sum(-da^2+4 da db+db^2), integer; d2=(U+s/sqrt5)/2",
   "M_k":"multiplicity-weighted moment, rational string"},
 "types":[{"U":str(U),"s":s,"count":c,"W":w}
          for (U,s),(c,w) in sorted(types.items())],
 "A_table":{f"{a},{b}":str(A(a,b))
            for k in range(1,8) for mm in range(k//2+1)
            for a,b in [(k-2*mm,2*mm)]},
 "terms":{str(k):[str(t) for t in terms[k]] for k in range(1,8)},
 "moments":{str(k):str(moments[k]) for k in range(1,8)},
 "unweighted_moments":{str(k):str(unweighted[k]) for k in range(1,8)},
 "inner_product_counts":{str(v):c for v,c in sorted(ip.items())},
 "S":{str(k):str(S[k]) for k in range(1,8)},
 "iso":{str(k):str(iso(k)) for k in range(1,8)},
 "delta":{str(k):str(delta[k]) for k in range(1,8)},
 "coord3_moments":{str(k):str(coord[k]) for k in range(1,8)},
 "coord3_delta":{str(k):str(cdelta[k]) for k in range(1,8)},
 "totals":{"roots":240,"positions":137,"types":76,
           "pairs":sum(c for c,w in types.values()),
           "weighted_pairs":sum(w for c,w in types.values())},
}
out=os.path.join(HERE,"certificate.json")
with open(out,"w") as f:
    json.dump(cert,f,sort_keys=True,separators=(",",":")); f.write("\n")
h=hashlib.sha256(open(out,"rb").read()).hexdigest()
with open(os.path.join(HERE,"manifest.sha256"),"w") as f:
    f.write(f"{h}  certificate.json\n")
print("types",len(types),"pairs",cert["totals"]["pairs"],
      "W",cert["totals"]["weighted_pairs"])
print("moments",{k:str(moments[k]) for k in moments})
print("denominators",[moments[k].denominator for k in range(1,8)])
print("unweighted denominators",
      [unweighted[k].denominator for k in range(1,8)])
print("delta",{k:str(delta[k]) for k in delta})
print("certificate sha256",h)
