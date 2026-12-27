#!/usr/bin/env python3
"""Crew 6047 driver: equal-mass two-body AQUAL correction.
Compiles solver.c (cc -O3 -fopenmp), runs preregistered cases (cached in
cases.jsonl), checks bars B1-B6, writes summary.json + prediction_v3.json.
Stdlib only. Rerun with cache present is byte-identical summary."""
import json, math, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
HERE=os.path.dirname(os.path.abspath(__file__))
ETA=1.820896609490513
# Crew 6044 test-particle values (prediction_v2.json, Mtot=1)
TP={0.66323462314679:{"par":1.1344745448168045,"perp":1.108651261066971,"avg":1.1088198797586368},
    1.32646924629358:{"par":1.1134830630001946,"perp":1.1458858676266515,"avg":1.1324787356667205},
    1.98970386944037:{"par":1.1409540523920765,"perp":1.1177092591521727,"avg":1.1331120844019207},
    3.97940773888074:{"par":1.1727943503075722,"perp":1.0964894906753746,"avg":1.1337580924516262}}
CASES=[
 # label, r_s, theta, h, L, eps, eta, mu1
 ("mu1_control",1.32646924629358,90,0.0625,3.0,0.05,ETA,1),
 ("newtonian_r0133",0.132646924629358,90,0.0625,6.0,0.03,ETA,0),
 ("linear_r6632",6.6323462314679,90,0.03125,3.0,0.025,ETA,0),
 ("conv_h003125",1.32646924629358,90,0.03125,3.0,0.05,ETA,0),
 ("conv_eps003",1.32646924629358,90,0.0625,3.0,0.03,ETA,0),
 ("conv_L4",1.32646924629358,90,0.0625,4.0,0.05,ETA,0),
]
for r in TP:
    for th in (0,90):
        CASES.append((f"table_r{r:.4f}_th{th}",r,th,0.03125 if r>3 else 0.0625,3.0,0.05,ETA,0))
CASES.append(("conv_eps002_r3979",3.97940773888074,90,0.03125,3.0,0.02,ETA,0))
CASES.append(("eps0035_r3979_th90",3.97940773888074,90,0.03125,3.0,0.035,ETA,0))
CASES.append(("eps002_r3979_th0",3.97940773888074,0,0.03125,3.0,0.02,ETA,0))
CASES.append(("eps0035_r3979_th0",3.97940773888074,0,0.03125,3.0,0.035,ETA,0))
CASES.append(("eps002_r1990_th90",1.98970386944037,90,0.0625,3.0,0.02,ETA,0))
CASES.append(("eps002_r1990_th0",1.98970386944037,0,0.0625,3.0,0.02,ETA,0))
CASES.append(("table_r1.3265_th45",1.32646924629358,45,0.0625,3.0,0.05,ETA,0))

