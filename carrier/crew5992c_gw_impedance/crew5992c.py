import math, random
from fractions import Fraction
print("== P-GW sector speeds (GR bridge step5 FCC ratios) ==")
K_over_C44=Fraction(4,3)
ratio=math.sqrt(float(K_over_C44)); print(f"c_EM/c_GW naive sqrt(K/C44)={ratio:.6f} dev {(ratio-1)*100:.2f}%")
print(f"density ratio needed rho_phase/rho_shear = K/C44 = {K_over_C44} exact")
print("\n== mode-counting candidates (thermo bridge step2: 1 bulk + 2 transverse) ==")
for name,val in [("equal density per branch",Fraction(1)),("mass partitioned 1:2 phase:shear-total",Fraction(1,2)),("inverse partition",Fraction(2)),("branch count ratio 2/1 inverted w/ K factor none",Fraction(2,3))]:
    err=(float(val)-4/3)/(4/3)*100; print(f"{name}: {val} err {err:+.1f}% vs 4/3")
print("\n== countermodel family: xi=c_g/c_EM free within bridge premises ==")
for xi in [math.sqrt(3)/2,1.0,1.1,0.5]:
    print(f"xi={xi:.4f}: GR bridge gamma/n unchanged (EM sector), gauge bridge unchanged, thermo c_s setting absorbs; GW170817 anchored bound 1e-15 {'PASS' if abs(xi-1)<1e-15 else 'excluded by observation, not by premises'}")
print("single-cone premise => xi=1 exactly; converse xi=1 + both null => same cone: premise equivalent to conclusion")
print("\n== P-Z impedance / alpha (gauge bridge step8) ==")
alpha=1/137.035999177; RK=25812.80745; Z0=2*alpha*RK
print(f"Z=2*alpha*R_K = {Z0:.4f} ohm (anchored alpha,R_K)")
for Z in [100,376.7303,1000]:
    print(f"Z={Z}: alpha={Z/(2*RK):.6f} alpha^-1={2*RK/Z:.2f}, speed fixed if eps*mu=rho/K held (5991A T6)")
print("field rescaling A->lam A, e->e/lam leaves physics invariant: Z trades against e; Q ratios (gauge step5) fix charge ratios, not e magnitude")
print("\n== 4/3 invariant census (numerology guard) ==")
inv=[1,3,4,11,12,27,35,45,72,81,126,137,192,240]
hits=[(a,b) for a in inv for b in inv if Fraction(a,b)==Fraction(4,3)]
print(f"exact 4/3 pairs {hits} : {len(hits)}/{len(inv)**2} trials")
random.seed(5992); ctrl=[]
for _ in range(200):
    s=[random.randint(1,240) for _ in inv]
    ctrl.append(sum(1 for a in s for b in s if Fraction(a,b)==Fraction(4,3)))
print(f"random controls median hits {sorted(ctrl)[100]}, frac >= architecture {sum(c>=len(hits) for c in ctrl)/200:.3f}")
print("\nVERDICT inputs: P-GW setting proven within premises (conditional single-cone exact); P-Z setting proven (gauge step8 invariance + rescaling)")
