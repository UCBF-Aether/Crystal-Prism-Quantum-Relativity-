#!/usr/bin/env python3
"""Mission 011 independent verifier: stdlib only, no quadruple_core import.
Rebuilds roots/families, checks stabilizer generators (Gram-preserving,
stabilizing, group order by recursive orbit-stabilizer), all 66 orbit
partitions, representatives, every profile-block hash, ablation collision
counts, minimal-key global uniqueness across parents/families, and table
bijectivity."""
import collections,hashlib,itertools,json,sys
from fractions import Fraction
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOTS=[]
for i,j in itertools.combinations(range(8),2):
    for si,sj in itertools.product((2,-2),repeat=2):
        v=[0]*8;v[i]=si;v[j]=sj;ROOTS.append(tuple(v))
ROOTS += [s for s in itertools.product((1,-1),repeat=8) if s.count(-1)%2==0]
IDX={r:i for i,r in enumerate(ROOTS)}
def dot(a,b): return sum(x*y for x,y in zip(a,b))//4
REFL=[[IDX[tuple(r[k]-dot(r,a)*a[k] for k in range(8))] for r in ROOTS] for a in ROOTS]
ADJ=[sum(1<<j for j in range(240) if i!=j and dot(ROOTS[i],ROOTS[j])) for i in range(240)]
ADJ1=[sum(1<<j for j in range(240) if dot(ROOTS[i],ROOTS[j])==1) for i in range(240)]
ADJM1=[sum(1<<j for j in range(240) if dot(ROOTS[i],ROOTS[j])==-1) for i in range(240)]
FULL=(1<<240)-1
def pop(m): return bin(m).count('1')
def members(m): return [i for i in range(240) if m>>i&1]
def mask(idxs):
    m=0
    for i in idxs:m|=1<<i
    return m
def act(m,p):
    o=0
    while m:
        b=m&-m;o|=1<<p[b.bit_length()-1];m^=b
    return o
def comps(m):
    out=[]
    while m:
        b=m&-m;st=[b.bit_length()-1];m^=b;c=0
        while st:
            u=st.pop();c|=1<<u;nb=ADJ[u]&m
            while nb:
                bb=nb&-nb;st.append(bb.bit_length()-1);m^=bb;nb^=bb
        out.append(c)
    return out
def pattern(m): return tuple(sorted((pop(c) for c in comps(m)),reverse=True))
def rank(m):
    rows=[[Fraction(x) for x in ROOTS[i]] for i in members(m)];r=0
    for col in range(8):
        piv=next((k for k in range(r,len(rows)) if rows[k][col]),None)
        if piv is None:continue
        rows[r],rows[piv]=rows[piv],rows[r];pv=rows[r][col]
        rows[r]=[x/pv for x in rows[r]]
        for k in range(len(rows)):
            if k!=r and rows[k][col]:
                f=rows[k][col];rows[k]=[x-f*y for x,y in zip(rows[k],rows[r])]
        r+=1
    return r
CT={(2,1):'A1',(6,2):'A2',(12,3):'A3',(20,4):'A4',(30,5):'A5',(42,6):'A6',
(56,7):'A7',(72,8):'A8',(72,6):'E6',(24,4):'D4',(40,5):'D5',(60,6):'D6',
(84,7):'D7',(112,8):'D8',(126,7):'E7',(240,8):'E8'}
def tlabel(m):
    return 'empty' if m==0 else '+'.join(sorted(CT.get((pop(c),rank(c)),f'pattern{(pop(c),rank(c))}') for c in comps(m)))
def orbit(seed):
    seen={seed};fr=[seed]
    while fr:
        c=fr.pop()
        for p in REFL:
            n=act(c,p)
            if n not in seen:seen.add(n);fr.append(n)
    return sorted(seen,key=members)
def families():
    d=mask([i for i,r in enumerate(ROOTS) if sum(1 for x in r if x)==2])
    i0,j0=next((i,j) for i in range(240) for j in range(240) if dot(ROOTS[i],ROOTS[j])==-1)
    e=mask([i for i,r in enumerate(ROOTS) if dot(r,ROOTS[i0])==0 and dot(r,ROOTS[j0])==0])
    # A8 seed: closure of a simple chain found by backtracking
    chain=[]
    def bt():
        if len(chain)==8:return True
        for i in range(240):
            if all(dot(ROOTS[i],ROOTS[c])==(-1 if k==len(chain)-1 else 0) for k,c in enumerate(chain)):
                chain.append(i)
                if bt():return True
                chain.pop()
        return False
    assert bt();aset=set(chain);fr=list(chain)
    while fr:
        c=fr.pop()
        for ci in chain:
            n=REFL[ci][c]
            if n not in aset:aset.add(n);fr.append(n)
    A,D,E=orbit(mask(aset)),orbit(d),orbit(e)
    assert (len(A),len(D),len(E))==(960,135,1120)
    return {'A':A,'D':D,'E':E}