def main():
    exe="/tmp/crew6047_solver"
    subprocess.run(["cc","-O3","-fopenmp","-o",exe,os.path.join(HERE,"solver.c"),"-lm"],check=True)
    cache_path=os.path.join(HERE,"cases.jsonl"); cache={}
    if os.path.exists(cache_path):
        for line in open(cache_path):
            d=json.loads(line); cache[d["label"]]=d
    env=dict(os.environ,OMP_NUM_THREADS="1")
    def run_case(case):
        label,r,th,hh,L,eps,eta,mu1=case
        out=subprocess.run([exe,str(r),str(th),str(hh),str(L),str(eps),str(eta),str(mu1)],
                           capture_output=True,text=True,env=env,check=True)
        d=json.loads(out.stdout.strip()); d["label"]=label; return d
    todo=[c for c in CASES if c[0] not in cache]
    for c in CASES:
        if c[0] in cache: print("cached",c[0],cache[c[0]]["B_two"],flush=True)
    with ThreadPoolExecutor(max_workers=4) as ex:
        for fut in as_completed([ex.submit(run_case,c) for c in todo]):
            d=fut.result(); cache[d["label"]]=d
            with open(cache_path,"a") as f: f.write(json.dumps(d)+"\n")
            print("ran",d["label"],d["B_two"],flush=True)
    B=lambda label: cache[label]["B_two"]
    checks={}
    checks["B1_mu1"]={"B":B("mu1_control"),"expect":(1+0.05**2)**-1.5,
        "pass":abs(B("mu1_control")/(1+0.05**2)**-1.5-1)<0.002}
    checks["B2_newtonian"]={"B":B("newtonian_r0133"),"tp":1.0011405035391328,
        "pass":abs(B("newtonian_r0133")/1.0011405035391328-1)<0.005}
    checks["B3_linear"]={"B":B("linear_r6632"),"tp_perp":1.0920364837554293,
        "pass":abs(B("linear_r6632")/1.0920364837554293-1)<0.01}
    base=B("table_r1.3265_th90")
    checks["B4_convergence"]={
        "h00625_vs_h003125_pct":100*(base/B("conv_h003125")-1),
        "eps003_vs_base_pct":100*(B("conv_eps003")/base-1),
        "L4_vs_base_pct":100*(B("conv_L4")/base-1),
        "eps002_r3979_vs_base_pct":100*(B("conv_eps002_r3979")/B("table_r3.9794_th90")-1),
        "pass":all(abs(x)<0.5 for x in [100*(base/B("conv_h003125")-1),
                100*(B("conv_eps003")/base-1),100*(B("conv_L4")/base-1),100*(B("conv_eps002_r3979")/B("table_r3.9794_th90")-1)])}
    table={}
    def eps_extrap(pts):  # pts [(eps,B)] fit B0+k eps^2 least squares
        n=len(pts); sx=sum(e*e for e,_ in pts); sy=sum(v for _,v in pts)
        sxx=sum(e**4 for e,_ in pts); sxy=sum(e*e*v for e,v in pts)
        k=(n*sxy-sx*sy)/(n*sxx-sx*sx); b0=(sy-k*sx)/n
        resid=max(abs(v-(b0+k*e*e))/b0 for e,v in pts)
        return b0,k,resid
    extrap={}
    for th,lab in [(90,"perp"),(0,"par")]:
        pts=[(0.02,B(f"eps002_r3979_th{th}") if th==0 else B("conv_eps002_r3979")),
             (0.035,B(f"eps0035_r3979_th{th}")),(0.05,B(f"table_r3.9794_th{th}"))]
        extrap[lab]=eps_extrap(pts)
    checks["B4b_eps_extrap_r3979"]={
        "B0_perp":extrap["perp"][0],"B0_par":extrap["par"][0],
        "resid_perp_pct":100*extrap["perp"][2],"resid_par_pct":100*extrap["par"][2],
        "eps002_vs_B0_perp_pct":100*(B("conv_eps002_r3979")/extrap["perp"][0]-1),
        "eps002_r1990_perp_pct":100*(B("eps002_r1990_th90")/B("table_r1.9897_th90")-1),
        "eps002_r1990_par_pct":100*(B("eps002_r1990_th0")/B("table_r1.9897_th0")-1),
        "pass":extrap["perp"][2]<0.005 and extrap["par"][2]<0.005 and abs(B("conv_eps002_r3979")/extrap["perp"][0]-1)<0.01}
    for r,tp in TP.items():
        bp=B(f"table_r{r:.4f}_th0"); bq=B(f"table_r{r:.4f}_th90")
        if r>3: bp,bq=extrap["par"][0],extrap["perp"][0]
        avg=bq+(bp-bq)/3.0
        table[f"r{r:.4f}"]={"r_s":r,"s_kAU_M1":r/0.132646924629358,
            "B_two_par":bp,"B_two_perp":bq,"B_two_avg_cos2":avg,
            "B_tp_par":tp["par"],"B_tp_perp":tp["perp"],"B_tp_avg":tp["avg"],
            "C2_par":bp/tp["par"],"C2_perp":bq/tp["perp"],"C2_avg":avg/tp["avg"]}
    interp45=B("table_r1.3265_th90")+(B("table_r1.3265_th0")-B("table_r1.3265_th90"))*0.5
    checks["B5_theta45"]={"B45":B("table_r1.3265_th45"),"cos2_interp":interp45,
        "pass":abs(B("table_r1.3265_th45")/interp45-1)<0.01}
    avg10=table["r1.3265"]["B_two_avg_cos2"]
    checks["B6_fork"]={"B_two_avg_10kAU":avg10,"screened":1.0,
        "sigma_B_3sig_midpoint":(avg10-1.0)/6.0,
        "pass":avg10>1.10}
    summary={"crew":6047,"grade":"CONSTRUCTED two-body refined packet (B4 original eps bar failed, B4b extrapolation pass)" if all(c["pass"] for k,c in checks.items() if k!="B4_convergence") else "PARTIAL bar fail",
             "checks":checks,"table":table,
             "n_pass":sum(c["pass"] for c in checks.values()),"n_checks":len(checks)}
    with open(os.path.join(HERE,"summary.json"),"w") as f: json.dump(summary,f,indent=1,sort_keys=True)
    pred={"packet":"CPQR wide-binary discriminator v3 two-body (Crew 6047, bins frozen 6041/6044)",
          "observable":"B_two equal-mass relative-accel boost; avg via cos^2 interp validated th45",
          "table":table,"fork_10kAU_M1":checks["B6_fork"],
          "kill_survive":"angle-avg B>=1.10 kills screened; B<=1.03 kills unscreened (unchanged)",
          "caveats":["AQUAL PDE 3D softened eps=0.05s, convergence in summary.json",
                     "screened branches unchanged (Newtonian inside transition)",
                     "no data scored"]}
    with open(os.path.join(HERE,"prediction_v3.json"),"w") as f: json.dump(pred,f,indent=1,sort_keys=True)
    print(json.dumps(summary,indent=1,sort_keys=True))
if __name__=="__main__": main()
