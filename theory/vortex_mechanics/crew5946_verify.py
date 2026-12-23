#!/usr/bin/env python3
"""Crew 5946 independent verify: direct formulas, seed 777."""
import math, random, statistics
C44=4.6205e34; c=299792458.0; hbar=1.054571817e-34; MeV=1.602176634e-13
a=math.sqrt(math.pi)*1e-15
# symbolic cancellation: omega=sqrt(C44*a/((C44/c^2)*a^3))=c/a for any C44
for C in (1e30, C44, 1e38):
    om=math.sqrt(C*a/((C/c**2)*a**3)); assert abs(om*a/c-1)<1e-12
print("C44 cancellation exact for C44 in 1e30..1e38: omega=c/a")
print("E_MeV", hbar*c/a/MeV, "E/mu", hbar*c/a/MeV/105.658)
print("k_cell", C44*a, "rho", C44/c**2)
print("mu/e k-ratios r,r^2,r^3", 206.768, 206.768**2, 206.768**3)
print("tau/e k-ratios r,r^2,r^3", 3477.44, 3477.44**2, 3477.44**3)
print("1/alpha_a", C44*a**4/(hbar*c), "alpha_b=alpha_a/2 check",
      (math.sqrt(hbar/(2*(C44/c**2)*a**3*(c/a)))/a)**2,
      hbar*c/(2*C44*a**4))
rng=random.Random(777); vals=[]
for _ in range(4000):
    g=[rng.gauss(0,1) for _ in range(8)]; n=math.sqrt(sum(x*x for x in g))
    vals.append(0.5*sum((x/n)**2 for x in g))
print("S7 Hooke std seed777", statistics.pstdev(vals))
print("x_zp/a", math.sqrt(hbar/(2*(C44/c**2)*a**3*(c/a)))/a)
print("verify OK, verdict NOT SOLVED stands")
