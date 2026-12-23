#!/usr/bin/env python3
"""Independent rerun crew5962: lattice-condition roots, numeric Fourier, bisection."""
import json, math
from itertools import product
W=[(0,0,0,1,1,0,0,0),(0,0,0,1,-1,0,0,0),(0,0,0,0,0,1,1,0),(0,0,0,0,0,1,-1,0)]
roots=[]
# E8 lattice: coords all int or all half-int, sum even; norm2=2. Search doubled coords.
for d in product(range(-2,3),repeat=8):
    if sum(x*x for x in d)!=8: continue
    if len({x%2 for x in d})!=1: continue
    if (sum(d)//2)%2!=0: continue
    roots.append(tuple(x/2 for x in d))
assert len(roots)==240, len(roots)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
assert all(dot(a,b)==(2 if a==b else 0) for a in W for b in W)
for w in W:
    assert abs(sum(dot(r,w)**2 for r in roots)/240-0.5)<1e-12
assert abs(sum(dot(r,W[0])*dot(r,W[1]) for r in roots))<1e-12
# numeric square-wave Fourier: Y(t)=Ybar+(dY/2)g(t), g=sign(sin), zero harmonic + 1st amp
N=200000; dY=1.3; Ybar=0.7; s0=s1=c1=0.0
for k in range(N):
    th=2*math.pi*(k+0.5)/N; g=1 if math.sin(th)>0 else -1
    y=Ybar+dY/2*g; s0+=y/N; s1+=y*math.sin(th)*2/N; c1+=y*math.cos(th)*2/N
assert abs(s0-Ybar)<1e-9 and abs(math.hypot(s1,c1)-2*dY/math.pi)<1e-4
# sin2 / alpha closed forms recomputed float
for r,exp in [(1,3/8),(0.5,6/13),(0.25,12/23)]:
    assert abs(3/(5+3*r)-exp)<1e-15
assert abs(137.03608245*(3/8)/(6/13)-111.341816990625)<1e-9
# duty tolerance by bisection: alpha_inv(p)/baseline>=0.99, p minority in [0,.5]
f=lambda p:(3/8)/(3/(5+3*(1-2*p*(1-p))))
lo,hi=0.0,0.5
for _ in range(80):
    mid=(lo+hi)/2
    if f(mid)>=0.99: lo=mid
    else: hi=mid
assert abs(lo-0.013516016022452504)<1e-9, lo
print(json.dumps(dict(verify="PASS",roots=240,zero_harmonic=s0,
  first_harmonic_amp=math.hypot(s1,c1),expected=2*dY/math.pi,
  duty_tol_bisection=lo,sin2_pair=6/13,sin2_all4=12/23)))
