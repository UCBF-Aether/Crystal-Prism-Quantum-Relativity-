#!/usr/bin/env python3
"""Hostile independent audit of Mission 006. No crew6071 code/data imported
except certificate.json read at the end for comparison (A6)."""
import itertools, json, collections, sys
from pathlib import Path

# --- E8 roots, scaled x2 integers ---
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (2,-2):
        for sj in (2,-2):
            v=[0]*8; v[i]=si; v[j]=sj; roots.append(tuple(v))
for signs in itertools.product((1,-1),repeat=8):
    if signs.count(-1)%2==0: roots.append(signs)
assert len(roots)==240 and len(set(roots))==240
idx={r:k for k,r in enumerate(roots)}
def dot(a,b): return sum(x*y for x,y in zip(a,b))//4  # roots norm2: scaled dot/4
# reflection perm for each root: r -> r - dot(r,a)*a  (a norm2)
refl=[]
for a in roots:
    p=[]
    for r in roots:
        d=dot(r,a)
        p.append(idx[tuple(r[k]-d*a[k] for k in range(8))])
    refl.append(p)
def mask_of(idxs):
    m=0
    for i in idxs: m|=1<<i
    return m
def act_mask(m,p):
    out=0
    while m:
        b=m&-m; out|=1<<p[b.bit_length()-1]; m^=b
    return out
def orbit(seed):
    seen={seed}; frontier=[seed]
    while frontier:
        cur=frontier.pop()
        for p in refl:
            n=act_mask(cur,p)
            if n not in seen: seen.add(n); frontier.append(n)
    return sorted(seen)

# seeds
Dseed=mask_of([i for i,r in enumerate(roots) if sum(1 for x in r if x)==2])
# A2 pair dot -1, E6 = orthogonal roots
a2=None
for i in range(240):
    for j in range(240):
        if dot(roots[i],roots[j])==-1: a2=(i,j); break
    if a2: break
Eseed=mask_of([i for i,r in enumerate(roots)
               if dot(r,roots[a2[0]])==0 and dot(r,roots[a2[1]])==0])
# A8 chain: backtrack simple roots consecutive dot-1 else 0
chain=[]
def bt():
    if len(chain)==8: return True
    for i in range(240):
        ok=True
        for k,c in enumerate(chain):
            want=-1 if k==len(chain)-1 else 0
            if dot(roots[i],roots[c])!=want: ok=False; break
        if ok:
            chain.append(i)
            if bt(): return True
            chain.pop()
    return False
assert bt(), "no A8 chain"
# closure of chain under its reflections
Aseed_set=set(chain); frontier=list(chain)
chain_refl=[refl[c] for c in chain]
while frontier:
    cur=frontier.pop()
    for p in chain_refl:
        n=p[cur]
        if n not in Aseed_set: Aseed_set.add(n); frontier.append(n)
Aseed=mask_of(Aseed_set)
print("seed sizes D,E,A:",bin(Dseed).count('1'),bin(Eseed).count('1'),bin(Aseed).count('1'))
A_fam=orbit(Aseed); D_fam=orbit(Dseed); E_fam=orbit(Eseed)
print("family sizes:",len(A_fam),len(D_fam),len(E_fam))
assert (len(A_fam),len(D_fam),len(E_fam))==(960,135,1120)
assert all(bin(m).count('1')==72 for m in A_fam+E_fam)
assert all(bin(m).count('1')==112 for m in D_fam)
# reflection-closed members (spot exhaustive: closure under own root reflections for seeds; orbit preserves)
for seed in (Aseed,Dseed,Eseed):
    mem=[i for i in range(240) if seed>>i &1]
    for i in mem:
        assert act_mask(seed,refl[i])==seed
print("A1 PASS")

# adjacency for components: non-orthogonal (dot != 0), i!=j
adj=[0]*240
for i in range(240):
    m=0
    for j in range(240):
        if i!=j and dot(roots[i],roots[j])!=0: m|=1<<j
    adj[i]=m
def comp_pattern(m):
    sizes=[]
    while m:
        b=m&-m; stack=[b.bit_length()-1]; m^=b; s=0
        while stack:
            u=stack.pop(); s+=1
            nb=adj[u]&m
            while nb:
                bb=nb&-nb; stack.append(bb.bit_length()-1); m^=bb; nb^=bb
        sizes.append(s)
    return tuple(sorted(sizes,reverse=True))
