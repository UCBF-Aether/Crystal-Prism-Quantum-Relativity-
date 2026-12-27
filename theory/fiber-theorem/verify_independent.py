#!/usr/bin/env python3
"""Crew 6031 independent verifier. No shared code with generator:
roots from E8 lattice definition by bounded enumeration; arithmetic in
Q(sqrt5) (generator: Q(phi)); all tables recomputed and compared."""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, os, sys, hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
cert_path=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,"certificate.json")
# manifest check only for default cert
if len(sys.argv)<=1:
    h=hashlib.sha256(open(cert_path,"rb").read()).hexdigest()
    assert open(os.path.join(HERE,"manifest.sha256")).read().split()[0]==h,"manifest"
    print("PASS manifest")
cert=json.load(open(cert_path))
def fail(m): raise AssertionError(m)
# roots: x2 integer vectors, all coords same parity, sum divisible by 4, norm2=8
roots=[]
for v in it.product(range(-2,3),repeat=8):
    if sum(x*x for x in v)!=8: continue
    if len(set(x%2 for x in v))!=1: continue
    if sum(v)%4!=0: continue
    roots.append(v)
assert len(roots)==240, len(roots)
assert set(map(tuple,cert["roots_x2"]))==set(roots); print("PASS roots lattice census")
PAIRS=[(0,4),(1,5),(2,6)]
fib=defaultdict(list)
for r in roots: fib[tuple((r[a],r[b]) for a,b in PAIRS)].append(r)
pos=sorted(fib)
assert [[list(p) for p in key] for key in pos]==cert["positions"]
assert [len(fib[p]) for p in pos]==cert["multiplicities"]
assert Counter(len(fib[p]) for p in pos)==Counter({1:60,2:64,4:13})
for i,p in enumerate(pos):
    assert set(map(tuple,(cert["roots_x2"][k] for k in cert["fibers"][i])))==set(fib[p])
print("PASS positions/fibers 137 = 60x1+64x2+13x4")
# Q(sqrt5): (u,v)=u+v*sqrt5 ; phi=(1+sqrt5)/2
def coord5(da,db):
    A=da+db/2; B=db/2
    # (A+B s)^2 * (5-s)/10
    U=A*A+5*B*B; V=2*A*B
    return ((5*U-5*V)/10,(5*V-U)/10)
def chord5(p,q):
    t=(F(0),F(0))
    for (a1,b1),(a2,b2) in zip(p,q):
        c=coord5(F(a1-a2,2),F(b1-b2,2)); t=(t[0]+c[0],t[1]+c[1])
    return t
def to_phi(w):  # u+v s = a+b phi with b=2v, a=u-v
    return (w[0]-w[1],2*w[1])
origin=((0,0),)*3
r2=[to_phi(chord5(p,origin)) for p in pos]
PHI=(1+5**0.5)/2
shell_vals=sorted(set(r2),key=lambda x:float(x[0]+x[1]*PHI))
sid=[shell_vals.index(v) for v in r2]
assert sid==cert["shell_id"] and len(shell_vals)==12
for si,s in enumerate(cert["shells"]):
    mem=[i for i in range(137) if sid[i]==si]
    assert s["members"]==mem and s["positions"]==len(mem)
    assert [str(shell_vals[si][0]),str(shell_vals[si][1])]==s["radius2"]
    assert all(len(fib[pos[i]])==s["multiplicity"] for i in mem)
    assert s["stabilizer"]*len(mem)==48
