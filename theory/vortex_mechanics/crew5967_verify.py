#!/usr/bin/env python3
"""Crew 5967 independent rerun: dex/log route + closed forms, no shared code."""
import json, math
S=json.load(open("/home/hatch/workspace/theory/vortex_mechanics/crew5967_summary.json"))
# dex route: log10 L = 0.5*(log10 6 + log10 kT - log10 E0), E0 from MeV
kB=1.380649e-23; eV_J=1.602176634e-19
E0_J=746.329156742015e6*eV_J
def Ldex(T): return 10**(0.5*(math.log10(6)+math.log10(kB*T)-math.log10(E0_J)))
checks={}
checks["L_CMB"]=abs(Ldex(2.7255)/S["R1_present"]["T_CMB"]["L_alpha1"]-1)
checks["L_dS"]=abs(Ldex(S["R1_present"]["T_dS_GH"]["T_K"])/S["R1_present"]["T_dS_GH"]["L_alpha1"]-1)
# Tf from s directly: s^2=kT/(alpha E0) -> T=s^2 E0/kB
for s,key in [(0.3,0),(0.5,1)]:
    T=s*s*E0_J/kB
    checks[f"Tf_s{s}"]=abs(T/S["R2_frozen"]["Tf_K_alpha1"][key]-1)
# S per voxel closed form: [pi R^2/lP^2]/[4pi R^3/(3a^3)] = 3 a^3/(4 lP^2 R)
c=299792458.0; hbar=1.054571817e-34; G=6.67430e-11; a=1.372937e-15
lP2=hbar*G/c**3; RH=c/S["H0_per_s"]
x=3*a**3/(4*lP2*RH)
checks["S_per_voxel"]=abs(x/S["R4_horizon"]["S_per_voxel_kB"]-1)
# bit bias via odds
checks["bias99"]=abs(math.log(99)/S["R3_bit_bias"]["0.99"]["DeltaF_over_kT"]-1)
# degeneracy numeric: doubling alpha and Tf leaves L invariant
def L(T,al): return math.sqrt(6*kB*T/(al*E0_J))
checks["degeneracy"]=abs(L(2e12,2.0)/L(1e12,1.0)-1)
ok=all(v<1e-9 for v in checks.values())
print(json.dumps({"checks_rel_err":checks,"PASS":ok},indent=1))
assert ok
