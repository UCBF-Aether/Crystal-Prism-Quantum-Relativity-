#!/usr/bin/env python3
"""Mission 011 core: exact E8 families, stabilizers, extension profiles."""
import hashlib, itertools, json
from fractions import Fraction

ROOTS=[]
for _i,_j in itertools.combinations(range(8),2):
    for _si in (2,-2):
        for _sj in (2,-2):
            _v=[0]*8;_v[_i]=_si;_v[_j]=_sj;ROOTS.append(tuple(_v))
for _s in itertools.product((1,-1),repeat=8):
    if _s.count(-1)%2==0: ROOTS.append(_s)
assert len(ROOTS)==240
IDX={r:k for k,r in enumerate(ROOTS)}
def dot(a,b): return sum(x*y for x,y in zip(a,b))//4
REFL=[[IDX[tuple(r[k]-dot(r,a)*a[k] for k in range(8))] for r in ROOTS] for a in ROOTS]
ADJ=[0]*240; ADJ1=[0]*240; ADJM1=[0]*240
for i in range(240):
    for j in range(240):
        d=dot(ROOTS[i],ROOTS[j])
        if i!=j and d!=0: ADJ[i]|=1<<j
        if d==1: ADJ1[i]|=1<<j
        if d==-1: ADJM1[i]|=1<<j
FULL=(1<<240)-1
SIMPLE=[(1,-1,-1,-1,-1,-1,-1,1),(2,2,0,0,0,0,0,0),(-2,2,0,0,0,0,0,0),
(0,-2,2,0,0,0,0,0),(0,0,-2,2,0,0,0,0),(0,0,0,-2,2,0,0,0),
(0,0,0,0,-2,2,0,0),(0,0,0,0,0,-2,2,0)]
def mask_of(idxs):
    m=0
    for i in idxs: m|=1<<i
    return m
def members(m): return [i for i in range(240) if m>>i&1]
def pop(m): return bin(m).count('1')
def act(m,p):
    o=0
    while m:
        b=m&-m;o|=1<<p[b.bit_length()-1];m^=b
    return o
def components(m):
    comps=[]
    while m:
        b=m&-m;stack=[b.bit_length()-1];m^=b;comp=0
        while stack:
            u=stack.pop();comp|=1<<u;nb=ADJ[u]&m
            while nb:
                bb=nb&-nb;stack.append(bb.bit_length()-1);m^=bb;nb^=bb
        comps.append(comp)
    return comps
def pattern(m): return tuple(sorted((pop(c) for c in components(m)),reverse=True))
def rank_of(m):
    rows=[[Fraction(x) for x in ROOTS[i]] for i in members(m)];rank=0
    for col in range(8):
        piv=next((r for r in range(rank,len(rows)) if rows[r][col]),None)
        if piv is None: continue
        rows[rank],rows[piv]=rows[piv],rows[rank]
        pv=rows[rank][col];rows[rank]=[x/pv for x in rows[rank]]
        for r in range(len(rows)):
            if r!=rank and rows[r][col]:
                f=rows[r][col];rows[r]=[x-f*y for x,y in zip(rows[r],rows[rank])]
        rank+=1
    return rank
COMP_TYPE={(2,1):'A1',(6,2):'A2',(12,3):'A3',(20,4):'A4',(30,5):'A5',
(42,6):'A6',(56,7):'A7',(72,8):'A8',(72,6):'E6',(24,4):'D4',(40,5):'D5',
(60,6):'D6',(84,7):'D7',(112,8):'D8',(126,7):'E7',(240,8):'E8'}
def type_label(m):
    if m==0: return 'empty'
    parts=[]
    for c in components(m):
        key=(pop(c),rank_of(c));parts.append(COMP_TYPE.get(key,f'pattern{key}'))
    return '+'.join(sorted(parts))
def _orbit(seed):
    seen={seed};fr=[seed]
    while fr:
        c=fr.pop()
        for p in REFL:
            n=act(c,p)
            if n not in seen: seen.add(n);fr.append(n)
    return sorted(seen,key=members)