print("PASS shells 12, multiplicity constant per shell")
# fiber table
def kind(r): return 'D' if max(abs(x) for x in r)==2 else 'S'
ft=Counter()
for p in pos:
    rs=fib[p]
    ips=tuple(sorted(sum(a[k]*b[k] for k in range(8))//4 for a,b in it.combinations(rs,2)))
    dr=tuple(sorted((r[3],r[7]) for r in rs))
    ft[(len(rs),''.join(sorted(kind(r) for r in rs)),ips,dr,sid[pos.index(p)])]+=1
cert_ft=Counter()
for row in cert["fiber_table"]:
    cert_ft[(row["size"],row["kinds"],tuple(row["inner_products"]),
             tuple(tuple(d) for d in row["dropped_pairs"]),row["shell"])]+=row["count"]
assert ft==cert_ft and sum(ft.values())==137
print("PASS fiber classification",len(ft),"rows")
# group as set of perms
pidx={p:i for i,p in enumerate(pos)}
group=set()
for signs in it.product((1,-1),repeat=3):
    for perm in it.permutations(range(3)):
        group.add(tuple(pidx[tuple((signs[k]*p[perm[k]][0],signs[k]*p[perm[k]][1])
                                   for k in range(3))] for p in pos))
assert group==set(tuple(g) for g in cert["group_perms"]) and len(group)==48
orbits=set()
for i in range(137): orbits.add(tuple(sorted(set(g[i] for g in group))))
assert orbits==set(tuple(s["members"]) for s in cert["shells"])
print("PASS octahedral group 48, orbits = shells")
# d2 + incidence
d2mat=[[to_phi(chord5(pos[i],pos[j])) for j in range(137)] for i in range(137)]
d2vals=sorted(set(d2mat[i][j] for i in range(137) for j in range(137)),
              key=lambda x:float(x[0]+x[1]*PHI))
assert [[str(v[0]),str(v[1])] for v in d2vals]==cert["d2_values"]
didx={v:i for i,v in enumerate(d2vals)}
RD=[[didx[d2mat[i][j]] for j in range(137)] for i in range(137)]
A=cert["incidence_A"]
for c in range(len(d2vals)):
    for s in range(12):
        for i in cert["shells"][s]["members"]:
            cnt=[0]*12
            for j in range(137):
                if RD[i][j]==c: cnt[sid[j]]+=1
            assert cnt==A[c][s],(c,s,i)
        for t in range(12):
            assert cert["shells"][s]["positions"]*A[c][s][t]==cert["shells"][t]["positions"]*A[c][t][s]
assert cert["pair_counts"]=={"unweighted":9316,"weighted":28538}
print("PASS incidence tensor 77x12x12, reciprocity, pair counts")
# intersection constancy helper (own implementation)
def bad_relations(RM,nrel):
    bad=[]
    for c in range(nrel):
        ref=None; isbad=False
        for x in range(137):
            for y in range(137):
                if RM[x][y]!=c: continue
                cnt={}
                for z in range(137):
                    k=(RM[x][z],RM[z][y]); cnt[k]=cnt.get(k,0)+1
                if ref is None: ref=cnt
                elif cnt!=ref: isbad=True; break
            if isbad: break
        if isbad: bad.append(c)
    return bad
bad=bad_relations(RD,len(d2vals))
assert len(bad)==cert["association_scheme"]["nonconstant_c_count"]
assert cert["association_scheme"]["is_association_scheme"]==False and bad
for key in ("counterexample","counterexample_nontrivial"):
    ce=cert["association_scheme"][key]
    for pair,count in ((ce["pair1"],ce["count1"]),(ce["pair2"],ce["count2"])):
        x,y=pair; assert RD[x][y]==ce["c"]
        assert sum(1 for z in range(137) if RD[x][z]==ce["a"] and RD[z][y]==ce["b"])==count
    assert ce["count1"]!=ce["count2"]
print("PASS association-scheme verdict: NOT a scheme,",len(bad),"of 77 relations nonconstant")
# orbitals partition recomputed
seen={}; parts=[]
for i in range(137):
    for j in range(137):
        if (i,j) in seen: continue
        orb=frozenset((g[i],g[j]) for g in group); parts.append(orb)
        for pr in orb: seen[pr]=len(parts)-1
R=cert["orbitals"]["relation_matrix"]
cert_parts=set()
for oid in range(cert["orbitals"]["count"]):
    cert_parts.add(frozenset((i,j) for i in range(137) for j in range(137) if R[i][j]==oid))
assert set(parts)==cert_parts and len(parts)==587
assert bad_relations(R,587)==[]
tab=cert["orbitals"]["table"]
assert Counter(len(p) for p in parts)==Counter({int(k):v for k,v in cert["orbitals"]["size_census"].items()})
assert cert["orbitals"]["diagonal_orbitals"]==12
assert cert["orbitals"]["self_transpose"]==sum(1 for o in tab if o["transpose"]==o["id"])
classes=defaultdict(set)
for o in tab: classes[(tuple(o["shell_pair"]),tuple(o["d2"]))].add(o["id"])
assert len(classes)==cert["orbitals"]["shellpair_d2_classes"]==554
assert Counter(len(v) for v in classes.values())==Counter({1:523,2:29,3:2})
for o in tab:
    cells=[(i,j) for i in range(137) for j in range(137) if R[i][j]==o["id"]]
    assert len(cells)==o["size"]
    i,j=cells[0]
    assert [sid[i],sid[j]]==o["shell_pair"]
    assert [str(d2mat[i][j][0]),str(d2mat[i][j][1])]==o["d2"]
    assert R[j][i]==o["transpose"]
print("PASS orbitals 587 coherent configuration, intersection numbers constant")
print("ALL CHECKS PASS")
