import numpy as np, math, itertools
from collections import Counter
def roots_from_cartan(A):
    L=np.linalg.cholesky(A); simple=[L[i] for i in range(len(A))]
    def reflect(v,r): return v-(2*np.dot(v,r)/np.dot(r,r))*r
    roots={}
    def key(v): return tuple(np.round(v,8))
    for r in simple: roots[key(r)]=r
    ch=True
    while ch:
        ch=False
        for r in list(roots.values()):
            for s in simple:
                w=reflect(r,s)
                if key(w) not in roots: roots[key(w)]=w; ch=True
    return np.array(list(roots.values())), simple
def cartan(n,edges):
    A=np.eye(n)*2
    for i,j in edges: A[i,j]=A[j,i]=-1
    return A
def shells_of(A,h):
    R,simple=roots_from_cartan(A)
    n=len(simple); color=[-1]*n
    M=np.array([[2*np.dot(simple[i],simple[j])/np.dot(simple[j],simple[j]) for j in range(n)] for i in range(n)])
    for s in range(n):
        if color[s]>=0: continue
        color[s]=0; stack=[s]
        while stack:
            u=stack.pop()
            for w in range(n):
                if u!=w and abs(M[u,w])>0.5 and color[w]<0:
                    color[w]=1-color[u]; stack.append(w)
    order=[i for i in range(n) if color[i]==0]+[i for i in range(n) if color[i]==1]
    def rm(r): return np.eye(n)-2*np.outer(r,r)/np.dot(r,r)
    C=np.eye(n)
    for i in order: C=rm(simple[i])@C
    vals,vecs=np.linalg.eig(C)
    j=int(np.argmin([abs(v-np.exp(2j*math.pi/h)) for v in vals]))
    v=vecs[:,j]; u1=v.real/np.linalg.norm(v.real); u2=v.imag/np.linalg.norm(v.imag)
    proj=R@np.stack([u1,u2]).T
    rad=np.linalg.norm(proj,axis=1)
    return len(R), sorted(set(np.round(rad,10)))
systems={
 'E8':(cartan(8,[(0,2),(2,3),(3,4),(4,5),(5,6),(6,7),(1,3)]),30),
 'E7':(cartan(7,[(0,2),(2,3),(3,4),(4,5),(5,6),(1,3)]),18),
 'E6':(cartan(6,[(0,2),(2,3),(3,4),(4,5),(1,3)]),12),
 'D5':(cartan(5,[(0,2),(1,2),(2,3),(3,4)]),8),
 'A4':(cartan(4,[(0,1),(1,2),(2,3)]),5),
 'D4':(cartan(4,[(0,2),(1,2),(2,3)]),6),
 'A2':(cartan(2,[(0,1)]),3),
}
engines={}
for name,(A,h) in systems.items():
    nroots,sr=shells_of(A,h)
    engines[name]=(h,nroots,sr)
    print(name,'h',h,'roots',nroots,'shell radii',[round(x,6) for x in sr])
# candidate values: shell radii, all pairwise ratios, powers -6..6 of ratios>1, counts, h
cands={}
for name,(h,nroots,sr) in engines.items():
    base={}
    for r in sr: base[f'{name} shell r={r:.4f}']=r
    for a,b in itertools.combinations(sr,2):
        base[f'{name} ratio {b:.4f}/{a:.4f}']=b/a
    base[f'{name} h']=float(h); base[f'{name} roots']=float(nroots)
    for label,val in list(base.items()):
        cands[label]=val
        if val>1.01:
            for p in range(2,9):
                cands[f'({label})^{p}']=val**p
                cands[f'({label})^-{p}']=val**-p
print('candidate values generated:',len(cands))
targets={
 'alpha^-1':137.035999084,'alpha':1/137.035999084,'sin2_thetaW':0.23122,
 'mu/e':206.768283,'tau/e':3477.44,'tau/mu':16.817,'mp/me':1836.15267,
 'kappa':0.8614,'beta':0.887,'a_fm':1.3729368493,'sqrt(3/8)':math.sqrt(3/8),
 'k_fallback':2/3,'W':0.5017,'136':136.0,'27':27.0,'V_km_s':234.0,
 'gaslaw_intercept_dex':0.052,'turnon_exp':2/7,'CKN_ratio':12.0,
}
for tname,tval in targets.items():
    hits=[]
    for label,val in cands.items():
        if val<=0: continue
        rel=abs(val-tval)/tval
        if rel<0.002: hits.append((rel,label,val))
    hits.sort()
    print(f'\n{tname} = {tval}: {len(hits)} candidates within 0.2%')
    for rel,label,val in hits[:5]:
        print(f'   {label} = {val:.6f}  ({rel*100:.4f}% off)')