def _seeds():
    d=mask_of([i for i,r in enumerate(ROOTS) if sum(1 for x in r if x)==2])
    a2=next((i,j) for i in range(240) for j in range(240) if dot(ROOTS[i],ROOTS[j])==-1)
    e=mask_of([i for i,r in enumerate(ROOTS) if dot(r,ROOTS[a2[0]])==0 and dot(r,ROOTS[a2[1]])==0])
    chain=[]
    def bt():
        if len(chain)==8: return True
        for i in range(240):
            if all(dot(ROOTS[i],ROOTS[c])==(-1 if k==len(chain)-1 else 0) for k,c in enumerate(chain)):
                chain.append(i)
                if bt(): return True
                chain.pop()
        return False
    assert bt();aset=set(chain);fr=list(chain)
    while fr:
        c=fr.pop()
        for ci in chain:
            n=REFL[ci][c]
            if n not in aset: aset.add(n);fr.append(n)
    return mask_of(aset),d,e
_FAM=None
def families():
    global _FAM
    if _FAM is None:
        a0,d0,e0=_seeds();A,D,E=_orbit(a0),_orbit(d0),_orbit(e0)
        assert (len(A),len(D),len(E))==(960,135,1120)
        _FAM={'A':A,'D':D,'E':E,'A_index':{m:i for i,m in enumerate(A)},
              'D_index':{m:i for i,m in enumerate(D)},'E_index':{m:i for i,m in enumerate(E)}}
    return _FAM
def stabilizer_generators(a,d,e):
    """Root permutations generating Stab_W(a,d,e), via exact Schreier-Sims
    (sympy) on roots+families domain. Returns (generators, order)."""
    from sympy.combinatorics import Permutation,PermutationGroup
    fam=families();gens=[]
    for s in SIMPLE:
        p=REFL[IDX[s]];arr=[0]*2455;arr[:240]=p
        for m,i in fam['A_index'].items(): arr[240+i]=240+fam['A_index'][act(m,p)]
        for m,i in fam['D_index'].items(): arr[1200+i]=1200+fam['D_index'][act(m,p)]
        for m,i in fam['E_index'].items(): arr[1335+i]=1335+fam['E_index'][act(m,p)]
        gens.append(Permutation(arr))
    G=PermutationGroup(gens)
    H=G.stabilizer(240+fam['A_index'][a]).stabilizer(1200+fam['D_index'][d]).stabilizer(1335+fam['E_index'][e])
    root_gens=[list(g.array_form[:240]) for g in H.generators]
    return root_gens,H.order()
def profile_levels(x,a,d,e):
    core=a&d&e
    base={'intersections':[pop(x&a),pop(x&d),pop(x&e)],
      'pair_patterns':[list(pattern(x&a)),list(pattern(x&d)),list(pattern(x&e))],
      'pair_types':[type_label(x&a),type_label(x&d),type_label(x&e)],
      'triple_patterns':[list(pattern(x&a&d)),list(pattern(x&a&e)),list(pattern(x&d&e))],
      'triple_types':[type_label(x&a&d),type_label(x&a&e),type_label(x&d&e)],
      'quad_pattern':list(pattern(x&core)),'quad_type':type_label(x&core)}
    regions=[]
    for bits in range(8):
        m=(a if bits&1 else ~a)&(d if bits&2 else ~d)&(e if bits&4 else ~e)
        regions.append(m&FULL)
    region=[[pop(x&r),list(pattern(x&r))] for r in regions]
    classes=[]
    for bits in range(16):
        m=regions[bits&7];m=m&x if bits&8 else m&~x;classes.append(m&FULL)
    col=[0]*240
    for b,m in enumerate(classes):
        for i in members(m): col[i]=b
    deg=[]
    for i in range(240):
        deg.append((col[i],tuple(pop((ADJ1[i] if s>0 else ADJM1[i])&classes[b])
                                  for b in range(16) for s in (1,-1))))
    # adjacency counts between 16 classes derived from degree vectors
    adj=[[0,0] for _ in range(136)];k=0
    for i in range(16):
        for j in range(i,16):
            adj[k]=[sum(v[1][2*j] for v in deg if v[0]==i),
                    sum(v[1][2*j+1] for v in deg if v[0]==i)];k+=1
    from collections import Counter
    degseq=sorted(Counter(deg).items(),key=lambda kv:str(kv[0]))
    degseq_json=[[list(k[1]),k[0],v] for k,v in degseq]
    levels=[base,{'base':base,'region':region},
            {'base':base,'region':region,'adjacency':adj},
            {'base':base,'region':region,'adjacency':adj,'degree_sequence':degseq_json}]
    return levels
