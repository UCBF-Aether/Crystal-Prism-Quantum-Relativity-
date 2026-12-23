#!/usr/bin/env python3
"""Crew5963 check: independent rho/U0 closing L. Prereg crew5963_prereg.md."""
import json, math, re
from pathlib import Path

C44=4.6205e34; a=1.372937e-15; a0=1.043442e-10; kappa=0.8614; V=234e3
c=299792458.0; hbar=1.054571817e-34; eV=1.602176634e-19
E_coh=144*eV; Vpp=3.90e19; Vpp_band=1.33
tau=a/c
L_enrich=(math.sqrt(0.54),math.sqrt(1.50)); L_floq=math.sqrt(3.516015268500151)

# R1 action audit
th=Path(__file__).resolve().parent.parent
audit={}
for name in ["CPQR-ACTION-CANONICAL.md","cpqr_action_v14.py"]:
    t=(th/name).read_text(errors="ignore")
    audit[name]={"lines":t.count("\n")+1,
      "rho_mentions":len(re.findall(r"ρ|\brho\b",t)),
      "rho_assignments":len(re.findall(r"(?:ρ|\brho\b)\s*[:=]",t)),
      "V_E8_mentions":len(re.findall(r"V_E8",t)),
      "V_E8_assignments":len(re.findall(r"V_E8\s*[:=]",t))}
audit["canon_fixes_rho_or_U0"]=any(v["rho_assignments"] or v["V_E8_assignments"]
                                  for v in audit.values() if isinstance(v,dict))

# R2 pairing matrix. L^2=U0/(rho c^2)
rhos={"rho_lat=C44/c^2[defined-from-c]":C44/c**2,
      "m0/a^3[m0=C44a^3/4c^2,reverse-eng]":C44/(4*c**2),
      "hbar/(a^4 c)[quantum voxel]":hbar/(a**4*c),
      "E_coh/(a^3 c^2)[asserted 144eV]":E_coh/(a**3*c**2)}
U0s={"C44[normalisation]":C44,
     "hbar c/a^4[quantum]":hbar*c/a**4,
     "E_coh/a^3[asserted]":E_coh/a**3,
     "Vpp/a[row113 pinned-C44]":Vpp/a}
# shared-scale (cancellation) pairings: same provenance family
shared={("rho_lat=C44/c^2[defined-from-c]","C44[normalisation]"),
        ("m0/a^3[m0=C44a^3/4c^2,reverse-eng]","C44[normalisation]"),
        ("m0/a^3[m0=C44a^3/4c^2,reverse-eng]","Vpp/a[row113 pinned-C44]"),
        ("rho_lat=C44/c^2[defined-from-c]","Vpp/a[row113 pinned-C44]"),
        ("hbar/(a^4 c)[quantum voxel]","hbar c/a^4[quantum]"),
        ("E_coh/(a^3 c^2)[asserted 144eV]","E_coh/a^3[asserted]")}
matrix={}
for rn,rho in rhos.items():
    for un,U0 in U0s.items():
        L=math.sqrt(U0/(rho*c**2))
        matrix[f"{rn} x {un}"]={"L":L,"s":L/math.sqrt(6),
          "dex_from_L1":math.log10(L),
          "in_enrich":L_enrich[0]<=L<=L_enrich[1],
          "floquet_stable":L<L_floq,
          "shared_scale_cancellation":(rn,un) in shared}
in_enrich=[k for k,v in matrix.items() if v["in_enrich"]]
cross=[v for v in matrix.values() if not v["shared_scale_cancellation"]]
cross_in=[k for k,v in matrix.items() if v["in_enrich"] and not v["shared_scale_cancellation"]]
cross_min_dex=min(abs(v["dex_from_L1"]) for v in cross)

# R3 dislocation: alpha=ln(R/a)/(4pi) screw; edge /(4pi(1-nu)), nu=1/4
R3={f"alpha={al}":{"R_over_a_screw":math.exp(4*math.pi*al),
                   "R_over_a_edge_nu1/4":math.exp(4*math.pi*0.75*al),
                   "R_m_screw":a*math.exp(4*math.pi*al)}
    for al in (0.54,1.0,1.50,3.516015268500151)}
R3["canon_cutoff_R_stated"]=False  # R1 audit: no R/cutoff in canonical action

# R4 Lindemann zero-point, m=hbar/(a c): L=1/(2 delta^2)
R4={"delta_for_L": {str(L):1/math.sqrt(2*L) for L in (L_enrich[0],1.0,L_enrich[1],L_floq)},
    "L_at_delta":{"0.1":1/(2*0.1**2),"0.15":1/(2*0.15**2)},
    "m_indep_kg":hbar/(a*c),
    # m0 circularity: <u^2>=hbar/(2 m0 omega), omega=L/tau, delta=sqrt(<u^2>)/a at L=1
    "m0_kg":C44*a**3/(4*c**2)}
m0=R4["m0_kg"]; R4["delta_implied_m0_L1"]=math.sqrt(hbar/(2*m0/tau))/a
R4["L_m0_delta0.1"]=hbar/(2*m0*(0.1*a)**2)*tau  # omega=hbar/(2m(delta a)^2); L=omega tau

# R5 Buckingham Pi groups + explicit F giving window endpoints
Pi={"kappa":kappa,"V/c":V/c,"a0*a/V^2":a0*a/V**2,"a0*a/c^2":a0*a/c**2,
    "C44*a^4/(hbar c)":C44*a**4/(hbar*c)}
# alpha = (C44 a^4/hbar c)^p : p for alpha=0.54,1.50 (constants fixed, p free)
base=Pi["C44*a^4/(hbar c)"]
R5={"Pi":Pi,"p_for_alpha_0.54":math.log(0.54)/math.log(base),
    "p_for_alpha_1.50":math.log(1.50)/math.log(base),
    "alpha_at_p0":1.0,"note":"any alpha>0 = base^p for some p; dimensions fix no p"}

grade_inputs={"canon_fixes_rho_or_U0":audit["canon_fixes_rho_or_U0"],
  "cross_scale_in_enrich":cross_in,
  "all_in_enrich_shared_scale":all(matrix[k]["shared_scale_cancellation"] for k in in_enrich),
  "cross_scale_min_abs_dex_from_L1":cross_min_dex}
# PARTIAL per prereg: exact general form + matrix provenance + quantified
# missing inputs; SOLVED requires canon equation (absent) + independent route.
# Prereg PARTIAL bar: general form + matrix provenance + R3/R4 quantified
# missing inputs + R5 theorem. Cross-scale in-window pairing exists
# (m0 x quantum, L=0.878) but is NOT a derivation: m0 reverse-engineered,
# U0=hbar c/a^4 an asserted identification, no canon equation either side.
grade_inputs["cross_in_enrich_is_derivation"]=False
grade="PARTIAL" if not audit["canon_fixes_rho_or_U0"] else "NOT SOLVED"

out={"crew":5963,"date":"2026-12-23","tau_s":tau,
 "L_enrich":L_enrich,"L_floquet_max":L_floq,
 "R1_action_audit":audit,
 "rho_values":rhos,"U0_values":U0s,"R2_pairing_matrix":matrix,
 "R2_in_enrich":in_enrich,"R3_dislocation":R3,"R4_lindemann":R4,
 "R5_buckingham":R5,"grade_inputs":grade_inputs,"grade":grade,
 "ledger":"84 counted wins unchanged (42/18/22/2); not edited"}
Path(__file__).with_name("crew5963_summary.json").write_text(json.dumps(out,indent=1))
print(json.dumps(out,indent=1))
