#!/usr/bin/env python3
"""Crew 5996B defect dynamics E8/FCC. Stdlib only, exact counts."""
import itertools, math
from fractions import Fraction
from collections import Counter

print("==1 FCC Burgers vectors (conventional cubic a=1)==")
# perfect b=a/2<110>
perfect=set()
for perm in set(itertools.permutations([1,1,0])):
    for s in itertools.product([1,-1],repeat=3):
        v=tuple(Fraction(s[i]*perm[i],2) for i in range(3))
        perfect.add(v)
print("perfect a/2<110> vectors",len(perfect),"axes",len(perfect)//2,
      "|b|^2/a^2",float(sum(x*x for x in next(iter(perfect)))))
# Shockley partials a/6<112>
partial=set()
for perm in set(itertools.permutations([1,1,2])):
    for s in itertools.product([1,-1],repeat=3):
        partial.add(tuple(Fraction(s[i]*perm[i],6) for i in range(3)))
print("Shockley a/6<112> vectors",len(partial),"axes",len(partial)//2,
      "|b|^2/a^2",float(sum(x*x for x in next(iter(partial)))),
      "Frank ratio partial/perfect b^2", (6/36)/(1/2))
# dissociation check: find perfect = p1+p2
cnt=0
for b in perfect:
    for p in partial:
        q=tuple(b[i]-p[i] for i in range(3))
        if q in partial: cnt+=1
