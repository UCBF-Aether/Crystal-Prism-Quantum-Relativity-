#!/usr/bin/env python3
"""Crew 5967 whole-universe thermodynamics -> L / breaking. Prereg first."""
import json, math
c=299792458.0; hbar=1.054571817e-34; kB=1.380649e-23; G=6.67430e-11
a=1.372937e-15; C44=4.6205e34; a0=1.043442e-10
E0=C44*a**3; tau=a/c
H0=67.4e3/3.0856775814913673e22
Llo,Lhi=0.3*math.sqrt(6),0.5*math.sqrt(6)
out={"crew":5967,"E0_J":E0,"E0_MeV":E0/1.602176634e-13,"E0_over_kB_K":E0/kB,
     "tau_s":tau,"H0_per_s":H0,"L_bracket":[Llo,Lhi]}
def L_of_T(T,alpha=1.0): return math.sqrt(6*kB*T/(alpha*E0))
temps={"T_CMB":2.7255,"T_dS_GH":hbar*H0/(2*math.pi*kB),
       "T_Unruh_a0":hbar*a0/(2*math.pi*c*kB)}
out["R1_present"]={}
for n,T in temps.items():
    L=L_of_T(T)
    out["R1_present"][n]={"T_K":T,"kT_over_E0":kB*T/E0,"L_alpha1":L,
        "s_alpha1":L/math.sqrt(6),"dex_below_Llo":math.log10(Llo/L),
        "alpha_needed_for_Llo":6*kB*T/(E0*Llo**2),
        "alpha_needed_for_Lhi":6*kB*T/(E0*Lhi**2)}
# R2 frozen: T_f for bracket at alpha=1; T_f = alpha*E0*L^2/(6kB)
Tf_lo=E0*Llo**2/(6*kB); Tf_hi=E0*Lhi**2/(6*kB)
out["R2_frozen"]={"Tf_K_alpha1":[Tf_lo,Tf_hi],
  "Tf_MeV_alpha1":[kB*Tf_lo/1.602176634e-13,kB*Tf_hi/1.602176634e-13],
  "Tf_over_E0k":[Tf_lo*kB/E0,Tf_hi*kB/E0],
  "degeneracy":"Tf proportional to alpha exactly; any L>0 from choice of Tf/alpha",
  "L_at_Tf_equals_E0k_alpha1":L_of_T(E0/kB)}
# Kibble-Zurek at Tf_lo: radiation H=1.66 sqrt(g*) T^2/Mpl (natural, g*=10.75 stated)
Mpl_GeV=1.2209e19; gstar=10.75
def kz(T_K):
    T_GeV=kB*T_K/1.602176634e-10
    H_GeV=1.66*math.sqrt(gstar)*T_GeV**2/Mpl_GeV
    t_s=hbar/(2*H_GeV*1.602176634e-10)  # t=1/(2H)
    nu,z=0.63,2.0; expo=nu/(1+z*nu)
    return {"T_GeV":T_GeV,"t_s":t_s,"tauQ_over_tau0":t_s/tau,
            "kz_exponent":expo,"xi_f_over_a":(t_s/tau)**expo}
out["R2_KZ"]={"at_Tf_lo":kz(Tf_lo),"at_Tf_hi":kz(Tf_hi)}
# grep for independent T_c fixing on disk
for f in ["/home/hatch/workspace/theory/CPQR-SOLVED.md",
          "/home/hatch/workspace/theory/vortex_mechanics/STATUS.md"]:
    t=open(f,errors="ignore").read().lower()
    out.setdefault("R2_grep",{})[f.split("/")[-1]]={
        k:t.count(k) for k in ["transition temperature","critical temperature","t_c =","tc ="]}
# R3 gradients + 1-bit bias
RH=c/H0
out["R3_gradients"]={"dipole_dT_T":1.23e-3,"anisotropy":1e-5,
  "a_over_RH":a/RH,"s_bracket":[0.3,0.5],
  "dipole_dex_below_slo":math.log10(0.3/1.23e-3),
  "aniso_dex_below_slo":math.log10(0.3/1e-5)}
out["R3_bit_bias"]={}
for p in (0.75,0.9,0.99):
    dF_kT=math.log(p/(1-p))
    out["R3_bit_bias"][str(p)]={"DeltaF_over_kT":dF_kT,
      "epsilon_at_TCMB":dF_kT*kB*2.7255/E0,
      "epsilon_at_Tf_lo":dF_kT*kB*Tf_lo/E0}
# R4 horizon entropy per voxel
lP=math.sqrt(hbar*G/c**3)
def sper(R):
    S_k=4*math.pi*R**2/(4*lP**2); N=4/3*math.pi*R**3/a**3
    return S_k,N,S_k/N
S,N,x=sper(RH); Sd,Nd,xd=sper(RH/math.sqrt(0.685))
out["R4_horizon"]={"R_H_m":RH,"S_hor_over_kB":S,"N_vox":N,"S_per_voxel_kB":x,
  "S_per_voxel_dS_kB":xd,"menu":{"x":x,"sqrt_x":math.sqrt(x),
  "minus_ln_x":-math.log(x),"inv_sqrt_x":1/math.sqrt(x)},
  "menu_in_L_bracket":{k:(Llo<=v<=Lhi) for k,v in
    {"x":x,"sqrt_x":math.sqrt(x),"minus_ln_x":-math.log(x),
     "inv_sqrt_x":1/math.sqrt(x)}.items()}}
print(json.dumps(out,indent=1))
json.dump(out,open("/home/hatch/workspace/theory/vortex_mechanics/crew5967_summary.json","w"),indent=1)
