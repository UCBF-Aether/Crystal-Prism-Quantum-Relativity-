from fractions import Fraction
checks=[]
def check(name, lhs, rhs):
    ok=lhs==rhs; checks.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name}: {lhs} == {rhs}")
# E8 adjoint / Cartan
check("E8 adjoint = roots+Cartan",240+8,248)
# E8 -> E6 x SU3 branching dimensions
check("248=(78,1)+(1,8)+(27,3)+(27bar,3bar)",78*1+1*8+27*3+27*3,248)
# E6 -> SO10 x U1 : 78 and 27
check("78=45+1+16+16bar",45+1+16+16,78)
check("27=16+10+1",16+10+1,27)
# E7 check from prior crew (context)
check("56=27+27bar+1+1",27+27+1+1,56)
# SO10 16 -> SM one generation (dims, hypercharge Y, Q=T3+Y examples)
gen=[("(3,2)",6,Fraction(1,6)),("(3bar,1) u^c",3,Fraction(-2,3)),("(3bar,1) d^c",3,Fraction(1,3)),("(1,2)",2,Fraction(-1,2)),("(1,1) e^c",1,Fraction(1)),("(1,1) nu^c",1,Fraction(0))]
check("16 dimension",sum(d for _,d,_ in gen),16)
# anomaly-style hypercharge traces over 16 (exact rational): sum Y, sum Y^3 weighted by dim
check("Tr Y over 16",sum(d*y for _,d,y in gen),Fraction(0))
check("Tr Y^3 over 16",sum(d*y**3 for _,d,y in gen),Fraction(0))
# electric charges Q=T3+Y for doublet members
check("Q(u)=1/2+1/6",Fraction(1,2)+Fraction(1,6),Fraction(2,3))
check("Q(d)=-1/2+1/6",Fraction(-1,2)+Fraction(1,6),Fraction(-1,3))
check("Q(nu)=1/2-1/2",Fraction(1,2)-Fraction(1,2),Fraction(0))
check("Q(e)=-1/2-1/2",Fraction(-1,2)-Fraction(1,2),Fraction(-1))
# SM gauge generators
check("SM gauge dim 8+3+1",8+3+1,12)
# photon: unbroken U(1)_em generator count; polarization 4-2
check("photon polarizations 4-2",4-2,2)
# alpha is NOT output: demonstrate one-parameter family - same branching, any alpha>0
for ainv in [137.035999084, 100.0, 200.0]:
    print(f"branching unchanged for alpha^-1={ainv}: alpha={1/ainv:.8f} (setting, not derived)")
print("ALL PASS" if all(checks) else "FAILURES PRESENT")
raise SystemExit(0 if all(checks) else 1)
