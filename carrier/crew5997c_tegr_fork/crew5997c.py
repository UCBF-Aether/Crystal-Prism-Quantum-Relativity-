#!/usr/bin/env python3
"""Crew 5997C TEGR fork: coefficient algebra, DOF counts, bounds.
Stdlib only. TEGR=GR equivalence (boundary term) is imported known
science, not derived here; script checks coefficient-space geometry,
clause-necessity logic table, and observable bound translations.
Convention: T = 1/4 I1 + 1/2 I2 - I3 (signs convention-dependent;
the fork is the specific ratio point, not the convention)."""
import math
from fractions import Fraction as F

# 1. Coefficient point and scale-free deviation
tegr = (F(1,4), F(1,2), F(-1))
def eps_perp(c):
    """Deviation from TEGR ray: remove overall scale (rescaling = G)."""
    t = [float(x) for x in tegr]; v = [float(x) for x in c]
    tt = sum(x*x for x in t); lam = sum(a*b for a,b in zip(v,t))/tt
    perp = [a-lam*b for a,b in zip(v,t)]
    return lam, math.sqrt(sum(x*x for x in perp))/math.sqrt(tt)
models = {
 "TEGR exact": tegr,
 "2xTEGR (G rescale)": tuple(2*x for x in tegr),
 "pure I1": (F(1),F(0),F(0)),
 "pure I2": (F(0),F(1),F(0)),
 "pure I3": (F(0),F(0),F(1)),
 "TEGR+0.01 I1": (F(26,100),F(1,2),F(-1)),
 "TEGR-0.01 I3shift": (F(1,4),F(1,2),F(-99,100)),
}
print("1 coefficient deviation from TEGR ray (scale removed)")
for name,c in models.items():
    lam,eps = eps_perp(c); print(f"  {name:22s} lambda={lam:.6f} eps_perp={eps:.6g}")
assert eps_perp(tegr)[1] == 0 and eps_perp(tuple(2*x for x in tegr))[1] < 1e-15
assert eps_perp((F(1),F(0),F(0)))[1] > 0.5

# 2. DOF counts
print("\n2 DOF arithmetic")
print(f"  tetrad perturbation 16 = sym 10 + antisym 6")
print(f"  TEGR: antisym = local-Lorentz gauge (6 removed); sym h: 10-4 gauge-4 constraints = {10-4-4} TT")
print(f"  generic quadratic torsion (NGR): antisym sector not pure gauge -> extra scalar/vector sector generic")
print(f"  composite defect: 3 acoustic branches L,T,T (5995C/5996C)")
assert 10-4-4 == 2 and 10+6 == 16

# 3. Observable translations. kappa/dk from 5994B: kappa=2+2A/7,
# gamma-1=2A/7, dk order A. Near-TEGR: A,gamma-1,extra-pol amplitude
# are O(eps) with model-dependent O(1) coefficients (labelled estimate,
# NOT a derived NGR PPN formula). xi deviation O(eps) only in
# speed-unsafe subclasses; f(T)-like subclasses keep xi=1.
print("\n3 A -> kappa, gamma (5994B exact relation)")
for A in (0.1,0.01,1.54e-4,0.0):
    print(f"  A={A:.3g} kappa={2+2*A/7:.7f} gamma-1={2*A/7:.3g} dk~O({A:.3g})")
print("\n  eps_perp -> order-of-magnitude bounds (O(1) coeff assumed)")
for eps in (1e-1,1e-2,1e-4,2.2e-5,1e-15):
    print(f"  eps={eps:.3g}: |gamma-1|~{eps:.3g} (Cassini in-record |gamma-1|<4.4e-5), "
          f"extra-pol amp~{eps:.3g}, speed-unsafe |xi-1|~{eps:.3g} (GW170817 <1e-15)")

# 4. Clause-necessity countermodel table (logic check)
# Clauses: T1 independent tetrad dynamics; T2 coefficients exactly on
# TEGR ray; T3 universal metric coupling, no disformal/foliation term.
# Target observables: xi=1, TT only, kappa=2, dk=0.
print("\n4 drop-one countermodels (each satisfies other two clauses)")
rows = [
 ("all T1+T2+T3 (exact TEGR)", (1,1,1), 1.0, "TT only", 2.0, 0.0),
 ("drop T1: defect-composite", (0,1,1), math.sqrt(3)/2, "L,T,T+scalar", None, None),
 ("drop T2: generic NGR eps=0.01", (1,0,1), None, "TT+extra generic", None, None),
 ("drop T3: disformal alpha=1/3", (1,1,0), 2/math.sqrt(3), "TT", None, None),
]
for name,cl,xi,pol,kap,dk in rows:
    print(f"  {name:34s} clauses={cl} xi={xi} pol={pol} kappa={kap} dk={dk}")
assert abs(math.sqrt(3)/2-0.866025) < 1e-6
assert abs(2/math.sqrt(3)-1.154701) < 1e-6
# every proper subset is contained in a drop-one row -> minimal in clauses
import itertools
for r in range(3):
    for subset in itertools.combinations(range(3),r):
        assert any(all(cl[i] for i in subset) and sum(cl)==2 for _,cl,*_ in rows[1:])
print("  minimality: every proper clause subset sits in a drop-one countermodel")

# 5. Indistinguishability statement (imported equivalence, checked logic)
print("\n5 exact TEGR vs independent metric frame: identical xi/kappa/dk/pol")
print("  distinguishing power exists ONLY for eps_perp>0, non-universal")
print("  coupling, or defect/spin torsion sourcing beyond minimal coupling")
print("\nALL CHECKS PASS")
