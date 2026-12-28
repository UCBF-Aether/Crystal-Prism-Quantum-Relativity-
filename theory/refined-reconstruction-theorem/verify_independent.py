#!/usr/bin/env python3
"""Independent brute-force verification CE1/CE2 + padding + hybrid criteria.
Roots constructed directly; no shared code with search/theory children."""
import itertools, json, hashlib
def build(x,k,model):
    atoms=[]
    for a,c in enumerate(x): atoms+=[a]*c
    N=len(atoms)
    def col(u,v): return sum((1-(((atoms[u]>>i)&1)^((atoms[v]>>i)&1)))<<i for i in range(k))
    roots=[]
    if model=='A':
        for u in range(N):
            for v in range(N):
                if u!=v:
                    vec=[0]*N; vec[u]=1; vec[v]=-1; roots.append((col(u,v),tuple(vec)))
    else:
        for u in range(N):
            for v in range(u+1,N):
                for su in (1,-1):
                    for sv in (1,-1):
                        vec=[0]*N; vec[u]=su; vec[v]=sv; roots.append((col(u,v),tuple(vec)))
    m=2**k; sizes=[0]*m; B=[[0]*m for _ in range(m)]; E=[0]*m
    for c,_ in roots: sizes[c]+=1
    for c,vec in roots:
        n=[0]*m
        for c2,vec2 in roots:
            if sum(a*b for a,b in zip(vec,vec2))==1: n[c2]+=1
        for j in range(m): B[c][j]+=n[j]; E[c]+=n[j]**2
    margins=[sum(x[a] for a in range(m) if (a>>i)&1) for i in range(k)]
    return sizes,B,E,margins
checks=[]
def chk(name,cond): checks.append((name,bool(cond))); print(('PASS' if cond else 'FAIL'),name)
CE1x=[2,1,0,0,0,0,0,0,1,2,1,2,0,2,1,0]; CE1y=[2,0,0,1,0,0,0,0,1,2,1,2,1,2,0,0]
CE2x=[4,2,2,2,2,2,2,0]; CE2y=[3,3,3,1,3,1,1,1]
for model in 'AD':
    s,B,E,mg=build(CE1x,4,model); s2,B2,E2,mg2=build(CE1y,4,model)
    chk(f'CE1 {model} margins (7,4,3,9) bit order',mg==mg2==[7,4,3,9])
    chk(f'CE1 {model} sizes equal',s==s2); chk(f'CE1 {model} E equal (collision)',E==E2)
    chk(f'CE1 {model} B differs (H separates)',B!=B2)
    s,B,E,mg=build(CE2x,3,model); s2,B2,E2,mg2=build(CE2y,3,model)
    chk(f'CE2 {model} margins (6,6,6)',mg==mg2==[6,6,6])
    chk(f'CE2 {model} sizes+B+E equal (H collision)',s==s2 and B==B2 and E==E2)
# padding t=1
for (x,y,k) in [(CE1x,CE1y,4),(CE2x,CE2y,3)]:
    xp=[c+1 for c in x]; yp=[c+1 for c in y]
    s,B,E,_=build(xp,k,'A'); s2,B2,E2,_=build(yp,k,'A')
    chk(f'padding k={k} E equal',E==E2)
    if k==3: chk('padding k=3 B equal',B==B2)
# Fourier sign check CE2
def xhat(x,chi): return sum(((-1)**bin(chi&a).count('1'))*x[a] for a in range(len(x)))
chk('CE2 xhat111 sign flip',[xhat(CE2x,7),xhat(CE2y,7)]==[4,-4])
chk('CE2 other xhat equal',all(xhat(CE2x,c)==xhat(CE2y,c) for c in range(8) if c!=7))
# abstract sharpness C6 vs 2K3 one-color H
def graphH(adj):
    deg=[sum(r) for r in adj]; return sum(deg),sum(d*d for d in deg)
C6=[[1 if (i-j)%6 in (1,5) else 0 for j in range(6)] for i in range(6)]
K=[[1 if i//3==j//3 and i!=j else 0 for j in range(6)] for i in range(6)]
chk('C6 vs 2K3 same H',graphH(C6)==graphH(K)==(12,24))
cert={'checks':checks,'pass':sum(c for _,c in checks),'total':len(checks)}
cert['sha256']=hashlib.sha256(json.dumps(cert,sort_keys=True).encode()).hexdigest()
open('certificate.json','w').write(json.dumps(cert,indent=1))
print(f"{cert['pass']}/{cert['total']} PASS cert {cert['sha256']}")
raise SystemExit(0 if cert['pass']==cert['total'] else 1)