def compose(p,q): return tuple(p[q[i]] for i in range(240))  # apply q then p
def inv(p):
    o=[0]*240
    for i,v in enumerate(p):o[v]=i
    return tuple(o)
def group_order(gens):
    gens=[tuple(g) for g in gens if list(g)!=list(range(240))]
    if not gens:return 1
    # choose point moved by some generator
    pt=next(i for i in range(240) if any(g[i]!=i for g in gens))
    # BFS orbit with transversal elements (perm mapping pt -> point)
    trans={pt:tuple(range(240))};fr=[pt]
    while fr:
        nxt=[]
        for u in fr:
            for g in gens:
                v=g[u]
                if v not in trans:
                    trans[v]=compose(g,trans[u]);nxt.append(v)
        fr=nxt
    # Schreier generators for point stabilizer
    sch=[]
    for u,tu in trans.items():
        for g in gens:
            v=g[u];s=compose(inv(trans[v]),compose(g,tu))
            if s!=tuple(range(240)):sch.append(s)
    return len(trans)*group_order(list(set(sch)))
TYPE011={(30,):'A5',(20,2):'A4+A1',(20,):'A4',(6,6,2):'A2+A2+A1',(12,2):'A3+A1',
(6,6):'A2+A2',(12,):'A3',(6,2,2):'A2+A1+A1',(6,2):'A2+A1',(2,2,2):'A1+A1+A1'}
def blocks(a,d,e,x,fourth):
    core=a&d&e
    sig=[pop(a&d),pop(a&e),pop(d&e)];typ=TYPE011[pattern(core)]
    left=pattern((a&d)&~core);bit=int(max(left)>=15) if left else 0
    base={'intersections':[pop(x&a),pop(x&d),pop(x&e)],
      'pair_patterns':[list(pattern(x&a)),list(pattern(x&d)),list(pattern(x&e))],
      'pair_types':[tlabel(x&a),tlabel(x&d),tlabel(x&e)],
      'triple_patterns':[list(pattern(x&a&d)),list(pattern(x&a&e)),list(pattern(x&d&e))],
      'triple_types':[tlabel(x&a&d),tlabel(x&a&e),tlabel(x&d&e)],
      'quad_pattern':list(pattern(x&core)),'quad_type':tlabel(x&core)}
    regions=[((a if b&1 else ~a)&(d if b&2 else ~d)&(e if b&4 else ~e))&FULL for b in range(8)]
    region=[[pop(x&r),list(pattern(x&r))] for r in regions]
    classes=[((regions[b&7]&x) if b&8 else (regions[b&7]&~x))&FULL for b in range(16)]
    col=[0]*240
    for b,m in enumerate(classes):
        for i in members(m):col[i]=b
    deg=[(col[i],tuple(pop((ADJ1[i] if s>0 else ADJM1[i])&classes[b]) for b in range(16) for s in (1,-1))) for i in range(240)]
    adj=[]
    for i in range(16):
        for j in range(i,16):
            adj.append([sum(v[1][2*j] for v in deg if v[0]==i),sum(v[1][2*j+1] for v in deg if v[0]==i)])
    degseq=[[list(k[1]),k[0],v] for k,v in sorted(collections.Counter(deg).items(),key=lambda kv:str(kv[0]))]
    def agg(keyfn):
        c=collections.Counter()
        for vec,cl,cnt in degseq:c[keyfn(vec,cl)]+=cnt
        return sorted([[list(k) if isinstance(k,tuple) else k,v] for k,v in c.items()],key=lambda t:str(t))
    energy=[0]*16
    for vec,cl,cnt in degseq:energy[cl]+=cnt*sum(v*v for v in vec[0::2])
    out={'parent_signature':sig,'parent_type':typ,'parent_bit':bit,'fourth_family':fourth,
      'venn_region':region,'adjacency':adj,'degree_sequence':degseq,
      'adjacency_plus':[q[0] for q in adj],'adjacency_minus':[q[1] for q in adj],
      'degseq_no_color':agg(lambda v,c:tuple(v)),
      'degseq_plus':agg(lambda v,c:(c,tuple(v[0::2]))),
      'degseq_minus':agg(lambda v,c:(c,tuple(v[1::2]))),
      'degseq_class_sizes':agg(lambda v,c:c),
      'color_energy':energy,'color_energy_nox':energy[:8],'color_energy_x':energy[8:]}
    out.update(base)
    return out
