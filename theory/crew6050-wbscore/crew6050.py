#!/usr/bin/env python3
"""Crew 6050: score named wide-binary samples vs frozen bins 6041/6044/6047.
Stdlib only. Published summary statistics; no catalog reanalysis, no fitting."""
import json, math, os
G=6.67430e-11; MSUN=1.98847e30; AU=1.495978707e11
HERE=os.path.dirname(os.path.abspath(__file__))
VM=os.path.dirname(HERE)
try:
    v1=json.load(open(os.path.join(VM,"crew6041_widebinary/prediction.json")))
except Exception:
    v1=None  # standalone (GitHub) fallback: embedded tables below
# unscreened angle-avg table M=1 (Crew6047)
U=[(5.0,1.06354837),(10.0,1.1197934866666666),(15.0,1.13256903),(30.0,1.1334797589168062)]
# screened M=1 (Crew6041)
if v1:
    SCR={}
    for s in (1000,2000,5000,10000,15000,20000,30000,50000):
        t=v1["table"][f"M1.0_s{s}"]; SCR[s/1000]=(t["B_debye"],t["B_tidal"])
else:  # Crew6041 M1 table embedded verbatim
    SCR={1:(1.0000000046387827,1.0),2:(1.0000001298957426,1.0000000000012252),
         5:(1.0000084457174325,1.0000000841665537),10:(1.0000718352680487,1.0001111219013712),
         15:(1.0002113449154195,1.0047567819905),20:(1.0004906414290833,1.0433049075682828),
         30:(1.0019546394332859,1.1828944548211489),50:(1.0165203693783575,1.230419628110782)}
def interp(table,s):
    if s<=table[0][0]: return table[0][1]
    if s>=table[-1][0]: return table[-1][1]
    for (x0,y0),(x1,y1) in zip(table,table[1:]):
        if x0<=s<=x1:
            f=(math.log(s)-math.log(x0))/(math.log(x1)-math.log(x0)); return y0+f*(y1-y0)
def pred(s):
    return {"unscreened_v3":interp(U,s),
            "debye":interp([(k,v[0]) for k,v in SCR.items()],s),
            "tidal":interp([(k,v[1]) for k,v in SCR.items()],s)}
def s_of_gN(logg): return math.sqrt(G*MSUN/10**logg)/AU/1000
rows=[]
def add(name,s,B,err_lo,err_hi,note):
    p=pred(s); sig=(err_lo+err_hi)/2
    z={k:(B-v)/sig for k,v in p.items()}
    rows.append({"sample":name,"s_kAU_M1":round(s,2),"B_obs":B,"err_lo":err_lo,"err_hi":err_hi,
                 "pred":{k:round(v,4) for k,v in p.items()},
                 "z_vs_pred":{k:round(v,2) for k,v in z.items()},"note":note})
# Chae 2023 main 26,615
add("Chae2023 main n=26615 gN=10^-10.15",s_of_gN(-10.15),1.43,0.06,0.06,"gamma_g=gobs/gpred")
# Yoon Tian Chae 2025 stringent to 50kAU
add("Yoon+2025 gN=10^-10.3",s_of_gN(-10.3),1.26,0.10,0.12,"gamma_g bin")
add("Yoon+2025 gN=10^-11.0",s_of_gN(-11.0),1.61,0.29,0.37,"gamma_g last bin, tens of kAU")
add("Yoon+2025 gN<=10^-10 aggregate",s_of_gN(-10.0),1.32,0.11,0.12,"aggregate, s is bin edge M=1")
# Banik 2024 alpha proxy global
a,alo,ahi=-0.021,0.045,0.065
B=(1+0.20*a)**2; dB=2*(1+0.20*a)*0.20
add("Banik+2024 n=8611 alpha_grav proxy (global 2-30kAU, scored at 10kAU)",10.0,B,dB*alo,dB*ahi,
    "B=(1+0.20 alpha)^2 approx; MOND excluded 16sigma in paper")
out={"crew":6050,"frozen_bins":"6041/6044/6047 kill bars unchanged","rows":rows,
 "cookson2026":{"n":1421,"range":"1-30 kAU <130pc","statement":"Newton up to 1500x more likely than MOND, cleanest sample; no B point published in abstract, none invented"},
 "verdicts":{
  "chae_side":"B>=1.10 at >3sigma in 5-15kAU-equivalent bins: screened branches killed IF Chae systematics (triple calibration f_multi, deprojection) hold; but B overshoots unscreened v3 pred by z~+2 to +5, so v3 amplitude/a0/mu not confirmed either",
  "banik_cookson_side":"B~0.99<=1.03 and Newton preferred 16-19sigma / up to 1500x: unscreened U/A/B killed IF Banik/Cookson triple forward-model systematics hold; screened/Newton survives",
  "tidal_vs_debye":"Yoon last bin B=1.61+-0.33 at 24.4kAU M=1-equiv crosses Debye kill threshold B>=1.10 but only 1.8sigma above Debye pred 1.001 and 1.5sigma above tidal pred 1.111 (interp; 1.183 at 30kAU); no Banik/Cookson separate 30kAU B point, so tidal-vs-Debye unresolved",
  "overall":"PARTIAL scored / NOT SOLVED: named samples kill opposite branches under own systematics; fork unresolved; triple-population modeling is the controlling systematic, not statistics"},
 "ledger":"untouched 84","wallaby":"loss stands"}
json.dump(out,open(os.path.join(HERE,"summary.json"),"w"),indent=1)
for r in rows: print(r)
print(out["verdicts"]["overall"])
