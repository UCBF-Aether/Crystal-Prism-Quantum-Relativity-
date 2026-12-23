#!/usr/bin/env python3
"""Crew 5960: derive L=omega0*tau from voxel/supersolid constants. See prereg."""
import json, math
a=1.372937e-15; c=299792458.0; C44=4.6205e34; a0=1.043442e-10
V=234e3; kappa=0.8614; hbar=1.054571817e-34
tau=a/c; Lstar=1.8751040687119611  # 5957 exact Floquet boundary, given
def s_of(L): return L/math.sqrt(6)
def stable(L): return abs(math.cosh(L)*math.cos(L))<=1.0
out={"crew":5960,"date":"2026-12-23","tau_s":tau,"c_over_a":c/a,
     "hbar_c_over_a_MeV":hbar*c/a/1.602176634e-13}
# T1 alpha windows: L=sqrt(alpha)
out["T1_alpha_windows"]={
 "floquet_alpha_max":Lstar**2,
 "enrich_safe_s_le_0.5_alpha_max":(0.5*math.sqrt(6))**2,
 "enrich_bracket_alpha":[ (0.3*math.sqrt(6))**2,(0.5*math.sqrt(6))**2 ],
 "L_bracket":[0.3*math.sqrt(6),0.5*math.sqrt(6)]}
# T2 candidates
cand={"alpha1_shear_L1":1.0,"sqrt2_longitudinal":math.sqrt(2),
 "sqrt3_longitudinal":math.sqrt(3),"zone_edge_2":2.0,"k_pi_over_a":math.pi,
 "kappa":kappa,"sqrt_kappa":math.sqrt(kappa),"inv_kappa":1/kappa,
 "V_over_c":V/c,"a0_tau_over_V":a0*tau/V,"sqrt_a0_over_a_tau":math.sqrt(a0/a)*tau}
out["T2_candidates"]={k:{"L":L,"s":s_of(L),"floquet_stable":stable(L),
 "s_le_0.5":s_of(L)<=0.5} for k,L in cand.items()}
# T3 voxel oscillator + E0
m0=C44*a**3/(4*c**2); rho=C44/c**2
out["T3"]={"rho_lat":rho,"m0_kg":m0,"sqrt_C44_over_rho_over_c":math.sqrt(C44/rho)/c,
 "E0_MeV":C44*a**3/1.602176634e-13,
 "L_E0_quantum":C44*a**3/(hbar*c/a)}
for name,Vpp in [("Vpp_lo",2.771e19),("Vpp_mid",3.90e19),("Vpp_hi",4.934e19)]:
    w=math.sqrt(Vpp/m0); out["T3"][name]={"omega_E":w,"L_E":w*tau,"s":s_of(w*tau),
        "floquet_stable":stable(w*tau)}
# T4 sensitivity
out["T4_sensitivity"]={str(L):{"s":s_of(L),"A_eff":L*L/24,"ratio_shift":L*L/48,
 "stable":stable(L)} for L in [0.7348469228349533,1.0,1.224744871391589,
 math.sqrt(2),math.sqrt(3),Lstar]}
out["T4_waveform_s_at_L1"]={"square":1/math.sqrt(6),"sinusoid":1/math.pi,
 "triangular":0.2581988897471611}  # triangular as given 5957
out["grade_inputs"]={"canon_equation_fixes_alpha":False,
 "L1_conditional_inside_window":stable(1.0) and s_of(1.0)<=0.5,
 "identity_rho_defined_from_c":True}
out["grade"]="PARTIAL"
print(json.dumps(out,indent=1))
with open("crew5960_summary.json","w") as f: json.dump(out,f,indent=1)