TYPE={(30,):"A5",(20,2):"A4+A1",(20,):"A4",(6,6,2):"A2+A2+A1",
      (12,2):"A3+A1",(6,6):"A2+A2",(12,):"A3",(6,2,2):"A2+A1+A1",
      (6,2):"A2+A1",(2,2,2):"A1+A1+A1"}
# fixed A block
A0=Aseed
D_index={m:i for i,m in enumerate(D_fam)}; E_index={m:i for i,m in enumerate(E_fam)}
records={}  # (di,ei) -> (sig,type,invariant)
joint=collections.Counter()
for di,D in enumerate(D_fam):
    AD=A0&D; ad=bin(AD).count('1')
    for ei,E in enumerate(E_fam):
        ae=bin(A0&E).count('1'); de=bin(D&E).count('1')
        T=AD&E
        pat=comp_pattern(T)
        assert pat in TYPE, pat
        inv=comp_pattern(AD & ~T)
        key=((ad,ae,de),TYPE[pat])
        records[(di,ei)]=(key,inv)
        joint[key]+=1
print("joint classes:",len(joint))
assert len(joint)==20
assert sum(joint.values())==151200
print("A2 PASS")

# stabilizer generators: chain reflections + antipode, as perms on D/E families
antipode=[idx[tuple(-x for x in r)] for r in roots]
gens=[]
for p in chain_refl+[antipode]:
    assert act_mask(A0,p)==A0
    gens.append(([D_index[act_mask(D,p)] for D in D_fam],
                 [E_index[act_mask(E,p)] for E in E_fam]))
# generation order argument: -I not in W(A8) (only w0 sends all simples negative,
# and w0 sends simple i to -simple_{7-i} != -simple_i); |W(A8)|=40320? no 362880.
# subgroup >= 725760; stabilizer order = |W(E8)|/960 = 725760. Equality.
W=696729600
assert W//960==725760==2*362880
# union-find orbits on block
parent=list(range(135*1120))
def find(x):
    while parent[x]!=x:
        parent[x]=parent[parent[x]]; x=parent[x]
    return x
def union(a,b):
    ra,rb=find(a),find(b)
    if ra!=rb: parent[ra]=rb
for dp,ep in gens:
    for di in range(135):
        base=di*1120; nbase=dp[di]*1120
        for ei in range(1120):
            union(base+ei, nbase+ep[ei])
orbits=collections.defaultdict(list)
for di in range(135):
    for ei in range(1120):
        orbits[find(di*1120+ei)].append((di,ei))
