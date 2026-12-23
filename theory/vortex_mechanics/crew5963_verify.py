#!/usr/bin/env python3
"""Crew5963 independent rerun: per-voxel energies, Decimal Pi, inversions."""
import json, math
from decimal import Decimal, getcontext
from pathlib import Path
getcontext().prec=40
C44,a,c,hbar=4.6205e34,1.372937e-15,299792458.0,1.054571817e-34
eV=1.602176634e-19; E_coh=144*eV; Vpp=3.90e19
summ=json.loads(Path(__file__).with_name("crew5963_summary.json").read_text())
ok=[]
def chk(name,x,y,tol=1e-12):
    good=abs(x-y)<=tol*max(1,abs(y)); ok.append(good)
    print(name,x,y,good)
# L^2 = E_U/(m_rho c^2), E_U=U0 a^3, m_rho=rho a^3 (alternate route)
masses=[C44*a**3/c**2, C44*a**3/(4*c**2), hbar/(a*c), E_coh/c**2]
energies=[C44*a**3, hbar*c/a, E_coh, Vpp*a**2]
vals=list(summ["R2_pairing_matrix"].values()); i=0
for m in masses:
    for E in energies:
        chk(f"matrix[{i}]",math.sqrt(E/(m*c**2)),vals[i]["L"]); i+=1
# exact identities: quantum x quantum and E_coh x E_coh give L=1 exactly
chk("quantum_identity",math.sqrt((hbar*c/a)/((hbar/(a*c))*c**2)),1.0)
chk("ecoh_identity",math.sqrt(E_coh/((E_coh/c**2)*c**2)),1.0)
# cross pairing closed form L=2/sqrt(C44 a^4/(hbar c))
chk("cross_m0_quantum_closed",2/math.sqrt(C44*a**4/(hbar*c)),
    summ["R2_pairing_matrix"]["m0/a^3[m0=C44a^3/4c^2,reverse-eng] x hbar c/a^4[quantum]"]["L"])
# R3 inversion: alpha from R/a
for al in (0.54,1.0,1.50):
    R=summ["R3_dislocation"][f"alpha={al}"]["R_over_a_screw"]
    chk(f"R3_inv_{al}",math.log(R)/(4*math.pi),al)
# R4 inversion: delta=1/sqrt(2L) <=> L=1/(2 delta^2); m0 delta via omega
d=summ["R4_lindemann"]["delta_for_L"]["1.0"]
chk("R4_inv",1/(2*d*d),1.0)
m0=C44*a**3/(4*c**2); tau=a/c
chk("R4_m0_delta",math.sqrt(hbar*tau/(2*m0))/a,
    summ["R4_lindemann"]["delta_implied_m0_L1"])
# R5 Decimal Pi base + p inversion
base=Decimal("4.6205e34")*Decimal("1.372937e-15")**4/(Decimal("1.054571817e-34")*Decimal(299792458))
chk("Pi_base_decimal",float(base),summ["R5_buckingham"]["Pi"]["C44*a^4/(hbar c)"],1e-12)
chk("p_inv_0.54",float(base)**summ["R5_buckingham"]["p_for_alpha_0.54"],0.54,1e-9)
chk("p_inv_1.50",float(base)**summ["R5_buckingham"]["p_for_alpha_1.50"],1.50,1e-9)
print("ALL PASS" if all(ok) else "FAIL", f"{sum(ok)}/{len(ok)}")
assert all(ok)
