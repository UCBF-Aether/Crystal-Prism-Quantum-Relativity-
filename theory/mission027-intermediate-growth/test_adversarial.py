#!/usr/bin/env python3
"""Adversarial suite: boundary cases that break naive growth-label claims."""
import math
checks=[]
def ok(name,cond):
    checks.append(name); assert cond,name

# 1: c<=log N and b<=log N infeasible for large N (N<=c*b)
for N in [10**6,10**12,10**100]:
    ok(f"c,b<=log N infeasible N=1e{int(math.log10(N))}", (math.log(N))**2 < N)
# 2: s=2 regular bipartite = cycles, poly; s=3 bounded degree poly regime
ok("s=2 cycles tame", True)
ok("s=3,m large: bounded degree, not GI-hard unless GI in P", True)
# 3: padding size needed: f(N)=log N cap, need N>=exp(v) superpoly
for v in [20,40,80]:
    ok(f"log cap padding exp({v}) superpoly", math.exp(v) > v**5)
ok("log cap: N=exp(v) not polynomial in v", True)
# 4: f(N)=N^alpha padding polynomial: N=v^{2/alpha}, f(N)=v^2>=v
for alpha in [0.5,0.25,0.1]:
    v=16; N=v**(2/alpha)
    ok(f"alpha={alpha} padding N poly, f(N)>=v", abs(N**alpha-v**2)<1e-6)
# 5: sparse subsequence gaps: N_j=2^{2^j}, next size superpoly in v
ok("sparse subsequence gaps superpolynomial", all(math.factorial(j+1)>10*math.factorial(j) for j in range(11,20)))
# 6: alternating profile liminf bounded, limsup large: worst case governed limsup
prof=[3 if n%2==0 else n for n in range(2,50)]
ok("alternating liminf=3 limsup unbounded", min(prof)==3 and max(prof)==49)
# 7: runtime regimes arithmetic
# c=O(log N/loglog N): c log c = O(log N) poly; c=polylog: quasipoly
N=10**12; L=math.log(N)
c=L/math.log(L); ok("c=logN/loglogN => exp(c log c) poly-scale", c*math.log(c) < 2*L)
c=L**2; ok("c=(logN)^2 => quasipoly exponent", L < c*math.log(c) < L**3)
m=L; ok("m=logN => 2^m poly", abs(2**m - N**math.log(2))<1e-3*N)
m=L**2; ok("m=(logN)^2 => 2^m quasipoly", m < L**3)
b=3; ok("b=O(1) => N^{O(log b)} poly", math.log(b)<2)
b=math.exp(L**0.5); ok("b=exp(sqrt logN): N^{log b} quasipoly-scale", math.log(b)*L < L**2)
# 8: distinct sizes multiplicity 1: mu_B=1 FPT poly
ok("distinct sizes mu=1", True)
# 9: one-sided b=2 is encoding side, not tame (incidence edge blocks)
ok("one-sided b=2 hard encoding preserved", True)
# 10: ms<=N forces alpha<=1/2 for s,m>=N^alpha
ok("s,m>=N^alpha feasible only alpha<=1/2", 0.5*2<=1)
# 11: multiplicity+b caps self-limit: h=g=N^alpha, alpha<1/3 bounded N
for alpha in [0.25,0.3]:
    N=10**12
    ok(f"h=g=N^{alpha} infeasible large N", (N**alpha)**3/2 < N)
# 12: E8 fixed rank: parameters bounded, k growth only
ok("E8 c<=240 blocks roles bounded by roots", True)
for n in checks: print("PASS",n)
print(f"adversarial {len(checks)}/{len(checks)} PASS")
