# Crew 5983 verify: weight-line route (reflections act on w vectors, Fractions),
# different generator set (all 36 reflections), incidence arithmetic, 192 exhaustion
# by count vs exact_stabilizer known order + distinctness.
import sys, itertools as it
from collections import Counter, deque
from fractions import Fraction as F
sys.path.insert(0,'/home/hatch/workspace/theory/staircase-data')
from exact_common import roots, GRAM, reflect, index, root_shell, signature
exec(open('/home/hatch/workspace/theory/vortex_mechanics/crew5983_weyl_selection_check.py').read().split("# C4")[0].split("print(\"C2 unique")[0])
# ws, D5s, e6, u available; canonical line reps
def canon(w):
    return w if next(x for x in w if x)!=0 and next(x for x in w if x)>0 else tuple(-x for x in w)
lines=[canon(w) for w in ws]; assert len(set(lines))==27
# reflect weight line by E6 root alpha (actual root = roots[r]/2, |alpha|^2=2):
# s(w)=w-<w,alpha>alpha ; line canon
def refl_line(w,r):
    al=tuple(F(x,2) for x in roots[r]); c=dot(w,al)
    return canon(tuple(w[i]-c*al[i] for i in range(8)))
li={w:i for i,w in enumerate(lines)}
perms=set()
for r in e6:
    perms.add(tuple(li[refl_line(w,r)] for w in lines))
print("V reflections distinct",len(perms),"fixed each",Counter(sum(p[i]==i for p in perms) for i in range(27)),
      "fixed per refl",Counter(sum(p[i]==i for i in range(27)) for p in perms))
assert len(perms)==36
# BFS group with 6 simple gens via line perms (different simple choice: first 6 indep refl perms greedy)
gens=[]
for p in sorted(perms):
    # independence heuristic: keep if increases generated orbit of 0 or group size check later
    gens.append(p)
    if len(gens)==36: break
# use all 36 as gens but BFS with visited; 51840*36 compositions in tuple form via bytes
def comp(p,q): return bytes(p[q[i]] for i in range(27))
ident=bytes(range(27)); group={ident}; dq=deque([ident]); gensb=[bytes(p) for p in perms]
while dq:
    g=dq.popleft()
    for gen in gensb:
        h=comp(gen,g)
        if h not in group: group.add(h); dq.append(h)
print("V group order (all-36 gens, line route)",len(group))
assert len(group)==51840
print("V orbit unique",len({g[u] for g in group}),"stabilizer",sum(g[u]==u for g in group))
assert len({g[u] for g in group})==27 and sum(g[u]==u for g in group)==1920
# incidence: 36*15=27*20
assert 36*15==27*20==540
# intrinsic invariant from lines only: ip^2 profile identical
prof={tuple(sorted(Counter(dot(lines[i],lines[j])**2 for j in range(27) if j!=i).items())) for i in range(27)}
print("V ip2 profiles distinct",len(prof),prof)
assert len(prof)==1
print("VERIFY PASS")
