# Crew 5982 exact branching vs shells. Fractions only, no floats in decisions.
import sys, itertools as it
from collections import Counter, deque, defaultdict
from fractions import Fraction as F
sys.path.insert(0, '/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, signature, index, proj_key, root_shell, shell_keys

def actual(i): return tuple(F(x,2) for x in roots[i])
def dot(u,v): return sum(x*y for x,y in zip(u,v))
def sub(u,v): return tuple(x-y for x,y in zip(u,v))
def scale(c,u): return tuple(c*x for x in u)
def add(u,v): return tuple(x+y for x,y in zip(u,v))

a_i, b_i = index[(2,2,0,0,0,0,0,0)], index[(-2,0,2,0,0,0,0,0)]
A, B = actual(a_i), actual(b_i)
e6 = [k for k in range(240) if GRAM[k][a_i]==GRAM[k][b_i]==0]
a2 = [k for k in range(240) if all(roots[k][t]==0 for t in range(3,8))
      and roots[k][0]==roots[k][1]-roots[k][2]]
rest = [k for k in range(240) if k not in set(e6) and k not in set(a2)]
print("B1 root split E6/A2/rest", len(e6), len(a2), len(rest), "Cartan 8=6+2, 248=",72+6+len(rest)+8)

# A2 pairings of rest; E6 component = r - proj onto span(A,B)
# Gram of (A,B): [[2,-1],[-1,2]], inverse (1/3)[[2,1],[1,2]]
def e6_comp(r):
    da, db = dot(r,A), dot(r,B)
    ca, cb = (2*da+db)/3, (da+2*db)/3
    return sub(r, add(scale(ca,A), scale(cb,B))), (da,db)  # pairings <r,A>,<r,B> (coroot pairings since |A|^2=2)
groups = defaultdict(list)
for k in rest:
    w, pair = e6_comp(actual(k)); groups[pair].append((k,w))
print("B1 A2 pairing groups (pairing -> count)", {str(k):len(v) for k,v in sorted(groups.items())})
trip = [(F(1),F(0)),(F(-1),F(1)),(F(0),F(-1))]
anti = [tuple(-x for x in p) for p in trip]
sets_trip = [frozenset(w for _,w in groups[p]) for p in trip]
sets_anti = [frozenset(w for _,w in groups[p]) for p in anti]
print("B1 triplet E6 weight sets equal, size", sets_trip[0]==sets_trip[1]==sets_trip[2], len(sets_trip[0]))
print("B1 antitriplet sets equal, = negatives of triplet",
      sets_anti[0]==sets_anti[1]==sets_anti[2],
      sets_anti[0]==frozenset(tuple(-x for x in w) for w in sets_trip[0]))
W27 = sorted(sets_trip[0])
print("B1 27 weight norms", Counter(dot(w,w) for w in W27))
print("B1 27 pairing counts vs E6 roots", Counter(tuple(sorted(Counter(
    dot(w,actual(k)) for k in e6).items())) for w in W27))
print("B1 => 248=(78,1)+(1,8)+(27,3)+(27bar,3bar) dims", 78+8+81+81)

# B2 D5 via w0 (unique-19 weight direction from crew5980)
w0 = (F(2,3),F(-2,3),F(2,3),F(0),F(0),F(0),F(0),F(0))
d5 = [k for k in e6 if dot(actual(k),w0)==0]
s_plus = [k for k in e6 if dot(actual(k),w0)==1]
s_minus = [k for k in e6 if dot(actual(k),w0)==-1]
print("B2 E6 roots by U1 charge <r,w0>: D5/16/16bar", len(d5), len(s_plus), len(s_minus),
      "78=45+1+16+16:", 45+1+16+16, "D5 positions", signature(d5)[1])
charges27 = Counter(dot(w,w0) for w in W27)
print("B2 27 U1 charges <w,w0> -> count", {str(k):v for k,v in sorted(charges27.items())})
# D5-span components of each charge sector: distinct count + norms
def d5_comp(w):  # remove w0 component: coeff=<w,w0>/|w0|^2, |w0|^2=4/3
    return sub(w, scale(dot(w,w0)/dot(w0,w0), w0))
for c in sorted(charges27):
    sec = [w for w in W27 if dot(w,w0)==c]
    comps = [d5_comp(w) for w in sec]
    print("B2 27 sector charge", c, "size", len(sec), "distinct D5 comps", len(set(comps)),
          "comp norms", dict(Counter(dot(x,x) for x in comps)))
print("B2 => 27 = 16+10+1 sizes", sorted(charges27.values(), reverse=True),
      "; 27bar conjugate charges", {str(-k):v for k,v in sorted(charges27.items())})

# B3 56: E7 roots orth A; minuscule orbit of u=B+(1/2)A under E7 reflections
e7 = [k for k in range(240) if GRAM[k][a_i]==0]
u = add(B, scale(F(1,2),A))
print("B3 E7 roots", len(e7), "u", u, "|u|^2", dot(u,u), "<u,A>", dot(u,A))
seen={u}; dq=deque([u])
while dq:
    v=dq.popleft()
    for k in e7:
        r=actual(k); w=sub(v, scale(dot(v,r), r))  # reflect: v-<v,r>r, |r|^2=2
        if w not in seen: seen.add(w); dq.append(w)
W56=sorted(seen)
print("B3 56 orbit size", len(W56), "norms", Counter(dot(w,w) for w in W56))
print("B3 pairing values vs E7 roots", sorted({dot(w,actual(k)) for w in W56 for k in e7}))
# decompose: E6 comp + U1 coeff along u (<v,u>/|u|^2)
dec56 = Counter()
comp_by_charge = defaultdict(set)
for w in W56:
    c = dot(w,u)/dot(u,u)
    comp = sub(w, scale(c,u))
    # comp must lie in E6 span: orth A and B
    assert dot(comp,A)==0 and dot(comp,B)==0
    dec56[c]+=1; comp_by_charge[c].add(comp)
print("B3 56 U1 coeff -> count", {str(k):v for k,v in sorted(dec56.items())})
for c in sorted(comp_by_charge):
    s=comp_by_charge[c]
    print("B3 sector coeff",c,"E6 comps",len(s),
          "is 27 set", s==set(W27), "is 27bar set", s==set(tuple(-x for x in w) for w in W27),
          "is {0}", s=={tuple(F(0) for _ in range(8))})
print("B3 => 56 = 27+27bar+1+1; then D5: 27->{16,10,1}, 27bar->{16bar,10,1}, +1+1")

# B4 shells / positions
sectors = {"E6roots":e6, "A2roots":a2,
           "27x3":[k for p in trip for k,_ in groups[p]],
           "27barx3bar":[k for p in anti for k,_ in groups[p]],
           "D5roots":d5, "16roots":s_plus, "16barroots":s_minus, "E7roots":e7}
possets={}
for name,idxs in sectors.items():
    sig,pos = signature(idxs); possets[name]={proj_key(roots[i]) for i in idxs}
    print("B4",name,"n",len(idxs),"positions",pos,"shellsig",sig,
          "shells occupied",sum(1 for x in sig if x))
print("B4 total E8 positions", signature(list(range(240)))[1],
      "E7",signature(e7)[1],"E6",signature(e6)[1])
for x,y in [("E6roots","A2roots"),("E6roots","27x3"),("27x3","27barx3bar"),
            ("D5roots","16roots"),("16roots","16barroots"),("E6roots","E7roots")]:
    print("B4 position overlap",x,y,len(possets[x]&possets[y]),
          "of",len(possets[x]),len(possets[y]))
# weights projected: position keys + exact radius^2 in Q(phi)
def wpos(w): return tuple((w[k],w[k+4]) for k in range(3))
def wr2(w):
    uu=vv=F(0)
    for k in range(3):
        x,y=w[k],w[k+4]; uu+=x*x+y*y; vv+=2*x*y+y*y
    return ((3*uu-vv)/5, (-uu+2*vv)/5)
for name,W in [("27weights",W27),("56weights",W56)]:
    radii=Counter(wr2(w) for w in W)
    print("B4",name,"distinct proj positions",len({wpos(w) for w in W}),"of",len(W),
          "distinct r2 keys",len(radii),"r2 on root shells",sum(1 for r in radii if r in shell_keys),
          "counts per r2",sorted(radii.values(),reverse=True))
print("ALL EXACT CHECKS DONE")
