import numpy as np, math, itertools
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import Counter
from matplotlib.collections import LineCollection
phi=(1+math.sqrt(5))/2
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
def coxeter_proj(A,h):
    R,simple=roots_from_cartan(A); n=len(simple); color=[-1]*n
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
    pos=Counter((round(x,6),round(y,6)) for x,y in proj)
    uniq=np.array(list(pos.keys())); mult=np.array([pos[tuple(p)] for p in uniq])
    return uniq/np.abs(uniq).max(),mult
# E8 blue projection
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si in (1,-1):
        for sj in (1,-1):
            v=np.zeros(8); v[i]=si; v[j]=sj; roots.append(v)
for signs in itertools.product([0.5,-0.5],repeat=8):
    if sum(1 for s in signs if s<0)%2==0: roots.append(np.array(signs))
R=np.array(roots); d=math.sqrt(2+phi)
P=np.array([[1,0,0,0,phi,0,0,0],[0,1,0,0,0,phi,0,0],[0,0,1,0,0,0,phi,0]])/d
proj=R@P.T
pos=Counter(tuple(np.round(p,6)) for p in proj)
uniq8=np.array(list(pos.keys())); mult8=np.array([pos[tuple(p)] for p in uniq8])
ur=np.linalg.norm(uniq8,axis=1)
outer=uniq8[np.abs(ur-1.3764)<1e-3]; axis=outer[0]/np.linalg.norm(outer[0])
a=np.array([1.,0,0]) if abs(axis[0])<0.9 else np.array([0.,1,0])
e1=np.cross(axis,a); e1/=np.linalg.norm(e1); e2=np.cross(axis,e1)
xy8=np.stack([uniq8@e1,uniq8@e2],axis=1); xy8=xy8/np.abs(xy8).max()
panels=[]
# E0 E1 E2 simple
panels.append(("E0 · nothing",np.zeros((1,2)),np.array([1]),"#5a6b85"))
t=np.linspace(0,2*math.pi,60); panels.append(("E1 · one U(1)",np.stack([np.cos(t),np.sin(t)],axis=1)*0.8,np.ones(60),"#7d8fa8"))
panels.append(("E2 · two U(1)s",np.vstack([np.stack([np.cos(t),np.sin(t)],axis=1)*0.55,np.stack([np.cos(t),np.sin(t)],axis=1)*0.9]),np.ones(120),"#9fb8dd"))
xy,mult=coxeter_proj(cartan(3,[(0,1)]),3)  # A2 part approx for E3 visual: use A2+A1 roots manually below
# E3 = A2 x A1: hexagon + pair
hexp=np.array([[math.cos(k*math.pi/3),math.sin(k*math.pi/3)] for k in range(6)])*0.85
panels.append(("E3 · colour × weak",np.vstack([hexp,[[0,0.45],[0,-0.45]]]),np.ones(8),"#37e0ff"))
for name,A,h,color in [
 ("E4 · φ gear · A4",cartan(4,[(0,1),(1,2),(2,3)]),5,"#4dd0a6"),
 ("E5 · hypercharge · D5",cartan(5,[(0,2),(1,2),(2,3),(3,4)]),8,"#8be04d"),
 ("E6 · THE CROWN",cartan(6,[(0,2),(2,3),(3,4),(4,5),(1,3)]),12,"#ffe600"),
 ("E7 · THE WEAVE",cartan(7,[(0,2),(2,3),(3,4),(4,5),(5,6),(1,3)]),18,"#ff2a2a"),
]:
    xy,mult=coxeter_proj(A,h); panels.append((name,xy,mult,color))
panels.append(("E8 · THE CRYSTAL",xy8,mult8,"#2e8cff"))
fig,axes=plt.subplots(3,3,figsize=(13,15),dpi=200)
fig.patch.set_facecolor('#010208')
for ax,(name,xy,mult,color) in zip(axes.flat,panels):
    ax.set_facecolor('#010208')
    n=len(xy)
    if n>2 and 'U(1)' not in name:
        seg=[(xy[i],xy[k]) for i in range(n) for k in range(i+1,n)]
        ax.add_collection(LineCollection(seg,colors=color,linewidths=0.45,alpha=0.16 if n>100 else 0.30))
    elif n>2:
        pass
    ax.scatter(xy[:,0],xy[:,1],s=90*mult,color=color,alpha=0.25,edgecolors='none')
    ax.scatter(xy[:,0],xy[:,1],s=22*mult,color='#ffffff',edgecolors=color,linewidths=0.9)
    ax.set_title(name,color=color,fontsize=13,weight='bold',family='serif')
    ax.set_xlim(-1.2,1.2); ax.set_ylim(-1.2,1.2); ax.set_aspect('equal'); ax.axis('off')
fig.suptitle('EACH STEP, DRAWN TRUE',color='#ffffff',fontsize=26,weight='bold',family='serif',y=0.98)
fig.text(0.5,0.945,'E0 to E8 · every line a true chord · past E8 the crystal opens and cannot be drawn finite',ha='center',color='#cfe2ff',fontsize=12)
fig.text(0.5,0.02,'Crystal Prism Quantum Relativity — Cory Stephen Brent',ha='center',color='#9fb8dd',fontsize=11)
plt.tight_layout(rect=[0,0.035,1,0.93])
out='/home/hatch/workspace/theory/posters/cpqr-staircase-drawings-2026-12-22.png'
plt.savefig(out,facecolor=fig.get_facecolor()); print(out)