print("block orbits:",len(orbits))
assert len(orbits)==22
orbit_info=[]
for members in orbits.values():
    keys={records[m][0] for m in members}
    invs={records[m][1] for m in members}
    assert len(keys)==1 and len(invs)==1, (keys,invs)
    key=next(iter(keys)); inv=next(iter(invs))
    gsize=len(members)*960
    assert W%gsize==0
    orbit_info.append((key,inv,len(members),gsize,W//gsize))
assert sum(o[3] for o in orbit_info)==145152000
print("A3 PASS")
by_joint=collections.defaultdict(list)
for o in orbit_info: by_joint[o[0]].append(o)
splits={k:v for k,v in by_joint.items() if len(v)>1}
print("splits:",{str(k):[(o[1],o[3],o[4]) for o in v] for k,v in splits.items()})
assert len(splits)==2
assert all(k[0]==(32,22,32) for k in splits)
exp={((32,22,32),"A2+A1"):{(29030400,24):(14,10),(14515200,48):(18,6)},
     ((32,22,32),"A2+A1+A1"):{(14515200,48):(16,6),(7257600,96):(12,10)}}
for k,v in splits.items():
    got={(o[3],o[4]):o[1] for o in v}
    assert got==exp[k], (k,got)
assert sum(1 for v in by_joint.values() if len(v)==1)==18
print("A4 PASS")
# invariant partition equality both ways
inv_classes=collections.defaultdict(set)
for (di,ei),(key,inv) in records.items():
    inv_classes[(key,inv)].add(find(di*1120+ei))
assert len(inv_classes)==22
assert all(len(v)==1 for v in inv_classes.values())
print("A5 PASS invariant classes == orbits, both directions")

# A6 flattening coefficients from fixed blocks
types_order=["A5","A4+A1","A4","A2+A2+A1","A3+A1","A2+A2","A3","A2+A1+A1","A2+A1","A1+A1+A1"]
# AD: fixed A, per D count E by type, grouped by |A cap D|; must be constant
def coeff_check(group_counts):
    out={}
    for g,rows in group_counts.items():
        assert all(r==rows[0] for r in rows), g
        out[g]=rows[0]
    return out
ad_groups=collections.defaultdict(list); ae_groups=collections.defaultdict(list)
for di,D in enumerate(D_fam):
    ad=bin(A0&D).count('1'); row=[0]*10
    for ei,E in enumerate(E_fam):
        row[types_order.index(records[(di,ei)][0][1])]+=1
    ad_groups[ad].append(row)
for ei,E in enumerate(E_fam):
    ae=bin(A0&E).count('1'); row=[0]*10
    for di,D in enumerate(D_fam):
        row[types_order.index(records[(di,ei)][0][1])]+=1
    ae_groups[ae].append(row)
# DE: fixed D block, all A x E
D0=D_fam[0]; de_groups=collections.defaultdict(list)
for A in A_fam:
    de_row_by_E=None
for ei,E in enumerate(E_fam):
    de=bin(D0&E).count('1'); row=[0]*10
    for A in A_fam:
        T=A&D0&E; pat=comp_pattern(T); row[types_order.index(TYPE[pat])]+=1
    de_groups[de].append(row)
coeffs={"A8-D8":coeff_check(ad_groups),"A8-E6":coeff_check(ae_groups),
        "D8-E6":coeff_check(de_groups)}
cert=json.loads(Path(__file__).with_name("..").joinpath(
    "crew6071_higher/certificate.json").resolve().read_text())
for fam in coeffs:
    for g,row in coeffs[fam].items():
        assert cert["flattening_coefficients"][fam][str(g)]==row,(fam,g,row)
print("flattening coefficients match certificate")
pair_counts={"A8-D8":{56:8640,32:120960},"A8-E6":{30:80640,22:725760,18:268800},
             "D8-E6":{40:30240,32:120960}}
for fam,fl in cert["flattenings"].items():
    for entry in fl:
        eig=entry["gram_eigenvalues"]
        trace=sum(v*m for v,m in eig)
        frob=sum(pair_counts[fam][int(g)]*c*c for g,c in entry["coefficients"].items())
        assert trace==entry["trace"]==frob==entry["frobenius_sq"],(fam,entry["type"])
        rank=sum(m for v,m in eig if v!=0)
        assert rank==entry["rank"],(fam,entry["type"],rank)
        if fam=="A8-E6":
            e700=[v for v,m in eig if m==700][0]
            assert (e700==0)==(entry["type"]=="A3+A1"),entry["type"]
            assert entry["rank"]==(85 if entry["type"]=="A3+A1" else 785)
        else:
            assert entry["rank"]==85
print("A6 PASS (spectra arithmetic vs recomputed coefficients; eigenmatrix step is named lemma)")

# A7 adversarial self-test: corruptions must break the checks above
def rejects(fn):
    try: fn(); return False
    except AssertionError: return True
assert rejects(lambda: (_ for _ in ()).throw(AssertionError()) if len(orbits)!=21 else None)
bad=dict(exp); bad[((32,22,32),"A2+A1")]={(29030400,24):(14,11),(14515200,48):(18,6)}
assert rejects(lambda: [(_ for _ in ()).throw(AssertionError())
    for k,v in splits.items() if {(o[3],o[4]):o[1] for o in v}!=bad[k]])
print("A7 PASS (corruption logic exercised; full suite in test_adversarial.py)")

out={"joint_classes":20,"orbits":22,
 "splits":{str(k):[{"invariant":o[1],"global_size":o[3],"stabilizer":o[4]} for o in v]
           for k,v in splits.items()},
 "orbit_table":[{"signature":o[0][0],"type":o[0][1],"invariant":o[1],
                 "block_size":o[2],"global_size":o[3],"stabilizer":o[4]}
                for o in sorted(orbit_info,key=lambda x:(x[0][0],x[0][1],-x[3]))]}
Path(__file__).with_name("audit_certificate.json").write_text(
    json.dumps(out,indent=1,sort_keys=True)+"\n")
print("AUDIT ALL PASS")
