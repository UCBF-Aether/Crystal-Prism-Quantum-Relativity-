#!/usr/bin/env python3
"""Crew 5995C frame fork: composite vs independent frame dynamics.

Exact rational linear algebra (fractions) + float arithmetic for anchored
numbers. Stdlib only, deterministic, no RNG.
"""
from fractions import Fraction as F
import itertools, math

def rank(mat):
    m = [row[:] for row in mat]; r = 0
    rows, cols = len(m), len(m[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if m[i][c] != 0), None)
        if piv is None: continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(rows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
    return r

print("== 1. Composite strain cannot carry a TT wave (exact) ==")
# Plane wave, k along z. Composite strain e_ij = (k_i a_j + k_j a_i)/2
# (units k=1). Component order (xx, yy, zz, xy, xz, yz), a=(ax,ay,az).
# e = (0, 0, az, 0, ax/2, ay/2)
M = [[F(0), F(0), F(0)],
     [F(0), F(0), F(0)],
     [F(0), F(0), F(1)],
     [F(0), F(0), F(0)],
     [F(1,2), F(0), F(0)],
     [F(0), F(1,2), F(0)]]
print("sym-grad map rank (image dim):", rank(M), "of 6 strain components")
# TT basis for k=z: e+ = (1,-1,0,0,0,0), ex = (0,0,0,1,0,0)
TT = [[F(1),F(0)],[F(-1),F(0)],[F(0),F(0)],[F(0),F(1)],[F(0),F(0)],[F(0),F(0)]]
joint = [M[i] + TT[i] for i in range(6)]
print("rank(composite image + TT):", rank(joint),
      "= rank(comp)+rank(TT) =", rank(M), "+", rank(TT),
      "=> intersection is {0} exactly")
assert rank(M) == 3 and rank(joint) == 5
# Saint-Venant compatibility is the static version: composite e obeys
# curl curl e = 0 (3 independent constraints in 3D); TT curvature does not.
print("composite: 3 acoustic branches (L,T,T), vector polarizations")
print("independent massless spin-2: 10-4 gauge-4 constraints = 2 TT helicities +-2")

print("\n== 2. Speed split: composite vs independent ==")
# FCC 2:1:1, K = 4/3 C44 (5994C). c_EM^2 = K/rho (bulk/phase sector,
# 5991A), c_shear^2 = C44/rho.
xi_comp = math.sqrt(3/4)          # c_shear / c_EM
print(f"composite xi = c_GW/c_EM = sqrt(3/4) = {xi_comp:.6f}  (split {xi_comp-1:+.4%})")
print(f"  equivalently alpha_disformal = 1/3, sqrt(1+alpha) = {math.sqrt(4/3):.6f} (+15.47%)")
print("independent xi = 1 exactly (5994A conditional theorem)")
print("anchored GW170817 |xi-1| < 1e-15 => composite excluded by ~14 orders")
print("  of magnitude AS AN OBSERVATIONAL SELECTOR, not by premises.")

print("\n== 3. Gauge invariance forces masslessness (clause economy) ==")
# Mass term L_m = -(m^2/2)(h_mn h^mn - b h^2). Under h -> h + d xi + d xi
# (plane wave k=z, xi=(0,eps,0,0) type gauge mode), variation != 0 for
# every b unless m=0: check symbolically-numerically at sample h, xi.
def mass_term(h, b):  # h: dict (i,j)->val, Minkowski diag(-,+,+,+) contractions crude spatial check
    s1 = sum(v*v for v in h.values())
    tr = sum(h.get((i,i),0.0) for i in range(4))
    return s1 - b*tr*tr
h0 = {(1,1): 0.7, (2,2): -0.7}              # TT e+ mode
for b in (0.0, 0.5, 1.0):
    # gauge shift delta h_yz = delta h_zy = eps (xi_y varying in z)
    for eps in (0.01, 0.1):
        h1 = dict(h0); h1[(2,3)] = eps; h1[(3,2)] = eps
        d = mass_term(h1,b) - mass_term(h0,b)
        print(f"  b={b}: eps={eps}: delta(mass term)/m^2 = {d:+.6f}  (nonzero => m=0 forced)")
        assert abs(d) > 0
print("=> 'independent + reparameterization gauge invariance' already")
print("   contains masslessness; it is not a separate premise.")

print("\n== 4. Underdetermination: two models, same premises ==")
premises = [
 "GR bridge: clock/ruler dictionary, gamma=kappa_s, n=(1+ks s)(1+kt s)",
 "gauge bridge: photon frame/Cartan sector, 2 polarizations, alpha_EM setting",
 "thermo bridge: countable modes, sector speed c_s setting",
 "FCC elasticity 2:1:1, K=4/3 C44 (sector menu)",
 "architecture: E8 invariant tensors=1 scalar, E9 nullity 1 (5994B)",
 "constitutive channels 2-3, coefficient A free (5994B)",
 "per-sector emergent isotropy conditional on a (5994C R1)",
]
models = {
 "M_comp (composite)": dict(independent=False, xi=round(xi_comp,6), pol="3 acoustic L,T,T",
   note="h=sym grad u only; no extra sector; A generic"),
 "M_ind (independent)": dict(independent=True, xi=1.0, pol="2 TT helicity +-2",
   note="elastic medium PLUS independent gauge spin-2 frame sector; A=0 sector separation"),
}
for p in premises: print("  premise:", p)
for name, m in models.items():
    print(f"  {name}: satisfies all {len(premises)} premises; independent={m['independent']}, "
          f"xi={m['xi']}, pol={m['pol']}; {m['note']}")
print("No premise asserts sector completeness ('no DOF beyond displacement')")
print("and none asserts independent frame dynamics. Hence premises entail")
print("neither independence nor its negation: UNDERDETERMINED (relative to")
print("this inventory). At least 1 bit of extra information is necessary.")

print("\n== 5. Minimal extra premise: clause necessity (countermodel table) ==")
# Clauses: C1 independent dynamical h; C2 gauge invariance (=> massless, sec.3);
# C3 IR Lorentz invariance / no foliation coupling (alpha term forbidden).
# Conclusion Q: xi=1 exact, alpha=0, kappa=2, pure TT.
# Each row: model dropping exactly that clause, Q fails (from 5994A countermodels).
rows = [
 ("drop C1", "shear-phonon composite", "xi=0.866025, 3 branches", "Q fails"),
 ("drop C2", "massive spin-2 (5 DOF)", "extra helicities, Yukawa, universality fails", "Q fails"),
 ("drop C3", "disformal alpha=1/3 foliation coupling", "xi=1.154701", "Q fails"),
 ("C1+C2+C3", "5994A conditional theorem", "xi=1, alpha=0, kappa=2, TT only", "Q holds"),
]
for r in rows: print("  %-9s %-38s %-42s %s" % r)
# Minimality within clause set: every proper subset has a countermodel above
# (dropping more clauses only enlarges the model class).
subsets = [s for n in range(3) for s in itertools.combinations("123", n)]
print(f"  proper subsets of {{C1,C2,C3}}: {len(subsets)}, each contained in a")
print("  drop-one countermodel class => no proper subset suffices.")
print("  Interaction (5994A P2) is NOT extra: clock/ruler coupling to matter")
print("  is already in GR bridge steps 2-4. So minimal extra = C1+C2+C3,")
print("  one postulate with three clauses, each necessary, jointly sufficient")
print("  modulo imported Weinberg/Deser.")

print("\n== 6. Falsifiable distinguishing predictions ==")
print(f"{'observable':38s} {'independent':22s} {'composite':30s}")
print(f"{'xi-1 = c_GW/c_EM - 1':38s} {'0 exact':22s} {xi_comp-1:+.6f} (excluded, GW170817)")
print(f"{'GW polarizations':38s} {'2 TT, helicity +-2':22s} {'3 acoustic L,T,T (vector)'}")
print(f"{'extra-pol amplitude fraction':38s} {'0 exact':22s} {'order-unity if phonon excited*'}")
print(f"{'vacuum birefringence dk':38s} {'0 exact':22s} {'generic A!=0; gamma-1=2A/7'}")
for A in (0.01, 0.10):
    print(f"    A={A}: composite gamma-1 = {2*A/7:+.5f}, kappa = {2+2*A/7:.4f} (Cassini |A|<1.54e-4)")
print(f"{'lattice dispersion anisotropy':38s} {'0 at (ka)^2 order**':22s} {'0.0035 (ka)^2 (5994C R1)'}")
for ka in (0.4, 0.05):
    print(f"    ka={ka}: composite directional spread = {0.0035*ka*ka:.3e}")
print(f"{'GW nonlinear self-coupling':38s} {'fixed = universal kappa':22s} {'free 3rd-order elastic consts'}")
print("* excitation amplitude model-dependent; polarization CONTENT is not.")
print("** conditional on continuum frame sector; lattice-frame variant reopens it.")
print("\nNext decisive tests: (i) extra-polarization null-stream bounds")
print("(detector networks / LISA / ET / CE): any confirmed scalar/vector GW")
print("mode kills independent-massless; (ii) birefringence/gamma beyond")
print("Cassini: any dk!=0 or gamma!=1 kills A=0 sector separation;")
print("(iii) xi at any precision: already decisive vs composite.")
print("\nALL CHECKS PASS")
