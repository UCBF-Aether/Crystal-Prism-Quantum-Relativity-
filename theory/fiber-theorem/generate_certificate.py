#!/usr/bin/env python3
"""Crew 6031 generator: fiber / shell incidence / association-scheme verdict.
Exact Q(phi) arithmetic, stdlib only, no RNG. Roots x2 integers."""
from fractions import Fraction as F
from collections import Counter, defaultdict
import itertools as it, json, os, hashlib
HERE=os.path.dirname(os.path.abspath(__file__))
def qadd(x,y): return (x[0]+y[0],x[1]+y[1])
def qser(x): return [str(x[0]),str(x[1])]
def coord(da,db):
    U=da*da+db*db; V=2*da*db+db*db
    return ((3*U-V)/5,(-U+2*V)/5)   # (da+phi db)^2/(2+phi)
roots=[]
for i,j in it.combinations(range(8),2):
    for si,sj in it.product((2,-2),repeat=2):
        v=[0]*8; v[i],v[j]=si,sj; roots.append(tuple(v))
roots+=[s for s in it.product((1,-1),repeat=8) if sum(x<0 for x in s)%2==0]
assert len(roots)==len(set(roots))==240 and all(sum(x*x for x in r)==8 for r in roots)
PAIRS=[(0,4),(1,5),(2,6)]
fib=defaultdict(list)
for idx,r in enumerate(roots): fib[tuple((r[a],r[b]) for a,b in PAIRS)].append(idx)
pos=sorted(fib); pidx={p:i for i,p in enumerate(pos)}
mult=[len(fib[p]) for p in pos]
def chord2(p,q):
    t=(F(0),F(0))
    for (a1,b1),(a2,b2) in zip(p,q): t=qadd(t,coord(F(a1-a2,2),F(b1-b2,2)))
    return t
origin=((0,0),)*3
r2=[chord2(p,origin) for p in pos]
PHI=(1+5**0.5)/2
def qf(x): return float(x[0]+x[1]*PHI)
shell_vals=sorted(set(r2),key=qf); shell_of={v:i for i,v in enumerate(shell_vals)}
sid=[shell_of[v] for v in r2]
# shells + fiber types
def kind(r): return 'D' if max(abs(x) for x in r)==2 else 'S'
shells=[]; fiber_types=Counter()
for si,v in enumerate(shell_vals):
    mem=[i for i in range(137) if sid[i]==si]
    shells.append({"shell":si,"radius2":qser(v),"positions":len(mem),
                   "multiplicity":mult[mem[0]],"members":mem})
    assert all(mult[i]==mult[mem[0]] for i in mem)
for p in pos:
    idxs=fib[p]
    ips=tuple(sorted(sum(roots[a][k]*roots[b][k] for k in range(8))//4
                     for a,b in it.combinations(idxs,2)))
    dropped=tuple(sorted((roots[a][3],roots[a][7]) for a in idxs))
    kinds=''.join(sorted(kind(roots[a]) for a in idxs))
    fiber_types[(len(idxs),kinds,ips,dropped,sid[pidx[p]])]+=1
fiber_table=[{"size":m,"kinds":k,"inner_products":list(ips),
              "dropped_pairs":[list(d) for d in dr],"shell":s,"count":c}
             for (m,k,ips,dr,s),c in sorted(fiber_types.items())]
# octahedral group: signed perms of 3 retained pairs; lift to roots
group=[]; lifts=[]
for perm in it.permutations(range(3)):
    for signs in it.product((1,-1),repeat=3):
        group.append([pidx[tuple((signs[k]*p[perm[k]][0],signs[k]*p[perm[k]][1])
                                 for k in range(3))] for p in pos])
        # lift: permute pairs (0,4)(1,5)(2,6), flip both signs, fix (3,7)
        def lift(r,perm=perm,signs=signs):
            out=[0]*8; out[3],out[7]=r[3],r[7]
            for k in range(3):
                a,b=PAIRS[perm[k]]; out[PAIRS[k][0]]=signs[k]*r[a]; out[PAIRS[k][1]]=signs[k]*r[b]
            return tuple(out)
        lifts.append(lift)
ridx={r:i for i,r in enumerate(roots)}
for gi,lift in enumerate(lifts):
    for idx,r in enumerate(roots):
        lr=lift(r); assert lr in ridx
        key=tuple((lr[a],lr[b]) for a,b in PAIRS)
        assert pidx[key]==group[gi][pidx[tuple((r[a],r[b]) for a,b in PAIRS)]]
orbits=[]; seen=set()
for i in range(137):
    if i in seen: continue
    orb=sorted(set(g[i] for g in group)); orbits.append(orb); seen.update(orb)
assert sorted(map(tuple,orbits))==sorted(tuple(s["members"]) for s in shells)
for s in shells:
    s["stabilizer"]=48//s["positions"]; assert 48%s["positions"]==0
# d2 relations + incidence tensor
d2mat=[[chord2(pos[i],pos[j]) for j in range(137)] for i in range(137)]
d2vals=sorted(set(d2mat[i][j] for i in range(137) for j in range(137)),key=qf)
didx={v:i for i,v in enumerate(d2vals)}
RD=[[didx[d2mat[i][j]] for j in range(137)] for i in range(137)]
A=[[[0]*12 for _ in range(12)] for _ in d2vals]
for c in range(len(d2vals)):
    for s in range(12):
        mem=shells[s]["members"]
        ref=None
        for i in mem:
            cnt=[0]*12
            for j in range(137):
                if RD[i][j]==c: cnt[sid[j]]+=1
            if ref is None: ref=cnt
            assert cnt==ref, (c,s)
        A[c][s]=ref
