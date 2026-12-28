#!/usr/bin/env python3
"""Mission 017 partition families: CE1/CE2 layers + adversarial search."""
import collections, itertools, json, random
from pathlib import Path
HERE = Path(__file__).resolve().parent

def layers(x, k):
    # atoms: pattern alpha with multiplicity x[alpha]; A-model roots ordered
    # pairs (u,v), u!=v, color bit i = 1 iff alpha_i==beta_i.
    ncol = 1 << k
    # histogram of root (alpha,beta): h[e] over neighbor color-difference e
    # neighbor colors: plus-neighbors (u,q),(q,v); color of (u,q) has
    # difference alpha^gamma, (q,v): gamma^beta. Use M016 formula in
    # difference coordinates: h_d(e)=x[a^e]+x[b^e]-2[e=0]-2[e=d], d=a^b.
    hist = [[] for _ in range(ncol)]   # indexed by color=~d
    B = [[0]*ncol for _ in range(ncol)]
    E = [0]*ncol; sizes=[0]*ncol
    for a in range(ncol):
        for b in range(ncol):
            if x[a]==0 or x[b]==0: continue
            w = x[a]*(x[b]-1) if a==b else x[a]*x[b]
            if w==0: continue
            d = a^b; col = (~d) & (ncol-1)
            h = tuple(x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(ncol))
            # neighbor color = ~e ; reorder h by neighbor color
            hc = [0]*ncol
            for e in range(ncol): hc[(~e)&(ncol-1)] = h[e]
            hc = tuple(hc)
            hist[col].extend([hc]*w)
            sizes[col]+=w
            E[col]+=w*sum(v*v for v in hc)
            for c in range(ncol): B[col][c]+=w*hc[c]
    hist_t = tuple(tuple(sorted(h)) for h in hist)
    # step2: refine root by (color,histogram); distribution of neighbor
    # refined-class counts. Refined class id canonical by sorted sig.
    sigs = {}
    roots = []  # (color, hc, weight)
    for col in range(ncol):
        cnt = collections.Counter(hist[col])
        for hc,w in cnt.items(): roots.append((col,hc,w))
    sig_list = sorted({(c,h) for c,h,w in roots})
    sig_id = {s:i for i,s in enumerate(sig_list)}
    # neighbor refined counts need root-level adjacency: use atom model.
    atoms=[]
    for a in range(ncol): atoms += [a]*x[a]
    N=len(atoms)
    def root_sig(u,v):
        a,b=atoms[u],atoms[v]; d=a^b; col=(~d)&(ncol-1)
        h=tuple(x[a^e]+x[b^e]-2*(e==0)-2*(e==d) for e in range(ncol))
        hc=[0]*ncol
        for e in range(ncol): hc[(~e)&(ncol-1)]=h[e]
        return col,tuple(hc)
    step2=[]
    for u in range(N):
        for v in range(N):
            if u==v: continue
            col,hc=root_sig(u,v)
            cnt=[0]*len(sig_list)
            for q in range(N):
                if q==u or q==v: continue
                # plus neighbors (u,q) and (q,v): check ip=1 always? roots
                # e_u-e_v, e_u-e_q ip=1; e_q-e_v ip=1. yes.
                cnt[sig_id[root_sig(u,q)]]+=1
                cnt[sig_id[root_sig(q,v)]]+=1
            step2.append((col,hc,tuple(cnt)))
    step2_t=tuple(sorted(step2))
    # Fourier / correlations
    def xhat(chi):
        return sum(((-1)**bin(chi&a).count('1'))*x[a] for a in range(ncol))
    xh=[xhat(c) for c in range(ncol)]
    bispec=tuple(xh[c]*xh[p]*xh[c^p] for c in range(ncol) for p in range(ncol))
    trispec=tuple(xh[c]*xh[p]*xh[q]*xh[c^p^q]
                  for c in range(ncol) for p in range(ncol) for q in range(ncol))
    return {'sizes':tuple(sizes),'E':tuple(E),'B':tuple(map(tuple,B)),
            'hist':hist_t,'step2':step2_t,'xhat':tuple(xh),
            'bispec':bispec,'trispec':trispec}

def margins(x,k):
    return tuple(sum(x[a] for a in range(1<<k) if a>>i&1) for i in range(k))

def main():
    out={}
    CE1x=[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0]
    CE1y=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]
    CE2x=[4,2,2,2,2,2,2,0]
    CE2y=[3,3,3,1,3,1,1,1]
    for name,x,y,k in [('CE1',CE1x,CE1y,4),('CE2',CE2x,CE2y,3)]:
        for t in range(3):
            xx=[v+t for v in x]; yy=[v+t for v in y]
            Lx,Ly=layers(xx,k),layers(yy,k)
            rec={ln: Lx[ln]==Ly[ln] for ln in ['sizes','E','B','hist','step2','bispec','trispec']}
            rec['margins']=margins(xx,k); rec['xhat_x']=Lx['xhat']; rec['xhat_y']=Ly['xhat']
            out[f'{name}_pad{t}']=rec
            print(name,'pad',t,rec)
    # adversarial: random tables k=3,4,5; look for same (B,hist) distinct
    # tables with same margins, not translation/flip equivalent.
    rng=random.Random(6087)
    found=[]; trials=0
    for k,N,trials_k in [(3,16,40000),(4,16,40000),(5,20,20000)]:
        seen={}
        for _ in range(trials_k):
            trials+=1
            x=[0]*(1<<k)
            for _ in range(N): x[rng.randrange(1<<k)]+=1
            L=layers(x,k)
            key=(margins(x,k),L['B'],L['hist'])
            if key in seen and seen[key]!=tuple(x):
                # check not translation
                y=seen[key]
                if not any(all(y[a]==x[a^s] for a in range(1<<k)) for s in range(1<<k)):
                    found.append({'k':k,'x':x,'y':list(y)})
                    print('J-collision candidate',k,x,y)
            else:
                seen[key]=tuple(x)
        print('k',k,'done, distinct keys',len(seen))
    out['adversarial']={'trials':trials,'found':found}
    json.dump(out,open(HERE/'partition_results.json','w'),indent=1,default=str)
    print('adversarial trials',trials,'found',len(found))

if __name__=='__main__':
    main()