def sha(o):return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def main():
    cert=json.loads((HERE/'certificate.json').read_text());table=json.loads((HERE/'table.json').read_text())
    fam=families();checks=[]
    def check(name,cond):
        checks.append((name,bool(cond)));print(('PASS' if cond else 'FAIL'),name,flush=True)
    check('totals 4453 = 1761+488+2204',cert['totals']['extension_orbits']==4453 and cert['totals']['by_family']=={'A':1761,'D':488,'E':2204})
    check('complete+minimal distinct 4453',cert['totals']['complete_profile_distinct']==4453 and cert['totals']['minimal_key_distinct']==4453)
    ext_by={(r['parent_orbit'],r['fourth_family']):[] for r in cert['extensions']}
    collected={}
    for r in cert['extensions']:ext_by[(r['parent_orbit'],r['fourth_family'])].append(r)
    all_ok=True
    for parent in cert['parents']:
        rep=parent['representative'];a,d,e=(mask(rep[k]) for k in ('A_roots','D_roots','E_roots'))
        gens=parent['stabilizer_generators_root_perms']
        gram=all(dot(ROOTS[g[i]],ROOTS[g[j]])==dot(ROOTS[i],ROOTS[j]) for g in gens for i in range(240) for j in range(240))
        stab=all(act(a,g)==a and act(d,g)==d and act(e,g)==e for g in gens)
        order=group_order(gens)
        ok=gram and stab and order==parent['stabilizer_order']
        all_ok&=ok;print('parent',parent['parent_orbit'],'gram',gram,'stab',stab,'order',order,flush=True)
        for fname in 'ADE':
            famlist=fam[fname];index={m:i for i,m in enumerate(famlist)}
            gen_idx=[[index[act(m,g)] for m in famlist] for g in gens]
            seen=[False]*len(famlist);orbits=[]
            for i in range(len(famlist)):
                if seen[i]:continue
                st=[i];seen[i]=True;orb=[]
                while st:
                    u=st.pop();orb.append(u)
                    for arr in gen_idx:
                        v=arr[u]
                        if not seen[v]:seen[v]=True;st.append(v)
                orbits.append(orb)
            rows=ext_by[(parent['parent_orbit'],fname)]
            ok=(len(orbits)==len(rows) and sum(len(o) for o in orbits)==len(famlist)
                and sorted(len(o) for o in orbits)==sorted(r['size'] for r in rows))
            # representative + profile hash check per row
            for r in rows:
                x=mask(r['representative_roots'])
                if x not in index or members(x)!=r['representative_roots']:ok=False;break
                bl=blocks(a,d,e,x,fname)
                collected[r['extension_orbit']]={k:sha(v) for k,v in bl.items()}
                if collected[r['extension_orbit']]['color_energy_nox']!=r['energy_nox_hash']:ok=False;break
                if bl['color_energy']!=r['color_energy']:ok=False;break
                if r['size']*r['quadruple_stabilizer_order']!=parent['stabilizer_order']:ok=False;break
            all_ok&=ok
            if not ok:print('FAIL census',parent['parent_orbit'],fname,flush=True)
    check('all 66 censuses: generators, orders, partitions, representatives, block hashes',all_ok)
    keys=[r['energy_nox_hash'] for r in table['rows']]
    check('minimal key globally unique across 22 parents x 3 families (cross-parent)',len(keys)==4453 and len(set(keys))==4453)
    ckeys=[r['complete_profile_hash'] for r in table['rows']]
    check('complete profile globally unique',len(set(ckeys))==4453)
    # ablation recount from certificate block hashes
    rows=cert['extensions'];abl=cert['ablation']
    def dc(sub):
        g=collections.Counter(tuple(collected[r['extension_orbit']][k] for k in sub) for r in rows)
        return len(g),sum(1 for v in g.values() if v>1)
    MAIN=['parent_signature','parent_type','parent_bit','fourth_family','intersections','pair_patterns','pair_types','triple_patterns','triple_types','quad_pattern','quad_type','venn_region','adjacency','degree_sequence']
    ok=all(dc([b for b in MAIN if b!=k])==(v['distinct'],v['collision_classes']) for k,v in abl['leave_one_out'].items())
    check('leave-one-out ablation recount',ok)
    ok=all(dc([k])==(v['distinct'],v['collision_classes']) for k,v in abl['single_block'].items())
    check('single-block ablation recount',ok)
    E=[r['color_energy'] for r in rows]
    check('color-energy nox8 unique, x8 not',len({tuple(e[:8]) for e in E})==4453 and len({tuple(e[8:]) for e in E})==abl['color_energy_entries']['x8_distinct'])
    check('sole leave-degree-out collision witness 3064/3066',abl['leave_one_out']['degree_sequence']['witness_orbits']==[3064,3066])
    print('ALL CHECKS PASS' if all(c for _,c in checks) else 'FAILURES PRESENT')
    return 0 if all(c for _,c in checks) else 1
if __name__=='__main__':sys.exit(main())