print("ordered dissociations b=p1+p2 count",cnt,"per perfect",cnt/len(perfect))
# slip systems {111}<110>: 4 planes x 3 dirs
planes=[v for v in itertools.product([1,-1],repeat=3)]
planes=[p for p in planes if p[0]==1]  # 4 axes
systems=0
for n in planes:
    dirs=[b for b in perfect if sum(n[i]*b[i] for i in range(3))==0]
    systems+=len(dirs)//2
    print(" plane",n,"in-plane perfect axes",len(dirs)//2)
print("FCC slip systems {111}<110>",systems)

print("\n==2 E8 roots as 8D Burgers vectors==")
roots=[]
for i,j in itertools.combinations(range(8),2):
    for si,sj in itertools.product([1,-1],repeat=2):
        v=[0]*8; v[i]=si; v[j]=sj; roots.append(tuple(v))
for signs in itertools.product([1,-1],repeat=8):
    if sum(1 for s in signs if s<0)%2==0:
        roots.append(tuple(s/2 for s in signs))
print("E8 roots",len(roots),"all |b|^2=2",all(abs(sum(x*x for x in r)-2)<1e-12 for r in roots))
# projection onto first 3 coords: distinct Burgers shadows + magnitudes
proj=Counter(tuple(r[:3]) for r in roots)
mags=Counter(round(sum(x*x for x in r[:3]),6) for r in roots)
print("distinct 3D coordinate projections",len(proj),"|b_proj|^2 distribution",dict(sorted(mags.items())))
print("zero 3D projection (pure internal Burgers)",proj[(0,0,0)])
# Frank energy all equal in 8D; projected energies split
print("projected Frank b^2 values",sorted(mags))

print("\n==3 Incompatibility: defects escape Saint-Venant (exact discrete)==")
# 2D lattice, displacement with a dislocation-like branch: u_x = (b/2pi) atan2
# discrete curl of grad u around plaquette enclosing core = b; away = 0
import cmath
def plaquette_flux(cx,cy,b=1.0):
    # sum of wrapped phase differences of theta=atan2 around unit plaquette corners
    pts=[(cx,cy),(cx+1,cy),(cx+1,cy+1),(cx,cy+1)]
    angs=[math.atan2(y-0.5,x-0.5) for x,y in pts]  # core at (.5,.5)
    tot=0.0
    for i in range(4):
        d=angs[(i+1)%4]-angs[i]
        d=(d+math.pi)%(2*math.pi)-math.pi
        tot+=d
    return b*tot/(2*math.pi)
print("flux plaquette enclosing core (units b)",round(plaquette_flux(0,0),12))
print("flux plaquette away from core",round(plaquette_flux(5,5),12))
print("=> curl(grad u) != 0 only at core: incompatible strain = defect density,")
print("   Riemann-like DOF independent of smooth u. C1 kinematic escape REAL.")

print("\n==4 Defect density needed for curvature (Nye alpha ~ b * rho_line)==")
# curvature scale kappa [1/m^2] ~ alpha / L? Use alpha ~ sqrt(kappa) order, rho=alpha/b
for name,kappa in [("Earth surface tidal R~1e-23 /m2",1e-23),
                   ("GW h=1e-21 f=100Hz R~h(2pif/c)^2",1e-21*(2*math.pi*100/3e8)**2),
                   ("Sun limb s gradient scale",2*1.477e3/(6.96e8)**2)]:
    alpha=math.sqrt(kappa)
    for a in [1e-26,1e-35]:
        b=a/math.sqrt(2)
        print(f"{name}: kappa={kappa:.3e} alpha~{alpha:.3e}/m a={a:.0e} rho_line=alpha/b={alpha/b:.3e} /m2 spacing={1/math.sqrt(alpha/b):.3e} m")
print("rho is a free density: no premise fixes equilibrium defect density;")
print("thermal rho ~ exp(-E_core/kT)/a^2 -> T-dependent setting, T=0 vacuum rho->0 countermodel.")

print("\n==5 Kinetic term: dislocation line tension wave speed==")
# T_line ~ (mu b^2/4pi) ln(R/r0); mass/length m ~ rho_m b^2 *c_factor; v=sqrt(T/m) ~ c_T * sqrt(ln/..)
# FCC menu C11:C12:C44=2:1:1 (5994 record), c_T^2=C44/rho, c_bulk^2=K/rho, K=(C11+2C12)/3=4/3 C44
C44=1.0; K=4/3
print("c_T/c_bulk = sqrt(C44/K) =",math.sqrt(C44/K)," xi-1 =",math.sqrt(C44/K)-1)
for ln in [1,5,10,20]:
    print(f" ln(R/r0)={ln}: v_line/c_T ~ sqrt(ln/(4pi)*4pi?) order-unity factor sqrt(ln)={math.sqrt(ln):.3f} (model-dependent prefactor)")
print("Defect waves are elastic waves: speed set by shear sector, NOT frame cone,")
print("unless line tension/mass ratio tuned: ln factor is density/core setting.")
print("GW170817 |xi-1|<1e-15 vs natural defect xi-1=-0.134: excluded as GW carrier,")
print("same -13.4% as composite branch (5995C). Defects do not fix cone.")

print("\n==6 Gauge emergence counting (Kleinert/Kalb-Ramond)==")
print("plastic distortion beta^p_ij: 9 components")
print("incompatibility eta = curl curl e_sym: symmetric 6, Bianchi div eta=0: 3 constraints -> 3 indep")
print("Nye alpha_ij = curl beta^p: 9, div alpha=0: 3 constraints -> 6 indep (dislocation density)")
print("gauge: beta^p -> beta^p + grad xi (3 functions) leaves alpha invariant: emergent gauge redundancy REAL")
print("dual field: Kalb-Ramond 2-form B_mn in 4D: DOF = C(2,2)=1 (massless) -- scalar, not spin-2 TT(2)")
print("massless spin-2 h: 10-4 gauge-4 constraints = 2 DOF")
print("=> defect gauge emergence gives 1 DOF dual scalar / vector-like elasticity gauge,")
print("   NOT diffeomorphism gauge of h. Einstein form needs extra identification (Kleinert")
print("   world-crystal: torsion=dislocations, curvature=disclinations -- disclinations, not")
print("   dislocations, carry Riemann; FCC disclination Frank vectors <111> rotations).")
# disclination count
frank=set()
for s in itertools.product([1,-1],repeat=3): frank.add(s)
print("FCC <111> Frank axes",len(frank)//2,"vectors",len(frank),"(disclination rotation axes)")

print("\n==7 Countermodel table (all satisfy bridges+FCC+E8 counts)==")
rows=[
 ("defect-free crystal","rho=0","composite xi=0.866, Riemann=0"),
 ("pinned defects","rho>0 static","curvature frozen, no propagating h, mass gap"),
 ("mobile dislocations","line waves","xi~0.866 shear cone, extra vector modes"),
 ("partial dissociation","stacking faults","extra scalar fault DOF, dk!=0 generic"),
 ("disclination gas","Frank defects","curvature DOF but rotation gauge, energy ~K Omega^2 R^2 diverges w/ size"),
 ("tuned line tension","ln factor tuned","xi=1 by setting, not derived"),
]
for r in rows: print(" ",r)
print("\nGrade input: C1 kinematic independence via incompatibility REAL;")
print("C2 diffeo gauge NOT emergent (KR scalar instead); C3 cone NOT fixed (shear).")
print("P-frame-dyn clauses derived: 0 of 3 fully; C1 weakened form only.")
