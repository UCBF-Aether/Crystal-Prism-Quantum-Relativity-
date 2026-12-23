#!/usr/bin/env python3
"""Independent rerun: alternate algebra, matrix-product Floquet trace."""
import json, math
a=1.372937e-15; c=299792458.0; C44=4.6205e34; hbar=1.054571817e-34
S=json.load(open("crew5960_summary.json")); ok=[]
def chk(name,x,y,tol=1e-9):
    good=abs(x-y)<=tol*max(1,abs(y)); ok.append(good); print(name,x,y,good)
# alpha windows directly from s: alpha=(s sqrt6)^2=6 s^2
chk("alpha_bracket_lo",6*0.09,S["T1_alpha_windows"]["enrich_bracket_alpha"][0])
chk("alpha_bracket_hi",6*0.25,S["T1_alpha_windows"]["enrich_bracket_alpha"][1])
chk("alpha_floquet",1.8751040687119611**2,S["T1_alpha_windows"]["floquet_alpha_max"])
# Floquet trace via explicit 2x2 monodromy product (interval -q then +q)
def trace(L):
    # M1 q''=-q: [[cos,-sin? sign conv]] use standard [[cosL,sinL],[-sinL,cosL]]
    # M2 q''=+q: [[coshL,sinhL],[sinhL,coshL]]; trace(M2 M1)=2 coshL cosL
    M1=[[math.cos(L),math.sin(L)],[-math.sin(L),math.cos(L)]]
    M2=[[math.cosh(L),math.sinh(L)],[math.sinh(L),math.cosh(L)]]
    return sum(M2[i][k]*M1[k][i] for i in range(2) for k in range(2))
for L in [1.0,math.sqrt(2),math.sqrt(3),2.0,math.pi]:
    chk(f"trace_L{L:.4f}",trace(L),2*math.cosh(L)*math.cos(L),1e-12)
    print(" stable",L,abs(trace(L))<=2)
# omega_E simplified: sqrt(V''/m0)*a/c, m0=C44 a^3/4c^2 -> 2 sqrt(V''/(C44 a))
for name,Vpp in [("Vpp_lo",2.771e19),("Vpp_mid",3.90e19),("Vpp_hi",4.934e19)]:
    chk(name+"_L_E",2*math.sqrt(Vpp/(C44*a)),S["T3"][name]["L_E"],1e-12)
chk("L_E0",C44*a**4/(hbar*c),S["T3"]["L_E0_quantum"],1e-12)
chk("s_L1",1/math.sqrt(6),S["T4_sensitivity"]["1.0"]["s"],1e-12)
print("ALL PASS" if all(ok) else "FAIL",sum(ok),"/",len(ok))