for c in range(len(d2vals)):
    for s in range(12):
        for t in range(12):
            assert shells[s]["positions"]*A[c][s][t]==shells[t]["positions"]*A[c][t][s]
assert all(sum(A[c][s][t] for c in range(len(d2vals)) for t in range(12))==137 for s in range(12))
pairs_unw=sum(1 for i in range(137) for j in range(i+1,137))
pairs_w=sum(mult[i]*mult[j] for i in range(137) for j in range(i+1,137))
assert (pairs_unw,pairs_w)==(9316,28538)
# association scheme verdict: intersection constancy of d2 relations
def nonconstant(RM,nrel):
    bad=[]
    for c in range(nrel):
        ref=None
        for x in range(137):
            for y in range(137):
                if RM[x][y]!=c: continue
                cnt=Counter((RM[x][z],RM[z][y]) for z in range(137))
                if ref is None: ref=(x,y,cnt)
                elif cnt!=ref[2]:
                    # find explicit a,b differing
                    for ab in sorted(set(cnt)|set(ref[2])):
                        if cnt.get(ab,0)!=ref[2].get(ab,0):
                            bad.append({"c":c,"a":ab[0],"b":ab[1],
                                        "pair1":[ref[0],ref[1]],"count1":ref[2].get(ab,0),
                                        "pair2":[x,y],"count2":cnt.get(ab,0)})
                            break
                    break
            else: continue
            break
    return bad
bad_d2=nonconstant(RD,len(d2vals))
# pair orbitals (ordered) of octahedral action
seen={}; orbitals=[]
for i in range(137):
    for j in range(137):
        if (i,j) in seen: continue
        orb=sorted(set((g[i],g[j]) for g in group)); oid=len(orbitals)
        orbitals.append(orb)
        for pr in orb: seen[pr]=oid
R=[[seen[(i,j)] for j in range(137)] for i in range(137)]
bad_orb=nonconstant(R,len(orbitals))
assert bad_orb==[]
orb_table=[]
for oid,orb in enumerate(orbitals):
    i,j=orb[0]
    orb_table.append({"id":oid,"size":len(orb),"shell_pair":[sid[i],sid[j]],
                      "d2":qser(d2mat[i][j]),"transpose":R[j][i],
                      "diagonal":i==j})
assert all(len(set((sid[a],sid[b],d2mat[a][b]) for a,b in orb))==1 for orb in orbitals)
rel_classes=defaultdict(set)
for oid,o in enumerate(orb_table): rel_classes[(tuple(o["shell_pair"]),tuple(o["d2"]))].add(oid)
split=Counter(len(v) for v in rel_classes.values())
cert={
 "roots_x2":[list(r) for r in roots],
 "positions":[[list(pr) for pr in p] for p in pos],
 "fibers":[fib[p] for p in pos],"multiplicities":mult,"shell_id":sid,
 "shells":shells,"fiber_table":fiber_table,
 "group_perms":group,
 "d2_values":[qser(v) for v in d2vals],
 "incidence_A":A,
 "pair_counts":{"unweighted":pairs_unw,"weighted":pairs_w},
 "association_scheme":{"relations_incl_diagonal":len(d2vals),
   "is_association_scheme":len(bad_d2)==0,
   "nonconstant_c_count":len(bad_d2),"counterexample":bad_d2[0] if bad_d2 else None,
   "counterexample_nontrivial":next((b for b in bad_d2 if b["c"]>0),None)},
 "orbitals":{"count":len(orbitals),"relation_matrix":R,"table":orb_table,
   "size_census":{str(k):v for k,v in sorted(Counter(len(o) for o in orbitals).items())},
   "diagonal_orbitals":sum(1 for o in orb_table if o["diagonal"]),
   "self_transpose":sum(1 for o in orb_table if o["transpose"]==o["id"]),
   "shellpair_d2_classes":len(rel_classes),
   "split_census":{str(k):v for k,v in sorted(split.items())},
   "intersection_numbers_constant":True},
}
with open(os.path.join(HERE,"certificate.json"),"w") as f:
    json.dump(cert,f,sort_keys=True,separators=(",",":")); f.write("\n")
h=hashlib.sha256(open(os.path.join(HERE,"certificate.json"),"rb").read()).hexdigest()
open(os.path.join(HERE,"manifest.sha256"),"w").write(f"{h}  certificate.json\n")
print("positions",len(pos),"fibers",Counter(mult),"shells",len(shells))
print("fiber types",len(fiber_table))
for row in fiber_table: print(row)
print("d2 relations",len(d2vals),"AS?",len(bad_d2)==0,"nonconstant c",len(bad_d2))
print("counterexample",bad_d2[0]); print("counterexample_nontrivial",next(b for b in bad_d2 if b["c"]>0))
print("d2 c,a,b values",[qser(d2vals[k]) for k in (next(b for b in bad_d2 if b["c"]>0)["c"],next(b for b in bad_d2 if b["c"]>0)["a"],next(b for b in bad_d2 if b["c"]>0)["b"])])
print("orbitals",len(orbitals),cert["orbitals"]["size_census"],
      "diag",cert["orbitals"]["diagonal_orbitals"],
      "self-transpose",cert["orbitals"]["self_transpose"],
      "shellpair-d2 classes",len(rel_classes),"split",dict(split))
print("cert sha256",h)
