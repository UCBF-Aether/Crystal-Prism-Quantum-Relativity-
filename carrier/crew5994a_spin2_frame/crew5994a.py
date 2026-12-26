#!/usr/bin/env python3
"""Crew 5994A checks: spin-2 frame mode counting, helicity, cone, kappa.
Stdlib only, deterministic."""
import cmath, math

print("== 1. DOF counting ==")
# symmetric 4x4 metric perturbation h_mn: 10 components
# linearized diffeo gauge h -> h + d xi + d xi : 4 gauge functions
# equations of motion constraints (Bianchi): 4
print(f"h_mn symmetric components: {4*5//2}")
print(f"minus gauge (diffeo xi^mu): 4, minus constraints: 4")
print(f"physical DOF = {10-4-4}  (massless spin-2 helicities +2,-2)")
print(f"massive spin-2 would be 5 DOF (countermodel, see report)")
print(f"photon: A_mu 4 - 1 gauge - 1 constraint = {4-1-1} (helicities +1,-1)")
print(f"elastic displacement u_i: 3 acoustic branches (5993C R2, wrong sector)")

print("\n== 2. TT polarization tensors, propagation along z ==")
# e+ = (xx-yy)/sqrt2, ex = (xy+yx)/sqrt2 as 3x3 spatial tensors
s = 1/math.sqrt(2)
ep = [[s,0,0],[0,-s,0],[0,0,0]]
ex = [[0,s,0],[s,0,0],[0,0,0]]
def inner(A,B): return sum(A[i][j]*B[i][j] for i in range(3) for j in range(3))
def trace(A): return sum(A[i][i] for i in range(3))
print(f"<e+,e+>={inner(ep,ep):.12f} <ex,ex>={inner(ex,ex):.12f} <e+,ex>={inner(ep,ex):.12f}")
print(f"tr e+={trace(ep):.12f} tr ex={trace(ex):.12f}  (traceless)")
print(f"transverse: e_i3 row/col zero: {ep[2]==[0,0,0] and ex[2]==[0,0,0]}")

print("\n== 3. Helicity: rotation about z by theta ==")
# helicity basis e_±2 = (e+ -+ i ex)/sqrt2 ; under R(theta): e -> exp(-+2i theta) e
for deg in (10, 37, 90):
    th = math.radians(deg)
    c, sn = math.cos(th), math.sin(th)
    R = [[c,-sn,0],[sn,c,0],[0,0,1]]
    def rot(A):  # R A R^T
        return [[sum(R[i][k]*A[k][l]*R[j][l] for k in range(3) for l in range(3))
                 for j in range(3)] for i in range(3)]
    rp, rx = rot(ep), rot(ex)
    # coefficients in {e+, ex} basis
    a, b = inner(rp, ep), inner(rp, ex)
    # expect a=cos2th, b=sin2th
    print(f"theta={deg:3d}deg: R e+ = {a:+.6f} e+ {b:+.6f} ex ; "
          f"cos2th={math.cos(2*th):+.6f} sin2th={math.sin(2*th):+.6f} "
          f"-> phase winding 2 = helicity +-2")

print("\n== 4. Single metric => single cone (principal symbol) ==")
# Maxwell and linearized Einstein principal symbols both ~ g^mn k_m k_n.
# Weak field isotropic: ds2=-(1-2s)c2dt2+(1+2 gamma s)dx2, gamma=1 (5990A step7)
# null cone speed coordinate: c_coord = c*sqrt((1-2s)/(1+2 gamma s)) ~ c(1-(1+gamma)s)
for gamma in (0.75, 1.0, 1.5):
    print(f"gamma={gamma}: kappa=1+gamma={1+gamma}, n=1+{1+gamma}s, "
          f"photon and GW share this cone iff same metric")

print("\n== 5. kappa=2 and Sun deflection (anchored constants) ==")
G, Msun, Rsun, c = 6.67430e-11, 1.98847e30, 6.957e8, 299792458.0
for gamma in (0.75, 1.0, 1.5):
    theta = 2*(1+gamma)*G*Msun/(Rsun*c*c)  # radians
    print(f"gamma={gamma}: theta={theta*206264.806:.4f} arcsec")
print("gamma=1 (kappa=2) ~1.75 arcsec (5990A: 1.7496 with its constants); menu excluded")

print("\n== 6. Disformal countermodel (alpha != 0 splits cones) ==")
# 5993C R5: photon metric g + alpha u u ; alpha=1/3 reproduces naive +15.47%
for alpha in (0.0, 1/3, 0.1, -0.2):
    ratio = math.sqrt(1+alpha) if alpha > -1 else float('nan')
    print(f"alpha={alpha:+.4f}: c_EM/c_GW={ratio:.6f} ({(ratio-1)*100:+.2f}%)")
print("GW170817 anchored |c_g/c_EM - 1| ~< 1e-15 => alpha <~ 2e-15 anchored,")
print("alpha=0 derived ONLY if Weinberg/Deser premises hold (see report).")

print("\n== 7. Weinberg soft-factor universality sketch (algebra check) ==")
# Soft graviton factor sum_i kappa_i p_i p_i/(p_i.q); Lorentz invariance of
# S-matrix as q->0 requires sum kappa_i p_i = 0 for arbitrary momenta
# => all kappa_i equal. Check: random momenta, unequal kappa violates.
import random
random.seed(5994)
ps = [(random.uniform(-1,1), random.uniform(-1,1)) for _ in range(4)]
# impose momentum conservation on first components sum=0 by construction
tot = sum(p[0] for p in ps); ps[3] = (ps[3][0]-tot, ps[3][1])
for kappas in ([1,1,1,1],[1,1,1,1.1],[1,2,1,1]):
    sx = sum(k*p[0] for k,p in zip(kappas,ps))
    print(f"kappa_i={kappas}: sum kappa_i p_i^x = {sx:+.6f} "
          f"({'OK universal' if abs(sx)<1e-9 else 'VIOLATES Lorentz inv.'})")
print("\nAll checks done. Conditional theorem only; see REPORT.md gaps.")