def sha(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,separators=(',',':')).encode()).hexdigest()

TYPE011={(30,):'A5',(20,2):'A4+A1',(20,):'A4',(6,6,2):'A2+A2+A1',(12,2):'A3+A1',
(6,6):'A2+A2',(12,):'A3',(6,2,2):'A2+A1+A1',(6,2):'A2+A1',(2,2,2):'A1+A1+A1'}
def parent_profile(a,d,e):
    core=a&d&e;pat=pattern(core)
    sig=[pop(a&d),pop(a&e),pop(d&e)]
    left=pattern((a&d)&~core);bit=int(max(left)>=15) if left else 0
    return sig,TYPE011.get(pat),bit
def profile_blocks(a,d,e,x,fourth):
    """All invariant blocks of ordered quadruple (a,d,e,x), from root sets only."""
    sig,typ,bit=parent_profile(a,d,e)
    levels=profile_levels(x,a,d,e)
    base=levels[0];region=levels[1]['region'];adj=levels[2]['adjacency']
    degseq=levels[3]['degree_sequence']
    from collections import Counter
    def agg(keyfn):
        c=Counter()
        for vec,col,cnt in degseq: c[keyfn(vec,col)]+=cnt
        return sorted([[list(k) if isinstance(k,tuple) else k,v] for k,v in c.items()],key=lambda t:str(t))
    blocks={
      'parent_signature':sig,'parent_type':typ,'parent_bit':bit,
      'fourth_family':fourth,
      'intersections':base['intersections'],
      'pair_patterns':base['pair_patterns'],'pair_types':base['pair_types'],
      'triple_patterns':base['triple_patterns'],'triple_types':base['triple_types'],
      'quad_pattern':base['quad_pattern'],'quad_type':base['quad_type'],
      'venn_region':region,'adjacency':adj,'degree_sequence':degseq,
      'adjacency_plus':[p[0] for p in adj],'adjacency_minus':[p[1] for p in adj],
      'degseq_no_color':agg(lambda v,c:tuple(v)),
      'degseq_plus':agg(lambda v,c:(c,tuple(v[0::2]))),
      'degseq_minus':agg(lambda v,c:(c,tuple(v[1::2]))),
      'degseq_class_sizes':agg(lambda v,c:c),
    }
    energy=[0]*16
    for vec,col,cnt in degseq: energy[col]+=cnt*sum(v*v for v in vec[0::2])
    blocks['color_energy']=energy
    blocks['color_energy_nox']=energy[:8]
    blocks['color_energy_x']=energy[8:]
    return blocks
BLOCKS_MAIN=['parent_signature','parent_type','parent_bit','fourth_family',
 'intersections','pair_patterns','pair_types','triple_patterns','triple_types',
 'quad_pattern','quad_type','venn_region','adjacency','degree_sequence']
def color_energy(a,d,e,x):
    """16-vector: for each root color class b (membership in a,d,e,x),
    sum over roots r of color b of squared norm of plus-degree vector
    (counts of +1-inner-product neighbours in each of 16 classes)."""
    regions=[]
    for bits in range(8):
        regions.append(((a if bits&1 else ~a)&(d if bits&2 else ~d)&(e if bits&4 else ~e))&FULL)
    classes=[((regions[b&7]&x) if b&8 else (regions[b&7]&~x))&FULL for b in range(16)]
    col=[0]*240
    for b,m in enumerate(classes):
        for i in members(m): col[i]=b
    energy=[0]*16
    for i in range(240):
        energy[col[i]]+=sum(pop(ADJ1[i]&classes[b])**2 for b in range(16))
    return energy
